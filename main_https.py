
from flask import Flask, request, jsonify, make_response
from datetime import datetime
import ssl
from curl_cffi import requests
import re
import json
from datetime import datetime, timezone

app = Flask(__name__)

user_id = "u0xgYJ6keNf4JQKS8HtxwxUv9AT2"

MAPPING = {
    "Locket": ["Gold"],
}

EXCLUDED_RESP_HEADERS = {
    "content-encoding",
    "content-length",
    "transfer-encoding",
    "connection",
}


def build_mock_response(
    user_agent: str | None = None,
    app_user_id: str | None = None,
) -> dict:
    now = datetime.now(timezone.utc)
    now_iso = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    now_ms = int(now.timestamp() * 1000)

    purchase_date = "2026-12-15T16:41:04Z"
    expires_date = "2026-12-18T16:41:04Z"
    product_id = "locket_1600_1y"

    entitlement_entry = {
        "expires_date": expires_date,
        "grace_period_expires_date": None,
        "ownership_type": "PURCHASED",
        "product_identifier": product_id,
        "purchase_date": purchase_date,
    }

    entitlement_keys = [
        "Gold",
        "Pro",
        "all",
        "forever",
        "gold",
        "locket_gold",
        "locket_gold_annual",
        "plus",
        "premium",
        "pro",
        "vip",
    ]
    entitlements = {key: dict(entitlement_entry) for key in entitlement_keys}

    subscriber_attributes = {
        "badge": {"updated_at_ms": now_ms, "value": "locket_gold"},
        "badge_enabled": {"updated_at_ms": now_ms, "value": "true"},
        "gold_badge": {"updated_at_ms": now_ms, "value": "true"},
        "gold_badge_enabled": {"updated_at_ms": now_ms, "value": "true"},
        "locket_gold_since": {"updated_at_ms": now_ms, "value": purchase_date},
        "user_badge": {"updated_at_ms": now_ms, "value": "locket_gold"},
    }

    subscription_entry = {
        "auto_resume_date": None,
        "billing_issues_detected_at": None,
        "display_name": "locket_gold_annual",
        "expires_date": expires_date,
        "grace_period_expires_date": None,
        "is_sandbox": False,
        "management_url": "https://apps.apple.com/account/subscriptions",
        "original_purchase_date": purchase_date,
        "ownership_type": "PURCHASED",
        "period_type": "normal",
        "product_plan_identifier": None,
        "purchase_date": purchase_date,
        "refunded_at": None,
        "store": "app_store",
        "unsubscribe_detected_at": None,
    }

    subscription_keys = [
        "locket_1600_1y",
        "locket_199_1m",
        "locket_199_1m_only",
        "locket_3600_1y",
        "locket_399_1m",
        "locket_399_1m_only",
        "locket_gold_annual",
    ]
    subscriptions = {key: dict(subscription_entry) for key in subscription_keys}

    return {
        "request_date": now_iso,
        "request_date_ms": now_ms,
        "subscriber": {
            "entitlements": entitlements,
            "first_seen": purchase_date,
            "last_seen": now_iso,
            "management_url": "https://apps.apple.com/account/subscriptions",
            "non_subscriptions": {},
            "original_app_user_id": "6ChnuwRcklQLJZLc3gDtOSv6TCo2",
            "original_application_version": "1.0",
            "original_purchase_date": purchase_date,
            "other_purchases": {},
            "subscriber_attributes": subscriber_attributes,
            "subscriptions": subscriptions,
        },
    }

