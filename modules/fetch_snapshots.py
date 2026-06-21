from wayback import WaybackClient

class FetchSnapShotURL:
    def __init__(self, url, url_name, to_date, container):
        self.url = url
        self.url_name =url_name
        self.to_date = to_date
        self.container = container
        self.client = WaybackClient()
    
    def record(self):
        target_records = list(self.client.search(url = self.url, to_date = self.to_date, collapse="digest"))
        for record in target_records:
            self.container["website"].append(self.url_name)
            self.container["raw_url"].append(record.raw_url)
            self.container["timestamp"].append(record.timestamp)

        
        

    


