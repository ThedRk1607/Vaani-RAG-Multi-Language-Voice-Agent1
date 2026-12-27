"""Tests for the Vaani RAG tree index (no API keys needed)."""

import json

from src.core.tree_builder import DocumentTree, TreeNode, TreeBuilder


def make_doc():
    from src.core.pdf_parser import ParsedDocument

    return ParsedDocument(
        filename="sample.pdf",
        total_pages=3,
        full_text="Hello world. " * 20,
        pages=[
            {"page": 1, "text": "Page one text"},
            {"page": 2, "text": "Page two text"},
            {"page": 3, "text": "Page three text"},
        ],
    )


class TestTreeNode:
    def test_to_dict(self):
        node = TreeNode(
            title="Intro",
            summary="Intro summary",
            page_start=1,
            page_end=2,
            content="hello",
        )
        data = node.to_dict()
        assert data["title"] == "Intro"
        assert data["children"] == []

    def test_document_tree_flat(self):
        child = TreeNode(title="Child", summary="", page_start=1, page_end=1)
        root = TreeNode(
            title="Root", summary="", page_start=1, page_end=2, children=[child]
        )
        tree = DocumentTree(
            filename="a.pdf", total_pages=2, document_summary="s", nodes=[root]
        )
        assert [n.title for n in tree.get_all_nodes_flat()] == ["Root", "Child"]
        assert tree.total_sections == 1

    def test_to_json(self):
        tree = DocumentTree(
            filename="a.pdf", total_pages=1, document_summary="s", nodes=[]
        )
        data = json.loads(tree.to_json())
        assert data["filename"] == "a.pdf"


class TestTreeBuilder:
    def test_fallback_structure(self):
        builder = TreeBuilder.__new__(TreeBuilder)  # skip __init__ (needs an LLM)
        structure = builder._fallback_structure(make_doc())
        assert structure["sections"]
        assert structure["sections"][0]["page_start"] == 1

    def test_cache_key_is_stable(self):
        builder = TreeBuilder.__new__(TreeBuilder)
        doc = make_doc()
        assert builder._get_cache_key(doc) == builder._get_cache_key(doc)
