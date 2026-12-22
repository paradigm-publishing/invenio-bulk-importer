# -*- coding: utf-8 -*-
#
# Copyright (C) 2024 Ubiquity Press
#
# Invenio-Bulk-Importer is free software; you can redistribute it and/or modify
# it under the terms of the MIT License; see LICENSE file for more details.
#

"""Base serializer."""

import csv
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from itertools import chain
from typing import IO, Iterator


@dataclass
class GroupEntry:
    """One record's worth of source data, plus its place in its group.

    A group is the set of records that have to be imported together, so that
    identifiers can be resolved between them. Formats that describe a single
    record per entry produce groups of one, which is why every field but
    ``data`` has a default.
    """

    data: dict
    """The source data for one record, as it came out of the file."""

    key: str | None = None
    """Identifies the entry within its group, for siblings to refer to."""

    role: str | None = None
    """Role of the entry within its group, or ``None`` for a group of one.

    Chosen by the serializer and not validated. The convention is ``parent``
    and ``child``.
    """

    position: int = 0
    """Order of the entry within its group."""

    relations: list[dict] = field(default_factory=list)
    """Links to siblings, resolved once every record in the group has a PID.

    The shape of each entry belongs to the serializer that writes it, and is
    stored without validation until the group import that resolves them
    defines it.
    """


class Serializer(ABC):
    """Base serializer class."""

    stream_mode: str = "r"
    """Mode the task opens the metadata file in before handing it over.

    Text for the line-based formats. A serializer parsing bytes (XML, whose
    declared encoding cannot be honoured once the bytes have already been
    decoded) sets ``"rb"``.
    """

    @abstractmethod
    def load(self, stream: IO, **kwargs) -> Iterator[dict]:
        """Load the stream object by object.

        :param stream: IO
        """

    def load_groups(self, stream: IO, **kwargs) -> Iterator[list[GroupEntry]]:
        """Load the stream group by group.

        The records of a group are imported together. By default every object
        is its own group, which is what formats describing one record per entry
        need; override this to yield real groups.

        Each group is held in memory whole, so groups are expected to stay
        reasonably small, like a book and its chapters.

        :param stream: IO
        :return: An iterator of groups, each a list of entries.
        """
        for obj in self.load(stream, **kwargs):
            yield [GroupEntry(data=obj)]

    @abstractmethod
    def transform(
        self, obj: dict, mode: str = "import"
    ) -> tuple[dict | None, list[dict] | None]:
        """Transform a given object into dict Invenio understands.

        :param obj: One record's source data, as produced by :meth:`load`.
        :param mode: Either ``import`` or ``delete``.
        :return: The record payload and the errors found building it.
        """


class CSVSerializer(Serializer):
    """Base class for all CSV serializers."""

    def _clean_row(self, row):
        """Remove empty strings replacing them wit `None` values."""
        return {k: v for k, v in row.items() if v != ""}

    def load(self, stream: IO, **kwargs) -> Iterator[dict]:
        """Load the content of the stream using ``DictReader``.

        Column names are cleaned of a byte order mark, which Excel writes when
        saving as "CSV UTF-8", and of surrounding spaces. Left in, either
        makes the name unrecognised, and that column is then ignored.
        """
        # The mark has to go before parsing: ahead of a quoted name, it makes
        # the quotes part of the name.
        first_line = next(stream, "").removeprefix("\ufeff")
        reader = csv.DictReader(chain([first_line], stream), **kwargs)
        if reader.fieldnames:
            reader.fieldnames = [name.strip() for name in reader.fieldnames]
        for row in reader:
            yield self._clean_row(row)
