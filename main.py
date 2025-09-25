from astrbot.api.event import filter, AstrMessageEvent
from astrbot.api.star import Context, Star, register
from astrbot.api import logger
import numexpr
import math

@register("redesigned-waffle", "FlyModeZ", "cool calculate llm tool", "1.1")
class MyPlugin(Star):
    def __init__(self, context: Context):
        super().__init__(context)
        self._constants = {"pi": math.pi, "e": math.e, "phi": math.sqrt(5) / 2 + 0.5, "inf": math.inf, "nan": math.nan}

    @filter.llm_tool(name="calculate")
    async def calculate(self, event: AstrMessageEvent, expression):
        """
        A math calculation tool for evaluating numerical expressions.

        ## When to Use:
        Use this tool **only** for mathematical calculations that are:
        1.  **Complex** or require **high precision** (e.g., adding some large numbers together).
        2.  Involve **advanced functions**.

        ## Constraints & Supported Features:
        1.  **DO NOT USE** for simple arithmetic (e.g., `3+5`, `10*2`). Perform simple math directly.
        2.  Input **MUST** be a single, valid numerical expression string. **DO NOT** include any text, units, or explanations.
        3.  **Supported Constants (Case-Sensitive):** `pi`, `e`, `phi`(Golden Ratio), `inf`, `nan`.
        4.  **Supported Functions:** `sin`, `cos`, `tan`, `log`, `log10`, `exp`, `sqrt`, `abs`, `ceil`, `floor`. (Use `**` for power/exponentiation).

        ## Output Description & LLM Handling:
        -   The tool returns the result as a **high-precision** float or integer string.
        -   **LLM Action for Output:**
            -   For typical, casual requests, the LLM **SHOULD** round the result to **2 to 3 decimal places** before presenting it to the user.
            -   Use the **full high-precision** result when the request involves scientific, financial, or engineering contexts, or if the user explicitly requested precision.
        -   If calculation fails, the tool returns a clear error message string . The LLM **can** relay the error to the user in a friendly, non-technical manner.

        ## Examples:
        input: `sqrt(9) + 1/9`
        output: `3.111111111111111`

        input: `inf + pi`
        output: `inf`

        input: `5 / (10 - 10)`
        output: `ZeroDivisionError('division by zero')`

        Args:
            expression(string): The numerical expression string to be calculated.
        """ # 是不是有点长???

        try:
            result = numexpr.evaluate(expression.strip(), self._constants).item()
        except Exception as e:
            result = e.__repr__()

        return f'{result}'
