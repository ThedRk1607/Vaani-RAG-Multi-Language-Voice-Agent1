"""Tests for the Vaani RAG PDF parser (no API keys needed)."""

import pymupdf

from src.core.pdf_parser import PDFParser, ParsedDocument


def make_pdf(path):
    pdf = pymupdf.open()
    page = pdf.new_page()
    page.insert_text((72, 72), "Hello Vaani RAG")
    pdf.save(path)
    pdf.close()
    return path


class TestParsedDocument:
    def test_word_count_and_empty(self):
        doc = ParsedDocument(filename="a.pdf", total_pages=1, full_text="one two three")
        assert doc.word_count == 3
        assert not doc.is_empty

    def test_empty_document(self):
        doc = ParsedDocument(filename="a.pdf", total_pages=1, full_text="   ")
        assert doc.is_empty


class TestPDFParser:
    def test_parse_generated_pdf(self, tmp_path):
        path = make_pdf(tmp_path / "test.pdf")
        doc = PDFParser().parse(str(path))
        assert doc.total_pages == 1
        assert "Hello Vaani RAG" in doc.full_text
        assert not doc.is_empty

    def test_parse_bytes(self, tmp_path):
        path = make_pdf(tmp_path / "test.pdf")
        doc = PDFParser().parse(path.read_bytes())
        assert "Hello Vaani RAG" in doc.full_text

    def test_get_page_range(self, tmp_path):
        path = make_pdf(tmp_path / "test.pdf")
        parser = PDFParser()
        doc = parser.parse(str(path))
        text = parser.get_page_range(doc, 1, 1)
        assert "Hello Vaani RAG" in text
