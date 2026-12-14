from datetime import date, time
from django.core.files.storage import FileSystemStorage
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import Group,User
from django.contrib.auth.hashers import make_password, check_password
from tensorflow.keras.applications.resnet50 import preprocess_input
from django.contrib import messages
import tensorflow as tf
import numpy as np
import json
from django.http import JsonResponse
import time as tm
import os
from .rag_training import db,llm

from django.conf import settings
from django.shortcuts import render

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama

# Create your views here.
from myapp.models import UserProfile, Agent, Guide, WildlifePlace, Package, Assign_package, Booking, Rating, Complaint, \
    AnimalImage, AnimalChat, TourReport
from myapp.training import model, classes


def login_page(request):
    return render(request,'login_page.html')

def login_post(request):
    username=request.POST['uname']
    password=request.POST['pwrd']
    user=authenticate(request,username=username,password=password)
    if user is not None:
        login(request, user)
        if user.groups.filter(name="admin").exists():
            return redirect('/myapp/admin_home/')
        elif user.groups.filter(name="user").exists():
            return redirect('/myapp/user_home/')
        elif user.groups.filter(name="agent").exists():
            a = Agent.objects.get(LOGIN=user)
            if a.status == 'Approved':
                return redirect('/myapp/agent_home/')
            else:
                messages.error(request, "User profile is not verified")
                return redirect('/myapp/login_page/')
        elif user.groups.filter(name="guide").exists():
            return redirect('/myapp/guide_home/')
        else:
            messages.error(request,"User Profile is not found")
            return redirect('/myapp/login_page/')
    else:
        messages.error(request,"Invalid username or password")
        return redirect('/myapp/login_page/')


def user_register(request):
    return render(request,'user/user_register.html')

def user_register_post(request):
    a=request.POST['name']
    b = request.POST['email']
    c = request.POST['place']
    d = request.POST['dob']
    f = request.POST['phoneno']
    g = request.FILES['image']
    uname=request.POST['uname']
    pwd=request.POST['pwrd']
    if User.objects.filter(username=uname).exists():
        messages.warning(request,'username is already registered')
        return redirect('/myapp/user_register/')
    u=User.objects.create(username=uname,password=make_password(pwd))
    group=Group.objects.get(name='user')
    u.groups.add(group)
    u.save()
    e=UserProfile()
    e.name=a
    e.email=b
    e.place=c
    e.dob=d
    e.phone=f
    e.photo=g
    e.status = "Pending"
    e.LOGIN=u
    e.save()
    return redirect('/myapp/login_page/')



def agent_register(request):
    return render(request,'agent/agent_register.html')

def agent_register_post(request):
    a=request.POST['name']
    b = request.POST['email']
    c = request.POST['place']
    f = request.POST['phoneno']
    g = request.FILES['image']
    uname=request.POST['uname']
    pwd=request.POST['pwrd']
    if User.objects.filter(username=uname).exists():
        messages.warning(request,'username is already registered')
        return redirect('/myapp/agent_register/')
    u=User.objects.create(username=uname,password=make_password(pwd))
    group=Group.objects.get(name='agent')
    u.groups.add(group)
    u.save()
    e=Agent()
    e.name=a
    e.email=b
    e.place=c
    e.phone=f
    e.photo=g
    e.status = "Pending"
    e.LOGIN=u
    e.save()
    return redirect('/myapp/login_page/')


def guide_register(request):
    return render(request, 'agent/guide_register.html')

def guide_register_post(request):
    a=request.POST['name']
    b = request.POST['email']
    c = request.POST['place']
    f = request.POST['phoneno']
    g = request.FILES['image']
    uname=request.POST['uname']
    pwd=request.POST['pwrd']
    if User.objects.filter(username=uname).exists():
        messages.warning(request,'username is already registered')
        return redirect('/myapp/guide_register/')
    u=User.objects.create(username=uname,password=make_password(pwd))
    group=Group.objects.get(name='guide')
    u.groups.add(group)
    u.save()
    agent=Agent.objects.get(LOGIN=request.user)
    e=Guide()
    e.name=a
    e.email=b
    e.place=c
    e.phone=f
    e.photo=g
    e.LOGIN=u
    e.AGENT=agent
    e.save()
    return redirect('/myapp/login_page/')


def agent_home(request):
    return render(request,'agent/agent_home.html')

def guide_home(request):
    return render(request,'guide/guide_home.html')

def user_home(request):
    return render(request,'user/user_home.html')

def admin_home(request):
    return render(request,'admin/admin_home.html')

