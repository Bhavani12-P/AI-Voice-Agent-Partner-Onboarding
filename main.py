from fastapi import FastAPI, Response, Form
from twilio.twiml.voice_response import VoiceResponse, Gather

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Krishi-Mitra AI Voice Agent is Live"}

@app.post("/voice")
async def handle_voice():
    """Initial greeting and data gathering."""
    response = VoiceResponse()
    
    # Using 'Gather' to capture speech in Kannada or English
    gather = Gather(input='speech', action='/process_lead', language='kn-IN') 
    gather.say("Namaskara! Welcome to Krishi-Mitra AI. Please tell us your business name and the products you sell to start your partnership.")
    response.append(gather)
    
    # Fallback if no speech is detected
    response.say("We didn't hear anything. Please stay on the line or call back later.")
    return Response(content=str(response), media_type="application/xml")

@app.post("/process_lead")
async def process_lead(SpeechResult: str = Form(None)):
    """Processes the captured speech to convert the lead."""
    response = VoiceResponse()
    
    if SpeechResult:
        # Here, the AI would normally analyze the SpeechResult to qualify the lead
        print(f"New Partner Lead Captured: {SpeechResult}")
        response.say(f"Thank you for your interest in joining the Karnataka Commerce network. We have recorded your business as {SpeechResult}. An officer will contact you within 24 hours.")
    else:
        response.say("I'm sorry, I couldn't understand that. Please visit our website for manual registration.")
        
    return Response(content=str(response), media_type="application/xml")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
