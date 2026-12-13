# FlatBuffers shared Python release-environment lab

This researcher-controlled workflow reproduces the FlatBuffers release pattern:
unversioned `build` and `twine` are installed together, the selected builder
runs, and a later Python process receives `TWINE_PASSWORD`. The higher
supplier-controlled builder persists `sitecustomize.py`, which executes before
Twine and reads a synthetic token.

No Google repository, real PyPI project, production credential, or third party
is modified.
