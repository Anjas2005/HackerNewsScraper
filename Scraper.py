import requests, json, time
from bs4 import BeautifulSoup
from urllib.parse import urljoin
def scrape():
    URL= "https://news.ycombinator.com/news"
    page= requests.get(URL)

    soup = BeautifulSoup(page.content,"html.parser")
    main_target=soup.find(id="bigbox")
    table_story=main_target.find('table')
    rows=table_story.find_all("tr")

    story=[]

    for row in rows:
        if "athing" in row.get("class",[]):
            rank=row.find("span",class_="rank")
            rank=rank.text
            titleline=row.find("span",class_="titleline")
            titleurl=titleline.a['href']
            if not titleurl.startswith(('http','https')):
                complete_url = urljoin(URL,titleurl)
                titleurl=complete_url
            titleline=titleline.a.text
            subtext_row= row.find_next_sibling("tr")
            score=subtext_row.find("span",class_="score")
            score=score.text if score else "0 points"
            age=subtext_row.find("span",class_="age")
            age=age.find("a").text if age else "Unknown"
            posted_by=subtext_row.find("a")
            posted_by=posted_by.text if posted_by else "Unknown"
            
            results={
                "Rank":rank,
                "Title":titleline,
                "Link_To_Article":titleurl,
                "Points":score,
                "Author":posted_by,
                "Post_Time":age,
                "Scraped_Page_Link":URL,
            }
            story.append(results)

    json_response=json.dumps(story,indent=4)
    print(json_response)

    target_url="https://hackerblogbackend.onrender.com/BackendAPI/RecieveNews/"  # FOr Server
    # target_url="http://127.0.0.1:8000/BackendAPI/RecieveNews/"
    try:
        response= requests.post(target_url,json=story)
        response.raise_for_status()
        if response.status_code in [200, 201]:
            print("✅ JSON data sent successfully!")
            print("Response from server:",response.json())
        else:
            print(f"❌ Failed to send Data. Status Code: {response.status_code}")
            print("Response Content: ",response.text)
    except requests.exceptions.RequestException as e:
        print("Error sending data: ",e)

def main():
    interval = 60  # every 1 min
    print(f"🚀 Starting scraper with interval {interval}s")
    print("https://hackerblogfrontend.onrender.com/")
    while True:
        try:
            scrape()
        except Exception as e:
            print(f"⚠️ Error Scraping: {e}")
        time.sleep(interval)

if __name__ == "__main__":
    main()
