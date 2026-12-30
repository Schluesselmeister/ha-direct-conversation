#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 09:42:34 2026
"""
from __future__ import annotations
from .const import (
    LOGGER,
    PROVIDERS
    )

class ProviderModel(dict):
    """ Provides the model information in a common way. """
    
    def __init__(self, identifier, name) -> None:
        super().__init__(identifier=identifier, name=name)
        
    @property
    def id(self):
        return self["identifier"]

    @property
    def name(self):
        return self["name"]


class ProviderInfo(object):
    """Base class of the provider information. """

    def __init__(self, base_url, api_key) -> None:
        """Set the required field, which all provider infos have to provide"""
        self._base_url = base_url
        self._api_key = api_key
        
        self.query_model_url = None
        self.query_model_headers = None
        self.heart_beat_url = None
        self.heart_beat_headers = None
 
    def check_heart_beat(self, response) -> bool:
        pass
    def get_models(self, response) -> list(ProviderModel):
        pass
    def generate_conversation_request(self, model, session_id, message) -> dict :
        pass
 
    
    @staticmethod
    def get_provider(provider,base_url, api_key) -> ProviderInfo:
        """ Provide the correct provider wrapper class"""
        if provider == PROVIDERS.ANYTHINGLLM.value:
            return AnythingLLM(base_url, api_key)


        
class AnythingLLM(ProviderInfo):
    """ Information related to AnythingLLM. Workspaces are used to handle the conversation. """
    
    def __init__(self, base_url, api_key) -> None:
        super().__init__(base_url, api_key)
        
        self.query_model_url = f"{self._base_url}/api/v1/workspaces" 
        self.query_model_headers = {
            "Content-type": "application/json; charset=UTF-8",
            "Authorization": f"Bearer {self._api_key}",
            }
        self.heart_beat_url = f"{self._base_url}/api/v1/auth"
        self.heart_beat_headers = self.query_model_headers


        
    def check_heart_beat(self, response) -> bool:
        """ Check, if the connection can be established. """
        return bool(response["authenticated"])
        
    def get_models(self, response) -> list(ProviderModel):
        """ Create the list of possible models """
        retval = []
        for entry in response["workspaces"]:
            new_model = ProviderModel(entry["slug"], entry["name"])
            retval.append(new_model)
        return retval
        
    def generate_conversation_request(self, model, session_id, message) -> dict :
        """ Generate the conversation payload """        
        payload = {
            "message": message,
            "mode": "automatic",
            "reset": "false"    # Setting should be handled by the server.
        }        
        if session_id is not None:
            payload["sessionId"] = session_id

        request = {
            "url": f"{self._base_url}/api/v1/workspace/"+model.id+"/chat",
            "data": payload,
            "headers" : {
                "Content-type": "application/json; charset=UTF-8",
                "Authorization": f"Bearer {self._api_key}",
            }
        }

        return request

    def extract_message(self, response) -> str:
        """ Extract the message """
        if response["error"] is None:
            if response["type"] == "textResponse":
                message=response["textResponse"]
            else: 
                message = "This type of response is not supported: " + response["type"]
        else:
            message = "Error :" + response["error"]


        return message

class OpenWebUI(ProviderInfo):
    """ Information related to AnythingLLM. Workspaces are used to handle the conversation. """
    """ Not implemented yet. """
    
    def __init__(self, base_url, api_key) -> None:
        super().__init__(base_url, api_key)
        
        self.query_model_url = f"{self._base_url}/api/v1" 
        self.query_model_headers = {
            "Content-type": "application/json; charset=UTF-8",
            "Authorization": f"Bearer {self._api_key}",
            }
        self.heart_beat_url = f"{self._base_url}/health"
        self.heart_beat_headers = self.query_model_headers


        
    def check_heart_beat(self, response) -> bool:
        """ Check, if the connection can be established. """
        return bool(response["status"])
        
    def get_models(self, response) -> list(ProviderModel):
        """ Create the list of possible models """
        retval = []
        for entry in response["workspaces"]:
            new_model = ProviderModel(entry["slug"], entry["name"])
            retval.append(new_model)
        return retval
        
    def generate_conversation_request(self, model, session_id, message) -> dict :
        """ Generate the conversation payload """        
        payload = {
            "message": message,
            "mode": "automatic",
            "reset": "false"    # Setting should be handled by the server.
        }        
        if session_id is not None:
            payload["sessionId"] = session_id

        request = {
            "url": f"{self._base_url}/api/v1/workspace/"+model.id+"/chat",
            "data": payload,
            "headers" : {
                "Content-type": "application/json; charset=UTF-8",
                "Authorization": f"Bearer {self._api_key}",
            }
        }

        return request

    def extract_message(self, response) -> str:
        """ Extract the message """
        if response["error"] is None:
            if response["type"] == "textResponse":
                message=response["textResponse"]
            else: 
                message = "This type of response is not supported: " + response["type"]
        else:
            message = "Error :" + response["error"]


        return message

        
        
        
    