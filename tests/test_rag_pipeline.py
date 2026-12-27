"""Tests for the Vaani RAG pipeline helpers (no API keys needed)."""

from src.core.rag_pipeline import RAGPipeline, RAGResponse
from src.core.tree_builder import TreeNode
from src.utils.language_detector import LanguageResult


def make_language():
    return LanguageResult(
        code="en", name="English", tts_code="en", prompt_instruction="Respond in English."
    )


class TestRAGResponse:
    def test_confidence_label_high(self):
        response = RAGResponse(
            answer="a", confidence_score=0.9, source_found=True, language=make_language()
        )
        assert response.confidence_label.startswith("High")

    def test_confidence_label_no_source(self):
        response = RAGResponse(
            answer="a", confidence_score=0.0, source_found=False, language=make_language()
        )
        assert response.confidence_label == "General Knowledge 🌐"


class TestNodeScoring:
    def test_title_match_scores_higher(self):
        pipeline = RAGPipeline.__new__(RAGPipeline)  # skip __init__ (needs API keys)
        node = TreeNode(
            title="Education",
            summary="Academic background",
            page_start=1,
            page_end=1,
            content="Bachelor of Technology",
        )
        score = pipeline._score_node(node, {"education"}, "education")
        assert score > 0

    def test_unrelated_node_scores_zero(self):
        pipeline = RAGPipeline.__new__(RAGPipeline)
        node = TreeNode(
            title="Projects",
            summary="Things built",
            page_start=1,
            page_end=1,
            content="A voice agent",
        )
        score = pipeline._score_node(node, {"education"}, "education")
        assert score == 0
