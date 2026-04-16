import urllib.request

# list of URLs to download
url_list = ['https://archives.nseindia.com/products/content/sec_bhavdata_full_28042023.csv']

# loop through the URLs and download data from each one
for url in url_list:
    response = urllib.request.urlopen(url)
    data = response.read()

    # do something with the downloaded data, such as save it to a file
    # or process it in some way
    print(data)
