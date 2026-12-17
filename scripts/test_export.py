"""Tests for export_json utility functions."""

import json
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from export_json import headline_for, num_to_word


class TestNumToWord:
    def test_zero(self):
        assert num_to_word(0) == "Zero"

    def test_single_digits(self):
        assert num_to_word(1) == "One"
        assert num_to_word(9) == "Nine"

    def test_teens(self):
        assert num_to_word(10) == "Ten"
        assert num_to_word(13) == "Thirteen"
        assert num_to_word(19) == "Nineteen"

    def test_tens(self):
        assert num_to_word(20) == "Twenty"
        assert num_to_word(30) == "Thirty"
        assert num_to_word(90) == "Ninety"

    def test_compound(self):
        assert num_to_word(21) == "Twenty-One"
        assert num_to_word(59) == "Fifty-Nine"
        assert num_to_word(86) == "Eighty-Six"
        assert num_to_word(99) == "Ninety-Nine"

    def test_hundred_falls_back_to_digit(self):
        assert num_to_word(100) == "100"

    def test_large_number_falls_back(self):
        assert num_to_word(255) == "255"


class TestHeadline:
    def test_rounds_up_when_tenths_at_least_half(self):
        assert headline_for(82.9) == "For Every Dollar Invoiced, Eighty-Three Cents Arrives as Cash"
        assert headline_for(82.5) == "For Every Dollar Invoiced, Eighty-Three Cents Arrives as Cash"

    def test_rounds_down_when_tenths_below_half(self):
        assert headline_for(87.2) == "For Every Dollar Invoiced, Eighty-Seven Cents Arrives as Cash"

    def test_reads_zero_when_nothing_arrives(self):
        assert headline_for(0.0) == "For Every Dollar Invoiced, Zero Cents Arrives as Cash"

    def test_committed_headline_matches_committed_figure(self):
        summary = json.loads(
            (Path(__file__).parent.parent / "frontend" / "public" / "json" / "summary.json")
            .read_text(encoding="utf-8"))
        assert summary["headline"] == headline_for(summary["combined"]["cents_per_dollar"])
