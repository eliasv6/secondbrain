# Package Flowcharts

These diagrams describe the current package structure, command entry points, and
typical user interactions.

## Package Files, Functions, and Imports

```mermaid
flowchart LR
    subgraph ENTRY["Package entry files"]
        INIT["src/secondbrain/__init__.py<br/>package marker"]
        MODULE["src/secondbrain/__main__.py<br/>imports main<br/>calls main()"]
        SCRIPT["pyproject.toml<br/>secondbrain = secondbrain.app:main"]
    end

    subgraph APP["src/secondbrain/app.py — CLI application"]
        MAIN["main()<br/>Click command group"]
        HELP["_HelpGroup.parse_args()<br/>successful help on empty input"]
        NEW["new_note(text)<br/>create a note"]
        LIST["list_notes()<br/>list note filenames"]
        SHOW["show_note(number)<br/>print selected note"]
    end

    subgraph NOTES["Note storage helpers"]
        DIR["_note_directory()<br/>resolve SECOND_BRAIN_DIR"]
        DISCOVER["_markdown_notes()<br/>find and sort *.md files"]
        WRITE["_write_note(directory, text)<br/>exclusive collision-safe write"]
        CLOCK["_current_time()<br/>local datetime"]
    end

    subgraph LOGGING["Logging helpers"]
        CONFIG["configure_logging()<br/>configure stderr and file sinks"]
        FORMAT["_compact_log_format(record)<br/>compact level labels"]
        LABELS["STANDARD_LEVEL_LABELS<br/>Loguru label mapping"]
    end

    subgraph IMPORTS["External and standard-library imports"]
        CLICK["click"]
        LOGURU["loguru.logger"]
        OS["os"]
        SYS["sys"]
        PATH["pathlib.Path"]
        DATETIME["datetime.datetime"]
    end

    MODULE --> MAIN
    SCRIPT --> MAIN
    MAIN -. "uses group class" .-> HELP
    MAIN --> NEW
    MAIN --> LIST
    MAIN --> SHOW

    NEW --> DIR
    NEW --> WRITE
    WRITE --> CLOCK
    LIST --> DISCOVER
    SHOW --> DISCOVER
    DISCOVER --> DIR

    CONFIG --> FORMAT
    FORMAT --> LABELS

    CLICK --> MAIN
    CLICK --> NEW
    CLICK --> LIST
    CLICK --> SHOW
    LOGURU --> CONFIG
    OS --> DIR
    OS --> CONFIG
    SYS --> CONFIG
    PATH --> DIR
    PATH --> DISCOVER
    DATETIME --> CLOCK
```

`configure_logging()` is available to callers and tests, but the current CLI
entry points do not invoke it automatically.

## Entry Points, Arguments, and Implementations

```mermaid
flowchart LR
    subgraph INVOKE["Invocation entry points"]
        BIN["uv run secondbrain"]
        PYTHON["uv run python -m secondbrain"]
    end

    subgraph ROUTING["Command routing"]
        PROJECT["pyproject.toml console script"]
        MODULE["secondbrain.__main__"]
        GROUP["main() Click group"]
        EMPTY{"Subcommand supplied?"}
        HELP["Print help<br/>exit 0"]
    end

    subgraph COMMANDS["Commands and positional arguments"]
        NEW["new TEXT<br/>TEXT: required string"]
        LIST["list<br/>no arguments"]
        SHOW["show NUMBER<br/>NUMBER: required integer"]
    end

    subgraph IMPLEMENTATION["Behavior behind each command"]
        CREATE["Resolve/create note directory<br/>write exact UTF-8 text<br/>return created path"]
        ENUMERATE["Resolve directory<br/>sort lowercase *.md files<br/>print numbered filenames"]
        READ["Build current sorted list<br/>validate one-based NUMBER<br/>print exact UTF-8 content"]
    end

    subgraph CONFIG["Environment inputs"]
        BRAIN["SECOND_BRAIN_DIR<br/>default: ~/second_brain"]
        LEVEL["LOG_LEVEL<br/>default: INFO"]
        FILE["LOG_FILE<br/>default: app.log"]
    end

    BIN --> PROJECT --> GROUP
    PYTHON --> MODULE --> GROUP
    GROUP --> EMPTY
    EMPTY -- "No" --> HELP
    EMPTY -- "new" --> NEW --> CREATE
    EMPTY -- "list" --> LIST --> ENUMERATE
    EMPTY -- "show" --> SHOW --> READ
    BRAIN --> CREATE
    BRAIN --> ENUMERATE
    BRAIN --> READ
    LEVEL -. "read by configure_logging()" .-> GROUP
    FILE -. "read by configure_logging()" .-> GROUP
```

## Example User Flow

```mermaid
flowchart LR
    subgraph SETUP["One-time setup"]
        CLONE["Clone repository"]
        SYNC["Run uv sync"]
        OPTIONAL["Optionally configure<br/>SECOND_BRAIN_DIR"]
    end

    subgraph CAPTURE["Capture notes"]
        IDEA["User has an idea"]
        NEW["secondbrain new<br/>'Review project outline'"]
        CREATED["CLI creates timestamped .md file<br/>and prints its path"]
    end

    subgraph FIND["Find a note"]
        LIST["secondbrain list"]
        RESULTS["CLI prints sorted filenames<br/>with one-based numbers"]
        CHOOSE["User chooses a number"]
    end

    subgraph VIEW["View and recover"]
        SHOW["secondbrain show 2"]
        VALID{"Number still valid?"}
        CONTENT["CLI prints Markdown unchanged"]
        ERROR["CLI reports an error<br/>with non-zero status"]
        REFRESH["Run secondbrain list again"]
    end

    CLONE --> SYNC --> OPTIONAL --> IDEA
    IDEA --> NEW --> CREATED
    CREATED --> LIST --> RESULTS --> CHOOSE --> SHOW --> VALID
    VALID -- "Yes" --> CONTENT
    VALID -- "No or stale" --> ERROR --> REFRESH --> RESULTS
    CONTENT --> IDEA
```
