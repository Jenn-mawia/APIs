import requests
from setup import BASE_URL, pretty_print_response

# get all posts 
def get_all_posts():
    print("🔍 Getting all posts....")
    response = requests.get(f"{BASE_URL}/posts")

    if response.status_code == 200:
        posts = response.json()
        print(f"✅ Found {len(posts)} posts")
        print(f"First post title: {posts[0]['title']}")
        return posts
    
    else:
        print(f"❌ Error: {response.status_code}")
        return None
    


# Get a specific post by ID    
def get_specific_post(post_id):
    print(f"🔍 Getting post {post_id}...")
    response = requests.get(f"{BASE_URL}/posts/{post_id}")
    
    if response.status_code == 200:
        post = response.json()
        print(f"✅ Found post: {post['title']}")
        return post
    elif response.status_code == 404:
        print(f"❌ Post {post_id} not found")
        return None
    else:
        print(f"❌ Error: {response.status_code}")
        return None




# Get all posts by a specific user
def get_user_posts(user_id):
    print(f"🔍 Getting posts by user {user_id}...")
    response = requests.get(f"{BASE_URL}/posts", params={'userId': user_id})
    
    if response.status_code == 200:
        posts = response.json()
        print(f"✅ User {user_id} has {len(posts)} posts")
        for post in posts[:3]:  # Show first 3
            print(f"  - {post['title']}")
        return posts
    else:
        print(f"❌ Error: {response.status_code}")
        return None




# Test all GET operations
if __name__ == "__main__":
    print("📖 TESTING GET REQUESTS")
    
    # Test 1: Get all posts
    all_posts = get_all_posts()

    print("...............................................................")

    
    # Test 2: Get specific post
    specific_post = get_specific_post(1)

    print("...............................................................")

    
    # Test 3: Get posts by user
    user_posts = get_user_posts(1)

    print("...............................................................")

    
    # Test 4: Try to get non-existent post
    missing_post = get_specific_post(999)