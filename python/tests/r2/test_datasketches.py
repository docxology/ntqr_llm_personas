"""@author: Andrés Corrada-Emmanuel."""

import itertools
from fractions import Fraction

import pytest
from sympy import Rational

from ntqr.r2.datasketches import (
    ObservedVoteCounts,
    TrioVoteCounts,
    TrioLabelVoteCounts,
    classifier_label_votes,
)
from ntqr.r2.examples import uciadult_label_counts

trio_vote_patterns = list(itertools.product(*["ab" for i in range(3)]))


def test_classifier_a_label_votes():
    vote_patterns = classifier_label_votes(0, "a", trio_vote_patterns)
    assert vote_patterns == (
        ("a", "a", "a"),
        ("a", "a", "b"),
        ("a", "b", "a"),
        ("a", "b", "b"),
    )


def test_classifier_b_label_votes():
    vote_patterns = classifier_label_votes(0, "b", trio_vote_patterns)
    assert vote_patterns == (
        ("b", "a", "a"),
        ("b", "a", "b"),
        ("b", "b", "a"),
        ("b", "b", "b"),
    )


#
# Testing TrioLabelVoteCounts functionality
#


def test_triolabelvotecounts_init():
    tlvc = TrioLabelVoteCounts(uciadult_label_counts)

    assert isinstance(tlvc, TrioLabelVoteCounts)


#
# Testing TrioVoteCounts functionality
#


def test_triovotecounts_init():
    tlvc = TrioLabelVoteCounts(uciadult_label_counts)
    tvc = tlvc.to_TrioVoteCounts()

    assert isinstance(tvc, TrioVoteCounts)


tvc = TrioLabelVoteCounts(uciadult_label_counts).to_TrioVoteCounts()
uci_freqs = tvc.to_frequencies_exact()


@pytest.mark.parametrize(
    "freqs, votes,freq",
    (
        (uci_freqs, ("a", "a", "a"), Fraction(493, 18421)),
        (uci_freqs, ("a", "b", "a"), Fraction(5801, 36842)),
    ),
)
def test_frequency(freqs, votes, freq):
    assert freqs[votes] == freq


pair_moments = tvc.label_pairs_frequency_moments("b")


@pytest.mark.parametrize(
    "pair_moments, pair, freq",
    (
        (pair_moments, (0, 1), Fraction(18432653, 1357332964)),
        (pair_moments, (0, 2), Fraction(18272925, 1357332964)),
        (pair_moments, (1, 2), Fraction(16803485, 1357332964)),
    ),
)
def test_pair_moment(pair_moments, pair, freq):
    assert pair_moments[pair] == freq


@pytest.mark.parametrize("size", [2, 3, 4])
@pytest.mark.parametrize("label", ["a", "b"])
def test_observed_counts_and_moments_are_reusable(size, label):
    counts = {
        ("a",) * size: 3,
        ("b",) * size: 2,
        tuple("abab"[:size]): 5,
    }
    observed = ObservedVoteCounts(counts)
    total = sum(counts.values())
    frequencies = {}
    for i in range(size):
        hits = sum(c for votes, c in counts.items() if votes[i] == label)
        frequencies[i] = Rational(hits, total)
        assert observed.classifier_label_responses(i, label) == hits
        assert observed.classifier_label_frequency(i, label) == frequencies[i]

    expected = {}
    for i, j in itertools.combinations(range(size), 2):
        hits = sum(
            c for votes, c in counts.items() if votes[i] == votes[j] == label
        )
        frequency = Rational(hits, total)
        expected[i, j] = frequency - frequencies[i] * frequencies[j]
        pair = (i, j)
        assert observed.pair_label_responses(iter(pair), label) == hits
        assert observed.pair_label_frequency(iter(pair), label) == frequency
        assert (
            observed.pair_frequency_moment(iter(pair), label) == expected[pair]
        )

    for _ in range(2):
        assert observed.label_pairs_frequency_moments(label) == expected
        assert set(observed.vote_patterns) == set(
            itertools.product("ab", repeat=size)
        )


def test_observed_moments_match_trio_for_unequal_counts():
    counts = {("a", "a", "a"): 3, ("a", "b", "a"): 5, ("b", "b", "b"): 2}
    observed = ObservedVoteCounts(counts)
    trio = TrioVoteCounts(counts)
    assert observed.trio_frequency_moment() == trio.trio_frequency_moment()
    for label in ("a", "b"):
        assert observed.label_pairs_frequency_moments(
            label
        ) == trio.label_pairs_frequency_moments(label)
