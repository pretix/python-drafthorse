from drafthorse.models import NS_RAM
from drafthorse.models.references import InvoiceReferencedDocument
from drafthorse.models.trade import TradeSettlement


def test_repeated_invoice_references_roundtrip():
    xml = f"""
    <ram:ApplicableHeaderTradeSettlement xmlns:ram="{NS_RAM}">
        <ram:InvoiceReferencedDocument>
            <ram:IssuerAssignedID>INV-1</ram:IssuerAssignedID>
        </ram:InvoiceReferencedDocument>
        <ram:InvoiceReferencedDocument>
            <ram:IssuerAssignedID>INV-2</ram:IssuerAssignedID>
        </ram:InvoiceReferencedDocument>
    </ram:ApplicableHeaderTradeSettlement>
    """
    settlement = TradeSettlement.parse(xml.encode())
    ids = settlement.to_etree().findall(
        "ram:InvoiceReferencedDocument/ram:IssuerAssignedID", {"ram": NS_RAM}
    )
    assert [item.text for item in ids] == ["INV-1", "INV-2"]
    assert (
        settlement.invoice_referenced_document
        is settlement.invoice_referenced_documents.children[0]
    )


def test_single_invoice_reference_access():
    settlement = TradeSettlement()
    settlement.invoice_referenced_document.issuer_assigned_id = "INV-1"
    settlement.invoice_referenced_documents.add(
        InvoiceReferencedDocument(issuer_assigned_id="INV-2")
    )
    ids = settlement.to_etree().findall(
        "ram:InvoiceReferencedDocument/ram:IssuerAssignedID", {"ram": NS_RAM}
    )
    assert [item.text for item in ids] == ["INV-1", "INV-2"]


def test_delete_single_invoice_reference():
    settlement = TradeSettlement()
    settlement.invoice_referenced_document.issuer_assigned_id = "INV-1"
    del settlement.invoice_referenced_document
    assert settlement.to_etree().find(f"{{{NS_RAM}}}InvoiceReferencedDocument") is None
