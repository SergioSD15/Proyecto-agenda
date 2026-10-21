from django.shortcuts import render, redirect, get_object_or_404
from .models import Users, Tareas, Estados
from .forms import UsersForm, TareasForm
# Create your views here.
def main(request):
    return render(request, 'agenda/main.html')


def create_user(request):
    form = UsersForm()
    if request.method == 'POST':
        form = UsersForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inicio-sesion") #mas adelante añadir url a login
    else:
        form = UsersForm()
    return render(request,"agenda/registro.html", {'form': form})#mas adelamte añadir template de crear user

def login(request):
    form = UsersForm()
    if request.method=='POST':
        form = UsersForm(request.POST)
        name = request.POST.get('user')
        password = request.POST.get('password')
        if form.is_valid:
            try:
                user = Users.objects.get(user=name, password = password)
                request.session['id']= user.id
                return redirect("/tareas/") #añadir url a tareas
            except Users.DoesNotExist:
                return render(request,"agenda/iniciosesion.html", {'error':'Usuario o contraseña incorrectos','form':form}) #añadir template login
    return render(request,"agenda/iniciosesion.html", {'form':form}) #añadir template login

def logout(request):
    if 'id' in request.session:
        del request.session['id']
    return redirect("/inicio-sesion/")
def create_tarea(request):
    form = TareasForm()
    if request.method=='POST':
        form = TareasForm(request.POST)
        if form.is_valid():
            tarea=form.save(commit=False)
            tarea.estado_t = Estados.objects.get(id=1)
            tarea.user_t = Users.objects.get(id=request.session['id'])
            form.save()
            return redirect("/tareas")#mas adelante añadir url a tareas
    else:
        form = TareasForm()
    return render(request,"agenda/nuevatarea.html", {'form':form}) #añadir template crear tarea


def lista_tareas(request):
    if 'id' not in request.session:
        return redirect("/inicio-sesion/")#url login
    user = request.session['id']
    mistareas = reversed(Tareas.objects.filter(user_t=user))
    return render(request,"agenda/listatareas.html", {'mistareas':mistareas}) #añadir template tareas


def editar_tarea(request,id):
    if 'id' not in request.session:
        return redirect("/inicio-sesion/") #url login
    tarea = get_object_or_404(Tareas, id=id)
    if request.method == 'POST':
        form = TareasForm(request.POST,instance=tarea)
        if form.is_valid():
            form.save()
            return redirect("detalles",id=tarea.id) 
    else:
        form =TareasForm(instance=tarea)
    return render(request,"agenda/editar.html",{'form':form}) #añadir plantilla editar tarea


def delete(request,id):
    if 'id' not in request.session:
        return redirect("/inicio-sesion/") #url login
    tarea = get_object_or_404(Tareas, id=id)
    if request.method=='POST':
        tarea.delete()
        return redirect("/tareas/") #url tareas
    return render(request,"agenda/eliminar.html",{'tarea':tarea}) #añadir plantilla eliminar

def mod_estado(request,estado_t):
    if 'id' not in request.session:
        return redirect("/inicio-sesion/") #url login
    if request.method=='POST':
        form = TareasForm(request.POST, instance=estado_t)
        if form.is_valid():
            form.save()
            return redirect("")#añadir url tarea detalles
    else:
        form = TareasForm(instance=estado_t)
    return render(request,"agenda/detalles.html", {'form':form})

def details(request,id):
    if 'id' not in request.session:
            return redirect("/inicio-sesion/") #url login
    tarea =Tareas.objects.get(id=id)
    if request.method == 'POST':
        estado = get_object_or_404(Estados, id=2)
        tarea.estado_t = estado
        tarea.save()
        return redirect('detalles', id=tarea.id)
    return render(request,"agenda/detalles.html",{'tarea':tarea})