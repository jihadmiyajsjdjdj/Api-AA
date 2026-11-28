#!/usr/bin/env python3
"""
USA NAMBAR BOT
Python 3.10+ | python-telegram-bot 22.7+ | SQLite

Before running, edit BOT_TOKEN and OWNER_ID in the CONFIG section below.
The bot stores data in bot_data.sqlite3 beside this script by default.
"""

# ============================= BOT CONFIG =============================
# এখানে শুধু BotFather থেকে পাওয়া নতুন Bot Token এবং Owner Telegram ID বসাবেন।
BOT_TOKEN = "8931539123:AAFJIZ2STzYJOi6c1GOA392T--IQtQ-EPbc"
OWNER_ID = 8793632131
# ======================================================================

import os
import re
import html
import sqlite3
import sys
import subprocess
import importlib.util

# Auto-install the bot framework if the hosting Python image does not include it.
# This keeps deployment to a single .py file; network access is required on first boot.
if importlib.util.find_spec("telegram") is None:
    subprocess.check_call([
        sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
        "python-telegram-bot>=22.7,<23"
    ])

import logging
import asyncio
import json
import uuid
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from pathlib import Path
import secrets
import string
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
from decimal import Decimal, InvalidOperation
from types import SimpleNamespace

from telegram import (
    Update, InlineKeyboardButton as _InlineKeyboardButton, InlineKeyboardMarkup, CopyTextButton,
    ReplyKeyboardMarkup, KeyboardButton as _KeyboardButton, BotCommand, MenuButtonCommands
)
from telegram.constants import ParseMode
from telegram.error import BadRequest
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler,
    ContextTypes, PicklePersistence, filters
)

PREMIUM_BUTTON_EMOJI_IDS = {
    '🏴\U000e0067\U000e0062\U000e0077\U000e006c\U000e0073\U000e007f': '5911297801702084799',
    '🏴\U000e0067\U000e0062\U000e0073\U000e0063\U000e0074\U000e007f': '5911460091336331851',
    '🏴\U000e0067\U000e0062\U000e0065\U000e006e\U000e0067\U000e007f': '5913475719488344315',
    '👨\u200d⚖️': '5334763399299506604',
    '👨\u200d⚖': '5334763399299506604',
    '1️⃣': '5352651766288652742',
    '2️⃣': '5355186458418257716',
    '3️⃣': '5352867219028091093',
    '4️⃣': '5352566657216714037',
    '5️⃣': '5353086880835474989',
    '6️⃣': '5354859211975071385',
    '7️⃣': '5352859127309707652',
    '8️⃣': '5352957533600389988',
    '9️⃣': '5353060913463204207',
    '⚠️': '5336944168944047463',
    '✏️': '5395444784611480792',
    '⚙️': '5420155432272438703',
    '🇺🇸': '5913463998522592692',
    '🇺🇦': '5911406692007941050',
    '🇵🇱': '5913550391789752571',
    '🇰🇿': '5913724621433082323',
    '🇨🇳': '5913779335021466780',
    '🇦🇿': '5911197578640233518',
    '🇪🇺': '5911106310585193018',
    '🇦🇲': '5913272455866093666',
    '🇷🇺': '5913274246867456342',
    '🇺🇿': '5911051846104912282',
    '🇩🇪': '5911096835887337583',
    '🇯🇵': '5913293711659241040',
    '🇹🇷': '5910995113881901195',
    '🇧🇾': '5911011185649521599',
    '🇬🇧': '5913443365499703513',
    '🇮🇳': '5913754823643107921',
    '🇧🇷': '5911148568768418614',
    '🇿🇲': '5913564754160389778',
    '🇾🇪': '5913346492512341993',
    '🇻🇳': '5913428887164949581',
    '🇻🇦': '5911211932420938860',
    '🇻🇺': '5913511535220625585',
    '🇺🇾': '5913623088406204470',
    '🇦🇪': '5913726554168365343',
    '🇺🇬': '5913488939397681980',
    '🇹🇲': '5913315521503170180',
    '🇹🇳': '5911332947419468671',
    '🇹🇹': '5911228635548750294',
    '🇹🇬': '5913423260757790970',
    '🇹🇭': '5913617968805187987',
    '🇹🇿': '5911418949844603556',
    '🇹🇯': '5911287639809463107',
    '🇨🇭': '5913271227505448072',
    '🇸🇪': '5911156510162949403',
    '🇸🇿': '5913374525763883286',
    '🇸🇷': '5913275539652611719',
    '🇸🇩': '5911387497799094470',
    '🇪🇸': '5911193287967904547',
    '🇱🇰': '5911293163137406640',
    '🇸🇸': '5911406262511211744',
    '🇿🇦': '5911203119148044594',
    '🇸🇴': '5911397852965244436',
    '🇸🇧': '5911482712929080608',
    '🇸🇮': '5913431983836368644',
    '🇸🇰': '5913751666842145020',
    '🇸🇬': '5911531460808051849',
    '🇸🇱': '5911210450657218661',
    '🇸🇨': '5911185183364616913',
    '🇷🇸': '5913592598433369871',
    '🇸🇳': '5910995302860461643',
    '🇸🇹': '5913574331937462345',
    '🇸🇲': '5913587968458625465',
    '🇼🇸': '5913325971158602854',
    '🇰🇳': '5913691898077253637',
    '🇻🇨': '5911318941531116255',
    '🇱🇨': '5911243659344351824',
    '🇵🇸': '5913684768431541668',
    '🇷🇼': '5911455229433352234',
    '🇷🇴': '5913460373570195273',
    '🇶🇦': '5911260864983339619',
    '🇵🇷': '5911504350974317480',
    '🇵🇹': '5911023653939581472',
    '🇵🇭': '5911268638874145162',
    '🇵🇪': '5911207993935925780',
    '🇵🇾': '5911014265141072316',
    '🇵🇬': '5911107251183030903',
    '🇵🇦': '5913428968769327174',
    '🇵🇼': '5911283903187915549',
    '🇵🇰': '5913705895375672082',
    '🇴🇲': '5913570801474343473',
    '🇳🇴': '5913617397574537046',
    '🇳🇬': '5911143844304393105',
    '🇳🇪': '5911270086278124251',
    '🇳🇿': '5913640044937089340',
    '🇳🇱': '5913367645226275100',
    '🇳🇵': '5913496520014958723',
    '🇳🇦': '5911108535378252443',
    '🇲🇿': '5911333419865871464',
    '🇲🇦': '5911482111633658301',
    '🇲🇪': '5913239436157522151',
    '🇲🇳': '5911041383564580038',
    '🇲🇨': '5911245347266500057',
    '🇲🇩': '5913456847402045950',
    '🇲🇻': '5913501399097806832',
    '🇲🇱': '5911305266355245916',
    '🇲🇹': '5911023714069123567',
    '🇧🇲': '5913680005312811090',
    '🇲🇶': '5911378005921370347',
    '🇲🇭': '5913235935759175692',
    '🇲🇺': '5913291113204027321',
    '🇲🇽': '5913687302462246518',
    '🇫🇲': '5911271104185373336',
    '🇲🇾': '5913654360063087453',
    '🇰🇪': '5911154710571651231',
    '🇲🇬': '5913766918271012920',
    '🇲🇰': '5913394029210374721',
    '🇱🇺': '5913390842344640293',
    '🇱🇹': '5911172315642597775',
    '🇱🇮': '5911166650580734660',
    '🇱🇾': '5911236989260140996',
    '🇱🇷': '5913324167272337727',
    '🇰🇮': '5911294443037660118',
    '🇽🇰': '5911433681582429010',
    '🇰🇼': '5913290705182134003',
    '🇰🇬': '5911202161370337549',
    '🇱🇦': '5913718526874489279',
    '🇱🇻': '5913738489882480243',
    '🇱🇧': '5911504273664905447',
    '🇱🇸': '5911059881988723711',
    '🇮🇩': '5913479361620611038',
    '🇮🇷': '5911308891307643032',
    '🇮🇶': '5911382442622587735',
    '🇮🇪': '5913440715504881532',
    '🇮🇱': '5911471936856134692',
    '🇮🇹': '5913688444923547525',
    '🇯🇲': '5913232280742006526',
    '🇯🇴': '5913234136167878475',
    '🇮🇸': '5911047899029967246',
    '🇭🇺': '5913767635530551104',
    '🇭🇳': '5911406889576436289',
    '🇭🇹': '5913459789454643194',
    '🇬🇾': '5913579412883771480',
    '🇬🇼': '5911398694778836149',
    '🇬🇳': '5913471858312744319',
    '🇬🇹': '5913324858762072330',
    '🇬🇩': '5913228063084121946',
    '🇬🇷': '5911210399117611448',
    '🇬🇭': '5913391155877252952',
    '🇬🇪': '5913434771270144023',
    '🇬🇲': '5913657267755945883',
    '🇬🇦': '5911037896051137264',
    '🇫🇷': '5913605586414473124',
    '🇫🇮': '5911041344909873378',
    '🇫🇯': '5911393832875856716',
    '🇪🇹': '5911078333168227043',
    '🇩🇴': '5911152099231536123',
    '🇹🇱': '5911141915864076479',
    '🇪🇨': '5911273865849347408',
    '🇪🇬': '5913694831539916769',
    '🇸🇻': '5913238624408703010',
    '🇪🇪': '5910986042910969906',
    '🇩🇲': '5911377121158107430',
    '🇩🇯': '5911407709915190157',
    '🇩🇰': '5911206009661034712',
    '🇨🇾': '5911023550860366409',
    '🇭🇷': '5913692684056269311',
    '🇨🇷': '5911261745451635030',
    '🇨🇬': '5911338788574990168',
    '🇨🇩': '5913770362834783827',
    '🇰🇲': '5911338582416560604',
    '🇰🇭': '5913699998385573485',
    '🇨🇲': '5911172109484167745',
    '🇨🇦': '5913623736946265914',
    '🇨🇻': '5913571501554012193',
    '🇨🇫': '5913443245240619222',
    '🇹🇩': '5913299849167507310',
    '🇨🇿': '5911198691036764307',
    '🇨🇱': '5911470957603592832',
    '🇨🇴': '5913773060074246009',
    '🇧🇮': '5913766441529642752',
    '🇧🇼': '5911513782722499475',
    '🇧🇦': '5913700002680541032',
    '🇧🇴': '5913638795101606133',
    '🇧🇹': '5913236734623093021',
    '🇧🇯': '5913735869952430547',
    '🇦🇷': '5913573356979884082',
    '🇦🇺': '5913632326880858455',
    '🇦🇹': '5911338831524664592',
    '🇧🇸': '5911451643135660214',
    '🇧🇭': '5913581663446634403',
    '🇧🇩': '5911365056594973179',
    '🇧🇧': '5911016996740272263',
    '🇧🇪': '5913529642802745141',
    '🇧🇿': '5913355005137522807',
    '🇦🇬': '5913389025573475085',
    '🇦🇴': '5913753316109586411',
    '🇦🇩': '5911314702398396902',
    '🇩🇿': '5913782968563800236',
    '🇦🇱': '5911357458797826163',
    '🇦🇫': '5913492040364068694',
    '🇿🇼': '5911092502265336396',
    '🇨🇺': '5431551436502611633',
    '🇰🇵': '5434142701941437163',
    '🇻🇪': '5434009132753499322',
    '🇸🇾': '5433910876786670092',
    '🇲🇲': '5433666360003540231',
    '🇳🇮': '5334807849418003620',
    '🇰🇷': '5913371673905598425',
    '🇬🇶': '5911306279967529251',
    '🇬🇱': '5292014752283774878',
    '🇫🇴': '5296469342039327674',
    '🇨🇮': '5222233374948602940',
    '🇧🇳': '5911336409163109113',
    '🇧🇬': '5294329219965272288',
    '🇧🇫': '5913407764515786948',
    '🇪🇷': '5433723401464198287',
    '🇲🇼': '5433968339154122439',
    '🇲🇷': '5433859405898594234',
    '🇳🇷': '5434131139889478358',
    '🇸🇦': '4985897134424328239',
    '🇹🇴': '5433640100573491806',
    '🇹🇻': '5433684690923961019',
    '🇹🇼': '5366187256937726720',
    '🇭🇰': '5292166459118606932',
    '🇲🇴': '6323557758096377611',
    '✈️': '5429136513831057777',
    '➖': '5870818207383686839',
    '🚫': '5334807341109908955',
    '😒': '5334763399299506604',
    '🖥': '5334880948259427772',
    '🌐': '5334590977837403844',
    '🌟': '5431358656895568355',
    '🕓': '5336983442125001376',
    '⌛': '5337172996211648018',
    '💬': '5429612632430654504',
    '🔐': '5337255927735163754',
    '🍏': '5337132498965010628',
    '❔': '5336850036145823599',
    '🔥': '5337267511261960341',
    '💸': '5429612421977253466',
    '🥚': '5348390922507817684',
    '🐁': '5348494358205207761',
    '🧻': '5348486915026884464',
    '⚗': '5346311574221000149',
    '🛴': '5348075478634766440',
    '📊': '5353032893096567467',
    '🔢': '5226929552319594190',
    '👤': '5352861489541714456',
    '📁': '5352721946054268944',
    '🚀': '5352597830089347330',
    '💎': '5352838545826420397',
    '📍': '5352922460897452503',
    '👋': '5353027129250453493',
    '✅': '5352694861990501856',
    '🔤': '5352727417842606016',
    '📣': '5352980533150259581',
    '📤': '5353001161878182134',
    '✨': '5352552689983067014',
    '🔹': '5352638632278660622',
    '🎙': '5355102594886833928',
    '💴': '5352985330628730418',
    '📅': '5352585194295564660',
    '📴': '5352974971167611327',
    '📱': '5337132498965010628',
    '🔗': '5420517437885943844',
    '❌': '5420130255174145507',
    '🫂': '5420145051336485498',
    '➕': '5420323438508155202',
    '🗑': '5422557736330106570',
    '🎁': '5420396762189831222',
    '➤': '5420618897898381296',
    '🏢': '5420156334215565595',
    '💳': '5190899075968441286',
    '📝': '5192739271886282680',
    '🛡': '5190447043545438788',
    '🤝': '5192805934073685937',
    '💰': '5190576863226933563',
    '👀': '5190645917711114179',
    '🕹': '5193100774988617665',
    '🟢': '5192812028632274956',
    '🧪': '5190781475468915802',
    '🎨': '5190751148704833975',
    '📂': '5257969839313526622',
    '🌍': '5780471598922337683',
    '📌': '5318986077455795572',
    '📢': '5789428375261023681',
    '🆔': '5226929552319594190',
    '📈': '5352877703043258544',
    '🔔': '5352980533150259581',
    '🏦': '5431552076452766597',
    '🧾': '5192739271886282680',
    '🔍': '5429558795015593080',
    '🔑': '5197288647275071607',
    '🏆': '5240021484516185513',
    '🚦': '5429571662737611814',
    '👥': '5420145051336485498',
    '🎯': '5352922460897452503',
    '📶': '5429353834881261942',
    '⏳': '5337172996211648018',
    '🔸': '5429576112323732785',
    '🎉': '5420396762189831222',
    '💵': '5429612421977253466',
    '👑': '5352838545826420397',
    '↳': '5420618897898381296',
    '📘': '5429172110520003976',
    '📸': '5429478178479447442',
    '🪟': '5979047775470358891',
    '🎵': '5429235839244739644',
    '💱': '5429438106434575354',
    '👻': '5429398137468919845',
    '🚗': '5298715455316303708',
    '🎬': '5429594374524676604',
    '💜': '5429470576387335368',
    '🐦': '5431899135580087595',
    '🎥': '5431641055290235797',
    '🐼': '5336879280578138635',
    '🛵': '5336879280578138635',
    '🤖': '5429503209548847635',
    '💭': '5431378937731129128',
}

def premium_emoji(glyph):
    """Render a mapped Telegram custom emoji in HTML text/captions."""
    emoji_id = PREMIUM_BUTTON_EMOJI_IDS.get(glyph)
    return f'<tg-emoji emoji-id="{emoji_id}">{glyph}</tg-emoji>' if emoji_id else glyph

def plain_emoji_text(value):
    """Strip custom-emoji tags for a safe fallback on unsupported Bot API versions."""
    return re.sub(r'<\/?tg-emoji(?:\s+emoji-id="[^"]+")?>', '', value)

async def reply_premium(message, text, **kwargs):
    """Send Premium Emoji HTML, falling back to regular Unicode emoji if rejected."""
    try:
        return await message.reply_text(text, parse_mode=ParseMode.HTML, **kwargs)
    except BadRequest:
        log.warning("Premium emoji markup rejected; using Unicode fallback.", exc_info=True)
        return await message.reply_text(plain_emoji_text(text), **kwargs)

# ----------------------------- BUTTON COLORS -----------------------------
# Telegram inline-button styles: primary (blue), success (green), danger (red).
# Requires python-telegram-bot 22.7+ and a Telegram Bot API version supporting
# the InlineKeyboardButton "style" field. Reply-keyboard buttons cannot be colored.
def _button_style(text, callback_data=""):
    label = str(text).casefold()
    action = str(callback_data).casefold()

    danger_terms = (
        "delete", "remove", "reject", "cancel", "back", "close",
        "adm:sub", "adm:remove", "🗑", "❌", "➖", "⬅️"
    )
    success_terms = (
        "approve", "confirm", "verify", "add", "deposit", "buy",
        "adm:add", "adm:joinadd", "adm:depchadd", "➕", "✅", "🟢"
    )

    if any(term in label or term in action for term in danger_terms):
        return "danger"
    if any(term in label or term in action for term in success_terms):
        return "success"
    return "primary"


def InlineKeyboardButton(text, *args, **kwargs):
    """Create inline buttons with a color style and one Premium Emoji when supported."""
    label = str(text)
    callback = str(kwargs.get("callback_data", "") or "")
    selected_id = kwargs.get("icon_custom_emoji_id")
    selected_emoji = ""

    # Prefer the exact custom emoji already present in the authored label.
    if not selected_id:
        for emoji in sorted(PREMIUM_BUTTON_EMOJI_IDS, key=len, reverse=True):
            if emoji and emoji in label:
                selected_emoji = emoji
                selected_id = PREMIUM_BUTTON_EMOJI_IDS[emoji]
                break

    # Add a semantic Premium Emoji to text-only buttons.
    if not selected_id:
        probe = (label + " " + callback).casefold()
        semantic_icons = (
            (("admin", "owner", "user", "member"), "👤"),
            (("channel", "broadcast", "announcement"), "📢"),
            (("balance", "money", "amount", "price", "rate", "transfer"), "💰"),
            (("add", "approve", "confirm", "verify", "buy", "deposit"), "➕"),
            (("remove", "delete", "reject", "cancel"), "❌"),
            (("country", "gate", "number", "service"), "📱"),
            (("file", "batch", "stock"), "📁"),
            (("payment", "method", "bank", "usdt", "bkash", "nagad"), "💳"),
            (("support", "help", "contact"), "💬"),
            (("history", "transaction"), "🧾"),
            (("setting", "config", "custom"), "⚙️"),
            (("back", "home", "return"), "↩️"),
            (("refresh", "reload"), "🔄"),
            (("page", "next", "previous"), "🔢"),
        )
        for terms, emoji in semantic_icons:
            if any(term in probe for term in terms) and emoji in PREMIUM_BUTTON_EMOJI_IDS:
                selected_emoji = emoji
                selected_id = PREMIUM_BUTTON_EMOJI_IDS[emoji]
                break

    # Use a safe generic icon for an emoji-labelled button if no exact mapping exists.
    if not selected_id:
        has_emoji = bool(re.search(r"[\U0001F000-\U0001FAFF\u2600-\u27BF]", label))
        if has_emoji and "✨" in PREMIUM_BUTTON_EMOJI_IDS:
            selected_emoji = "✨"
            selected_id = PREMIUM_BUTTON_EMOJI_IDS["✨"]

    if selected_id:
        # The custom icon is rendered separately; remove the ordinary icon to avoid duplicates.
        label = re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0E\uFE0F\u200D\u20E3]+", "", label)
        label = re.sub(r"\s{2,}", " ", label).strip()

    # Apply the configured Telegram inline-button color: blue, green, or red.
    style = _button_style(label, callback)
    base_kwargs = dict(kwargs)
    base_kwargs.pop("style", None)
    base_kwargs.pop("icon_custom_emoji_id", None)

    # Try the full feature set first, then degrade gracefully for older PTB/Bot API versions.
    full_kwargs = dict(base_kwargs)
    full_kwargs["style"] = style
    if selected_id:
        full_kwargs["icon_custom_emoji_id"] = str(selected_id)
    try:
        return _InlineKeyboardButton(label, *args, **full_kwargs)
    except (TypeError, ValueError):
        pass

    icon_kwargs = dict(base_kwargs)
    if selected_id:
        icon_kwargs["icon_custom_emoji_id"] = str(selected_id)
    try:
        return _InlineKeyboardButton(label, *args, **icon_kwargs)
    except (TypeError, ValueError):
        pass

    # Last-resort compatibility: ordinary emoji, no unsupported premium/style fields.
    if selected_emoji:
        label = f"{selected_emoji} {label}".strip()
    return _InlineKeyboardButton(label, *args, **base_kwargs)


