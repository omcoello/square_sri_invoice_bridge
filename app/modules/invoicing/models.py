from datetime import datetime
from decimal import Decimal
from enum import StrEnum
from typing import Any, Optional

from sqlalchemy import DateTime, ForeignKey, Integer, Numeric, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.modules.tenants.models import Base


class InvoiceStatus(StrEnum):
    """Lifecycle states for an electronic invoice job."""

    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    AUTHORIZED = "AUTHORIZED"
    REJECTED = "REJECTED"
    FAILED = "FAILED"


class InvoiceLog(Base):
    """Audit and idempotency log linking Square events to SRI authorizations."""

    __tablename__ = "invoices_log"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    tenant_id: Mapped[int] = mapped_column(ForeignKey("tenants.id"), index=True)

    # Deduplicate webhook deliveries accurately; keep order_id indexed for traceability
    square_event_id: Mapped[str] = mapped_column(String(128), unique=True, index=True)
    square_order_id: Mapped[str] = mapped_column(String(128), index=True)

    issued_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    customer_tax_id: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    customer_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    total_amount: Mapped[Decimal] = mapped_column(Numeric(12, 2))

    document_number: Mapped[Optional[str]] = mapped_column(String(17), nullable=True)
    access_key: Mapped[Optional[str]] = mapped_column(String(49), unique=True, nullable=True)
    status: Mapped[InvoiceStatus] = mapped_column(
        String(20),
        default=InvoiceStatus.PENDING,
        index=True,
    )
    sri_authorization_number: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    retry_count: Mapped[int] = mapped_column(Integer, default=0)

    raw_square_payload: Mapped[dict[str, Any]] = mapped_column(JSONB)
    sri_response_payload: Mapped[Optional[dict[str, Any]]] = mapped_column(
        JSONB,
        nullable=True,
    )