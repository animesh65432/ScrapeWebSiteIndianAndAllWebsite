from dotenv import load_dotenv
import os

load_dotenv()

NORTH_INDIA = {
    "Delhi": [
        "https://delhi.gov.in/notice-board/notifications",
        "https://dsssb.delhi.gov.in/notifications",
        "https://home.delhi.gov.in/notifications",
        "https://socialwelfare.delhi.gov.in/notifications",
        "https://health.delhi.gov.in/notifications",
        "https://ard.delhi.gov.in/notifications",
        "https://delhi.gov.in/recruitment"
    ],
    "HimachalPradesh": [
        "http://himachalpr.gov.in/pressrelease.aspx",
        "https://hprca.hp.gov.in/latest-notifications",
    ],
    "JammuAndKashmir": [
        "https://home.jk.gov.in/notifications.html",
        "https://jkssb.nic.in/Advertisement.html",
        "https://jakemp.nic.in/"
    ],
    "Punjab": [
        "https://punjab.gov.in/impnotifications/",
        "https://punjab.gov.in/recruitments/",
        "https://ppsc.gov.in/",
        "https://transport.punjab.gov.in/en/whats-new/"
    ],
    "Haryana": [
        "https://csharyana.gov.in/latestnew",
        "https://haryanahealth.gov.in/notice-category/recruitments/",
        "https://haryanapolice.gov.in/PressRelease",
        "https://ulbharyana.gov.in/Home/CitizenCorner"
    ],
    "UttarPradesh": [
        "https://uppsc.up.nic.in/",
        "https://uppsc.up.nic.in/FooterPages/Upcoming-Exams",
        "https://dgmh.up.gov.in/en/DetailsLatestNews"

    ],
    "Uttarakhand": [
        "https://governoruk.gov.in/category/press-release/",
        "https://sssc.uk.gov.in/document-category/recuritment-notification/",
        "https://psc.uk.gov.in/candidate-corner/recruitment",
        "https://psc.uk.gov.in/"
    ],
    "Chandigarh": [
        "https://chandigarh.gov.in/whatsnew",
        "https://chandigarh.gov.in/recruitment",
        "https://chdpr.gov.in/pages/press"
    ]
}

SOUTH_INDIA = {
    "Karnataka": [
        "https://kpsconline.karnataka.gov.in/Notification/LandingPageNotificationslist",
        "https://varthe.karnataka.gov.in/news",
        "https://gst.karnataka.gov.in/OtherNotifications.aspx",
        "https://kseab.karnataka.gov.in/173/SSLC%20Circular/en",
        "https://kseab.karnataka.gov.in/172/SSLC%20Notification/en",
        "https://dtek.karnataka.gov.in/72/departmental-circulars/en",
    ],
    "Kerala": {
        "https://kerala.gov.in/newsandannouncements",
        "https://www.keralapsc.gov.in/examination-notification",
        "https://www.keralapsc.gov.in/notifications",
        "https://www.keralapsc.gov.in/latest",
        "https://www.keralapsc.gov.in/result-notifications?tid=All&page=1",
        "https://etenders.kerala.gov.in/nicgep/app?component=clear&page=FrontEndLatestActiveTenders&service=direct"
    },
    "TamilNadu": {
        "https://www.tn.gov.in/press_release.php",
        "https://www.tn.gov.in/go.php?dep_id=OQ==&year=MjAyNg==",
        "https://www.tnpsc.gov.in/English/press_releases.aspx",
        "https://tntenders.gov.in/",
        "https://trb.tn.gov.in/notification.php",
        "https://tcp.tn.gov.in/gos"
    },
    "Telangana": {
        "https://www.telangana.gov.in/news",
        "https://tnpsc.gov.in/English/press_releases.aspx",
    },
    "AndhraPradesh": {
        "https://goir.ap.gov.in",
        "https://portal-psc.ap.gov.in/HomePages/RecruitmentNotifications",
        "https://portal-psc.ap.gov.in/Announcements",
    },
    "Puducherry": {
        "https://www.py.gov.in/whats-new",
        "https://www.py.gov.in/gos-and-notification",
        "https://www.py.gov.in/recruitment",
        "https://www.py.gov.in/archive-recruitment",
        "https://dpar.py.gov.in/Scroll.htm",
    },
    "Lakshadweep": {
        "https://lakshadweep.gov.in/notifications/",
    },
    "AndamanAndNicobar": {
        "https://andamannicobar.gov.in/vacancy_all",
        "https://andamannicobar.gov.in/Ann_all",
    },
}
EAST_INDIA = {
    "WestBengal": {
        "https://home.wb.gov.in/notification",
        "https://par.wb.gov.in/downloads.php",
    },
    "Odisha": {
        "https://home.odisha.gov.in/notifications/home-office-order",
    },
    "Jharkhand": {
        "https://jharkhand.gov.in/Home/DocumentList?doctype=eccbc87e4b5ce2fe28308fd9f2a7baf3&subdoctype=1679091c5a880faf6fb5e6087eb1b2dc",
    },

    "Bihar": {
        "https://governor.bih.nic.in/press-release/",
        "https://betastate.bihar.gov.in/iprdwebsite/DyPageView?PageTitleID=1571",
    },
    "Sikkim": {
        "https://www.sikkim.gov.in/media/notification-circular",
    },
}