def check_otp_button(url):
    """Open this purchased number's own OTP webpage directly in Telegram."""
    if not url:
        return None
    return InlineKeyboardButton("🔍 Check OTP", url=url)

def split_number_url(value):
    """Split a number and URL if an older stock row stored both in item_number."""
    raw = str(value or '').strip()
    match = re.match(
        r'^(\+?\d{5,20})\s*(?:-{2,}|\||	)\s*(https?://\S+)$',
        raw, re.IGNORECASE
    )
    if match:
        return match.group(1), match.group(2).rstrip('.,);]}')
    # Also recover URLs accidentally appended with a single space.
    match = re.match(r'^(\+?\d{5,20})\s+(https?://\S+)$', raw, re.IGNORECASE)
    if match:
        return match.group(1), match.group(2).rstrip('.,);]}')
    return raw, ''


def extract_number_url(details):
    match = re.search(r'https?://[^\s<>]+', details or '', re.IGNORECASE)
    return match.group(0).rstrip('.,);]}') if match else ''


def inventory_number_and_url(item):
    """Get a number and ONLY the URL stored on that same inventory row.

    No shared URL pool or random lookup is used: every purchased number keeps
    its own item_details/item_number association from the uploaded stock file.
    """
    number, inline_url = split_number_url(item["item_number"])
    details = str(item["item_details"] or "").strip()

    # Also recover legacy rows where the combined Number----URL was saved in
    # item_details instead of item_number.
    details_number, details_inline_url = split_number_url(details)
    if details_inline_url and details_number == number:
        row_url = details_inline_url
    else:
        row_url = extract_number_url(details)

    return number, inline_url or row_url


def KeyboardButton(text, *args, **kwargs):
    """Create reply-keyboard buttons with Premium emoji/color when supported."""
    fallback_text = str(text)
    premium_id = kwargs.get("icon_custom_emoji_id")
    style = kwargs.get("style")

    # Try Bot API 9.4 / python-telegram-bot 22.7+ fields first.
    try:
        return _KeyboardButton(fallback_text, *args, **kwargs)
    except (TypeError, ValueError):
        pass

    # Older PTB versions may not know these fields; keep the button usable.
    fallback_kwargs = dict(kwargs)
    fallback_kwargs.pop("icon_custom_emoji_id", None)
    fallback_kwargs.pop("style", None)
    if premium_id:
        # Keep a normal Unicode emoji in the label when custom icons are unavailable.
        for emoji, emoji_id in sorted(PREMIUM_BUTTON_EMOJI_IDS.items(), key=lambda item: len(item[0]), reverse=True):
            if str(emoji_id) == str(premium_id):
                if emoji not in fallback_text:
                    fallback_text = f"{emoji} {fallback_text}".strip()
                break
    return _KeyboardButton(fallback_text, *args, **fallback_kwargs)


# Local SQLite database: no manually configured environment variables needed.
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = str((BASE_DIR / "bot_data.sqlite3").resolve())
BACKUP_DIR = Path(DB_PATH).parent / "bot_data_backups"
CURRENCY_DEFAULT_RATE = "120"

# ZiniPay credentials and public URL are managed from Admin Panel > Auto Pay.
ZINIPAY_API_BASE = "https://api.zinipay.com"
ZINIPAY_TIMEOUT = 25
_ZINIPAY_WEBHOOK_SERVER = None
logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=logging.INFO
)
log = logging.getLogger("my-telegram-bot")


# ----------------------------- DATABASE -----------------------------