def verify_agent(request):
    a=Agent.objects.all()
    return render(request,'admin/verify_agent.html',{'data':a})

def admin_approve_agent(request,id):
    a=Agent.objects.get(id=id)
    a.status="Approved"
    a.save()
    return redirect('/myapp/verify_agent/')

def admin_reject_agent(request,id):
    a=Agent.objects.get(id=id)
    a.status="Rejected"
    a.save()
    return redirect('/myapp/verify_agent/')



def agentchange_password(request):
    return render(request, 'agent/changepassword.html')

def agentchange_password_post(request):
    current_password=request.POST['current_password']
    new_password=request.POST['new_password']
    confirm_password=request.POST['confirm_password']
    if new_password==confirm_password:
        pas=check_password(current_password,request.user.password)
        if pas:
            user=request.user
            user.set_password(new_password)
            user.save()

            messages.success(request,'password_changed')
            return redirect('/myapp/login_page/')
        else:
            messages.warning(request, 'please try again')
            return redirect('/myapp/agentchange_password/')
    else:
        messages.warning(request, 'Mismatch in confirm password and new password')
        return redirect('/myapp/agentchange_password/')

def guidechange_password(request):
    return render(request, 'guide/changepassword.html')

def guidechange_password_post(request):
    current_password=request.POST['current_password']
    new_password=request.POST['new_password']
    confirm_password=request.POST['confirm_password']
    if new_password==confirm_password:
        pas=check_password(current_password,request.user.password)
        if pas:
            user=request.user
            user.set_password(new_password)
            user.save()

            messages.success(request,'password_changed')
            return redirect('/myapp/login_page/')
        else:
            messages.warning(request, 'please try again')
            return redirect('/myapp/guidechange_password/')
    else:
        messages.warning(request, 'Mismatch in confirm password and new password')
        return redirect('/myapp/guidechange_password/')



def userchange_password(request):
    return render(request, 'user/changepassword.html')

def userchange_password_post(request):
    current_password=request.POST['current_password']
    new_password=request.POST['new_password']
    confirm_password=request.POST['confirm_password']
    if new_password==confirm_password:
        pas=check_password(current_password,request.user.password)
        if pas:
            user=request.user
            user.set_password(new_password)
            user.save()

            messages.success(request,'password_changed')
            return redirect('/myapp/login_page/')
        else:
            messages.warning(request, 'please try again')
            return redirect('/myapp/userchange_password/')
    else:
        messages.warning(request, 'Mismatch in confirm password and new password')
        return redirect('/myapp/userchange_password/')


def agentview_profile(request):
    a=Agent.objects.filter(LOGIN=request.user)
    return render(request,'agent/view_profile.html',{'data':a})


def guideview_profile(request):
    a = Guide.objects.filter(LOGIN=request.user)
    return render(request, 'guide/view_profile.html', {'data': a})


def userview_profile(request):
    a = UserProfile.objects.filter(LOGIN=request.user)
    return render(request, 'user/view_profile.html', {'data': a})


def editagentprofile(request):
    a = Agent.objects.get(LOGIN=request.user)
    return render(request, 'agent/editagentprofile.html', {'data': a})


def agentditprofilepost(request):
    a = request.POST['name']
    b = request.POST['email']
    c = request.POST['place']
    f = request.POST['phoneno']
    e = Agent.objects.get(LOGIN=request.user)
    e.name = a
    e.email = b
    e.place = c
    e.phone = f
    if 'image' in request.FILES:
        e.photo = request.FILES['image']
    e.save()
    return redirect('/myapp/agentview_profile/')




def editguideprofile(request):
    a = Guide.objects.get(LOGIN=request.user)
    return render(request, 'guide/editguideprofile.html', {'data': a})


def guideeditprofilepost(request):
    a = request.POST['name']
    b = request.POST['email']
    c = request.POST['place']
    f = request.POST['phoneno']
    e = Guide.objects.get(LOGIN=request.user)
    e.name = a
    e.email = b
    e.place = c
    e.phone = f
    if 'image' in request.FILES:
        e.photo = request.FILES['image']
    e.save()
    return redirect('/myapp/guideview_profile/')



def edituserprofile(request):
    a = UserProfile.objects.get(LOGIN=request.user)
    return render(request, 'user/edituserprofile.html', {'data': a})


def usereditprofilepost(request):
    a = request.POST['name']
    b = request.POST['email']
    c = request.POST['place']
    d = request.POST['phoneno']
    f = request.POST['dob']
    e = UserProfile.objects.get(LOGIN=request.user)
    e.name = a
    e.email = b
    e.place = c
    e.phone = d
    e.dob = f
    if 'image' in request.FILES:
        e.photo = request.FILES['image']
    e.save()
    return redirect('/myapp/userview_profile/')


