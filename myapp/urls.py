"""
URL configuration for WildscanAi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [

    path('login_page/',views.login_page),
    path('login_post/',views.login_post),
    path('user_register/',views.user_register),
    path('user_register_post/',views.user_register_post),
    path('agent_register/',views.agent_register),
    path('agent_register_post/',views.agent_register_post),
    path('guide_register/',views.guide_register),
    path('guide_register_post/',views.guide_register_post),
    path('agent_home/',views.agent_home),
    path('guide_home/',views.guide_home),
    path('user_home/',views.user_home),
    path('admin_home/',views.admin_home),
    path('verify_agent/',views.verify_agent),
    path('admin_approve_agent/<id>',views.admin_approve_agent),
    path('admin_reject_agent/<id>',views.admin_reject_agent),
    path('agentchange_password/',views.agentchange_password),
    path('agentchange_password_post/',views.agentchange_password_post),
    path('guidechange_password/',views.guidechange_password),
    path('guidechange_password_post/',views.guidechange_password_post),
    path('userchange_password/',views.userchange_password),
    path('userchange_password_post/',views.userchange_password_post),
    path('agentview_profile/',views.agentview_profile),
    path('guideview_profile/',views.guideview_profile),
    path('userview_profile/',views.userview_profile),
    path('editagentprofile/',views.editagentprofile),
    path('agentditprofilepost/',views.agentditprofilepost),
    path('editguideprofile/',views.editguideprofile),
    path('guideeditprofilepost/',views.guideeditprofilepost),
    path('edituserprofile/',views.edituserprofile),
    path('usereditprofilepost/',views.usereditprofilepost),
    path('admin_view_users/',views.admin_view_users),
    path('addtourismpackage/',views.addtourismpackage),
    path('addwildlifeplacepost/',views.addwildlifeplacepost),
    path('edittourismpackage/<id>',views.edittourismpackage),
    path('edittourismpackagepost/',views.edittourismpackagepost),
    path('viewtourismpackage/',views.viewtourismpackage),
    path('deletetourismpackage/<id>',views.deletetourismpackage),
    path('viewguides/',views.viewguides),
    path('addpackage/',views.addpackage),
    path('addpackagepost/',views.addpackagepost),
    path('viewpackage/',views.viewpackage),
    path('editpackage/<id>',views.editpackage),
    path('editpackagepost/',views.editpackagepost),
    path('deletepackage/<id>',views.deletepackage),
    path('package_booking/',views.package_booking),
    path('package_booking_post/',views.package_booking_post),
    path('viewbooking/',views.viewbooking),
    path('view_booked_package/',views.view_booked_package),
    path('assignguide/<id>',views.assignguide),
    path('assignguidepost/',views.assignguidepost),
    path('viewbookings/',views.viewbookings),
    path('view_assigned_package/',views.view_assigned_package),
    path('guide_approve_package/<id>',views.guide_approve_package),
    path('guide_reject_package/<id>',views.guide_reject_package),
    path('view_assigned_guide/',views.view_assigned_guide),
    path('view_popular_places/',views.view_popular_places),
    path('review_places/<id>',views.review_places),
    path('review_places_post/',views.review_places_post),
    path('view_review/',views.view_review),
    path('view_user_ratings/',views.view_user_ratings),
    path('admin_view_reviews/',views.admin_view_reviews),
    path('admin_view_popular_places/',views.admin_view_popular_places),
    path('send_complaint/',views.send_complaint),
    path('send_complaint_post/',views.send_complaint_post),
    path('view_complaint/',views.view_complaint),
    path('admin_send_reply/<id>',views.admin_send_reply),
    path('admin_send_reply_post/',views.admin_send_reply_post),
    path('admin_view_complaint/',views.admin_view_complaint),
    path('animal_chat/',views.animal_chat),
    path('animal_detection/',views.animal_detection),
    path('animal_detection_post/',views.animal_detection_post),
    path('guide_add_report/', views.guide_add_report),
    path('guide_add_report_post/', views.guide_add_report_post),
    path('agent_view_tour_reports/', views.agent_view_tour_reports),
    path('guide_view_tour_reports/', views.guide_view_tour_reports),
    path('agent_edit_guide/<id>', views.agent_edit_guide),
    path('agent_edit_guide_post/', views.agent_edit_guide_post),
    path('editwildlifeplaces/<id>', views.editwildlifeplaces),
    path('editwildlifeplaces_post/', views.editwildlifeplaces_post),
    path('admin_delete_wildlifeplace/<id>', views.admin_delete_wildlifeplace),
    path('agent_delete_guide/<id>', views.agent_delete_guide),
]
