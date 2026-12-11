import paho.mqtt.client as mqtt

BROKER_HOST = "192.168.1.111"
BROKER_PORT = 1883
CLIENT_ID = "the-block-server"


def setupMQTT(topic="block/data"):
    # A fixed client id + clean start lets paho reconnect after a broker restart;
    # with an empty id EMQX rejects the resumed session ("Client identifier not valid").
    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
        client_id=CLIENT_ID,
        protocol=mqtt.MQTTv5,
    )

    def on_connect(client, userdata, flags, reason_code, properties=None):
        print("Connected with result code " + str(reason_code))
        # (Re)subscribe on every connect so subscriptions survive reconnects.
        if not reason_code.is_failure:
            client.subscribe(topic, 0)

    client.on_connect = on_connect
    client.reconnect_delay_set(min_delay=1, max_delay=30)
    client.connect(BROKER_HOST, BROKER_PORT, 60, clean_start=True)
    return client
