import os

from drafthorse.models.document import Document
from drafthorse.utils import validate_xml

SAMPLE = os.path.join(
    os.path.dirname(__file__),
    "samples",
    "zugferd_2p3_EXTENDED_InnergemeinschLieferungMehrereBestellungen.xml",
)

INVOICE_REFERENCE = """
            <ram:InvoiceReferencedDocument>
                <ram:IssuerAssignedID>RE-2025-001</ram:IssuerAssignedID>
                <ram:LineID>3</ram:LineID>
                <ram:TypeCode>380</ram:TypeCode>
                <ram:FormattedIssueDateTime>
                    <qdt:DateTimeString format="102">20250115</qdt:DateTimeString>
                </ram:FormattedIssueDateTime>
            </ram:InvoiceReferencedDocument>"""


def test_invoice_referenced_document_line_id_roundtrip():
    with open(SAMPLE, "rb") as f:
        xml = f.read().decode()
    marker = "</ram:SpecifiedTradeSettlementHeaderMonetarySummation>"
    assert xml.count(marker) == 1
    xml = xml.replace(marker, marker + INVOICE_REFERENCE)
    validate_xml(xmlout=xml.encode(), schema="FACTUR-X_EXTENDED")

    doc = Document.parse(xml.encode())
    ref = doc.trade.settlement.invoice_referenced_document
    assert ref.issuer_assigned_id._text == "RE-2025-001"
    assert ref.line_id._text == "3"
    assert ref.type_code._text == "380"

    out = doc.serialize(schema="FACTUR-X_EXTENDED")
    assert b"<ram:LineID>3</ram:LineID>" in out
