from django.shortcuts import render, HttpResponse
from .models import Details
def datos (request):
	if request.method=='POST':
		type= request.POST['type']
		name = request.POST['name']
		print (type, name)
		obj= Details()
		obj.type=type
		obj.name=name
		obj.save()
	return render(request,"BD_INDEX.html")

# Create your views here.
