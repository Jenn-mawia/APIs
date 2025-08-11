import requests
from setup import BASE_URL, pretty_print_response


# DELETE A SPECIFIC POST
def delete_post(post_id):
    print(f"🗑️ Deleting post {post_id}...")

    # first check if the posts exists
    check_response = requests.get(f"{BASE_URL}/posts/{post_id}")
    if check_response.status_code == 404:
        print(f"❌ Post {post_id} doesn't exist")
        return False
    
    # then delete the post
    response = requests.delete(f"{BASE_URL}/posts/{post_id}")

    if response.status_code == 200: 
        print(f"✅ Successfully deleted post {post_id}")
        return True
    else:
        print(f"❌ Error deleting post {post_id}")
        return False
    

# GOOD PRACTICE FOR DELETING
# DELETE WITH CONFIRMATION
def safe_delete_with_confirmation(post_id):
    print(f"🔍 Checking post {post_id} before deletion...")


    # get post details first
    response = requests.get(f"{BASE_URL}/posts/{post_id}")

    if response.status_code !=200:
        print(f"❌ Post {post_id} not found!")
        return False

    post = response.json()
    print(f"📄 Post to delete:")
    print(f"    Title: {post['title']}")
    print(f"    Author: User {post['userId']}")

    # Ask for user confirmation here
    print(f"⚠️ Proceeding with deletion...")

    return delete_post(post_id)


# DELETE ALL POSTS BY A SPECIFIC USER
def bulk_delete_user_posts(user_id):
    print(f"🗑️ Deleting all posts by user: {user_id}...")

    # first get all posts by this user
    response = requests.get(f"{BASE_URL}/posts", params={"userId": user_id})

    if response.status_code !=200:
        print(f"❌ User {user_id} posts not found!")
        return []
    
    user_posts = response.json()

    deleted_posts = []

    print(f"📋 Found {len(user_posts)} posts by user {user_id}")

    for post in user_posts:
        if delete_post(post['id']):
            deleted_posts.append(post['id'])

    print(f"✅ Successfully deleted {len(deleted_posts)} posts")
    return deleted_posts


# MORE ROBUST FUNCTION THAT HANDLES DELETION LIKE REAL API BEHAVIOUR
def robust_delete_post(post_id, base_url="https://jsonplaceholder.typicode.com"):
    
    # Step 1: Check if post exists
    print(f"🔍 Checking if post {post_id} exists...")
    check_response = requests.get(f"{base_url}/posts/{post_id}")
    
    if check_response.status_code == 404:
        print(f"❌ Post {post_id} doesn't exist")
        return {'success': False, 'error': 'Post not found'}
    elif check_response.status_code != 200:
        print(f"❌ Error checking post: {check_response.status_code}")
        return {'success': False, 'error': f'Check failed: {check_response.status_code}'}
    
    # Step 2: Post exists, now try to delete it
    print(f"🗑️ Post exists! Attempting to delete post {post_id}...")
    delete_response = requests.delete(f"{base_url}/posts/{post_id}")
    
    if delete_response.status_code == 200:
        print(f"✅ Successfully deleted post {post_id}")
        return {'success': True, 'message': 'Post deleted'}
    elif delete_response.status_code == 404:
        # This can happen if someone else deleted it between our check and delete
        print(f"❌ Post {post_id} was already deleted")
        return {'success': False, 'error': 'Post was already deleted'}
    else:
        print(f"❌ Error deleting post: {delete_response.status_code}")
        return {'success': False, 'error': f'Delete failed: {delete_response.status_code}'}

# Test the robust function
result1 = robust_delete_post(1)  # Existing post
result2 = robust_delete_post(9999)  # Non-existent post


    


# TESTING DELETE OPERATIONS
if __name__ == "__main__":
    print(f"🗑️ TESTING DELETE REQUESTS")

    # Test 1: Simple delete operation
    print("\n📝 Test 1: Delete existing post")
    delete_post(1)

     # Test 2: Safe delete with confirmation
    print("\n📝 Test 2: Safe delete with confirmation")
    safe_delete_with_confirmation(2)

    # Test 3: Try to delete non-existent post
    print("\n📝 Test 3: Delete non-existent post")
    print("⚠️  NOTE: JSONPlaceholder will return 200 even for non-existent posts!")
    print("   This is because it's a FAKE API for learning purposes.")
    print("   Real APIs would return 404 for this operation.")
    delete_post(9999)

    # Test 4: Bulk delete (be careful with this!)
    bulk_delete_user_posts(1)  # Uncomment to test