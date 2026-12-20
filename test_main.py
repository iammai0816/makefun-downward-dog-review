"""Gate checks for the dog-text entry."""

from main import LINE, check_line


def test_line_fits_the_gate() -> None:
    check_line(LINE)
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    assert "downward dog" in LINE
    assert "tail wag" in LINE


if __name__ == "__main__":
    test_line_fits_the_gate()
    print("ok", len(LINE), "chars")