def admin_view_users(request):
    a=UserProfile.objects.all()
    return render(request,'admin/view_users.html',{'data':a})

def addtourismpackage(request):
    return render(request,'agent/addtourismpackage.html')

def addwildlifeplacepost(request):

    a = request.POST['place_name']
    b = request.POST['description']
    c = request.POST['location']
    d = request.POST['type']
    e = request.POST['latitute']
    f = request.POST['longitude']
    h = request.FILES['image']
    g = WildlifePlace()
    g.place_name = a
    g.description = b
    g.location = c
    g.type = d
    g.latitute = e
    g.longitude = f
    g.image = h
    g.save()
    return redirect('/myapp/viewtourismpackage/')

def edittourismpackage(request, id):
    request.session['id']=id
    a = WildlifePlace.objects.get(id=id)
    return render(request, 'agent/edittourismpackage.html', {'data': a})


def edittourismpackagepost(request):
    a = request.POST['place_name']
    b = request.POST['description']
    c = request.POST['location']
    d = request.POST['type']
    e = request.POST['latitute']
    f = request.POST['longitude']
    g = WildlifePlace.objects.get(id=request.session['id'])
    g.place_name = a
    g.description = b
    g.location = c
    g.type = d
    g.latitute = e
    g.longitude = f

    if 'image' in request.FILES:
        g.image = request.FILES['image']

    g.save()
    return redirect('/myapp/viewtourismpackage/')

def viewtourismpackage(request):
    a=WildlifePlace.objects.all()
    return render(request,'agent/viewtourismpackage.html',{'data':a})

def deletetourismpackage(request,id):
    a=WildlifePlace.objects.get(id=id)
    a.delete()
    return redirect('/myapp/viewtourismpackage/')

def viewguides(request):
    a=Agent.objects.get(LOGIN=request.user)
    b=Guide.objects.filter(AGENT=a)
    return render(request,'agent/view_guides.html',{'data':b})

def addpackage(request):
    a = WildlifePlace.objects.all()
    return render(request, 'agent/addpackage.html', {'data': a})

def addpackagepost(request):
    a=request.POST['title']
    b=request.POST['description']
    c=request.POST['price']
    d=request.POST['days']
    h=request.FILES['image']
    e=Agent.objects.get(LOGIN=request.user)
    f = WildlifePlace.objects.get(place_name=request.POST['place'])
    g=Package()
    g.title=a
    g.description=b
    g.price=c
    g.days=d
    g.AGENT=e
    g.PLACE=f
    g.image=h
    g.save()
    return redirect('/myapp/viewpackage/')


def viewpackage(request):
    a=Package.objects.all()
    return render(request,'agent/view_package.html',{'data':a})


def editpackage(request, id):
    request.session['id'] = id
    a = Package.objects.get(id=id)
    b = WildlifePlace.objects.all()
    return render(request, 'agent/editpackage.html', {'data': a, 'place': b})


def editpackagepost(request):
    a=request.POST['title']
    b=request.POST['description']
    c=request.POST['price']
    d=request.POST['days']
    e=Agent.objects.get(LOGIN=request.user)
    f=WildlifePlace.objects.get(place_name=request.POST['place'])
    g=Package.objects.get(id=request.session['id'])
    g.title=a
    g.description=b
    g.price=c
    g.days=d
    g.AGENT=e
    g.PLACE=f

    if 'image' in request.FILES:
        g.image=request.FILES['image']

    g.save()
    return redirect('/myapp/viewpackage/')

def deletepackage(request,id):
    a=Package.objects.get(id=id)
    a.delete()
    return redirect('/myapp/viewpackage/')


def package_booking(request):
    a=Package.objects.all()
    return render(request,'user/package_booking.html',{'data':a})

def package_booking_post(request):
    a=UserProfile.objects.get(LOGIN=request.user)
    b = request.POST['package']
    c=request.POST['from_date']
    d=Booking()
    d.USER=a
    d.PACKAGE=Package.objects.get(id=b)
    d.booked_date=date.today()
    d.from_date=c
    d.status="pending"
    d.save()
    return redirect('/myapp/viewbooking/')

def viewbooking(request):
    a = UserProfile.objects.get(LOGIN=request.user)
    b = Booking.objects.filter(USER=a)
    return render(request, 'user/view_booking.html', {'data': b})

def view_booked_package(request):
    a=Booking.objects.all()
    return render(request,'agent/Booked_packages.html',{'data':a})

