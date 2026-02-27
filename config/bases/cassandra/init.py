from cassandra.cluster import Cluster

cluster = Cluster(["cassandra"])
session = cluster.connect()

with open("bases/cassandra/init.cql") as f:
    for query in f.read().split(";"):
        if query.strip():
            session.execute(query)