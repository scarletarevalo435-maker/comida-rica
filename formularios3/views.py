from django.shortcuts import render
def formularios3(request):
    data=request.POST.get('name')
    try:
        datos=data
        datos=datos.replace("https://","")
        data=datos
    except:
        data=data
        print(data)
    return render(request,'formularios.html',{'data':data})
    
    