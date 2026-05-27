from django.shortcuts import render
def formularios2 (request):
  data=request.POST.get('name')
  print(data)
  return render(request,'formularios.html',{'data':data})
# Create your views here.
