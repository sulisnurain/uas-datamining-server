import matplotlib.pyplot as plt

class Visualisasi:

    def grafik_cpu(self, data):

        fig, ax = plt.subplots(figsize=(8,4))

        ax.plot(data["CPU (%)"])

        ax.set_title("Grafik CPU")
        ax.set_xlabel("Data ke-")
        ax.set_ylabel("CPU (%)")

        return fig

    def grafik_ram(self, data):

        fig, ax = plt.subplots(figsize=(8,4))

        ax.plot(data["RAM (%)"])

        ax.set_title("Grafik RAM")
        ax.set_xlabel("Data ke-")
        ax.set_ylabel("RAM (%)")

        return fig

    def scatter(self, data):

        fig, ax = plt.subplots(figsize=(8,5))

        ax.scatter(
            data["CPU (%)"],
            data["RAM (%)"],
            c=data["Cluster"]
        )

        ax.set_xlabel("CPU (%)")
        ax.set_ylabel("RAM (%)")
        ax.set_title("Cluster Server")

        return fig