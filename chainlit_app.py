import chainlit as cl
import requests
import asyncio
import sys

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


# Backend FastAPI endpoint
BACKEND_URL = "http://127.0.0.1:8000/process/"

@cl.on_chat_start
async def start():
    await cl.Message(
        content="👋 Hi! I’m your Video Q&A Assistant.\n\n"
                "➡️ Upload a video file here and then ask me any question about it."
    ).send()


@cl.on_message
async def handle_message(message: cl.Message):
    """
    Handles both file uploads + user questions
    """
    try:
        # Check if user uploaded a file
        if message.elements:
            file_element = message.elements[0]

            # Store file in user session
            cl.user_session.set("video_path", file_element.path)
            cl.user_session.set("video_name", file_element.name)

            await cl.Message(
                content=f"📹 Got your video **{file_element.name}**!\n"
                        "Now ask me any question about it, or just say 'transcribe' to see the full transcript."
            ).send()
            return

        # If message is a question (no new file)
        question = message.content.strip()
        video_path = cl.user_session.get("video_path")
        video_name = cl.user_session.get("video_name")

        if not video_path:
            await cl.Message(
                content="⚠️ Please upload a video first before asking a question."
            ).send()
            return

        # Prepare request for backend
        files = {"file": (video_name, open(video_path, "rb"))}
        data = {"question": question}

        response = requests.post(BACKEND_URL, files=files, data=data)

        if response.status_code == 200:
            result = response.json()
            q = result.get("question", "Full Transcript")
            a = result.get("answer", "No answer returned.")

            await cl.Message(
                content=f"**Q:** {q}\n\n**A:** {a}"
            ).send()
        else:
            await cl.Message(content=f"❌ Backend error: {response.text}").send()

    except Exception as e:
        await cl.Message(content=f"🚨 Error: {str(e)}").send()