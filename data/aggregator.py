# data/aggregator.py

from data.rolling_buffer import RollingBuffer

class Aggregator:
    def __init__(self):
        self.upload_buffer = RollingBuffer()
        self.download_buffer = RollingBuffer()

    def update(self, upload, download):
        self.upload_buffer.add(upload)
        self.download_buffer.add(download)

    def get_data(self):
        return (
            self.upload_buffer.get_all(),
            self.download_buffer.get_all()
        )
