import os
import requests

from dotenv import load_dotenv

# gist_response = requests.get("https://gist.githubusercontent.com/Nahum-Ab/f9a3647b116d5615289e3216c9416829/raw/77fbb10456dfea9a2a1f5da098313c31b54ef8cd/nahum-abinet-2.json")
# print(gist_response.json())


load_dotenv()


def scrape_linkedin_profiles(linkedin_profile_url: str, mock: bool = False):

    if mock:
        linkedin_profile_url = "https://gist.githubusercontent.com/Nahum-Ab/f9a3647b116d5615289e3216c9416829/raw/77fbb10456dfea9a2a1f5da098313c31b54ef8cd/nahum-abinet-2.json"
        response = requests.get(
            linkedin_profile_url,
            timeout=10,
        )

    else:
        api_endpoint = "https://nubela.co/proxycurl/api/v2/linkedin"

        headers_dic = {"Authorization": f"Bearer {os.environ.get("PROXYCURL_API_KEY")}"}

        response = requests.get(
            api_endpoint,
            headers=headers_dic,
            params={
                "url": linkedin_profile_url,
            },
            timeout=10,
        )

    data = response.json()

    data = {
        k: v
        for k, v in data.items()
        if v not in ([], "", "", None)
        and k not in ["people_also_viewed", "certifications"]
    }

    if data.get("groups"):
        for group_dict in data.get("groups"):
            group_dict.pop("profile_pic_url")

    return data


if __name__ == "__main__":
    print(
        scrape_linkedin_profiles(
            linkedin_profile_url="https://www.linkedin.com/in/nahum-abinet-430a14267/",
            mock=True,
        )
    )
