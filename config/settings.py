import os

import environs

env = environs.Env()

BASE_DIR = environs.Path(__file__).parent.parent

TEMPLATE_ROOT = BASE_DIR.joinpath("templates")

DEBUG = env.bool("DJANGO_DEBUG", default=False)

ADMINS = ()

MANAGERS = ADMINS

TIME_ZONE = "America/Chicago"

LANGUAGE_CODE = "en-us"

SITE_ID = 2

USE_I18N = True

USE_ETAGS = True

TIME_ZONE = "America/Chicago"
LANGUAGE_CODE = "en-us"

DATABASES = {"default": env.dj_db_url("DATABASE_URL", default="postgres://postgres@db/postgres")}

DEFAULT_AUTO_FIELD = "django.db.models.AutoField"

MEDIA_ROOT = str(BASE_DIR.joinpath("media"))
MEDIA_URL = "/media/"

STATIC_ROOT = str(BASE_DIR.joinpath("staticfiles"))
STATIC_URL = "/static/"
STATICFILES_DIRS = (str(BASE_DIR.joinpath("frontend")),)

# Make this unique, and don't share it with anybody.
SECRET_KEY = os.environ.get("SECRET_KEY")

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [str(TEMPLATE_ROOT.joinpath("defaults"))],
        "APP_DIRS": True,
        "OPTIONS": {
            "builtins": [
                "heroicons.templatetags.heroicons",
            ],
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "core.context_processors.google_maps",
            ],
        },
    }
]

ROOT_URLCONF = "config.urls"

# Middleware
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django_htmx.middleware.HtmxMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.contrib.flatpages.middleware.FlatpageFallbackMiddleware",
    "django.contrib.redirects.middleware.RedirectFallbackMiddleware",
]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.flatpages",
    "django.contrib.humanize",
    "django.contrib.messages",
    "django.contrib.postgres",
    "django.contrib.redirects",
    "django.contrib.sessions",
    "django.contrib.sitemaps",
    "django.contrib.sites",
    "django.contrib.staticfiles",
]

INSTALLED_APPS += [
    # "storages",
    "ajaximage",
    "django_crawl",
    "django_filters",
    "django_htmx",
    "django_prodserver",
    "django_q",
    "django_tailwind_cli",
    "django_thumbor",
    "django_typer",
    "favicon",
    "heroicons",
    "markdownify.apps.MarkdownifyConfig",
    "micawber.contrib.mcdjango",
    "neapolitan",
    "ninja",
    "robots",
    "simple_open_graph",
    "syncr.flickr",
    "syncr.twitter",
    "taggit",
    # Health checks
    "health_check",
]

INSTALLED_APPS += [
    "blog",
    "core",
    "events",
    "faq",
    "links",
    "locations",
    "members",
    "news",
    "photos",
    "races",
    "runs",
    "sponsors",
]

# Logging

# LOGGING = {
#     "version": 1,
#     "disable_existing_loggers": True,
#     "formatters": {
#         "verbose": {
#             "format": "%(levelname)s %(asctime)s %(module)s %(process)d %(thread)d %(message)s"
#         },
#         "simple": {"format": "%(levelname)s %(message)s"},
#     },
#     "handlers": {
#         "null": {"level": "DEBUG", "class": "logging.NullHandler"},
#         "console": {
#             "level": "DEBUG",
#             "class": "logging.StreamHandler",
#             "formatter": "verbose",
#         },
#         "mail_admins": {
#             "level": "ERROR",
#             "class": "django.utils.log.AdminEmailHandler",
#             # 'filters': ['special']
#         },
#     },
#     "loggers": {
#         "django": {"handlers": ["null"], "propagate": True, "level": "INFO"},
#         "django.request": {
#             "handlers": ["mail_admins"],
#             "level": "ERROR",
#             "propagate": False,
#         },
#         "trailhawks": {
#             "handlers": ["console"],
#             "level": "DEBUG",
#             # 'filters': ['special']
#         },
#     },
# }

TEST_RUNNER = "django.test.runner.DiscoverRunner"

ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=list())

