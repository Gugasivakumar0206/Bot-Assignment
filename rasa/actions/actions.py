from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import random


class ActionProvideCityInfo(Action):

    def name(self) -> Text:
        return "action_provide_city_info"

    def get_city_info(self, city: Text) -> Dict[Text, Any]:
        """Complete information for all 38 Tamil Nadu districts"""
        city_data = {
       "ariyalur": {
            "title": "Ariyalur - Land of Cement and Temples",
            "description": "Known for cement industries and historical temples from the Chola era.",
            "historical": "Part of the ancient Chola kingdom, famous for Gangaikonda Cholapuram Temple.",
            "attractions": ["Gangaikonda Cholapuram Temple", "Karaivetti Bird Sanctuary"],
            "famous_for": ["Cement production", "Chola architecture"],
            "best_time": "November to February",
        },
        "chengalpattu": {
            "title": "Chengalpattu - Gateway to Mahabalipuram",
            "description": "Known for historic temples and proximity to the Bay of Bengal.",
            "historical": "Part of Pallava dynasty region with cultural richness.",
            "attractions": ["Mahabalipuram Shore Temple", "Vedanthangal Bird Sanctuary"],
            "famous_for": ["Granite sculptures", "Tourism"],
            "best_time": "November to March",
        },
        "chennai": {
            "title": "Chennai - Capital City",
            "description": "The vibrant capital city known for its beaches and heritage.",
            "historical": "Founded in 1639 as Madras by the British; major cultural hub.",
            "attractions": ["Marina Beach", "Fort St. George", "Kapaleeshwarar Temple"],
            "famous_for": ["Classical arts", "Filter coffee", "Automobile industry"],
            "best_time": "November to February",
        },
        "coimbatore": {
            "title": "Coimbatore - Manchester of South India",
            "description": "Industrial and textile powerhouse surrounded by the Western Ghats.",
            "historical": "Flourished under Chera and Chola rule; key trade center.",
            "attractions": ["Marudhamalai Temple", "Isha Yoga Center", "Siruvani Falls"],
            "famous_for": ["Textiles", "Engineering", "Education"],
            "best_time": "October to March",
        },
        "cuddalore": {
            "title": "Cuddalore - Coastal Heritage Town",
            "description": "Known for beaches, temples, and historical monuments.",
            "historical": "One of the oldest ports of South India; key location for Cholas and British.",
            "attractions": ["Silver Beach", "Pataleeswarar Temple", "Fort St. David"],
            "famous_for": ["Beaches", "Cashew", "Fishing"],
            "best_time": "November to March",
        },
        "dharmapuri": {
            "title": "Dharmapuri - Mango and Waterfall District",
            "description": "Rich in mango orchards and natural beauty.",
            "historical": "Known for Hogenakkal Falls and ancient rock art.",
            "attractions": ["Hogenakkal Falls", "Theerthamalai Temple"],
            "famous_for": ["Mangoes", "Tourism"],
            "best_time": "August to February",
        },
        "dindigul": {
            "title": "Dindigul - Lock and Biryani City",
            "description": "Known for its locks, leather, and world-famous biryani.",
            "historical": "Home to Dindigul Fort, built by Madurai Nayaks.",
            "attractions": ["Dindigul Fort", "Sirumalai Hills", "Kodaikanal (nearby)"],
            "famous_for": ["Locks", "Biryani", "Tanneries"],
            "best_time": "October to February",
        },
        "erode": {
            "title": "Erode - Turmeric City",
            "description": "Agricultural and textile hub in Kongu Nadu.",
            "historical": "Known since Sangam age as Erodu, key center for trade.",
            "attractions": ["Bhavani Sangameshwarar Temple", "Vellode Bird Sanctuary"],
            "famous_for": ["Turmeric", "Textiles", "Handloom"],
            "best_time": "October to March",
        },
        "kallakurichi": {
            "title": "Kallakurichi - Land of Agriculture and Hills",
            "description": "Newly formed district known for lush farmlands and scenic hills.",
            "historical": "Part of Villupuram district before 2019; agriculturally rich.",
            "attractions": ["Kalrayan Hills", "Veeranarayanapuram Temple"],
            "famous_for": ["Millets", "Handicrafts", "Hill views"],
            "best_time": "October to February",
        },
        "kancheepuram": {
            "title": "Kanchipuram - City of Thousand Temples",
            "description": "Ancient temple city known for silk sarees and architecture.",
            "historical": "Capital of Pallava dynasty; major spiritual center.",
            "attractions": ["Ekambareswarar Temple", "Kamakshi Amman Temple", "Varadaraja Perumal Temple"],
            "famous_for": ["Silk sarees", "Temples", "Handicrafts"],
            "best_time": "November to February",
        },
        "kanyakumari": {
            "title": "Kanyakumari - Land’s End of India",
            "description": "Southern tip of India where three seas meet.",
            "historical": "Known for Vivekananda Rock and sunrise views.",
            "attractions": ["Vivekananda Rock", "Thiruvalluvar Statue", "Kanyakumari Temple"],
            "famous_for": ["Sunrise", "Seashell art", "Beaches"],
            "best_time": "October to March",
        },
        "karur": {
            "title": "Karur - Textile and Temple Town",
            "description": "Located on the banks of River Amaravathi; known for exports.",
            "historical": "Ancient capital of Chera dynasty.",
            "attractions": ["Kalyana Pasupatheeswarar Temple", "Mayanur Barrage"],
            "famous_for": ["Textile exports", "Handloom"],
            "best_time": "November to February",
        },
        "krishnagiri": {
            "title": "Krishnagiri - Mango Capital of Tamil Nadu",
            "description": "Known for mango cultivation and granite industry.",
            "historical": "Has megalithic sites and historic forts.",
            "attractions": ["Krishnagiri Dam", "Rayakottai Fort", "KRP Park"],
            "famous_for": ["Mangoes", "Granite", "Horticulture"],
            "best_time": "November to March",
        },
        "madurai": {
            "title": "Madurai - Athens of the East",
            "description": "Cultural capital with ancient temples and history.",
            "historical": "Oldest inhabited city in Tamil Nadu, Pandya capital.",
            "attractions": ["Meenakshi Temple", "Thirumalai Nayak Palace", "Gandhi Museum"],
            "famous_for": ["Meenakshi Temple", "Jigarthanda", "Festivals"],
            "best_time": "October to March",
        },
        "mayiladuthurai": {
            "title": "Mayiladuthurai - The Temple Town of Mayil",
            "description": "Newly formed district known for temples along the Cauvery River.",
            "historical": "Once part of Nagapattinam; famous for Mayuranathar Temple.",
            "attractions": ["Mayuranathar Temple", "Vaitheeswaran Koil", "Kuthalam Temple"],
            "famous_for": ["Temples", "Cultural heritage"],
            "best_time": "November to February",
        },
        "nagapattinam": {
            "title": "Nagapattinam - Coastal Port City",
            "description": "Historic port town with cultural and religious importance.",
            "historical": "Key Chola port with international trade links.",
            "attractions": ["Velankanni Basilica", "Nagore Dargah", "Sikkal Singaravelan Temple"],
            "famous_for": ["Fishing", "Pilgrimage", "Beaches"],
            "best_time": "November to February",
        },
        "namakkal": {
            "title": "Namakkal - Poultry and Transport Hub",
            "description": "Known for transport, education, and poultry industries.",
            "historical": "Linked to Namagiri Amman Temple and Namakkal Fort.",
            "attractions": ["Namakkal Fort", "Anjaneyar Temple"],
            "famous_for": ["Poultry", "Transport", "Education"],
            "best_time": "November to February",
        },
        "nilgiris": {
            "title": "The Nilgiris - Queen of Hills",
            "description": "Picturesque hill district with tea gardens and cool climate.",
            "historical": "Developed during British period as a hill station.",
            "attractions": ["Ooty", "Coonoor", "Wenlock Downs", "Mudumalai Sanctuary"],
            "famous_for": ["Tea", "Tourism", "Eucalyptus oil"],
            "best_time": "April to June & September to November",
        },
        "perambalur": {
            "title": "Perambalur - Land of Limestone",
            "description": "Known for limestone quarries and temples.",
            "historical": "Region of ancient Chola temples and architecture.",
            "attractions": ["Ranjankudi Fort", "Neyveli Temple"],
            "famous_for": ["Limestone", "Agriculture"],
            "best_time": "November to February",
        },
        "pudukkottai": {
            "title": "Pudukkottai - Historic Temple Region",
            "description": "Known for archaeological and temple heritage.",
            "historical": "Once a princely state; rich in monuments.",
            "attractions": ["Chithannavasal Cave", "Thirumayam Fort", "Avudaiyar Kovil"],
            "famous_for": ["Temples", "Caves", "Cultural heritage"],
            "best_time": "October to February",
        },
        "ramanathapuram": {
            "title": "Ramanathapuram - Gateway to Rameswaram",
            "description": "Coastal district known for pilgrimage tourism.",
            "historical": "Ancient kingdom of Sethupathis; has Rameswaram Temple.",
            "attractions": ["Ramanathaswamy Temple", "Dhanushkodi", "Pamban Bridge"],
            "famous_for": ["Temples", "Beaches", "Seafood"],
            "best_time": "October to April",
        },
        "ranipet": {
            "title": "Ranipet - Leather and Industry Hub",
            "description": "Industrial district famous for leather and tanneries.",
            "historical": "Separated from Vellore district in 2019.",
            "attractions": ["Melvisharam Leather Clusters", "Amirthi Forest"],
            "famous_for": ["Leather goods", "Industry"],
            "best_time": "November to February",
        },
        "salem": {
            "title": "Salem - Steel and Mango City",
            "description": "Industrial city with pleasant hills and cultural landmarks.",
            "historical": "Was part of the Chera dynasty; later under British rule.",
            "attractions": ["Yercaud Hills", "1008 Shiva Temple", "Kailasanathar Temple"],
            "famous_for": ["Steel", "Mangoes", "Textiles"],
            "best_time": "October to February",
        },
        "tenkasi": {
            "title": "Tenkasi - Gateway to Courtallam",
            "description": "Known for waterfalls, temples, and Western Ghats scenery.",
            "historical": "Formed from Tirunelveli district in 2019.",
            "attractions": ["Courtallam Falls", "Kasi Viswanathar Temple", "Five Falls"],
            "famous_for": ["Waterfalls", "Tourism"],
            "best_time": "June to September",
        },
        "thanjavur": {
            "title": "Thanjavur - Rice Bowl of Tamil Nadu",
            "description": "Famous for Brihadeeswarar Temple and Chola art.",
            "historical": "Capital of Cholas, UNESCO World Heritage site.",
            "attractions": ["Brihadeeswarar Temple", "Thanjavur Palace", "Saraswathi Mahal Library"],
            "famous_for": ["Tanjore Paintings", "Rice", "Art"],
            "best_time": "November to March",
        },
        "theni": {
            "title": "Theni - Gateway to Western Ghats",
            "description": "Known for scenic beauty, cardamom plantations, and waterfalls.",
            "historical": "Part of the Pandya kingdom; rich in agriculture.",
            "attractions": ["Suruli Falls", "Vaigai Dam", "Meghamalai Hills"],
            "famous_for": ["Cardamom", "Coconut", "Tourism"],
            "best_time": "October to February",
        },
        "thoothukudi": {
            "title": "Thoothukudi - Pearl City",
            "description": "Coastal city with port and pearl fishing history.",
            "historical": "Major port from Pandya period; developed during British era.",
            "attractions": ["Our Lady of Snows Basilica", "Harbour", "Tiruchendur Temple"],
            "famous_for": ["Salt", "Pearl fishing", "Seafood"],
            "best_time": "October to March",
        },
        "tiruchirappalli": {
            "title": "Tiruchirappalli - Rock Fort City",
            "description": "Cultural city known for temples and history.",
            "historical": "Chola dynasty stronghold, Carnatic War center.",
            "attractions": ["Rock Fort Temple", "Srirangam Temple", "Kallanai Dam"],
            "famous_for": ["Temples", "Education", "Handloom"],
            "best_time": "October to March",
        },
        "tirunelveli": {
            "title": "Tirunelveli - Halwa City",
            "description": "Historic city on the banks of Tamirabarani River.",
            "historical": "Ruled by Pandya kings; cultural and agricultural hub.",
            "attractions": ["Nellaiappar Temple", "Courtallam Falls"],
            "famous_for": ["Halwa", "Textiles", "Temples"],
            "best_time": "October to February",
        },
        "tirupattur": {
            "title": "Tirupattur - Sandalwood and Spice Town",
            "description": "Known for spice trade and green landscapes.",
            "historical": "Separated from Vellore in 2019; ancient trade center.",
            "attractions": ["Yelagiri Hills", "Jalagamparai Waterfalls"],
            "famous_for": ["Sandalwood", "Spices", "Agriculture"],
            "best_time": "October to February",
        },
        "thiruvarur": {
    "title": "Thiruvarur - Land of Temples and Music",
    "description": "A district known for its rich temple heritage and contribution to classical music.",
    "historical": "Birthplace of Carnatic music legends like Thyagaraja, Muthuswami Dikshitar, and Syama Sastri — the Trinity of Carnatic Music.",
    "attractions": ["Thyagaraja Temple", "Vedanayagam Pillai House", "Kamala Narayana Temple"],
    "famous_for": ["Temples", "Carnatic music", "Cultural festivals"],
    "best_time": "November to March",
},

        "tiruppur": {
            "title": "Tiruppur - Knitwear Capital of India",
            "description": "Textile and garment export hub of Tamil Nadu.",
            "historical": "Part of Kongu Nadu; evolved into an industrial hub.",
            "attractions": ["Avinashi Temple", "Amaravathi Dam"],
            "famous_for": ["Knitwear", "Garments", "Textile exports"],
            "best_time": "November to February",
        },
        "tiruvallur": {
            "title": "Tiruvallur - Temple and Industrial District",
            "description": "Close to Chennai, blend of tradition and industry.",
            "historical": "Named after Veeraraghava Perumal Temple.",
            "attractions": ["Poondi Reservoir", "Pulicat Lake"],
            "famous_for": ["Temples", "Automobile industries"],
            "best_time": "November to February",
        },
        "tiruvannamalai": {
            "title": "Tiruvannamalai - Temple Town",
            "description": "Spiritual center known for Arunachaleswarar Temple.",
            "historical": "Sacred hill associated with fire element of Shiva.",
            "attractions": ["Arunachaleswarar Temple", "Girivalam Path"],
            "famous_for": ["Spiritual tourism", "Ashrams"],
            "best_time": "November to March",
        },
        "vellore": {
            "title": "Vellore - Fort City",
            "description": "Historic city known for Vellore Fort and medical college.",
            "historical": "Vellore Fort was built by Vijayanagar kings.",
            "attractions": ["Vellore Fort", "Golden Temple (Sripuram)"],
            "famous_for": ["Medical education", "Leather goods"],
            "best_time": "November to February",
        },
        "villupuram": {
            "title": "Villupuram - Heritage and Temples",
            "description": "Known for ancient temples and connection to Gingee Fort.",
            "historical": "Once ruled by Cholas, Vijayanagar kings, and French.",
            "attractions": ["Gingee Fort", "Thiruvakkarai Fossil Wood Park"],
            "famous_for": ["Temples", "Cashew", "Agriculture"],
            "best_time": "November to February",
        },
      "virudhunagar": {
                "title": "Virudhunagar - Industrial Heartland",
                "description": "Famous for fireworks, match factories, and printing industry.",
                "historical": "Birthplace of freedom fighter K. Kamaraj.",
                "attractions": ["Ayyanar Falls", "Srivilliputhur Temple"],
                "famous_for": ["Fireworks", "Printing", "Matchsticks"],
                "best_time": "October to February",
            },
        }
    
        return city_data.get(city)
    
    def get_all_districts(self) -> List[Text]:
        """Return a list of all Tamil Nadu district names"""
        return [
            "ariyalur", "chengalpattu", "chennai", "coimbatore", "cuddalore",
            "dharmapuri", "dindigul", "erode", "kallakurichi", "kancheepuram",
            "kanyakumari", "karur", "krishnagiri", "madurai", "mayiladuthurai",
            "nagapattinam", "namakkal", "nilgiris", "perambalur", "pudukkottai",
            "ramanathapuram", "ranipet", "salem", "tenkasi", "thanjavur",
            "theni", "thoothukudi", "tiruchirappalli", "tirunelveli",
            "tirupattur", "tiruppur", "tiruvallur", "tiruvannamalai",
            "vellore", "villupuram", "virudhunagar"
        ]

    def get_random_district_info(self) -> Dict[Text, Any]:
        """Return info about a random Tamil Nadu district"""
        districts = self.get_all_districts()
        random_city = random.choice(districts)
        return self.get_city_info(random_city)


