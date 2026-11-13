"""Shared test-data and locator helpers."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).resolve().parents[1] / "test_data" / "test_data.json"


def load_test_data() -> dict[str, Any]:
    with DATA_FILE.open(encoding="utf-8") as data_file:
        return json.load(data_file)


def nearest_ancestor_with_controls(locator, required_button_names: tuple[str, ...], max_levels: int = 8):
    """Find a heading's closest ancestor exposing the documented controls.

    The inspected plan does not specify menu-card markup. This climbs the DOM
    from the uniquely named heading and selects the nearest ancestor containing
    the expected accessible button names; it does not depend on card classes,
    CSS attributes, or item ordering. Raises an explicit assertion if the
    rendered DOM does not provide that relationship.
    """
    locator.wait_for(state="visible")
    candidate = locator
    for _ in range(max_levels):
        candidate = candidate.locator("..")
        if all(candidate.get_by_role("button", name=name, exact=True).count() for name in required_button_names):
            return candidate
    raise AssertionError(
        f"Could not find a nearby menu container with buttons {required_button_names}; "
        "inspect the live DOM and update the page-object relationship."
    )


def nearest_ancestor_with_text_and_button(locator, required_text: str, button_name: str, max_levels: int = 8):
    """Find the closest cart-line ancestor containing known text and action."""
    locator.wait_for(state="visible")
    candidate = locator
    for _ in range(max_levels):
        candidate = candidate.locator("..")
        if candidate.get_by_role("button", name=button_name, exact=True).count() and candidate.get_by_text(
            required_text, exact=True
        ).count():
            return candidate
    raise AssertionError(
        f"Could not find a cart line containing {required_text!r} and button {button_name!r}."
    )
