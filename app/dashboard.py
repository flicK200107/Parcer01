import gradio as gr
import requests
import json

API_URL = "http://api:8000"

def upload_file(file):
    files = {"file": open(file.name, "rb")}
    response = requests.post(f"{API_URL}/upload", files=files)
    return response.json()

def check_status(task_id):
    response = requests.get(f"{API_URL}/task/{task_id}")
    return response.json()

with gr.Blocks(title="NAI Apollo Exposure Parser Dashboard") as demo:
    gr.Markdown("# NAI Apollo Real Estate Exposure Parser")
    
    with gr.Tab("Upload"):
        file_input = gr.File(label="Upload Exposure (PDF/PPTX)")
        upload_button = gr.Button("Process Document")
        upload_output = gr.JSON(label="Upload Response")
        upload_button.click(upload_file, inputs=file_input, outputs=upload_output)
    
    with gr.Tab("Status"):
        task_id_input = gr.Textbox(label="Task ID")
        status_button = gr.Button("Check Status")
        status_output = gr.JSON(label="Task Result")
        status_button.click(check_status, inputs=task_id_input, outputs=status_output)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
