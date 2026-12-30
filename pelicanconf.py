#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals
import json

# See docs.getpelican.com/en/stable/settings.html

AUTHOR = u'turtlemonvh'
SITENAME = u'Systems Doing'
SITETITLE = SITENAME
SITESUBTITLE = 'Looking for beauty in the complex and the simple.'
SITEDESCRIPTION = 'Thoughts and writings'
SITEURL = 'https://turtlemonvh.github.io/'
#SITEURL = 'http://localhost:8000/'

# FIXME: Change to favicon: https://stackoverflow.com/questions/31270373/how-to-add-a-favicon-to-a-pelican-blog
SITELOGO = '//s.gravatar.com/avatar/fdb8ce54c398b1aa794833a601507361?s=120'

# https://github.com/getpelican/pelican-themes
# http://www.pelicanthemes.com/
THEME = 'pelican-themes/Flex'

DEFAULT_CATEGORY = 'Articles'
DEFAULT_METADATA = {
    'status': 'draft',
}

PATH = 'content'
STATIC_PATHS = ['images', 'pdfs', 'static']
CUSTOM_CSS = 'static/custom.css'

TIMEZONE = 'America/New_York'

DEFAULT_LANG = u'en'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Blogroll
LINKS = (
    ('hire me', 'https://vhsdsolutions.com/'),
    ('resume', 'https://www.dropbox.com/scl/fi/sli8ku78vekeug30whpte/TVH-Resume-2026-09-09.pdf?rlkey=2bodj0lod36ib72s0vm5mmr5r&st=8byf6og1&raw=1'),
)

# Social widget
SOCIAL = (
    # Font Awesome 6.1.1 in the Flex theme has no X icon; content/static/custom.css adds it
    ('x-twitter', 'https://x.com/turtlemonvh'),
    ('github', 'https://github.com/turtlemonvh'),
    ('linkedin', 'https://www.linkedin.com/in/vanheetm'),
    ('stack-overflow', 'http://stackoverflow.com/users/790075/turtlemonvh'),
)

GITHUB_URL = 'https://github.com/turtlemonvh'
TWITTER_USERNAME = 'turtlemonvh'

DEFAULT_PAGINATION = 10

# http://docs.getpelican.com/en/stable/settings.html#reading-only-modified-content
#LOAD_CONTENT_CACHE = True
CHECK_MODIFIED_METHOD = 'mtime'

#THEME_COLOR_AUTO_DETECT_BROWSER_PREFERENCE = True
#THEME_COLOR_ENABLE_USER_OVERRIDE = True

## Load credentials from json file that is NOT checked in
with open("credentials.json") as f:
    creds = json.load(f)

## Plugins

PLUGIN_PATHS = ["pelican-plugins"]
#PLUGINS += [u"thumbnailer"]

# https://disqus.com/admin/
# https://turtlemonvh-github-io.disqus.com/admin/
# https://disqus.com/api/applications/
DISQUS_SITENAME = creds['disqus']['sitename']
DISQUS_SECRET_KEY = creds['disqus']['secret_key']
DISQUS_PUBLIC_KEY = creds['disqus']['public_key']

# Uncomment following line if you want document-relative URLs when developing
#RELATIVE_URLS = True
DISABLE_URL_HASH = True
