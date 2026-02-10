from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Enum as SAEnum, Text
from sqlalchemy.dialects.postgresql import UUID
import uuid
from enum import Enum

from sqlalchemy import (
    String,
    Date,
    DateTime,
    Numeric,
    Integer,
    func,
)

from .base import Base

# class RiskAnalysisType(str, Enum):
#     DIVERSIFIED = "DIVERSIFIED"
#     CORPORATE = "CORPORATE"

# class RiskAnalysisStatus(str, Enum):
#     CREATED = "CREATED"
#     UPLOADED = "UPLOADED"
#     PROCESSING = "PROCESSING"
#     DONE = "DONE"
#     FAILED = "FAILED"

# class RiskAnalysis(Base):
#     __tablename__ = "risk_analysis"

#     id: Mapped[uuid.UUID] = mapped_column(
#         UUID(as_uuid=True),
#         primary_key=True,
#         default=uuid.uuid4,
#     )

#     analysis_type: Mapped[RiskAnalysisType] = mapped_column(
#         SAEnum(
#             RiskAnalysisType,
#             name="risk_analysis_type_enum",
#             native_enum=True,
#         ),
#         nullable=False,
#     )

#     status: Mapped[RiskAnalysisStatus] = mapped_column(
#         SAEnum(
#             RiskAnalysisStatus,
#             name="risk_analysis_status_enum",
#             native_enum=True,
#         ),
#         nullable=False,
#         default=RiskAnalysisStatus.CREATED,
#     )

#     ip: Mapped[str | None] = mapped_column(nullable=True)

#     # Campos do formulário GERAL
#     email: Mapped[str | None] = mapped_column(String(255), nullable=True)
#     cnpj: Mapped[str | None] = mapped_column(String(18), nullable=True)  # 00.000.000/0000-00
#     presentation_url: Mapped[str | None] = mapped_column(Text, nullable=True)  # URL do PDF institucional
#     operation_summary: Mapped[str | None] = mapped_column(Text, nullable=True)  # Resumo da operação
#     input_filename: Mapped[str | None] = mapped_column(String(255), nullable=True)  # Nome original do arquivo enviado

#     input_file_url: Mapped[str | None] = mapped_column(Text, nullable=True)
#     output_file_url: Mapped[str | None] = mapped_column(Text, nullable=True)
#     deck_url: Mapped[str | None] = mapped_column(Text, nullable=True)  # URL do deck PPTX gerado
    
#     created_at: Mapped["DateTime"] = mapped_column(
#         DateTime(timezone=True),
#         server_default=func.now(),
#         nullable=False,
#     )

#     updated_at: Mapped["DateTime"] = mapped_column(
#         DateTime(timezone=True),
#         server_default=func.now(),
#         onupdate=func.now(),
#         nullable=False,
#     )

