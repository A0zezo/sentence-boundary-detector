import pytest

from sentences import split


def test_simple_sentences():
    assert split("One thing happened. Another thing followed.") == [
        "One thing happened.", "Another thing followed."]


def test_abbreviations_do_not_split():
    assert split("Dr. Smith arrived at 9. He was early.") == [
        "Dr. Smith arrived at 9.", "He was early."]
    assert split("Use e.g. this one. It works.") == ["Use e.g. this one.", "It works."]


def test_initials_do_not_split():
    assert split("J. R. Tolkien wrote it. People read it.") == [
        "J. R. Tolkien wrote it.", "People read it."]


def test_decimals_do_not_split():
    assert split("Pi is 3.14 and that is that.") == ["Pi is 3.14 and that is that."]


def test_question_and_exclamation():
    assert split("Really? Yes! Fine.") == ["Really?", "Yes!", "Fine."]


def test_quotes_stay_with_the_sentence():
    assert split('"Hello." She left.') == ['"Hello."', "She left."]


def test_ellipsis_does_not_split():
    assert split("Wait... what happened?") == ["Wait... what happened?"]


def test_lowercase_continuation_is_not_a_boundary():
    assert split("Version 2.0 is out. see the notes.") == ["Version 2.0 is out. see the notes."]


def test_trailing_text_without_punctuation():
    assert split("Done. Almost done") == ["Done.", "Almost done"]


def test_empty_and_whitespace():
    assert split("") == []
    assert split("   \n ") == []
    with pytest.raises(TypeError):
        split(None)


def test_single_sentence_without_terminator():
    assert split("just one line") == ["just one line"]
