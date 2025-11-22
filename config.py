# config.py
import os

# Token du bot (depuis les variables d'environnement)
TOKEN = os.getenv("TOKEN", "")

# Liste des IDs des canaux obligatoires
REQUIRED_CHANNELS_STR = os.getenv("REQUIRED_CHANNELS", "")
REQUIRED_CHANNELS = [int(x.strip()) for x in REQUIRED_CHANNELS_STR.split(",")
   
]

#messages
NOT_JOINED_MSG = (
    "👋 Hello {user_name}!\n"
    "To join our group, could you please subscribe to the following channel(s) first:\n"
    "{channels}\n\n"
    "Once you've joined, please request access again. Thank you!"
)

WELCOME_MSG = "🎉 Welcome {user_name}! Great to have you with us!"
