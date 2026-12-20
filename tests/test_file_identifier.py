from io import BytesIO

import pytest
from pypdf import PdfReader, PdfWriter

from drafthorse.pdf import attach_xml


def _blank_pdf(with_id):
    writer = PdfWriter()
    writer.add_blank_page(width=595, height=842)
    if with_id:
        writer.generate_file_identifiers()
    buf = BytesIO()
    writer.write(buf)
    return buf.getvalue()


@pytest.mark.parametrize("invoice_document", ["380"], indirect=True)
def test_attach_xml_keeps_file_identifier(invoice_document):
    """
    The trailer /ID of the original PDF must be carried over (PDF/A rule 6.1.3)
    """
    original = _blank_pdf(with_id=True)
    xml = invoice_document.serialize(schema="FACTUR-X_EXTENDED")
    result = attach_xml(original, xml)

    original_id = PdfReader(BytesIO(original)).trailer["/ID"]
    result_id = PdfReader(BytesIO(result)).trailer.get("/ID")
    assert result_id == original_id


@pytest.mark.parametrize("invoice_document", ["380"], indirect=True)
def test_attach_xml_generates_file_identifier_if_missing(invoice_document):
    """
    If the original PDF has no /ID, the resulting PDF must still get one
    """
    original = _blank_pdf(with_id=False)
    assert PdfReader(BytesIO(original)).trailer.get("/ID") is None

    xml = invoice_document.serialize(schema="FACTUR-X_EXTENDED")
    result = attach_xml(original, xml)

    file_id = PdfReader(BytesIO(result)).trailer.get("/ID")
    assert file_id is not None
    assert len(file_id) == 2