NORTHEAST_INDIA = {
    "Assam": {
        "https://assam.gov.in/latest-updates-list-page",
        "https://apscrecruitment.in/#/auth/landing"
    },
    "ArunachalPradesh": {
        "https://arunachalpradesh.gov.in/advertiesment-notice.php",
        "https://arunachalipr.gov.in/press-releases?page=4"
    },
    "Manipur": {
        "https://imphalwest.nic.in/document-category/homepage-notification",
        "https://mpscmanipur.gov.in/whats_new.html"
    },
    "Meghalaya": {
    },
    "Mizoram": {
        "https://dipr.mizoram.gov.in/posts",
        "https://mpsc.mizoram.gov.in/page/advertisement-2026-2027",
    },
    "Nagaland": {
        "https://nagaland.gov.in/news",
        "https://npsc.nagaland.gov.in/latest-updates"
    },
    "Sikkim": {
        "https://www.sikkim.gov.in/media/news-announcement",
        "https://www.spscskm.gov.in/"
    },
    "Tripura": {
        "https://tpsc.tripura.gov.in/",
        "https://ica.tripura.gov.in/press-release"
    },
}

WEST_INDIA = {
    "Goa": {
       "https://www.goa.gov.in/citizen/recruitment/",
       "https://infotech.goa.gov.in/announcements",
       "https://www.gbshse.in/#/announcements"
    },
    "Gujarat": {
        "https://gad.gujarat.gov.in/personnel/notifications.htm",
        "https://gpsc.gujarat.gov.in/dashboard?stage=Advertisement"
    },
    "Maharashtra": {
        "https://mpsc.gov.in/announcement_and_circular/4",
        "https://mpsc.gov.in/adv_notification/8",
    },
    "Rajasthan": {
        "https://rpsc.rajasthan.gov.in/news",
        "https://dipr.rajasthan.gov.in/press-release-list/85"
    },
}

CENTRAL_INDIA = {
    "MadhyaPradesh": {
    },
    "Chhattisgarh": {
        "https://cgstate.gov.in/en/all-notification?keyword=&dept=0&nType=0",
    },
}

config = {
    "WestBengal": "https://cm.wb.gov.in/ncmo/Public/News.aspx",
    "Assam": "https://assam.gov.in/latest-updates-list-page",
    "Goa": "https://dip.goa.gov.in/latest-press-release",
    "Bihar": "https://governor.bih.nic.in/press-release",
    "Dehli": "https://delhi.gov.in/notice-board/notifications",
    "HimachalPradesh": "http://himachalpr.gov.in/pressrelease.aspx",
    "Chhattisgarh" :"https://cgstate.gov.in/en/all-notification?keyword=&dept=0&nType=0",
    "JammuAndKashmir":"https://home.jk.gov.in/notifications.html",
    "jharkhand": "https://jharkhand.gov.in/Home/DocumentList?doctype=eccbc87e4b5ce2fe28308fd9f2a7baf3&subdoctype=1679091c5a880faf6fb5e6087eb1b2dc",
    "Karnataka": "https://egovernance.karnataka.gov.in/19/GOVERNMENT%20ORDERS%20%20AND%20CIRCULARS/en",
    "Kerala":"https://kerala.gov.in/newsandannouncements",
    "Ladakh": "https://ladakh.gov.in",
    "MadhyaPradesh": "https://mp.gov.in/news-details",
    "Maharashtra": "https://rajbhavan-maharashtra.gov.in/en/category/press-release",
    "Manipur": "https://imphalwest.nic.in/document-category/homepage-notification",
    "Meghalaya": "https://www.meghalaya.gov.in/notifications",
    "Mizoram": "https://dipr.mizoram.gov.in/posts",
    "Nagaland" :"https://nagaland.gov.in/news",
    "Odisha": "https://home.odisha.gov.in/notifications/home-office-order",
    "Puducherry": "https://www.py.gov.in/gos-and-notification",
    "Punjab": "https://punjab.gov.in/impnotifications",
    "Rajasthan": "https://dipr.rajasthan.gov.in/press-release-list/85",
    "Sikkim": "https://www.sikkim.gov.in/media/news-announcement",
    "TamilNadu" : "https://www.tn.gov.in/press_release.php",
    "Telangana":"https://www.telangana.gov.in/news",
    "Tripura":"https://tripura.gov.in/notifications",
    "UttarPradesh":"https://information.up.gov.in/en/hi-other-information-new.aspx",
    "Uttarakhand": "https://governoruk.gov.in/category/press-release",
    "Gujarat" : "https://gad.gujarat.gov.in/personnel/notifications.htm",
    "Haryana":"https://csharyana.gov.in/en-us/LatestNew#google_vignette",
    "AndamanNicobarIslands" :"https://zpsa.andamannicobar.gov.in/Ann_all.php",
    "Chandigarh":"https://chandigarh.gov.in/news-press-releases",
    "DadraandNagarHaveliDamanDiu":"https://ddd.gov.in/document-category/latest-updates",
    "Lakshadweep":"https://lakshadweep.gov.in/notice_category/circulars/",
    "Arunachalpradesh":"https://arunachalpradesh.gov.in/advertiesment-notice.php",
    "Andhrapradesh":"https://goir.ap.gov.in",
    "IndianGovtAnnouncement": "https://www.pib.gov.in/Allrel.aspx",
    "GROQ_API_KEY": os.getenv("GROQ_API_KEY"),
    "GEMINI_API_KEY" : os.getenv("GEMINI_API_KEY"),
    "MONGODB_URI": os.getenv("MONGODB_URI"),
    "CLOUDFARE_MODEL_ACCOUNT_ID" : os.getenv("CLOUDFARE_MODEL_ACCOUNT_ID"),
    "CLOUDFARE_MODEL_API_TOKEN" : os.getenv("CLOUDFARE_MODEL_API_TOKEN"),
    "SECOND_CLOUDFARE_MODEL_ACCOUNT_ID" : os.getenv("SECOND_CLOUDFARE_MODEL_ACCOUNT_ID"),
    "SECOND_CLOUDFARE_MODEL_API_TOKEN" : os.getenv("SECOND_CLOUDFARE_MODEL_API_TOKEN")
}
