from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    whatsapp_token: str = ""
    phone_number_id: str = ""
    waba_id: str = ""
    verify_token: str = "change_me"
    graph_version: str = "v21.0"
    demo_recipient: str = "917584908435"

    llm_api_key: str = ""
    llm_base_url: str = ""
    llm_model: str = ""

    twilio_account_sid: str = ""
    twilio_auth_token: str = ""
    twilio_from_number: str = ""


settings = Settings()
