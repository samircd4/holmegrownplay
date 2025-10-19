import requests
from rich import print
from dotenv import load_dotenv
import os

load_dotenv()
PROXIES = os.getenv('PROXIES')

class ShopAndShop():
    def __init__(self):
        self.proxies = {
            'http': PROXIES,
            'https': PROXIES
        }
    def get_results(self):
        url = "https://stopandshop.com/api/v1.0/weekly/circular/users/352124240/50000014/ads"

        payload = {
            "query": {
                "start": 0,
                "size": 60,
                "keyword": "",
                "categoryIds": []
            },
            "preview": False,
            "sorts": [
                {
                    "sortType": "PAGE_ORDER",
                    "sortDirection": "ASC"
                }
            ]
        }
        headers = {
            "accept": "application/json, text/plain, */*",
            "accept-language": "en-BD,en-US;q=0.9,en;q=0.8",
            "content-type": "application/json;charset=UTF-8",
            "origin": "https://stopandshop.com",
            "priority": "u=1, i",
            "referer": "https://stopandshop.com/savings/weekly-ad/grid-view",
            "sec-ch-device-memory": "8",
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
            "cookie": "_ga=GA1.1.270175629.1760787053; AMCV_D9F1E8835939B9FA0A495D19%40AdobeOrg=MCMID|00538279453514302291922673785949671761; lr_utm_campaign=(not set); lr_utm_medium=(none); lr_utm_source=(direct); _lr_geo_location_state=IL; _lr_geo_location=US; _gcl_au=1.1.1271374543.1760787063; _tt_enable_cookie=1; _ttp=01K7VHCTB416JB1GZE0051WHFK_.tt.1; _cls_v=dbc709dc-4cd1-4700-9335-2b88413a42cb; _cls_s=7ec82471-4a9c-403a-a7a1-92633f9d213c:0; session_blocked=true; s_fid=2141BE4938856553-0186D4D514548AC8; IR_gbd=stopandshop.com; _pin_unauth=dWlkPVlXTmxOR0ZoTURNdE9EQTBaaTAwTVRNeUxUZzFNVEV0TVRneFkySmpNekF5WmpreA; optimizelySession=0; QSI_HistorySession=https%3A%2F%2Fstopandshop.com%2Fsavings%2Fweekly-ad%2Fgrid-view~1760803481601; IR_PI=d3fb34dc-ac42-11f0-8f0d-d9d236812a8c%7C1760806345836; JSESSIONID=-invalid-; OptanonConsent=isGpcEnabled=0&datestamp=Sat+Oct+18+2025+23%3A12%3A08+GMT%2B0600+(Bangladesh+Standard+Time)&version=202505.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=https%3A%2F%2Fstopandshop.com%2Fsavings%2Fweekly-ad%2Fgrid-view&groups=BG87%3A1%2CC0004%3A1%2CC0005%3A1; _uetvid=eee53380ac1511f0878cdf0e87240bcc; s_sq=peapod.prism.prod%3D%2526c.%2526a.%2526activitymap.%2526page%253Dhttps%25253A%25252F%25252Fstopandshop.com%25252Fsavings%25252Fweekly-ad%25252Fgrid-view%2526link%253DShow%252520More%2526region%253Dpanel-grid-view%2526.activitymap%2526.a%2526.c%2526pid%253Dhttps%25253A%25252F%25252Fstopandshop.com%25252Fsavings%25252Fweekly-ad%25252Fgrid-view%2526oid%253DShow%252520More%2526oidt%253D3%2526ot%253DSUBMIT; kndctr_D9F1E8835939B9FA0A495D19_AdobeOrg_identity=CiYwMDUzODI3OTQ1MzUxNDMwMjI5MTkyMjY3Mzc4NTk0OTY3MTc2MVISCJaC2bifMxABGAEqA1ZBNjAA8AHkk_zrnzM=; kndctr_D9F1E8835939B9FA0A495D19_AdobeOrg_cluster=or2; __cf_bm=Ae6EzMhCo1pZ0dFjMSdbfspFJ4RR_HkpK0BKtGcLJPI-1760894615-1.0.1.1-6IGRz4KkUfpDmvKoV_SAa.rCEX4Vl.S_D3mDlCJ8qusBPcgD8_JocAH4lgASeUYU; cf_clearance=ZMCpr8QBTZfx4QsqASyyNOkxjsLQpN8JtKIoiwby_zk-1760894622-1.2.1.1-NgkCbSo3g6yfb88DAtyT1MSu56H110_YtTJ.YRIsExiSMItJn1lDhjPKY09jgjL0jgrHTCtMNdHW4u0jhJp_deFB_D6kT2qgsywcV2Haxj1WTTf6o5c8vtzFQ2AdFzUJHs8zR7_OT4Ojr8woQYCiyuh2nSMmqn36CUaXMkGBU6pY4JGGm4arRvSfRLDlJjthCjAQgMK1u3AyzbaBMQXLB7dOB15580CMduDXY4KS3Cs; ppdtk=LEDKb16MQKXfzY0hvU+pojAWkblfrN+YgUYtQ3sRTyREjZnm98NVIFXR3iaXebAN; _ga_DR8TKL09RW=GS2.1.s1760894582$o4$g1$t1760894676$j60$l0$h0; __cflb=04dToT5MPSLAttFqq2yLURsiREAHxT82zLFL5jjGCK; IR_10966=1760894677389%7C2193082%7C1760894677389%7C%7C; ttcsid_D182R9BC77U2P4BEHS7G=1760894677521::qVsxsrXqoCLSisxBLPog.4.1760894677522.0; ttcsid=1760894677520::FitUyPdyD8dB048bRBjm.4.1760894677522.0; ttcsid_CMO2NERC77UB6TL33JN0=1760894677520::9yCKJ9YvXw9J2_SslPiF.4.1760894677522.0; _dd_s=rum=0&expire=1760895573693; datadome=ELjR9vfHl3OwtNWDCLt~ftvLgpsfGpB8xv8TKyu33gOlN0J33c700xBTj775fZMl4W_Q5bzCh92kbPuS5tF8AsjTy7Xm3G~SHOdDiR8tgMrHXhKo_d17Air9Ja2q_N~H"
        }

        response = requests.post(url, json=payload, headers=headers, proxies=self.proxies)

        print(response.text)

def test():
    url = 'https://ipv4.icanhazip.com'
    proxies = {
        'http': PROXIES,
        'https': PROXIES
    }
    res = requests.get(url, proxies=proxies)
    print(res.text)

if __name__ == "__main__":
    # shop = ShopAndShop()
    # shop.get_results()
    test()