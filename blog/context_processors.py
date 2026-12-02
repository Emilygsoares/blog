# blog\context_processors.py

from django.contrib.sites.shortcuts import get_current_site          

def site_globals(request):
    site = get_current_site(request)
    return {
        'ownername': 'Milizinha',
        'show_aside': True,
        'site_name': site.name                                       
    }