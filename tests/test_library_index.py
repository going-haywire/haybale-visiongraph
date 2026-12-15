"""Node search reaches Annotate from every result outlet, through the committed library index.

Node search and auto-wiring read a node's ports and a type's parents only from the library's
``docs/index.json`` (``haywire docs``), never from the loaded classes. Without the index, or
with one that lists only a type's nearest parent, a drag from an estimator's result outlet
finds no Annotate node (issue #19).
"""

from __future__ import annotations

from typing import Any

import pytest

ANNOTATE = "haybale-visiongraph:node:AnnotateResultsNode"


@pytest.mark.parametrize("result", ["POSE_RESULT", "DETECTION_RESULT", "SEGMENTATION_RESULT"])
def test_a_drag_from_a_derived_result_finds_annotate_as_adapted(library_system: Any, result: str) -> None:
    """A derived result reaches Annotate's ``POOLED[VISION_RESULT]`` inlet through its parents (adapted grade)."""
    from haywire.core.node.factory import ports_fit
    from haywire.core.node.info import NodeQuery

    factory = library_system.get_node_factory()
    query = f"in:{result}"

    found = [info.identity.registry_key for info in factory.search_nodes(query)]
    ports = factory.index_ports(ANNOTATE)

    assert ANNOTATE in found
    assert ports is not None
    assert ports_fit(ports, NodeQuery.parse(query).ports, factory.conversions().converts) == 1


def test_a_drag_from_the_base_result_finds_annotate_exactly(library_system: Any) -> None:
    """``VISION_RESULT`` itself fits the inlet exactly: the boundary of the adapted fit."""
    from haywire.core.node.factory import ports_fit
    from haywire.core.node.info import NodeQuery

    factory = library_system.get_node_factory()
    ports = factory.index_ports(ANNOTATE)

    assert ports is not None
    assert ports_fit(ports, NodeQuery.parse("in:VISION_RESULT").ports, factory.conversions().converts) == 0
