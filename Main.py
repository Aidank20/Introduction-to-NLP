import requests
from Config import API_KEY
def classify_text(text):
    api_url = "https://router.huggingface.co/hf-inference/models/distilbert/distilbert-base-uncased-finetuned-sst-2-english"
    headers = {"Authorization": f"Bearer {API_KEY}"}
    payload = {"inputs": text}
    response = requests.post(api_url, headers=headers, json=payload)
    try:
        return response.json()
    except requests.exceptions.JSONDecodeError:
        print(f"request failed with status code {response.status_code}")
        print(f"response content: {response.content}")
        return None
def print_results(data):
    if not data:
        return
    try:
        result=data[0] if isinstance(data, list) else data
        if isinstance(result,list):
            result=result[0]
        label = result.get("label", "UNKNOWN")
        score = result.get("score", 0,0)
        percentage=score * 100
        emoji="😀"if label=='POSITIVE' else '😥'
        emoji="😀"if label=='POSITIVE' else '😥'
        icon="👍" if label=='POSITIVE' else '👎'
        print("="*30)
        print(f"Sentiment: {icon} {label} {emoji}")
        print(f"Confidence: {percentage:.2f}%")
        print("="*30)
    except (KeyError, IndexError, TypeError) as e:
        print("invalid response format")
def main():
    print("====AI Sentiment Analyzer (Type 'quit' to exit)=====")
    while True:
        user_input=input("\nEnter text: ").strip()
        if user_input.lower() in ['quit','exit']:
            print("Exiting....")
            break
        if not user_input:
            continue
        print("Analysing.....", end="\r")
        data=classify_text(user_input)
        print_results(data)
if __name__=="__main__":
    main()          