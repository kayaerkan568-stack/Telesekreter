# -*- coding: utf-8 -*-
from flask import Flask, request
from twilio.twiml.voice_response import VoiceResponse

app = Flask(__name__)

@app.route("/voice", methods=['POST', 'GET'])
def voice():
    response = VoiceResponse()
    response.say("Şentaş Otomasyona hoş geldiniz.", language="tr-TR")
    
    gather = response.gather(num_digits=1, action='/gather')
    gather.say("Teknik destek için bir, muhasebe için lütfen iki yi tuşlayınız.", language="tr-TR")

    response.redirect('/voice')
    return str(response)

@app.route("/gather", methods=['POST', 'GET'])
def gather():
    response = VoiceResponse()
    digits = request.form.get('Digits') or request.args.get('Digits')

    if digits == '1':
        response.say("Teknik destek birimine aktarılıyorsunuz, lütfen bekleyiniz.", language="tr-TR")
    elif digits == '2':
        response.say("Muhasebe birimi şu anda müsait değil. Lütfen sinyal sesinden sonra mesajınızı bırakınız.", language="tr-TR")
    else:
        response.say("Geçersiz bir tuşlama yaptınız.", language="tr-TR")
        response.redirect('/voice')

    return str(response)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
