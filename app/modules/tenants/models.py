from enum import IntEnum
from typing import Optional

from sqlalchemy import Boolean, Integer, String, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Base declarative class for all SQLAlchemy 2.0 ORM models."""


class SriEnvironment(IntEnum):
    """Target SRI environment codes."""

    TEST = 1
    PRODUCTION = 2


class Tenant(Base):
    """Represents an Ecuadorian taxpayer (RUC) mapped to a Square location."""

    __tablename__ = "tenants"
    __table_args__ = (
        UniqueConstraint(
            "tax_id",
            "branch_code",
            "emission_point_code",
            name="uq_tenants_tax_branch_point",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    # Square routing key
    square_location_id: Mapped[str] = mapped_column(String(64), unique=True, index=True)

    # SRI taxpayer metadata
    tax_id: Mapped[str] = mapped_column(String(13), index=True)
    legal_name: Mapped[str] = mapped_column(String(255))
    trade_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    headquarters_address: Mapped[str] = mapped_column(String(255))
    accounting_obliged: Mapped[bool] = mapped_column(Boolean, default=False)
    environment: Mapped[SriEnvironment] = mapped_column(
        Integer,
        default=SriEnvironment.TEST,
    )

    # Signing certificate reference (store secret password in vault/env, not plaintext in prod)
    certificate_path: Mapped[str] = mapped_column(String(255))
    certificate_secret_ref: Mapped[str] = mapped_column(String(255))

    # Document sequencing
    branch_code: Mapped[str] = mapped_column(String(3))
    emission_point_code: Mapped[str] = mapped_column(String(3))
    current_sequence: Mapped[int] = mapped_column(Integer, default=1)

    def get_formatted_sequence(self) -> str:
        """Return the current sequence padded to the 9-digit SRI standard."""
        return f"{self.current_sequence:09d}"

    def get_full_invoice_number(self) -> str:
        """Return the full SRI document number: BBB-PPP-SSSSSSSSS."""
        return (
            f"{self.branch_code}-"
            f"{self.emission_point_code}-"
            f"{self.get_formatted_sequence()}"
        )

    def __repr__(self) -> str:
        return f"<Tenant(tax_id={self.tax_id!r}, location={self.square_location_id!r})>"