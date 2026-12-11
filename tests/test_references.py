from datetime import date

from drafthorse.models.document import Document
from drafthorse.models.references import InvoiceSpecifiedReferencedDocument
from example import doc


def _extended_document():
    # Work on a copy of the README example, which other tests share
    return Document.parse(doc.serialize(schema="FACTUR-X_EXTENDED"))


def test_invoice_referenced_document_roundtrip():
    document = _extended_document()
    ref = document.trade.settlement.invoice_referenced_document
    ref.issuer_assigned_id = "RE-2026-001"
    ref.line_id = "3"
    ref.type_code = "380"
    ref.issue_date_time = date(2026, 1, 5)

    # serialize() validates the XML against the schema, which requires
    # LineID and TypeCode before FormattedIssueDateTime
    xml = document.serialize(schema="FACTUR-X_EXTENDED")

    parsed = Document.parse(xml).trade.settlement.invoice_referenced_document
    assert parsed.issuer_assigned_id._text == "RE-2026-001"
    assert parsed.line_id._text == "3"
    assert parsed.type_code._text == "380"
    assert parsed.issue_date_time._value == date(2026, 1, 5)


def test_invoice_specified_referenced_document_fields():
    assert [f.name for f in InvoiceSpecifiedReferencedDocument._fields] == [
        "issuer_assigned_id",
        "line_id",
        "type_code",
        "issue_date_time",
    ]
