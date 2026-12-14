import webbrowser
from urllib.parse import urlparse, urlencode
import requests

class WebAssistant:
    def __init__(self):
        self.songs_dict = {'Fear Song' : 'https://youtu.be/CKpbdCciELk', 
                      'Dhruva' : 'https://youtu.be/RcMQuy1ObeY',
                      'Spirit of Jersey' : 'https://youtu.be/_xuI60USDjw', 
                      'Jalsa' : 'https://youtu.be/JAZKCwwn6Bk',
                      'Gaali Vaaluga': 'https://youtu.be/HcNfL0Lf6vQ',
                      'Ee Raathale' : 'https://youtu.be/b1_5YO11rmM',
                      'Mamathala Thalli' : 'https://youtu.be/6V59B_9I3TE',
                      'Adhento Gaani Vunnapaatuga' : 'https://youtu.be/l2GJB-kvnww',
                      'Khiladi' : 'https://youtu.be/8UOBXhNt_jA',
                      'Ola Olaala Ala' : 'https://youtu.be/OmDtcHZ9W0Y'}
        self.songs_list = list(self.songs_dict.keys())

    def menu(self):
        while True:
            print('\nSelect :\n\t1. Play Songs\n\t2. Visit Websites\n\t3. Search Query on Google')
            user_input = input("\nEnter your choice : ")
            if user_input.lower() == 'stop':
                return
            elif user_input == '1':
                self.play_songs()
            elif user_input == '2':
                self.visit_url()
            elif user_input == '3':
                self.search_query()
            else:
                print("Select from Choices or Enter 'stop' to Exit.")

    def visit_url(self):
        print('\nVisit Websites :\n\t1. Google\n\t2. LinkedIn\n\t3. Github\n\t4. Youtube\n\t5. Self Url')
        while True:
            user_input = input('\nEnter Your Choice to Visit Websites : ')
            if user_input.lower() == 'stop':
                return
            elif user_input == '1':
                webbrowser.open("https://www.google.com/")
                print('Website Opened.')
            elif user_input == '2':
                webbrowser.open("https://www.linkedin.com/")
                print('Website Opened.')
            elif user_input == '3':
                webbrowser.open("https://www.github.com/")
                print('Website Opened.')
            elif user_input == '4':
                webbrowser.open("https://www.youtube.com/")
                print('Website Opened.')
            elif user_input == '5':
                user_url = input('\nEnter a Valid Http or Https URL to Open : ')
                if self.validate_url(user_url) :
                    webbrowser.open(user_url)
                    print('Website Opened.')
                else:
                    print('Please Recheck your Input...')
            else:
                print("Select from Choices or Enter 'stop' to Exit..")

    def validate_url(self,url):
        parsed_url = urlparse(url)

        if True in (char.isspace() for char in url):
            print('Invalid URL, URL Contains WhiteSpaces...')
            return False

        elif parsed_url.scheme not in ('http','https'):
            print(f'Invalid URL, Unknown URL Scheme')
            return False
        
        elif parsed_url.hostname is None:
            print('Invalid URL, Missing Host name')
            return False

        elif parsed_url.username or parsed_url.password:
            print('URL Contains Credentials, Unsafe to Visit.')
            return False

        try:
            with requests.get( url, timeout=10, allow_redirects=True, verify=True, stream=True ) as response:
                print(f"Status : {response.status_code} ({response.reason})")
                response.raise_for_status()
                return True

        except Exception as exp :
            print(exp)
            return False

    def play_songs(self):
        print(f"\nListen to Songs : ")
        
        for index,value in enumerate(self.songs_list,start=1):
            print(f"\t{index}. {value}")

        while True:
            try:
                user_input = input("\nSelect Your Favourite Song : ")
                if user_input.lower() == 'stop':
                    return
                elif user_input.isdigit():
                    user_input = int(user_input)
                    if user_input > 0 and user_input <= len(self.songs_list):
                        song = self.songs_list[user_input-1]
                        url = self.songs_dict[song]
                        webbrowser.open(url)
                        print("Song Played")
                    else:
                        print("Select from Choices or Enter 'stop' to Exit...")
                else:
                    print("Select from Choices or Enter 'stop' to Exit....")

            except Exception as e:
                print(e)

    def search_query(self):
        user_input = input("\nEnter your Query to Search : ")
        url = "https://www.google.com/search?" + urlencode({'q':user_input})
        if webbrowser.open(url):
            print("Query Searched...")

if __name__ == '__main__':
    user1 = WebAssistant()
    user1.menu()