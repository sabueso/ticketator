# -*- coding: utf-8 -*-

from django.shortcuts import render


def view_calendar(request):
    return render(request, 'core/calendar/calendar.html', {})