class ActionGetDistrictInfo(Action):

    def name(self) -> Text:
        return "action_get_district_info"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]):
        city = tracker.get_slot("district")

        if not city:
            dispatcher.utter_message(text="Please tell me which district you’d like to know about.")
            return []

        city = city.lower()
        info = ActionProvideCityInfo().get_city_info(city)

        if info:
            msg = (
                f"**{info['title']}**\n\n"
                f"{info['description']}\n\n"
                f"📜 *History:* {info['historical']}\n\n"
                f"📍 *Top Attractions:* {', '.join(info['attractions'])}\n"
                f"🌟 *Famous For:* {', '.join(info['famous_for'])}\n"
                f"🕒 *Best Time to Visit:* {info['best_time']}"
            )
        else:
            msg = f"Sorry, I don’t have details about {city.title()} yet."

        dispatcher.utter_message(text=msg)
        return []


class ActionSuggestRandomDistrict(Action):

    def name(self) -> Text:
        return "action_suggest_random_district"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]):
        info = ActionProvideCityInfo().get_random_district_info()

        if info:
            msg = (
                f"Here's a place you might like to explore!\n\n"
                f"**{info['title']}**\n\n"
                f"{info['description']}\n\n"
                f"📍 *Top Attractions:* {', '.join(info['attractions'])}\n"
                f"🌟 *Famous For:* {', '.join(info['famous_for'])}\n"
                f"🕒 *Best Time to Visit:* {info['best_time']}"
            )
        else:
            msg = "Sorry, I couldn’t pick a district right now."

        dispatcher.utter_message(text=msg)
        return []
