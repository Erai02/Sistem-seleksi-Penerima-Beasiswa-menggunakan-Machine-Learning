# Ruang Beasiswa — public Railway demo

This is a source-only deployment snapshot derived from revisi-final at 711be41fbb6acdff60b9cf111c91a392976c6ecb.
It deliberately excludes original respondent data, research databases, trained research models, private documents, and desktop runtime files. The repository must remain private.

The Flask website generates 64 synthetic alternatives and trains its own demonstration model at startup. Public visitors can use the homepage and prediction form. Staff routes require login; optional admin and penilai passwords are provided as Railway variables CLOUD_ADMIN_PASSWORD and CLOUD_PENILAI_PASSWORD (minimum 16 characters). Local default passwords are not accepted. Individual experiments and device-local setup stay disabled on the public deployment. Do not upload real respondent data.

Railway builds the Dockerfile (Linux Python 3.12), uses the PORT variable and checks /healthz. The demo database is temporary; restart/redeploy resets it. This does not change the research dataset or model on revisi-final or main. Update this source-only snapshot explicitly after reviewing future changes.
