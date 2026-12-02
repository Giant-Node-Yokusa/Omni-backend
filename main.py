import flet as ft
import requests

BACKEND_URL = "https://onrender.com"

def main(page: ft.Page):
    page.title = "OmniAI Studio"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = "adaptive"
    page.padding = 20

    mode_dropdown = ft.Dropdown(
        label="Select AI Mind",
        value="First-Principles Problem Solver",
        options=[
            ft.dropdown.Option("First-Principles Problem Solver"),
            ft.dropdown.Option("App & Software Architect (Full Code)"),
            ft.dropdown.Option("Defensive Cybersecurity & Vulnerability Educator"),
            ft.dropdown.Option("Personal Strategy & Business Advisor"),
        ]
    )
    prompt_input = ft.TextField(
        label="Ask a complex problem or describe what to build...",
        multiline=True,
        min_lines=3
    )
    img_switch = ft.Switch(label="Generate Visual / UI Mockup", value=False)
    status = ft.Text("", color="amber")
    output_md = ft.Markdown("", selectable=True)
    output_img = ft.Image(visible=False, border_radius=10)
    audio_player = ft.Audio(autoplay=True)
    page.overlay.append(audio_player)

    def send_task(audio_path=None):
        if not prompt_input.value and not audio_path:
            status.value = "Please type a question or record your voice first."
            page.update()
            return

        status.value = "Thinking, researching & generating..."
        page.update()

        try:
            files = {"audio_file": open(audio_path, "rb")} if audio_path else None
            data = {
                "text_prompt": prompt_input.value or "",
                "mode": mode_dropdown.value,
                "include_image": str(img_switch.value).lower()
            }
            res = requests.post(BACKEND_URL, data=data, files=files, timeout=90).json()

            output_md.value = f"**Request:** {res.get('query', '')}\n\n{res.get('answer', '')}"
            
            if res.get("audio_base64"):
                audio_player.src_base64 = res["audio_base64"]
                audio_player.update()
                
            if res.get("image_base64"):
                output_img.src_base64 = res["image_base64"]
                output_img.visible = True
            else:
                output_img.visible = False

            status.value = "Done!"
        except Exception as e:
            status.value = f"Connection error: {e}"
        page.update()

    recorder = ft.AudioRecorder(
        audio_encoder=ft.AudioEncoder.AAC,
        on_state_changed=lambda e: send_task("voice.m4a") if e.data == "stopped" else None
    )
    page.overlay.append(recorder)

    page.add(
        ft.Text("OmniAI Studio", size=26, weight="bold"),
        mode_dropdown,
        prompt_input,
        img_switch,
        ft.Row([
            ft.ElevatedButton("Solve / Build", on_click=lambda _: send_task()),
            ft.ElevatedButton("Record Voice", on_click=lambda _: recorder.start_recording("voice.m4a")),
            ft.ElevatedButton("Stop & Send", on_click=lambda _: recorder.stop_recording()),
        ], wrap=True),
        status,
        output_img,
        output_md
    )

ft.app(target=main)
