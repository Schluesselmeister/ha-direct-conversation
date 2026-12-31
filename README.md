[![GitHub Release](https://img.shields.io/github/release/Schluesselmeister/ha-direct-conversation.svg?style=flat-square)](https://github.com/Schluesselmeister/ha-direct-conversation/releases)
[![Downloads](https://img.shields.io/github/downloads/Schluesselmeister/ha-direct-conversation/total?style=flat-square)](https://github.com/Schluesselmeister/ha-direct-conversation/releases)
[![Build Status](https://img.shields.io/github/actions/workflow/status/TheRealPSV/ha-direct-conversation/validate.yml?style=flat-square)](https://github.com/Schluesselmeister/ha-direct-conversation/actions/workflows/validate.yml)
[![License](https://img.shields.io/github/license/Schluesselmeister/ha-direct-conversation.svg?style=flat-square)](LICENSE)
[![hacs](https://img.shields.io/badge/HACS-default-blue.svg?style=flat-square)](https://hacs.xyz)

# Direct Conversation

This integration is based on the HA-OpenWebUI Conversation integration done by TheRealPSV (https://github.com/TheRealPSV/ha-openwebui-conversation). 

It implements a direct conversation with LLM providers like OpenWebUI and AnythingLLM. The main idea is to use e.g. workspace settings of the provider including promps, skills, MCP etc.

## Current state for OpenWebUI:
TBD

## Current state for AnythingLLM:
A first "working" version is available:
- A workspace has to be created with the to be used settings.
- The ID of the workspace is used to connect via the REST API to the workspace itself. The OpenAI or Ollama API is not used.
- A MCP connection to HA has to be established (Agent Skills)
- Connect the integration to AnythingLLM using the server adress and a created API key (the key can be generated under "Tools"->"Developer API").
- The session ID should be used.

The chat history is not transmitted as that shall also be handled on server side.

Work in Progress.


***

[openwebui]: https://openwebui.com/
[sentence-trigger]: https://www.home-assistant.io/docs/automation/trigger/#sentence-trigger
[hass-ollama-conversation]: https://github.com/ej52/hass-ollama-conversation/
[fallback-conversation-agent]: https://github.com/m50/ha-fallback-conversation
[lang-codes]: https://developers.home-assistant.io/docs/voice/intent-recognition/supported-languages/
[openwebui-search]: https://docs.openwebui.com/category/web-search
[ai-suggestions]: https://www.home-assistant.io/blog/2025/09/11/ai-in-home-assistant/
[ai-task-generate-data]: https://www.home-assistant.io/actions/ai_task.generate_data/
