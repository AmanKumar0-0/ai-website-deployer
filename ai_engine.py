import requests

def generate_ai_report(report):

    prompt = f"""
Analyze this website.

Images: {report['total_images']}
Missing ALT tags: {report['missing_alt_tags']}
Links: {report['total_links']}
Meta description present: {report['meta_description_present']}

Give short improvement suggestions.
"""

    try:

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "tinyllama",
                "prompt": prompt,
                "stream": False,
                "options": {
                    "num_predict": 120
                }
            },
            timeout=300
        )

        return response.json()["response"]

    except Exception as e:
        return f"AI generation failed: {e}"
