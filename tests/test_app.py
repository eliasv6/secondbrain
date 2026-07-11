import re

import pytest
from loguru import logger

from secondbrain.app import configure_logging, main

LEVELS = [
    ("TRACE", "TRC"),
    ("DEBUG", "DBG"),
    ("INFO", "INF"),
    ("SUCCESS", "SUC"),
    ("WARNING", "WRN"),
    ("ERROR", "ERR"),
    ("CRITICAL", "CRT"),
]


def test_main_logs_greeting(capfd):
    main()
    captured = capfd.readouterr()
    assert "Hello from secondbrain!" in captured.err


@pytest.mark.parametrize(("level", "abbreviation"), LEVELS)
def test_configure_logging_uses_compact_format_for_both_sinks(
    level, abbreviation, capfd, monkeypatch, tmp_path
):
    log_file = tmp_path / "compact.log"
    monkeypatch.setenv("LOG_LEVEL", "TRACE")
    monkeypatch.setenv("LOG_FILE", str(log_file))

    configure_logging()
    logger.log(level, "compact message")

    expected = re.compile(
        rf"\d{{4}}-\d{{2}}-\d{{2}} \d{{2}}:\d{{2}}:\d{{2}} \| "
        rf"{abbreviation} \| {re.escape(__name__)}:"
        rf"test_configure_logging_uses_compact_format_for_both_sinks:\d+"
        r" \| compact message\n"
    )
    assert expected.fullmatch(capfd.readouterr().err)
    file_output = log_file.read_text()
    if level == "TRACE":
        assert file_output == ""
    else:
        assert expected.fullmatch(file_output)


def test_configure_logging_preserves_exception_output(capfd):
    configure_logging()

    try:
        raise ValueError("broken")
    except ValueError:
        logger.exception("operation failed")

    output = capfd.readouterr().err
    assert "ERR" in output
    assert "operation failed" in output
    assert "ValueError: broken" in output
