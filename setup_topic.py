from kafka.admin import KafkaAdminClient, NewTopic

admin = KafkaAdminClient(bootstrap_servers="localhost:9092")

topic = NewTopic(name="transactions", num_partitions=1, replication_factor=1)

try:
    admin.create_topics([topic])
    print("Topic 'transactions' created.")
except Exception as e:
    print(f"Topic may already exist: {e}")