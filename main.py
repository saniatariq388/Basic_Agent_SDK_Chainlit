import os
# os main.py ki file ko operating system ban kr kis bhi file sy kuch bhi la sakhta hai
#kioun ky yeh file module hoty h
# uv add python-dotenv
# uv add openai-agents
# uv add chainlit
from dotenv import load_dotenv
from agents import Agent, OpenAIChatCompletionsModel, AsyncOpenAI, Runner , set_tracing_disabled
import chainlit as cl



load_dotenv()

set_tracing_disabled(disabled=True)

OPEN_ROUTER_API_KEY = os.getenv("OPEN_ROUTER_API_KEY")

#----------------------history--------------
# openai_api >>> chat completion api
history = []
#----------------------------AGENTS---------------
#  agent sdk jo module h agent ki class waha sy arahi h  
# role :user jo question kr raha h
# role: assistant / system jo jawab dy ra means agents
# 



client = AsyncOpenAI(
    api_key=OPEN_ROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
)


agent = Agent(
    model=OpenAIChatCompletionsModel(model="deepseek/deepseek-chat-v3-0324:free",openai_client=client),
    name="my_agent",
    instructions="You are a helpful assistant.",
)




#--------------------------------runner-------------
# chainlit decorator 
# active virtual environment for chainlit ko run ky liay  .venv\Scripts\activate
# chainlit run main.py -w (for hot reload)
# env ko load kry ga or server bhi chay ga
# message jb dy gy ui pr to ans terminal pr dy ga 
# run_sync syncronous chalta h  jab aik agent task karta h to wo process ko rokta h jab tak llm jawab na la day
# syncronous foran halta line by line     >>>>>>   nadra line by  line
# asyncronous wait karta jo pehly ata wo load hojata set time out   >>>>   olympic race 
#  sync >>>  run_sync  bolta pehly mere suno us ka jawab do phr kahin or jana
# async hai >>>  run bolta h ky mere bh uski bhi sonu jis ka jawab pehly ay jawab do 
# run_streamed  >>> thori thori lines nazar ati jo likhta rehta agr 100 lines likhway to   >>>  chatgpt reply
# .send     humain screen pr reply daita
# cl.Message ki class ui pr message ka reply bhaijta
# memory ni hoty to khud sy memory dy gy ky data yaad rakhy



@cl.on_message
async def main(message: cl.Message):
   ui_question = message.content
   # send this to agent
   history.append({"role": "user", "content": ui_question})
   res = Runner.run_sync(agent, history)
   history.append({"role": "assistant", "content": res.final_output})
   print(f"😁 Res:", res.final_output)


   await cl.Message(content=res.final_output).send()