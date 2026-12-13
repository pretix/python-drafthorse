import os

import pytest

from drafthorse.models.document import Document
from drafthorse.models.party import TaxRegistration

SAMPLE = os.path.join(
    os.path.dirname(__file__), "samples", "zugferd_2p1_EN16931_Einfach.xml"
)


@pytest.mark.parametrize("schema", ["FACTUR-X_EN16931", "FACTUR-X_EXTENDED"])
def test_seller_tax_representative_with_referenced_documents(schema):
    with open(SAMPLE, "rb") as f:
        doc = Document.parse(f.read())

    agreement = doc.trade.agreement
    agreement.buyer_order.issuer_assigned_id = "PO-4711"
    agreement.contract.issuer_assigned_id = "C-2026-01"
    rep = agreement.seller_tax_representative_party
    rep.name = "Steuervertreter GmbH"
    rep.address.country_id = "DE"
    rep.tax_registrations.add(TaxRegistration(id=("VA", "DE987654321")))

    xml = doc.serialize(schema=schema)

    assert b"SellerTaxRepresentativeTradeParty" in xml
    assert xml.index(b"SellerTaxRepresentativeTradeParty") < xml.index(
        b"BuyerOrderReferencedDocument"
    )
