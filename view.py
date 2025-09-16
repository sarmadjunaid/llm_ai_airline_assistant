import gradio as gr
from agent import Agent

class ChatView:

    @staticmethod
    def get_view(system_message):
        return gr.ChatInterface(
            fn=Agent(system_message).chat,
            type="messages"
        )