CSRF_TRUSTED_ORIGINS = env.list("CSRF_TRUSTED_ORIGINS", default=list())

ADMIN_URL = env("ADMIN_URL", default="admin/")

# Django's default (/accounts/profile/) doesn't exist here.
LOGIN_REDIRECT_URL = "/"

# Redirect signed-in users who re-submit a login form (e.g. 1Password autofill + Enter).
CSRF_FAILURE_VIEW = "config.views.csrf_failure"

# Client-side Google Maps key (used on the race detail map). Set per environment
# via the GOOGLE_MAPS_API_KEY env var (managed in Coolify). Restrict the key by
# HTTP referrer in the Google Cloud console. When unset, the map is simply not
# rendered rather than shipping a broken request.
GOOGLE_MAPS_API_KEY = env.str("GOOGLE_MAPS_API_KEY", default="")

MACHINE_TAG_NAMESPACE = "trailhawks"

# Removing deprecation nagging...
DJANGO_MARKUP_IGNORE_WARNINGS = True

TWITTER = {
    "username": env("TWITTER_USERNAME", default=""),
    "password": env("TWITTER_PASSWORD", default=""),
}

FLICKR = {
    "key": env("FLICKR_KEY", default=""),
    "secret": env("FLICKR_SECRET", default=""),
    "username": env("FLICKR_USERNAME", default=""),
}

DEFAULT_FROM_EMAIL = env("DEFAULT_FROM_EMAIL", default="")
EMAIL_HOST = env("EMAIL_HOST", default="")
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD", default="")
EMAIL_HOST_USER = env("EMAIL_HOST_USER", default="")
EMAIL_PORT = env("EMAIL_PORT", default="")
EMAIL_USE_TLS = env("EMAIL_USE_TLS", default="")
# PAGEDOWN_IMAGE_UPLOAD_ENABLED = env.bool("PAGEDOWN_IMAGE_UPLOAD_ENABLED", default=True)
# PAGEDOWN_IMAGE_UPLOAD_UNIQUE = env.bool("PAGEDOWN_IMAGE_UPLOAD_UNIQUE", default=True)
RUNSIGNUP_KEY = env("RUNSIGNUP_KEY", default="")
RUNSIGNUP_SECRET = env("RUNSIGNUP_SECRET", default="")
RUNSIGNUP_URL = env("RUNSIGNUP_URL", default="")
SERVER_EMAIL = env("SERVER_EMAIL", default="")
THUMBOR_SECURITY_KEY = env("THUMBOR_SECURITY_KEY", default="")
THUMBOR_SERVER = env("THUMBOR_SERVER", default="")

# Django-Q settings

Q_CLUSTER = {
    "bulk": 10,
    "max_attempts": 1,
    "name": "trailhawks",
    "orm": "default",
    "queue_limit": 50,
    "recycle": 500,
    "retry": 120,
    "timeout": 90,
    "workers": 2,
}

MARKDOWNIFY = {
    "default": {
        "WHITELIST_TAGS": [
            "a",
            "h1",
            "h2",
            "h3",
            "h4",
            "h5",
            "h6",
            "img",
            "p",
            "strong",
        ],
    },
}

TAILWIND_CLI_AUTOMATIC_DOWNLOAD = env.bool("TAILWIND_CLI_AUTOMATIC_DOWNLOAD", default=True)
TAILWIND_CLI_DIST_CSS = env.str("TAILWIND_CLI_DIST_CSS", default="css/tailwind.css")
TAILWIND_CLI_SRC_CSS = env.str("TAILWIND_CLI_SRC_CSS", default="frontend/index.css")
TAILWIND_CLI_VERSION = env.str("TAILWIND_CLI_VERSION", default="4.2.1")

PYDANTIC_AI_MODEL = env("PYDANTIC_AI_MODEL", default="openai-responses:gpt-5.6-luna")

# No "web" entry: start-web.sh runs uwsgi directly, not through prodserver.
PRODUCTION_PROCESSES = {
    "worker": {
        "BACKEND": "django_prodserver.backends.workers.django_q2.DjangoQ2Worker",
        "ARGS": {},
    },
}
