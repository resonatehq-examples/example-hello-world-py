from __future__ import annotations

import asyncio
import os
import time
from typing import TYPE_CHECKING

from resonate.resonate import Resonate

if TYPE_CHECKING:
    from resonate.context import Context


async def baz(ctx: Context, greetee: str) -> str:
    print("running baz")
    return f"Hello {greetee} from baz!"


async def bar(ctx: Context, greetee: str) -> str:
    print("running bar")
    return f"Hello {greetee} from bar!"


async def foo(ctx: Context, greetee: str) -> str:
    print("running foo")
    foo_greeting = f"Hello {greetee} from foo!"
    bar_greeting = await ctx.run(bar, greetee=greetee)
    baz_greeting = await ctx.run(baz, greetee=greetee)
    greeting = f"{foo_greeting} {bar_greeting} {baz_greeting}"
    return greeting


async def main() -> None:
    url = os.environ.get("RESONATE_URL", "http://localhost:8001")
    r = Resonate(url=url)
    r.register(foo)
    r.register(bar)
    r.register(baz)
    try:
        promise_id = f"hello-world-{time.time_ns()}"
        handle = r.run(promise_id, foo, "World")
        result = await handle.result()
        print(result)
    finally:
        await r.stop()


if __name__ == "__main__":
    asyncio.run(main())
