# -*- coding: utf-8 -*-
#
# This file is part of Invenio.
# Copyright (C) 2025 Ubiquity Press.
#
# Invenio is free software; you can redistribute it and/or modify it
# under the terms of the MIT License; see LICENSE file for more details.

"""JS/CSS bundles for Bulk importer."""

from invenio_assets.webpack import WebpackThemeBundle

bulk_importer = WebpackThemeBundle(
    __name__,
    "assets",
    default="semantic-ui",
    themes={
        "semantic-ui": dict(
            entry={
                "invenio-bulk-importer-tasks-admin-search": "./js/invenio_bulk_importer/administration/tasks/search.js",
                "invenio-bulk-importer-tasks-admin-details": "./js/invenio_bulk_importer/administration/tasks/details.js",
            },
            dependencies={
                "@semantic-ui-react/css-patch": "^1.0.0",
                "react-router-dom": "^6.3.0",
                "react-invenio-forms": "^5.0.2",
                "@ubiquitypress/react-invenio-bulk-importer": "^2.0.0",
                "axios": "^1.7.7",
                "formik": "^2.1.0",
                "i18next": "^20.3.0",
                "@tinymce/tinymce-react": "^4.3.0",
                "i18next-browser-languagedetector": "^6.1.0",
                "lodash": "^4.17.0",
                "luxon": "^1.23.0",
                "path": "^0.12.0",
                "prop-types": "^15.7.0",
                "qs": "^6.9.0",
                "query-string": "^7.0.0",
                "react": "^18.3.1",
                "react-dom": "^18.3.1",
                "react-i18next": "^11.11.0",
                "react-overridable": "^1.0.0",
                "react-redux": "^7.2.0",
                "react-searchkit": "^4.0.0",
                "redux": "^4.0.0",
                "redux-thunk": "^2.3.0",
                "semantic-ui-css": "^2.4.0",
                "semantic-ui-react": "^3.0.0-beta.2",
                "tinymce": "^6.7.2",
                "yup": "^0.32.11",
            },
            aliases={
                # Define Semantic-UI theme configuration needed by
                # Invenio-Theme in order to build Semantic UI (in theme.js
                # entry point). theme.config itself is provided by
                # cookiecutter-invenio-rdm.
                "@js/invenio_bulk_importer": "js/invenio_bulk_importer",
                "@translations/invenio_bulk_importer": "translations/invenio_bulk_importer",
            },
        ),
    },
)
