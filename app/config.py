import os
import logging
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

logger = logging.getLogger(__name__)

class Settings:
    # OpenAI config
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

    # Deepgram config
    DEEPGRAM_API_KEY: str = os.getenv("DEEPGRAM_API_KEY", "")

    # ElevenLabs config
    ELEVENLABS_API_KEY: str = os.getenv("ELEVENLABS_API_KEY", "")
    VOICE_ID: str = os.getenv("VOICE_ID", "21m00Tcm4TlvDq8ikWAM")

    # Redis config
    REDIS_URL: str = os.getenv("REDIS_URL", "")

    # Webhook Base URL (exposed via ngrok or production host)
    BASE_URL: str = os.getenv("BASE_URL", "")

    # Restaurant metadata
    RESTAURANT_NAME: str = os.getenv("RESTAURANT_NAME", "Hot Chicken Co.")
    RESTAURANT_ADDRESS: str = os.getenv("RESTAURANT_ADDRESS", "240 US-130, Burlington, NJ 08016")
    RESTAURANT_HOURS: str = os.getenv("RESTAURANT_HOURS", "Sun-Thu 11am-12am, Fri-Sat 11am-1am")

    # Twilio Configuration
    TWILIO_ACCOUNT_SID: str = os.getenv("TWILIO_ACCOUNT_SID", "")
    TWILIO_AUTH_TOKEN: str = os.getenv("TWILIO_AUTH_TOKEN", "")
    TWILIO_FROM_NUMBER: str = os.getenv("TWILIO_FROM_NUMBER", "")
    TWILIO_TO_NUMBER: str = os.getenv("TWILIO_TO_NUMBER", "")

    # Vapi configurations
    VAPI_API_KEY: str = os.getenv("VAPI_API_KEY", "")
    VAPI_ASSISTANT_ID: str = os.getenv("VAPI_ASSISTANT_ID", "")
    VAPI_PHONE_NUMBER_ID: str = os.getenv("VAPI_PHONE_NUMBER_ID", "")

    def validate_keys(self) -> None:
        """
        Warns if crucial environment variables are missing.
        Does not crash the app to allow manual testing or partial setups.
        """
        missing_critical = []
        if not self.VAPI_API_KEY:
            missing_critical.append("VAPI_API_KEY")
        if not self.VAPI_ASSISTANT_ID:
            missing_critical.append("VAPI_ASSISTANT_ID")
        
        if missing_critical:
            logger.warning(
                f"⚠️ Missing critical environment variables for Vapi: {', '.join(missing_critical)}. "
                "Outbound calls and assistant configuration changes will not work."
            )

        missing_third_party = []
        if not self.OPENAI_API_KEY:
            missing_third_party.append("OPENAI_API_KEY")
        if not self.ELEVENLABS_API_KEY:
            missing_third_party.append("ELEVENLABS_API_KEY")
        
        if missing_third_party:
            logger.info(
                f"ℹ️ Missing third-party integrations: {', '.join(missing_third_party)}. "
                "Ensure these are configured directly in your Vapi Dashboard if they are not provided here."
            )

# Singleton settings object
settings = Settings()
settings.validate_keys()