def assignguide(request,id):
    request.session['id']=id
    a=Agent.objects.get(LOGIN=request.user)
    b=Guide.objects.filter(AGENT=a)
    return render(request,'agent/assign_package.html',{'data':b})


def assignguidepost(request):
    a = Booking.objects.get(id=request.session['id'])
    if Assign_package.objects.filter(BOOKING=a).exists():
        messages.warning(request, 'This booking is already assigned.')
        return redirect('/myapp/viewbookings/')

    e = Agent.objects.get(LOGIN=request.user)
    c = Guide.objects.get(id=request.POST['guide'], AGENT=e)
    d = Assign_package()
    d.BOOKING = a
    d.GUIDE = c
    d.PACKAGE = a.PACKAGE
    d.status = 'assigned'
    d.date = a.booked_date
    d.save()
    a.status = 'Assigned'
    a.save()

    return redirect('/myapp/viewbookings/')


def viewbookings(request):
    a=Agent.objects.get(LOGIN=request.user)
    b=Package.objects.filter(AGENT=a)
    c=Booking.objects.filter(PACKAGE__in=b)
    return render(request,'agent/view_bookings.html',{'data':c})

def view_assigned_package(request):
    a=Guide.objects.get(LOGIN=request.user)
    b = Assign_package.objects.filter(GUIDE=a)
    return render(request, 'guide/view_assigned_package.html', {'data': b})


def guide_approve_package(request,id):
    b = Guide.objects.get(LOGIN=request.user)
    a = Assign_package.objects.get(id=id, GUIDE=b)
    a.status="Approved By Guide"
    a.save()
    return redirect('/myapp/view_assigned_package/')

def guide_reject_package(request,id):
    b = Guide.objects.get(LOGIN=request.user)
    a = Assign_package.objects.get(id=id, GUIDE=b)
    a.status="Rejected By Guide"
    a.save()
    return redirect('/myapp/view_assigned_package/')

def view_assigned_guide(request):
    a = UserProfile.objects.get(LOGIN=request.user)
    b = Booking.objects.filter(USER=a)
    c = Assign_package.objects.filter(BOOKING__in=b)
    return render(request, 'user/view_assigned_guide.html', {'data': c})


def view_popular_places(request):
    a=WildlifePlace.objects.all()
    return render(request,'user/view_popular_places.html',{'data':a})

def review_places(request,id):
    request.session['id']=id
    return render(request,'user/Review_places.html')

def review_places_post(request):
    a=request.POST['review']
    b=request.POST['rating']
    c = request.user.userprofile
    d=WildlifePlace.objects.get(id=request.session['id'])
    e=Rating()
    e.review=a
    e.rating=b
    e.USER=c
    e.PLACE=d
    e.save()
    return redirect('/myapp/view_review/')

def view_review(request):
    a=Rating.objects.all()
    return render(request,'user/view_review.html',{'data':a})

def view_user_ratings(request):
    a=Agent.objects.get(LOGIN=request.user)
    b=Package.objects.filter(AGENT=a)
    c=Rating.objects.filter(PLACE__in=b.values('PLACE'))
    return render(request,'agent/view_user_ratings.html',{'data':c})


def admin_view_reviews(request):
    a=Rating.objects.all()
    return render(request,'admin/view_reviews.html',{'data':a})

def admin_view_popular_places(request):
    a=WildlifePlace.objects.all()
    return render(request,'admin/view_popular_places.html',{'data':a})

def send_complaint(request):
    return render(request,'user/send_complaint.html')

def send_complaint_post(request):
    a=request.POST['complaint']
    c=UserProfile.objects.get(LOGIN=request.user)
    b=Complaint()
    b.complaint=a
    b.reply = ''
    b.date=date.today()
    b.USER=c
    b.save()
    return redirect('/myapp/view_complaint/')

def view_complaint(request):
    a=UserProfile.objects.get(LOGIN=request.user)
    b=Complaint.objects.filter(USER=a)
    return render(request,'user/view_complaint.html',{'data':b})

def admin_send_reply(request,id):
    request.session['id']=id
    return render(request,'admin/send_reply.html')

def admin_send_reply_post(request):
    a=request.POST['reply']
    b=Complaint.objects.get(id=request.session['id'])
    b.reply=a
    b.save()
    return redirect('/myapp/admin_view_complaint/')

def admin_view_complaint(request):
    a=Complaint.objects.all()
    return render(request,'admin/view_complaint.html',{'data':a})

def animal_detection(request):
    return render(request,'user/animal_detection.html')

