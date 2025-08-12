import requests

class BlogAPIClient:
    def __init__(self, base_url="https://jsonplaceholder.typicode.com"):
        self.base_url = base_url

# GET ALL POSTS 
    def get_all_posts(self):
        print("Getting posts")

        response = requests.get(f"{self.base_url}/posts")

        if response.status_code ==200:
            posts = response.json()
            print(f"Found {len(posts)} posts")
            print(f"First post title: {posts[0]['title']}")
            return posts
        else:
             print("Error: {response.status_code}")
             return False


# GET SPECIFIC POST
    def get_post(self, post_id):
        print(f"Getting post {post_id}...")

        response = requests.get(f"{self.base_url}/posts/{post_id}")

        if response.status_code == 200:
            post = response.json()
            print(f"    Post title: {post['title']}")
            return post
        elif response.status_code == 404:
            print(f"Error: Post {post_id} not found!")
            return None
        else:
            print(f"Error: {response.status_code}")
            return None
        

# CREATE A NEW POST
    def create_post(self, title, body, user_id):
        print("Creating a new post...")

        new_post_data = {
            'title': title, 
            'body' : body, 
            'userId' : user_id}

        response = requests.post(f"{self.base_url}/posts", json=new_post_data)

        if response.status_code == 201:
            new_post = response.json()
            print(f"Created new post with ID: {new_post['id']} and title: {new_post['title']}")
            return new_post
        else:
            print(f"Error {response.status_code}, post not created!")
            return None
        


# UPDATE AN EXISTING POST
    def update_post(self, post_id, title=None, body=None, user_id=None, **updates):
        print(f"Partially updating post {post_id}...")
        print(f"    UPDATES MADE: {updates}")

        response = requests.patch(f"{self.base_url}/posts/{post_id}", json=updates)


        if response.status_code == 200:
            updated_post = response.json()
            print(f"✅ Partially updated post {post_id}")
            return updated_post
        else: 
            print(f"❌ Error: {response.status_code}")
            return None
        


# DELETE AN EXISTING POST
    def delete_post(self, post_id):
        print(f"Deleting post {post_id}")

        check_post = requests.get(f"{self.base_url}/posts/{post_id}")
        
        if check_post.status_code == 404:
            print(f"❌ Post {post_id} doesn't exist")
            return False
    
    # then delete the post
        response = requests.delete(f"{self.base_url}/posts/{post_id}")
        
        if response.status_code == 200: 
            print(f"✅ Successfully deleted post {post_id}")
            return True
        else:
            print(f"❌ Error deleting post {post_id}")
            return False


    
        

# Test implementation
def test_blog_client():
    client = BlogAPIClient()
    post_id = 20
    
    # Test getting posts
    posts = client.get_all_posts()
    print(f"Got {len(posts) if posts else 0} posts")

    # Test getting specific post
    post = client.get_post(post_id=post_id)
    print(f"Got post {post['id'] if post else 'Failed'}")

    # Test creating a new post
    post1 = client.create_post(
        title = "This is a NEW POST TITLE FOR THIS SIMPLE BLOG API CLIENT", 
        body = "This is a new post for this simple blog API client",
        user_id = 50
    )

    # Test partially updating a post
    patch1 = client.update_post(
        post_id=post_id,
        title="THIS IS A NEW TITLE THAT HAS BEEN CHANGED FOR THIS SPECIFIC POST NO. 20", 
    )

    # Test deleting a post
    delete = client.delete_post(post_id=post_id)


          

if __name__ == "__main__":
    test_blog_client()