from flask import Flask,request,render_template_string
import re, math
app=Flask(__name__)
RULES=[('Urgency language',r'urgent|immediately|act now|expires|suspended',18),('Credential request',r'password|otp|pin|verify your account|login',25),('Financial lure',r'prize|winner|refund|crypto|investment|gift card',18),('Threat/fear',r'legal action|arrest|penalty|account.*closed',20),('Suspicious link',r'https?://|www\.',10),('Money request',r'payment|transfer|send money|bank account',20)]
def score(text):
 hits=[]; total=0
 for name,pat,w in RULES:
  if re.search(pat,text,re.I): hits.append((name,w)); total+=w
 total=min(total,100); level='HIGH' if total>=55 else 'MEDIUM' if total>=25 else 'LOW'
 return {'score':total,'level':level,'hits':hits}
HTML='''<title>ScamShield</title><style>body{font:16px system-ui;max-width:850px;margin:40px auto;background:#fafafa}textarea{width:100%;height:220px}button{padding:12px 20px}.card{background:white;padding:22px;margin-top:18px;border-radius:14px;box-shadow:0 2px 15px #ddd}</style><h1>🛡️ ScamShield</h1><p>Explainable scam-risk triage for messages. Educational decision support—not a guarantee of safety.</p><form method=post><textarea name=text required placeholder="Paste suspicious message"></textarea><button>Analyze</button></form>{% if x %}<div class=card><h2>{{x.level}} risk · {{x.score}}/100</h2><h3>Why?</h3><ul>{% for n,w in x.hits %}<li>{{n}} (+{{w}})</li>{% endfor %}</ul>{% if not x.hits %}<p>No configured warning signals detected.</p>{% endif %}</div>{% endif %}'''
@app.route('/',methods=['GET','POST'])
def home(): return render_template_string(HTML,x=score(request.form['text']) if request.method=='POST' else None)
if __name__=='__main__': app.run(port=5003,debug=True)
