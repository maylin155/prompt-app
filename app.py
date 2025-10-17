from google import genai
import argparse


def main(): 
    print("Generating content with Gemini API")

    parser = argparse.ArgumentParser()
    parser.add_argument("-i", type=str, required=True)
    args = parser.parse_args()
    user_input = args.i

    if not validate_input(user_input):
        print("Input must be between 1 and 20 characters.")
        return
    
    content_result = generate_content(user_input)
    keywords_result = generate_keywords(user_input)
    print(content_result.text)
    print(keywords_result)

    pass

def validate_input(user_input: str) -> bool:
    if len(user_input) == 0 or len(user_input) > 10:
        return False
    return True

def generate_content(user_input: str) -> str:
    client = genai.Client()

    subject={user_input}
    prompt=f"Generate upbeat bringing snippet on the topic of {subject} not longer than 32 words."

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=prompt
    )

    return response

def generate_keywords(user_input: str) -> list[str]:
    client = genai.Client()

    subject={user_input}
    prompt=f"Generate 5 branding keywords for {subject} in a comma separated list"

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=prompt
    )

    result = response.text.lower()
    keywords_list = result.split(", ")

    return keywords_list

if __name__ == "__main__":
    main()