@app.route("/<path:path>", methods=["GET", "POST", "PUT", "PATCH", "DELETE"])
def handle_all(path):
    print(request.url)
    if request.method == "GET" and request.url == ("https://api.revenuecat.com/v1/subscribers/" + user_id):
        result = build_mock_response()
        return make_response(jsonify(result), 200)
    if request.method == "GET" and request.url == "https://api.revenuecat.com/v1/product_entitlement_mapping":
        result = {
            "product_entitlement_mapping": {
                "21419447": {
                    "entitlements": [],
                    "product_identifier": "21419447"
                },
                "com.locket.Locket.FilterPack_10Photos_200": {
                    "entitlements": [],
                    "product_identifier": "com.locket.Locket.FilterPack_10Photos_200"
                },
                "com.locket.Locket.FilterPack_10Photos_400": {
                    "entitlements": [
                        "effect_pack_10"
                    ],
                    "product_identifier": "com.locket.Locket.FilterPack_10Photos_400"
                },
                "com.locket.Locket.FilterPack_20Photos_500": {
                    "entitlements": [
                        "effect_pack_20"
                    ],
                    "product_identifier": "com.locket.Locket.FilterPack_20Photos_500"
                },
                "com.locket.pro.yearly": {
                    "entitlements": [],
                    "product_identifier": "com.locket.pro.yearly"
                },
                "com.locket02.premium.yearly": {
                    "entitlements": [],
                    "product_identifier": "com.locket02.premium.yearly"
                },
                "locket_099_1m": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_099_1m"
                },
                "locket_099_1m_only": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_099_1m_only"
                },
                "locket_1000_1y_only": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_1000_1y_only"
                },
                "locket_1500_1y_only": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_1500_1y_only"
                },
                "locket_1599_1Y": {
                    "entitlements": [],
                    "product_identifier": "locket_1599_1Y"
                },
                "locket_1599_1y": {
                    "entitlements": [],
                    "product_identifier": "locket_1599_1y"
                },
                "locket_1600_1m": {
                    "entitlements": [],
                    "product_identifier": "locket_1600_1m"
                },
                "locket_1600_1y": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_1600_1y"
                },
                "locket_1999_1y": {
                    "entitlements": [],
                    "product_identifier": "locket_1999_1y"
                },
                "locket_199_12m": {
                    "entitlements": [],
                    "product_identifier": "locket_199_12m"
                },
                "locket_199_1m": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_199_1m"
                },
                "locket_199_1m_only": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_199_1m_only"
                },
                "locket_199_1y": {
                    "entitlements": [],
                    "product_identifier": "locket_199_1y"
                },
                "locket_199_3m": {
                    "entitlements": [],
                    "product_identifier": "locket_199_3m"
                },
                "locket_199_6m": {
                    "entitlements": [],
                    "product_identifier": "locket_199_6m"
                },
                "locket_1m_only": {
                    "entitlements": [],
                    "product_identifier": "locket_1m_only"
                },
                "locket_2000_1y_only": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_2000_1y_only"
                },
                "locket_2000_yearly": {
                    "entitlements": [],
                    "product_identifier": "locket_2000_yearly"
                },
                "locket_2099_1m_only": {
                    "entitlements": [],
                    "product_identifier": "locket_2099_1m_only"
                },
                "locket_2400_1y": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_2400_1y"
                },
                "locket_299_1m": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_299_1m"
                },
                "locket_299_1m_only": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_299_1m_only"
                },
                "locket_3600_1y": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_3600_1y"
                },
                "locket_3600_1y_yearly_trial": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_3600_1y_yearly_trial"
                },
                "locket_399_12m_only": {
                    "entitlements": [],
                    "product_identifier": "locket_399_12m_only"
                },
                "locket_399_1m": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_399_1m"
                },
                "locket_399_1m_only": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_399_1m_only"
                },
                "locket_399_1m_yearly_trial": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_399_1m_yearly_trial"
                },
                "locket_399_1y": {
                    "entitlements": [],
                    "product_identifier": "locket_399_1y"
                },
                "locket_4800_1y": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_4800_1y"
                },
                "locket_499_1m": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_499_1m"
                },
                "locket_499_1m_only": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_499_1m_only"
                },
                "locket_599_1m": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_599_1m"
                },
                "locket_599_1m_only": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_599_1m_only"
                },
                "locket_6000_1y": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_6000_1y"
                },
                "locket_799_1m": {
                    "entitlements": [],
                    "product_identifier": "locket_799_1m"
                },
                "locket_800_1y": {
                    "entitlements": [
                        "Gold"
                    ],
                    "product_identifier": "locket_800_1y"
                },
                "locket_999_1y": {
                    "entitlements": [],
                    "product_identifier": "locket_999_1y"
                },
                "locket_gold_annually": {
                    "entitlements": [],
                    "product_identifier": "locket_gold_annually"
                },
                "locket_lifetime": {
                    "entitlements": [],
                    "product_identifier": "locket_lifetime"
                },
                "locket_yearly_3600": {
                    "entitlements": [],
                    "product_identifier": "locket_yearly_3600"
                },
                "rc_promo_Gold_custom": {
                    "entitlements": [],
                    "product_identifier": "rc_promo_Gold_custom"
                },
                "rc_promo_Gold_lifetime": {
                    "entitlements": [],
                    "product_identifier": "rc_promo_Gold_lifetime"
                }
            }
        }
        return make_response(jsonify(result), 200)

    if request.method == "POST" and request.url == "https://api.locketcamera.com/getFilters":
        response = {
            "result": {
                "filters": [
                "frame_daily_free_gold"
                ],
                "createdFilters": [
                {
                    "id": "frame_daily_free_gold",
                    "uid": "frame_daily_free_gold",
                    "name": "🎁 Nhận 1 ngày locketgold khi chia sẻ ở chế độ All (1 lần /ngày)",
                    "group": "Quà Tặng Hàng Ngày",
                    "category": "Quà Tặng Hàng Ngày",
                    "tintColor": "#EFB731",
                    "colors": [
                    "#EFB731",
                    "#996B10"
                    ],
                    "captureButtonColors": [
                    "#EFB731",
                    "#996B10"
                    ],
                    "textColor": "#29271D",
                    "style": "cutout",
                    "filterType": "cutout",
                    "type": "frame",
                    "overlay": True,
                    "overlayImageUrl": "https://manhlocket.click/assets/frames/frame_daily_free_gold.jpg",
                    "overlayImageURL": "https://manhlocket.click/assets/frames/frame_daily_free_gold.jpg",
                    "imageUrl": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                    "icon": {
                    "url": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                    "sfSymbol": "gift.fill"
                    },
                    "iconUrl": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                    "tryButtonEnabled": True,
                    "allowsTryFilter": True,
                    "requiresGold": False,
                    "isGold": False,
                    "unlocked": True,
                    "isUnlocked": True,
                    "free": True,
                    "description": "+1 Ngày Locket Gold Free mỗi ngày khi chia sẻ Tất cả bạn bè",
                    "subtitle": "+1 Ngày Locket Gold Free mỗi ngày khi chia sẻ Tất cả bạn bè"
                }
                ],
                "data": {
                "filters": [
                    "frame_daily_free_gold"
                ],
                "createdFilters": [
                    {
                    "id": "frame_daily_free_gold",
                    "uid": "frame_daily_free_gold",
                    "name": "🎁 Nhận 1 ngày locketgold khi chia sẻ ở chế độ All (1 lần /ngày)",
                    "group": "Quà Tặng Hàng Ngày",
                    "category": "Quà Tặng Hàng Ngày",
                    "tintColor": "#EFB731",
                    "colors": [
                        "#EFB731",
                        "#996B10"
                    ],
                    "captureButtonColors": [
                        "#EFB731",
                        "#996B10"
                    ],
                    "textColor": "#29271D",
                    "style": "cutout",
                    "filterType": "cutout",
                    "type": "frame",
                    "overlay": True,
                    "overlayImageUrl": "https://manhlocket.click/assets/frames/frame_daily_free_gold.jpg",
                    "overlayImageURL": "https://manhlocket.click/assets/frames/frame_daily_free_gold.jpg",
                    "imageUrl": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                    "icon": {
                        "url": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                        "sfSymbol": "gift.fill"
                    },
                    "iconUrl": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                    "tryButtonEnabled": True,
                    "allowsTryFilter": True,
                    "requiresGold": False,
                    "isGold": False,
                    "unlocked": True,
                    "isUnlocked": True,
                    "free": True,
                    "description": "+1 Ngày Locket Gold Free mỗi ngày khi chia sẻ Tất cả bạn bè",
                    "subtitle": "+1 Ngày Locket Gold Free mỗi ngày khi chia sẻ Tất cả bạn bè"
                    }
                ]
                },
                "friendFilters": [],
                "status": 200
            },
            "filters": [
                "frame_daily_free_gold"
            ],
            "createdFilters": [
                {
                "id": "frame_daily_free_gold",
                "uid": "frame_daily_free_gold",
                "name": "🎁 Nhận 1 ngày locketgold khi chia sẻ ở chế độ All (1 lần /ngày)",
                "group": "Quà Tặng Hàng Ngày",
                "category": "Quà Tặng Hàng Ngày",
                "tintColor": "#EFB731",
                "colors": [
                    "#EFB731",
                    "#996B10"
                ],
                "captureButtonColors": [
                    "#EFB731",
                    "#996B10"
                ],
                "textColor": "#29271D",
                "style": "cutout",
                "filterType": "cutout",
                "type": "frame",
                "overlay": True,
                "overlayImageUrl": "https://manhlocket.click/assets/frames/frame_daily_free_gold.jpg",
                "overlayImageURL": "https://manhlocket.click/assets/frames/frame_daily_free_gold.jpg",
                "imageUrl": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                "icon": {
                    "url": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                    "sfSymbol": "gift.fill"
                },
                "iconUrl": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                "tryButtonEnabled": True,
                "allowsTryFilter": True,
                "requiresGold": False,
                "isGold": False,
                "unlocked": True,
                "isUnlocked": True,
                "free": True,
                "description": "+1 Ngày Locket Gold Free mỗi ngày khi chia sẻ Tất cả bạn bè",
                "subtitle": "+1 Ngày Locket Gold Free mỗi ngày khi chia sẻ Tất cả bạn bè"
                }
            ],
            "data": {
                "filters": [
                "frame_daily_free_gold"
                ],
                "createdFilters": [
                {
                    "id": "frame_daily_free_gold",
                    "uid": "frame_daily_free_gold",
                    "name": "🎁 Nhận 1 ngày locketgold khi chia sẻ ở chế độ All (1 lần /ngày)",
                    "group": "Quà Tặng Hàng Ngày",
                    "category": "Quà Tặng Hàng Ngày",
                    "tintColor": "#EFB731",
                    "colors": [
                    "#EFB731",
                    "#996B10"
                    ],
                    "captureButtonColors": [
                    "#EFB731",
                    "#996B10"
                    ],
                    "textColor": "#29271D",
                    "style": "cutout",
                    "filterType": "cutout",
                    "type": "frame",
                    "overlay": True,
                    "overlayImageUrl": "https://manhlocket.click/assets/frames/frame_daily_free_gold.jpg",
                    "overlayImageURL": "https://manhlocket.click/assets/frames/frame_daily_free_gold.jpg",
                    "imageUrl": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                    "icon": {
                    "url": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                    "sfSymbol": "gift.fill"
                    },
                    "iconUrl": "https://manhlocket.click/assets/frames/icon_frame_daily_free_gold.png?v=20261209opt6",
                    "tryButtonEnabled": True,
                    "allowsTryFilter": True,
                    "requiresGold": False,
                    "isGold": False,
                    "unlocked": True,
                    "isUnlocked": True,
                    "free": True,
                    "description": "+1 Ngày Locket Gold Free mỗi ngày khi chia sẻ Tất cả bạn bè",
                    "subtitle": "+1 Ngày Locket Gold Free mỗi ngày khi chia sẻ Tất cả bạn bè"
                }
                ]
            },
            "friendFilters": [],
            "status": 200
            }
        return response, 200


    if request.method == "POST" and request.url.startswith("https://firebaseremoteconfig.googleapis.com/v1/projects/locket"):
        with open("firebase_response.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        return jsonify(data), 200
    # if request.method == "POST" and request.url.startswith("https://firebaseremoteconfigrealtime.googleapis.com/v1/projects"):
    #     with open("firebase_response.json", "r", encoding="utf-8") as f:
    #         data = json.load(f)

    #     return jsonify(data), 200

    # if request.method == "POST" and request.url == "https://api.locketcamera.com/generateFilteredImage":
        

    req_headers = {
        k: v for k, v in request.headers if k.lower() not in {"host", "content-length"}
    }


    if request.method == "POST" and request.url == "https://api.locketcamera.com/generateFilteredImage":
        req_headers["Authorization"] = "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJuYW1lIjoiRHVjIE5ndXllbiIsInJldmVudWVDYXRFbnRpdGxlbWVudHMiOltdLCJpc3MiOiJodHRwczovL3NlY3VyZXRva2VuLmdvb2dsZS5jb20vbG9ja2V0LTQyNTJhIiwiYXVkIjoibG9ja2V0LTQyNTJhIiwiYXV0aF90aW1lIjoxNzk3MzUyODQyLCJ1c2VyX2lkIjoiNDIzMjQyNDIzNDIiLCJzdWIiOiI0MjM0MjM0MjMiLCJpYXQiOjE3OTczNjMzMzEsImV4cCI6MTc5NzM2NjkzMSwiZW1haWwiOiJ0cmU0NDQwNkBnbWFpbC5jb20iLCJlbWFpbF92ZXJpZmllZCI6ZmFsc2UsInBob25lX251bWJlciI6IisxMjYwMzM4Njc4MyIsImZpcmViYXNlIjp7ImlkZW50aXRpZXMiOnsiZW1haWwiOlsidHJlNDQ0MDZAZ21haWwuY29tIl0sInBob25lIjpbIisxMjYwMzM4Njc4MyJdfSwic2lnbl9pbl9wcm92aWRlciI6ImN1c3RvbSJ9fQ.IQ-nrhZZ1uRZLI4eNbWdbUkkcmIlp0E-oMCkymAhNlE"
        with requests.Session() as client:
            r = client.request(
                method=request.method,
                url="https://manhlocket.click/generateFilteredImage",
                params=request.args,
                headers=req_headers,
                data=request.get_data(),
                allow_redirects=False,
                timeout=0,
                http_version="v2"
            )

        headers = [
            (k, v)
            for k, v in r.headers.items()
            if k.lower() not in EXCLUDED_RESP_HEADERS
        ]
        return r.content, r.status_code, headers
        
    with requests.Session() as client:
        r = client.request(
            method=request.method,
            url=request.url,
            params=request.args,
            headers=req_headers,
            data=request.get_data(),
            allow_redirects=False,
            timeout=0,
            http_version="v2"
        )

    headers = [
        (k, v)
        for k, v in r.headers.items()
        if k.lower() not in EXCLUDED_RESP_HEADERS
    ]

    return r.content, r.status_code, headers
if __name__ == "__main__":
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain("server.pem", "server.key")

    print("Flask HTTPS server: https://0.0.0.0:443")
    app.run(
        host="0.0.0.0",
        port=443,
        ssl_context=context,
        threaded=True,
        debug=False
    )
