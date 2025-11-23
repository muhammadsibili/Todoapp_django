from django.shortcuts import render,redirect
from django.views import View
from todoapp.forms import UserRegisterform,UserLoginForm,TodoForm,TodoEditForm
from django.contrib import messages
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from todoapp.models import Todo
from django.views.generic import TemplateView,CreateView,ListView,UpdateView,DeleteView
from django.urls import reverse_lazy


# Create your views here.

class UserRegisterView(View):
    def get(self,request):
        form=UserRegisterform()
        return render(request,'register.html',{'form':form})
    def post(self,request):
        form=UserRegisterform(request.POST)
        if form.is_valid():
          #  form.save() # the password will not be encrypteed to encrypt we use create user
           User.objects.create_user(**form.cleaned_data)
           messages.success(request,"registration successfull")
           return redirect('log_view')
        #    return HttpResponse("registration successfull")
        else:
            messages.warning(request,'invalid input')
            # return HttpResponse("invalid")
            return redirect('reg_view')
class UserLoginView(View):
    def get(self,request):
        form=UserLoginForm()
        return render(request,'login.html',{'form':form})
    
    def post(self,request):
        username=request.POST.get('username')
        passw=request.POST.get('password')
        res=authenticate(request,username=username,password=passw)
        if res:
            # return HttpResponse("Login successfull")
            login(request,res)
            messages.success(request,'login successfull')
            return redirect('home_view')
        else:
            messages.warning(request,"invalid username or password")
            # return HttpResponse("invalid username or password")    
            return redirect('log_view')
# here we are using the new one by using generic view
# class HomeView(View):
#     def get(self,request):
#         if request.user.is_authenticated:

#          todos=Todo.objects.filter(user=request.user)# .exclude(status="completed")
#          return render(request,'home.html',{'todos':todos})
#         else:
#             messages.warning(request,"You have to login first")
#             return render(request,"home.html",{'msg':'No data'})
        
# this is the new methode is using calles generic forms

class HomeView(TemplateView):
    template_name="home.html"

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['todos']=Todo.objects.filter(user=self.request.user)  #.exclude(status="completed")
        return context

# class HomeView(ListView):
#     model=Todo
#     context_object_name='todos'
#     template_name="home.html"

#     def get_queryset(self):
#         return Todo.objects.filter(user=self.request.user)  #.exclude(status="completed")
    
# ///////////////////////////////////////////////////////////////////// above 2 home view is the new one
# class TodoCreateView(View):
#     def get(self,request):
#         form=TodoForm()
#         return render(request,'todo_create.html',{'form':form})
    
#     def post(self,request):
#         form_instance=TodoForm(request.POST)
#         print(request.user)
#         if form_instance.is_valid():
#             Todo.objects.create(**form_instance.cleaned_data,user=request.user)
#             messages.success(request,'Todo added')
#             return redirect('home_view')

# ///////////////////////////////////////////////////////////

class TodoCreateView(CreateView):
    template_name='todo_create.html'
    form_class=TodoForm
    model=Todo
    # # success_url=reverse_lazy('home_view')
    # if we wanted to juest create a form the above code is fine 
    # if we wanted to resirect the form we need to use the below code

    def form_valid(self, form):
         Todo.objects.create(**form.cleaned_data,user=self.request.user)
         messages.success(self.request,'Todo added')
         return redirect('home_view')
    def form_invalid(self, form):
         messages.warning(self.request,"Invalid input")
         return super().form_invalid(form)
    
# ////////////////////////////////////////////////////////////

        
        


# class DeleteData(View):
#     def get(self,request,**kwargs):
#         todo_id=kwargs.get("id")
#         datas=Todo.objects.get(id=todo_id)
#         datas.delete()
#         messages.success(request,"todo delete")
#         return redirect("home_view")


# ////////////////////////////////////////////////////////////////////////
class DeleteData(DeleteView):
    model=Todo
    pk_url_kwarg='id'
    template_name="confirm_delete.html"
    success_url=reverse_lazy("home_view")
    
# class TodoEditView(View):
#     def get(self,request,**kwargs):
#         todo=Todo.objects.get(id=kwargs.get("id"))
#         form=TodoEditForm(instance=todo)
#         return render(request,'todo_update.html',{'form':form})
#     def post(self,request,**kwargs):
#         todo=Todo.objects.get(id=kwargs.get("id"))
#         form=TodoEditForm(request.POST,instance=todo)
#         if form.is_valid():
#             form.save()
#             messages.success(request,"Todo updated")
#             return redirect("home_view")

# /////////////////////////////////////////////////////////////

class TodoEditView(UpdateView):
    model=Todo
    template_name='todo_update.html'
    form_class=TodoEditForm
    pk_url_kwarg='id'
    success_url=reverse_lazy('home_view')


# //////////////////////////////////////////////////////////////////

    
class LogoutView(View):
    def get(self,request):
        logout(request)
        messages.success(request,"Logout Successfull")
        return redirect('log_view')
    
    




