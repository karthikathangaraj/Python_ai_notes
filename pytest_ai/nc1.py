from ncclient import manager

with manager.connect(
    host="10.10.20.48",
    port=830,
    username="developer",
    password="C1sco12345",
    hostkey_verify=False
) as m:

    config = m.get_config(source="running")

    print(config.xml)