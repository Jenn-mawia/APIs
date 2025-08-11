import requests
from setup import BASE_URL, pretty_print_response


# UPDATE A COMPLETE POST (PUT replaces entire resource)
def update_entire_post(post_id, title, body, user_id):
    print(f"🔄 Updating post {post_id}...")

    updated_post_data = {
        'id': post_id, 
        'title': title, 
        'body': body, 
        'userId': user_id
    }

    response = requests.put(f"{BASE_URL}/posts/{post_id}", json=updated_post_data)

    if response.status_code == 200: 
        updated_post = response.json()
        print(f"✅ Updated post {post_id}")
        print(f"    New Title: {updated_post['title']}")
        return updated_post
    else: 
        print(f"❌ Error: {response.status_code}")
        return None



# PARTIALLY UPDATE A POST (PATCH updates only specified fields)
def partial_update_post(post_id, **updates):
    print(f"🔄 Partially updating post {post_id}...")
    print(f"    Updates {updates}")

    response = requests.patch(f"{BASE_URL}/posts/{post_id}", json=updates)

    if response.status_code == 200:
        updated_post = response.json()
        print(f"✅ Partially updated post {post_id}")
        return updated_post
    else: 
        print(f"❌ Error: {response.status_code}")
        return None
    

# DIFFERENCE BETWEEN PUT AND PATCH
def demonstrate_put_vs_patch():
    post_id = 1

    print(f"🔍 Original Post: ")
    original = requests.get(f"{BASE_URL}/posts/{post_id}").json()
    print(f"    Title: {original['title']}")
    print(f"    Body: {original['body'][:50]}...")


    # PUT (replace entire resource)
    print("\n📝 Using PUT (complete replacement): ")
    put_result = update_entire_post(
        post_id = post_id, 
        title = "Completely New Title", 
        body = "This is a completely new title that replaces the old one.",
        user_id = original['userId']
    )

    # PATCH (partial update)
    print("\n📝 Using PATCH (partial update): ")
    patch_result = partial_update_post(
        post_id=post_id, 
        title= "Only Title Changed"
        # Note: body and userId remain unchanged
    )


# TESTING ALL UPDATE OPERATIONS
if __name__=="__main__":
    print("🔄 TESTING UPDATE REQUESTS")

    demonstrate_put_vs_patch()






