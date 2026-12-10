#List of Trusted domains of medical, research, and healthcare organizations
#I added these domains to recognize senders from known medical institutions.
KNOWN_MEDICAL_DOMAINS = { "government_health": [ "sante.gov.dz", "nih.gov", "cdc.gov", "fda.gov", "nhs.uk", "ema.europa.eu" ],
"research_and_universities": [
    "ncbi.nlm.nih.gov",
    "harvard.edu",
    "ox.ac.uk",
    "nature.com",
    "thelancet.com"
],

"hospitals_and_healthcare": [
    "mayoclinic.org",
    "clevelandclinic.org",
    "hopkinsmedicine.org",
    "massgeneral.org",
    "stanfordhealthcare.org"
],

"healthcare_technology": [
    "epic.com",
    "meditech.com",
    "philips.com",
    "siemens-healthineers.com",
    "gehealthcare.com",
    "dedalus.com"
],

"international_organizations": [
    "who.int",
    "unicef.org",
    "un.org",
    "icrc.org",
    "msf.org"
]
}
#List of Common free email services
# I included these providers because they are not official institutional domains.
#However, using a free email address does not automatically mean phishing.
FREE_EMAIL_PROVIDERS = [ 
    "gmail.com",
    "yahoo.com",
   "outlook.com", 
  "hotmail.com",
 "icloud.com" ]

#List of Fictional hospital domains created for testing the detector
#These domains are examples and do not represent real hospitals.
FICTIONAL_HOSPITALS = [ "CHUsetif-hospital.example",  "setifchu-clinic.example", "private-hospital.example" ]

#Function to analyze the sender's email address
def sender_detection(sender_email):
    sender_email = sender_email.strip().lower()   
    #Email Validation
    if sender_email.count("@") != 1 :
        return "Invalid email format. Please enter a valid email address."
    
    local_part, domain = sender_email.split("@")
    if not local_part or not domain or "." not in domain:
       return "Invalid email format. Please enter a valid email address."
    
    #extrat the domain
    domain = sender_email.split("@")[-1]
   # check if the domian in KNOWN MEDICAL DOMAINS
    for category, domains in KNOWN_MEDICAL_DOMAINS.items():
        if domain in domains:
            score = 0
            justification = "The sender domain belongs to a recognized medical organization."
            return score, justification
    #Check fictional hospitals
    if domain in FICTIONAL_HOSPITALS:
          score = 0 
          justification = "The sender belongs to a fictional hospital used for testing." 
          return score, justification
   #Check free email providers
    if domain in FREE_EMAIL_PROVIDERS: 
     score = 1 
     justification = "The sender uses a free email provider." 
     return score, justification
    #Unknown domain
    score = 2
    justification = "The sender domai is unknown and requires verification."
    return score,justification