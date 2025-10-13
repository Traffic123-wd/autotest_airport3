import os
import time
import allure
from datetime import datetime
import pytest
from playwright.sync_api import sync_playwright
from pytest_playwright.pytest_playwright import browser
from config1.conf import *