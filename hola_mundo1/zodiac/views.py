from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound

zodiac = {
    "aries": "Aries... Próximamente",
    "tauro": "Tauro... Próximamente",
    "geminis": "Géminis... Próximamente",
    "cancer": "Cáncer... Próximamente",
    "leo": "Leo... Te va a ir bien bro",
    "virgo": "Virgo... Próximamente",
    "libra": "Libra... Próximamente",
    "escorpio": "Escorpio... Próximamente",
    "sagitario": "Sagitario... Próximamente",
    "capricornio": "Capricornio... Próximamente",
    "acuario": "Acuario... Próximamente",
    "piscis": "Piscis... Próximamente",
}
# Create your views here.
def index(request) :
    #aqui generare la logica de los signos zodiacales
    signos = list(zodiac.keys()) #creo una lista con las llaves del diccionario zodiac

   # return HttpResponse(list_items)
    return render(request,'zodiac/index.html', {
        "mensaje": "Tu signo es: Leo",
        "mensaje2": "Tu horóscopo dice: Te va a ir bien bro",
        "signos": signos,
    })
   
def get_by_name(request, name) :
    try :
        signo_text = zodiac[name]
        return render(
            request, "zodiac/signo.html",
            {
                "signo": f"Tu signo es: {name}",
                "signo_text": signo_text,
            })
    except:
        return HttpResponseNotFound(f"El signo {name} no es válido")
