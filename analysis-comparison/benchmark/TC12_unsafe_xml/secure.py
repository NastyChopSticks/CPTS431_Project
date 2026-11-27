from lxml import etree


def load_user_profile(filename):
    parser = etree.XMLParser(
        resolve_entities=False,
        load_dtd=False,
        no_network=True
    )

    document = etree.parse(filename, parser=parser)

    return document.getroot()


if __name__ == "__main__":
    filename = input("Enter XML profile filename: ")
    profile = load_user_profile(filename)

    print(etree.tostring(profile, encoding="unicode"))