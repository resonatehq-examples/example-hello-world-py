<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.png">
    <img alt="Hello World — Resonate example" src="./assets/banner-dark.png">
  </picture>
</p>

<p align="center">
  <a href="https://resonatehq.github.io/examples-ci/">
    <img src="https://img.shields.io/endpoint?url=https://resonatehq.github.io/examples-ci/status/example-hello-world-py.json" alt="examples-ci status">
  </a>
</p>

# Classic 'Hello World!'

**Resonate Python SDK**

Get started with a classic "Hello World!" example.

This example executes `foo()` as a durable async workflow where `bar()` and `baz()` are awaited steps.
The workflow produces a greeting contributed to by each of the functions.

## How to run this example

This example requires a running Resonate Server. Start one with:

```shell
resonate dev
```

Install dependencies:

```shell
uv sync
```

Run script:

```shell
uv run main.py
```
