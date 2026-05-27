from django.shortcuts import render
def formularios4 (request):
    data=request.POST.get('name')
    try:
        datos=data
        if datos == "Hola":
            data= "Hola, que tal"
    except:
        data=data
    print(data)
    return render(request,'formularios.html',{'data':data})
# Create your views here.
