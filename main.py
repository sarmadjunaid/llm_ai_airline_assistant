from view import ChatView


if __name__ == "__main__":
    system_message = "You are a helpful assistant"
    chat_view = ChatView()
    chat_view.get_view(system_message).launch()

    