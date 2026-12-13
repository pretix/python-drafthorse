import os

from drafthorse.models.document import Document

SAMPLE = os.path.join(
    os.path.dirname(__file__), "samples", "zugferd_2p1_EN16931_Einfach.xml"
)


def test_parse_ignores_comments_and_processing_instructions():
    with open(SAMPLE, "rb") as f:
        xml = f.read()
    with_comments = xml.replace(
        b"<rsm:ExchangedDocument>",
        b"<!-- top level comment --><?app hint?>"
        b"<rsm:ExchangedDocument><!-- nested comment -->",
        1,
    )
    assert with_comments != xml

    expected = Document.parse(xml).serialize(schema="FACTUR-X_EN16931")
    actual = Document.parse(with_comments).serialize(schema="FACTUR-X_EN16931")

    assert actual == expected
