import sys
import os
from pages.open_page1 import *
from pages.open_api_docs1 import *
from pages.authentication import *
from pages.base_url import *
from pages.responses import *
from pages.errors import *
from pages.cod_http import *
from pages.pagination import *
from pages.token import *

def test_open(page, open_main_page):
    open_main_page()

def test_open_api_docs(page, open_api):
    open_api()

def test_open_authentication(page, open_authen):
    open_authen()

def test_open_base_url(page, open_base_url1):
    open_base_url1()

def test_open_responses(page, open_response):
    open_response()


def test_open_errors(page, open_errors1):
    open_errors1()

def test_open_status_cod_http(page, status_cod_http):
    status_cod_http()


def test_open_pagination(page, open_pagination1):
    open_pagination1()


def test_open_generate_token(page, generate_token):
    generate_token()


