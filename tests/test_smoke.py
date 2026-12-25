"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import routemap


def test_version_is_set() -> None:
    assert routemap.__version__
