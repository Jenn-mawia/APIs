import requests
from setup import BASE_URL, pretty_print_response


# CREATE NEW POST
def create_new_post(title, body, user_id):
    print(f"📝 Creating new post...")

    new_post_data = {
        'title': title, 
        'body': body, 
        'userId': user_id
    }

    response = requests.post(f"{BASE_URL}/posts", json=new_post_data)

    if response.status_code == 201: # 201:Created
        created_post = response.json()
        print(f"✅ Created post with ID: {created_post['id']}")
        print(f"    Title: {created_post['title']}")
        return created_post
    else: 
        print(f"❌ Error: {response.status_code}")
        return None
    


# CREATE A NEW USER
def create_new_user(name, email, username):
    print(f"👤 Creating new user...")

    new_user_data = {
        'name': name, 
        'email': email, 
        'username': username
    }
    
    response = requests.post(f"{BASE_URL}/users", json=new_user_data)
    
    if response.status_code == 201: 
        created_user = response.json()
        print(f"✅ Created user with ID: {created_user['id']}")
        print(f"    Name: {created_user['name']}")
        return created_user
    else:
        print(f"❌ Error: {response.status_code}")
        return None
    


# CREATE MULTIPLE POSTS TO PRACTICE BATCH OPERATIONS

def create_multiple_posts():
    posts_to_create =[
        {'title': "Learning REST APIs", 'body': "REST APIs are powerful tools for web development.", "userId": 1},
        {"title": "HTTP Methods Explained", "body": "GET, POST, PUT, DELETE - the four pillars of REST.", "userId": 1},
        {"title": "Python for APIs", "body": "Python makes API interactions simple and intuitive.", "userId": 2}
        ]

    created_posts = []

    for post_data in posts_to_create:
        # call function to create new post
        created_post = create_new_post(post_data['title'], post_data['body'], post_data['userId'])
        if created_post:
            created_posts.append(created_post)

    return created_posts
    



# TESTING  ALL POST OPERATIONS
if __name__ == "__main__":
    print("📝 TESTING POST REQUESTS")
    
    # Test 1: Create single post
    post1 = create_new_post(
        title="My First API Post", 
        body="This is my first post created via API!", 
        user_id=1
    )

    # Test 2: Create new user
    user1 = create_new_user(
        name = "Jenipher Mawia",
        email = "jenny@gmail.com",
        username = "jennym"
    )

    # Test 3: Create multiple posts
    multiple_posts = create_multiple_posts()
    print(f"\n✅ Created {len(multiple_posts)} posts in total")

