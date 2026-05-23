# Professional API Testing Workflow: Ollama Local API

Ollama allows us to run Large Language Models (LLMs) locally. By default, it exposes a REST API at `http://localhost:11434`. 
Before integrating it into Python, we test it in Postman.

## 1. The Target
We want to send a prompt to a local model (e.g., `llama3` or `mistral`) and get a generated response.
- **Endpoint:** `POST http://localhost:11434/api/generate`

## 2. Testing in Postman
1. **Method:** Set dropdown to `POST`. (Unlike our GitHub `GET` request, we are sending a "body" of data to the server).
2. **URL:** Paste `http://localhost:11434/api/generate`.
3. **Body:** Select the `Body` tab, choose `raw`, and select `JSON` from the dropdown.
4. Paste the following JSON payload:
   ```json
   {
       "model": "llama3",
       "prompt": "Why do I get a TypeError when adding an integer and a string in Python?",
       "stream": false
   }
   ```
   *Note: `stream: false` forces the API to wait and return the entire response at once, rather than sending it character-by-character like ChatGPT typing.*
5. **Click Send.**

## 3. Inspecting the Response
- **Status Code:** `200 OK`.
- **Body (JSON):**
  ```json
  {
      "model": "llama3",
      "created_at": "2023-11-09T21:00:00Z",
      "response": "In Python, integers and strings are fundamentally different data types. You cannot concatenate them directly...",
      "done": true
  }
  ```
  *Crucial Finding:* The text we actually care about is stored inside the `"response"` key!

## 4. Transition to Python
Now we know:
- We need `requests.post()` instead of `requests.get()`.
- We must pass a `json={...}` payload in our Python request.
- We must extract the final answer using `response.json().get("response")`.
