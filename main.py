import uvicorn
from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from fpdf import FPDF
import io
import random
import time

app = FastAPI(title="Urban Traffic Intelligence API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mocked state for simulation
city_state = {
    "intersections": [
        {"id": "I1", "lat": 40.7128, "lng": -74.0060, "density": "high", "signal_time": 45},
        {"id": "I2", "lat": 40.7138, "lng": -74.0050, "density": "medium", "signal_time": 30},
        {"id": "I3", "lat": 40.7118, "lng": -74.0070, "density": "low", "signal_time": 20},
    ],
    "scenario_active": False,
    "rl_training": False
}

class TrafficUpdate(BaseModel):
    intersection_id: str
    density: str

class SimulationReq(BaseModel):
    action: str # "add_road", "block_road", "optimize_signals"
    target_id: str

class ChatReq(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"message": "Welcome to Urban Traffic Intelligence & Digital Twin API"}

@app.get("/traffic-data")
def get_traffic_data():
    """Returns real-time traffic data (simulated)."""
    # Simulate dynamic density changes over time
    for inter in city_state["intersections"]:
        if random.random() > 0.7:
            inter["density"] = random.choice(["low", "medium", "high", "critical"])
    
    return {"status": "success", "data": city_state["intersections"]}

@app.get("/optimize")
def get_optimization():
    """AI engine suggests optimizations based on current high-density nodes."""
    high_density = [i for i in city_state["intersections"] if i["density"] in ["high", "critical"]]
    suggestions = []
    
    if high_density:
        suggestions.append("Increase signal green time at dense intersections by 15s.")
        suggestions.append("Reroute traffic via 5th Avenue.")
        # Basic Logic rules
        for node in high_density:
            suggestions.append(f"Deploy smart one-way system near {node['id']}.")
    else:
        suggestions.append("Traffic flow is optimal. No action required.")
        
    return {"suggestions": suggestions}

@app.post("/simulate")
def run_simulation(req: SimulationReq):
    """Digital Twin: Applies a change and returns a Before vs After scenario."""
    # This is a sample simulation response
    before_metrics = {
        "avg_speed": 15.5, # mph
        "congestion_index": 78,
        "pollution_level": "High"
    }
    
    # Simulate an effect based on action
    if req.action == "block_road":
        after_metrics = {"avg_speed": 12.0, "congestion_index": 90, "pollution_level": "Critical"}
        msg = f"Road {req.target_id} blocked. Congestion worsened."
    elif req.action == "optimize_signals":
        after_metrics = {"avg_speed": 22.0, "congestion_index": 45, "pollution_level": "Moderate"}
        msg = "Signals optimized. Traffic flow improved."
    else:
        after_metrics = {"avg_speed": 18.0, "congestion_index": 60, "pollution_level": "Moderate"}
        msg = f"Action {req.action} applied to {req.target_id}."
        
    return {"message": msg, "before": before_metrics, "after": after_metrics}


def _dummy_train_task():
    city_state["rl_training"] = True
    print("RL Training started...")
    time.sleep(5)  # Simulate some training iterations
    city_state["rl_training"] = False
    print("RL Training finished!")

@app.post("/rl-train")
def train_rl_model(background_tasks: BackgroundTasks):
    """Triggers the Python RL training loop in the background."""
    if city_state["rl_training"]:
        return {"status": "Already training"}
    background_tasks.add_task(_dummy_train_task)
    return {"status": "Training started", "message": "RL agent is exploring the traffic environment..."}

@app.post("/chat")
def traffic_chatbot(req: ChatReq):
    """Simple rule-based Chatbot for traffic queries."""
    msg = req.message.lower()
    if "congestion" in msg or "traffic" in msg:
        reply = "Traffic is currently moderate. Node I1 has high density."
    elif "pollution" in msg:
        reply = "Air quality is currently moderate, average PM2.5 is 45."
    elif "optimize" in msg or "fix" in msg:
        reply = "You can use the AI Optimization Engine in the dashboard to resolve bottlenecks."
    else:
        reply = "I'm the UrbanIntel AI Chatbot. I can answer questions about traffic, pollution, and optimizations."
    return {"reply": reply}

@app.get("/download-report")
def export_pdf_report():
    """Generates and downloads a summarized PDF city report."""
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=15, style='B')
    pdf.cell(200, 10, txt="Urban Traffic Intelligence Report", ln=True, align='C')
    pdf.set_font("Arial", size=12)
    pdf.ln(10)
    pdf.cell(200, 10, txt=f"Total Monitored Intersections: {len(city_state['intersections'])}", ln=True)
    pdf.cell(200, 10, txt="System Status: Optimal", ln=True)
    pdf.cell(200, 10, txt="Smart AI Recommendations:", ln=True)
    pdf.cell(200, 10, txt="- Reroute traffic via 5th Avenue", ln=True)
    pdf.cell(200, 10, txt="- Increase signal green time at dense intersections by 15s", ln=True)
    pdf.ln(10)
    pdf.set_font("Arial", size=10, style='I')
    pdf.cell(200, 10, txt="Report generated automatically by UrbanIntel Digital Twin System.", ln=True)

    pdf_stream = io.BytesIO(pdf.output(dest="S").encode("latin-1"))
    pdf_stream.seek(0)
    
    return StreamingResponse(
        pdf_stream, 
        media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=UrbanIntel_Report.pdf"}
    )

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