def db():
    conn = sqlite3.connect(DB_PATH, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute("PRAGMA busy_timeout=30000")
    conn.execute("PRAGMA synchronous=FULL")
    return conn


def backup_database():
    """Create a consistent SQLite backup before startup migrations/changes."""
    source = Path(DB_PATH)
    if not source.exists() or source.stat().st_size == 0:
        return
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup_path = BACKUP_DIR / f"bot_data_{stamp}.sqlite3"
    src = sqlite3.connect(DB_PATH, timeout=30)
    dst = sqlite3.connect(str(backup_path))
    try:
        src.backup(dst)
    finally:
        dst.close()
        src.close()
    # Keep the 10 newest automatic backups to avoid unlimited disk usage.
    backups = sorted(BACKUP_DIR.glob("bot_data_*.sqlite3"), key=lambda x: x.stat().st_mtime, reverse=True)
    for old in backups[10:]:
        old.unlink(missing_ok=True)
    log.info("Database backup created: %s", backup_path)


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def init_db():
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    with db() as c:
        c.execute("PRAGMA journal_mode=WAL")
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users(
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            balance_cents INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS admins(
            user_id INTEGER PRIMARY KEY,
            added_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS channels(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kind TEXT NOT NULL CHECK(kind IN ('join','deposit')),
            chat_ref TEXT NOT NULL,
            invite_link TEXT,
            UNIQUE(kind, chat_ref)
        );
        CREATE TABLE IF NOT EXISTS settings(
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS services(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            country TEXT NOT NULL,
            service_name TEXT NOT NULL,
            price_cents INTEGER NOT NULL,
            active INTEGER NOT NULL DEFAULT 1,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS inventory(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service_id INTEGER NOT NULL REFERENCES services(id),
            item_number TEXT NOT NULL,
            item_details TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'available'
                CHECK(status IN ('available','sold','reserved')),
            order_id INTEGER,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS file_batches(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service_id INTEGER NOT NULL REFERENCES services(id),
            file_name TEXT NOT NULL,
            account_count INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS deposits(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            username TEXT,
            method TEXT NOT NULL,
            currency TEXT NOT NULL,
            amount_minor INTEGER NOT NULL,
            amount_usd_cents INTEGER NOT NULL,
            transaction_id TEXT,
            screenshot_file_id TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending'
                CHECK(status IN ('pending','approved','rejected')),
            channel_message_id INTEGER,
            created_at TEXT NOT NULL,
            reviewed_at TEXT
        );
        CREATE TABLE IF NOT EXISTS orders(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_code TEXT NOT NULL UNIQUE,
            transaction_code TEXT NOT NULL UNIQUE,
            user_id INTEGER NOT NULL,
            service_id INTEGER NOT NULL REFERENCES services(id),
            inventory_id INTEGER NOT NULL REFERENCES inventory(id),
            price_cents INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'active'
                CHECK(status IN ('active','cancelled','changed')),
            created_at TEXT NOT NULL,
            cancelled_at TEXT
        );
        CREATE TABLE IF NOT EXISTS number_history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            order_id INTEGER NOT NULL,
            order_code TEXT NOT NULL,
            transaction_code TEXT NOT NULL,
            service_id INTEGER NOT NULL,
            service_name TEXT NOT NULL,
            inventory_id INTEGER NOT NULL,
            item_number TEXT NOT NULL,
            item_details TEXT NOT NULL,
            price_cents INTEGER NOT NULL,
            created_at TEXT NOT NULL,
            UNIQUE(order_id, inventory_id)
        );
        CREATE INDEX IF NOT EXISTS idx_number_history_user_date
            ON number_history(user_id, created_at);
        """)
        deposit_columns = {row["name"] for row in c.execute("PRAGMA table_info(deposits)")}
        for column, declaration in (
            ("provider", "TEXT NOT NULL DEFAULT 'manual'"),
            ("invoice_id", "TEXT"),
            ("val_id", "TEXT"),
            ("payment_url", "TEXT"),
        ):
            if column not in deposit_columns:
                c.execute(f"ALTER TABLE deposits ADD COLUMN {column} {declaration}")
        c.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_deposits_zinipay_invoice "
                  "ON deposits(invoice_id) WHERE invoice_id IS NOT NULL AND invoice_id != ''")

        inventory_columns = {row["name"] for row in c.execute("PRAGMA table_info(inventory)")}
        if "batch_id" not in inventory_columns:
            c.execute("ALTER TABLE inventory ADD COLUMN batch_id INTEGER")

        # Backfill stock created by older bot versions. Previously uploaded accounts
        # had no file_batches record, so the Delete File screen appeared empty.
        # Group all legacy (unassigned) stock for each service into one selectable
        # legacy-file entry; future uploads keep their own original file batches.
        legacy_services = c.execute(
            "SELECT service_id, COUNT(*) AS n FROM inventory "
            "WHERE batch_id IS NULL GROUP BY service_id"
        ).fetchall()
        for legacy in legacy_services:
            cur = c.execute(
                "INSERT INTO file_batches(service_id,file_name,account_count,created_at) "
                "VALUES(?,?,?,?)",
                (legacy["service_id"], "আগের আপলোড করা ফাইল (Legacy Stock)", legacy["n"], now())
            )
            c.execute(
                "UPDATE inventory SET batch_id=? WHERE service_id=? AND batch_id IS NULL",
                (cur.lastrowid, legacy["service_id"])
            )

        service_columns = {row["name"] for row in c.execute("PRAGMA table_info(services)")}
        if "active" not in service_columns:
            c.execute("ALTER TABLE services ADD COLUMN active INTEGER NOT NULL DEFAULT 1")
        if "file_price_cents" not in service_columns:
            c.execute("ALTER TABLE services ADD COLUMN file_price_cents INTEGER NOT NULL DEFAULT 0")
        # Preserve existing purchases in the new append-only number history.
        c.execute("""INSERT OR IGNORE INTO number_history(
            user_id,order_id,order_code,transaction_code,service_id,service_name,
            inventory_id,item_number,item_details,price_cents,created_at)
            SELECT o.user_id,o.id,o.order_code,o.transaction_code,o.service_id,
                   COALESCE(s.service_name,''),o.inventory_id,COALESCE(i.item_number,''),
                   COALESCE(i.item_details,''),o.price_cents,o.created_at
            FROM orders o JOIN inventory i ON i.id=o.inventory_id
            JOIN services s ON s.id=o.service_id""")

        c.execute("INSERT OR IGNORE INTO settings(key,value) VALUES('usd_bdt_rate',?)",
                  (CURRENCY_DEFAULT_RATE,))
        c.execute("INSERT OR IGNORE INTO settings(key,value) VALUES('min_number_qty','1')")
        c.execute("INSERT OR IGNORE INTO settings(key,value) VALUES('min_file_qty','10')")
        c.execute("UPDATE settings SET value='10' WHERE key='min_file_qty' AND CAST(value AS INTEGER)<10")
        for key in ("usdt_enabled","bkash_enabled","nagad_enabled"):
            c.execute("INSERT OR IGNORE INTO settings(key,value) VALUES(?, '0')", (key,))
        for key in ("usdt_details","bkash_details","nagad_details","support_link","support_id","support_username"):
            c.execute("INSERT OR IGNORE INTO settings(key,value) VALUES(?, '')", (key,))
        for key in ("zinipay_api_key", "zinipay_public_base_url"):
            c.execute("INSERT OR IGNORE INTO settings(key,value) VALUES(?, '')", (key,))
        if OWNER_ID:
            c.execute("INSERT OR IGNORE INTO admins(user_id,added_at) VALUES(?,?)",
                      (OWNER_ID, now()))

        # Remove services that were soft-deleted by older versions.
        # Their associated orders and inventory are also permanently cleared.
        c.execute(
            "DELETE FROM orders WHERE service_id IN "
            "(SELECT id FROM services WHERE active=0)"
        )
        c.execute(
            "DELETE FROM inventory WHERE service_id IN "
            "(SELECT id FROM services WHERE active=0)"
        )
        c.execute("DELETE FROM services WHERE active=0")


def setting(key, default=""):
    with db() as c:
        row = c.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        return row["value"] if row else default


def set_setting(key, value):
    with db() as c:
        c.execute("INSERT INTO settings(key,value) VALUES(?,?) "
                  "ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, str(value)))


def is_admin(user_id):
    with db() as c:
        return c.execute("SELECT 1 FROM admins WHERE user_id=?", (user_id,)).fetchone() is not None


def is_owner(user_id):
    return bool(OWNER_ID and user_id == OWNER_ID)


def money(cents):
    return f"${cents / 100:.2f}"


def parse_amount(raw):
    try:
        value = Decimal(raw.strip().replace(",", ""))
        if value <= 0 or value > Decimal("10000000"):
            return None
        return int((value * 100).quantize(Decimal("1")))
    except (InvalidOperation, AttributeError):
        return None


CUSTOMIZABLE_BUTTONS = {
    "gate_number": ("Gate Number", "📱", "5337132498965010628"),
    "get_file": ("Get File", "📁", "5352721946054268944"),
    "balance": ("Balance", "💰", "5190576863226933563"),
    "deposit": ("Deposit", "💳", "5190899075968441286"),
    "deposit_history": ("Number History", "📱", "5337132498965010628"),
    "support": ("Support", "💬", "5429612632430654504"),
    "bot_admin": ("Bot Admin", "⚙️", "5420155432272438703"),
}


def get_button_emoji(key, default_id=""):
    """Return the admin override for a main-menu button, if configured."""
    value = setting(f"button_emoji_{key}", "").strip()
    if value.startswith("id:"):
        return "id", value[3:]
    if value.startswith("emoji:"):
        return "emoji", value[6:]
    return ("id", default_id) if default_id else ("emoji", "")


def customize_button_menu():
    rows = []
    for key, (label, _emoji, _default_id) in CUSTOMIZABLE_BUTTONS.items():
        kind, value = get_button_emoji(key, _default_id)
        status = "Premium ID" if kind == "id" and value else (value if value else "Default")
        rows.append([InlineKeyboardButton(f"{label} — {status}", callback_data=f"custbtn:select:{key}")])
    rows.append([InlineKeyboardButton("⬅️ Back to Admin Panel", callback_data="adm:home")])
    return InlineKeyboardMarkup(rows)


def main_menu(user_id):
    """Keep the original persistent reply keyboard, with Bot API 9.4 premium icons/colors."""
    def menu_button(key):
        label, normal_emoji, default_id = CUSTOMIZABLE_BUTTONS[key]
        kind, value = get_button_emoji(key, default_id)

        # Prefer the admin-selected Premium ID; map a selected Unicode emoji when possible.
        emoji_id = value if kind == "id" and value else ""
        normal_fallback = normal_emoji
        if kind == "emoji" and value:
            normal_fallback = value
            emoji_id = PREMIUM_BUTTON_EMOJI_IDS.get(value, "")

        # Custom emoji icons render separately from button text, so avoid duplicate icons.
        button_text = label if emoji_id else f"{normal_fallback} {label}"
        button_style = {
            "gate_number": "primary",
            "get_file": "primary",
            "balance": "success",
            "deposit": "success",
            "deposit_history": "primary",
            "support": "danger",
            "bot_admin": "primary",
        }.get(key, "primary")
        return KeyboardButton(
            button_text,
            icon_custom_emoji_id=str(emoji_id) if emoji_id else None,
            style=button_style,
        )

    # Keep Start out of the persistent reply keyboard. The /start shortcut
    # is exposed through Telegram's corner Menu button via BotCommand.
    rows = [
        [menu_button("gate_number"), menu_button("get_file")],
        [menu_button("balance"), menu_button("deposit")],
        [menu_button("deposit_history"), menu_button("support")],
    ]
    if is_admin(user_id):
        rows.append([menu_button("bot_admin")])
    return ReplyKeyboardMarkup(rows, resize_keyboard=True, is_persistent=True)


def admin_menu():
    rows = [
        [InlineKeyboardButton("👤 Admin ID Management", callback_data="adm:admins")],
        [InlineKeyboardButton("📢 Channel Configuration", callback_data="adm:channels")],
        [InlineKeyboardButton("💰 Add Balance", callback_data="adm:addbal"),
         InlineKeyboardButton("➖ Remove Balance", callback_data="adm:subbal")],
        [InlineKeyboardButton("🛍️ Add Service (Number)", callback_data="adm:addservice"),
         InlineKeyboardButton("📋 All Services", callback_data="adm:services")],
        [InlineKeyboardButton("📁 Add File", callback_data="adm:addfile")],
        [InlineKeyboardButton("📊 Live Stock", callback_data="adm:live")],
        [InlineKeyboardButton("🔢 Number Price", callback_data="adm:numberprice"),
         InlineKeyboardButton("📄 File Price", callback_data="adm:fileprice")],
        [InlineKeyboardButton("⚙️ Minimum Number Qty", callback_data="adm:minnumber"),
         InlineKeyboardButton("⚙️ Minimum File Qty", callback_data="adm:minfile")],
        [InlineKeyboardButton("💳 Payment Settings", callback_data="adm:payments")],
        [InlineKeyboardButton("⚡ Auto Pay", callback_data="adm:autopay")],
        [InlineKeyboardButton("🎨 Customize Main Menu Emoji", callback_data="adm:customize")],
        [InlineKeyboardButton("📜 Deposit History", callback_data="adm:deposits"),
         InlineKeyboardButton("👥 All Users", callback_data="adm:users")],
        [InlineKeyboardButton("📨 Broadcast", callback_data="adm:broadcast")],
        [InlineKeyboardButton("📞 Set Support", callback_data="adm:support")],
    ]
    return InlineKeyboardMarkup(rows)


def auto_pay_menu():
    api_key = setting("zinipay_api_key", "").strip()
    public_url = setting("zinipay_public_base_url", "").strip()
    masked_key = ("••••" + api_key[-4:]) if api_key else "Not set"
    status = "🟢 Configured" if api_key and public_url.startswith("https://") else "🔴 Not configured"
    text = (
        "⚡ <b>Auto Pay Settings — ZiniPay</b>\n\n"
        f"Status: <b>{status}</b>\n"
        f"API Key: <code>{html.escape(masked_key)}</code>\n"
        f"Website URL: <code>{html.escape(public_url or 'Not set')}</code>\n\n"
        "এখান থেকেই API Key ও Website Public URL সেট করুন।\n"
        "Webhook URL: <code>/zinipay/webhook</code>"
    )
    rows = [
        [InlineKeyboardButton("🔑 Add / Change API Key", callback_data="adm:autopaykey")],
        [InlineKeyboardButton("🌐 Set Website Public URL", callback_data="adm:autopayurl")],
    ]
    if api_key:
        rows.append([InlineKeyboardButton("🗑 Remove API Key", callback_data="adm:autopayclear")])
    rows.append([InlineKeyboardButton("⬅️ Back to Admin Panel", callback_data="adm:home")])
    return text, InlineKeyboardMarkup(rows)


def channel_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("➕ Join Channel Add", callback_data="adm:joinadd"),
         InlineKeyboardButton("➖ Join Channel Remove", callback_data="adm:joinremove")],
        [InlineKeyboardButton("➕ Deposit Channel Add", callback_data="adm:depchadd"),
         InlineKeyboardButton("➖ Deposit Channel Remove", callback_data="adm:depchremove")],
        [InlineKeyboardButton("⬅️ Back", callback_data="adm:home")]
    ])


def admin_ids_menu():
    rows = [
        [InlineKeyboardButton("➕ Add Admin ID", callback_data="adm:addadmin"),
         InlineKeyboardButton("➖ Remove Admin ID", callback_data="adm:removeadmin")],
        [InlineKeyboardButton("⬅️ Back", callback_data="adm:home")]
    ]
    return InlineKeyboardMarkup(rows)


def payments_menu():
    rows = []
    for key, label in (("usdt","USDT / UID"),("bkash","bKash"),("nagad","Nagad")):
        enabled = setting(f"{key}_enabled", "0") == "1"
        rows.append([
            InlineKeyboardButton(f"{'🟢 ON' if enabled else '🔴 OFF'} {label}",
                                 callback_data=f"pay:toggle:{key}"),
            InlineKeyboardButton("⚙️ Set details", callback_data=f"pay:details:{key}")
        ])
    rows += [
        [InlineKeyboardButton("💱 Set USD → BDT Rate", callback_data="pay:rate")],
        [InlineKeyboardButton("⬅️ Back", callback_data="adm:home")]
    ]
    return InlineKeyboardMarkup(rows)


async def send_home(update, context, text="🇺🇸 USA NAMBAR BOT 🤖"):
    kwargs = {"reply_markup": main_menu(update.effective_user.id)}
    try:
        await update.effective_message.reply_text(text, parse_mode=ParseMode.HTML, **kwargs)
    except BadRequest:
        log.warning("Welcome custom emoji markup rejected; using Unicode fallback.", exc_info=True)
        await update.effective_message.reply_text(plain_emoji_text(text), **kwargs)


async def check_joined(user_id, context):
    with db() as c:
        chans = c.execute("SELECT chat_ref,invite_link FROM channels WHERE kind='join'").fetchall()
    for ch in chans:
        ref = ch["chat_ref"]
        # Membership verification requires a public @username or numeric chat ID.
        if not (ref.startswith("@") or ref.lstrip("-").isdigit()):
            continue
        try:
            member = await context.bot.get_chat_member(ref, user_id)
            if member.status in ("left", "kicked") or (
                member.status == "restricted" and not getattr(member, "is_member", False)
            ):
                return False, ch["invite_link"] or ref
        except Exception:
            # Verification must not silently pass when Telegram cannot check membership.
            log.exception("Could not verify join channel %s", ref)
            return False, ch["invite_link"] or ref
    return True, None


async def join_keyboard(context):
    """Show the real channel title as a URL button, followed by Verify."""
    rows = []
    with db() as c:
        chans = c.execute(
            "SELECT chat_ref, invite_link FROM channels WHERE kind='join' ORDER BY id"
        ).fetchall()

    for index, ch in enumerate(chans, start=1):
        ref = (ch["chat_ref"] or "").strip()
        link = (ch["invite_link"] or "").strip()
        if not link and ref.startswith("@"):
            link = "https://t.me/" + ref[1:]
        if link.startswith("t.me/"):
            link = "https://" + link

        # Fetch the Telegram channel title so the button shows its actual name.
        title = "Join Channel"
        if ref:
            try:
                chat = await context.bot.get_chat(ref)
                title = (getattr(chat, "title", None) or
                         getattr(chat, "username", None) or title)
            except Exception:
                log.exception("Could not fetch join channel title for %s", ref)
                if ref.startswith("@"):
                    title = ref[1:]

        if link.startswith(("http://", "https://")):
            rows.append([InlineKeyboardButton(f"📢 {title}", url=link)])

    rows.append([InlineKeyboardButton("✅ Verify", callback_data="join:verify")])
    return InlineKeyboardMarkup(rows)


async def send_join_gate(message, context):
    await message.reply_text(
        "⬇️ <b>You must join our Channel</b>",
        parse_mode=ParseMode.HTML,
        reply_markup=await join_keyboard(context)
    )


def parse_channel_input(text):
    text = text.strip()
    # Accept @channel, numeric Telegram chat ID, or a public t.me/channel link.
    m = re.search(r"(?:https?://)?t\.me/([A-Za-z0-9_]{4,})", text)
    if m and m.group(1) not in ("joinchat", "c"):
        return "@" + m.group(1), text
    if text.startswith("@") or text.lstrip("-").isdigit():
        return text, None
    return None, None


# ----------------------------- CONVERSATION STATE -----------------------------

DEPOSIT_STATE_KEYS = ("deposit_method", "deposit_amount_minor", "deposit_currency",
                      "deposit_usd_cents", "deposit_txid")

def reset_user_flow(context):
    """Cancel unfinished input flows without changing database records."""
    context.user_data.pop("state", None)
    for key in DEPOSIT_STATE_KEYS:
        context.user_data.pop(key, None)
    for key in ("new_country", "new_service", "new_price", "payment_method", "file_upload_country", "file_upload_service"):
        context.user_data.pop(key, None)


# ----------------------------- USER FLOWS -----------------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reset_user_flow(context)
    user = update.effective_user
    with db() as c:
        c.execute("INSERT INTO users(user_id,username,created_at) VALUES(?,?,?) "
                  "ON CONFLICT(user_id) DO UPDATE SET username=excluded.username",
                  (user.id, user.username or "", now()))
    joined, _ = await check_joined(user.id, context)
    if not joined:
        await send_join_gate(update.effective_message, context)
        return
    welcome_text = (
        f'{premium_emoji("🇺🇸")} <b>Welcome to USA NAMBAR BOT</b>\n'
        f'{premium_emoji("🤖")} Welcome! {premium_emoji("💜")}\n'
        'নিচের Menu থেকে একটি অপশন বেছে নিন'
    )
    await send_home(update, context, welcome_text)


async def balance(update, context):
    """Show the user's balance; fall back to plain emoji if custom-emoji markup is rejected."""
    user = update.effective_user
    with db() as c:
        row = c.execute("SELECT balance_cents FROM users WHERE user_id=?", (user.id,)).fetchone()
    cents = row["balance_cents"] if row else 0

    username = html.escape(user.username or "not_set")
    balance_text = (
        f'{premium_emoji("💰")} <b>My Account Balance</b>\n\n'
        f'{premium_emoji("👤")} User ID: <code>{user.id}</code>\n'
        f'{premium_emoji("🆔")} Username: @{username}\n'
        f'{premium_emoji("💵")} Current Balance: <b>{money(cents)} USD</b>'
    )
    message = getattr(update, "effective_message", None) or update.message
    try:
        await message.reply_text(
            balance_text,
            parse_mode=ParseMode.HTML,
            reply_markup=main_menu(user.id),
        )
    except BadRequest:
        # Invalid/unavailable custom-emoji IDs must never break the Balance button.
        log.warning("Balance custom emoji markup was rejected; sending normal emoji fallback.", exc_info=True)
        fallback_text = (
            "💰 <b>My Account Balance</b>\n\n"
            f"👤 User ID: <code>{user.id}</code>\n"
            f"🆔 Username: @{username}\n"
            f"💵 Current Balance: <b>{money(cents)} USD</b>"
        )
        await message.reply_text(
            fallback_text,
            parse_mode=ParseMode.HTML,
            reply_markup=main_menu(user.id),
        )


async def show_countries(update, context):
    with db() as c:
        rows = c.execute("SELECT DISTINCT country FROM services WHERE active=1 ORDER BY country").fetchall()
    if not rows:
        await update.message.reply_text("এখনো কোনো Service যোগ করা হয়নি।")
        return
    keyboard = [[InlineKeyboardButton(r["country"], callback_data="country:"+str(i))]
                for i, r in enumerate(rows)]
    context.user_data["countries"] = [r["country"] for r in rows]
    await update.message.reply_text("🌍 Select Country:", reply_markup=InlineKeyboardMarkup(keyboard))


async def country_selected(q, context, country):
    with db() as c:
        rows = c.execute("SELECT id,service_name,price_cents FROM services "
                         "WHERE country=? AND active=1 ORDER BY id", (country,)).fetchall()
    if not rows:
        await q.edit_message_text("এই Country-তে কোনো Service নেই।")
        return
    keyboard = [[InlineKeyboardButton(
        f"{r['service_name']} — {money(r['price_cents'])}",
        callback_data=f"service:{r['id']}")] for r in rows]
    keyboard.append([InlineKeyboardButton("⬅️ Back", callback_data="gate:countries")])
    await q.edit_message_text(f"🌍 {country}\n\n📱 Select Service:",
                              reply_markup=InlineKeyboardMarkup(keyboard))


def make_code(prefix):
    chars = string.ascii_uppercase + string.digits
    return prefix + "".join(secrets.choice(chars) for _ in range(8))


async def buy_service(q, context, service_id):
    user_id = q.from_user.id
    c = db()
    try:
        c.execute("BEGIN IMMEDIATE")
        service = c.execute("SELECT * FROM services WHERE id=? AND active=1", (service_id,)).fetchone()
        if not service:
            c.rollback(); await q.answer("Service পাওয়া যায়নি।", show_alert=True); return
        if service["price_cents"] <= 0:
            c.rollback(); await q.answer("এই Service-এর Number Price Admin এখনো সেট করেননি।", show_alert=True); return
        price = service["price_cents"]
        user = c.execute("SELECT balance_cents FROM users WHERE user_id=?", (user_id,)).fetchone()
        if not user:
            c.rollback(); await q.answer("আগে /start দিন।", show_alert=True); return
        # আগে Balance যাচাই হবে, তারপর Stock; এতে দুই অবস্থার সঠিক বার্তা দেখাবে।
        current_balance = int(user["balance_cents"] or 0)
        if current_balance < price:
            c.rollback()
            await q.answer(
                f"❌ আপনার অ্যাকাউন্টে পর্যাপ্ত ব্যালেন্স নেই।\nপ্রয়োজন: {money(price)}\nআপনার ব্যালেন্স: {money(current_balance)}",
                show_alert=True
            )
            return
        item = c.execute("SELECT * FROM inventory WHERE service_id=? AND status='available' ORDER BY id LIMIT 1", (service_id,)).fetchone()
        if not item:
            c.rollback(); await q.answer("❌ দুঃখিত! এই Service-এর Stock খালি। বর্তমানে কোনো Account Available নেই।", show_alert=True); return
        debit = c.execute("UPDATE users SET balance_cents=balance_cents-? WHERE user_id=? AND balance_cents>=?", (price,user_id,price))
        if debit.rowcount != 1:
            c.rollback(); await q.answer("❌ আপনার অ্যাকাউন্টে পর্যাপ্ত ব্যালেন্স নেই। আগে Deposit করুন।", show_alert=True); return
        order_code, txn_code = make_code("ORD"), make_code("TXN")
        cur = c.execute("INSERT INTO orders(order_code,transaction_code,user_id,service_id,inventory_id,price_cents,status,created_at) VALUES(?,?,?,?,?,?, 'active',?)",
                        (order_code,txn_code,user_id,service_id,item["id"],price,now()))
        order_id = cur.lastrowid
        sold = c.execute("UPDATE inventory SET status='sold',order_id=? WHERE id=? AND status='available'", (order_id,item["id"]))
        if sold.rowcount != 1:
            c.rollback(); await q.answer("Number আর Available নেই। আবার চেষ্টা করুন।", show_alert=True); return
        c.execute("""INSERT INTO number_history(
            user_id,order_id,order_code,transaction_code,service_id,service_name,
            inventory_id,item_number,item_details,price_cents,created_at)
            VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
            (user_id,order_id,order_code,txn_code,service_id,service['service_name'],
             item['id'],inventory_number_and_url(item)[0],item['item_details'],price,now()))
        c.commit()
    except Exception:
        c.rollback(); log.exception("Order transaction failed")
        await q.answer("Order তৈরি করা যায়নি।", show_alert=True); return
    finally:
        c.close()
    number_display, number_url = inventory_number_and_url(item)
    order_buttons = [[InlineKeyboardButton("🔄 Change Number", callback_data=f"order:change:{order_id}")]]
    otp_button = check_otp_button(number_url)
    if otp_button:
        order_buttons[0].append(otp_button)
    order_buttons.append([InlineKeyboardButton("⬅️ Back", callback_data=f"order:back:{service_id}")])
    await q.edit_message_text(
        "🎉 <b>Order Successfully Created</b>\n\n"
        f"📌 Order: <code>{html.escape(order_code)}</code>\n"
        f"🔁 Transaction: <code>{html.escape(txn_code)}</code>\n"
        f"📱 Service: {html.escape(service['service_name'])}\n"
        f"💵 Price: {money(price)}\n\n"
        f"📲 Number: <code>{html.escape(number_display)}</code>",
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(order_buttons))

async def bulk_buy_number(q, context, service_id, quantity):
    user_id = q.from_user.id
    c = db()
    try:
        c.execute("BEGIN IMMEDIATE")
        service = c.execute("SELECT * FROM services WHERE id=? AND active=1", (service_id,)).fetchone()
        if not service:
            c.rollback(); await q.answer("Service পাওয়া যায়নি।", show_alert=True); return
        min_qty = int(setting("min_number_qty", "1") or 1)
        if quantity < min_qty or quantity > 500:
            c.rollback(); await q.answer(f"সর্বনিম্ন {min_qty}টি এবং সর্বোচ্চ ৫০০টি নিতে পারবেন।", show_alert=True); return
        price = service["price_cents"]
        if price <= 0:
            c.rollback(); await q.answer("এই Service-এর Number Price Admin এখনো সেট করেননি।", show_alert=True); return
        items = c.execute("SELECT * FROM inventory WHERE service_id=? AND status='available' ORDER BY id LIMIT ?",
                          (service_id, quantity)).fetchall()
        if len(items) < quantity:
            c.rollback(); await q.answer(f"Stock পর্যাপ্ত নেই। Available আছে {len(items)}টি।", show_alert=True); return
        total = price * quantity
        debit = c.execute("UPDATE users SET balance_cents=balance_cents-? WHERE user_id=? AND balance_cents>=?",
                          (total, user_id, total))
        if debit.rowcount != 1:
            c.rollback(); await q.answer(f"Balance পর্যাপ্ত নয়। প্রয়োজন {money(total)}।", show_alert=True); return
        batch = make_code("NUM")
        for item in items:
            order_code, txn_code = make_code("ORD"), make_code("TXN")
            cur = c.execute("INSERT INTO orders(order_code,transaction_code,user_id,service_id,inventory_id,price_cents,status,created_at) VALUES(?,?,?,?,?,?,'active',?)",
                            (order_code, txn_code, user_id, service_id, item["id"], price, now()))
            c.execute("UPDATE inventory SET status='sold',order_id=? WHERE id=? AND status='available'",
                      (cur.lastrowid, item["id"]))
            c.execute("""INSERT INTO number_history(
                user_id,order_id,order_code,transaction_code,service_id,service_name,
                inventory_id,item_number,item_details,price_cents,created_at)
                VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
                (user_id,cur.lastrowid,order_code,txn_code,service_id,service['service_name'],
                 item['id'],inventory_number_and_url(item)[0],item['item_details'],price,now()))
        c.commit()
    except Exception:
        c.rollback(); log.exception("Bulk number order failed")
        await q.answer("Order করা যায়নি। আবার চেষ্টা করুন।", show_alert=True); return
    finally:
        c.close()
    details = "\\n\\n".join(f"{it['item_number']}\\n{it['item_details']}" for it in items)
    await q.message.reply_text(
        f"✅ Number Order Complete\\nBatch: {batch}\\nCountry: {service['country']}\\n"
        f"Service: {service['service_name']}\\nQuantity: {quantity}\\n"
        f"Per Account: {money(price)}\\nTotal: {money(total)}\\n\\n{details}")
    try:
        await q.edit_message_text(f"✅ {quantity}টি Account দেওয়া হয়েছে। মোট কাটা হয়েছে: {money(total)}")
    except Exception:
        pass


async def change_order_number(q, context, order_id):
    user_id = q.from_user.id
    c = db()
    try:
        c.execute("BEGIN IMMEDIATE")
        order = c.execute(
            "SELECT * FROM orders WHERE id=? AND user_id=? AND status='active'",
            (order_id, user_id)
        ).fetchone()
        if not order:
            c.rollback()
            await q.answer("এই Order Active নেই বা পাওয়া যায়নি।", show_alert=True)
            return

        service = c.execute(
            "SELECT * FROM services WHERE id=? AND active=1", (order["service_id"],)
        ).fetchone()
        if not service:
            c.rollback()
            await q.answer("এই Service এখন Active নেই।", show_alert=True)
            return

        # নতুন নম্বরের জন্য আগে Stock যাচাই; Stock না থাকলে কোনো টাকা কাটা হবে না।
        item = c.execute(
            "SELECT * FROM inventory WHERE service_id=? AND status='available' ORDER BY id LIMIT 1",
            (order["service_id"],)
        ).fetchone()
        if not item:
            c.rollback()
            await q.answer("❌ Stock খালি! নতুন Number Available নেই। টাকা কাটা হয়নি।", show_alert=True)
            return

        charge = int(order["price_cents"])
        debit = c.execute(
            "UPDATE users SET balance_cents=balance_cents-? WHERE user_id=? AND balance_cents>=?",
            (charge, user_id, charge)
        )
        if debit.rowcount != 1:
            user = c.execute("SELECT balance_cents FROM users WHERE user_id=?", (user_id,)).fetchone()
            current = int(user["balance_cents"]) if user else 0
            c.rollback()
            await q.answer(
                f"❌ পর্যাপ্ত Balance নেই!\nপ্রয়োজন: {money(charge)}\nআপনার Balance: {money(current)}",
                show_alert=True
            )
            return

        new_txn_code = make_code("TXN")
        sold = c.execute(
            "UPDATE inventory SET status='sold',order_id=? WHERE id=? AND status='available'",
            (order_id, item["id"])
        )
        if sold.rowcount != 1:
            c.rollback()
            await q.answer("এই Number আর Available নেই। আবার চেষ্টা করুন। টাকা কাটা হয়নি।", show_alert=True)
            return

        # একই Order-এ নতুন inventory ও নতুন transaction reference সংরক্ষণ।
        c.execute(
            "UPDATE orders SET inventory_id=?, transaction_code=? WHERE id=?",
            (item["id"], new_txn_code, order_id)
        )
        c.execute("""INSERT INTO number_history(
            user_id,order_id,order_code,transaction_code,service_id,service_name,
            inventory_id,item_number,item_details,price_cents,created_at)
            VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
            (user_id,order_id,order['order_code'],new_txn_code,order['service_id'],
             service['service_name'],item['id'],inventory_number_and_url(item)[0],
             item['item_details'],charge,now()))
        balance_row = c.execute(
            "SELECT balance_cents FROM users WHERE user_id=?", (user_id,)
        ).fetchone()
        remaining_balance = int(balance_row["balance_cents"]) if balance_row else 0
        c.commit()
    except Exception:
        c.rollback()
        log.exception("Change number failed")
        await q.answer("❌ Number পরিবর্তন করা যায়নি। আবার চেষ্টা করুন।", show_alert=True)
        return
    finally:
        c.close()

    number_display, number_url = inventory_number_and_url(item)
    order_buttons = [[InlineKeyboardButton("🔄 Change Number", callback_data=f"order:change:{order_id}")]]
    otp_button = check_otp_button(number_url)
    if otp_button:
        order_buttons[0].append(otp_button)
    order_buttons.append([InlineKeyboardButton("⬅️ Back", callback_data=f"order:back:{order['service_id']}")])
    await q.edit_message_text(
        "🎉 <b>New Number Successfully Created</b>\n\n"
        f"📌 Order: <code>{html.escape(order['order_code'])}</code>\n"
        f"🔁 Transaction: <code>{html.escape(new_txn_code)}</code>\n"
        f"📱 Service: {html.escape(service['service_name'])}\n"
        f"💵 Change Number Charge: {money(charge)}\n"
        f"💰 Remaining Balance: {money(remaining_balance)}\n\n"
        f"📲 Number: <code>{html.escape(number_display)}</code>",
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(order_buttons)
    )

async def cancel_order(q, order_id):
    user_id = q.from_user.id
    c = db()
    try:
        c.execute("BEGIN IMMEDIATE")
        order = c.execute("SELECT * FROM orders WHERE id=? AND user_id=? AND status='active'",
                          (order_id, user_id)).fetchone()
        if not order:
            c.rollback()
            await q.answer("Order ইতিমধ্যে Cancel হয়েছে বা পাওয়া যায়নি।", show_alert=True)
            return
        c.execute("UPDATE users SET balance_cents=balance_cents+? WHERE user_id=?",
                  (order["price_cents"], user_id))
        c.execute("UPDATE inventory SET status='available',order_id=NULL WHERE id=?",
                  (order["inventory_id"],))
        c.execute("UPDATE orders SET status='cancelled',cancelled_at=? WHERE id=?",
                  (now(), order_id))
        c.commit()
    except Exception:
        c.rollback()
        log.exception("Cancel order failed")
        await q.answer("Cancel করা যায়নি।", show_alert=True)
        return
    finally:
        c.close()
    await q.edit_message_text(
        f"❌ Order Cancelled\n\n{order['order_code']}\n"
        f"💵 Refund: {money(order['price_cents'])}\nআপনার Balance-এ ফেরত দেওয়া হয়েছে।"
    )


# ----------------------------- ZINIPAY AUTO PAYMENT -----------------------------

def zinipay_public_urls():
    base_url = setting("zinipay_public_base_url", "").strip().rstrip("/")
    return {
        "base": base_url,
        "redirect": base_url + "/zinipay/success",
        "cancel": base_url + "/zinipay/cancel",
        "webhook": base_url + "/zinipay/webhook",
    }


def zinipay_is_configured():
    api_key = setting("zinipay_api_key", "").strip()
    base_url = setting("zinipay_public_base_url", "").strip()
    parsed = urlparse(base_url)
    return bool(api_key and parsed.scheme == "https" and parsed.netloc)


def _zinipay_api_request(endpoint, payload):
    """Synchronous ZiniPay API request; callers use asyncio.to_thread from PTB."""
    api_key = setting("zinipay_api_key", "").strip()
    if not api_key:
        raise RuntimeError("ZiniPay API Key is not configured. Admin Panel > Auto Pay খুলুন।")
    body = json.dumps(payload).encode("utf-8")
    req = Request(
        ZINIPAY_API_BASE + endpoint,
        data=body,
        headers={"Content-Type": "application/json", "zini-api-key": api_key},
        method="POST",
    )
    try:
        with urlopen(req, timeout=ZINIPAY_TIMEOUT) as response:
            data = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read(500).decode("utf-8", "replace")
        raise RuntimeError(f"ZiniPay HTTP {exc.code}: {detail}") from exc
    except (URLError, TimeoutError) as exc:
        raise RuntimeError("ZiniPay server connection failed.") from exc
    if not isinstance(data, dict):
        raise RuntimeError("Invalid response received from ZiniPay.")
    return data


def _zinipay_apply_verified_payment(deposit_id, result):
    """Verify provider values and credit the wallet exactly once in one DB transaction."""
    try:
        returned_val_id = str(result.get("val_id", "")).strip()
        paid_amount = Decimal(str(result.get("amount", "0"))).quantize(Decimal("0.01"))
    except Exception:
        raise RuntimeError("ZiniPay returned invalid payment details.")

    c = db()
    try:
        c.execute("BEGIN IMMEDIATE")
        dep = c.execute("SELECT * FROM deposits WHERE id=? AND provider='zinipay'", (deposit_id,)).fetchone()
        if not dep:
            c.rollback()
            raise RuntimeError("Auto-payment invoice was not found.")
        if dep["status"] == "approved":
            c.commit()
            return "already_paid", dict(dep)
        if dep["status"] != "pending":
            c.commit()
            return "not_pending", dict(dep)
        expected_amount = (Decimal(dep["amount_minor"]) / Decimal(100)).quantize(Decimal("0.01"))
        if not returned_val_id or returned_val_id != str(dep["val_id"]):
            c.rollback()
            raise RuntimeError("Payment reference mismatch. No balance was added.")
        if paid_amount != expected_amount:
            c.rollback()
            raise RuntimeError("Paid amount mismatch. No balance was added.")

        changed = c.execute(
            "UPDATE deposits SET status='approved',transaction_id=?,reviewed_at=? "
            "WHERE id=? AND provider='zinipay' AND status='pending'",
            (str(result.get("transaction_id", ""))[:180], now(), deposit_id),
        ).rowcount
        if changed != 1:
            c.rollback()
            return "already_paid", dict(dep)
        c.execute(
            "INSERT INTO users(user_id,username,balance_cents,created_at) VALUES(?,?,?,?) "
            "ON CONFLICT(user_id) DO UPDATE SET "
            "balance_cents=balance_cents+excluded.balance_cents,username=excluded.username",
            (dep["user_id"], dep["username"] or "", dep["amount_usd_cents"], now()),
        )
        c.commit()
        updated = dict(dep)
        updated["status"] = "approved"
        updated["transaction_id"] = str(result.get("transaction_id", ""))[:180]
        return "credited", updated
    except Exception:
        if c.in_transaction:
            c.rollback()
        raise
    finally:
        c.close()


async def zinipay_create_invoice(update, context, raw_amount):
    amount_minor = parse_amount(raw_amount)
    if not amount_minor or amount_minor <= 0:
        await update.message.reply_text("সঠিক BDT Amount লিখুন। উদাহরণ: 500 বা 500.00")
        return
    if not zinipay_is_configured():
        await update.message.reply_text("ZiniPay configure করা নেই। Admin-কে জানান।")
        return
    try:
        rate = Decimal(setting("usd_bdt_rate", CURRENCY_DEFAULT_RATE))
        if rate <= 0:
            raise ValueError("Invalid USD/BDT exchange rate.")
        amount_bdt = (Decimal(amount_minor) / Decimal(100)).quantize(Decimal("0.01"))
        credit_usd_cents = int((Decimal(amount_minor) / rate).quantize(Decimal("1")))
        if credit_usd_cents <= 0:
            raise ValueError("Amount is too small to credit.")
        user = update.effective_user
        payment_urls = zinipay_public_urls()
        val_id = "ZP-" + uuid.uuid4().hex[:20].upper()
        payload = {
            "cus_name": (user.full_name or "Telegram User")[:80],
            "cus_email": f"user{user.id}@telegram.local",
            "amount": float(amount_bdt),
            "metadata": {"order_id": val_id, "customer_id": str(user.id)},
            "val_id": val_id,
            "redirect_url": payment_urls["redirect"],
            "cancel_url": payment_urls["cancel"],
            "webhook_url": payment_urls["webhook"],
        }
        result = await asyncio.to_thread(_zinipay_api_request, "/v1/payment/create", payload)
        payment_url = str(result.get("payment_url", "")).strip()
        if result.get("status") is not True or not payment_url.startswith("https://"):
            raise RuntimeError(str(result.get("message") or "ZiniPay invoice creation failed."))
        invoice_id = urlparse(payment_url).path.rstrip("/").split("/")[-1]
        if not invoice_id:
            raise RuntimeError("ZiniPay did not return a valid invoice ID.")
        with db() as c:
            cur = c.execute(
                "INSERT INTO deposits(user_id,username,method,currency,amount_minor,amount_usd_cents,"
                "transaction_id,screenshot_file_id,status,created_at,provider,invoice_id,val_id,payment_url) "
                "VALUES(?,?,?,?,?,?,?,'','pending',?,'zinipay',?,?,?)",
                (user.id, user.username or "", "zinipay", "BDT", amount_minor, credit_usd_cents,
                 val_id, now(), invoice_id, val_id, payment_url),
            )
            dep_id = cur.lastrowid
        reset_user_flow(context)
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("Pay Now - পেমেন্ট করুন", url=payment_url)],
            [InlineKeyboardButton("Verify Payment - পেমেন্ট যাচাই করুন", callback_data=f"deposit:zverify:{dep_id}")],
            [InlineKeyboardButton("Cancel", callback_data="deposit:cancel")],
        ])
        await update.message.reply_text(
            f"💳 <b>ZINIPAY PAYMENT INVOICE</b>\n\n"
            f"Invoice: <code>{html.escape(invoice_id)}</code>\n"
            f"Amount: <b>BDT {amount_bdt:.2f}</b>\n\n"
            "Pay Now চাপ দিয়ে Payment সম্পন্ন করুন। Payment Confirm হলেই আপনার Wallet Balance স্বয়ংক্রিয়ভাবে যোগ হবে।\n"
            "প্রয়োজনে Verify Payment চাপুন।",
            parse_mode=ParseMode.HTML, reply_markup=keyboard,
        )
    except Exception as exc:
        log.exception("ZiniPay invoice creation failed")
        await update.message.reply_text(
            "ZiniPay Invoice তৈরি করা যায়নি। কিছুক্ষণ পর আবার চেষ্টা করুন।\n"
            f"<code>{html.escape(str(exc)[:220])}</code>", parse_mode=ParseMode.HTML
        )


async def zinipay_verify_deposit(q, context, deposit_id):
    if not zinipay_is_configured():
        await q.answer("ZiniPay configuration missing.", show_alert=True)
        return
    with db() as c:
        dep = c.execute(
            "SELECT * FROM deposits WHERE id=? AND user_id=? AND provider='zinipay'",
            (deposit_id, q.from_user.id),
        ).fetchone()
    if not dep:
        await q.answer("এই Invoice আপনার অ্যাকাউন্টে পাওয়া যায়নি।", show_alert=True)
        return
    if dep["status"] == "approved":
        await q.answer("Payment ইতিমধ্যে সফল হয়েছে। Balance যোগ করা হয়েছে।", show_alert=True)
        return
    try:
        result = await asyncio.to_thread(_zinipay_api_request, "/v1/payment/verify", {"invoice_id": dep["invoice_id"]})
        status = str(result.get("status", "")).upper()
        if status == "COMPLETED":
            outcome, updated = _zinipay_apply_verified_payment(deposit_id, result)
            if outcome == "credited":
                with db() as c:
                    user_row = c.execute("SELECT balance_cents FROM users WHERE user_id=?", (q.from_user.id,)).fetchone()
                await q.message.reply_text(
                    f"✅ <b>PAYMENT SUCCESSFUL</b>\n"
                    f"Amount: <b>BDT {Decimal(dep['amount_minor'])/100:.2f}</b>\n"
                    f"Wallet Credit: <b>{money(dep['amount_usd_cents'])}</b>\n"
                    f"New Balance: <b>{money(user_row['balance_cents'] if user_row else 0)}</b>",
                    parse_mode=ParseMode.HTML,
                )
                await q.answer("Payment successful. Balance added.")
            else:
                await q.answer("Payment already credited.", show_alert=True)
        elif status == "PENDING":
            await q.answer("Payment এখনো Pending। কিছুক্ষণ পর আবার Verify করুন।", show_alert=True)
        elif status == "FAILED":
            with db() as c:
                c.execute("UPDATE deposits SET status='rejected',reviewed_at=? WHERE id=? AND status='pending'",
                          (now(), deposit_id))
            await q.answer("Payment Failed দেখাচ্ছে। নতুন Deposit তৈরি করুন।", show_alert=True)
        else:
            await q.answer("Payment status নিশ্চিত করা যায়নি। পরে আবার চেষ্টা করুন।", show_alert=True)
    except Exception as exc:
        log.exception("ZiniPay verification failed")
        await q.answer(f"Verify করা যায়নি: {str(exc)[:150]}", show_alert=True)


class _ZiniPayWebhookHandler(BaseHTTPRequestHandler):
    def _send(self, code, body, content_type="text/plain; charset=utf-8"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _process_callback(self, payload, query):
        invoice_id = str(payload.get("invoice_id") or (query.get("invoice_id") or [""])[0]).strip()
        val_id = str(payload.get("val_id") or (query.get("val_id") or [""])[0]).strip()
        if not invoice_id and not val_id:
            return 400, "missing invoice_id/val_id"
        with db() as c:
            dep = c.execute(
                "SELECT id FROM deposits WHERE provider='zinipay' AND "
                "((? != '' AND invoice_id=?) OR (? != '' AND val_id=?)) LIMIT 1",
                (invoice_id, invoice_id, val_id, val_id),
            ).fetchone()
        if not dep:
            return 404, "invoice not found"
        try:
            with db() as c:
                invoice = c.execute("SELECT invoice_id FROM deposits WHERE id=?", (dep["id"],)).fetchone()
            result = _zinipay_api_request("/v1/payment/verify", {"invoice_id": invoice["invoice_id"]})
            status = str(result.get("status", "")).upper()
            if status == "COMPLETED":
                _zinipay_apply_verified_payment(dep["id"], result)
                return 200, "payment verified"
            if status == "FAILED":
                with db() as c:
                    c.execute("UPDATE deposits SET status='rejected',reviewed_at=? WHERE id=? AND status='pending'",
                              (now(), dep["id"]))
                return 200, "payment failed"
            return 200, "payment pending"
        except Exception as exc:
            log.exception("ZiniPay webhook verification failed")
            return 500, "verification error"

    def do_POST(self):
        if urlparse(self.path).path != "/zinipay/webhook":
            self._send(404, "not found"); return
        try:
            length = min(int(self.headers.get("Content-Length", "0") or 0), 16384)
            raw = self.rfile.read(length).decode("utf-8", "replace") if length else "{}"
            payload = json.loads(raw) if raw.strip().startswith("{") else {}
            code, body = self._process_callback(payload, parse_qs(urlparse(self.path).query))
            self._send(code, body)
        except Exception:
            log.exception("ZiniPay webhook callback error")
            self._send(500, "error")

    def do_GET(self):
        path = urlparse(self.path).path
        query = parse_qs(urlparse(self.path).query)
        if path == "/zinipay/webhook":
            try:
                code, body = self._process_callback({}, query)
                self._send(code, body)
            except Exception:
                log.exception("ZiniPay GET webhook error")
                self._send(500, "error")
        elif path == "/zinipay/success":
            self._send(200, "<html><body><h2>Payment received</h2><p>Return to Telegram. Balance is credited after server verification.</p></body></html>", "text/html; charset=utf-8")
        elif path == "/zinipay/cancel":
            self._send(200, "<html><body><h2>Payment cancelled</h2><p>No balance was added.</p></body></html>", "text/html; charset=utf-8")
        else:
            self._send(404, "not found")

    def log_message(self, fmt, *args):
        return


def _start_zinipay_webhook_server():
    global _ZINIPAY_WEBHOOK_SERVER
    port = os.getenv("PORT", "8080").strip()
    if _ZINIPAY_WEBHOOK_SERVER is not None:
        return
    try:
        _ZINIPAY_WEBHOOK_SERVER = ThreadingHTTPServer(("0.0.0.0", int(port)), _ZiniPayWebhookHandler)
        threading.Thread(target=_ZINIPAY_WEBHOOK_SERVER.serve_forever, daemon=True).start()
        log.info("ZiniPay webhook listener started on port %s", port)
    except Exception:
        log.exception("ZiniPay webhook listener could not start")


# ----------------------------- DEPOSIT FLOWS -----------------------------

METHOD_LABELS = {"usdt": "USDT / UID", "bkash": "bKash", "nagad": "Nagad", "zinipay": "ZiniPay Auto Payment"}


async def deposit_start(update, context):
    reset_user_flow(context)
    active = []
    for key, label in METHOD_LABELS.items():
        if key == "zinipay":
            if zinipay_is_configured():
                active.append([InlineKeyboardButton("ZiniPay (Auto Payment)", callback_data="deposit:method:zinipay")])
            continue
        if setting(f"{key}_enabled", "0") == "1" and setting(f"{key}_details"):
            active.append([InlineKeyboardButton(label, callback_data=f"deposit:method:{key}")])
    if not active:
        await update.message.reply_text("দুঃখিত, বর্তমানে কোনো Deposit Method চালু নেই।")
        return
    context.user_data["state"] = None
    await update.message.reply_text("💳 Deposit Method নির্বাচন করুন:",
                                    reply_markup=InlineKeyboardMarkup(active))


async def deposit_method(q, context, method):
    context.user_data["deposit_method"] = method
    context.user_data["state"] = "deposit_amount"
    if method == "zinipay":
        if not zinipay_is_configured():
            await q.answer("ZiniPay এখন configure করা নেই।", show_alert=True)
            return
        await q.edit_message_text(
            "💳 <b>ZiniPay Auto Payment</b>\n\n"
            "কত BDT Deposit করতে চান লিখুন। পেমেন্ট সফলভাবে Verify হলেই Balance স্বয়ংক্রিয়ভাবে যোগ হবে।",
            parse_mode=ParseMode.HTML
        )
        return
    details = setting(f"{method}_details")
    rate = setting("usd_bdt_rate", CURRENCY_DEFAULT_RATE)
    currency = "USD" if method == "usdt" else "BDT"
    amount_label = "USD" if currency == "USD" else "BDT"
    await q.edit_message_text(
        f"💳 <b>{METHOD_LABELS[method]}</b>\n\n"
        f"Payment Details:\n<code>{details}</code>\n\n"
        f"USD → BDT Rate: 1 USD = {rate} BDT\n\n"
        f"কত {amount_label} Deposit করবেন লিখুন। শুধু পরিমাণ লিখলেই হবে।",
        parse_mode=ParseMode.HTML
    )


async def deposit_amount_received(update, context, text):
    if context.user_data.get("deposit_method") == "zinipay":
        await zinipay_create_invoice(update, context, text)
        return
    amount = parse_amount(text)
    method = context.user_data.get("deposit_method")
    currency = "USD" if method == "usdt" else "BDT"
    if not amount:
        label = "USD" if currency == "USD" else "BDT"
        await update.message.reply_text(f"সঠিক {label} পরিমাণ লিখুন। শুধু সংখ্যা লিখবেন।")
        return
    rate = Decimal(setting("usd_bdt_rate", CURRENCY_DEFAULT_RATE))
    usd_cents = amount if currency == "USD" else int((Decimal(amount) / rate).quantize(Decimal("1")))
    if usd_cents <= 0:
        await update.message.reply_text("এই Amount গ্রহণযোগ্য নয়।")
        return
    context.user_data["deposit_amount_minor"] = amount
    context.user_data["deposit_currency"] = currency
    context.user_data["deposit_usd_cents"] = usd_cents
    context.user_data["state"] = "deposit_txid"
    await update.message.reply_text(
        f"আপনি {Decimal(amount)/100:.2f} {currency} Deposit করতে চান।\n"
        "Transaction ID থাকলে পাঠান। না থাকলে <code>SKIP</code> লিখুন।",
        parse_mode=ParseMode.HTML
    )


async def deposit_txid_received(update, context, text):
    context.user_data["deposit_txid"] = "" if text.strip().upper() == "SKIP" else text.strip()
    context.user_data["state"] = "deposit_screenshot"
    await update.message.reply_text("📸 এখন Payment Screenshot পাঠান (Photo হিসেবে)।")


async def deposit_screenshot_received(update, context):
    user = update.effective_user
    photo = update.message.photo[-1]
    method = context.user_data.get("deposit_method")
    currency = context.user_data.get("deposit_currency")
    amount = context.user_data.get("deposit_amount_minor")
    usd_cents = context.user_data.get("deposit_usd_cents")
    if not all([method, currency, amount, usd_cents]):
        context.user_data.clear()
        await update.message.reply_text("Deposit session শেষ হয়েছে। আবার Deposit চাপুন।")
        return
    with db() as c:
        cur = c.execute(
            "INSERT INTO deposits(user_id,username,method,currency,amount_minor,amount_usd_cents,"
            "transaction_id,screenshot_file_id,status,created_at) "
            "VALUES(?,?,?,?,?,?,?,?,'pending',?)",
            (user.id, user.username or "", method, currency, amount, usd_cents,
             context.user_data.get("deposit_txid",""), photo.file_id, now())
        )
        dep_id = cur.lastrowid
        channels = c.execute("SELECT chat_ref FROM channels WHERE kind='deposit'").fetchall()
    caption = (
        f"{premium_emoji('💰')} <b>NEW DEPOSIT REQUEST #{dep_id}</b>\n\n"
        f"{premium_emoji('👤')} User ID: <code>{user.id}</code>\n"
        f"Username: @{html.escape(user.username or 'not_set')}\n"
        f"{premium_emoji('💳')} Method: {html.escape(METHOD_LABELS[method])}\n"
        f"{premium_emoji('💵')} Amount: {Decimal(amount)/100:.2f} {html.escape(currency)}\n"
        f"USD Credit: {money(usd_cents)}\n"
        f"{premium_emoji('🧾')} Transaction ID: <code>{html.escape(context.user_data.get('deposit_txid') or 'Not provided')}</code>\n"
        "Status: PENDING"
    )
    keyboard = InlineKeyboardMarkup([[
        InlineKeyboardButton("✅ APPROVE", callback_data=f"dep:approve:{dep_id}"),
        InlineKeyboardButton("❌ REJECT", callback_data=f"dep:reject:{dep_id}")
    ]])
    sent = 0
    for ch in channels:
        try:
            try:
                msg = await context.bot.send_photo(
                    chat_id=ch["chat_ref"], photo=photo.file_id, caption=caption,
                    parse_mode=ParseMode.HTML, reply_markup=keyboard
                )
            except BadRequest:
                log.warning("Deposit channel Premium Emoji caption rejected; retrying plain caption.", exc_info=True)
                msg = await context.bot.send_photo(
                    chat_id=ch["chat_ref"], photo=photo.file_id,
                    caption=plain_emoji_text(caption), reply_markup=keyboard
                )
            with db() as c:
                c.execute("UPDATE deposits SET channel_message_id=? WHERE id=?",
                          (msg.message_id, dep_id))
            sent += 1
        except Exception:
            log.exception("Could not send deposit to channel %s", ch["chat_ref"])
    reset_user_flow(context)
    deposit_success_text = (
        f"{premium_emoji('🎉')} <b>Congratulations!</b>\n"
        "আপনার Deposit Request জমা হয়েছে।\n"
        "Admin Payment যাচাই করার পর Approve করলে Balance যোগ হবে।\n"
        f"{premium_emoji('⏳')} অনুগ্রহ করে অপেক্ষা করুন।"
    )
    await reply_premium(
        update.message, deposit_success_text, reply_markup=main_menu(user.id)
    )
    if sent == 0:
        await reply_premium(
            update.message,
            f"{premium_emoji('⚠️')} Admin-কে জানান: Deposit Channel-এ Request পাঠানো যায়নি."
        )


async def deposit_history(update, context):
    with db() as c:
        rows = c.execute("SELECT id,method,currency,amount_minor,status,created_at "
                         "FROM deposits WHERE user_id=? ORDER BY id DESC LIMIT 10",
                         (update.effective_user.id,)).fetchall()
    if not rows:
        await update.message.reply_text("আপনার কোনো Deposit History নেই।")
        return
    lines = ["📜 <b>Your Deposit History</b>"]
    for r in rows:
        lines.append(
            f"\n#{r['id']} — {Decimal(r['amount_minor'])/100:.2f} {r['currency']}"
            f"\nMethod: {METHOD_LABELS.get(r['method'],r['method'])}"
            f"\nStatus: {r['status'].upper()}"
        )
    await update.message.reply_text("\n".join(lines), parse_mode=ParseMode.HTML)


# ----------------------------- NUMBER HISTORY -----------------------------

HISTORY_TZ = ZoneInfo("Asia/Dhaka")


def history_day_bounds(day):
    """Convert a Bangladesh calendar day into UTC ISO timestamp bounds."""
    start_local = datetime.combine(day, datetime.min.time(), tzinfo=HISTORY_TZ)
    end_local = start_local + timedelta(days=1)
    return (start_local.astimezone(timezone.utc).isoformat(timespec="seconds"),
            end_local.astimezone(timezone.utc).isoformat(timespec="seconds"))


def history_keyboard(day, today):
    rows = []
    nav = []
    nav.append(InlineKeyboardButton("⬅️ Previous Day", callback_data=f"numhist:day:{(day-timedelta(days=1)).isoformat()}"))
    if day < today:
        nav.append(InlineKeyboardButton("Next Day ➡️", callback_data=f"numhist:day:{(day+timedelta(days=1)).isoformat()}"))
    rows.append(nav)
    rows.append([InlineKeyboardButton("⬅️ Main Menu", callback_data="numhist:home")])
    return InlineKeyboardMarkup(rows)


async def render_number_history(q, user_id, day):
    today = datetime.now(HISTORY_TZ).date()
    if day > today:
        day = today
    start_utc, end_utc = history_day_bounds(day)
    with db() as c:
        rows = c.execute(
            "SELECT id AS history_id,order_id,order_code,transaction_code,price_cents,created_at, "
            "item_number,item_details,service_name FROM number_history "
            "WHERE user_id=? AND created_at>=? AND created_at<? "
            "ORDER BY created_at DESC,id DESC",
            (user_id, start_utc, end_utc)
        ).fetchall()
    lines = ["📱 <b>NUMBER HISTORY</b>", f"📅 Date: <b>{day.strftime('%d %B %Y')}</b>",
             f"📦 Total Numbers: <b>{len(rows)}</b>", "", "👇 নাম্বারের বিস্তারিত দেখতে নিচের বাটনে চাপ দিন:"]
    keyboard = []
    for index, row in enumerate(rows, 1):
        try:
            created = datetime.fromisoformat(row["created_at"]).astimezone(HISTORY_TZ).strftime("%I:%M %p")
        except Exception:
            created = "সময় পাওয়া যায়নি"
        number = row["item_number"] or "[DELETED]"
        lines.append(f"\n{index}. 📲 <code>{html.escape(number)}</code> — {created}")
        keyboard.append([InlineKeyboardButton(
            f"📱 {number[:28]}", callback_data=f"numhist:item:{row['history_id']}:{day.isoformat()}"
        )])
    if not rows:
        lines.append("\nএই তারিখে আপনি কোনো নাম্বার নেননি।")
    keyboard.extend(history_keyboard(day, today).inline_keyboard)
    await q.edit_message_text("\n".join(lines), parse_mode=ParseMode.HTML,
                              reply_markup=InlineKeyboardMarkup(keyboard))


async def show_number_history(update, context):
    day = datetime.now(HISTORY_TZ).date()
    start_utc, end_utc = history_day_bounds(day)
    with db() as c:
        rows = c.execute(
            "SELECT id AS history_id,order_id,created_at,item_number FROM number_history "
            "WHERE user_id=? AND created_at>=? AND created_at<? "
            "ORDER BY created_at DESC,id DESC", (update.effective_user.id,start_utc,end_utc)
        ).fetchall()
        count = len(rows)
    lines = ["📱 <b>NUMBER HISTORY</b>", f"📅 Date: <b>{day.strftime('%d %B %Y')}</b>",
             f"📦 Total Numbers: <b>{count}</b>", "", "👇 নিচের তালিকা থেকে নাম্বার নির্বাচন করুন:"]
    keyboard=[]
    for row in rows:
        keyboard.append([InlineKeyboardButton(f"📱 {row['item_number'][:28]}",
                         callback_data=f"numhist:item:{row['history_id']}:{day.isoformat()}")])
    if not rows:
        lines.append("\nআজকে এখনো কোনো নাম্বার নেওয়া হয়নি।")
    keyboard.extend(history_keyboard(day, day).inline_keyboard)
    await update.effective_message.reply_text("\n".join(lines), parse_mode=ParseMode.HTML,
                                               reply_markup=InlineKeyboardMarkup(keyboard))


async def show_number_history_item(q, user_id, history_id, day):
    with db() as c:
        row = c.execute(
            "SELECT order_code,transaction_code,price_cents,created_at, "
            "'active' AS status,item_number,item_details,service_name "
            "FROM number_history WHERE id=? AND user_id=?", (history_id,user_id)
        ).fetchone()
    if not row:
        await q.answer("এই নাম্বারের তথ্য পাওয়া যায়নি।", show_alert=True)
        return
    number = row["item_number"] or "[DELETED]"
    details = row["item_details"] or "তথ্য নেই"
    url = extract_number_url(details)
    number, inline_url = split_number_url(number)
    url = url or inline_url
    # Keep the URL out of the visible details text; it is opened by its button.
    details = re.sub(r'https?://[^\s<>]+', '', details).strip() or "তথ্য নেই"
    try:
        created = datetime.fromisoformat(row["created_at"]).astimezone(HISTORY_TZ).strftime("%d %B %Y, %I:%M %p")
    except Exception:
        created = row["created_at"]
    text = (
        "📱 <b>NUMBER DETAILS</b>\n\n"
        f"📲 Number: <code>{html.escape(number)}</code>\n"
        f"🌐 Service: {html.escape(row['service_name'])}\n"
        f"💵 Price: <b>{money(row['price_cents'])}</b>\n"
        f"🆔 Order: <code>{html.escape(row['order_code'])}</code>\n"
        f"🔁 Transaction: <code>{html.escape(row['transaction_code'])}</code>\n"
        f"📅 Date: {html.escape(created)}\n"
        f"📌 Status: {html.escape(row['status'].upper())}\n\n"
        f"📝 Details:\n<code>{html.escape(details)}</code>"
    )
    buttons=[]
    if url:
        buttons.append([InlineKeyboardButton("🔗 Open Number URL", url=url)])
    buttons.append([InlineKeyboardButton("⬅️ Back to Number History", callback_data=f"numhist:day:{day}")])
    await q.edit_message_text(text, parse_mode=ParseMode.HTML, reply_markup=InlineKeyboardMarkup(buttons))


async def review_deposit(q, context, dep_id, action):
    if not is_admin(q.from_user.id):
        await q.answer("শুধু Admin এই কাজ করতে পারবেন।", show_alert=True)
        return
    c = db()
    try:
        c.execute("BEGIN IMMEDIATE")
        dep = c.execute("SELECT * FROM deposits WHERE id=?", (dep_id,)).fetchone()
        if not dep or dep["status"] != "pending":
            c.rollback()
            await q.answer("এই Deposit ইতিমধ্যে Review করা হয়েছে।", show_alert=True)
            return
        status = "approved" if action == "approve" else "rejected"
        c.execute("UPDATE deposits SET status=?,reviewed_at=? WHERE id=? AND status='pending'",
                  (status, now(), dep_id))
        if action == "approve":
            c.execute("INSERT INTO users(user_id,username,balance_cents,created_at) "
                      "VALUES(?,?,?,?) ON CONFLICT(user_id) DO UPDATE SET "
                      "balance_cents=balance_cents+excluded.balance_cents,username=excluded.username",
                      (dep["user_id"], dep["username"] or "", dep["amount_usd_cents"], now()))
        c.commit()
    except Exception:
        c.rollback()
        log.exception("Deposit review failed")
        await q.answer("Review করা যায়নি।", show_alert=True)
        return
    finally:
        c.close()
    await q.edit_message_caption(
        caption=(q.message.caption or "") + f"\n\n<b>{status.upper()}</b> by Admin {q.from_user.id}",
        parse_mode=ParseMode.HTML, reply_markup=None
    )
    try:
        if action == "approve":
            approved_text = (
                f"{premium_emoji('✅')} <b>আপনার Deposit Approve হয়েছে!</b>\n"
                f"{premium_emoji('💰')} <b>{money(dep['amount_usd_cents'])}</b> Balance যোগ হয়েছে।"
            )
            try:
                await context.bot.send_message(
                    dep["user_id"], approved_text, parse_mode=ParseMode.HTML
                )
            except BadRequest:
                log.warning("Deposit approval custom emoji markup rejected; using Unicode fallback.", exc_info=True)
                await context.bot.send_message(
                    dep["user_id"], plain_emoji_text(approved_text)
                )
        else:
            await context.bot.send_message(
                dep["user_id"], "❌ আপনার Deposit Reject করা হয়েছে। Admin-এর সঙ্গে যোগাযোগ করুন।"
            )
    except Exception:
        log.exception("Could not notify user")
    await q.answer(f"Deposit {status}.")


# ----------------------------- ADMIN FLOWS -----------------------------

async def admin_home(q):
    await q.edit_message_text("⚙️ <b>Bot Admin Panel</b>\nএকটি অপশন বেছে নিন:",
                              parse_mode=ParseMode.HTML, reply_markup=admin_menu())


async def prompt(update, context, state, message):
    context.user_data["state"] = state
    await update.effective_message.reply_text(message)


def parse_inventory(text):
    """Parse supported number stock text formats, including current and legacy layouts."""
    text = str(text or '').replace('\r\n', '\n').replace('\r', '\n').lstrip('\ufeff').strip()
    if not text:
        raise ValueError("ফাইলটি খালি।")

    number_re = re.compile(r'^\+?\d{5,20}$')
    single_row_re = re.compile(
        r'^(\+?\d{5,20})\s*(?:-{2,}|\||\t)\s*(https?://\S+)$',
        re.IGNORECASE
    )
    spaced_row_re = re.compile(r'^(\+?\d{5,20})\s+(https?://\S+)$', re.IGNORECASE)

    def clean_url(value):
        return value.rstrip('.,);]}')

    def parse_single_row(line):
        line = line.strip()
        match = single_row_re.match(line) or spaced_row_re.match(line)
        if match:
            return match.group(1), clean_url(match.group(2))
        return None

    # State-machine parser supports:
    # 1) Number----URL on each line
    # 2) Legacy blocks: Number, then URL/details, blank line, next Number...
    # 3) Legacy alternating lines without blank lines: Number / URL / Number / URL
    pairs = []
    current_number = None
    current_details = []

    def flush():
        nonlocal current_number, current_details
        if current_number is not None:
            pairs.append((current_number, '\n'.join(current_details).strip()))
        current_number = None
        current_details = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            flush()
            continue

        row_pair = parse_single_row(line)
        if row_pair:
            flush()
            pairs.append(row_pair)
            continue

        if number_re.fullmatch(line):
            # A new number starts the next record, even if the old file omitted blank lines.
            flush()
            current_number = line
            continue

        if current_number is None:
            # Allow a legacy first line that itself contains number----URL variants.
            row_pair = parse_single_row(line)
            if row_pair:
                pairs.append(row_pair)
                continue
            raise ValueError(
                "ফাইলের Format বুঝতে পারিনি। Number----URL দিন, অথবা পুরোনো নিয়মে "
                "প্রথমে Number এবং পরের লাইনে URL/Details দিন।"
            )

        current_details.append(line)

    flush()

    if not pairs:
        raise ValueError("কোনো Number/URL পাওয়া যায়নি।")

    seen = set()
    for number, _details in pairs:
        key = number.casefold()
        if key in seen:
            raise ValueError(f"একই Number একাধিকবার দেওয়া হয়েছে: {number}")
        seen.add(key)

    return pairs

async def add_service_details(update, context, text):
    data = context.user_data
    try:
        pairs = parse_inventory(text)
    except ValueError as e:
        await update.message.reply_text(str(e))
        return
    country, service_name, price_cents = data["new_country"], data["new_service"], data["new_price"]
    c = db()
    try:
        c.execute("BEGIN IMMEDIATE")
        existing = {r["item_number"].casefold() for r in c.execute("SELECT item_number FROM inventory")}
        duplicates = [n for n, _ in pairs if n.casefold() in existing]
        if duplicates:
            c.rollback()
            await update.message.reply_text("এই Number আগে থেকেই যোগ করা আছে: " + ", ".join(duplicates[:10]))
            return
        cur = c.execute("INSERT INTO services(country,service_name,price_cents,created_at) VALUES(?,?,?,?)",
                        (country, service_name, price_cents, now()))
        sid = cur.lastrowid
        c.executemany("INSERT INTO inventory(service_id,item_number,item_details,status,created_at) VALUES(?,?,?,'available',?)",
                      [(sid, n, d, now()) for n, d in pairs])
        c.commit()
    except Exception:
        c.rollback()
        log.exception("Could not add service stock")
        await update.message.reply_text("Service/Stock যোগ করা যায়নি। আবার চেষ্টা করুন।")
        return
    finally:
        c.close()
    context.user_data.clear()
    await update.message.reply_text(
        f"✅ Service Added!\nCountry: {country}\nService: {service_name}\n"
        f"Price: {money(price_cents)}\nStock Added: {len(pairs)} pair(s)",
        reply_markup=main_menu(update.effective_user.id))

async def show_price_services(q, price_kind, page=0):
    with db() as c:
        rows = c.execute("SELECT id,country,service_name,price_cents,file_price_cents FROM services WHERE active=1 ORDER BY country,service_name").fetchall()
    if not rows:
        await q.edit_message_text("কোনো Service নেই। আগে Add Service বা Add File করুন।", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data="adm:home")]])); return
    kb=[]
    for r in rows:
        current = r['price_cents'] if price_kind == 'number' else r['file_price_cents']
        kb.append([InlineKeyboardButton(f"{r['country']} / {r['service_name']} — {money(current)}", callback_data=f"price:set:{price_kind}:{r['id']}")])
    kb.append([InlineKeyboardButton("⬅️ Back", callback_data="adm:home")])
    title = "Number Price" if price_kind == 'number' else "File Price (প্রতি Account)"
    await q.edit_message_text(f"{title} পরিবর্তন করতে Service নির্বাচন করুন:", reply_markup=InlineKeyboardMarkup(kb))

async def bulk_buy_file(q, context, service_id, quantity):
    """Validate and complete a Get File order; never debit on validation failure."""
    user_id = q.from_user.id
    minimum = max(1, int(setting("min_file_qty", "10") or 1))
    if not isinstance(quantity, int) or quantity < minimum or quantity > 500:
        await q.message.reply_text(
            f"❌ Minimum {minimum} পিস নিতে হবে।\nসর্বোচ্চ ৫০০ পিস।\nসঠিক Quantity লিখে আবার চেষ্টা করুন।"
        )
        return False

    c = db()
    try:
        c.execute("BEGIN IMMEDIATE")
        service = c.execute(
            "SELECT * FROM services WHERE id=? AND active=1", (service_id,)
        ).fetchone()
        if not service:
            c.rollback()
            await q.message.reply_text("❌ Service পাওয়া যায়নি বা বন্ধ আছে। Get File থেকে আবার Service নির্বাচন করুন।")
            return False

        price = service['file_price_cents']
        if price is None or price <= 0:
            c.rollback()
            await q.message.reply_text("❌ এই Service-এর Price এখনো Admin সেট করেননি। অনুগ্রহ করে Support/Admin-এর সাথে যোগাযোগ করুন।")
            return False

        items = c.execute(
            "SELECT * FROM inventory WHERE service_id=? AND status='available' ORDER BY id LIMIT ?",
            (service_id, quantity)
        ).fetchall()
        available = len(items)
        if available < quantity:
            c.rollback()
            if available == 0:
                msg = "❌ এই Service-এর কোনো Account এখন Available নেই।"
            else:
                msg = f"❌ পর্যাপ্ত Stock নেই!\nআপনি চেয়েছেন: {quantity} পিস\nAvailable Account: {available} পিস"
            await q.message.reply_text(msg + "\n\nStock আপডেট হলে আবার চেষ্টা করুন। আপনার Balance থেকে কোনো টাকা কাটা হয়নি।")
            return False

        total = price * quantity
        debit = c.execute(
            "UPDATE users SET balance_cents=balance_cents-? WHERE user_id=? AND balance_cents>=?",
            (total, user_id, total)
        )
        if debit.rowcount != 1:
            c.rollback()
            with db() as check_db:
                user = check_db.execute("SELECT balance_cents FROM users WHERE user_id=?", (user_id,)).fetchone()
            current = user['balance_cents'] if user else 0
            await q.message.reply_text(
                f"❌ আপনার পর্যাপ্ত Balance নেই!\nপ্রয়োজন: {money(total)}\n"
                f"বর্তমান Balance: {money(current)}\nঘাটতি: {money(max(0, total-current))}\n\n"
                "অনুগ্রহ করে Deposit করে আবার চেষ্টা করুন। কোনো টাকা কাটা হয়নি।"
            )
            return False

        batch = make_code("FILE")
        for item in items:
            order_code, txn_code = make_code("ORD"), make_code("TXN")
            cur = c.execute(
                "INSERT INTO orders(order_code,transaction_code,user_id,service_id,inventory_id,price_cents,status,created_at) VALUES(?,?,?,?,?,?,'active',?)",
                (order_code, txn_code, user_id, service_id, item['id'], price, now())
            )
            changed = c.execute(
                "UPDATE inventory SET status='sold',order_id=? WHERE id=? AND status='available'",
                (cur.lastrowid, item['id'])
            ).rowcount
            if changed != 1:
                raise RuntimeError("Inventory item was no longer available")
        c.commit()
    except Exception:
        c.rollback()
        log.exception("Bulk file order failed")
        await q.message.reply_text("❌ Order সম্পন্ন করা যায়নি। আপনার Balance কাটা হয়নি। কিছুক্ষণ পর আবার চেষ্টা করুন অথবা Support-এ যোগাযোগ করুন।")
        return False
    finally:
        c.close()

    try:
        # Read the balance after the committed debit so the receipt shows the real remaining amount.
        with db() as balance_db:
            balance_row = balance_db.execute(
                "SELECT balance_cents FROM users WHERE user_id=?", (user_id,)
            ).fetchone()
        remaining_balance = balance_row["balance_cents"] if balance_row else 0

        body = '\n\n'.join(f"{it['item_number']}\n{it['item_details']}" for it in items)
        from io import BytesIO
        out = BytesIO(body.encode('utf-8'))
        out.name = f"{service['country']}_{service['service_name']}_{quantity}_accounts.txt"
        await q.message.reply_document(
            document=out,
            caption=(f"✅ <b>File Order Successful</b>\n\nTransaction: <code>{batch}</code>\n"
                     f"Country: {html.escape(service['country'])}\nService: {html.escape(service['service_name'])}\n"
                     f"Quantity: {quantity} পিস\n"
                     f"Per Account Price: {money(price)} × {quantity}\n"
                     f"Total Deducted: {money(total)}\n"
                     f"Remaining Balance: {money(remaining_balance)}"),
            parse_mode=ParseMode.HTML
        )
        await q.message.reply_text(
            f"✅ {quantity}টি Account-এর TXT File সফলভাবে তৈরি ও পাঠানো হয়েছে।\n"
            f"প্রতি Account: {money(price)} × {quantity} পিস\n"
            f"মোট কাটা হয়েছে: {money(total)}\n"
            f"অবশিষ্ট Balance: {money(remaining_balance)}\n"
            f"Transaction: {batch}"
        )
    except Exception:
        log.exception("File delivery failed after order commit: %s", batch)
        await q.message.reply_text(
            f"⚠️ আপনার Order তৈরি হয়েছে, কিন্তু File পাঠাতে সমস্যা হয়েছে।\nTransaction: {batch}\n"
            "এই Transaction ID দিয়ে Support-এ যোগাযোগ করুন। আবার অর্ডার করবেন না।"
        )
    return True

async def handle_admin_text(update, context, text):
    state = context.user_data.get("state")
    uid = update.effective_user.id
    if not state:
        return False
    if not is_admin(uid):
        context.user_data.clear()
        await update.message.reply_text("Admin permission নেই।")
        return True

    if state == "custom_button_emoji":
        key = context.user_data.get("custom_button_key")
        if key not in CUSTOMIZABLE_BUTTONS:
            context.user_data.clear()
            await update.message.reply_text("বাটন নির্বাচন পাওয়া যায়নি। আবার Customize Button খুলুন।")
            return True
        raw = (text or "").strip()
        if raw.upper() in ("CLEAR", "REMOVE", "DELETE", "RESET", "মুছুন"):
            set_setting(f"button_emoji_{key}", "")
            context.user_data.clear()
            await update.message.reply_text("✅ এই বাটনের Emoji ডিফল্ট অবস্থায় ফিরিয়ে দেওয়া হয়েছে।", reply_markup=main_menu(uid))
            return True
        custom_id = None
        for entity in (getattr(update.message, "entities", None) or []):
            if getattr(entity, "type", None) == "custom_emoji" and getattr(entity, "custom_emoji_id", None):
                custom_id = str(entity.custom_emoji_id)
                break
        setting_key = f"button_emoji_{key}"
        if custom_id:
            set_setting(setting_key, f"id:{custom_id}")
        elif raw.isdigit() and len(raw) >= 5:
            set_setting(setting_key, f"id:{raw}")
        elif raw and len(raw) <= 24 and not re.search(r"[A-Za-z]", raw):
            set_setting(setting_key, f"emoji:{raw}")
        else:
            await update.message.reply_text("একটি Emoji অথবা Premium Emoji ID পাঠান। ডিফল্টে ফিরাতে CLEAR লিখুন।")
            return True
        label = CUSTOMIZABLE_BUTTONS[key][0]
        context.user_data.clear()
        await update.message.reply_text(f"✅ {label} বাটনের Emoji আপডেট হয়েছে।", reply_markup=main_menu(uid))
        return True

    if state == "zinipay_api_key":
        api_key = text.strip()
        if len(api_key) < 8 or len(api_key) > 500 or any(ch.isspace() for ch in api_key):
            await update.message.reply_text("সঠিক ZiniPay API Key পাঠান। Key-তে space থাকবে না।")
            return True
        set_setting("zinipay_api_key", api_key)
        context.user_data.clear()
        menu_text, menu_markup = auto_pay_menu()
        await update.message.reply_text("✅ ZiniPay API Key নিরাপদে Database-এ Save হয়েছে।\n\n" + menu_text, parse_mode=ParseMode.HTML, reply_markup=menu_markup)
        return True
    if state == "zinipay_public_url":
        raw_url = text.strip().rstrip("/")
        parsed = urlparse(raw_url)
        if parsed.scheme != "https" or not parsed.netloc or parsed.query or parsed.fragment:
            await update.message.reply_text("সঠিক HTTPS Website Public URL দিন। উদাহরণ: https://your-app.up.railway.app")
            return True
        set_setting("zinipay_public_base_url", raw_url)
        context.user_data.clear()
        menu_text, menu_markup = auto_pay_menu()
        await update.message.reply_text("✅ Website Public URL Save হয়েছে।\nWebhook URL: <code>" + html.escape(raw_url + "/zinipay/webhook") + "</code>\n\n" + menu_text, parse_mode=ParseMode.HTML, reply_markup=menu_markup)
        return True

    if state == "add_admin_id":
        try: new_id = int(text.strip())
        except ValueError:
            await update.message.reply_text("সঠিক Numeric Telegram Admin ID পাঠান।"); return True
        with db() as c: c.execute("INSERT OR IGNORE INTO admins(user_id,added_at) VALUES(?,?)",(new_id,now()))
        context.user_data.clear()
        await update.message.reply_text(f"✅ Admin Added: {new_id}")
    elif state == "remove_admin_id":
        try: rem_id = int(text.strip())
        except ValueError:
            await update.message.reply_text("সঠিক Numeric Telegram Admin ID পাঠান।"); return True
        if rem_id == OWNER_ID:
            await update.message.reply_text("Owner ID Remove করা যাবে না।"); return True
        with db() as c: c.execute("DELETE FROM admins WHERE user_id=?", (rem_id,))
        context.user_data.clear()
        await update.message.reply_text(f"✅ Admin Removed: {rem_id}")
    elif state in ("join_channel_add","deposit_channel_add"):
        ref, link = parse_channel_input(text)
        if not ref:
            await update.message.reply_text("Public channel link, @channelusername অথবা numeric Chat ID পাঠান।"); return True
        kind = "join" if state == "join_channel_add" else "deposit"
        with db() as c:
            c.execute("INSERT OR IGNORE INTO channels(kind,chat_ref,invite_link) VALUES(?,?,?)",
                      (kind, ref, link or text.strip()))
        context.user_data.clear()
        await update.message.reply_text(f"✅ {kind.title()} Channel Saved: {ref}")
    elif state in ("join_channel_remove","deposit_channel_remove"):
        kind = "join" if state == "join_channel_remove" else "deposit"
        with db() as c:
            rows = c.execute("SELECT id,chat_ref FROM channels WHERE kind=?", (kind,)).fetchall()
        if not rows:
            context.user_data.clear()
            await update.message.reply_text("এই ধরনের কোনো Channel নেই।"); return True
        # Match by numeric row ID or exact reference.
        with db() as c:
            if text.strip().isdigit():
                c.execute("DELETE FROM channels WHERE id=? AND kind=?", (int(text.strip()),kind))
            else:
                c.execute("DELETE FROM channels WHERE chat_ref=? AND kind=?", (text.strip(),kind))
        context.user_data.clear()
        await update.message.reply_text("✅ Channel Remove করা হয়েছে (যদি ID/লিংক মিলে থাকে)।")
    elif state == "add_balance":
        parts = text.split()
        if len(parts) != 2:
            await update.message.reply_text("Format: USER_ID AMOUNT_USD (যেমন 123456789 5.00)"); return True
        try: target, cents = int(parts[0]), parse_amount(parts[1])
        except ValueError: cents = None
        if not cents:
            await update.message.reply_text("সঠিক User ID ও Amount দিন।"); return True
        with db() as c:
            c.execute("INSERT INTO users(user_id,username,balance_cents,created_at) VALUES(?,?,?,?) "
                      "ON CONFLICT(user_id) DO UPDATE SET balance_cents=balance_cents+excluded.balance_cents",
                      (target,"",cents,now()))
        context.user_data.clear()
        await update.message.reply_text(f"✅ {money(cents)} যোগ হয়েছে।")
        try: await context.bot.send_message(target,f"💰 Admin আপনার Balance-এ {money(cents)} যোগ করেছেন।")
        except Exception: pass
    elif state == "sub_balance":
        parts = text.split()
        if len(parts) != 2:
            await update.message.reply_text("Format: USER_ID AMOUNT_USD (যেমন 123456789 5.00)"); return True
        try: target, cents = int(parts[0]), parse_amount(parts[1])
        except ValueError: cents = None
        if not cents:
            await update.message.reply_text("সঠিক User ID ও Amount দিন।"); return True
        with db() as c:
            row = c.execute("SELECT balance_cents FROM users WHERE user_id=?", (target,)).fetchone()
            if not row or row["balance_cents"] < cents:
                await update.message.reply_text("User নেই অথবা Balance পর্যাপ্ত নয়।"); return True
            c.execute("UPDATE users SET balance_cents=balance_cents-? WHERE user_id=?", (cents,target))
        context.user_data.clear()
        await update.message.reply_text(f"✅ {money(cents)} কমানো হয়েছে।")
    elif state == "set_minimum_qty":
        if not text.isdigit() or not (1 <= int(text) <= 500):
            await update.message.reply_text("১ থেকে ৫০০-এর মধ্যে Minimum Quantity লিখুন।"); return True
        kind = context.user_data.get("minimum_kind")
        key = "min_number_qty" if kind == "number" else "min_file_qty"
        set_setting(key, int(text))
        context.user_data.clear()
        await update.message.reply_text(
            f"✅ {'Get Number' if kind == 'number' else 'Get File'} Minimum Quantity সেট হয়েছে: {text}টি",
            reply_markup=main_menu(uid))
    elif state == "set_price_value":
        cents=parse_amount(text)
        if cents is None:
            await update.message.reply_text("সঠিক Price লিখুন। যেমন 0.10"); return True
        kind=context.user_data.get("price_kind"); sid=context.user_data.get("price_service_id")
        col="price_cents" if kind=="number" else "file_price_cents"
        with db() as c: c.execute(f"UPDATE services SET {col}=? WHERE id=? AND active=1",(cents,sid))
        context.user_data.clear(); await update.message.reply_text(f"✅ {'Number' if kind=='number' else 'File'} Price সেট হয়েছে: {money(cents)}",reply_markup=main_menu(uid))
    elif state == "file_country":
        context.user_data["file_upload_country"]=text.strip(); context.user_data["state"]="file_service"
        await update.message.reply_text("Service Name লিখুন। যেমন WhatsApp / Telegram")
    elif state == "file_service":
        context.user_data["file_upload_service"]=text.strip(); context.user_data["state"]="file_document"
        await update.message.reply_text("এখন TXT/CSV বা যেকোনো Text ফাইল Document হিসেবে পাঠান। নতুন ফরম্যাটে প্রতি লাইনে Number----URL দিন। পুরোনো ফরম্যাটে Number-এর পরের লাইনে URL/Details দিলেও হবে; খালি লাইন থাকুক বা না থাকুক—দুই নিয়মই সাপোর্ট করবে।")
    elif state == "file_country_unused":
        context.user_data["new_country"] = text.strip()
        context.user_data["state"] = "new_service"
        await update.message.reply_text("Service Name পাঠান।")
    elif state == "new_service":
        context.user_data["new_service"] = text.strip()
        context.user_data["state"] = "new_price"
        await update.message.reply_text("এই Service-এর Price USD-তে পাঠান। যেমন: 0.10")
    elif state == "new_price":
        cents = parse_amount(text)
        if cents is None:
            await update.message.reply_text("সঠিক Price পাঠান। যেমন 0.10"); return True
        context.user_data["new_price"] = cents
        context.user_data["state"] = "new_details"
        await update.message.reply_text(
            "এখন Number ও Details/URL পাঠান। প্রতিটি জোড়ায় প্রথম লাইনে Number, "
            "দ্বিতীয় লাইনে তার Details/URL দিন। জোড়ার মাঝে একটি খালি লাইন রাখুন।\n\n"
            "উদাহরণ:\n<code>43346476676767\nhttps://example.com/one\n\n"
            "4664676767667\nhttps://example.com/two</code>",
            parse_mode=ParseMode.HTML
        )
    elif state == "new_details":
        await add_service_details(update, context, text)
    elif state == "support_contact":
        parts = text.strip().split()
        if len(parts) != 2 or not parts[0].isdigit() or not parts[1].startswith("@"):
            await update.message.reply_text(
                "সঠিক Format-এ পাঠান:\n<code>123456789 @supportusername</code>\n"
                "প্রথমে Numeric Telegram ID, তারপর @Username দিন।",
                parse_mode=ParseMode.HTML
            ); return True
        support_id, support_username = parts[0], parts[1]
        if not re.fullmatch(r"@[A-Za-z0-9_]{5,32}", support_username):
            await update.message.reply_text("সঠিক Telegram @Username দিন।"); return True
        set_setting("support_id", support_id)
        set_setting("support_username", support_username)
        set_setting("support_link", "https://t.me/" + support_username[1:])
        context.user_data.clear()
        await update.message.reply_text(
            f"✅ Support Contact Saved!\nID: <code>{support_id}</code>\n"
            f"Username: {html.escape(support_username)}",
            parse_mode=ParseMode.HTML
        )
    elif state == "payment_details":
        method = context.user_data.get("payment_method")
        set_setting(f"{method}_details", text.strip())
        context.user_data.clear()
        await update.message.reply_text("✅ Payment Details Saved।")
    elif state == "exchange_rate":
        try:
            rate = Decimal(text.strip())
            if rate <= 0: raise ValueError()
        except Exception:
            await update.message.reply_text("সঠিক BDT Rate দিন। যেমন 120"); return True
        set_setting("usd_bdt_rate", str(rate))
        context.user_data.clear()
        await update.message.reply_text(f"✅ 1 USD = {rate} BDT সেট করা হয়েছে।")
    elif state == "broadcast":
        context.user_data.clear()
        with db() as c: users = c.execute("SELECT user_id FROM users").fetchall()
        sent = 0
        for row in users:
            try:
                await context.bot.send_message(row["user_id"], text)
                sent += 1
            except Exception:
                pass
        await update.message.reply_text(f"📨 Broadcast complete. Sent: {sent}")
    else:
        context.user_data.clear()
        await update.message.reply_text("এই ধাপটি আর চালু নেই। আবার চেষ্টা করুন।")
    return True


# ----------------------------- SERVICE MANAGEMENT -----------------------------

SERVICES_PER_PAGE = 8

async def show_admin_services(q, page=0):
    with db() as c:
        total = c.execute("SELECT COUNT(*) FROM services WHERE active=1").fetchone()[0]
        if total and page * SERVICES_PER_PAGE >= total:
            page = (total - 1) // SERVICES_PER_PAGE
        rows = c.execute(
            "SELECT s.id,s.country,s.service_name,s.price_cents,s.file_price_cents,"
            "COALESCE(SUM(CASE WHEN i.status='available' THEN 1 ELSE 0 END),0) AS stock "
            "FROM services s LEFT JOIN inventory i ON i.service_id=s.id "
            "WHERE s.active=1 "
            "GROUP BY s.id ORDER BY s.id DESC LIMIT ? OFFSET ?",
            (SERVICES_PER_PAGE, page * SERVICES_PER_PAGE)
        ).fetchall()
    if not total:
        await q.edit_message_text("📋 <b>All Services</b>\\nকোনো Service নেই।",
            parse_mode=ParseMode.HTML,
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data="adm:home")]]))
        return
    lines = [f"📋 <b>All Services</b> — {total}টি\\n"]
    keyboard = []
    for r in rows:
        lines.append(f"#{r['id']} | {html.escape(r['country'])} — {html.escape(r['service_name'])}\\n"
                     f"Number: {money(r['price_cents'])} | File: {money(r['file_price_cents'])}/Account | Stock: {r['stock']}")
        keyboard.append([
            InlineKeyboardButton(f"🗂 Delete File — #{r['id']}", callback_data=f"filebatches:{r['id']}:{page}"),
            InlineKeyboardButton(f"🗑 Delete Service #{r['id']}", callback_data=f"svcdelete:{r['id']}:{page}")
        ])
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton("⬅️ Previous", callback_data=f"svcpage:{page-1}"))
    if (page + 1) * SERVICES_PER_PAGE < total:
        nav.append(InlineKeyboardButton("Next ➡️", callback_data=f"svcpage:{page+1}"))
    if nav: keyboard.append(nav)
    keyboard.append([InlineKeyboardButton("⬅️ Back", callback_data="adm:home")])
    await q.edit_message_text("\\n".join(lines), parse_mode=ParseMode.HTML,
                              reply_markup=InlineKeyboardMarkup(keyboard))


async def show_service_delete_confirmation(q, service_id, page):
    with db() as c:
        row = c.execute("SELECT id,country,service_name,active FROM services WHERE id=?",
                        (service_id,)).fetchone()
    if not row:
        await q.answer("Service পাওয়া যায়নি।", show_alert=True)
        return
    await q.edit_message_text(
        "⚠️ <b>Confirm Service Delete</b>\\n\\n"
        f"Service: {html.escape(row['service_name'])}\\n"
        f"Country: {html.escape(row['country'])}\\nID: <code>{row['id']}</code>\\n\\n"
        "Confirm করলে এই Service, এর সব Stock এবং সংশ্লিষ্ট Order record স্থায়ীভাবে মুছে যাবে। এই কাজ Undo করা যাবে না।",
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Confirm Delete", callback_data=f"svcconfirm:{service_id}:{page}")],
            [InlineKeyboardButton("❌ Cancel", callback_data=f"svccancel:{page}")]
        ]))


async def show_file_batches(q, service_id, page=0):
    """Show uploaded TXT files as whole batches, never individual account numbers."""
    with db() as c:
        service = c.execute("SELECT country,service_name FROM services WHERE id=? AND active=1", (service_id,)).fetchone()
        batches = c.execute(
            "SELECT b.id,b.file_name,b.created_at,COUNT(i.id) AS remaining "
            "FROM file_batches b LEFT JOIN inventory i ON i.batch_id=b.id "
            "WHERE b.service_id=? GROUP BY b.id ORDER BY b.id DESC", (service_id,)
        ).fetchall()
    if not service:
        await q.answer("Service পাওয়া যায়নি।", show_alert=True); return
    if not batches:
        await q.edit_message_text(
            f"🗂 <b>File Delete</b>\n{html.escape(service['country'])} — {html.escape(service['service_name'])}\n\n"
            "এই Service-এ নতুন File Batch নেই। আগের Upload করা stock-এ File Batch তথ্য সংরক্ষিত ছিল না, তাই সেগুলো এখানে দেখাবে না।",
            parse_mode=ParseMode.HTML,
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data=f"svcpage:{page}")]])
        ); return
    lines=[f"🗂 <b>Uploaded Files</b>\n{html.escape(service['country'])} — {html.escape(service['service_name'])}\n"]
    kb=[]
    for b in batches:
        lines.append(f"📄 {html.escape(b['file_name'])} — {b['remaining']} Account")
        kb.append([InlineKeyboardButton(f"🗑 Delete File: {b['file_name'][:35]}", callback_data=f"filebatchdel:{b['id']}:{service_id}:{page}")])
    kb.append([InlineKeyboardButton("⬅️ Back", callback_data=f"svcpage:{page}")])
    await q.edit_message_text("\n".join(lines), parse_mode=ParseMode.HTML, reply_markup=InlineKeyboardMarkup(kb))


async def confirm_file_batch_delete(q, batch_id, service_id, page):
    with db() as c:
        b=c.execute("SELECT file_name,account_count FROM file_batches WHERE id=? AND service_id=?",(batch_id,service_id)).fetchone()
    if not b:
        await q.answer("File পাওয়া যায়নি।",show_alert=True); return
    await q.edit_message_text(
        "⚠️ <b>Confirm File Delete</b>\n\n"
        f"📄 File: {html.escape(b['file_name'])}\n📦 Imported Accounts: {b['account_count']}\n\n"
        "Confirm করলে এই ফাইলের সব Account Number ও Details স্থায়ীভাবে মুছে যাবে। Order History থাকবে।",
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ পুরো File Delete",callback_data=f"filebatchconfirm:{batch_id}:{service_id}:{page}")],
            [InlineKeyboardButton("❌ Cancel",callback_data=f"filebatches:{service_id}:{page}")]
        ])
    )


# ----------------------------- CALLBACKS -----------------------------

async def show_live_stock(q):
    """Read current inventory counts directly from SQLite whenever opened/refreshed."""
    if not is_admin(q.from_user.id):
        await q.answer("শুধু Admin দেখতে পারবেন।", show_alert=True)
        return
    with db() as c:
        totals = c.execute(
            "SELECT COUNT(*) AS total, "
            "SUM(CASE WHEN status='available' THEN 1 ELSE 0 END) AS available, "
            "SUM(CASE WHEN status='sold' THEN 1 ELSE 0 END) AS sold, "
            "SUM(CASE WHEN status='reserved' THEN 1 ELSE 0 END) AS reserved "
            "FROM inventory"
        ).fetchone()
        rows = c.execute(
            "SELECT s.country, s.service_name, "
            "SUM(CASE WHEN i.status='available' THEN 1 ELSE 0 END) AS available, "
            "SUM(CASE WHEN i.status='sold' THEN 1 ELSE 0 END) AS sold, "
            "SUM(CASE WHEN i.status='reserved' THEN 1 ELSE 0 END) AS reserved "
            "FROM services s LEFT JOIN inventory i ON i.service_id=s.id "
            "WHERE s.active=1 GROUP BY s.id ORDER BY s.country, s.service_name"
        ).fetchall()
    total = totals['total'] or 0
    available = totals['available'] or 0
    sold = totals['sold'] or 0
    reserved = totals['reserved'] or 0
    lines = [
        "📊 <b>LIVE STOCK REPORT</b>",
        "━━━━━━━━━━━━━━━━━━",
        f"📦 মোট Account: <b>{total}</b>",
        f"🟢 Available Stock: <b>{available}</b>",
        f"🔴 Sold Account: <b>{sold}</b>",
        f"🟡 Reserved: <b>{reserved}</b>",
        "━━━━━━━━━━━━━━━━━━",
        "🌍 <b>Country / Service Details</b>",
    ]
    if rows:
        current_country = None
        for row in rows:
            if row['country'] != current_country:
                current_country = row['country']
                lines.append(f"\n🌐 <b>{html.escape(current_country)}</b>")
            lines.append(
                f"  • {html.escape(row['service_name'])}: "
                f"🟢 {row['available'] or 0} | 🔴 {row['sold'] or 0} sold"
                + (f" | 🟡 {row['reserved']}" if row['reserved'] else "")
            )
    else:
        lines.append("এখনো কোনো Country/Account যোগ করা হয়নি।")
    lines.append("\n<i>Refresh চাপলে Database থেকে একদম নতুন Stock হিসাব দেখাবে।</i>")
    text = "\n".join(lines)
    # Telegram message text limit is 4096 characters; keep the summary intact.
    if len(text) > 3900:
        text = text[:3850] + "\n...বাকি Service দেখতে All Services ব্যবহার করুন।"
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔄 Refresh Live Stock", callback_data="live:refresh")],
        [InlineKeyboardButton("⬅️ Back to Admin Panel", callback_data="adm:home")],
    ])
    await q.edit_message_text(text, parse_mode=ParseMode.HTML, reply_markup=keyboard)


async def callback_router(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    data = q.data or ""

    if data == "numhist:home":
        await q.answer()
        await q.message.reply_text("🇺🇸 USA NAMBAR BOT 🤖", reply_markup=main_menu(q.from_user.id))
        return
    if data.startswith("numhist:day:"):
        try:
            day = datetime.strptime(data.split(":", 2)[2], "%Y-%m-%d").date()
        except ValueError:
            await q.answer("তারিখটি সঠিক নয়।", show_alert=True); return
        await q.answer()
        await render_number_history(q, q.from_user.id, day)
        return
    if data.startswith("numhist:item:"):
        await q.answer()
        _, _, order_id, day_text = data.split(":", 3)
        await show_number_history_item(q, q.from_user.id, int(order_id), day_text)
        return

    # Main-menu inline buttons dispatch to the same existing menu actions.
    # This preserves the existing action logic while enabling colored buttons.
    menu_actions = {
        "menu:gate": "🔢 Gate Number",
        "menu:file": "📁 Get File",
        "menu:balance": "💰 Balance",
        "menu:deposit": "➕ Deposit",
        "menu:history": "📱 Number History",
        "menu:support": "📞 Support",
        "menu:admin": "⚙️ Bot Admin",
    }
    if data in menu_actions:
        if data == "menu:admin" and not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True)
            return
        await q.answer()
        # Reuse text_router's existing action logic through a message-shaped adapter.
        message_adapter = SimpleNamespace(
            text=menu_actions[data],
            reply_text=q.message.reply_text,
        )
        update_adapter = SimpleNamespace(
            message=message_adapter,
            effective_message=q.message,
            effective_user=q.from_user,
        )
        await text_router(update_adapter, context)
        return

    if data.startswith("filebatches:"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        _, sid, page = data.split(":")
        await show_file_batches(q, int(sid), int(page)); return
    if data.startswith("filebatchdel:"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        _, bid, sid, page = data.split(":")
        await confirm_file_batch_delete(q, int(bid), int(sid), int(page)); return
    if data.startswith("filebatchconfirm:"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        _, bid, sid, page = data.split(":")
        c=db()
        try:
            c.execute("BEGIN IMMEDIATE")
            exists=c.execute("SELECT id FROM file_batches WHERE id=? AND service_id=?",(int(bid),int(sid))).fetchone()
            if not exists:
                c.rollback(); deleted=False
            else:
                # Preserve order rows: redact linked inventory data, hard-delete unreferenced rows.
                # Keep order history rows intact, but erase the purchased number/details
                # from their linked inventory rows. Unreferenced accounts are hard-deleted.
                c.execute(
                    "UPDATE inventory SET item_number='[DELETED]', item_details='[FILE DELETED]', batch_id=NULL "
                    "WHERE batch_id=? AND id IN (SELECT inventory_id FROM orders)",
                    (int(bid),)
                )
                c.execute(
                    "DELETE FROM inventory WHERE batch_id=? AND id NOT IN (SELECT inventory_id FROM orders)",
                    (int(bid),)
                )
                c.execute("DELETE FROM file_batches WHERE id=?", (int(bid),))
                c.commit(); deleted=True
        except Exception:
            c.rollback(); log.exception("File batch deletion failed")
            await q.answer("File Delete করা যায়নি। আবার চেষ্টা করুন।",show_alert=True); return
        finally:
            c.close()
        await q.answer("✅ পুরো File ও এর Account Data Delete হয়েছে। Order History রাখা হয়েছে।" if deleted else "File পাওয়া যায়নি।", show_alert=not deleted)
        await show_file_batches(q,int(sid),int(page)); return

    if data.startswith("svcpage:"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        await show_admin_services(q, int(data.split(":")[1]))
        return
    if data.startswith("svcdelete:"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        _, sid, page = data.split(":")
        await show_service_delete_confirmation(q, int(sid), int(page))
        return
    if data.startswith("svcconfirm:"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        _, sid, page = data.split(":")
        # Permanently remove the service and every linked record in one transaction.
        c = db()
        try:
            c.execute("BEGIN IMMEDIATE")
            service = c.execute(
                "SELECT id FROM services WHERE id=? AND active=1", (int(sid),)
            ).fetchone()
            if service:
                c.execute("DELETE FROM orders WHERE service_id=?", (int(sid),))
                c.execute("DELETE FROM inventory WHERE service_id=?", (int(sid),))
                c.execute("DELETE FROM file_batches WHERE service_id=?", (int(sid),))
                changed = c.execute(
                    "DELETE FROM services WHERE id=? AND active=1", (int(sid),)
                ).rowcount
                c.commit()
            else:
                changed = 0
                c.rollback()
        except Exception:
            c.rollback()
            log.exception("Permanent service deletion failed")
            await q.answer("Delete করা যায়নি। আবার চেষ্টা করুন।", show_alert=True)
            return
        finally:
            c.close()

        if changed:
            await q.answer("✅ Service ও সংশ্লিষ্ট সব Data স্থায়ীভাবে Delete হয়েছে।")
        else:
            await q.answer("Service পাওয়া যায়নি অথবা আগেই Delete হয়েছে।", show_alert=True)
        await show_admin_services(q, int(page))
        return
    if data.startswith("svccancel:"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        await show_admin_services(q, int(data.split(":")[1]))
        return

    if data == "join:verify":
        joined, _ = await check_joined(q.from_user.id, context)
        if joined:
            await q.answer("✅ Join verified!")
            try:
                await q.message.delete()
            except Exception:
                pass
            welcome_text = (
                f'{premium_emoji("🎉")} <b>Channel Join Successful!</b> {premium_emoji("✅")}\n'
                f'{premium_emoji("🇺🇸")} <b>Welcome to USA NAMBAR BOT</b>\n'
                f'{premium_emoji("🤖")} Welcome! {premium_emoji("💜")}\n'
                'নিচের Menu থেকে একটি অপশন বেছে নিন'
            )
            try:
                await q.message.reply_text(
                    welcome_text, parse_mode=ParseMode.HTML,
                    reply_markup=main_menu(q.from_user.id)
                )
            except BadRequest:
                log.warning("Join welcome custom emoji markup rejected; using Unicode fallback.", exc_info=True)
                await q.message.reply_text(
                    plain_emoji_text(welcome_text),
                    reply_markup=main_menu(q.from_user.id)
                )
        else:
            await q.answer("❌ এখনো Channel Join পাওয়া যায়নি। Join করে আবার Verify করুন।", show_alert=True)
        return

    if data == "live:refresh":
        await q.answer("Stock আপডেট করা হচ্ছে...")
        await show_live_stock(q)
        return

    if data in ("adm:minnumber", "adm:minfile"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        kind = "number" if data.endswith("minnumber") else "file"
        key = "min_number_qty" if kind == "number" else "min_file_qty"
        current = setting(key, "1")
        context.user_data["minimum_kind"] = kind
        context.user_data["state"] = "set_minimum_qty"
        await q.message.reply_text(
            f"{'Get Number' if kind == 'number' else 'Get File'}-এর Minimum Quantity লিখুন। "
            f"বর্তমান Minimum: {current}টি। (১–৫০০)")
        await q.answer(); return

    if data.startswith("price:set:"):
        if not is_admin(q.from_user.id): await q.answer("Admin permission নেই।",show_alert=True); return
        _,_,kind,sid=data.split(":")
        context.user_data["price_kind"]=kind; context.user_data["price_service_id"]=int(sid); context.user_data["state"]="set_price_value"
        await q.message.reply_text(f"{'Get Number' if kind=='number' else 'Get File প্রতি Account'}-এর নতুন Price USD-তে লিখুন। যেমন 0.10")
        await q.answer(); return
    if data.startswith("filecountry:"):
        countries=context.user_data.get("file_countries",[])
        try: country=countries[int(data.split(":")[1])]
        except Exception: await q.answer("Country list expired। আবার Get File চাপুন।",show_alert=True); return
        with db() as c:
            services=c.execute("SELECT s.id,s.service_name,s.file_price_cents,COUNT(i.id) AS stock FROM services s LEFT JOIN inventory i ON i.service_id=s.id AND i.status='available' WHERE s.country=? AND s.active=1 GROUP BY s.id ORDER BY s.service_name",(country,)).fetchall()
        kb=[[InlineKeyboardButton(f"{r['service_name']} — {money(r['file_price_cents'])}/Account | Stock: {r['stock']}",callback_data=f"fileservice:{r['id']}")] for r in services]
        kb.append([InlineKeyboardButton("⬅️ Back",callback_data="file:countries")])
        msg = f"🌍 {country}\nনিচের Service নির্বাচন করুন:" if services else f"🌍 {country}\n❌ এই Country-তে কোনো Service Available নেই।"
        await q.edit_message_text(msg,reply_markup=InlineKeyboardMarkup(kb)); return
    if data.startswith("fileservice:"):
        try:
            sid=int(data.split(":",1)[1])
        except (ValueError, IndexError):
            await q.answer("ভুল Service নির্বাচন হয়েছে। আবার চেষ্টা করুন।",show_alert=True); return
        with db() as c:
            s=c.execute("SELECT s.country,s.service_name,s.file_price_cents,COUNT(i.id) AS stock FROM services s LEFT JOIN inventory i ON i.service_id=s.id AND i.status='available' WHERE s.id=? AND s.active=1 GROUP BY s.id",(sid,)).fetchone()
        if not s: await q.answer("Service পাওয়া যায়নি বা বন্ধ আছে।",show_alert=True); return
        if s['file_price_cents']<=0: await q.answer("এই Service-এর Price Admin সেট করেননি।",show_alert=True); return
        if s['stock'] <= 0: await q.answer("❌ এই Service-এ কোনো Account Available নেই।",show_alert=True); return
        minimum = max(1, int(setting("min_file_qty", "10") or 1))
        context.user_data['file_order_service_id']=sid; context.user_data['state']='file_quantity'
        await q.message.reply_text(
            f"📁 <b>Get File Order</b>\n\n🌍 Country: {html.escape(s['country'])}\n"
            f"⚙️ Service: {html.escape(s['service_name'])}\n💵 প্রতি Account: {money(s['file_price_cents'])}\n"
            f"📦 Available Stock: {s['stock']} পিস\n\n"
            f"কয়টি Account নিতে চান? Quantity লিখুন।\nMinimum: {minimum} পিস | Maximum: 500 পিস",
            parse_mode=ParseMode.HTML
        )
        await q.answer(); return
    if data == "file:countries":
        with db() as c: rows=c.execute("SELECT DISTINCT s.country FROM services s JOIN inventory i ON i.service_id=s.id WHERE s.active=1 AND i.status='available' ORDER BY s.country").fetchall()
        countries=[r['country'] for r in rows]; context.user_data['file_countries']=countries
        kb=[[InlineKeyboardButton(country,callback_data=f"filecountry:{i}")] for i,country in enumerate(countries)]
        if not kb:
            await q.edit_message_text("❌ বর্তমানে কোনো Country-তে File Account Stock Available নেই। পরে আবার চেষ্টা করুন।")
        else:
            await q.edit_message_text(f"📁 <b>Available Countries</b>\nMinimum Quantity: {setting('min_file_qty','10')} পিস\n\nCountry নির্বাচন করুন:",parse_mode=ParseMode.HTML,reply_markup=InlineKeyboardMarkup(kb))
        return
    if data.startswith("country:"):
        try: idx = int(data.split(":")[1]); country = context.user_data["countries"][idx]
        except Exception:
            await q.edit_message_text("Country list expired. আবার Gate Number চাপুন।"); return
        await country_selected(q, context, country)
        return
    elif data == "gate:countries":
        # Rebuild list from database.
        with db() as c: rows = c.execute("SELECT DISTINCT country FROM services WHERE active=1 ORDER BY country").fetchall()
        context.user_data["countries"] = [r["country"] for r in rows]
        kb = [[InlineKeyboardButton(r["country"], callback_data=f"country:{i}")]
              for i,r in enumerate(rows)]
        await q.edit_message_text("🌍 Select Country:", reply_markup=InlineKeyboardMarkup(kb))
        return
    elif data.startswith("service:"):
        sid = int(data.split(":")[1])
        # buy_service নিজেই callback answer করে; আগে answer করলে alert আর দেখাবে না।
        await buy_service(q, context, sid)
        return
    elif data.startswith("order:change:"):
        await change_order_number(q, context, int(data.split(":")[2]))
        return
    elif data.startswith("order:back:"):
        sid = int(data.split(":")[2])
        with db() as c: row = c.execute("SELECT country FROM services WHERE id=?", (sid,)).fetchone()
        if row: await country_selected(q, context, row["country"])
        return
    elif data.startswith("deposit:method:"):
        await deposit_method(q, context, data.split(":")[2])
        return
    elif data.startswith("deposit:zverify:"):
        await zinipay_verify_deposit(q, context, int(data.rsplit(":", 1)[1]))
        return
    elif data.startswith("dep:"):
        _, action, dep_id = data.split(":")
        await review_deposit(q, context, int(dep_id), action)
        return
    elif data == "adm:customize":
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        await q.edit_message_text(
            "🎨 <b>Customize Main Menu Emoji</b>\nযে বাটনের Emoji পরিবর্তন করতে চান সেটি নির্বাচন করুন:",
            parse_mode=ParseMode.HTML, reply_markup=customize_button_menu())
        return
    if data.startswith("custbtn:select:"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        key = data.split(":", 2)[2]
        if key not in CUSTOMIZABLE_BUTTONS:
            await q.answer("বাটন পাওয়া যায়নি।", show_alert=True); return
        context.user_data["state"] = "custom_button_emoji"
        context.user_data["custom_button_key"] = key
        await q.answer()
        await q.message.reply_text(
            f"🎨 <b>{CUSTOMIZABLE_BUTTONS[key][0]}</b> বাটনের জন্য Emoji পাঠান।\n\n"
            "সরাসরি Emoji অথবা Premium Emoji ID পাঠাতে পারবেন।\n"
            "ডিফল্ট Emoji-তে ফিরাতে <code>CLEAR</code> লিখুন।",
            parse_mode=ParseMode.HTML)
        return

    elif data.startswith("adm:"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        reset_user_flow(context)
        action = data.split(":")[1]
        if action == "home": await admin_home(q)
        elif action == "admins":
            await q.edit_message_text("👤 Admin ID Management", reply_markup=admin_ids_menu())
        elif action == "live":
            await show_live_stock(q)
        elif action == "channels":
            await q.edit_message_text("📢 Channel Configuration", reply_markup=channel_menu())
        elif action == "payments":
            await q.edit_message_text("💳 Payment Settings", reply_markup=payments_menu())
        elif action == "autopay":
            menu_text, menu_markup = auto_pay_menu()
            await q.edit_message_text(menu_text, parse_mode=ParseMode.HTML, reply_markup=menu_markup)
        elif action == "autopaykey":
            context.user_data["state"] = "zinipay_api_key"
            await q.answer()
            await q.message.reply_text("ZiniPay API Key পাঠান। এটি Database-এ সংরক্ষিত থাকবে; কোডে বসাতে হবে না।")
        elif action == "autopayurl":
            context.user_data["state"] = "zinipay_public_url"
            await q.answer()
            await q.message.reply_text("Website-এর HTTPS Public URL পাঠান। উদাহরণ: https://your-app.up.railway.app\nশেষে /zinipay/webhook যোগ করবেন না; Bot নিজে যোগ করবে।")
        elif action == "autopayclear":
            set_setting("zinipay_api_key", "")
            await q.answer("ZiniPay API Key removed.", show_alert=True)
            menu_text, menu_markup = auto_pay_menu()
            await q.edit_message_text(menu_text, parse_mode=ParseMode.HTML, reply_markup=menu_markup)
        elif action == "addadmin":
            if not is_owner(q.from_user.id):
                await q.answer("শুধু Bot Owner Admin যোগ করতে পারবেন।", show_alert=True); return
            context.user_data["state"]="add_admin_id"
            await q.message.reply_text("যে Telegram Numeric Admin ID যোগ করবেন সেটি পাঠান।")
        elif action == "removeadmin":
            if not is_owner(q.from_user.id):
                await q.answer("শুধু Bot Owner Admin Remove করতে পারবেন।", show_alert=True); return
            context.user_data["state"]="remove_admin_id"
            await q.message.reply_text("যে Admin ID Remove করবেন সেটি পাঠান।")
        elif action in ("joinadd","depchadd"):
            context.user_data["state"] = "join_channel_add" if action=="joinadd" else "deposit_channel_add"
            await q.message.reply_text("Channel link, @channelusername অথবা numeric Chat ID পাঠান।\n"
                                       "Channel-এ Bot-কে Admin করতে হবে।")
        elif action in ("joinremove","depchremove"):
            context.user_data["state"] = "join_channel_remove" if action=="joinremove" else "deposit_channel_remove"
            await q.message.reply_text("যে Channel Remove করবেন তার @username / Chat ID অথবা তালিকার ID পাঠান।")
        elif action == "addbal":
            context.user_data["state"]="add_balance"
            await q.message.reply_text("Format: USER_ID AMOUNT_USD\nযেমন: 123456789 5.00")
        elif action == "subbal":
            context.user_data["state"]="sub_balance"
            await q.message.reply_text("Format: USER_ID AMOUNT_USD\nযেমন: 123456789 2.00")
        elif action == "addfile":
            context.user_data["state"]="file_country"
            await q.message.reply_text("আপনার Country Name লিখুন।")
        elif action == "numberprice":
            await show_price_services(q,"number")
        elif action == "fileprice":
            await show_price_services(q,"file")
        elif action == "addservice":
            context.user_data["state"]="new_country"
            await q.message.reply_text("Country Name পাঠান।")
        elif action == "services":
            await show_admin_services(q, page=0)
        elif action == "users":
            with db() as c:
                rows = c.execute("SELECT user_id,username,balance_cents FROM users ORDER BY created_at DESC LIMIT 30").fetchall()
            msg = "👥 <b>Recent Users</b>\n" + ("\n".join(
                f"{r['user_id']} @{r['username'] or 'not_set'} — {money(r['balance_cents'])}"
                for r in rows) if rows else "No users")
            await q.edit_message_text(msg, parse_mode=ParseMode.HTML,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data="adm:home")]]))
        elif action == "deposits":
            with db() as c:
                rows = c.execute("SELECT id,user_id,amount_usd_cents,status FROM deposits ORDER BY id DESC LIMIT 20").fetchall()
            msg = "📜 <b>Recent Deposits</b>\n" + ("\n".join(
                f"#{r['id']} User {r['user_id']} — {money(r['amount_usd_cents'])} — {r['status']}"
                for r in rows) if rows else "No deposits")
            await q.edit_message_text(msg, parse_mode=ParseMode.HTML,
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data="adm:home")]]))
        elif action == "support":
            context.user_data["state"] = "support_contact"
            await q.message.reply_text(
                "Support Admin-এর Numeric Telegram ID এবং @Username এক লাইনে পাঠান।\n\n"
                "উদাহরণ:\n<code>123456789 @your_support</code>",
                parse_mode=ParseMode.HTML
            )
        elif action == "broadcast":
            context.user_data["state"]="broadcast"
            await q.message.reply_text("সব User-কে যে Message পাঠাতে চান সেটি লিখুন।")
    elif data.startswith("pay:"):
        if not is_admin(q.from_user.id):
            await q.answer("Admin permission নেই।", show_alert=True); return
        reset_user_flow(context)
        parts = data.split(":")
        action = parts[1]
        key = parts[2] if len(parts) > 2 else ""
        if action == "toggle":
            new = "0" if setting(f"{key}_enabled","0")=="1" else "1"
            set_setting(f"{key}_enabled", new)
            await q.edit_message_reply_markup(reply_markup=payments_menu())
        elif action == "details":
            context.user_data["state"]="payment_details"
            context.user_data["payment_method"]=key
            await q.message.reply_text(f"{METHOD_LABELS[key]}-এর Number / UID / Wallet Address পাঠান।")
        elif action == "rate":
            context.user_data["state"]="exchange_rate"
            await q.message.reply_text("1 USD কত BDT হবে লিখুন। যেমন: 120")
    else:
        await q.answer("Unknown action.", show_alert=True)


async def require_join_callback(q, context):
    ok, link = await check_joined(q.from_user.id, context)
    if ok:
        return True
    await q.answer("আগে Join Channel-এ যোগ দিন।", show_alert=True)
    try:
        await q.message.reply_text(f"🔒 আগে Channel Join করুন: {link}")
    except Exception:
        pass
    return False


# ----------------------------- MESSAGE ROUTER -----------------------------

async def text_router(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    uid = update.effective_user.id

    # Recover the TXID step if the conversation state was lost, while the
    # current deposit details are still present in user_data.
    if (context.user_data.get("state") != "deposit_txid"
            and context.user_data.get("deposit_method")
            and context.user_data.get("deposit_amount_minor") is not None
            and context.user_data.get("deposit_currency")
            and context.user_data.get("deposit_usd_cents") is not None
            and not context.user_data.get("deposit_txid")):
        context.user_data["state"] = "deposit_txid"

    # Handle deposit input states before menu matching so a TXID is never
    # mistaken for an unrelated menu message.
    state = context.user_data.get("state")
    if state == "deposit_amount":
        await deposit_amount_received(update, context, text)
        return
    if state == "deposit_txid":
        await deposit_txid_received(update, context, text)
        return
    if state == "deposit_screenshot":
        await update.message.reply_text("📸 অনুগ্রহ করে Payment Screenshot-টি Photo হিসেবে পাঠান।")
        return

    # Menu selections cancel unfinished flows before running the selected action.
    menu_actions = {
        "💰 Balance", "🔢 Gate Number", "📲Gate Number", "📲 Gate Number",
        "📁 Get File", "➕ Deposit", "📱 Number History", "📜 Deposit History", "⚙️ Bot Admin",
        "📞 Support", "Gate Number", "Get File", "Balance", "Deposit",
        "Deposit History", "Number History", "Support", "Bot Admin",
        "🎯 Gate Number", "💵 Balance", "💳 Deposit", "🎧 Support",
        "👩‍💻 Support", " 👩‍💻 Support",
        "Gate Number", "Get File", "Deposit", "Deposit History", "Support", "Balance",
    }
    # Custom Unicode emoji may be different from the default aliases. Match
    # the stable button label at the end so every customized menu button works.
    for _key, (_label, _emoji, _default_id) in CUSTOMIZABLE_BUTTONS.items():
        if text == _label or text.endswith(" " + _label):
            text = _label
            break

    if text in menu_actions:
        reset_user_flow(context)
        if text in ("💰 Balance", "Balance", "💵 Balance"):
            await balance(update, context)
        elif text in ("🔢 Gate Number", "📲Gate Number", "📲 Gate Number",
                      "Gate Number", "🎯 Gate Number"):
            await show_countries(update, context)
        elif text in ("📁 Get File", "Get File"):
            with db() as c: rows=c.execute("SELECT DISTINCT s.country FROM services s JOIN inventory i ON i.service_id=s.id WHERE s.active=1 AND i.status='available' ORDER BY s.country").fetchall()
            countries=[r['country'] for r in rows]; context.user_data['file_countries']=countries
            kb=[[InlineKeyboardButton(country,callback_data=f"filecountry:{i}")] for i,country in enumerate(countries)]
            if kb:
                await update.message.reply_text(
                    f"📁 <b>Available Countries</b>\nMinimum File Quantity: {setting('min_file_qty','10')} পিস\n\nCountry নির্বাচন করুন:",
                    parse_mode=ParseMode.HTML, reply_markup=InlineKeyboardMarkup(kb))
            else:
                await update.message.reply_text("❌ বর্তমানে কোনো Country-তে File Account Stock Available নেই। পরে আবার চেষ্টা করুন।")
        elif text in ("➕ Deposit", "Deposit", "💳 Deposit"):
            await deposit_start(update, context)
        elif text in ("📱 Number History", "Number History"):
            await show_number_history(update, context)
        elif text in ("📜 Deposit History", "Deposit History"):
            await deposit_history(update, context)
        elif text in ("📞 Support", "Support", "🎧 Support", "👩‍💻 Support", " 👩‍💻 Support"):
            support_id = setting("support_id", "")
            support_username = setting("support_username", "")
            support = setting("support_link", "")
            if support_id and support_username:
                await update.message.reply_text(
                    f"📞 <b>Support Admin</b>\n\n"
                    f"🆔 Telegram ID: <code>{html.escape(support_id)}</code>\n"
                    f"👤 Username: {html.escape(support_username)}\n\n"
                    "যোগাযোগ করতে নিচের বাটনে চাপ দিন:",
                    parse_mode=ParseMode.HTML,
                    reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Contact Support", url=support)]])
                )
            elif support:
                await update.message.reply_text(
                    "📞 Support-এর সাথে যোগাযোগ করতে নিচের বাটনে চাপ দিন:",
                    reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Contact Support", url=support)]])
                )
            else:
                await update.message.reply_text("দুঃখিত, Support Admin এখনো সেট করা হয়নি।")
        elif text in ("⚙️ Bot Admin", "Bot Admin"):
            if is_admin(uid):
                await update.message.reply_text("⚙️ Admin Control Panel", reply_markup=admin_menu())
            else:
                await update.message.reply_text("Admin permission নেই।")
        return

    state = context.user_data.get("state")
    if state == "number_quantity":
        minimum = int(setting("min_number_qty", "1") or 1)
        if not text.isdigit() or not (minimum <= int(text) <= 500):
            await update.message.reply_text(f"সর্বনিম্ন {minimum}টি এবং সর্বোচ্চ ৫০০টি Quantity লিখুন।"); return
        sid = context.user_data.get("number_order_service_id")
        context.user_data.pop("state", None)
        class _NQ:
            from_user = update.effective_user
            message = update.message
            async def answer(self, *args, **kwargs): pass
            async def edit_message_text(self, *args, **kwargs): pass
        await bulk_buy_number(_NQ(), context, sid, int(text)); return
    if state == "file_quantity":
        minimum = max(1, int(setting("min_file_qty", "10") or 1))
        raw = text.strip()
        if not raw.isdigit():
            await update.message.reply_text(f"❌ সঠিক Quantity লিখুন। Minimum {minimum} পিস এবং Maximum 500 পিস।\nউদাহরণ: {minimum}")
            return
        quantity = int(raw)
        if quantity < minimum:
            await update.message.reply_text(f"❌ Minimum {minimum} পিস নিতে হবে। আপনি লিখেছেন {quantity} পিস। আবার Quantity লিখুন।")
            return
        if quantity > 500:
            await update.message.reply_text("❌ একবারে সর্বোচ্চ ৫০০ পিস নিতে পারবেন। আবার Quantity লিখুন।")
            return
        sid=context.user_data.get("file_order_service_id")
        if not sid:
            context.user_data.pop("state",None)
            await update.message.reply_text("❌ আপনার Service নির্বাচন পাওয়া যায়নি। অনুগ্রহ করে আবার Get File চাপুন।")
            return
        class _Q:
            from_user=update.effective_user
            message=update.message
            async def answer(self,*args,**kwargs): pass
            async def edit_message_text(self,*args,**kwargs): pass
        success = await bulk_buy_file(_Q(),context,sid,quantity)
        if success:
            context.user_data.pop("state",None)
            context.user_data.pop("file_order_service_id",None)
        return
    if state and await handle_admin_text(update, context, text):
        return

    await update.message.reply_text(
        "মেনু থেকে একটি বাটন নির্বাচন করুন।", reply_markup=main_menu(uid)
    )


async def document_router(update, context):
    if context.user_data.get("state") != "file_document" or not is_admin(update.effective_user.id):
        await update.message.reply_text("এখন TXT ফাইল চাওয়া হয়নি।"); return
    doc=update.message.document
    if not doc:
        await update.message.reply_text("একটি Text ফাইল Document হিসেবে পাঠান।"); return
    if doc.file_size and doc.file_size > 8*1024*1024:
        await update.message.reply_text("Text ফাইল ৮ MB-এর কম হতে হবে।"); return
    tg=await context.bot.get_file(doc.file_id)
    raw=await tg.download_as_bytearray()
    content = None
    for encoding in ('utf-8-sig', 'utf-16', 'cp1252'):
        try:
            content=bytes(raw).decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    if content is None:
        await update.message.reply_text("ফাইলটি Text হিসেবে পড়া যাচ্ছে না। TXT/CSV/Text ফাইল পাঠান।"); return
    try: pairs=parse_inventory(content)
    except ValueError as e:
        await update.message.reply_text(f"ফাইলের Format ঠিক নেই: {e}"); return
    country=context.user_data['file_upload_country']; service_name=context.user_data['file_upload_service']
    c=db()
    try:
        c.execute("BEGIN IMMEDIATE")
        row=c.execute("SELECT id FROM services WHERE country=? AND service_name=? AND active=1",(country,service_name)).fetchone()
        if row: sid=row['id']
        else:
            cur=c.execute("INSERT INTO services(country,service_name,price_cents,file_price_cents,created_at) VALUES(?,?,0,0,?)",(country,service_name,now())); sid=cur.lastrowid
        existing={r['item_number'].casefold() for r in c.execute("SELECT item_number FROM inventory")}
        duplicates=[n for n,_ in pairs if n.casefold() in existing]
        if duplicates:
            c.rollback(); await update.message.reply_text("এই Number/Account আগে থেকেই Stock-এ আছে: "+", ".join(duplicates[:8])); return
        batch_cur=c.execute("INSERT INTO file_batches(service_id,file_name,account_count,created_at) VALUES(?,?,?,?)",(sid,doc.file_name or "uploaded.txt",len(pairs),now()))
        batch_id=batch_cur.lastrowid
        c.executemany("INSERT INTO inventory(service_id,item_number,item_details,status,created_at,batch_id) VALUES(?,?,?,'available',?,?)",[(sid,n,d,now(),batch_id) for n,d in pairs])
        c.commit()
    except Exception:
        c.rollback(); log.exception("Add File stock error"); await update.message.reply_text("Stock যোগ করা যায়নি।"); return
    finally: c.close()
    context.user_data.clear()
    await update.message.reply_text(f"✅ File Stock Added\nCountry: {country}\nService: {service_name}\nAccount Added: {len(pairs)}\n\nএখন Admin Panel → File Price থেকে প্রতি Account-এর দাম সেট করুন।",reply_markup=main_menu(update.effective_user.id))

async def photo_router(update, context):
    if context.user_data.get("state") == "deposit_screenshot":
        await deposit_screenshot_received(update, context)
    else:
        await update.message.reply_text("এই মুহূর্তে Screenshot চাওয়া হয়নি।")


async def cancel_command(update, context):
    context.user_data.clear()
    await update.message.reply_text("বর্তমান কাজ বাতিল করা হয়েছে।", reply_markup=main_menu(update.effective_user.id))


async def error_handler(update, context):
    log.exception("Unhandled error", exc_info=context.error)


def main():
    # Prevent duplicate polling processes that share this deployment filesystem.
    # This complements (but cannot replace) stopping duplicate instances on other hosts.
    try:
        import fcntl
    except ImportError:
        fcntl = None

    if not BOT_TOKEN or BOT_TOKEN == "PASTE_YOUR_BOT_TOKEN_HERE":
        raise SystemExit("ERROR: প্রথমে ফাইলের একদম উপরের BOT CONFIG অংশে Bot Token বসান।")

    polling_lock = None
    if fcntl is not None:
        lock_path = BASE_DIR / ".telegram_polling.lock"
        polling_lock = open(lock_path, "w")
        try:
            fcntl.flock(polling_lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit(
                "ERROR: Another polling process is already running on this shared filesystem. "
                "Stop the duplicate worker/instance and keep only one bot process."
            )
    if not OWNER_ID or OWNER_ID <= 0:
        raise SystemExit("ERROR: ফাইলের একদম উপরের BOT CONFIG অংশে numeric OWNER_ID বসান।")
    backup_database()
    init_db()
    persistence = PicklePersistence(
        filepath=str(BASE_DIR / "bot_state.pickle"),
        update_interval=5,
    )
    app = Application.builder().token(BOT_TOKEN).persistence(persistence).build()
    # Telegram's top-left Menu button will list /start as a one-tap shortcut.
    async def configure_bot_menu(application):
        _start_zinipay_webhook_server()
        await application.bot.set_my_commands([
            BotCommand("start", "Start / Main Menu"),
        ])
        # Explicitly show Telegram's native commands list from the corner Menu button.
        await application.bot.set_chat_menu_button(menu_button=MenuButtonCommands())
    app.post_init = configure_bot_menu
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("cancel", cancel_command))
    app.add_handler(CallbackQueryHandler(callback_router))
    app.add_handler(MessageHandler(filters.Document.ALL, document_router))
    app.add_handler(MessageHandler(filters.PHOTO, photo_router))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_router))
    app.add_error_handler(error_handler)
    log.info("Bot startup complete; starting the single polling worker.")
    try:
        app.run_polling(allowed_updates=Update.ALL_TYPES, drop_pending_updates=False)
    except Exception as exc:
        # Give a clear deployment hint for Telegram's 409 getUpdates conflict.
        from telegram.error import Conflict
        if isinstance(exc, Conflict):
            log.critical(
                "Telegram 409 Conflict: another process/host is polling this bot token. "
                "Stop every other instance/worker and run exactly one polling process."
            )
            raise SystemExit(2) from exc
        raise


if __name__ == "__main__":
    main()
