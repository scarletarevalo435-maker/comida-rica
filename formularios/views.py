from django.shortcuts import render
def formularios(request):
	data=request.POST.get('name')
	return render(request, 'Formularios.html')
#holi amigos 