"""Day 4: the exact shape we want back from Gemini, written as Pydantic models.

A Pydantic model does two jobs:
1. It is sent to Gemini as the response schema, so the model must answer in this shape.
2. It checks (validates) whatever comes back, so bad data never reaches the rest of the app.
"""
from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator


class TicketFields(BaseModel):
    customer_name: Optional[str] = Field(None, description="Customer's name if given, else null")
    order_id: Optional[str] = Field(None, description="Order or invoice number exactly as written, else null")
    amount_inr: Optional[float] = Field(None, description="Money amount in rupees as a number, else null")
    issue_type: Literal["billing", "shipping", "technical", "account", "other"]
    urgency: Literal["high", "medium", "low"]
    refund_requested: bool = Field(description="True only if the customer asks for money back")
    summary: str = Field(description="One sentence, at most 20 words")

    @field_validator("summary")
    @classmethod
    def short_summary(cls, v: str) -> str:
        if len(v.split()) > 20:
            raise ValueError("summary must be at most 20 words")
        return v

    @field_validator("amount_inr")
    @classmethod
    def sensible_amount(cls, v):
        if v is not None and not (0 <= v <= 1_000_000):
            raise ValueError("amount_inr must be between 0 and 10,00,000")
        return v


class CodeAnswer(BaseModel):
    """Used by scripts/code_prompt.py: code and its tests come back as two separate fields."""
    module_name: str = Field(description="Python module name, lowercase letters and underscores only")
    code: str = Field(description="The full contents of the Python module")
    tests: str = Field(description="A pytest file that imports from the module")
    explanation: str = Field(description="3 to 5 short lines on how the code works")
