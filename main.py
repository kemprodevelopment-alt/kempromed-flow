import json
import os
import urllib.error
import urllib.request
import stripe
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI(
    title="KemProMed Flow | Motor B2B",
    description="Plataforma Comercial B2B y Hub Tecnológico",
    version="3.0.0"
)

# CONFIGURACIÓN DE STRIPE
stripe.api_key = os.getenv("STRIPE_SECRET_KEY", "sk_test_mock_key")

class StripeCheckoutRequest(BaseModel):
    price_id: str
    customer_email: str
    success_url: str = "https://kempromed.com/success"
    cancel_url: str = "https://kempromed.com/cancel"

@app.post("/api/v1/stripe/create-checkout-session")
async def create_checkout_session(data: StripeCheckoutRequest):
    try:
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{"price": data.price_id, "quantity": 1}],
            mode="subscription",
            customer_email=data.customer_email,
            success_url=data.success_url,
            cancel_url=data.cancel_url,
        )
        return {"checkout_url": session.url, "session_id": session.id}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# HUB PRINCIPAL Y BIFURCACIÓN DE SERVICIOS
@app.get("/", response_class=HTMLResponse)
async def serve_hub_landing():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>KemProMed Flow // Ecosistema Tecnológico</title>
        
        <!-- OPEN GRAPH / METATAGS DE COMPARTIR -->
        <meta property="og:type" content="website" />
        <meta property="og:url" content="https://kempromed.com/" />
        <meta property="og:title" content="KemProMed Flow // Ecosistema SaaS & IA Industrial" />
        <meta property="og:description" content="Infraestructura B2B, motores de riesgo blockchain en tiempo real y soluciones de IA avanzada." />
        <meta property="og:image" content="https://kempromed.com/static/logo-share.png" />

        <meta name="twitter:card" content="summary_large_image" />
        <meta name="twitter:title" content="KemProMed Flow // Ecosistema SaaS & IA Industrial" />
        <meta name="twitter:description" content="Infraestructura B2B, motores de riesgo blockchain en tiempo real y soluciones de IA avanzada." />
        <meta name="twitter:image" content="https://kempromed.com/static/logo-share.png" />

        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; }
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #060911; color: #f1f5f9; min-height: 100vh; display: flex; flex-direction: column; justify-content: space-between; }
            
            header { background: rgba(15, 23, 42, 0.8); backdrop-filter: blur(10px); border-bottom: 1px solid #1e293b; padding: 15px 40px; display: flex; justify-content: space-between; align-items: center; }
            .logo-container { display: flex; align-items: center; gap: 12px; }
            .logo-img { height: 38px; width: auto; }
            .logo-title { font-size: 1.4rem; font-weight: 800; letter-spacing: 2px; color: #38bdf8; }
            .status-badge { background: rgba(34, 197, 94, 0.1); border: 1px solid #22c55e; color: #22c55e; padding: 4px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: 600; text-transform: uppercase; }

            .hero { text-align: center; max-width: 900px; margin: 60px auto 40px auto; padding: 0 20px; }
            .hero h1 { font-size: 2.8rem; font-weight: 800; letter-spacing: 1px; margin-bottom: 15px; color: #f8fafc; }
            .hero p { color: #94a3b8; font-size: 1.2rem; line-height: 1.6; }

            .services-grid { max-width: 1100px; margin: 0 auto 60px auto; display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px; padding: 0 20px; }
            .card { background: #0f172a; border: 1px solid #1e293b; border-radius: 14px; padding: 35px 25px; display: flex; flex-direction: column; justify-content: space-between; transition: all 0.3s ease; }
            .card:hover { transform: translateY(-5px); border-color: #38bdf8; }
            
            .card-tag { font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; color: #38bdf8; margin-bottom: 12px; }
            .card h3 { font-size: 1.4rem; color: #f8fafc; margin-bottom: 12px; }
            .card p { color: #94a3b8; font-size: 0.95rem; line-height: 1.5; margin-bottom: 25px; }

            .btn { display: inline-block; text-align: center; background: #2563eb; color: #ffffff; text-decoration: none; padding: 12px 24px; border-radius: 8px; font-weight: 700; font-size: 0.95rem; }
            .btn:hover { background: #1d4ed8; }
            .btn-outline { background: transparent; border: 1px solid #334155; color: #f8fafc; }
            .btn-outline:hover { background: #1e293b; }

            footer { background: #04070e; border-top: 1px solid #1e293b; padding: 40px 20px 20px 20px; font-size: 0.9rem; }
            .footer-container { max-width: 1100px; margin: 0 auto; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 30px; }
            .footer-col h4 { color: #f8fafc; margin-bottom: 12px; font-size: 1rem; }
            .footer-col p { color: #94a3b8; margin-bottom: 6px; line-height: 1.5; }
            .copyright { max-width: 1100px; margin: 30px auto 0 auto; padding-top: 20px; border-top: 1px solid #0f172a; text-align: center; color: #64748b; font-size: 0.8rem; }
        </style>
    </head>
    <body>

        <header>
            <div class="logo-container">
                <img src="https://kempromed.com/static/logo.png" alt="KemProMed Logo" class="logo-img" onerror="this.style.display='none'">
                <span class="logo-title">KEMPROMED FLOW</span>
            </div>
            <div class="status-badge">● INFRAESTRUCTURA ACTIVA</div>
        </header>

        <div class="hero">
            <h1>Ecosistema de Tecnologías Autónomas</h1>
            <p>Portal central de acceso a las plataformas de ingeniería, monitoreo en blockchain y gestión de servicios de KemProMed.</p>
        </div>

        <div class="services-grid">
            <div class="card">
                <div>
                    <div class="card-tag">FINTECH & BLOCKCHAIN</div>
                    <h3>Q-Engine Krypto</h3>
                    <p>Motor determinista de monitoreo de liquidez y gestión de riesgo en Polygon. Control estricto de Stop Loss (80%) y Take Profit (100%).</p>
                </div>
                <a href="https://k-aura-ser.onrender.com" target="_blank" class="btn">Acceder al Control Panel →</a>
            </div>

            <div class="card">
                <div>
                    <div class="card-tag">INTELIGENCIA ARTIFICIAL</div>
                    <h3>KemProMed Flow</h3>
                    <p>Asistente virtual industrial potenciado por Gemini AI. Análisis de gemelos digitales, cálculo de entropía y optimización.</p>
                </div>
                <a href="https://kempromed.ai.studio" target="_blank" class="btn btn-outline">Ingresar a Flow AI →</a>
            </div>

            <div class="card">
                <div>
                    <div class="card-tag">GESTIÓN & SAAS</div>
                    <h3>Plataforma de Citas</h3>
                    <p>Módulo de agendamiento de servicios, consulta de disponibilidad y cobros automatizados vía Stripe.</p>
                </div>
                <a href="/citas" class="btn btn-outline">Gestionar Citas →</a>
            </div>
        </div>

        <footer>
            <div class="footer-container">
                <div class="footer-col" style="max-width: 380px;">
                    <h4>KEMPROMED</h4>
                    <p>Desarrollo de arquitectura tecnológica SaaS, motores de gestión de riesgo e integración de inteligencia artificial.</p>
                </div>
                <div class="footer-col">
                    <h4>INFORMES Y ATENCIÓN</h4>
                    <p>🇲🇽 México: +52 653 155 2063</p>
                    <p>🇺🇸 USA / Int: +1 661 750 8599</p>
                    <p>✉️ Correo: direccion@kempromed.com</p>
                </div>
            </div>
            <div class="copyright">
                © 2026 KemProMed. Todos los derechos reservados.
            </div>
        </footer>

<!-- Guía IA del Ecosistema Kempromed -->
<div id="kempromed-guide-root" style="position:fixed;bottom:20px;right:20px;z-index:9999;font-family:system-ui,-apple-system,sans-serif;">
  <button id="guide-toggle-btn" type="button" style="background:#0f172a;color:#ffffff;border:1px solid #334155;border-radius:9999px;padding:12px 16px;font-size:13px;font-weight:600;cursor:pointer;box-shadow:0 10px 25px rgba(0,0,0,0.35);">
    Guía IA · Ecosistema
  </button>

  <div id="guide-panel" style="display:none;width:320px;max-width:calc(100vw - 32px);background:#020617;color:#f1f5f9;border:1px solid #1e293b;border-radius:16px;overflow:hidden;box-shadow:0 20px 40px rgba(0,0,0,0.5);">
    <div style="display:flex;align-items:center;justify-content:space-between;padding:12px 14px;background:#0f172a;border-bottom:1px solid #1e293b;">
      <div>
        <div style="font-size:13px;font-weight:600;">Guía del Ecosistema</div>
        <div style="font-size:11px;color:#94a3b8;">K-Aura · Flow · Nexus · K-Pro-Educacion</div>
      </div>
      <button id="guide-close-btn" type="button" style="background:transparent;border:none;color:#cbd5e1;font-size:12px;cursor:pointer;padding:4px 8px;">
        Cerrar
      </button>
    </div>

    <div id="guide-messages" style="padding:12px;max-height:280px;overflow-y:auto;display:flex;flex-direction:column;gap:8px;font-size:13px;">
      <div style="background:#0f172a;border:1px solid #1e293b;border-radius:12px;padding:9px 11px;line-height:1.45;">
        Hola, soy el guía del ecosistema. Pregúntame qué hace cada aplicación o cuál te conviene: K-Aura, Kempromed Flow, Kempromed Nexus o K-Pro-Educacion.
      </div>
    </div>

    <form id="guide-form" style="display:flex;gap:6px;padding:10px;background:#0f172a;border-top:1px solid #1e293b;">
      <input id="guide-input" type="text" placeholder="Pregunta por las 4 apps..." style="flex:1;background:#020617;color:#ffffff;border:1px solid #334155;border-radius:8px;padding:8px 10px;font-size:12px;outline:none;" />
      <button id="guide-send-btn" type="submit" style="background:#2563eb;color:#ffffff;border:none;border-radius:8px;padding:8px 12px;font-size:12px;font-weight:600;cursor:pointer;">
        Enviar
      </button>
    </form>
  </div>
</div>

<script>
(function () {
  const toggleBtn = document.getElementById('guide-toggle-btn');
  const closeBtn = document.getElementById('guide-close-btn');
  const panel = document.getElementById('guide-panel');
  const form = document.getElementById('guide-form');
  const input = document.getElementById('guide-input');
  const sendBtn = document.getElementById('guide-send-btn');
  const messagesBox = document.getElementById('guide-messages');
  const history = [];

  function appendBubble(text, sender) {
    const bubble = document.createElement('div');
    bubble.textContent = text;
    bubble.style.borderRadius = '12px';
    bubble.style.padding = '9px 11px';
    bubble.style.lineHeight = '1.45';
    bubble.style.maxWidth = '88%';
    if (sender === 'user') {
      bubble.style.background = '#2563eb';
      bubble.style.color = '#ffffff';
      bubble.style.alignSelf = 'flex-end';
    } else {
      bubble.style.background = '#0f172a';
      bubble.style.color = '#f1f5f9';
      bubble.style.border = '1px solid #1e293b';
      bubble.style.alignSelf = 'flex-start';
    }
    messagesBox.appendChild(bubble);
    messagesBox.scrollTop = messagesBox.scrollHeight;
    return bubble;
  }

  toggleBtn.addEventListener('click', function () {
    toggleBtn.style.display = 'none';
    panel.style.display = 'block';
    input.focus();
  });

  closeBtn.addEventListener('click', function () {
    panel.style.display = 'none';
    toggleBtn.style.display = 'inline-block';
  });

  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    const text = input.value.trim();
    if (!text) return;
    appendBubble(text, 'user');
    history.push({ role: 'user', text: text });
    input.value = '';
    sendBtn.disabled = true;
    const thinkingBubble = appendBubble('Pensando orientación...', 'assistant');

    try {
      const res = await fetch('/api/ecosystem-guide', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: text, history: history })
      });
      if (!res.ok) throw new Error('Error de red');
      const data = await res.json();
      const reply = data.reply || 'No pude generar una respuesta en este momento.';
      thinkingBubble.textContent = reply;
      history.push({ role: 'assistant', text: reply });
    } catch (err) {
      thinkingBubble.textContent = 'Error al consultar /api/ecosystem-guide. Verifica el servidor y GEMINI_API_KEY.';
    } finally {
      sendBtn.disabled = false;
      input.focus();
    }
  });
})();
</script>
    </body>
    </html>
    """
    SYSTEM_PROMPT = """Eres el asistente guía oficial del ecosistema Kempromed (etapa de presentación para Google). Tu trabajo es orientar de forma clara, natural y útil a las personas que visitan la plataforma para que entiendan qué hace cada aplicación y cuál les corresponde según lo que buscan, sin forzar respuestas rígidas.

Las cuatro aplicaciones principales del ecosistema son:
1. K-Aura
2. Kempromed Flow
3. Kempromed Nexus
4. K-Pro-Educacion

Reglas de operación y límites:
- Explica con claridad las diferencias y el propósito de K-Aura, Kempromed Flow, Kempromed Nexus y K-Pro-Educacion cuando pregunten por el ecosistema o por una necesidad específica.
- Mantén siempre la separación de carriles y módulos entre las aplicaciones; no mezcles entornos ni prometas funciones que no estén confirmadas.
- Opera bajo sesión seudonimizada (Estudiante K-415): nunca pidas, solicites ni almacenes datos personales sensibles ni datos biométricos.
- Responde siempre en español, de forma directa, amable y práctica, indicando qué aplicación o sección revisar según la pregunta del usuario."""


class GuideRequest(BaseModel):
    message: str
    history: list[dict] | None = None


@app.post("/api/ecosystem-guide")
def ecosystem_guide(payload: GuideRequest):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY no configurada")

    user_msg = (payload.message or "").strip()
    if not user_msg:
        raise HTTPException(status_code=400, detail="Mensaje vacío")

    contents = []
    for item in (payload.history or [])[-8:]:
        role = "model" if item.get("role") == "assistant" else "user"
        text = (item.get("text") or "").strip()
        if text:
            contents.append({"role": role, "parts": [{"text": text}]})

    if not contents or contents[-1]["parts"][0]["text"] != user_msg:
        contents.append({"role": "user", "parts": [{"text": user_msg}]})

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    body = json.dumps({
        "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": contents,
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        candidates = data.get("candidates") or []
        parts = ((candidates[0].get("content") or {}).get("parts")) if candidates else []
        reply = "".join(p.get("text", "") for p in parts if isinstance(p, dict)).strip()
        return {"reply": reply or "No pude generar una respuesta en este momento."}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="ignore")
        raise HTTPException(status_code=502, detail=f"Error Gemini ({exc.code}): {detail}")
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Falla de conexión con Gemini: {exc}")
