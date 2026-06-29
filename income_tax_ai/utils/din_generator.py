import uuid

def generate_din():

    return (
        "DIN-" +
        str(uuid.uuid4()).upper()[:12]
    )