from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
    model_config=SettingsConfigDict(env_file=".env",extra="ignore")
    llm_model:str="gpt-4.1"; aep_base_url:str="https://platform.adobe.io"
    aep_access_token:str=""; aep_api_key:str=""; aep_org_id:str=""; aep_sandbox:str="prod"
settings=Settings()