def animal_detection_post(request):
    a=request.FILES['image']

    image=tf.keras.utils.load_img(a.file,target_size=(224,224))
    image_array=tf.keras.utils.img_to_array(image)
    image_array=np.expand_dims(image_array,axis=0)
    image_array=preprocess_input(image_array)

    result=model.predict(image_array,verbose=0)
    predicted_class=np.argmax(result[0])
    confidence=np.max(result[0])*100

    b=AnimalImage()
    b.image=a
    b.prediction=classes[predicted_class]
    b.confidence=float(confidence)
    b.USER=request.user
    b.save()

    return JsonResponse({
        'success': True,
        'prediction': b.prediction,
        'confidence': b.confidence,
        'image_url': b.image.url
    })





def animal_chat(request):

    try:
        a = request.POST['question']

        e = AnimalImage.objects.filter(
            USER=request.user
        ).order_by('-id').first()

        if e:
            animal = e.prediction
        else:
            animal = "wildlife"

        b = db.similarity_search(a, k=4)

        context = ""

        for i in b:
            context = context + i.page_content + "\n"

        prompt = f"""
        Answer using only the information in the context.

        Animal: {animal}

        Context:
        {context}

        Question:
        {a}

        If the answer is not available, say I don't know.
        """

        c = llm.invoke(prompt)

        d = AnimalChat()
        d.USER = request.user
        d.animal = animal
        d.question = a
        d.answer = c.content
        d.save()

        return JsonResponse({
            'success': True,
            'animal': animal,
            'question': a,
            'answer': c.content
        })

    except Exception as e:

        import traceback
        traceback.print_exc()

        return JsonResponse({
            'success': False,
            'message': str(e)
        }, status=500)




def guide_add_report(request):
    a = Guide.objects.get(LOGIN=request.user)
    b = Assign_package.objects.filter(GUIDE=a)
    return render(request, 'guide/add_report.html', {'data': b})


def guide_add_report_post(request):
    a = request.POST['package']
    b = request.POST['report']
    c = request.POST['update']
    e = Guide.objects.get(LOGIN=request.user)
    d = Assign_package.objects.get(id=a, GUIDE=e)
    f = TourReport()
    f.ASSIGN = d
    f.report = b
    f.update = c
    f.save()
    return redirect('/myapp/guide_view_tour_reports/')


def agent_view_tour_reports(request):
    a = Agent.objects.get(LOGIN=request.user)
    b = TourReport.objects.filter(ASSIGN__PACKAGE__AGENT=a)
    return render(request, 'agent/view_tour_reports.html', {'data': b})

def guide_view_tour_reports(request):
    a = Guide.objects.get(LOGIN=request.user)
    b = TourReport.objects.filter(ASSIGN__GUIDE=a)
    return render(request, 'guide/view_tour_reports.html', {'data': b})


def agent_edit_guide(request, id):
    request.session['id'] = id
    a = Guide.objects.get(id=id)
    return render(request, 'agent/edit_guide.html', {'data': a})

def agent_edit_guide_post(request):
    a=request.POST['name']
    b=request.POST['email']
    c=request.POST['phone']
    d=request.POST['place']
    f=Guide.objects.get(id=request.session['id'])
    f.name=a
    f.email=b
    f.phone=c
    f.place=d
    if 'image' in request.FILES:
        f.photo=request.FILES['image']
    f.save()
    return redirect('/myapp/viewguides/')

def editwildlifeplaces(request, id):
    request.session['id'] = id
    a = WildlifePlace.objects.get(id=id)
    return render(request, 'admin/editwildlifeplaces.html', {'data': a})

def editwildlifeplaces_post(request):
    a = request.POST['place_name']
    b = request.POST['description']
    c = request.POST['location']
    d = request.POST['type']
    e = request.POST['latitute']
    f = request.POST['longitude']
    g = WildlifePlace.objects.get(id=request.session['id'])
    g.place_name = a
    g.description = b
    g.location = c
    g.type = d
    g.latitute = e
    g.longitude = f
    if 'image' in request.FILES:
        g.image = request.FILES['image']

    g.save()
    return redirect('/myapp/admin_view_popular_places/')


def admin_delete_wildlifeplace(request, id):
    a = WildlifePlace.objects.get(id=id)
    a.delete()
    return redirect('/myapp/admin_view_popular_places/')


def agent_delete_guide(request, id):
    a = Agent.objects.get(LOGIN=request.user)
    b = Guide.objects.get(id=id, AGENT=a)
    c = b.LOGIN
    b.delete()
    c.delete()
    return redirect('/myapp/viewguides/')





