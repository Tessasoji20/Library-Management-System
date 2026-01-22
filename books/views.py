from django.shortcuts import render,redirect
from django.http import HttpResponse

from books.forms import AddbooksForm
from books.models import book
# Create your views here.
#def home(request):
    #return HttpResponse("Home page")

#def Add_books(request):
    #return HttpResponse("Add books")

#def View_books(request):
    #return HttpResponse("View books")

# def home(request):
#     return render(request, 'home.html',context)
from django.views import View
# context={'name':'tessa','age':22}

class Home(View):
    def get(self,request):
        return render(request, 'home.html')

# def Add_books(request):
#     if request.method == "GET":
#         form_instance = AddbooksForm()
#         context = {'form': form_instance}
#         return render(request, 'addbooks.html', context)
#     if request.method == "POST":
#         print(request.POST)
#         print(request.FILES)
#         form_instance = AddbooksForm(request.POST,request.FILES)
#         #if form_instance.is_valid():
#             #data = form_instance.cleaned_data
#             #b=book.objects.create(**data)
#             #b.save()
#         form_instance.save()
#         return redirect('books:view_books')

class Addbooks(View):
    def get(self,request):
               form_instance = AddbooksForm()
               context = {'form': form_instance}
               return render(request, 'addbooks.html', context)
    def post(self,request):
        form_instance = AddbooksForm(request.POST, request.FILES)
        if form_instance.is_valid():
                form_instance.save()
                return redirect('books:view_books')


#
# def View_books(request):
#     b=book.objects.all()
#     print(b)
#     context = {'books':b}
#     return render(request, 'viewbooks.html',context)

class Viewbooks(View):
    def get(self,request):
            b=book.objects.all()
            print(b)
            context = {'books':b}
            return render(request, 'viewbooks.html',context)

# def details(request,i):
#     if request.method == "GET":
#         b=book.objects.get(id=i)
#         context = {'books':b}
#         return render(request, 'details.html',context)

class Details(View):
     def get(self,request,i):
            b=book.objects.get(id=i)
            context = {'books':b}
            return render(request, 'details.html',context)

# def delete(request,i):
#     if request.method == "GET":
#         b=book.objects.get(id=i)
#         b.delete()
#         return redirect('books:view_books')

class Delete(View):
    def get(self,request,i):
            b=book.objects.get(id=i)
            b.delete()
            return redirect('books:view_books')

# def edit(request,i):
#     if request.method == "GET":
#         b=book.objects.get(id=i)
#         form_instance = AddbooksForm(instance=b)
#
#         context = {'form': form_instance}
#         return render(request, 'edit.html', context)
#     if request.method == "POST":
#         b=book.objects.get(id=i)
#         form_instance = AddbooksForm(request.POST, request.FILES,instance=b)
#         if form_instance.is_valid():
#              form_instance.save()
#              return redirect('books:view_books')

class Edit(View):
    def get(self,request,i):
            b=book.objects.get(id=i)
            form_instance = AddbooksForm(instance=b)

            context = {'form': form_instance}
            return render(request, 'edit.html', context)
    def post(self,request,i):
            b=book.objects.get(id=i)
            form_instance = AddbooksForm(request.POST, request.FILES,instance=b)
            if form_instance.is_valid():
                 form_instance.save()
                 return redirect('books:view_books')

from django.db.models import Q
# def search(request):
#     if request.method == "GET":
#         query=request.GET['q']
#         print(query)
#         if query:
#                 b=book.objects.filter(Q(title__icontains=query)|Q(author__icontains=query)|Q(price__icontains=query)|Q(language__icontains=query)|Q(pages__icontains=query))
#                 context = {'books':b}
#                 return render(request, 'search.html',context)

class Search(View):
    def get(self,request):
            query=request.GET['q']
            print(query)
            if query:
                    b=book.objects.filter(Q(title__icontains=query)|Q(author__icontains=query)|Q(price__icontains=query)|Q(language__icontains=query)|Q(pages__icontains=query))
                    context = {'books':b}
                    return render(request, 'search.html',context)