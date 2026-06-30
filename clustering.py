from sklearn.cluster import KMeans

class ServerCluster:

    def __init__(self, data):
        self.data = data

    def proses_kmeans(self):

        fitur = self.data[['CPU (%)',
                           'RAM (%)',
                           'Request',
                           'Response_Time (ms)']]

        model = KMeans(
            n_clusters=3,
            random_state=42
        )

        self.data["Cluster"] = model.fit_predict(fitur)

        return self.data