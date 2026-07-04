import requests

class postsApi:

    URL_BASE = "https://jsonplaceholder.typicode.com"

    def get_post(self, post_id):
        url = f"{self.URL_BASE}/posts/{post_id}"
        response = requests.get(url)
        return response  

    def create_post(self, title, body, user_id):
        url = f"{self.URL_BASE}/posts"
        payload = {
            "title": title,
            "body": body,
            "userId": user_id
        }
        response = requests.post(url, json=payload)
        return response  

    def put_post(self, title, body, user_id, post_id):
        url = f"{self.URL_BASE}/posts/{post_id}"
        payload = {
            "title": title,
            "body": body,
            "userId": user_id
        }
        response = requests.put(url, json=payload)
        return response  

    def delete_post(self, post_id):
        url = f"{self.URL_BASE}/posts/{post_id}"
        response = requests.delete(url)
        return response  
