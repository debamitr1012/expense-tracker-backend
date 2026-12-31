from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class RegisterDto(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    username: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=6)


class LoginDto(BaseModel):
    username: str
    password: str


class PasswordUpdateDto(BaseModel):
    password: str = Field(min_length=6)


class GoogleLoginDto(BaseModel):
    credential: str = Field(min_length=1)


class AuthResponseDto(BaseModel):
    token: str
    name: str
    username: str


class InvestmentProfileDto(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    monthly_amount: Decimal = Field(
        gt=Decimal("0"),
        le=Decimal("1000000000"),
    )

    @field_validator("name")
    @classmethod
    def strip_name(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Investment name cannot be empty.")
        return value


class UserProfileDto(BaseModel):
    company: str = Field(default="", max_length=150)
    annual_salary: Decimal | None = Field(
        default=None,
        gt=Decimal("0"),
        le=Decimal("1000000000000"),
    )
    ongoing_investments: list[InvestmentProfileDto] = Field(
        default_factory=list,
        max_length=50,
    )

    @field_validator("company")
    @classmethod
    def strip_company(cls, value: str) -> str:
        return value.strip()


class ExpenseDto(BaseModel):
    description: str = Field(min_length=1, max_length=200)
    amount: Decimal = Field(gt=Decimal("0"), le=Decimal("1000000"))
    category: str = Field(min_length=1, max_length=50)
    date: date
    payment_method: str = Field(default="Not specified", min_length=1, max_length=40)
    payment_source: str = Field(default="", max_length=100)

    @field_validator("description")
    @classmethod
    def _strip_description(cls, v: str) -> str:
        return v.strip()

    @field_validator("payment_method", "payment_source")
    @classmethod
    def _strip_payment_details(cls, v: str) -> str:
        return v.strip()


class ExpenseResponseDto(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    description: str
    amount: float
    category: str
    date: date
    payment_method: str = "Not specified"
    payment_source: str = ""
