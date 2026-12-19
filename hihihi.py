
from flask import Flask, request, jsonify, make_response
from datetime import datetime
import ssl
import re
import json
import time
from datetime import datetime, timezone
import requests
from curl_cffi import requests as curl_requests

app = Flask(__name__)

# user_id = "u0xgYJ6keNf4JQKS8HtxwxUv9AT2"

MAPPING = {
    "Locket": ["Gold"],
}

EXCLUDED_RESP_HEADERS = {
    "content-encoding",
    "content-length",
    "transfer-encoding",
    "connection",
}

FIREBASE_RESPONSE = { 'entries': { 'activity_bar_enabled': 'true',
               'add_friends_button_style': '1',
               'amplitude_session_tracking': 'false',
               'android_add_widget_button_on_home': 'true',
               'android_appcheck_enabled': 'true',
               'android_conversations_enabled': 'true',
               'android_enable_new_history_provider': 'true',
               'android_enable_widget_pinning': 'true',
               'android_flag_10': '0',
               'android_flag_2': '0',
               'android_flag_3': '0',
               'android_flag_4': '0',
               'android_flag_5': '0',
               'android_flag_6': '0',
               'android_flag_7': '0',
               'android_flag_8': '0',
               'android_flag_9': '0',
               'android_foreground_service_enabled': 'true',
               'android_friends_cache_optimization': 'true',
               'android_friends_cache_threshold_ms': '7200000',
               'android_gallery_initial_num': '10',
               'android_gallery_window_size': '5',
               'android_get_latest_moment_v2': 'true',
               'android_gold_subscription_override': 'true',
               'android_history_friend_card_enabled': 'true',
               'android_history_manager_read_moments_db': 'true',
               'android_history_manager_read_only_changes': 'true',
               'android_history_manager_v2_threshold': '1000',
               'android_mark_moment_as_viewed': 'true',
               'android_missed_moments_enabled': 'true',
               'android_overlay_items_enabled': '["standard", "time", "static_content"]',
               'android_readops_amplitude_logging': 'false',
               'android_report_problem_suggestions': '[{"uid":"widget_not_updating","title":{"en":"My '
                                                     "Locket widget isn't "
                                                     'updating"},"help_center_url":"https://help.locket.com/en/articles/5859739-my-locket-widget-isn-t-updating"},{"uid":"issues_adding_friends","title":{"en":"Issues '
                                                     'adding '
                                                     'friends"},"help_center_url":"https://help.locket.com/en/articles/5859741-issues-adding-friends"},{"uid":"widget_not_appearing","title":{"en":"Can\'t '
                                                     'add the '
                                                     'widget"},"help_center_url":"https://help.locket.com/en/articles/5859709-locket-doesn-t-appear-when-i-try-to-add-the-widget"},{"uid":"camera_not_working","title":{"en":"My '
                                                     "camera isn't "
                                                     'working"},"help_center_url":"https://help.locket.com/en/articles/7914993-my-camera-is-not-working-and-i-can-t-take-pictures"},{"uid":"photos_missing","title":{"en":"Where '
                                                     'did my photos '
                                                     'go?"},"help_center_url":"https://help.locket.com/en/articles/7915000-where-did-my-photos-go"},{"uid":"see_more","title":{"en":"See '
                                                     'more..."},"help_center_url":"https://help.locket.com/"}]',
               'android_rollcall_banner_config': '{"display_mode":"off","recurring_schedule":null,"profile_always":false}',
               'android_stop_uploading_main_image': 'true',
               'android_subscribe_gold_button_enabled': 'false',
               'android_upload_main_image_quality': '0.7',
               'android_upload_main_image_size': '1440',
               'android_upload_thumbnail_image_quality': '0.7',
               'android_upload_thumbnail_image_size': '1020',
               'android_use_fetchuser': 'true',
               'android_use_functions_v2': 'true',
               'android_use_moments_from_snapshot': 'true',
               'android_use_thumbnails_in_timeline': 'true',
               'android_widget_frame_event_enabled': 'true',
               'app_check_enabled': 'true',
               'appsflyer_sharing_filter_partners': '[]',
               'auth_config': '{"auth_button_config":"bifurcated","show_apple_sign_in_backwards_compatibility":false,"create_account_auth_type_config":"email","sign_in_auth_type_config":"email_primary_phone_secondary","prompt_for_email_after_phone_sign_in":true,"allow_skip_email_after_phone_sign_in":false,"unlink_phone_number_setting":false,"use_password_for_phone_auth":true,"prompt_email_existing_user_interval":10,"allow_skip_email_existing_user":false,"send_email_verif_sign_up":true,"send_email_verif_existing_user":true,"prompt_username_sign_up":true,"prompt_username_sign_in":true,"username_section_on_profile":true,"username_search":true,"username_discoverability_setting":true,"prompt_username_existing_user_interval":604800}',
               'beta_features_enabled': 'true',
               'birthday_feature_config': '{"profile_menu":true,"prompt_interval":1209600,"show_frame":true}',
               'calendar_delete_moment_enabled': 'true',
               'calendar_rewind_enabled': 'true',
               'camera': '{"gold_max_duration":60.0,"goldMaxDuration":60.0,"max_duration":60.0,"maxDuration":60.0,"ultra_wide":true,"ultraWide":true,"volume_button":true,"volumeButton":true,"flash_button":true,"telephoto":true,"lanczos":true,"quality_mbps":0.7,"qualityMbps":0.7,"filters":true,"effects":true,"styles":true,"camera_styles":true,"cameraStyles":true,"presets":true,"looks":true,"lenses":true,"modes":true,"cameras":true,"vhs":true,"film":true,"retro":true,"vintage":true,"analog":true,"disposable":true,"digicam":true,"ccd":true,"luts":true,"live_filters":true,"liveFilters":true,"color_filters":true,"colorFilters":true,"viewfinder_controls":true,"viewfinderControls":true,"camera_picker":true,"cameraPicker":true,"timer":true,"microphone":true,"expand":true}',
               'camera_roll': '{"gold_max_duration":60.0,"goldMaxDuration":60.0,"video_max_duration":60.0,"videoMaxDuration":60.0,"max_duration":60.0,"maxDuration":60.0,"trim_max_duration":60.0,"trimMaxDuration":60.0,"camera_roll_max_duration":60.0,"flash_button":true,"quality_mbps":0.7,"qualityMbps":0.7}',
               'camera_roll_preview_enabled': 'true',
               'captions_enabled': 'true',
               'capture_classification_config': '{"detection":true,"debug_caption":false,"expanded_sheet_legacy_support":true,"display_reaction_suggestions":true}',
               'catch_up_show_nav_bar': 'true',
               'catch_up_stack_style': '0',
               'catch_up_tutorial_subtitle': 'swipe',
               'cdn_domain_replacements': '{"firebasestorage.googleapis.com":"cdn.locketcamera.com"}',
               'cdn_domain_replacements_video': 'true',
               'celebrity_inbox_limit': '5',
               'chat_mode': '5',
               'chat_reactions_enabled': 'true',
               'chat_read_receipts': 'true',
               'chat_read_receipts_mark_as_delivered_extension': 'true',
               'chat_websocket_url': 'wss://api.locketcamera.com/wss_v2/chat',
               'clear_search_on_friend_add': 'true',
               'clear_token_on_sign_out': '15',
               'community_requirements': '{"photos_sent":100,"friends_added":6,"discord_link":"https://mw2mc37446w.typeform.com/to/i0VW1NXo"}',
               'conversation_config': '{"v2": true, "refresh": true}',
               'conversation_reactions': 'true',
               'conversations_enabled': 'true',
               'create_dynamic_links_as_cloud_function': 'true',
               'custom_profile_pics': 'true',
               'daily_checkmark_style': 'true',
               'daily_reminder_config': '{"items":[{"title_string":{"en":"Tap to take your Locket '
                                        '💛"},"streak_body_string":{"en":"Capture the highlight of '
                                        'your day to share with friends • '
                                        '🔥#streak#"},"body_string":{"en":"Capture the highlight of '
                                        'your day to share with friends '
                                        '⭐️"},"body_string_plural":{"en":"Capture the highlight of '
                                        'your day to share with friends '
                                        '⭐️"},"day":1},{"title_string":{"en":"Tap to update your '
                                        'friends 💛"},"body_string":{"en":"Send them a surprise! '
                                        "It's been #day# day since your last "
                                        'Locket."},"body_string_plural":{"en":"Send them a '
                                        "surprise! It's been #day# days since your last "
                                        'Locket."},"day":3,"hour":10},{"title_string":{"en":"Tap '
                                        'to update your friends 💛"},"body_string":{"en":"They love '
                                        "hearing from you. It's been #day# "
                                        'day."},"body_string_plural":{"en":"They love hearing from '
                                        "you. It's been #day# "
                                        'days."},"day":7,"hour":19},{"title_string":{"en":"Tap to '
                                        'update your Locket 💛"},"body_string":{"en":"It\'s been '
                                        '#day# day! Send one to a friend '
                                        '🫶"},"body_string_plural":{"en":"It\'s been #day# days! '
                                        'Send one to a friend '
                                        '🫶"},"day":14,"hour":10}],"is_time_sensitive":true}',
               'debug_section_in_profile_menu': 'true',
               'dynamic_links_as_cloud_function': 'true',
               'efficient_history_cache_invalidation': 'true',
               'emoji_friend_suggestions': 'true',
               'feature_gates': '{"app_icon_picker":"enabled","camera_roll":"enabled","camera_roll_video":"enabled","video_upload":"enabled","audio_recording":"enabled","video_sound":"enabled","camera_theme":"enabled","locket_views":"enabled","long_captions":"enabled","longer_video":"enabled","longerVideo":"enabled","video":"enabled","unlimited_friends":"enabled","priority_support":"enabled","profile_badge":"enabled","profileBadge":"enabled","gold_badge":"enabled","goldBadge":"enabled","remove_ads":"enabled","custom_widget_frames":"enabled","widget_frame":"enabled","widget_frame_event":"enabled","streak_recovery":"enabled","music_caption":"enabled","reactions_v2":"enabled","send_to_self":"enabled","audience_selection":"enabled","private_post":"enabled","link_caption":"enabled","video_reactions":"enabled","star_signs":"enabled","custom_fonts":"enabled","camera_ultra_wide":"enabled","voice_notes":"enabled","hd_moments":"enabled","live_photos":"enabled","live_photo":"enabled","live_photos_capture":"enabled","live_photos_viewing":"enabled","gold_camera_themes":"enabled","widget_frame_events":"enabled","widget_frame_event_toggle":"enabled","widget_frame_events_toggle":"enabled","widget_frame_event_profile_menu":"enabled","widget_frame_events_profile_menu":"enabled","holiday_theme":"enabled","holiday_theme_toggle":"enabled","festive_theme":"enabled","festive_theme_toggle":"enabled","seasonal_theme":"enabled","event_theme":"enabled","camera_filter_sheet":"enabled","poll":"enabled","weather":"enabled","color_palette":"enabled","add_friends_unlimited":"enabled","custom_audience":"enabled","private_moment":"enabled","private_moments":"enabled","friends_posting":"enabled","can_create_friends_posting":"enabled","profile_qr_code":"enabled","qr_code":"enabled","profile_qr":"enabled","save_qr":"enabled","qr_code_discovery_tooltips":"enabled","celebrity_vip_qr":"enabled","beta_features":"enabled","debug_section":"enabled","groups":"enabled","send_to_self_only":"enabled","rollcall":"enabled","rollcall_memories":"enabled","rollcall_live_activity":"enabled","rollcall_tagging":"enabled","unlimitedFriends":"enabled","addFriendsUnlimited":"enabled","friend_limit":"disabled","friends_limit":"disabled","friendLimit":"disabled","camera_filters":"enabled","custom_filters":"enabled","create_filter":"enabled","custom_look":"enabled","widget_frames":"enabled","custom_widget_frame":"enabled","widget_theme":"enabled","widget_themes":"enabled","custom_widget_colors":"enabled","camera_viewfinder_controls":"enabled","camera_styles":"enabled","camera_style":"enabled","camera_styles_v2":"enabled","camera_style_picker":"enabled","camera_styles_picker":"enabled","camera_presets":"enabled","camera_preset":"enabled","camera_looks":"enabled","camera_look":"enabled","camera_lenses":"enabled","camera_lens":"enabled","camera_modes":"enabled","camera_mode":"enabled","camera_effects":"enabled","camera_effect":"enabled","camera_luts":"enabled","camera_lut":"enabled","camera_shaders":"enabled","metal_camera_styles":"enabled","metal_filters":"enabled","retro_cameras":"enabled","retro_camera":"enabled","vintage_cameras":"enabled","vintage_camera":"enabled","analog_cameras":"enabled","analog_camera":"enabled","film_cameras":"enabled","film_camera":"enabled","film_filters":"enabled","film_styles":"enabled","film_presets":"enabled","film_looks":"enabled","disposable_camera":"enabled","disposable_cameras":"enabled","vhs_camera":"enabled","camcorder":"enabled","digicam":"enabled","ccd_camera":"enabled","cameras":"enabled","custom_cameras":"enabled","camera_picker":"enabled","camera_switcher":"enabled","camera_selector":"enabled","camera_drawer":"enabled","camera_bar":"enabled","camera_tray":"enabled","camera_carousel":"enabled","camera_packs":"enabled","camera_pack":"enabled","live_camera_filters":"enabled","live_filters":"enabled","realtime_filters":"enabled","color_filters":"enabled","photo_filters":"enabled","photographic_styles":"enabled","camera_filters_v2":"enabled","viewfinder_filters":"enabled","viewfinder_styles":"enabled","camera_viewfinder_styles":"enabled","photo_reply":"enabled","reply_moment_photo":"enabled","direct_message_camera":"enabled","reply_prototype":"enabled"}',
               'fetch_moments_in_conversation': 'true',
               'fetch_users_from_cloud_function': 'true',
               'firestore_amplitude_logging': '0',
               'firestore_google_analytics_logging': 'true',
               'firestore_refresh_v3': 'true',
               'flag_10': '505',
               'flag_15': '5010',
               'flag_18': '1203',
               'flag_22': '1203',
               'flag_25': '1024156791',
               'flag_3': '2012026314',
               'flag_4': '43',
               'flag_5': '1186567366',
               'flag_6': '2000',
               'flag_7': '800',
               'flag_9': '21',
               'force_upgrade_version_pattern_android': '',
               'friend_limit_geo_override': '{"experiments":{"insta_share":{"show_friend_limit_on_cam":false,"friend_limit_mode":3,"hide_chat_button":true,"invite_link_display_style":1},"snapchat_share":{"show_friend_limit_on_cam":false,"friend_limit_mode":3,"hide_chat_button":true,"invite_link_display_style":2},"insta_share_100friends":{"show_friend_limit_on_cam":true,"friend_limit_mode":3,"hide_chat_button":true,"invite_link_display_style":1}},"area_code_overrides":{"214":"insta_share","240":"insta_share","248":"insta_share","301":"insta_share","303":"insta_share","313":"insta_share","314":"insta_share","317":"snapchat_share","410":"insta_share","443":"insta_share","463":"snapchat_share","469":"insta_share","557":"insta_share","586":"insta_share_100friends","618":"insta_share","636":"insta_share","667":"insta_share","720":"insta_share","734":"insta_share","947":"insta_share_100friends","972":"insta_share","983":"insta_share"}}',
               'friend_limit_mode': '0',
               'friend_locket_count_config': '{"items":[{"threshold":0,"icon_name":"heart"},{"threshold":1,"icon_name":"heart.fill"},{"threshold":10,"emoji":"🤍"},{"threshold":100,"emoji":"💛"},{"threshold":500,"emoji":"❤️\u200d🔥"},{"threshold":1000,"emoji":"✨💗✨"},{"threshold":2000,"emoji":"✨️⭐️✨"},{"threshold":5000,"emoji":"✨💎✨"},{"threshold":10000,"emoji":"✨🔐💛✨"}]}',
               'friend_suggestion_notification_config': 'null',
               'friend_suggestions_count': '4',
               'friends_cache_max_age_sec': '2592000',
               'friends_cache_v2': 'true',
               'friends_invite_links_use_share_extension': 'false',
               'friends_sheet_locket_count_config': '{     "items": [         { "threshold": 0, '
                                                    '"icon_name": "heart" },         { '
                                                    '"threshold": 1, "icon_name": "heart.fill" '
                                                    '},         { "threshold": 100, "emoji": "💛" '
                                                    '},         { "threshold": 500, "emoji": '
                                                    '"❤️\u200d🔥" },         { "threshold": 1000, '
                                                    '"emoji": "🌟🫶🌟" },         { "threshold": '
                                                    '2000, "emoji": "✨💟✨" },         { '
                                                    '"threshold": 5000, "emoji": "⚡️😵\u200d💫⚡" '
                                                    '},         { "threshold": 10000, "emoji": '
                                                    '"✨⚡️😱⚡✨" }     ] }',
               'functions_domains': '["https://api.locketcamera.com"]',
               'functions_v2': 'true',
               'get_friend_request_reengagement_status': 'false',
               'get_latest_moment_v2': 'true',
               'get_moment_views_as_cloud_function': 'true',
               'grid_image_loading_mode': 'velocity',
               'groups_enabled': 'true',
               'groups_feature_mode': 'enabled',
               'help_center': 'true',
               'hide_chat_button': 'false',
               'hide_friends_enabled': 'true',
               'hide_invite_links': 'false',
               'hide_skip_contacts': 'true',
               'history_ad_log_displayed_on_background': 'true',
               'history_ad_slot_config': '{"appearance_probability":1,"uid":"v2_heavy","show_first_probability":0,"first_slot_position":1,"interval":6}',
               'history_ads_always_reset_has_prefetched_initial': 'true',
               'history_ads_automatic_retry_max': '1',
               'history_ads_click_protection_v2': 'custom_tap',
               'history_ads_dynamic_insertion': 'true',
               'history_ads_earliest_legal_notice_date': '1698796800',
               'history_ads_max_requests_per_minute': '10',
               'history_ads_mode': 'nimbus',
               'history_ads_nimbus_formats': '[{"width":320,"height":480},{"width":480,"height":320},{"width":300,"height":250},{"width":300,"height":600}]',
               'history_ads_nimbus_interceptors': '["admob","vungleWithNative","moloco"]',
               'history_ads_nimbus_visibility_min_percentage_override': 'true',
               'history_ads_offscreen_render_mode': 'first',
               'history_ads_prefetch_count': '1',
               'history_ads_prefetch_immediate': 'true',
               'history_ads_prefetch_reroute': 'true',
               'history_ads_refresh_prefetch_on_foreground': 'true',
               'history_ads_timeline_position_id': 'history_timeline_oct_2025_experiment_moloco_ads',
               'history_cache_age_days': '1000',
               'history_friend_card_display_config': '{"id":"new_shuffled_friend_shuffled_new_default","invite_link_display_style":0,"options":[],"weights":{"new_users_shuffle_friends":0.4,"shuffle_friend_suggestions":0.3,"new_users":0.3}}',
               'history_friend_card_enabled': 'true',
               'history_friend_card_slot_config': '{"uid":"friend_card","show_first_probability":0,"first_slot_position":6,"appearance_probability":1,"interval":0}',
               'history_gold_upsell_design_variants': '[]',
               'history_gold_upsell_slot_config': '{"appearance_probability": 0.1, "uid": "exp_1", '
                                                  '"show_first_probability": 0, '
                                                  '"first_slot_position": 2, "interval": 0}',
               'history_manager_cache_validation_config': '{"enabled":true,"valid_cache_threshold":0.9,"ttl_seconds":7776000}',
               'history_manager_config': '{"enabled":true,"pagination":{"enabled":true,"min_results":48,"limit":24,"users_filter":true},"legacy_cache":"disabled","refresh_moments":true}',
               'image_cache_max_age_sec': '157680000',
               'image_cache_max_size': '400000000',
               'image_cache_use_shared': 'true',
               'image_fetch_cache': 'true',
               'image_fetch_logging': 'true',
               'image_upload_cache_control': 'public, max-age=604800',
               'improved_friend_suggestions': 'true',
               'include_social_metadata_in_invite_link': 'true',
               'invite_link_config': '{"variant":1002,"body":{"en":"Wanna do this?","pt":"Quero '
                                     'adicionar você à minha tela de início com o Locket. Toque no '
                                     'link para aceitar 💛","fr":"Je veux t\'ajouter à mon écran '
                                     'd’accueil avec Locket. Appuie sur le lien pour accepter '
                                     '💛","es":"Quiero añadirte a mi pantalla de inicio con Locket. '
                                     'Pulsa en el enlace para aceptar la invitación 💛","ru":"Я '
                                     'хочу добавить вас себе на экран в виджет Locket. Чтобы '
                                     'принять приглашение, нажмите ссылку '
                                     '💛","th":"ฉันต้องการเพิ่มคุณลงในหน้าหลักด้วย Locket '
                                     'แตะลิงก์เพื่อยอมรับ 💛","ar":"💛 أريد إضافتك إلى شاشتي '
                                     'الرئيسية باستخدام Locket. اضغط على الرابط لقبول '
                                     'الدعوة.","id":"Saya ingin menambahkan Anda ke Layar Beranda '
                                     'saya dengan Locket. Ketuk tautan untuk menerima 💛","vi":"Tôi '
                                     'muốn thêm bạn vào màn hình chính của tôi qua Locket. Chạm '
                                     'vào liên kết để chấp nhận 💛","ja":"Locket であなのをホーム画面に追 '
                                     '加したいで。リンクをタップして承認してください。"},"title":{"en":"Add me on Locket '
                                     '💛","pt":"Adicione-me no Locket 💛","fr":"Ajoute-moi sur '
                                     'Locket 💛","es":"Añádeme en Locket 💛","ru":"Добавьте меня в '
                                     'Locket 💛","th":"เพิ่มฉันลงใน Locket 💛","ar":"أضفني على '
                                     'Locket 💛","id":"Tambahkan saya di Locket 💛","vi":"Thêm tôi '
                                     'trên Locket 💛","ja":"Locket で私をアッドしてください '
                                     '💛"},"description":{"en":"I want to add you to my Home Screen '
                                     'with Locket. Tap the link to accept.","pt":"Quero adicionar '
                                     'você à minha tela de início com o Locket. Toque no link para '
                                     'aceitar.","fr":"Je veux t\'ajouter à mon écran d’accueil '
                                     'avec Locket. Appuie sur le lien pour accepter.","es":"Quiero '
                                     'añadirte a mi pantalla de inicio con Locket. Pulsa en el '
                                     'enlace para aceptar la invitación.","ru":"Я хочу добавить '
                                     'вас себе на экран в виджет Locket. Чтобы принять '
                                     'приглашение, нажмите '
                                     'ссылку.","th":"ฉันต้องการเพิ่มคุณลงในหน้าหลักด้วย Locket '
                                     'แตะลิงก์เพื่อยอมรับ.","ar":"أريد إضافتك إلى شاشتي الرئيسية '
                                     'باستخدام Locket. اضغط على الرابط لقبول الدعوة.","id":"Saya '
                                     'ingin menambahkan Anda ke Layar Beranda saya dengan Locket. '
                                     'Ketuk tautan untuk menerima.","vi":"Tôi muốn thêm bạn vào '
                                     'Màn hình chính của tôi qua Locket. Chạm vào liên kết để chấp '
                                     'nhận.","ja":"Locket であなのをホーム画面に追 '
                                     '加したいで。リンクをタップして承認してください。"},"image":{"en":"en","pt":"pt","fr":"fr","es":"sp"},"exclude_url_from_body":false,"link_preview_variant":2}',
               'invite_link_display_style': '4',
               'invite_link_preview_variant': '4',
               'invite_link_types': '["InstagramDirectMessages","InstagramStories","Messages","WhatsApp","Line","SnapchatMessages","Messenger","KakaoTalk","Telegram","Link"]',
               'invite_link_use_share_extension_types': '["InstagramDirectMessages","SnapchatMessages","Snapchat","Messages","WhatsApp","Line","Link","Messenger","KakaoTalk","Telegram"]',
               'invite_subtitle_types': '["already_on_locket","common_friends_count","invite_them_to_join_hearts","recently_joined","ghost_network_friends_on_locket"]',
               'invite_suggestion_score_threshold': '2',
               'invite_suggestions_count': '4',
               'invite_suggestions_title': 'Add your contacts',
               'join_community_enabled': 'true',
               'join_testflight_enabled': 'true',
               'legal_notice_config': '{"mode":"privacy_policy_sheet","last_update_uid":"privacy_oct_31","last_update_date":1698796800,"description":"Tap '
                                      'here to read the latest version. These updates include an '
                                      'explanation of how, going forward, we may use some of the '
                                      'information you provide us with to deliver relevant ads to '
                                      'you at the right time. We also expanded the policy to '
                                      'encompass our chat and reaction features. You may change '
                                      'your privacy preferences through the app settings. Thanks '
                                      'for using Locket '
                                      '💛","description_highlights":["here"],"accept_title":"Continue","reject_title":"Remind '
                                      'me later","prompt_interval":14400}',
               'link_caption_link_enabled': 'true',
               'live_activity_push_to_start_token_force_update': 'false',
               'live_activity_push_to_start_token_logging': 'true',
               'live_activity_push_to_start_token_upload_nonce': 'start_token_refresh_exp_1',
               'live_activity_remove_stale_start_token': 'true',
               'live_photos': '{"capture":true,"viewing":true,"catch_up":true,"widget_looping_mode":"always","quality_mbps":1.2,"qualityMbps":1.2}',
               'locket_yearbook_story_sharing_encouraged': 'true',
               'log_opened_history_to_amplitude': 'false',
               'max_friends_count': '9999',
               'memory_notification_display_config': '{   "calendar_presentation_mode": '
                                                     '"minimal",   "badge_expiration_seconds": '
                                                     '172800,   "pending_memory_badge": true }',
               'memory_notifications_config': 'null',
               'messages_integration': 'true',
               'moment_reactions_v2': 'true',
               'moment_views_enabled': 'true',
               'moment_views_v2': 'true',
               'music_caption_enabled': 'true',
               'music_caption_song_preview_enabled': 'true',
               'navigation_style': '1',
               'navigation_v2_config': '{"tab_bar": true, "nav_header": true}',
               'new_friends_monitoring_enabled': 'true',
               'nimbus_cancellable_requests': 'true',
               'nimbus_errors_logged_override': '{"NimbusFetchError":0.001,"NimbusRateLimitError":0.001}',
               'notification_preferences': 'true',
               'notification_preferences_live_activities': 'true',
               'notification_reply_body_visible': 'true',
               'notify_moment_views': 'true',
               'onboarding_contact_permission_review_fix': 'false',
               'onboarding_contact_permission_step': 'true',
               'other_image_upload_cache_control': 'private, max-age=0',
               'overlay_dynamic_captions': '["standard", "poll", "location", "weather", "time", '
                                           '"color_palette", "review", "music", "streak", '
                                           '"star_sign", "party_time", "locket_count", '
                                           '"good_morning", "goodnight", "ootd", "miss_you", '
                                           '"custom", "poll_lixi_500k", "breaking_news", "quote", '
                                           '"link", "song_recognition", "music_recognition", '
                                           '"shazam", "identify_song", "generative", "ai_caption", '
                                           '"custom_link", "url", "hyperlink", "web_link", '
                                           '"add_link", "link_caption", "identify_music", '
                                           '"recognize_song", "recognize_music", "music_shazam", '
                                           '"shazam_music", "listen"]',
               'overlay_items': '[{"section":"General","items":[{"overlay_id":"caption:standard","source":"local","caption":{"type":"standard"},"sort_order":0},{"overlay_id":"caption:review","source":"local","caption":{"type":"review"},"sort_order":1},{"overlay_id":"caption:music","source":"local","caption":{"type":"music"},"sort_order":2},{"overlay_id":"caption:location","source":"local","caption":{"type":"location"},"sort_order":3},{"overlay_id":"caption:weather","source":"local","caption":{"type":"weather"},"sort_order":4},{"overlay_id":"caption:time","source":"local","caption":{"type":"time"},"sort_order":5},{"overlay_id":"caption:streak","source":"local","caption":{"type":"streak"},"sort_order":6},{"overlay_id":"caption:star_sign","source":"local","caption":{"type":"star_sign"},"sort_order":7},{"overlay_id":"caption:poll","source":"local","caption":{"type":"poll"},"sort_order":8},{"overlay_id":"caption:color_palette","source":"local","caption":{"type":"color_palette"},"sort_order":9},{"overlay_id":"caption:locket_count","source":"local","caption":{"type":"locket_count"},"sort_order":10}]},{"section":"🎄 '
                                'Giáng Sinh & Noel '
                                'VIP","items":[{"overlay_id":"caption:noel_banner_merry","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_banner_merry.gif?v=20261208lite"},"colors":["#B91C1C","#064E3B"]}},"alt_text":"NOEL '
                                '2026 • Giáng sinh an lành, chúc bạn một mùa Noel thật ấm '
                                'áp!"},{"overlay_id":"caption:noel_banner_santa","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_banner_santa.gif?v=20261208lite"},"colors":["#DC2626","#1E1B4B"]}},"alt_text":"SANTA '
                                'EXPRESS • Ông già Noel đang giao quà gấp: 1 người yêu + 1 '
                                'tỷ!"},{"overlay_id":"caption:noel_banner_fa","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_banner_fa.gif?v=20261208lite"},"colors":["#0284C7","#0F172A"]}},"alt_text":"CẢNH '
                                'BÁO FA • Noel này vẫn giống Noel xưa: vẫn chưa có '
                                'bồ!"},{"overlay_id":"caption:noel_banner_crush","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_banner_crush.gif?v=20261208lite"},"colors":["#E11D48","#3B0764"]}},"alt_text":"THẢ '
                                'THÍNH NOEL • Đêm Noel gió lạnh quá trời, cho em mượn bàn tay '
                                'nha!"},{"overlay_id":"caption:noel_banner_nhatho","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_banner_nhatho.gif?v=20261208lite"},"colors":["#D97706","#0F172A"]}},"alt_text":"CHECK-IN '
                                '24/12 • Lên đồ đi dạo phố Nhà Thờ Lớn đón đêm Giáng '
                                'Sinh!"},{"overlay_id":"caption:noel_banner_tuyet","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_banner_tuyet.gif?v=20261208lite"},"colors":["#0EA5E9","#0C1929"]}},"alt_text":"WINTER '
                                'MAGIC • Mùa đông không lạnh vì có Locket và có '
                                'cậu!"},{"overlay_id":"caption:noel_glass_4","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Cacao '
                                'nóng","text_color":"#FFFFFF","icon":{"type":"emoji","data":"☕"},"background":{"colors":["#9A3412","#D97706"]}}},{"overlay_id":"caption:noel_pill_8","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Nắm '
                                'tay đi '
                                'Noel","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🧤"},"background":{"colors":["#1D4ED8","#60A5FA"]},"border":{"color":"#E0F2FE","width":1.5}}},{"overlay_id":"caption:noel_pill_1","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Merry '
                                'Xmas","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎄"},"background":{"colors":["#B91C1C","#15803D"]},"border":{"color":"#FCD34D","width":1.5}}},{"overlay_id":"caption:noel_pill_13","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Bánh '
                                'gừng '
                                'cute","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🍪"},"background":{"colors":["#92400E","#F59E0B"]},"border":{"color":"#FDE68A","width":1.5}}},{"overlay_id":"caption:noel_pill_6","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đi '
                                'dạo '
                                'Noel","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎄"},"background":{"colors":["#047857","#10B981"]},"border":{"color":"#D1FAE5","width":1.5}}},{"overlay_id":"caption:noel_pill_10","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đắp '
                                'chăn '
                                'chill","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🛌"},"background":{"colors":["#1E3A8A","#3B82F6"]},"border":{"color":"#BFDBFE","width":1.5}}},{"overlay_id":"caption:noel_glass_2","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Jingle '
                                'Bells","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🔔"},"background":{"colors":["#B91C1C","#F59E0B"]}}},{"overlay_id":"caption:noel_pill_7","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Quà '
                                'Noel là '
                                'em","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎁"},"background":{"colors":["#BE123C","#FB7185"]},"border":{"color":"#FFE4E6","width":1.5}}},{"overlay_id":"caption:noel_pill_2","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Noel '
                                'an '
                                'lành","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎅"},"background":{"colors":["#DC2626","#991B1B"]},"border":{"color":"#FECACA","width":1.5}}},{"overlay_id":"caption:noel_pill_5","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Ship '
                                'người '
                                'yêu","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎅"},"background":{"colors":["#E11D48","#F43F5E"]},"border":{"color":"#FFFFFF","width":1.5}}},{"overlay_id":"caption:noel_pill_3","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"All '
                                'I Want '
                                'U","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎶"},"background":{"colors":["#9F1239","#E11D48"]},"border":{"color":"#FBCFE8","width":1.5}}},{"overlay_id":"caption:noel_glass_3","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Lên '
                                'đồ đi '
                                'Noel","text_color":"#FFFFFF","icon":{"type":"emoji","data":"✨"},"background":{"colors":["#059669","#065F46"]}}},{"overlay_id":"caption:noel_pill_4","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Noel '
                                'cùng '
                                'em","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🧣"},"background":{"colors":["#7C2D12","#D97706"]},"border":{"color":"#FDE68A","width":1.5}}},{"overlay_id":"caption:noel_bg_cucquang","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Noel '
                                'cực '
                                'quang","text_color":"#CCFBF1","icon":{"type":"emoji","data":"🌌"},"background":{"colors":["#0F172A","#134E4A"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_bg_cucquang.gif?v=20261208lite"}},"border":{"color":"#5EEAD4","width":1.8}}},{"overlay_id":"caption:noel_pill_11","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Toàn '
                                'cặp '
                                'đôi","text_color":"#FFFFFF","icon":{"type":"emoji","data":"😭"},"background":{"colors":["#7F1D1D","#EF4444"]},"border":{"color":"#FCA5A5","width":1.5}}},{"overlay_id":"caption:noel_bg_candycane","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Noel '
                                'ngọt '
                                'ngào","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🍬"},"background":{"colors":["#991B1B","#DC2626"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_bg_candycane.gif?v=20261208lite"}},"border":{"color":"#FFFFFF","width":1.8}}},{"overlay_id":"caption:noel_pill_12","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Cầu '
                                'mưa '
                                'Noel","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌧️"},"background":{"colors":["#312E81","#6366F1"]},"border":{"color":"#C7D2FE","width":1.5}}},{"overlay_id":"caption:noel_bg_denled","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đèn '
                                'Giáng '
                                'Sinh","text_color":"#FEF9C3","icon":{"type":"emoji","data":"🎄"},"background":{"colors":["#064E3B","#14532D"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_bg_denled.gif?v=20261208lite"}},"border":{"color":"#FCD34D","width":1.8}}},{"overlay_id":"caption:noel_bg_losuoi","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Ấm '
                                'áp lò '
                                'sưởi","text_color":"#FFF7ED","icon":{"type":"emoji","data":"🔥"},"background":{"colors":["#451A03","#9A3412"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_bg_losuoi.gif?v=20261208lite"}},"border":{"color":"#FDBA74","width":1.8}}},{"overlay_id":"caption:noel_bg_tuyetroi","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Noel '
                                'tuyết '
                                'rơi","text_color":"#E0F2FE","icon":{"type":"emoji","data":"❄️"},"background":{"colors":["#0C1929","#1E3A5F"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_bg_tuyetroi.gif?v=20261208lite"}},"border":{"color":"#7DD3FC","width":1.8}}},{"overlay_id":"caption:noel_bg_hoanggia","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Noel '
                                'VIP '
                                'Gold","text_color":"#FEF08A","icon":{"type":"emoji","data":"👑"},"background":{"colors":["#4C0519","#881337"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/noel_bg_hoanggia.gif?v=20261208lite"}},"border":{"color":"#FBBF24","width":1.8}}},{"overlay_id":"caption:noel_pill_14","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Tuần '
                                'lộc '
                                'quẩy","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🦌"},"background":{"colors":["#14532D","#22C55E"]},"border":{"color":"#BBF7D0","width":1.5}}},{"overlay_id":"caption:noel_glass_1","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đêm '
                                'đông '
                                'lạnh","text_color":"#FFFFFF","icon":{"type":"emoji","data":"❄️"},"background":{"colors":["#0284C7","#1E3A8A"]}}},{"overlay_id":"caption:noel_pill_9","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"FA '
                                'nhưng '
                                'giàu","text_color":"#1A1A1A","icon":{"type":"emoji","data":"💸"},"background":{"colors":["#CA8A04","#FACC15"]},"border":{"color":"#FEF08A","width":1.5}}}]},{"section":"🎮 '
                                'Gaming '
                                'VIP","items":[{"overlay_id":"caption:game_banner_bosscuoi","source":"remote","alt_text":"Boss '
                                'cuối","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_bosscuoi.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_bachu","source":"remote","alt_text":"Bá '
                                'Chủ Giang '
                                'Hồ","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_bachu.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_freefire","source":"remote","alt_text":"FREE '
                                'FIRE","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_freefire.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_lienquan","source":"remote","alt_text":"LIÊN '
                                'QUÂN","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_lienquan.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_pubg","source":"remote","alt_text":"PUBG '
                                'MOBILE","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_pubg.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_valorant","source":"remote","alt_text":"VALORANT","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_valorant.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_lol","source":"remote","alt_text":"LIÊN '
                                'MINH HUYỀN '
                                'THOẠI","caption":{"type":"static_content","max_lines":3,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_lol.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_fconline","source":"remote","alt_text":"FC '
                                'ONLINE","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_fconline.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_genshin","source":"remote","alt_text":"GENSHIN '
                                'IMPACT","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_genshin.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_hsr","source":"remote","alt_text":"HONKAI '
                                'STAR '
                                'RAIL","caption":{"type":"static_content","max_lines":3,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_hsr.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_minecraft","source":"remote","alt_text":"MINECRAFT","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_minecraft.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_roblox","source":"remote","alt_text":"ROBLOX","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_roblox.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_gamethu","source":"remote","alt_text":"Game '
                                'thủ","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_gamethu.gif?v=20261208gwide"}}}},{"overlay_id":"caption:game_banner_dangchoigame","source":"remote","alt_text":"Đang '
                                'chơi '
                                'game...","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/game_banner_dangchoigame.gif?v=20261208gwide"}}}}]},{"section":"🤖 '
                                'Nhân Vật AI '
                                '3D","items":[{"overlay_id":"caption:ai3d_ssr","source":"remote","alt_text":"Thẻ '
                                'Bài '
                                'SSR","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_ssr.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_laser","source":"remote","alt_text":"Laser '
                                'Đọc '
                                'Tâm","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_laser.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_cctv","source":"remote","alt_text":"CCTV '
                                'Báo '
                                'Động","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_cctv.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_toaan","source":"remote","alt_text":"Tòa '
                                'Án '
                                'GenZ","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_toaan.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_crush","source":"remote","alt_text":"Thông '
                                'Báo '
                                'Crush","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_crush.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_diathan","source":"remote","alt_text":"Đĩa '
                                'Than '
                                'Chill","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_diathan.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_shin","source":"remote","alt_text":"Shin '
                                'Bút '
                                'Chì","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_shin.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_doraemon","source":"remote","alt_text":"Doraemon '
                                'AI","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_doraemon.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_kuromi","source":"remote","alt_text":"Kuromi '
                                'AI","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_kuromi.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_capybara","source":"remote","alt_text":"Capybara '
                                'Chill","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_capybara.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_hoangthuong","source":"remote","alt_text":"Hoàng '
                                'Thượng","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_hoangthuong.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_thayboi","source":"remote","alt_text":"Thầy '
                                'Bói '
                                'GenZ","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_thayboi.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_thienthan_acquy","source":"remote","alt_text":"Thiên '
                                'Thần vs Ác '
                                'Quỷ","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_thienthan_acquy.gif?v=20261208lite"}}}},{"overlay_id":"caption:ai3d_vision_pro","source":"remote","alt_text":"Vision '
                                'Pro '
                                'HUD","caption":{"type":"static_content","max_lines":2,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀\\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"colors":["#00000000","#00000000"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/ai3d_vision_pro.gif?v=20261208lite"}}}}]},{"section":"Tin '
                                'Nóng LNN LIVE '
                                '🔴","items":[{"overlay_id":"caption:quote","source":"local","caption":{"type":"quote"}},{"overlay_id":"caption:breaking_news","source":"local","caption":{"type":"breaking_news"}},{"overlay_id":"caption:link","source":"local","caption":{"type":"link"}}]},{"section":"🎬 '
                                'GIF Trend Mới '
                                '🔥","items":[{"overlay_id":"caption:gif_trend_notif","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_trend_notif.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"Người '
                                'ấy vừa thả tim ảnh của '
                                'bạn!"},{"overlay_id":"caption:gif_trend_vinyl","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_trend_vinyl.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"Mood '
                                'Cực Chill Hôm '
                                'Nay"},{"overlay_id":"caption:gif_trend_receipt","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_trend_receipt.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"Hóa '
                                'đơn nhan sắc: '
                                '1000/10"},{"overlay_id":"caption:gif_trend_rpg","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_trend_rpg.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"LV.99 '
                                'Level Up Rank '
                                'SSS"},{"overlay_id":"caption:gif_trend_boarding","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_trend_boarding.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"Locket '
                                'Air: Hôm nay -> Hạnh '
                                'phúc"},{"overlay_id":"caption:gif_trend_typing","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_trend_typing.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"Nhớ '
                                'bạn quá đi mất thôi!"}]},{"section":"GIF Caption '
                                '✨","items":[{"overlay_id":"caption:gif_full_thoisu_24h","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_thoisu_24h_7d22b0f6ad.gif?v=20261208lite"},"colors":["#B91C1C","#0D1530"]}}},{"overlay_id":"caption:gif_full_canh_bao_do","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_canh_bao_do_a79c9eb598.gif?v=20261208lite"},"colors":["#991B1B","#23090C"]}}},{"overlay_id":"caption:gif_full_du_bao_thoi_tiet","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_du_bao_thoi_tiet_a502b284d3.gif?v=20261208lite"},"colors":["#0284C7","#0A1B3D"]}}},{"overlay_id":"caption:gif_full_vibes_fm","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_vibes_fm_f24b29bc5f.gif?v=20261208lite"},"colors":["#15803D","#062118"]}}},{"overlay_id":"caption:gif_full_vip_bank","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_vip_bank_997cb8d190.gif?v=20261208lite"},"colors":["#047857","#07201B"]}}},{"overlay_id":"caption:gif_full_love_fm","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_love_fm_2da69aa989.gif?v=20261208lite"},"colors":["#BE185D","#2D0A22"]}}},{"overlay_id":"caption:gif_full_pin_100","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_pin_100_80084d5988.gif?v=20261208lite"},"colors":["#15803D","#082214"]}}},{"overlay_id":"caption:gif_full_cu_dem","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_cu_dem_40639d8282.gif?v=20261208lite"},"colors":["#4338CA","#130F33"]}}},{"overlay_id":"caption:gif_full_vip_flex","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_vip_flex_c5eb5b7596.gif?v=20261208lite"},"colors":["#92400E","#1E1608"]}}},{"overlay_id":"caption:gif_full_deadline_99","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_deadline_99_957b0ccd65.gif?v=20261208lite"},"colors":["#C2410C","#240C08"]}}},{"overlay_id":"caption:gif_full_radar_gu","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_banner_radar.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"RADAR '
                                '100% GU • Thả nhẹ chiếc ảnh chờ ai đó '
                                'rep!"},{"overlay_id":"caption:gif_full_boba_top","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_banner_boba.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"BOBA '
                                'FULL TOP • Ai bao trà sữa là auto ngoan '
                                'liền!"},{"overlay_id":"caption:gif_full_rank_mvp","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_banner_mvp.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"RANK '
                                'S+ MVP • Kỹ năng có hạn nhưng gáy cực '
                                'to!"},{"overlay_id":"caption:gif_full_noel_2026","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_banner_noel.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"NOEL '
                                'DEC 2026 • Mùa đông không lạnh vì có '
                                'Locket!"},{"overlay_id":"caption:gif_full_chill_votri","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_banner_chill.gif?v=20261208lite"},"colors":["#0F172A","#1E293B"]}},"alt_text":"CHILL '
                                '0% STRESS • Không nghĩ nhiều, chỉ cần vui là '
                                'đủ!"},{"overlay_id":"caption:gif_full_crush_vip","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_banner_crush.gif?v=20261209opt"},"colors":["#BE185D","#4C1D95"]}},"alt_text":"CRUSH '
                                'VIP • 100% Gửi riêng cho người ấy!"}]},{"section":"🫧 Cute & '
                                'Pastel '
                                'VIP","items":[{"overlay_id":"caption:vid_km_ngungon","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Ngủ '
                                'ngon '
                                'nha","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌌"},"background":{"colors":["#DB2777","#EC4899"]}}},{"overlay_id":"caption:vid_km_hetcuu","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Ca '
                                'này hết '
                                'cứu","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💀"},"background":{"colors":["#7F00FF","#E100FF"]}}},{"overlay_id":"caption:vid_km_maytroi","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Mây '
                                'trôi '
                                'nhẹ","text_color":"#FFFFFF","icon":{"type":"emoji","data":"☁️"},"background":{"colors":["#00B4DB","#0083B0"]}}},{"overlay_id":"caption:vid_km_trasua","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Bao '
                                'trà sữa '
                                'đi","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🧋"},"background":{"colors":["#0F766E","#059669"]}}},{"overlay_id":"caption:vid_km_phepthuat","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Kính '
                                'mờ '
                                'phép","text_color":"#1A1A1A","icon":{"type":"emoji","data":"🪄"},"background":{"colors":["#F7971E","#FFD200"]}}},{"overlay_id":"caption:vid_km_ngoanxinh","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Ngoan '
                                'xinh '
                                'yêu","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌷"},"background":{"colors":["#FC466B","#3F5EFB"]}}},{"overlay_id":"caption:vid_km_toigian","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Kính '
                                'mờ '
                                'chill","text_color":"#FFFFFF","icon":{"type":"emoji","data":"✨"},"background":{"colors":["#EC77AB","#7873F5"]}}},{"overlay_id":"caption:vid_km_demsao","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đêm '
                                'sao '
                                'tuyết","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌃"},"background":{"colors":["#FF512F","#DD2476"]}}}]},{"section":"Vibe '
                                'Gen Z '
                                '🔥","items":[{"overlay_id":"caption:vid_gz_2","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Tự '
                                'xử '
                                'pro","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🙃"},"background":{"colors":["#3730A3","#4F46E5"]}}},{"overlay_id":"caption:vid_gz_10","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Sống '
                                'không '
                                'rén","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🖤"},"background":{"colors":["#EC4899","#F472B6"]}}},{"overlay_id":"caption:vid_gz_12","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Sống '
                                'tự '
                                'do","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🕊️"},"background":{"colors":["#047857","#059669"]}}},{"overlay_id":"caption:vid_gz_3","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"1 '
                                'mình vẫn '
                                'vui","text_color":"#FFFFFF","icon":{"type":"emoji","data":"😜"},"background":{"colors":["#EA580C","#E11D48"]}}},{"overlay_id":"caption:vid_gz_15","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Não '
                                'cá '
                                'vàng","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🐠"},"background":{"colors":["#EA580C","#F97316"]}}},{"overlay_id":"caption:vid_gz_13","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Nghèo '
                                'nhưng '
                                'sĩ","text_color":"#0F172A","icon":{"type":"emoji","data":"💎"},"background":{"colors":["#2DD4BF","#38BDF8"]}}},{"overlay_id":"caption:vid_gz_23","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Nét '
                                'hơi '
                                'cấn","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🫠"},"background":{"colors":["#2563EB","#4F46E5"]}}},{"overlay_id":"caption:vid_gz_7","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Sống '
                                'hăng '
                                'hái","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌷"},"background":{"colors":["#E11D48","#D97706"]}}},{"overlay_id":"caption:vid_gz_24","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Khùng '
                                'có '
                                'gu","text_color":"#FFFFFF","icon":{"type":"emoji","data":"😈"},"background":{"colors":["#1E1B4B","#312E81"]}}},{"overlay_id":"caption:vid_gz_4","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Tay '
                                'nhanh '
                                'não","text_color":"#FFFFFF","icon":{"type":"emoji","data":"⚡"},"background":{"colors":["#15803D","#059669"]}}},{"overlay_id":"caption:vid_gz_14","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đẹp '
                                'hơi '
                                'lỗi","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🔥"},"background":{"colors":["#C2410C","#D97706"]}}},{"overlay_id":"caption:vid_gz_21","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đẹp '
                                'thiếu '
                                'não","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🧠"},"background":{"colors":["#4C1D95","#6D28D9"]}}},{"overlay_id":"caption:vid_gz_16","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Báo '
                                'đời '
                                'pro","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🚀"},"background":{"colors":["#E11D48","#EC4899"]}}},{"overlay_id":"caption:vid_gz_17","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Tiền '
                                'ít sĩ '
                                'to","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎀"},"background":{"colors":["#5B21B6","#7C3AED"]}}},{"overlay_id":"caption:vid_gz_20","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Hết '
                                'cứu '
                                'rồi","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🪦"},"background":{"colors":["#312E81","#4338CA"]}}},{"overlay_id":"caption:vid_gz_19","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Lỗi '
                                'nhưng '
                                'vui","text_color":"#0F172A","icon":{"type":"emoji","data":"🧸"},"background":{"colors":["#BAE6FD","#CBD5E1"]}}},{"overlay_id":"caption:vid_gz_8","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Sống '
                                'vui '
                                'vẻ","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌈"},"background":{"colors":["#2563EB","#38BDF8"]}}},{"overlay_id":"caption:vid_gz_1","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Sóc '
                                'lọ hệ '
                                'pro","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🐿️"},"background":{"colors":["#831843","#BE185D"]}}},{"overlay_id":"caption:vid_gz_9","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Sống '
                                'hết '
                                'cỡ","text_color":"#0F172A","icon":{"type":"emoji","data":"🥣"},"background":{"colors":["#CBD5E1","#94A3B8"]}}},{"overlay_id":"caption:vid_gz_6","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Chỉ '
                                'yêu '
                                'mình","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💜"},"background":{"colors":["#4F46E5","#7C3AED"]}}},{"overlay_id":"caption:vid_gz_11","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Sống '
                                'tự '
                                'tin","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💋"},"background":{"colors":["#DB2777","#EC4899"]}}},{"overlay_id":"caption:vid_gz_22","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Điên '
                                'có '
                                'bằng","text_color":"#0F172A","icon":{"type":"emoji","data":"🔥"},"background":{"colors":["#FBBF24","#FDE047"]}}},{"overlay_id":"caption:vid_gz_18","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Khôn '
                                'nhà '
                                'dại","text_color":"#FFFFFF","icon":{"type":"emoji","data":"😶"},"background":{"colors":["#0F766E","#0D9488"]}}},{"overlay_id":"caption:vid_gz_5","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Độc '
                                'thân '
                                'bận","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🦋"},"background":{"colors":["#4338CA","#6366F1"]}}}]},{"section":"🌧️ '
                                'Nền '
                                'Động","items":[{"overlay_id":"caption:vid_nd_cudem","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Cú '
                                'đêm '
                                '24/7","text_color":"#FEF08A","icon":{"type":"emoji","data":"🌙"},"background":{"colors":["#0F172A","#1E1B4B"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_cudem.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_chill","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đêm '
                                'nhạc '
                                'chill","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎧"},"background":{"colors":["#1E1B4B","#312E81"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_chill.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_liemsi","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Rớt '
                                'liêm '
                                'sỉ","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎉"},"background":{"colors":["#1E1B4B","#4C1D95"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_liemsi.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_lanh","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Thiếu '
                                'người '
                                'ôm","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🥶"},"background":{"colors":["#0F2942","#1E3A5F"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_lanh.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_deadline","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Deadline '
                                'dí","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🫠"},"background":{"colors":["#1E1B4B","#3B0764"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_deadline.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_votri","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Chế '
                                'độ vô '
                                'tri","text_color":"#FFFFFF","icon":{"type":"emoji","data":"📺"},"background":{"colors":["#0F172A","#312E81"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_votri.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_mechu","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Mê '
                                'chữ ê '
                                'dài","text_color":"#FFFFFF","icon":{"type":"emoji","data":"😍"},"background":{"colors":["#EC4899","#F472B6"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_mechu.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_dinhnoc","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đỉnh '
                                'nóc '
                                'kịch","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🥳"},"background":{"colors":["#1F102E","#3B0764"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_dinhnoc.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_gold","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Flex '
                                'hệ '
                                'Gold","text_color":"#FEF08A","icon":{"type":"emoji","data":"👑"},"background":{"colors":["#422006","#713F12"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_gold.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_diukeo","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Dịu '
                                'keo quá '
                                'á","text_color":"#4A044E","icon":{"type":"emoji","data":"🌸"},"background":{"colors":["#FBCFE8","#F9A8D4"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_diukeo.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_slay","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Slay '
                                'cháy '
                                'phố","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🔥"},"background":{"colors":["#450A0A","#7F1D1D"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_slay.gif?v=20261208lite"}}}},{"overlay_id":"caption:vid_nd_mua","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Mưa '
                                'overthink","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌧️"},"background":{"colors":["#1E293B","#334155"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_nd_mua.gif?v=20261208lite"}}}}]},{"section":"✨ '
                                'Viền Hiệu '
                                'Ứng","items":[{"overlay_id":"caption:vid_vh_cyber","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Neon '
                                'Cyber","text_color":"#CFFAFE","icon":{"type":"emoji","data":"⚡"},"background":{"colors":["#091820","#091820"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_vh_cyber.gif?v=20261208lite"}},"border":{"color":"#06B6D4","width":2.0}}},{"overlay_id":"caption:vid_vh_tuyetroi","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đông '
                                'Tuyết '
                                'Rơi","text_color":"#E0F2FE","icon":{"type":"emoji","data":"❄️"},"background":{"colors":["#0C1929","#0C1929"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_vh_tuyetroi.gif?v=20261208lite"}},"border":{"color":"#38BDF8","width":2.0}}},{"overlay_id":"caption:vid_vh_nangluong","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Năng '
                                'Lượng","text_color":"#FFFFFF","icon":{"type":"emoji","data":"☀️"},"background":{"colors":["#1C1408","#1C1408"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_vh_nangluong.gif?v=20261208lite"}},"border":{"color":"#F59E0B","width":2.0}}},{"overlay_id":"caption:vid_vh_timhong","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Tim '
                                'Hồng '
                                'Cute","text_color":"#FCE7F3","icon":{"type":"emoji","data":"💗"},"background":{"colors":["#1F0D18","#1F0D18"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_vh_timhong.gif?v=20261208lite"}},"border":{"color":"#EC4899","width":2.0}}},{"overlay_id":"caption:vid_vh_anhdao","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Hoa '
                                'Anh '
                                'Đào","text_color":"#FCE7F3","icon":{"type":"emoji","data":"🌸"},"background":{"colors":["#230E1C","#230E1C"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_vh_anhdao.gif?v=20261208lite"}},"border":{"color":"#F472B6","width":2.0}}},{"overlay_id":"caption:vid_vh_hoangkim","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Hoàng '
                                'Kim '
                                'VIP","text_color":"#FEF08A","icon":{"type":"emoji","data":"👑"},"background":{"colors":["#1C1917","#1C1917"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_vh_hoangkim.gif?v=20261208lite"}},"border":{"color":"#FACC15","width":2.0}}},{"overlay_id":"caption:vid_vh_rgb","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Cầu '
                                'Vồng '
                                'RGB","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌈"},"background":{"colors":["#111827","#111827"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_vh_rgb.gif?v=20261208lite"}},"border":{"color":"#EF4444","width":2.0}}},{"overlay_id":"caption:vid_vh_cucquang","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Cực '
                                'Quang '
                                'VIP","text_color":"#D1FAE5","icon":{"type":"emoji","data":"✨"},"background":{"colors":["#0A1F1C","#0A1F1C"],"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/vid_vh_cucquang.gif?v=20261208lite"}},"border":{"color":"#10B981","width":2.0}}}]},{"section":"Tạo '
                                'sinh","items":[{"overlay_id":"caption:gen_che_anh","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Chế '
                                'ảnh '
                                'lầy","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🤪"},"background":{"colors":["#EF4444","#EC4899"]}}},{"overlay_id":"caption:gen_tha_thinh","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Thả '
                                'thính '
                                'mượt","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💘"},"background":{"colors":["#A855F7","#EC4899"]}}},{"overlay_id":"caption:gen_cham_diem","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Chấm '
                                'điểm '
                                'gu","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🪩"},"background":{"colors":["#1E293B","#0F172A"]}}},{"overlay_id":"caption:gen_diep_vien","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Điệp '
                                'viên '
                                '007","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🕵️"},"background":{"colors":["#2563EB","#1D4ED8"]}}},{"overlay_id":"caption:gen_review_an","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Review '
                                'đồ '
                                'ăn","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🍜"},"background":{"colors":["#F97316","#EA580C"]}}},{"overlay_id":"caption:gen_boi_vibe","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Bói '
                                'vibe '
                                'ảnh","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🔮"},"background":{"colors":["#7C3AED","#2563EB"]}}}]},{"section":"Tính '
                                'năng đặc '
                                'biệt","items":[{"overlay_id":"caption:nhan_locketgold","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Nhận '
                                'Locket '
                                'Gold","text_color":"#29271D","icon":{"type":"emoji","data":"💛"},"background":{"colors":["#FFE259","#FFA751"],"image_url":"https://manhlocket.click/assets/frames/caption_bg_gold.png","url":"https://manhlocket.click/assets/frames/caption_bg_gold.png"},"link":"https://manhlocket.click/kich-hoat","url":"https://manhlocket.click/kich-hoat","action_url":"https://manhlocket.click/kich-hoat"}},{"overlay_id":"caption:poll_lixi_500k","source":"remote","caption":{"type":"poll","question":"Tết '
                                'này lì xì cho tôi bao nhiêu? 🧧","text":"Tết này lì xì cho tôi bao '
                                'nhiêu? 🧧","options":["500k 💵","Nhiều hơn '
                                '💸"],"icon":{"type":"emoji","data":"🧧"},"background":{"colors":["#008B9E","#D32F2F"],"image_url":"https://manhlocket.click/assets/frames/bg_money_500k.png","url":"https://manhlocket.click/assets/frames/bg_money_500k.png"}}}]},{"section":"🔥 '
                                'Meme Hiệu Ứng '
                                'VIP","items":[{"overlay_id":"caption:gif_meme_chay_pho","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_chay_pho_74269f31a7.gif?v=20261208lite"},"colors":["#EF4444","#EA580C"]}}},{"overlay_id":"caption:gif_meme_nao_lag","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_nao_lag_9f3af5388f.gif?v=20261208lite"},"colors":["#7C3AED","#EC4899"]}}},{"overlay_id":"caption:gif_meme_tong_tai_5k","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_tong_tai_5k_e051e0bacf.gif?v=20261208lite"},"colors":["#D97706","#18181B"]}}},{"overlay_id":"caption:gif_meme_vhs_e_am","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_vhs_e_am_86addd02c8.gif?v=20261208lite"},"colors":["#4C1D95","#111827"]}}},{"overlay_id":"caption:gif_meme_overthinking","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_overthinking_15cdd58f33.gif?v=20261208lite"},"colors":["#F472B6","#FB7185"]}}},{"overlay_id":"caption:gif_meme_lanh_khong_ny","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_lanh_khong_ny_c638d917f2.gif?v=20261208lite"},"colors":["#0284C7","#1D4ED8"]}}},{"overlay_id":"caption:gif_meme_chill_guy","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_chill_guy_11f3c5120b.gif?v=20261208lite"},"colors":["#15803D","#4D7C0F"]}}},{"overlay_id":"caption:gif_meme_tin_hieu_crush","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_tin_hieu_crush_f4b440e31f.gif?v=20261208lite"},"colors":["#06B6D4","#6366F1"]}}},{"overlay_id":"caption:gif_meme_doi_bung","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_doi_bung_5cbf4179a8.gif?v=20261208lite"},"colors":["#F97316","#DB2777"]}}},{"overlay_id":"caption:gif_meme_hien_kho","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_hien_kho_7118efba1f.gif?v=20261208lite"},"colors":["#38BDF8","#F472B6"]}}},{"overlay_id":"caption:gif_meme_hua_ngu_som","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_hua_ngu_som_9c6a840134.gif?v=20261208lite"},"colors":["#7C3AED","#EC4899"]}}},{"overlay_id":"caption:gif_meme_luong_bay_mau","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_meme_luong_bay_mau_01d717d731.gif?v=20261208lite"},"colors":["#D97706","#18181B"]}}}]},{"section":"🔊 '
                                'Caption GIF Có Âm '
                                'Thanh","items":[{"overlay_id":"caption:gif_sound_full_vibes_fm","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_vibes_fm_f24b29bc5f.gif?v=20261208lite"},"colors":["#064E3B","#022C22"]}}},{"overlay_id":"caption:gif_sound_full_love_fm","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀","text_color":"#00000000","background":{"image":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banner_love_fm_2da69aa989.gif?v=20261208lite"},"colors":["#831843","#4C0519"]}}},{"overlay_id":"caption:gif_sound_co_em_cho","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Có '
                                'Em Chờ '
                                '🎀","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_hello_kitty_1_235aa4c342.gif?v=20261208lite"},"background":{"colors":["#DB2777","#E11D48"]}}},{"overlay_id":"caption:gif_sound_tung_ngay_yeu_em","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Từng '
                                'Ngày '
                                'Yêu","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_mochi_peach_cat_1_8e9813d913.gif?v=20261208lite"},"background":{"colors":["#DB2777","#EC4899"]}}},{"overlay_id":"caption:gif_sound_cuoi_thoi","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Cưới '
                                'Thôi '
                                '🔥","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_party_dog_fc9cde927f.gif?v=20261208lite"},"background":{"colors":["#FF416C","#FF4B2B"]}}},{"overlay_id":"caption:gif_sound_greedy","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"greedy '
                                'Slay '
                                '💅","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_cat_dance_c0f4f37013.gif?v=20261208lite"},"background":{"colors":["#9333EA","#EC4899"]}}},{"overlay_id":"caption:gif_sound_em_khong_sai","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Em '
                                'Không '
                                'Sai","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banana-crying-cat_56eeecb2a9.gif?v=20261208lite"},"background":{"colors":["#C2410C","#D97706"]}}},{"overlay_id":"caption:gif_sound_simp_gai_808","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Simp '
                                'Gái '
                                '808","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_oia-uia_801fba74d2.gif?v=20261208lite"},"background":{"colors":["#667EEA","#764BA2"]}}},{"overlay_id":"caption:gif_sound_thang_dien","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Thằng '
                                'Điên '
                                '🌙","text_color":"#E0E7FF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_sleepy_cute_0_23804b6856.gif?v=20261208lite"},"background":{"colors":["#1E1B4B","#4338CA"]}}},{"overlay_id":"caption:gif_sound_bong_hoa_dep_nhat","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Bông '
                                'Hoa '
                                'Đẹp","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_cinnamoroll_0_c34e1c9a30.gif?v=20261208lite"},"background":{"colors":["#3B82F6","#6366F1"]}}}]},{"section":"✨ '
                                'Caption GIF '
                                'Động","items":[{"overlay_id":"caption:gif_oiia_oiia_c5d2d5","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"OIIA '
                                'OIIA","text_color":"#FDE68A","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_oia-uia_801fba74d2.gif?v=20261208lite"},"background":{"colors":["#111827","#4C1D95"]}}},{"overlay_id":"caption:gif_qu_y_l_n_n_i_9df5bb","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Quẩy '
                                'lên ní '
                                'ơi","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_cat_dance_c0f4f37013.gif?v=20261208lite"},"background":{"colors":["#EC4899","#8B5CF6"]}}},{"overlay_id":"caption:gif_l_m_ly_cafe_chill_3ab13a","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Cafe '
                                'chill","text_color":"#FEF3C7","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_cute_coffee_1_5c53feda39.gif?v=20261208lite"},"background":{"colors":["#78350F","#B45309"]}}},{"overlay_id":"caption:gif_kh_c_r_ng_lu_n_98503b","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Khóc '
                                'ròng '
                                'luôn","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_banana-crying-cat_56eeecb2a9.gif?v=20261208lite"},"background":{"colors":["#C2410C","#D97706"]}}},{"overlay_id":"caption:gif_a_g_d_ed8bdd","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Ủa '
                                'gì '
                                'dạ??","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_dog_what_0428a42491.gif?v=20261208lite"},"background":{"colors":["#3B82F6","#1D4ED8"]}}},{"overlay_id":"caption:gif_ngoan_xinh_y_u_dbf6ae","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Ngoan '
                                'xinh '
                                'yêu","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_hello_kitty_1_235aa4c342.gif?v=20261208lite"},"background":{"colors":["#DB2777","#E11D48"]}}},{"overlay_id":"caption:gif_ang_nhai_snack_334ed0","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Nhai '
                                'snack","text_color":"#1F2937","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_cat_cips_a0e0b889bf.gif?v=20261208lite"},"background":{"colors":["#F97316","#FACC15"]}}},{"overlay_id":"caption:gif_laugh_laughing_2b55b4","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Laugh '
                                'Laughing","text_color":"#ffffff","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_100_bb7ed2c4f0.gif?v=20261208lite"},"background":{"colors":["#ff416c","#ff4b2b"]}}},{"overlay_id":"caption:gif_capoo_nh_n_nh_y_b637f4","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Capoo '
                                'nhảy","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_capoo_bounce_56f2c2c926.gif?v=20261208lite"},"background":{"colors":["#38BDF8","#2563EB"]}}},{"overlay_id":"caption:gif_ch_o_bu_i_s_ng_26c0e6","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Chào '
                                'buổi '
                                'sáng","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_cute_coffee_0_82d2ecc8df.gif?v=20261208lite"},"background":{"colors":["#C2410C","#D97706"]}}},{"overlay_id":"caption:gif_shiba_ngoan_hi_n_5dfca2","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Shiba '
                                'ngoan","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_shiba_inu_cute_0_892b2a9560.gif?v=20261208lite"},"background":{"colors":["#B45309","#D97706"]}}},{"overlay_id":"caption:gif_capoo_cute_x_u_af595b","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Capoo '
                                'cute '
                                'xỉu","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_capoo_0_9d636fcfbb.gif?v=20261208lite"},"background":{"colors":["#0369A1","#0284C7"]}}},{"overlay_id":"caption:gif_b_o_ng_4552a9","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Báo '
                                'động '
                                'đỏ","text_color":"#FEF08A","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_cat_alert_68cb996e0c.gif?v=20261208lite"},"background":{"colors":["#DC2626","#7F1D1D"]}}},{"overlay_id":"caption:gif_ng_i_qu_i_e564ab","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Ngại '
                                'quá đi '
                                'à","text_color":"#451A03","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_pikachu_cute_1_c831e2a469.gif?v=20261208lite"},"background":{"colors":["#FACC15","#F59E0B"]}}},{"overlay_id":"caption:gif_th_tim_l_p_l_nh_f03d8a","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Thả '
                                'tim '
                                'nào","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_cute_heart_sparkle_0_aa02a0601b.gif?v=20261208lite"},"background":{"colors":["#FF416C","#FF4B2B"]}}},{"overlay_id":"caption:gif_i_ch_i_hong_6750b4","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Đi '
                                'chơi '
                                'hong?","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_doggy_9c467d6016.gif?v=20261208lite"},"background":{"colors":["#0369A1","#0F766E"]}}},{"overlay_id":"caption:gif_h_t_c_u_r_i_f4dde6","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Hết '
                                'cứu '
                                'rồi","text_color":"#FCA5A5","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_death_122dfd36a4.gif?v=20261208lite"},"background":{"colors":["#18181B","#3F3F46"]}}},{"overlay_id":"caption:gif_party_t_i_b_n_7a7b6d","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Party '
                                'tới '
                                'bến","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_party_dog_fc9cde927f.gif?v=20261208lite"},"background":{"colors":["#A855F7","#EC4899"]}}},{"overlay_id":"caption:gif_kuromi_a_4cfedf","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Kuromi '
                                'ú '
                                'òa","text_color":"#F5D0FE","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_cinnamoroll_0_c34e1c9a30.gif?v=20261208lite"},"background":{"colors":["#4C1D95","#7C3AED"]}}},{"overlay_id":"caption:gif_c_i_x_u_lu_n_1fbe99","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Cười '
                                'xỉu '
                                'luôn","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_catlul_c762d0f639.gif?v=20261208lite"},"background":{"colors":["#10B981","#059669"]}}},{"overlay_id":"caption:gif_bu_n_ng_qu_r_i_ac4621","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Buồn '
                                'ngủ '
                                'quá","text_color":"#E0E7FF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_sleepy_cute_0_23804b6856.gif?v=20261208lite"},"background":{"colors":["#1E1B4B","#312E81"]},"effect":"snow"}},{"overlay_id":"caption:gif_i_tr_s_a_hong_bd16a9","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Trà '
                                'sữa '
                                'hong?","text_color":"#2D142C","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_mochi_peach_cat_1_8e9813d913.gif?v=20261208lite"},"background":{"colors":["#FF9A9E","#FECFEF"]}}},{"overlay_id":"caption:gif_aaa_c_u_t_i_9a85cc","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Áaaa '
                                'cứu '
                                'tôi","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_aaaah-cat_b2f44ad9c1.gif?v=20261208lite"},"background":{"colors":["#EF4444","#B91C1C"]}}},{"overlay_id":"caption:gif_vui_qu_tr_i_i_06983b","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Vui '
                                'quá '
                                'trời","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_happy_sky_a502c17d32.gif?v=20261208lite"},"background":{"colors":["#0284C7","#4F46E5"]}}},{"overlay_id":"caption:gif_nyan_cat_bay_m_u_2aec0c","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Nyan '
                                'Cat '
                                'bay","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_nyan_cat_e8b106bddc.gif?v=20261208lite"},"background":{"colors":["#6366F1","#EC4899"]},"effect":"snow"}},{"overlay_id":"caption:gif_kh_ng_nha_b_e124a8","source":"remote","caption":{"type":"static_content","max_lines":1,"text":"Không '
                                'nha '
                                'bé","text_color":"#FFFFFF","icon":{"type":"image","source":"url","data":"https://manhlocket.click/assets/captions/cap_catno_5a3aeaee17.gif?v=20261208lite"},"background":{"colors":["#374151","#111827"]}}}]}]',
               'overlay_navigator_enabled': 'true',
               'overlay_status_captions': '[{"overlay_id":"caption:poll_lixi_500k","source":"remote","background":{"colors":["#008B9E","#D32F2F"],"image_url":"https://manhlocket.click/assets/frames/bg_money_500k.png?v=20261209opt","url":"https://manhlocket.click/assets/frames/bg_money_500k.png?v=20261209opt"},"icon":{"data":"🧧","type":"emoji"},"max_lines":1,"text":"Tết '
                                          'lì xì tôi: 500k hay nhiều hơn? '
                                          '💸","text_color":"#FFFFFF"},{"background":{"colors":["#B91C1C","#15803D"]},"icon":{"data":"🎄✨","type":"emoji"},"max_lines":1,"text":"Merry '
                                          'Christmas","text_color":"#FFFFFF"},{"background":{"colors":["#B91C1C","#D97706"]},"icon":{"data":"🎅🔔","type":"emoji"},"max_lines":1,"text":"Đi '
                                          'chơi '
                                          'Noel","text_color":"#FFFFFF"},{"background":{"colors":["#1E3A8A","#60A5FA"]},"icon":{"data":"❄️⛄","type":"emoji"},"max_lines":1,"text":"Đêm '
                                          'tuyết '
                                          'rơi","text_color":"#FFFFFF"},{"background":{"colors":["#E11D48","#FB7185"]},"icon":{"data":"🎁💌","type":"emoji"},"max_lines":1,"text":"Ship '
                                          'người '
                                          'yêu","text_color":"#FFFFFF"},{"background":{"colors":["#1E293B","#475569"]},"icon":{"data":"🛌❄️","type":"emoji"},"max_lines":1,"text":"Đắp '
                                          'chăn '
                                          'ngủ","text_color":"#FFFFFF"},{"background":{"colors":["#78350F","#D97706"]},"icon":{"data":"⛪✨","type":"emoji"},"max_lines":1,"text":"Nhà '
                                          'Thờ '
                                          'Lớn","text_color":"#FFFFFF"},{"background":{"colors":["#7C2D12","#B45309"]},"icon":{"data":"☕🍪","type":"emoji"},"max_lines":1,"text":"Cacao '
                                          'nóng","text_color":"#FFFFFF"},{"background":{"colors":["#14532D","#16A34A"]},"icon":{"data":"🦌🔔","type":"emoji"},"max_lines":1,"text":"Tuần '
                                          'lộc '
                                          'cute","text_color":"#FFFFFF"},{"background":{"colors":["#312E81","#6366F1"]},"icon":{"data":"😎🎄","type":"emoji"},"max_lines":1,"text":"Noel '
                                          'FA vui '
                                          'vẻ","text_color":"#FFFFFF"},{"background":{"colors":["#9F1239","#EC4899"]},"icon":{"data":"🎁🎄","type":"emoji"},"max_lines":1,"text":"Chờ '
                                          'quà '
                                          'Noel","text_color":"#FFFFFF"},{"background":{"colors":["#FC466B","#3F5EFB"]},"icon":{"data":"💅✨","type":"emoji"},"max_lines":1,"text":"Đang '
                                          'Slay","text_color":"#FFFFFF"},{"background":{"colors":["#FF416C","#FF4B2B"]},"icon":{"data":"🏃\u200d♂️💨","type":"emoji"},"max_lines":1,"text":"Deadline '
                                          'dí","text_color":"#FFFFFF"},{"background":{"colors":["#00F2FE","#4FACFE"]},"icon":{"data":"⚡️","type":"emoji"},"max_lines":1,"text":"Cyberpunk","text_color":"#000000"},{"background":{"colors":["#FFE259","#FFA751"]},"icon":{"data":"👑","type":"emoji"},"max_lines":1,"text":"Rich '
                                          'Kid","text_color":"#1A1A1A"},{"background":{"colors":["#FF5349","#EB0C00"]},"icon":{"data":"❤️🔥","type":"emoji"},"max_lines":1,"text":"Nhớ '
                                          'người '
                                          'yêu","text_color":"#FFFFFF"},{"background":{"colors":["#FFB3C1","#FF8FAB"]},"icon":{"data":"🌸","type":"emoji"},"max_lines":1,"text":"Em '
                                          'bé","text_color":"#3B0764"},{"background":{"colors":["#0F2027","#203A43"]},"icon":{"data":"🌙","type":"emoji"},"max_lines":1,"text":"2:00 '
                                          'AM","text_color":"#FFFFFF"},{"background":{"colors":["#56AB2F","#A8E063"]},"icon":{"data":"💸","type":"emoji"},"max_lines":1,"text":"Hết '
                                          'tiền","text_color":"#000000"},{"text":"Cái loại trốc '
                                          'tru","text_color":"#0B2545","icon":{"type":"emoji","data":"🐃💨"},"background":{"colors":["#89F7FE","#66A6FF"]},"max_lines":1},{"text":"Đỉnh '
                                          'nóc kịch '
                                          'trần","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🚀🔥"},"background":{"colors":["#FF416C","#8A2387"]},"max_lines":1},{"text":"Đúng '
                                          'nhận sai '
                                          'cãi","text_color":"#1A1A1A","icon":{"type":"emoji","data":"🍉🔮"},"background":{"colors":["#A8FF78","#78FFD6"]},"max_lines":1},{"text":"Cứu '
                                          'ní ní '
                                          'ơi","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🆘🚨"},"background":{"colors":["#ED213A","#93291E"]},"max_lines":1},{"text":"Mai '
                                          'đẹt ti '
                                          'ni","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🫶💖"},"background":{"colors":["#DB2777","#EC4899"]},"max_lines":1},{"text":"Ăn '
                                          'nói xà '
                                          'lơ","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🤡🎪"},"background":{"colors":["#8A2387","#E94057"]},"max_lines":1},{"text":"Mãi '
                                          'mận mãi '
                                          'keo","text_color":"#2C1E00","icon":{"type":"emoji","data":"🥭✨"},"background":{"colors":["#F7971E","#FFD200"]},"max_lines":1},{"text":"Hay '
                                          'ra dẻ quá '
                                          'à","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🙄😒"},"background":{"colors":["#F857A6","#FF5858"]},"max_lines":1},{"text":"Bất '
                                          'ngờ chưa bà '
                                          'già","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎉👵"},"background":{"colors":["#F953C6","#B91D73"]},"max_lines":1},{"text":"Gwenchana","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🥲🎶"},"background":{"colors":["#536976","#292E49"]},"max_lines":1},{"text":"À '
                                          'lôi noọng '
                                          'ơi","text_color":"#FFFFFF","icon":{"type":"emoji","data":"⛰️🎸"},"background":{"colors":["#134E5E","#71B280"]},"max_lines":1},{"text":"Thân '
                                          'chưa mà '
                                          'giỡn","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🤨✋"},"background":{"colors":["#BA8B02","#181818"]},"max_lines":1},{"text":"Hông '
                                          'bé '
                                          'ơi","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🙅\u200d♀️🚫"},"background":{"colors":["#FF416C","#FF4B2B"]},"max_lines":1},{"text":"Còn '
                                          'đúng cái '
                                          'nịt","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💸🎋"},"background":{"colors":["#15803D","#059669"]},"max_lines":1},{"text":"Keo '
                                          'lì tái '
                                          'châu","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🧋💅"},"background":{"colors":["#A16207","#15803D"]},"max_lines":1},{"text":"Tuyệt '
                                          'đối điện '
                                          'ảnh","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎬🎞️"},"background":{"colors":["#141E30","#243B55"]},"max_lines":1},{"text":"Mùa '
                                          'xuân nở '
                                          'hoa","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌸🌱"},"background":{"colors":["#E11D74","#F43F5E"]},"max_lines":1},{"text":"Tết '
                                          'đến rộn '
                                          'ràng","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🧧🧨"},"background":{"colors":["#D31027","#EA384D"]},"max_lines":1},{"text":"Mùa '
                                          'hè rực '
                                          'rỡ","text_color":"#1A1A1A","icon":{"type":"emoji","data":"☀️🏖️"},"background":{"colors":["#F6D365","#FDA085"]},"max_lines":1},{"text":"Vitamin '
                                          'Sea đi '
                                          'biển","text_color":"#002B49","icon":{"type":"emoji","data":"🌊🐬"},"background":{"colors":["#00C9FF","#92FE9D"]},"max_lines":1},{"text":"Mùa '
                                          'thu lá '
                                          'bay","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🍂☕️"},"background":{"colors":["#C2410C","#D97706"]},"max_lines":1},{"text":"Gió '
                                          'thu se '
                                          'lạnh","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🍁🧥"},"background":{"colors":["#9D2E54","#C45B6E"]},"max_lines":1},{"text":"Mùa '
                                          'đông lạnh '
                                          'giá","text_color":"#FFFFFF","icon":{"type":"emoji","data":"❄️🧣"},"background":{"colors":["#3a7bd5","#3a6073"]},"max_lines":1},{"text":"Giáng '
                                          'sinh an '
                                          'lành","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎄🎅"},"background":{"colors":["#0F766E","#059669"]},"max_lines":1},{"text":"Trời '
                                          'đổ cơn '
                                          'mưa","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌧️💧"},"background":{"colors":["#2C3E50","#4CA1AF"]},"max_lines":1},{"text":"Cầu '
                                          'vồng sau '
                                          'mưa","text_color":"#1A1A1A","icon":{"type":"emoji","data":"🌈🌤️"},"background":{"colors":["#FA709A","#FEE140"]},"max_lines":1},{"text":"Ngoan '
                                          'xinh '
                                          'yêu","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎀🧸"},"background":{"colors":["#E11D74","#F43F5E"]},"max_lines":1},{"text":"Em '
                                          'bé của '
                                          'anh","text_color":"#FFFFFF","icon":{"type":"emoji","data":"❤️🥰"},"background":{"colors":["#FF5349","#EB0C00"]},"max_lines":1},{"text":"Xinh '
                                          'gái phát '
                                          'điên","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💅👸"},"background":{"colors":["#E11D48","#F43F5E"]},"max_lines":1},{"text":"Đẹp '
                                          'trai số '
                                          '1","text_color":"#1A1A1A","icon":{"type":"emoji","data":"😎✨"},"background":{"colors":["#F9D423","#FF4E50"]},"max_lines":1},{"text":"Bắt '
                                          'đền đó '
                                          'nha","text_color":"#3B0764","icon":{"type":"emoji","data":"🥺👉👈"},"background":{"colors":["#FFB3C1","#FF8FAB"]},"max_lines":1},{"text":"Yêu '
                                          'em '
                                          '3000","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌹✨"},"background":{"colors":["#ED213A","#93291E"]},"max_lines":1},{"text":"Hôn '
                                          'một cái '
                                          'nà","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💋😘"},"background":{"colors":["#F857A6","#FF5858"]},"max_lines":1},{"text":"Vợ '
                                          'gọi về ăn '
                                          'cơm","text_color":"#1A1A1A","icon":{"type":"emoji","data":"🍲🏃"},"background":{"colors":["#FF8008","#FFC837"]},"max_lines":1},{"text":"Trùm '
                                          'trường mầm '
                                          'non","text_color":"#4A0E2E","icon":{"type":"emoji","data":"🍼👑"},"background":{"colors":["#FFAAA6","#FF85A2"]},"max_lines":1},{"text":"Chỉ '
                                          'yêu mình '
                                          'em","text_color":"#2C1E00","icon":{"type":"emoji","data":"💍💐"},"background":{"colors":["#FFE259","#FFA751"]},"max_lines":1},{"text":"2:00 '
                                          'AM '
                                          'Thoughts","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🌙💭"},"background":{"colors":["#0F2027","#203A43"]},"max_lines":1},{"text":"Đang '
                                          'suy '
                                          'tình","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🥀🌧️"},"background":{"colors":["#2C3E50","#4CA1AF"]},"max_lines":1},{"text":"Overthinking '
                                          'xỉu","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🧠🌀"},"background":{"colors":["#8E2DE2","#4A00E0"]},"max_lines":1},{"text":"Chữa '
                                          'lành tâm '
                                          'hồn","text_color":"#1F3826","icon":{"type":"emoji","data":"🌿🍵"},"background":{"colors":["#D4E7C5","#99BC85"]},"max_lines":1},{"text":"Tâm '
                                          'bất '
                                          'biến","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🧘\u200d♀️✨"},"background":{"colors":["#0F766E","#059669"]},"max_lines":1},{"text":"Sống '
                                          'chậm lại '
                                          'thôi","text_color":"#1A1A1A","icon":{"type":"emoji","data":"🌻🍃"},"background":{"colors":["#56AB2F","#A8E063"]},"max_lines":1},{"text":"Cà '
                                          'phê một '
                                          'mình","text_color":"#FFFFFF","icon":{"type":"emoji","data":"☕️🌧️"},"background":{"colors":["#4B3832","#854442"]},"max_lines":1},{"text":"Buồn '
                                          'ngủ xỉu '
                                          'ngang","text_color":"#FFFFFF","icon":{"type":"emoji","data":"😴💤"},"background":{"colors":["#141E30","#243B55"]},"max_lines":1},{"text":"Hướng '
                                          'nội toàn '
                                          'tập","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🎧🧎\u200d♂️"},"background":{"colors":["#191654","#43C6AC"]},"max_lines":1},{"text":"Deadline '
                                          'dí chạy té '
                                          'khói","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🏃\u200d♂️🔥"},"background":{"colors":["#FF416C","#FF4B2B"]},"max_lines":1},{"text":"Nạn '
                                          'nhân của tư '
                                          'bản","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🫠🩹"},"background":{"colors":["#5C258D","#4389A2"]},"max_lines":1},{"text":"Hết '
                                          'tiền rồi '
                                          'cứu","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💸🆘"},"background":{"colors":["#FF416C","#FF4B2B"]},"max_lines":1},{"text":"Kiếp '
                                          'nạn thứ '
                                          '82","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🧘\u200d♂️🪷"},"background":{"colors":["#C2410C","#D97706"]},"max_lines":1},{"text":"Hết '
                                          'cứu nổi ca '
                                          'này","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💀🪦"},"background":{"colors":["#232526","#000000"]},"max_lines":1},{"text":"Đi '
                                          'làm công ty '
                                          'không","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💼🏢"},"background":{"colors":["#2980B9","#2C3E50"]},"max_lines":1},{"text":"Thứ '
                                          '2 mệt '
                                          'mỏi","text_color":"#FFFFFF","icon":{"type":"emoji","data":"😴📅"},"background":{"colors":["#4B6CB7","#182848"]},"max_lines":1},{"text":"Đi '
                                          'chơi không '
                                          'rủ","text_color":"#FFFFFF","icon":{"type":"emoji","data":"😒🫵"},"background":{"colors":["#3a7bd5","#3a6073"]},"max_lines":1},{"text":"Rich '
                                          'Kid phố '
                                          'cổ","text_color":"#1A1A1A","icon":{"type":"emoji","data":"👑💎"},"background":{"colors":["#FFE259","#FFA751"]},"max_lines":1},{"text":"Billionaire '
                                          'Mindset","text_color":"#2C1E00","icon":{"type":"emoji","data":"🏆💰"},"background":{"colors":["#FFE259","#FFA751"]},"max_lines":1},{"text":"Black '
                                          'Card '
                                          'Member","text_color":"#FFFFFF","icon":{"type":"emoji","data":"💳✨"},"background":{"colors":["#141E30","#243B55"]},"max_lines":1},{"text":"Cyberpunk '
                                          '2077","text_color":"#000000","icon":{"type":"emoji","data":"⚡️👾"},"background":{"colors":["#00F2FE","#4FACFE"]},"max_lines":1},{"text":"Retro '
                                          'Wave '
                                          '80s","text_color":"#FFFFFF","icon":{"type":"emoji","data":"📼🪩"},"background":{"colors":["#FF007F","#7928CA"]},"max_lines":1},{"text":"Hacker '
                                          'mũ '
                                          'trắng","text_color":"#00F2FE","icon":{"type":"emoji","data":"💻🕶️"},"background":{"colors":["#000428","#004e92"]},"max_lines":1},{"text":"AI '
                                          'Robot '
                                          '4.0","text_color":"#FFFFFF","icon":{"type":"emoji","data":"🤖🦾"},"background":{"colors":["#302b63","#24243e"]},"max_lines":1}]',
               'overlays_config': '{"legacy_captions_enabled":true,"send_enabled":true,"view_enabled":true}',
               'overlays_v2_config': '{"suggestions_enabled":true,"logging_enabled":false,"remember_suggestions":false,"fetch_from_server":false}',
               'pad_server_friend_suggestions': 'false',
               'parent_center': 'true',
               'paywall_config': '{"uid":"v4_vietnam_yearly","title":{"en":"Locket '
                                 'Gold","vi":"Locket Gold"},"subtitle":{"en":"Members have so '
                                 'much\\nmore fun on Locket!","vi":"C\\u00e1c th\\u00e0nh '
                                 'vi\\u00ean c\\u00f3 th\\u1ec3 l\\u00e0m '
                                 'nhi\\u1ec1u\\n\\u0111i\\u1ec1u th\\u1eadt vui nh\\u1ed9n '
                                 'tr\\u00ean Locket"},"primary_button_title":{"en":"Upgrade your '
                                 'Locket","vi":"N\\u00e2ng c\\u1ea5p Locket c\\u1ee7a '
                                 'b\\u1ea1n"},"primary_button_icon":"lock.open.fill","dismiss_button_title":{"en":"No '
                                 'thanks!","vi":"Kh\\u00f4ng, c\\u1ea3m '
                                 '\\u01a1n!"},"fade_in_animation":false,"button_container_style":"fade","subscribe_sheet_title":{"en":"Subscribe '
                                 'to\\nLocket Gold","vi":"\\u0110\\u0103ng k\\u00fd '
                                 'g\\u00f3i\\nLocket '
                                 'Gold"},"subscribe_button_title":{"en":"Subscribe","vi":"\\u0110\\u0103ng '
                                 'k\\u00fd g\\u00f3i"},"coming_soon_title":{"en":"Coming '
                                 'soon!","vi":"S\\u1eafp '
                                 'c\\u00f3!"},"coming_soon_subtitle":{"en":"You haven\'t been '
                                 'charged, but you\\u2019ll be the first to know once it\\u2019s '
                                 'ready.","vi":"B\\u1ea1n ch\\u01b0a b\\u1ecb tr\\u1eeb '
                                 'ti\\u1ec1n, nh\\u01b0ng b\\u1ea1n s\\u1ebd '
                                 '\\u0111\\u01b0\\u1ee3c th\\u00f4ng b\\u00e1o \\u0111\\u1ea7u '
                                 'ti\\u00ean sau khi m\\u1ecdi th\\u1ee9 \\u0111\\u00e3 s\\u1eb5n '
                                 's\\u00e0ng."},"compact_profile_banner_title":{"en":"Get Locket '
                                 'Gold","vi":"Th\\u1eed Locket '
                                 'Gold"},"profile_banner_title":{"en":"Locket Gold","vi":"Locket '
                                 'Gold"},"profile_banner_subtitle":{"en":"Unlock the best of '
                                 'Locket","vi":"M\\u1edf kh\\u00f3a c\\u00e1c t\\u00ednh '
                                 'n\\u0103ng t\\u1ed1t nh\\u1ea5t c\\u1ee7a '
                                 'Locket"},"completed_title":{"en":"Welcome to Locket '
                                 'Gold!","vi":"Welcome to Locket '
                                 'Gold!"},"completed_subtitle":{"en":"Ch\\u00fac b\\u1ea1n '
                                 'c\\u00f3 tr\\u1ea3i nghi\\u1ec7m vui v\\u1ebb '
                                 '\\ud83d\\udc95","vi":"Ch\\u00fac b\\u1ea1n c\\u00f3 tr\\u1ea3i '
                                 'nghi\\u1ec7m vui v\\u1ebb '
                                 '\\ud83d\\udc95"},"completed_button_title":{"en":"Xong","vi":"Xong"},"early_access_title":{"en":"Early '
                                 'access!","vi":"Truy c\\u1eadp '
                                 's\\u1edbm!"},"primary_features":[{"emoji":"\\ud83d\\udeab","title":{"en":"Remove '
                                 'ads","vi":"Kh\\u00f4ng c\\u00f3 qu\\u1ea3ng '
                                 'c\\u00e1o!"},"subtitle":{"en":"Never see an ad in '
                                 'History!","vi":"Kh\\u00f4ng bao gi\\u1edd nh\\u00ecn th\\u1ea5y '
                                 'm\\u1ed9t qu\\u1ea3ng c\\u00e1o n\\u00e0o '
                                 'n\\u1eefa"}},{"emoji":"\\ud83c\\udfa5","title":{"en":"Video '
                                 'Lockets","vi":"Video Lockets"},"subtitle":{"en":"Record short '
                                 'video clips!","vi":"Ghi l\\u1ea1i c\\u00e1c video clip '
                                 'ng\\u1eafn!"},"early_access":true},{"emoji":"\\ud83d\\udc40","title":{"en":"Locket '
                                 'views","vi":"L\\u01b0\\u1ee3t xem Locket"},"subtitle":{"en":"See '
                                 'who\'s opened your Lockets","vi":"Xem nh\\u1eefng '
                                 'ng\\u01b0\\u1eddi \\u0111\\u00e3 m\\u1edf Locket c\\u1ee7a '
                                 'b\\u1ea1n"}},{"emoji":"\\ud83c\\udfde\\ufe0f","title":{"en":"Upload '
                                 'from camera roll","vi":"T\\u1ea3i l\\u00ean t\\u1eeb cu\\u1ed9n '
                                 'camera"},"subtitle":{"en":"Share memories from your '
                                 'library","vi":"Chia s\\u1ebb c\\u00e1c k\\u1ef7 ni\\u1ec7m '
                                 't\\u1eeb th\\u01b0 vi\\u1ec7n c\\u1ee7a '
                                 'b\\u1ea1n"}},{"emoji":"\\u2764\\ufe0f\\u200d\\ud83d\\udd25","title":{"en":"Unlimited '
                                 'friends","vi":"Th\\u00eam b\\u1ea1n b\\u00e8 t\\u00f9y '
                                 '\\u00fd"},"subtitle":{"en":"Add as many friends as you\\u2019d '
                                 'like!","vi":"Th\\u00eam bao nhi\\u00eau b\\u1ea1n b\\u00e8 '
                                 't\\u00f9y '
                                 '\\u00fd!"},"early_access":true},{"emoji":"\\ud83d\\udc9b","title":{"en":"Custom '
                                 'app icon","vi":"Bi\\u1ec3u t\\u01b0\\u1ee3ng \\u1ee9ng '
                                 'd\\u1ee5ng t\\u00f9y ch\\u1ec9nh"},"subtitle":{"en":"Decorate '
                                 'your Home Screen","vi":"Trang tr\\u00ed M\\u00e0n h\\u00ecnh '
                                 'ch\\u00ednh c\\u1ee7a '
                                 'b\\u1ea1n"}},{"emoji":"\\ud83d\\udcac","title":{"en":"Send '
                                 'longer captions","vi":"G\\u1eedi ph\\u1ee5 \\u0111\\u1ec1 '
                                 'd\\u00e0i h\\u01a1n"},"subtitle":{"en":"Type even more on your '
                                 'photos!","vi":"\\u0110i\\u1ec1n nhi\\u1ec1u n\\u1ed9i dung '
                                 'h\\u01a1n n\\u1eefa tr\\u00ean c\\u00e1c \\u1ea3nh c\\u1ee7a '
                                 'b\\u1ea1n!"}}],"secondary_features":[{"emoji":"\\ud83c\\udd95","title":{"en":"Early '
                                 'product updates","vi":"Truy c\\u1eadp t\\u00ednh n\\u0103ng '
                                 'm\\u1edbi s\\u1edbm '
                                 'h\\u01a1n"}},{"emoji":"\\ud83c\\udf81","title":{"en":"Monthly '
                                 'feature drops","vi":"Ph\\u00e1t h\\u00e0nh t\\u00ednh n\\u0103ng '
                                 'm\\u1edbi h\\u1eb1ng '
                                 'th\\u00e1ng"}},{"emoji":"\\ud83c\\udfc5","title":{"en":"Membership '
                                 'badge","vi":"Huy hi\\u1ec7u th\\u00e0nh '
                                 'vi\\u00ean"}}],"offering_kind":"prod","plans":[{"title":{"en":"1 '
                                 'Year","vi":"1 '
                                 'n\\u0103m"},"package":"locket_1600_1y"},{"title":{"en":"1 '
                                 'Month","vi":"1 th\\u00e1ng"},"package":"locket_199_1m"}]}',
               'paywall_presentation_config': '{"uid":"paywall_testflight","onboarding":false,"after_sent_moment":false,"on_foreground":false,"interval":2592000,"profile_banner":true}',
               'persist_onboarding_step': 'true',
               'pop_up_survey': 'null',
               'populate_phone_numbers_from_suggest_friends': 'true',
               'privacy_choices_opt_out_description': 'In addition to opting out via the iOS '
                                                      'Settings app, you can use this toggle to '
                                                      'prevent us sharing additional information '
                                                      'for cross-context targeted advertising.\n'
                                                      '\n'
                                                      'This setting applies only to users in '
                                                      'California.',
               'privacy_choices_opt_out_title': 'Opt out of targeted advertising',
               'privacy_choices_setting': 'true',
               'profile_badge_visible': 'true',
               'profile_friends_button': '{ "enabled": true }',
               'profile_menu_v2_enabled': 'true',
               'prominent_find_friends_link_types': '["Messenger","InstagramDirectMessages","Messages","Link"]',
               'prompt_contact_permissions_on_search': 'true',
               'prompt_contacts_on_search': 'false',
               'prompt_friend_request_reengagement': 'false',
               'prompt_notification_permissions_after_friending': 'true',
               'purchases_enabled': 'true',
               'purchases_entitlement': 'Gold',
               'quick_reaction_params': '{"default_reactions":["💛","❤️\u200d🔥","🫶","🥹","🫠","🔥","😭","💀","💅","✨","🫣","🫡"],"suggestions_enabled":true,"time_weight":0.4,"frequency_weight":0.6,"default_bonus_count":12}',
               'reaction_emoji': '["💛","❤️\u200d🔥","🫶","🥹","🫠","🔥","😭","💀","🤡","💅","✨","🫣","🫡","🥳","😍","😂"]',
               'recommend_upgrade_version_pattern_android': '',
               'record_moment_views': 'true',
               'register_live_activity_push_to_start_token': 'true',
               'remotely_enabled_amplitude_events': '["chat_sent_reaction","chat_unsent_message","fetch_user_network_requested","history_affiliate_link_shown","history_cache_validation","history_gold_upsell_shown","journal_calendar_month_loaded","opened_friends","opened_from_widget","opened_history_today","opened_notification","opened_profile_menu","queued_memory_notification","rollcall_began_export_after_post","rollcall_began_friending_after_post","rollcall_began_photo_library_permissions","rollcall_began_picker_onboarding","rollcall_began_picking","rollcall_began_posting","rollcall_began_tag_friend","rollcall_began_tag_onboarding","rollcall_began_welcome","rollcall_commented","rollcall_completed_export_after_post","rollcall_completed_friending_after_post","rollcall_completed_live_activity_preview_onboarding","rollcall_completed_photo_library_permissions","rollcall_completed_picker_onboarding","rollcall_completed_tag_onboarding","rollcall_completed_welcome","rollcall_deleted_comment","rollcall_finished_tag_friend","rollcall_friend_card_shown","rollcall_liked_comment","rollcall_memories_opened","rollcall_opened_add_friends","rollcall_opened_link","rollcall_opened_post_details","rollcall_opened","rollcall_picked_items","rollcall_picked_tag_friend","rollcall_post_deleted","rollcall_post_failed","rollcall_post_reported","rollcall_posted","rollcall_reacted","rollcall_reported_comment","rollcall_shared_export","rollcall_skipped_picking","rollcall_started_live_activity","sent_conversation_message","sent_image","sent_reaction","viewed_reaction","time_travel_rewind_v2_shared_export","history_ad_video_resumed","history_ad_video_paused","history_ad_video_reached_first_quartile","history_ad_video_reached_midpoint","history_ad_video_reached_third_quartile","history_ad_video_completed","camera_filter_promo_shown","chat_moderation_alert_shown","chat_moderation_alert_action_selected","history_app_promo_shown","history_app_promo_opened_link","ios_metric_kit_daily","ios_metric_kit_messaging","camera_start_duration","app_launch_to_camera_ready","photo_capture_performance","photo_preview_outcome"]',
               'reply_prototype_enabled': 'true',
               'report_problem_suggestions': '[{"uid":"widget_not_updating","title":{"en":"My '
                                             "Locket widget isn't "
                                             'updating"},"help_center_url":"https://help.locket.com/en/articles/5859739-my-locket-widget-isn-t-updating"},{"uid":"issues_adding_friends","title":{"en":"Issues '
                                             'adding '
                                             'friends"},"help_center_url":"https://help.locket.com/en/articles/5859741-issues-adding-friends"},{"uid":"widget_not_appearing","title":{"en":"Can\'t '
                                             'add the '
                                             'widget"},"help_center_url":"https://help.locket.com/en/articles/5859709-locket-doesn-t-appear-when-i-try-to-add-the-widget"},{"uid":"camera_not_working","title":{"en":"My '
                                             "camera isn't "
                                             'working"},"help_center_url":"https://help.locket.com/en/articles/7914993-my-camera-is-not-working-and-i-can-t-take-pictures"},{"uid":"photos_missing","title":{"en":"Where '
                                             'did my photos '
                                             'go?"},"help_center_url":"https://help.locket.com/en/articles/7915000-where-did-my-photos-go"},{"uid":"restore_streak","title":{"en":"How '
                                             'do I restore my '
                                             'streak?"},"help_center_url":"https://help.locket.com/en/articles/14189020-how-do-i-restore-my-locket-streak"},{"uid":"see_more","title":{"en":"See '
                                             'more..."},"help_center_url":"https://help.locket.com/"}]',
               'request_att_permission': 'true',
               'resolve_dynamic_links_as_cloud_function': 'true',
               'rollcall_badge_refresh_config': '{   "ttl": {     "sunday": 0,     "monday": '
                                                '7200,     "tuesday": 7200   },   "disabled_days": '
                                                '[     "wednesday",     "thursday",     '
                                                '"friday",     "saturday"   ] }',
               'rollcall_banner_config': '{"display_mode":"active","start_at":"2025-12-14T05:00:00Z","end_at":"2025-12-14T17:00:00Z","recurring_schedule":{"start_day":"sunday","start_time":{"hour":5,"minute":0},"end_day":"sunday","end_time":{"hour":17,"minute":0},"time_zone":"UTC"}}',
               'rollcall_banner_treatment': 'image_stack',
               'rollcall_banner_v2_config': 'null',
               'rollcall_comment_actions': 'true',
               'rollcall_confirm_skip_tagging': 'true',
               'rollcall_enabled': 'true',
               'rollcall_friend_card_display_config': '{"weights":{"new_users_shuffle_friends":0.2,"shuffle_friend_suggestions":0.15,"new_users":0.15,"smart_invite_suggestions":0.5}}',
               'rollcall_invite_link_config': '{"variant":5000,"body":{"en":"Wanna do '
                                              'this?"},"title":{"en":"Add me on Rollcall '
                                              '📣"},"description":{"en":"Weekly photo dumps with '
                                              'all your best '
                                              'friends"},"image":{"en":"en"},"reengagement_body":{"en":"Wanna '
                                              'do '
                                              'this?"},"exclude_url_from_body":false,"link_preview_variant":6,"download_url":"https://locketcamera.com/rollcall"}',
               'rollcall_invite_link_preview_style': 'spread',
               'rollcall_live_activity_config': '{"empty_previews_by_default":true}',
               'rollcall_profile_button': 'true',
               'rollcall_profile_memories_config': '{   "share_previews": true,   "reactions": '
                                                   'true,   "current_week_placeholder": true }',
               'rollcall_profile_memories_enabled': 'true',
               'rollcall_prompt_export_after_share': 'true',
               'rollcall_share_templates': '{"templates":["bold","pop_off","stacking","full_screen","shadow_box","collage","pop_collage"],"random_order":true}',
               'rollcall_tag_app_clip_message_config': '{"body":"Tagged you in my '
                                                       'Rollcall!","description":"Weekly photo '
                                                       'dumps with all your best '
                                                       'friends","title":"See the '
                                                       'pics!","download_url":"https://locket.camera/rc_tag"}',
               'rollcall_tag_friend_sheet_config': '{"enabled":true,"suggestion_mode":"none"}',
               'rollcall_tag_message_config': '{"body":"Tagged you in my '
                                              'Rollcall!","description":"Weekly photo dumps with '
                                              'all your best friends","title":"Tap to see the '
                                              'photos!","download_url":"https://locket.camera/rollcall_tag"}',
               'rollcall_tap_to_tag_enabled': 'true',
               'safety_center': 'true',
               'sentry_error_filter': '{\n'
                                      '  "HeliumError.downloadFailed": 0.05,\n'
                                      '  "notLoggedIn": 0.01,\n'
                                      '  "You don\'t have access to this moment": 0.01,\n'
                                      '  "You don\\\\\'t have access to this moment": 0.01,\n'
                                      '  "Please sign in": 0.01,\n'
                                      '  "Moment doesn\\\\\'t exist": 0.01,\n'
                                      '  "Error marking reaction as viewed": 0.01,\n'
                                      '  "Unable to send friend request": 0.01,\n'
                                      '  "A friend request with from the user with this uid was '
                                      'not found": 0.01,\n'
                                      '  "Too many requests": 0.01,\n'
                                      '  "Not a friend": 0.01,\n'
                                      '  "Download marked as failed because of invalid response '
                                      'status code 403": 0.01,\n'
                                      '  "Download marked as failed because of invalid response '
                                      'status code 404": 0.01,\n'
                                      '  "Image url is blacklisted": 0.01,\n'
                                      '  "\\"NSLocalizedDescription\\": \\"Unauthenticated\\"": '
                                      '0.01,\n'
                                      '  "\\"NSLocalizedDescription\\": \\"INTERNAL\\"": 0.001,\n'
                                      '  "Image data is nil": 0.01,\n'
                                      '  "CurrentUserClientError.noUserExists": 0.01,\n'
                                      '  "com.apple.ActivityKit.ActivityAuthorization: denied": '
                                      '0.01,\n'
                                      '  "Source is not authorized": 0\n'
                                      '}',
               'sentry_network_tracing': 'true',
               'sentry_performance_tracking': 'false',
               'sentry_profiles_sample_rate': '0',
               'sentry_sample_rate': '0.01',
               'sentry_trace_sample_rate': '0',
               'server_driven_phone_auth': 'true',
               'server_friend_suggestions': 'true',
               'set_client_data_enabled': 'true',
               'set_notification_token_function': 'true',
               'settings_instagram_url': 'https://www.instagram.com/locketcameravn/',
               'settings_tiktok_url': 'https://tiktok.com/@locketcameravn',
               'share_history_config': '{"prompt_enabled": false, "fetching_enabled": true}',
               'share_history_prompt_enabled': 'false',
               'show_all_contacts': 'true',
               'show_friend_limit_on_cam': 'false',
               'show_friend_suggestions_by_default': 'true',
               'show_invite_button_title': 'False',
               'show_invite_suggestions': 'true',
               'show_no_friends_bottom_sheet': 'false',
               'sign_up_prompt_friend_request_reengagement': 'false',
               'signup_allow_skip_add_friends': 'true',
               'signup_custom_profile_picture': 'true',
               'signup_max_friends_count': '9999',
               'signup_method_config': 'phoneOnly',
               'signup_show_invite_button_title': 'False',
               'signup_survey': 'null',
               'signup_use_counting_header': 'true',
               'signup_use_rotating_subtitle': '["best friends", "so ❤️", "siblings 👧\u200d👦"]',
               'smart_friend_suggestions': '0',
               'smart_suggestions_contact_prompt_retry_interval': '1209600',
               'soft_friend_limit_threshold_count': '9999',
               'storage_bucket': 'gs://locket-img',
               'storage_bucket_video': 'gs://locket-video',
               'streak_config': '{"enabled":true,"widget_streak_style":"hourglass_spinning","minimum_display_count":0,"calendar_minimum_streak_visualization_count":1,"widget_streak_visibility_setting_enabled":true, '
                                '"minimum_recovery_count": 3}',
               'streak_fetch_delay_count_upper_bound': '20',
               'streak_reminders': 'true',
               'support_v2': 'true',
               'time_travel_rewind_v2_enabled': 'true',
               'time_travel_rewind_v2_share_templates': '{   "templates": [     '
                                                        '"rounded_square",     "grid_collage",     '
                                                        '"cutout_collage",     '
                                                        '"rounded_square_bold",     '
                                                        '"wall_calendar"   ],   "random_order": '
                                                        'false }',
               'timestamp_based_history_fetches': 'true',
               'typing_indicators_enabled': 'true',
               'unsend_message_enabled': 'true',
               'update_contacts_permission_ui': '0',
               'upload_main': 'false',
               'upload_main_image_quality': '0.6',
               'upload_main_image_size': '1440',
               'upload_thumbnail_image_quality': '0.8',
               'upload_thumbnail_image_size': '1020',
               'upload_use_heif_main': 'false',
               'upload_use_heif_thumbnail': 'false',
               'upload_use_webp_main': 'false',
               'upload_use_webp_thumbnail': 'true',
               'upsell_features': '{"app_icon_picker":true,"camera_roll":true,"camera_theme":true,"locket_views":true,"remove_ads":true,"custom_widget_frames":true,"camera_viewfinder_controls":true,"camera_styles":true,"retro_cameras":true,"cameras":true}',
               'use_custom_invite_link_interstitial': 'true',
               'use_device_check_for_app_check': 'true',
               'use_directed_invite_links': 'false',
               'use_doc_dir_for_image_cache': 'true',
               'use_invite_links_for_temp_users': 'false',
               'use_thumbnails_for_sharing': 'true',
               'use_thumbnails_in_timeline': 'true',
               'user_cache_max_age_sec': '691200',
               'user_data_export_enabled': 'true',
               'v2_refresh': 'true',
               'video_contest_config': 'null',
               'video_upload_cache_control': 'public, max-age=604800',
               'widget_auth_fix': 'true',
               'widget_auth_fix_2': 'true',
               'widget_badge_enabled': 'true',
               'widget_badge_v2': 'true',
               'widget_frame_event': '{"uid":"daily_frame_g_u_1793762579053_20261216","url":"https://manhlocket.click/assets/frames/frame_g_u_1793762579053.webp","placement":"above","use_local_time_zone":true,"start_at":"2024-01-01T00:00:00","end_at":"2099-01-01T00:00:00"}',
               'widget_indicator_duration': '100001',
               'widget_last_sent_indicator': 'false',
               'widget_rewind_event': '{"uid":"rewind_2026","override_monthly_schedule":"2026-12","account_creation_before":"2026-10-30T00:00:00Z","start_at":"2026-12-17T00:00:00","end_at":"2027-01-01T00:00:00","banner_end_at":"2027-01-01T00:00:00","prefetch_moments":true,"fetch_mode":"monthly_sample_2026","playback_config":{"title":"Rewind '
                                      '2026","sticker_text":"Locket '
                                      'Rewind","absolute_start_date":"2026-01-01T00:00:00Z","absolute_end_date":"2026-12-01T00:00:00Z","prompt_save":true,"prompt_share_options":false,"countdown":true,"campaign":"rewind_2026","style":"rewind_2026","rank_moments":true},"widget_config":{"title":"Rewind '
                                      '2026"}}',
               'widget_stale_state_duration': '604800',
               'widget_stale_state_enabled': 'false',
               'widget_sync_token_reload_mode': 'clearTokenNever',
               'zoom_enabled': 'true',
               'camera_microphone_enabled': 'true',
               'microphone_enabled': 'true',
               'video_sound_enabled': 'true',
               'video_max_duration': '60.0',
               'max_video_duration': '60.0',
               'longer_video_enabled': 'true',
               'longer_videos_enabled': 'true',
               'internal_camera_roll_video_upload_enabled': 'true',
               'synced_widget_frame': '{"uid":"daily_frame_g_u_1793762579053_20261216","url":"https://manhlocket.click/assets/frames/frame_g_u_1793762579053.webp","placement":"above","use_local_time_zone":true,"start_at":"2024-01-01T00:00:00","end_at":"2099-01-01T00:00:00"}',
               'last_synced_widget_frame_event': 'daily_frame_g_u_1793762579053_20261216',
               'widget_frame_event_enabled': 'true',
               'widget_frame_enabled': 'true',
               'widget_frame_events_enabled': 'true',
               'widget_frame_event_profile_menu': 'true',
               'widget_frame_events_profile_menu': 'true',
               'widget_frame_profile_menu': 'true',
               'widget_frame_event_toggle_enabled': 'true',
               'widget_frame_events_toggle_enabled': 'true',
               'widget_frame_event_toggle': 'true',
               'widget_frame_events_toggle': 'true',
               'show_widget_frame_event_toggle': 'true',
               'show_widget_frame_events_toggle': 'true',
               'widget_frame_events_can_disable': 'true',
               'widget_frame_events_allow_disable': 'true',
               'widget_frame_event_show_in_profile': 'true',
               'single_friend_widget_enabled': 'true',
               'crush_widget_enabled': 'true',
               'widget_looping_mode': 'always',
               'widget_looping_style': 'bounce',
               'qr_code_config': '{"profile_enabled":true,"scanning_enabled":true}',
               'testflight_mode': 'true',
               'history_ads_debug_menu': 'true',
               'send_to_self_only_mode': 'always_enabled',
               'unlimited_max_friend_count': '9999',
               'groups_user_limit': '100',
               'group_scrapbook_config': '{"enabled": true, "locked_state_enabled": false, '
                                         '"moment_limit": 999}',
               'camera_roll_video_max_duration': '60.0',
               'camera_roll_video_max_file_size': '26214400',
               'camera_roll_max_video_duration': '60.0',
               'gallery_video_max_duration': '60',
               'gallery_video_max_size_bytes': '26214400',
               'upload_max_file_size': '26214400',
               'upload_max_video_size_bytes': '60.0',
               'custom_widget_frames_enabled': 'true',
               'custom_widget_frames_unlocked': 'true',
               'widget_frame_events_disabled': 'false',
               'android_user_data_export_enabled': 'true',
               'blocked_users_cached_sync_enabled': 'true',
               'fan_send_to_celebrities': '["uhUEbupVZeh3aVdaBJO5wTDk28L2"]',
               'firestore_cache_max_size': '838860800',
               'firestore_refresh_v2': 'true',
               'flag_14': '502',
               'flag_16': '1193902718',
               'flag_8': '29',
               'history_ads_floor_price': '0.03',
               'history_ads_floor_price_att': '0.03',
               'history_ads_floor_price_config': '{"native_price":0,"static_price":0.04,"video_price":0.02}',
               'history_ads_floor_price_config_att': '{"native_price":0,"static_price":0.08,"video_price":0.02}',
               'history_ads_prefetch_mode': 'instant',
               'image_fetch_amplitude_logging': '1',
               'image_fetch_google_analytics_logging': 'true',
               'journal_activity_bar_enabled': 'true',
               'journal_holidays': '[{"name":"Christmas","icon_url":"https://public.locketcamera.com/locket-public/journal_calendar_assets/holiday_indicators/christmas_indicator%403x.png","date_appearing":{"day":25,"month":12}},{"name":"Halloween","icon_url":"https://public.locketcamera.com/locket-public/journal_calendar_assets/holiday_indicators/halloween_indicator%403x.png","date_appearing":{"day":31,"month":10}},{"name":"St. '
                                   "Patrick's "
                                   'Day","icon_url":"https://public.locketcamera.com/locket-public/journal_calendar_assets/holiday_indicators/st_patricks_indicator%403x.png","date_appearing":{"day":17,"month":3}},{"name":"Valentine\'s '
                                   'Day","icon_url":"https://public.locketcamera.com/locket-public/journal_calendar_assets/holiday_indicators/valentines_indicator%403x.png","date_appearing":{"day":14,"month":2}}]',
               'journal_settings': '{"debug_menu_enabled":false,"focus_animation":false,"compact_header":true,"friends_button":false,"reverse_scroll_direction":false,"streak_visualization":true,"streak_visualization_style":"gradient","streak_header_minimum_count":0,"streak_visualization_minimum_count":2,"overlay_indicators":{"location":false,"music":true,"static_content":true,"weather":true}}',
               'keychain_access_retries': 'true',
               'live_activity_onboarding': 'true',
               'live_activity_onboarding_variant': 'friending',
               'lunar_new_year_app_icon_enabled': 'true',
               'refresh_interval': '0',
               'sentry_enabled_breadcrumb_categories': '["HistoryManager","OverlayNavigatorView","conversation.messages","conversation.groups","conversation.datasource"]',
               'sentry_max_breadcrumbs': '1000',
               'widget_stale_subtitle': 'to see new pics!',
               'friend_qr_code': 'true',
               'friend_qr_code_enabled': 'true',
               'friend_qr': 'true',
               'friend_qr_enabled': 'true',
               'profile_qr_code': 'true',
               'profile_qr_code_enabled': 'true',
               'profile_qr': 'true',
               'profile_qr_enabled': 'true',
               'qr_code': 'true',
               'qr_code_enabled': 'true',
               'user_profile_qr': 'true',
               'user_profile_qr_enabled': 'true',
               'user_qr_code': 'true',
               'user_qr_code_enabled': 'true',
               'qr_invite': 'true',
               'qr_invite_enabled': 'true',
               'qr_code_friend_invite': 'true',
               'qr_code_friend_invite_enabled': 'true',
               'share_sheet_qr_code': 'true',
               'share_sheet_qr_code_enabled': 'true',
               'show_friend_qr_code': 'true',
               'show_qr_code': 'true',
               'friend_invite_qr_code': 'true',
               'friend_invite_qr_code_enabled': 'true',
               'friend_requests_qr_code': 'true',
               'friend_requests_qr_code_enabled': 'true',
               'add_friends_qr_code': 'true',
               'add_friends_qr_code_enabled': 'true',
               'qr_scanner': 'true',
               'qr_scanner_enabled': 'true',
               'audience_selector_enabled': 'true',
               'audience_selector': 'true',
               'send_to_individual_enabled': 'true',
               'send_to_individual': 'true',
               'direct_sharing_enabled': 'true',
               'direct_sharing': 'true',
               'best_friends_enabled': 'true',
               'close_friends_enabled': 'true',
               'close_friends': 'true',
               'privacy_mode_enabled': 'true',
               'private_sharing_enabled': 'true',
               'individual_sharing_enabled': 'true',
               'custom_audience_enabled': 'true',
               'recipient_selection_enabled': 'true',
               'friend_groups_enabled': 'true',
               'custom_widget_frames': 'enabled',
               'holiday_theme_enabled': 'true',
               'holiday_theme_profile_menu': 'true',
               'holiday_theme_toggle_enabled': 'true',
               'holiday_theme_toggle': 'true',
               'festive_theme_enabled': 'true',
               'festive_theme_profile_menu': 'true',
               'festive_theme_toggle_enabled': 'true',
               'festive_theme_toggle': 'true',
               'seasonal_theme_enabled': 'true',
               'seasonal_theme_profile_menu': 'true',
               'seasonal_theme_toggle_enabled': 'true',
               'event_theme_enabled': 'true',
               'event_theme_profile_menu': 'true',
               'event_theme_toggle_enabled': 'true',
               'live_photos_capture_enabled': 'true',
               'live_photos_viewing_enabled': 'true',
               'live_photos_enabled': 'true',
               'gold_max_duration': '60.0',
               'goldMaxDuration': '60.0',
               'profile_badge': 'true',
               'profile_badge_enabled': 'true',
               'gold_badge_profile_menu': 'true',
               'gold_since_badge': 'true',
               'gold_since_badge_enabled': 'true',
               'gold_since': 'true',
               'gold_since_enabled': 'true',
               'show_gold_since': 'true',
               'gold_member_since': 'true',
               'gold_member_since_enabled': 'true',
               'locket_gold_badge': 'true',
               'locket_gold_badge_small': 'true',
               'profile_gold_badge': 'true',
               'profile_gold_card': 'true',
               'gold_membership_card': 'true',
               'gold_card': 'true',
               'gold_membership': 'true',
               'gold_member': 'true',
               'star_sign_caption_image_url': 'https://storage.googleapis.com/locket-public/overlays/star_signs',
               'camera_filters_enabled': 'true',
               'camera_filter_sheet_enabled': 'true',
               'custom_filters_enabled': 'true',
               'camera_config': '{"gold_max_duration":60.0,"goldMaxDuration":60.0,"max_duration":60.0,"maxDuration":60.0,"ultra_wide":true,"ultraWide":true,"volume_button":true,"volumeButton":true,"flash_button":true,"telephoto":true,"lanczos":true,"quality_mbps":0.7,"qualityMbps":0.7,"filters":true,"effects":true,"styles":true,"camera_styles":true,"cameraStyles":true,"presets":true,"looks":true,"lenses":true,"modes":true,"cameras":true,"vhs":true,"film":true,"retro":true,"vintage":true,"analog":true,"disposable":true,"digicam":true,"ccd":true,"luts":true,"live_filters":true,"liveFilters":true,"color_filters":true,"colorFilters":true,"viewfinder_controls":true,"viewfinderControls":true,"camera_picker":true,"cameraPicker":true,"timer":true,"microphone":true,"expand":true}',
               'camera_volume_button_enabled': 'true',
               'longer_camera_roll_videos_enabled': 'true',
               'camera_roll_video_upload_enabled': 'true',
               'camera_roll_video_enabled': 'true',
               'emoji_reaction_numeric_text_transition_enabled': 'true',
               'flag_20': '1660639567',
               'overlay_holiday_captions': '[{"start_at":"2024-01-01T00:00:00","end_at":"2099-01-01T23:59:00","overlay_id":"caption:poll_lixi_500k","source":"remote","caption":{"type":"static_content","text":"🧧 '
                                           'Tết lì xì tôi: 500k hay nhiều hơn? '
                                           '💸","text_color":"#FFFFFF","max_lines":1,"icon":{"type":"emoji","data":"🧧"},"background":{"colors":["#008B9E","#D32F2F"],"image_url":"https://manhlocket.click/assets/frames/bg_money_500k.png?v=20261209opt","url":"https://manhlocket.click/assets/frames/bg_money_500k.png?v=20261209opt"}}},{"start_at":"2026-10-31T00:00:00","end_at":"2026-11-01T00:00:00","overlay_id":"caption:halloween_2026","source":"remote","caption":{"background":{"colors":["#150804","#C8540D"]},"icon":{"data":"🎃","type":"emoji"},"max_lines":1,"text":"Halloween","text_color":"#FFB182","type":"static_content"}},{"start_at":"2026-11-03T00:00:00","end_at":"2026-11-04T00:00:00","overlay_id":"caption:election_day_vote_2026","source":"remote","caption":{"background":{"colors":["#3B5BDB","#E64980"]},"icon":{"data":"🇺🇸","type":"emoji"},"max_lines":1,"text":"VOTE","text_color":"#FFFFFF","type":"static_content"},"region":["US"]},{"start_at":"2026-11-03T00:00:00","end_at":"2026-11-04T00:00:00","overlay_id":"caption:election_day_i_voted_2026","source":"remote","caption":{"background":{"colors":["#FFFFFF","#BBC3DD"]},"icon":{"data":"🗳️","type":"emoji"},"max_lines":1,"text":"I '
                                           'voted!","text_color":"#000000","type":"static_content"},"region":["US"]},{"start_at":"2026-11-08T00:00:00","end_at":"2026-11-09T00:00:00","overlay_id":"caption:diwali_2026","source":"remote","caption":{"background":{"colors":["#FD8205","#FED78B"]},"icon":{"data":"🪔","type":"emoji"},"max_lines":1,"text":"Diwali","text_color":"#731B0D","type":"static_content"},"region":["US"]},{"start_at":"2026-11-11T00:00:00","end_at":"2026-11-12T00:00:00","overlay_id":"caption:veterans_day_2026","source":"remote","caption":{"background":{"colors":["#FFFBF8","#E6DDD8"]},"icon":{"data":"🇺🇸","type":"emoji"},"max_lines":1,"text":"Thank '
                                           'You '
                                           'Veterans","text_color":"#2C5E8F","type":"static_content"},"region":["US"]},{"start_at":"2026-11-26T00:00:00","end_at":"2026-11-27T00:00:00","overlay_id":"caption:thanksgiving_2026","source":"remote","caption":{"background":{"colors":["#92400E","#78350F"]},"icon":{"data":"🦃","type":"emoji"},"max_lines":1,"text":"Happy '
                                           'Thanksgiving!","text_color":"#FFFFFF","type":"static_content"},"region":["US"]},{"start_at":"2026-11-27T00:00:00","end_at":"2026-11-28T00:00:00","overlay_id":"caption:black_friday_2026","source":"remote","caption":{"background":{"colors":["#1A1A1A","#454545"]},"icon":{"data":"🛍️","type":"emoji"},"max_lines":1,"text":"Black '
                                           'Friday","text_color":"#FFFFFF","type":"static_content"},"region":["US"]},{"start_at":"2026-12-04T00:00:00","end_at":"2026-12-13T00:00:00","overlay_id":"caption:hanukkah_2026","source":"remote","caption":{"background":{"colors":["#2539B6","#4862F7"]},"icon":{"data":"🕎","type":"emoji"},"max_lines":1,"text":"Happy '
                                           'Hanukkah!","text_color":"#FFFFFF","type":"static_content"},"region":["US"]},{"start_at":"2026-12-24T00:00:00","end_at":"2026-12-25T00:00:00","overlay_id":"caption:christmas_eve_2026","source":"remote","caption":{"background":{"colors":["#2FA85F","#176B3A"]},"icon":{"data":"🕯️","type":"emoji"},"max_lines":1,"text":"Christmas '
                                           'Eve","text_color":"#FFFFFF","type":"static_content"},"region":["US"]},{"start_at":"2026-12-24T00:00:00","end_at":"2026-12-25T00:00:00","overlay_id":"caption:christmas_eve_2026","source":"remote","caption":{"background":{"colors":["#2FA85F","#176B3A"]},"icon":{"data":"🕯️","type":"emoji"},"max_lines":1,"text":"Giáng '
                                           'sinh an lành","localized_text":{"en":"Giáng sinh an '
                                           'lành","vn":"Giáng sinh an '
                                           'lành"},"text_color":"#FFFFFF","type":"static_content"},"region":["VN"]},{"start_at":"2026-12-25T00:00:00","end_at":"2026-12-26T00:00:00","overlay_id":"caption:christmas_day_2026","source":"remote","caption":{"background":{"colors":["#E53935","#A81818"]},"icon":{"data":"🎄","type":"emoji"},"max_lines":1,"text":"Merry '
                                           'Christmas!","text_color":"#FFFFFF","type":"static_content"},"region":["US"]},{"start_at":"2026-12-25T00:00:00","end_at":"2026-12-26T00:00:00","overlay_id":"caption:christmas_day_2026","source":"remote","caption":{"background":{"colors":["#E53935","#A81818"]},"icon":{"data":"🎄","type":"emoji"},"max_lines":1,"text":"Giáng '
                                           'sinh an lành","localized_text":{"en":"Giáng sinh an '
                                           'lành","vn":"Giáng sinh an '
                                           'lành"},"text_color":"#FFFFFF","type":"static_content"},"region":["VN"]},{"start_at":"2026-12-31T22:00:00","end_at":"2027-01-01T23:59:00","overlay_id":"caption:new_years_eve_2026","source":"remote","caption":{"background":{"colors":["#FFC64B","#FFEDBF"]},"icon":{"data":"🥂","type":"emoji"},"max_lines":1,"text":"New '
                                           'Year\'s Eve","localized_text":{"en":"New Year\'s '
                                           'Eve","vi":"Xin chào '
                                           '2027!"},"text_color":"#643F00","type":"static_content"}},{"start_at":"2027-01-01T00:00:00","end_at":"2027-01-01T23:59:00","overlay_id":"caption:new_years_day_2027","source":"remote","caption":{"background":{"colors":["#3B00EC","#823FFF"]},"icon":{"data":"💫","type":"emoji"},"max_lines":1,"text":"Happy '
                                           'New Year!","localized_text":{"en":"Happy New '
                                           'Year!","vi":"Xin chào '
                                           '2027!"},"text_color":"#FFFFFF","type":"static_content"}},{"start_at":"2027-01-01T00:00:00","end_at":"2027-01-01T23:59:00","overlay_id":"caption:new_years_day_2027_alternate","source":"remote","caption":{"background":{"colors":["#FF0062","#FF783F"]},"max_lines":1,"text":"2027","text_color":"#FFFFFF","type":"static_content"}}]',
               'rollcall_memories_streaks_enabled': 'true',
               'third_party_sdk_urls': '{}',
               'widget_rewind_monthly_schedule': '{   "opens_hours_before_month_turn": 24,   '
                                                 '"closes_hours_after_month_turn": 24,   '
                                                 '"time_zone": "current",   "event_id_template": '
                                                 '"rewind_monthly_#month#_#year#",   '
                                                 '"prefetch_moments": false,   "playback_config": '
                                                 '{     "countdown": true   } }',
               'flag_2': '101',
               'change_password_enabled': 'true',
               'review_caption_location_enabled': 'true',
               'history_activity_reply_enabled': 'true',
               'screenshot_history_sharing_enabled': 'true',
               'chat_hyperlink_enabled_mode': 'official',
               'flag_13': '1001',
               'extension_logging_enabled': 'true',
               'widget_error_logging': 'true',
               'reply_moment_photo_enabled': 'true',
               'fpr_disabled_android_versions': '',
               'fpr_disabled_ios_versions': '',
               'fpr_disabled_web_versions': '',
               'fpr_enabled': 'true',
               'fpr_experiment_app_start_ttid': 'true',
               'fpr_log_endpoint_url': 'https://firebaselogging.googleapis.com/v0cc/log?format=json_proto',
               'fpr_log_source': '462',
               'fpr_log_transport_android_percent': '100.0',
               'fpr_log_transport_ios_percent': '100.0',
               'fpr_log_transport_key': 'AIzaSyCx80ru6-RXeTi3GvqkFsMVyMf-vpgIoVw',
               'fpr_rl_network_request_event_count_bg': '70',
               'fpr_rl_network_request_event_count_fg': '700',
               'fpr_rl_time_limit_sec': '600',
               'fpr_rl_trace_event_count_bg': '30',
               'fpr_rl_trace_event_count_fg': '300',
               'fpr_session_gauge_cpu_capture_frequency_bg_ms': '0',
               'fpr_session_gauge_cpu_capture_frequency_fg_ms': '100',
               'fpr_session_gauge_memory_capture_frequency_bg_ms': '0',
               'fpr_session_gauge_memory_capture_frequency_fg_ms': '100',
               'fpr_session_max_length_min': '240',
               'fpr_vc_fragment_sampling_rate': '0.1',
               'fpr_vc_network_request_sampling_rate': '0.1093025864893615',
               'fpr_vc_session_sampling_rate': '7.555379227769296E-276',
               'fpr_vc_trace_sampling_rate': '1.0',
               'max_friends': '999999',
               'unlimited_friends': 'enabled',
               'is_unlimited_friends': 'true',
               'can_add_friends': 'true',
               'add_friends_unlimited': 'true',
               'paywall_invite_friends_block_contac': 'false',
               'gold_subscription_override': 'true',
               'unlimited_friends_prompt_config': '{"minimum_friends_count":0,"show":false}',
               'qr_code_discovery_tooltips_enabled': 'true',
               'save_qr_profile_menu': 'true',
               'celebrity_vip_qr_redemption_enabled': 'true',
               'liquid_glass_navigation_enabled': 'true',
               'calendar_metrics_banner_enabled': 'true',
               'recipient_picker_add_friend_mode': 'always_enabled',
               'fan_send_to_celebrity': 'always_enabled',
               'private_moment_enabled': 'true',
               'private_moments_enabled': 'true',
               'can_create_friends_posting': 'true',
               'friends_posting_enabled': 'true',
               'audience_selection_enabled': 'true',
               'post_audience_selection_enabled': 'true',
               'testflight': 'true',
               'is_testflight': 'true',
               'test_flight_purchase_override_enabled': 'true',
               'audio_session_deactivation_enabled': 'true',
               'longer_video': 'true',
               'longerVideo': 'true',
               'video': 'true',
               'android_overlay_dynamic_captions': '["standard", "poll", "location", "weather", '
                                                   '"time", "color_palette", "review", "music", '
                                                   '"streak", "star_sign", "party_time", '
                                                   '"locket_count", "good_morning", "goodnight", '
                                                   '"ootd", "miss_you", "custom", '
                                                   '"poll_lixi_500k", "breaking_news", "quote", '
                                                   '"link", "song_recognition", '
                                                   '"music_recognition", "shazam", '
                                                   '"identify_song", "generative", "ai_caption"]',
               'ios_overlay_items_enabled': '["standard", "poll", "color_palette", "review", '
                                            '"music", "location", "weather", "time", "streak", '
                                            '"star_sign", "party_time", "locket_count", '
                                            '"good_morning", "goodnight", "ootd", "miss_you", '
                                            '"custom", "phunu_2010", "halloween_2026", '
                                            '"nhan_locketgold", "poll_lixi_500k", "breaking_news", '
                                            '"quote", "link", "song_recognition", '
                                            '"music_recognition", "shazam", "identify_song", '
                                            '"generative", "ai_caption", "custom_link", "url", '
                                            '"hyperlink", "web_link", "add_link", "link_caption", '
                                            '"identify_music", "recognize_song", '
                                            '"recognize_music", "music_shazam", "shazam_music", '
                                            '"listen"]',
               'overlay_items_enabled': '["standard", "poll", "color_palette", "review", "music", '
                                        '"location", "weather", "time", "streak", "star_sign", '
                                        '"party_time", "locket_count", "good_morning", '
                                        '"goodnight", "ootd", "miss_you", "custom", "phunu_2010", '
                                        '"halloween_2026", "nhan_locketgold", "poll_lixi_500k", '
                                        '"breaking_news", "quote", "link", "song_recognition", '
                                        '"music_recognition", "shazam", "identify_song", '
                                        '"generative", "ai_caption", "custom_link", "url", '
                                        '"hyperlink", "web_link", "add_link", "link_caption", '
                                        '"identify_music", "recognize_song", "recognize_music", '
                                        '"music_shazam", "shazam_music", "listen"]',
               'legacy_captions_enabled': 'true',
               'widget_frame_event_max_images': '5',
               'always_show_widget_in_full_color': 'true',
               'camera_roll_max_duration': '60.0',
               'camera_roll_duration': '60.0',
               'video_trim_max_duration': '60.0',
               'trim_max_duration': '60.0',
               'quality_mbps': '0.7',
               'qualityMbps': '0.7',
               'video_quality_mbps': '0.7',
               'camera_quality_mbps': '0.7',
               'camera_roll_quality_mbps': '0.7',
               'video_bitrate': '700000',
               'bitrate': '700000',
               'rollcall_live_activity_enabled': 'true',
               'rollcall_live_activity_background_retry_enabled': 'true',
               'rollcall_comment_replies': 'true',
               'rollcall_preupload_enabled': 'true',
               'rollcall_profile_invite_tap_enabled': 'true',
               'rollcall_prominent_skip_enabled': 'true',
               'rollcall_history_dedup_enabled': 'true',
               'rollcall_tag_friend_mode': 'auto',
               'camera_filter_fetch_cache_max_age_seconds': '0',
               'feature_gates_override': '{"camera_viewfinder_controls":"enabled","camera_styles":"enabled","camera_style":"enabled","camera_styles_v2":"enabled","camera_style_picker":"enabled","camera_styles_picker":"enabled","camera_presets":"enabled","camera_preset":"enabled","camera_looks":"enabled","camera_look":"enabled","camera_lenses":"enabled","camera_lens":"enabled","camera_modes":"enabled","camera_mode":"enabled","camera_effects":"enabled","camera_effect":"enabled","camera_luts":"enabled","camera_lut":"enabled","camera_shaders":"enabled","metal_camera_styles":"enabled","metal_filters":"enabled","retro_cameras":"enabled","retro_camera":"enabled","vintage_cameras":"enabled","vintage_camera":"enabled","analog_cameras":"enabled","analog_camera":"enabled","film_cameras":"enabled","film_camera":"enabled","film_filters":"enabled","film_styles":"enabled","film_presets":"enabled","film_looks":"enabled","disposable_camera":"enabled","disposable_cameras":"enabled","vhs_camera":"enabled","camcorder":"enabled","digicam":"enabled","ccd_camera":"enabled","cameras":"enabled","custom_cameras":"enabled","camera_picker":"enabled","camera_switcher":"enabled","camera_selector":"enabled","camera_drawer":"enabled","camera_bar":"enabled","camera_tray":"enabled","camera_carousel":"enabled","camera_packs":"enabled","camera_pack":"enabled","live_camera_filters":"enabled","live_filters":"enabled","realtime_filters":"enabled","color_filters":"enabled","photo_filters":"enabled","photographic_styles":"enabled","camera_filters_v2":"enabled","viewfinder_filters":"enabled","viewfinder_styles":"enabled","camera_viewfinder_styles":"enabled","can_create_friends_posting":"enabled","friends_posting":"enabled","reply_moment_photo":"enabled","photo_reply":"enabled","direct_message_camera":"enabled"}',
               'history_undo_send_enabled': 'true',
               'memory_share_enabled': 'true',
               'caption_interaction_tips_enabled': 'true',
               'onboarding_group_chat_invite': 'true',
               'username_suggestions_enabled': 'true',
               'android_camera_config': '{   "video": {     "resolution": "HD_16_9",     '
                                        '"preview_width": 1280,     "preview_height": 720,     '
                                        '"output_size": 720   },   "photo": {},   '
                                        '"capture_method": "takeSnapshot",   '
                                        '"take_photo_api_levels": {     "min": 34   },   '
                                        '"exposure_bias_video": 0,   "shutter_sound": "off" }',
               'parent_center_url': 'https://locket.com/parents',
               'rewarded_referral_rule_url': 'https://help.locket.com/articles/18178302',
               'history_friend_card_rollback': 'false',
               'history_friend_card_source': 'legacy',
               'direct_message_camera_enabled': 'true',
               'photo_reply_enabled': 'true',
               'flag_26': '1906522803',
               'flag_27': '2',
               'flag_31': '1441718218',
               'flag_35': '1135793158',
               'flag_36': '1251976027',
               'flag_40': '1386174938',
               'camera_viewfinder_controls_enabled': 'true',
               'camera_styles_enabled': 'true',
               'camera_style_enabled': 'true',
               'camera_styles_v2_enabled': 'true',
               'camera_style_picker_enabled': 'true',
               'camera_styles_picker_enabled': 'true',
               'camera_presets_enabled': 'true',
               'camera_preset_enabled': 'true',
               'camera_looks_enabled': 'true',
               'camera_look_enabled': 'true',
               'camera_lenses_enabled': 'true',
               'camera_lens_enabled': 'true',
               'camera_modes_enabled': 'true',
               'camera_mode_enabled': 'true',
               'camera_effects_enabled': 'true',
               'camera_effect_enabled': 'true',
               'camera_luts_enabled': 'true',
               'camera_lut_enabled': 'true',
               'camera_shaders_enabled': 'true',
               'metal_camera_styles_enabled': 'true',
               'metal_filters_enabled': 'true',
               'retro_cameras_enabled': 'true',
               'retro_camera_enabled': 'true',
               'vintage_cameras_enabled': 'true',
               'vintage_camera_enabled': 'true',
               'analog_cameras_enabled': 'true',
               'analog_camera_enabled': 'true',
               'film_cameras_enabled': 'true',
               'film_camera_enabled': 'true',
               'film_filters_enabled': 'true',
               'film_styles_enabled': 'true',
               'film_presets_enabled': 'true',
               'film_looks_enabled': 'true',
               'disposable_camera_enabled': 'true',
               'disposable_cameras_enabled': 'true',
               'vhs_camera_enabled': 'true',
               'camcorder_enabled': 'true',
               'digicam_enabled': 'true',
               'ccd_camera_enabled': 'true',
               'cameras_enabled': 'true',
               'custom_cameras_enabled': 'true',
               'camera_picker_enabled': 'true',
               'camera_switcher_enabled': 'true',
               'camera_selector_enabled': 'true',
               'camera_drawer_enabled': 'true',
               'camera_bar_enabled': 'true',
               'camera_tray_enabled': 'true',
               'camera_carousel_enabled': 'true',
               'camera_packs_enabled': 'true',
               'camera_pack_enabled': 'true',
               'live_camera_filters_enabled': 'true',
               'live_filters_enabled': 'true',
               'realtime_filters_enabled': 'true',
               'color_filters_enabled': 'true',
               'photo_filters_enabled': 'true',
               'photographic_styles_enabled': 'true',
               'camera_filters_v2_enabled': 'true',
               'viewfinder_filters_enabled': 'true',
               'viewfinder_styles_enabled': 'true',
               'camera_viewfinder_styles_enabled': 'true',
               'vhs_enabled': 'true',
               'camera_styles_config': '{"enabled":true}',
               'camera_style_config': '{"enabled":true}',
               'camera_presets_config': '{"enabled":true}',
               'camera_looks_config': '{"enabled":true}',
               'camera_lenses_config': '{"enabled":true}',
               'camera_modes_config': '{"enabled":true}',
               'camera_effects_config': '{"enabled":true}',
               'retro_cameras_config': '{"enabled":true}',
               'film_cameras_config': '{"enabled":true}',
               'cameras_config': '{"enabled":true}',
               'camera_picker_config': '{"enabled":true}',
               'live_filters_config': '{"enabled":true}',
               'camera_viewfinder_controls_config': '{"enabled":true}',
               'quote_caption_enabled': 'true',
               'breaking_news_caption_enabled': 'true',
               'song_recognition_caption_enabled': 'true',
               'music_recognition_caption_enabled': 'true',
               'shazam_caption_enabled': 'true',
               'generative_captions_enabled': 'true',
               'link_caption_enabled': 'true',
               'link_captions_enabled': 'true',
               'caption_link_enabled': 'true',
               'custom_link_caption_enabled': 'true',
               'link_overlay_enabled': 'true',
               'url_caption_enabled': 'true',
               'music_recognition_enabled': 'true',
               'song_recognition_enabled': 'true',
               'shazam_enabled': 'true',
               'music_caption_shazam_enabled': 'true',
               'music_caption_recognition_enabled': 'true',
               'audio_recognition_enabled': 'true',
               'flag_43': '1796066190',
               'flag_17': '5101',
               'camera_rear_photo_framing_fix_enabled': 'true',
               'flag_42': '1329470830',
               'camera_styles_premium': '[]',
               'android_music_caption_send_enabled': 'false',
               'flag_44': '1678825856',
               'overlay_carousel_scroll_loop_enabled': 'true',
               'flag_33': '1858684096',
               'paywall_gold_friends_enabled': 'false',
               'paywall_highlight_upsell_enabled': 'false',
               'profile_gold_banner_features_enabled': 'false',
               'flag_41': '1028057199',
               'history_activity_long_press_replay_enabled': 'false',
               'android_flag_11': '0',
               'android_history_ads_early_render_enabled': 'false',
               'flag_50': '1674174518',
               'rewind_2026_predictions': '{   "predictions": {     "en": [       "{topFriend} '
                                          'will give you advice in April… you should '
                                          'listen!",       "Someone you and {topFriend} know will '
                                          'pleasantly surprise you.",       "Someone you and '
                                          '{bottomFriend} both know will get famous.",       '
                                          '"{topFriend} will have their big break.",       '
                                          '"{bottomFriend} and you will go on an unexpected '
                                          'adventure.",       "{topFriend} owes you a '
                                          'matcha.",       "{topFriend} owes you a boba.",       '
                                          '"This is your sign for you and {topFriend} to go on a '
                                          'shopping spree.",       "You and {topFriend} will '
                                          'finally finish that show you started.",       '
                                          '"{topFriend} will finally send over the photos they '
                                          'took of you.",       "{topFriend} will get you into a '
                                          'new hobby.",       "{topFriend} will teach you a new '
                                          'trick.",       "{topFriend} owes you a latte.",       '
                                          '"This is your sign for you and {bottomFriend} to have a '
                                          'movie night.",       "{topFriend} will remember '
                                          'something you forgot you told them.",       '
                                          '"{bottomFriend} will finally react to your '
                                          'Locket.",       "You and {topFriend} will accidentally '
                                          'start a new inside joke.",       "You and {topFriend} '
                                          'will finally get a cute photo together.",       "This '
                                          'is your sign to get brunch with {bottomFriend}.",       '
                                          '"You and {topFriend} will host something together this '
                                          'year.",       "You and {topFriend} will go on a trip '
                                          'together.",       "You’ll run into {bottomFriend} '
                                          'somewhere unexpected."     ],     "es": [       '
                                          '"{topFriend} te dará un consejo en abril… ¡hazle '
                                          'caso!",       "Alguien que tú y {topFriend} conocen te '
                                          'dará una grata sorpresa.",       "Alguien que tú y '
                                          '{bottomFriend} conocen saltará a la fama.",       '
                                          '"{topFriend} tendrá su gran oportunidad.",       '
                                          '"{bottomFriend} y tú vivirán una aventura '
                                          'inesperada.",       "{topFriend} te debe un '
                                          'matcha.",       "{topFriend} te debe un té de '
                                          'burbujas.",       "Tómalo como una señal para irte de '
                                          'compras con {topFriend}.",       "{topFriend} y tú por '
                                          'fin terminarán la serie que empezaron.",       '
                                          '"{topFriend} por fin te enviará las fotos que te '
                                          'tomó.",       "{topFriend} hará que te aficiones a algo '
                                          'nuevo.",       "{topFriend} te enseñará un truco '
                                          'nuevo.",       "{topFriend} te debe un café '
                                          'latte.",       "Esta es la señal que tú y '
                                          '{bottomFriend} esperaban para hacer una noche de '
                                          'películas.",       "{topFriend} recordará algo que ni '
                                          'te acordabas de haberle contado.",       '
                                          '"{bottomFriend} por fin reaccionará a tu '
                                          'Locket.",       "Sin querer, tú y {topFriend} '
                                          'inventarán una nueva broma que solo ustedes '
                                          'entenderán.",       "Tú y {topFriend} por fin se '
                                          'tomarán una foto bonita juntos.",       "Esta es tu '
                                          'señal para ir a un brunch con {bottomFriend}.",       '
                                          '"Este año, tú y {topFriend} organizarán algo '
                                          'juntos.",       "Tú y {topFriend} se irán de viaje '
                                          'juntos.",       "Te encontrarás con {bottomFriend} '
                                          'donde menos te lo esperas."     ],     "fr": [       '
                                          '"{topFriend} va te donner un conseil en avril… écoute '
                                          'bien !",       "Une connaissance que tu as en commun '
                                          'avec {topFriend} te réserve une belle surprise.",       '
                                          '"Une connaissance que tu as en commun avec '
                                          '{bottomFriend} va devenir célèbre.",       "{topFriend} '
                                          'va enfin avoir sa grande chance.",       '
                                          '"{bottomFriend} et toi allez vivre une aventure '
                                          'inattendue.",       "{topFriend} te doit un '
                                          'matcha.",       "{topFriend} te doit un bubble '
                                          'tea.",       "C’est le signe que tu attendais pour '
                                          'aller dévaliser les boutiques avec {topFriend}.",       '
                                          '"Avec {topFriend}, tu vas enfin finir cette série que '
                                          'vous aviez commencée.",       "{topFriend} va enfin '
                                          't’envoyer les photos prises de toi.",       '
                                          '"{topFriend} va te faire découvrir une nouvelle '
                                          'passion.",       "{topFriend} va t’apprendre une '
                                          'nouvelle astuce.",       "{topFriend} te doit un '
                                          'latte.",       "C’est le signe qu’il vous fallait pour '
                                          'organiser une soirée ciné, à toi et à '
                                          '{bottomFriend}.",       "{topFriend} se souviendra de '
                                          'quelque chose que tu avais oublié de lui avoir '
                                          'raconté.",       "{bottomFriend} va enfin réagir à ton '
                                          'Locket.",       "Avec {topFriend}, vous allez inventer '
                                          'sans le vouloir une nouvelle blague que vous seuls '
                                          'comprendrez.",       "Avec {topFriend}, vous allez '
                                          'enfin avoir une jolie photo de vous deux.",       '
                                          '"C’est le signe qu’il te fallait pour aller bruncher '
                                          'avec {bottomFriend}.",       "Cette année, tu vas '
                                          'organiser quelque chose avec {topFriend}.",       "Tu '
                                          'vas partir en voyage avec {topFriend}.",       "Tu vas '
                                          'croiser {bottomFriend} là où tu t’y attends le '
                                          'moins."     ],     "id": [       "{topFriend} akan '
                                          'memberimu saran di bulan April… dengarkan, ya!",       '
                                          '"Seseorang yang kamu dan {topFriend} kenal akan '
                                          'memberimu kejutan menyenangkan.",       "Seseorang yang '
                                          'kamu dan {bottomFriend} sama-sama kenal akan jadi '
                                          'terkenal.",       "{topFriend} akan mendapat kesempatan '
                                          'besar.",       "{bottomFriend} dan kamu akan menjalani '
                                          'petualangan tak terduga.",       "{topFriend} masih '
                                          'harus mentraktirmu matcha.",       "{topFriend} masih '
                                          'harus mentraktirmu boba.",       "Ini tandanya kamu dan '
                                          '{topFriend} harus pergi belanja sepuasnya.",       '
                                          '"Kamu dan {topFriend} akhirnya akan menamatkan serial '
                                          'yang kalian mulai tonton.",       "{topFriend} akhirnya '
                                          'akan mengirim foto-fotomu yang diambilnya.",       '
                                          '"{topFriend} akan membuatmu tertarik pada hobi '
                                          'baru.",       "{topFriend} akan mengajarimu trik '
                                          'baru.",       "{topFriend} masih utang satu latte ke '
                                          'kamu.",       "Ini tandanya kamu dan {bottomFriend} '
                                          'harus bikin acara nonton film bareng.",       '
                                          '"{topFriend} bakal ingat sesuatu yang kamu sendiri lupa '
                                          'pernah ceritakan.",       "{bottomFriend} akhirnya '
                                          'bakal kasih reaksi ke Locket-mu.",       "Tanpa '
                                          'sengaja, kamu dan {topFriend} bakal punya candaan baru '
                                          'yang cuma kalian berdua pahami.",       "Kamu dan '
                                          '{topFriend} akhirnya bakal punya foto bareng yang '
                                          'gemas.",       "Ini tandanya kamu harus ajak '
                                          '{bottomFriend} makan brunch.",       "Tahun ini kamu '
                                          'dan {topFriend} bakal jadi tuan rumah sebuah acara '
                                          'bareng.",       "Kamu dan {topFriend} bakal pergi '
                                          'liburan bareng.",       "Kamu bakal ketemu '
                                          '{bottomFriend} di tempat yang nggak kamu sangka."     '
                                          '],     "ja": [       '
                                          '"4月に{topFriend}がアドバイスをくれるよ…聞いておいて！",       '
                                          '"あなたと{topFriend}の共通の知り合いが、うれしいサプライズをくれるよ。",       '
                                          '"あなたと{bottomFriend}の共通の知り合いが有名になるよ。",       '
                                          '"{topFriend}に大きなチャンスが巡ってくるよ。",       '
                                          '"{bottomFriend}とあなたは思いがけない冒険に出かけるよ。",       '
                                          '"{topFriend}に抹茶を一杯おごってもらおう。",       '
                                          '"{topFriend}にタピオカドリンクをおごってもらおう。",       '
                                          '"これは{topFriend}と思いっきり買い物に行く合図だよ。",       '
                                          '"{topFriend}と一緒に見始めたあのドラマ、ついに最後まで見るよ。",       '
                                          '"{topFriend}が撮ってくれたあなたの写真が、ついに届くよ。",       '
                                          '"{topFriend}が新しい趣味の楽しさを教えてくれるよ。",       '
                                          '"{topFriend}が新しい裏技を教えてくれるよ。",       '
                                          '"{topFriend}にラテを一杯おごってもらえるよ。",       '
                                          '"今こそ{bottomFriend}と映画を観て過ごす夜を計画してみて。",       '
                                          '"話したことすら忘れていたのに、{topFriend}はちゃんと覚えているよ。",       '
                                          '"ついに{bottomFriend}があなたのLocketにリアクションしてくれるよ。",       '
                                          '"{topFriend}と何気なく交わしたひと言が、ふたりだけの新しいお決まりのネタになるよ。",       '
                                          '"{topFriend}と、ついにかわいいツーショットが撮れるよ。",       '
                                          '"今こそ{bottomFriend}をブランチに誘ってみて。",       '
                                          '"今年は{topFriend}と一緒に何かの集まりを開くことになるよ。",       '
                                          '"{topFriend}と一緒に旅行に出かけるよ。",       '
                                          '"思いがけない場所で{bottomFriend}にばったり会うよ。"     ],     "ko": '
                                          '[       "4월에 {topFriend} 님이 조언을 해 줄 거예요… 귀 기울여 '
                                          '보세요!",       "당신과 {topFriend} 님이 함께 아는 사람이 기분 좋은 깜짝 선물을 '
                                          '안겨 줄 거예요.",       "당신과 {bottomFriend} 님이 함께 아는 사람이 유명해질 '
                                          '거예요.",       "{topFriend} 님에게 큰 기회가 찾아올 거예요.",       '
                                          '"{bottomFriend} 님과 뜻밖의 모험을 떠나게 될 거예요.",       '
                                          '"{topFriend} 님이 말차 한 잔 사 줄 차례예요.",       "{topFriend} '
                                          '님이 버블티 한 잔 사 줄 차례예요.",       "{topFriend} 님과 신나게 쇼핑하러 '
                                          '가라는 신호예요.",       "{topFriend} 님과 함께 보기 시작한 그 시리즈를 드디어 '
                                          '끝까지 보게 될 거예요.",       "{topFriend} 님이 찍어 준 당신의 사진을 드디어 '
                                          '보내 줄 거예요.",       "{topFriend} 님 덕분에 새로운 취미에 빠지게 될 '
                                          '거예요.",       "{topFriend} 님이 새로운 요령을 알려 줄 거예요.",       '
                                          '"{topFriend} 님이 라테 한 잔을 사 줄 차례예요.",       '
                                          '"{bottomFriend} 님과 함께 영화 보는 밤을 계획해 보라는 신호예요.",       '
                                          '"말해 줬다는 사실조차 잊고 있던 이야기를 {topFriend} 님은 기억하고 있을 '
                                          '거예요.",       "{bottomFriend} 님이 드디어 내 Locket에 반응을 보낼 '
                                          '거예요.",       "{topFriend} 님과 어쩌다 둘만 통하는 새 농담이 생길 '
                                          '거예요.",       "{topFriend} 님과 드디어 귀여운 투샷을 건질 '
                                          '거예요.",       "{bottomFriend} 님과 브런치를 먹으러 가 보라는 '
                                          '신호예요.",       "올해는 {topFriend} 님과 함께 모임을 열게 될 '
                                          '거예요.",       "{topFriend} 님과 함께 여행을 떠날 거예요.",       '
                                          '"뜻밖의 장소에서 {bottomFriend} 님을 마주칠 거예요."     ],     '
                                          '"pt-BR": [       "{topFriend} vai te dar um conselho em '
                                          'abril… vale a pena ouvir!",       "Alguém que você e '
                                          '{topFriend} conhecem vai te surpreender de um jeito '
                                          'bom.",       "Alguém que você e {bottomFriend} conhecem '
                                          'vai ganhar fama.",       "{topFriend} vai ter a grande '
                                          'chance que esperava.",       "{bottomFriend} e você vão '
                                          'viver uma aventura inesperada.",       "{topFriend} te '
                                          'deve um matcha.",       "{topFriend} te deve um bubble '
                                          'tea.",       "Este é o sinal para você e {topFriend} '
                                          'caírem nas compras.",       "Você e {topFriend} '
                                          'finalmente vão terminar aquela série que '
                                          'começaram.",       "{topFriend} finalmente vai te '
                                          'mandar as fotos que tirou de você.",       "{topFriend} '
                                          'vai te apresentar um novo hobby que você vai '
                                          'adorar.",       "{topFriend} vai te ensinar um truque '
                                          'novo.",       "{topFriend} te deve um latte.",       '
                                          '"Esse é o sinal que faltava pra você e {bottomFriend} '
                                          'fazerem uma noite de cinema.",       "{topFriend} vai '
                                          'lembrar de algo que você até esqueceu que tinha '
                                          'contado.",       "{bottomFriend} finalmente vai reagir '
                                          'ao seu Locket.",       "Você e {topFriend} vão inventar '
                                          'sem querer uma piada que só vocês entendem.",       '
                                          '"Você e {topFriend} finalmente vão conseguir uma foto '
                                          'fofa de vocês dois.",       "Esse é o sinal que faltava '
                                          'pra você chamar {bottomFriend} pra um brunch.",       '
                                          '"Este ano, você e {topFriend} vão organizar alguma '
                                          'coisa juntos.",       "Você e {topFriend} vão viajar '
                                          'juntos.",       "Você vai encontrar {bottomFriend} onde '
                                          'menos espera."     ],     "vi": [       "Tháng Tư này, '
                                          '{topFriend} sẽ cho bạn một lời khuyên… nhớ lắng nghe '
                                          'nhé!",       "Một người mà bạn và {topFriend} quen sẽ '
                                          'mang đến cho bạn một bất ngờ thú vị.",       "Một người '
                                          'mà cả bạn và {bottomFriend} đều quen sẽ trở nên nổi '
                                          'tiếng.",       "Cơ hội lớn sẽ đến với '
                                          '{topFriend}.",       "{bottomFriend} và bạn sẽ cùng '
                                          'bước vào một cuộc phiêu lưu bất ngờ.",       '
                                          '"{topFriend} nợ bạn một ly matcha.",       "{topFriend} '
                                          'nợ bạn một ly trà sữa trân châu.",       "Đây là tín '
                                          'hiệu để bạn và {topFriend} rủ nhau đi mua sắm thỏa '
                                          'thích.",       "Bạn và {topFriend} cuối cùng cũng sẽ '
                                          'xem hết bộ phim dài tập mà hai người đã bắt đầu xem '
                                          'cùng nhau.",       "Cuối cùng {topFriend} cũng sẽ gửi '
                                          'cho bạn những bức ảnh đã chụp bạn.",       "{topFriend} '
                                          'sẽ khiến bạn mê một sở thích mới.",       "{topFriend} '
                                          'sẽ chỉ bạn một mẹo mới.",       "{topFriend} nợ bạn một '
                                          'ly latte.",       "Đây là dấu hiệu để bạn và '
                                          '{bottomFriend} dành một buổi tối xem phim cùng '
                                          'nhau.",       "{topFriend} sẽ nhớ một chuyện mà chính '
                                          'bạn cũng quên mất là mình từng kể.",       "Cuối cùng '
                                          '{bottomFriend} cũng sẽ react Locket của bạn.",       '
                                          '"Bạn và {topFriend} sẽ vô tình nghĩ ra một câu đùa mới '
                                          'mà chỉ hai bạn mới hiểu.",       "Cuối cùng bạn và '
                                          '{topFriend} cũng sẽ có một tấm ảnh chụp chung thật dễ '
                                          'thương.",       "Đây là dấu hiệu để bạn rủ '
                                          '{bottomFriend} đi ăn trưa.",       "Năm nay, bạn và '
                                          '{topFriend} sẽ cùng đứng ra tổ chức một buổi gặp '
                                          'mặt.",       "Bạn và {topFriend} sẽ đi du lịch cùng '
                                          'nhau.",       "Bạn sẽ tình cờ gặp {bottomFriend} ở một '
                                          'nơi không ngờ tới."     ]   } }',
               'all_filters_free': 'true',
               'all_filters_unlocked': 'true',
               'allows_custom_filters': 'true',
               'camera_filter': 'true',
               'camera_filter_enabled': 'true',
               'camera_filter_free': 'true',
               'camera_filter_gold': 'false',
               'camera_filter_gold_upsell': 'false',
               'camera_filter_lock': 'false',
               'camera_filter_locked': 'false',
               'camera_filter_paywall': 'false',
               'camera_filter_requires_gold': 'false',
               'camera_filter_sheet': 'true',
               'camera_filter_sheet_upsell': 'false',
               'camera_filter_unlocked': 'true',
               'camera_filter_upsell': 'false',
               'camera_filter_viewer': 'true',
               'camera_filter_viewer_enabled': 'true',
               'camera_filters': 'true',
               'camera_filters_free': 'true',
               'camera_filters_sheet': 'true',
               'camera_filters_sheet_enabled': 'true',
               'camera_filters_unlocked': 'true',
               'camera_filters_upsell': 'false',
               'enable_camera_filter': 'true',
               'filter_paywall_enabled': 'false',
               'unlock_camera_filter': 'true',
               'gold_badge': 'true',
               'gold_badge_enabled': 'true',
               'gold_badge_default': 'true',
               'gold_badge_default_enabled': 'true',
               'default_gold_badge_enabled': 'true',
               'profile_gold_badge_enabled': 'true',
               'badge_enabled': 'true',
               'gold_profile_badge': 'true',
               'user_badge_enabled': 'true',
               'gold_badge_toggle': 'true',
               'gold_badge_toggle_enabled': 'true',
               'show_gold_badge_toggle': 'true',
               'profile_badge_toggle': 'true',
               'profile_badge_toggle_enabled': 'true',
               'show_profile_badge_toggle': 'true',
               'locket_gold_badge_toggle': 'true',
               'locket_gold_badge_toggle_enabled': 'true',
               'show_locket_gold_badge_toggle': 'true',
               'badge_toggle': 'true',
               'badge_toggle_enabled': 'true',
               'show_badge_toggle': 'true',
               'profile_gold_badge_toggle': 'true',
               'profile_gold_badge_toggle_enabled': 'true',
               'badge_default': 'true',
               'badge_default_enabled': 'true',
               'default_badge_enabled': 'true',
               'gold_badge_default_state': 'true',
               'badge_default_state': 'true',
               'gold_badge_state': 'true',
               'badge_state': 'true',
               'ios_gold_subscription_override': 'true',
               'video_duration': '60.0',
               'max_video_length': '60.0',
               'max_video_length_seconds': '60.0',
               'video_length_seconds': '60.0',
               'longer_video_max_duration': '60.0',
               'force_upgrade_version_pattern': '',
               'force_upgrade_version_pattern_ios': '',
               'force_update_title': '',
               'force_update_message': '',
               'camera_filter_config': '{"showFilterButton": true, "allowsCustomFilters": true, '
                                       '"referenceImageAttachmentEnabled": true, "sheetEnabled": '
                                       'true, "openSheetImmediately": true, "pickerFilters": '
                                       '["frame_wrapped_2026"], "sheetFilters": [{"title": {"en": '
                                       '"Quà Tặng Hàng Ngày", "vi": "Quà Tặng Hàng Ngày"}, '
                                       '"filterIds": ["frame_wrapped_2026"], "requiresGold": '
                                       'false, "isGold": false, "unlocked": true, "isUnlocked": '
                                       'true, "free": true}], "remoteFilters": [{"id": '
                                       '"frame_wrapped_2026", "uid": "frame_wrapped_2026", "name": '
                                       '"Tổng Kết Locket 2026 🔥", "group": "Quà Tặng Hàng Ngày", '
                                       '"category": "Quà Tặng Hàng Ngày", "tintColor": "#FFCE38", '
                                       '"colors": ["#FFCE38", "#FF7E18"], "captureButtonColors": '
                                       '["#FFCE38", "#FF7E18"], "textColor": "#FFFFFF", "style": '
                                       '"cutout", "filterType": "cutout", "type": "frame", '
                                       '"overlay": true, "overlayImageUrl": '
                                       '"https://manhlocket.click/assets/frames/frame_wrapped_2026.webp?v=20261204w6", '
                                       '"overlayImageURL": '
                                       '"https://manhlocket.click/assets/frames/frame_wrapped_2026.webp?v=20261204w6", '
                                       '"imageUrl": '
                                       '"https://manhlocket.click/assets/frames/icon_frame_wrapped_2026.png?v=20261209opt6", '
                                       '"icon": {"url": '
                                       '"https://manhlocket.click/assets/frames/icon_frame_wrapped_2026.png?v=20261209opt6", '
                                       '"sfSymbol": "sparkles"}, "iconUrl": '
                                       '"https://manhlocket.click/assets/frames/icon_frame_wrapped_2026.png?v=20261209opt6", '
                                       '"tryButtonEnabled": true, "allowsTryFilter": true, '
                                       '"requiresGold": false, "isGold": false, "unlocked": true, '
                                       '"isUnlocked": true, "free": true, "description": "Ảnh Tổng '
                                       'Kết Locket 2026 chuẩn số liệu thật cả năm", "subtitle": '
                                       '"Ảnh Tổng Kết Locket 2026 chuẩn số liệu thật cả năm"}], '
                                       '"requiresGold": false, "isGold": false, "unlocked": true, '
                                       '"isUnlocked": true, "free": true}'},
  'appName': 'com.locket.Locket',
  'state': 'UPDATE',
  'templateVersion': '1797364238331',
  'version': {'versionNumber': '1796388725'}
}



def build_mock_response(
    user_agent: str | None = None,
    app_user_id: str | None = None,
) -> dict:
    now = datetime.now(timezone.utc)
    now_iso = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    now_ms = int(now.timestamp() * 1000)

    purchase_date = "2026-12-15T16:41:04Z"
    expires_date = "2030-12-18T16:41:04Z"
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



def gold_badge(uid, token_config):
    url = "https://api.revenuecat.com/v1/receipts"
    
    headers = {
        'Host': 'api.revenuecat.com',
        'Authorization': 'Bearer appl_JngFETzdodyLmCREOlwTUtXdQik',
        'Content-Type': 'application/json',
        'Accept': '*/*',
        'X-Platform': 'iOS',
        'X-Platform-Version': 'Version 26.2 (Build 23C55)',
        'X-Platform-Device': 'iPhone15,3',
        'X-Platform-Flavor': 'native',
        'X-Version': '5.41.0',
        'X-Client-Version': '2.32.2',
        'X-Client-Bundle-ID': 'com.locket.Locket',
        'X-Client-Build-Version': '3',
        'X-StoreKit2-Enabled': 'true',
        'X-StoreKit-Version': '2',
        'X-Observer-Mode-Enabled': 'false',
        'X-Is-Sandbox': 'true', # Will be overwritten by token set
        'X-Storefront': 'VNM',
        'X-Apple-Device-Identifier': '39A73C25-1E05-4350-ADA7-5CD3FE1079E8',
        'X-Preferred-Locales': 'vi_KR,ko_KR,en_KR',
        'X-Nonce': 'w0Mlb6+AmV4WYuVv',
        'X-Is-Backgrounded': 'false',
        'X-Retry-Count': '0',
        'X-Is-Debug-Build': 'false',
        'User-Agent': 'Locket/3 CFNetwork/3860.300.31 Darwin/25.2.0',
        'Accept-Language': 'vi-VN,vi;q=0.9',
        'Connection': 'keep-alive',
        'Pragma': 'no-cache',
        'Cache-Control': 'no-cache',
        'X-RevenueCat-ETag': ''
    }

    fetch_token = token_config['fetch_token']
    app_transaction = token_config['app_transaction']
    is_sandbox = token_config['is_sandbox']

    body = {
        "product_id": "locket_199_1m",
        "fetch_token": fetch_token,
        "app_transaction": app_transaction,
        "app_user_id": uid,
        "is_restore": True,
        "store_country": "VNM",
        "currency": "USD",
        "price": "1.99",
        "normal_duration": "P1M",
        "subscription_group_id": "21419447",
        "observer_mode": False,
        "initiation_source": "restore",
        "offers": [],
        "attributes": {
            "$attConsentStatus": {
                "updated_at_ms": int(time.time() * 1000),
                "value": "notDetermined"
            }
        }
    }

    headers['Content-Length'] = str(len(json.dumps(body)))

    if token_config.get('hash_params'):
        headers['X-Post-Params-Hash'] = token_config['hash_params']

    if token_config.get('hash_headers'):
        headers['X-Headers-Hash'] = token_config['hash_headers']

    headers['X-Is-Sandbox'] = str(is_sandbox).lower()

    try:
        print(f"Sending receipt: {uid}")

        res = requests.post(
            url,
            headers=headers,
            json=body,
            timeout=15,
        )
        
        if res.status_code == 200:
            print("HTTP 200 OK. Verifying entitlement...")
            return res.json()
        else:
            print(f"Request Rejected: {msg}")

    except Exception as e:
        print(f"Network Error: {e}")


@app.route("/<path:path>", methods=["GET", "POST", "PUT", "PATCH", "DELETE"])
def handle_all(path):
    print(request.url)
    match = re.fullmatch(r"https://api\.revenuecat\.com/v1/subscribers/([^/]+)", request.url)
    if request.method == "GET" and match:
        token_config = {
            "fetch_token": "eyJhbGciOiJFUzI1NiIsIng1YyI6WyJNSUlFTVRDQ0E3YWdBd0lCQWdJUVI4S0h6ZG41NTRaL1VvcmFkTng5dHpBS0JnZ3Foa2pPUFFRREF6QjFNVVF3UWdZRFZRUURERHRCY0hCc1pTQlhiM0pzWkhkcFpHVWdSR1YyWld4dmNHVnlJRkpsYkdGMGFXOXVjeUJEWlhKMGFXWnBZMkYwYVc5dUlFRjFkR2h2Y21sMGVURUxNQWtHQTFVRUN3d0NSell4RXpBUkJnTlZCQW9NQ2tGd2NHeGxJRWx1WXk0eEN6QUpCZ05WQkFZVEFsVlRNQjRYRFRJMU1Ea3hPVEU1TkRRMU1Wb1hEVEkzTVRBeE16RTNORGN5TTFvd2daSXhRREErQmdOVkJBTU1OMUJ5YjJRZ1JVTkRJRTFoWXlCQmNIQWdVM1J2Y21VZ1lXNWtJR2xVZFc1bGN5QlRkRzl5WlNCU1pXTmxhWEIwSUZOcFoyNXBibWN4TERBcUJnTlZCQXNNSTBGd2NHeGxJRmR2Y214a2QybGtaU0JFWlhabGJHOXdaWElnVW1Wc1lYUnBiMjV6TVJNd0VRWURWUVFLREFwQmNIQnNaU0JKYm1NdU1Rc3dDUVlEVlFRR0V3SlZVekJaTUJNR0J5cUdTTTQ5QWdFR0NDcUdTTTQ5QXdFSEEwSUFCTm5WdmhjdjdpVCs3RXg1dEJNQmdyUXNwSHpJc1hSaTBZeGZlazdsdjh3RW1qL2JIaVd0TndKcWMyQm9IenNRaUVqUDdLRklJS2c0WTh5MC9ueW51QW1qZ2dJSU1JSUNCREFNQmdOVkhSTUJBZjhFQWpBQU1COEdBMVVkSXdRWU1CYUFGRDh2bENOUjAxREptaWc5N2JCODVjK2xrR0taTUhBR0NDc0dBUVVGQndFQkJHUXdZakF0QmdnckJnRUZCUWN3QW9ZaGFIUjBjRG92TDJObGNuUnpMbUZ3Y0d4bExtTnZiUzkzZDJSeVp6WXVaR1Z5TURFR0NDc0dBUVVGQnpBQmhpVm9kSFJ3T2k4dmIyTnpjQzVoY0hCc1pTNWpiMjB2YjJOemNEQXpMWGQzWkhKbk5qQXlNSUlCSGdZRFZSMGdCSUlCRlRDQ0FSRXdnZ0VOQmdvcWhraUc5Mk5rQlFZQk1JSCtNSUhEQmdnckJnRUZCUWNDQWpDQnRneUJzMUpsYkdsaGJtTmxJRzl1SUhSb2FYTWdZMlZ5ZEdsbWFXTmhkR1VnWW5rZ1lXNTVJSEJoY25SNUlHRnpjM1Z0WlhNZ1lXTmpaWEIwWVc1alpTQnZaaUIwYUdVZ2RHaGxiaUJoY0hCc2FXTmhZbXhsSUhOMFlXNWtZWEprSUhSbGNtMXpJR0Z1WkNCamIyNWthWFJwYjI1eklHOW1JSFZ6WlN3Z1kyVnlkR2xtYVdOaGRHVWdjRzlzYVdONUlHRnVaQ0JqWlhKMGFXWnBZMkYwYVc5dUlIQnlZV04wYVdObElITjBZWFJsYldWdWRITXVNRFlHQ0NzR0FRVUZCd0lCRmlwb2RIUndPaTh2ZDNkM0xtRndjR3hsTG1OdmJTOWpaWEowYVdacFkyRjBaV0YxZEdodmNtbDBlUzh3SFFZRFZSME9CQllFRklGaW9HNHdNTVZBMWt1OXpKbUdOUEFWbjNlcU1BNEdBMVVkRHdFQi93UUVBd0lIZ0RBUUJnb3Foa2lHOTJOa0Jnc0JCQUlGQURBS0JnZ3Foa2pPUFFRREF3TnBBREJtQWpFQStxWG5SRUM3aFhJV1ZMc0x4em5qUnBJelBmN1ZIejlWL0NUbTgrTEpsclFlcG5tY1B2R0xOY1g2WFBubGNnTEFBakVBNUlqTlpLZ2c1cFE3OWtuRjRJYlRYZEt2OHZ1dElETVhEbWpQVlQzZEd2RnRzR1J3WE95d1Iya1pDZFNyZmVvdCIsIk1JSURGakNDQXB5Z0F3SUJBZ0lVSXNHaFJ3cDBjMm52VTRZU3ljYWZQVGp6Yk5jd0NnWUlLb1pJemowRUF3TXdaekViTUJrR0ExVUVBd3dTUVhCd2JHVWdVbTl2ZENCRFFTQXRJRWN6TVNZd0pBWURWUVFMREIxQmNIQnNaU0JEWlhKMGFXWnBZMkYwYVc5dUlFRjFkR2h2Y21sMGVURVRNQkVHQTFVRUNnd0tRWEJ3YkdVZ1NXNWpMakVMTUFrR0ExVUVCaE1DVlZNd0hoY05NakV3TXpFM01qQXpOekV3V2hjTk16WXdNekU1TURBd01EQXdXakIxTVVRd1FnWURWUVFERER0QmNIQnNaU0JYYjNKc1pIZHBaR1VnUkdWMlpXeHZjR1Z5SUZKbGJHRjBhVzl1Y3lCRFpYSjBhV1pwWTJGMGFXOXVJRUYxZEdodmNtbDBlVEVMTUFrR0ExVUVDd3dDUnpZeEV6QVJCZ05WQkFvTUNrRndjR3hsSUVsdVl5NHhDekFKQmdOVkJBWVRBbFZUTUhZd0VBWUhLb1pJemowQ0FRWUZLNEVFQUNJRFlnQUVic1FLQzk0UHJsV21aWG5YZ3R4emRWSkw4VDBTR1luZ0RSR3BuZ24zTjZQVDhKTUViN0ZEaTRiQm1QaENuWjMvc3E2UEYvY0djS1hXc0w1dk90ZVJoeUo0NXgzQVNQN2NPQithYW85MGZjcHhTdi9FWkZibmlBYk5nWkdoSWhwSW80SDZNSUgzTUJJR0ExVWRFd0VCL3dRSU1BWUJBZjhDQVFBd0h3WURWUjBqQkJnd0ZvQVV1N0Rlb1ZnemlKcWtpcG5ldnIzcnI5ckxKS3N3UmdZSUt3WUJCUVVIQVFFRU9qQTRNRFlHQ0NzR0FRVUZCekFCaGlwb2RIUndPaTh2YjJOemNDNWhjSEJzWlM1amIyMHZiMk56Y0RBekxXRndjR3hsY205dmRHTmhaek13TndZRFZSMGZCREF3TGpBc29DcWdLSVltYUhSMGNEb3ZMMk55YkM1aGNIQnNaUzVqYjIwdllYQndiR1Z5YjI5MFkyRm5NeTVqY213d0hRWURWUjBPQkJZRUZEOHZsQ05SMDFESm1pZzk3YkI4NWMrbGtHS1pNQTRHQTFVZER3RUIvd1FFQXdJQkJqQVFCZ29xaGtpRzkyTmtCZ0lCQkFJRkFEQUtCZ2dxaGtqT1BRUURBd05vQURCbEFqQkFYaFNxNUl5S29nTUNQdHc0OTBCYUI2NzdDYUVHSlh1ZlFCL0VxWkdkNkNTamlDdE9udU1UYlhWWG14eGN4ZmtDTVFEVFNQeGFyWlh2TnJreFUzVGtVTUkzM3l6dkZWVlJUNHd4V0pDOTk0T3NkY1o0K1JHTnNZRHlSNWdtZHIwbkRHZz0iLCJNSUlDUXpDQ0FjbWdBd0lCQWdJSUxjWDhpTkxGUzVVd0NnWUlLb1pJemowRUF3TXdaekViTUJrR0ExVUVBd3dTUVhCd2JHVWdVbTl2ZENCRFFTQXRJRWN6TVNZd0pBWURWUVFMREIxQmNIQnNaU0JEWlhKMGFXWnBZMkYwYVc5dUlFRjFkR2h2Y21sMGVURVRNQkVHQTFVRUNnd0tRWEJ3YkdVZ1NXNWpMakVMTUFrR0ExVUVCaE1DVlZNd0hoY05NVFF3TkRNd01UZ3hPVEEyV2hjTk16a3dORE13TVRneE9UQTJXakJuTVJzd0dRWURWUVFEREJKQmNIQnNaU0JTYjI5MElFTkJJQzBnUnpNeEpqQWtCZ05WQkFzTUhVRndjR3hsSUVObGNuUnBabWxqWVhScGIyNGdRWFYwYUc5eWFYUjVNUk13RVFZRFZRUUtEQXBCY0hCc1pTQkpibU11TVFzd0NRWURWUVFHRXdKVlV6QjJNQkFHQnlxR1NNNDlBZ0VHQlN1QkJBQWlBMklBQkpqcEx6MUFjcVR0a3lKeWdSTWMzUkNWOGNXalRuSGNGQmJaRHVXbUJTcDNaSHRmVGpqVHV4eEV0WC8xSDdZeVlsM0o2WVJiVHpCUEVWb0EvVmhZREtYMUR5eE5CMGNUZGRxWGw1ZHZNVnp0SzUxN0lEdll1VlRaWHBta09sRUtNYU5DTUVBd0hRWURWUjBPQkJZRUZMdXczcUZZTTRpYXBJcVozcjY5NjYvYXl5U3JNQThHQTFVZEV3RUIvd1FGTUFNQkFmOHdEZ1lEVlIwUEFRSC9CQVFEQWdFR01Bb0dDQ3FHU000OUJBTURBMmdBTUdVQ01RQ0Q2Y0hFRmw0YVhUUVkyZTN2OUd3T0FFWkx1Tit5UmhIRkQvM21lb3locG12T3dnUFVuUFdUeG5TNGF0K3FJeFVDTUcxbWloREsxQTNVVDgyTlF6NjBpbU9sTTI3amJkb1h0MlFmeUZNbStZaGlkRGtMRjF2TFVhZ002QmdENTZLeUtBPT0iXX0.eyJ0cmFuc2FjdGlvbklkIjoiNDgwMDAzMTA1OTMyNDk1Iiwib3JpZ2luYWxUcmFuc2FjdGlvbklkIjoiNDgwMDAyNDY5MzIwNjkzIiwid2ViT3JkZXJMaW5lSXRlbUlkIjoiNDgwMDAxMzc1MTM1NTk4IiwiYnVuZGxlSWQiOiJjb20ubG9ja2V0LkxvY2tldCIsInByb2R1Y3RJZCI6ImxvY2tldF8xNjAwXzF5Iiwic3Vic2NyaXB0aW9uR3JvdXBJZGVudGlmaWVyIjoiMjE0MTk0NDciLCJwdXJjaGFzZURhdGUiOjE3NzM0MTIzNzMwMDAsIm9yaWdpbmFsUHVyY2hhc2VEYXRlIjoxNzQ2OTQwMTg2MDAwLCJleHBpcmVzRGF0ZSI6MTgwNDk1MTk3MzAwMCwicXVhbnRpdHkiOjEsInR5cGUiOiJBdXRvLVJlbmV3YWJsZSBTdWJzY3JpcHRpb24iLCJkZXZpY2VWZXJpZmljYXRpb24iOiI3ajZJMndaOGRTTGdkQ0VxekRzTGxUYWNnUjdyRVdGZWZiUkpXb3F3NENmVUJ2YnZORHVTZ1NGSWkxNEcvK29vIiwiZGV2aWNlVmVyaWZpY2F0aW9uTm9uY2UiOiIxZDJkMGNjZS03ODBjLTQyYjMtYjFmMS02YWQzNzZiY2Q4ZTAiLCJpbkFwcE93bmVyc2hpcFR5cGUiOiJQVVJDSEFTRUQiLCJzaWduZWREYXRlIjoxNzczNDk2MTI3NDk0LCJlbnZpcm9ubWVudCI6IlByb2R1Y3Rpb24iLCJ0cmFuc2FjdGlvblJlYXNvbiI6IlBVUkNIQVNFIiwic3RvcmVmcm9udCI6IlZOTSIsInN0b3JlZnJvbnRJZCI6IjE0MzQ3MSIsInByaWNlIjozOTkwMDAwMDAsImN1cnJlbmN5IjoiVk5EIiwiYXBwVHJhbnNhY3Rpb25JZCI6IjcwNDQ5MzA1MTkxNzk3MTc5MyJ9.JqjhpVc7hTbh_7_lN2d4rKXewNNxY1X1J_KBSXd_bt_-CLR8-zFPJZd1Z-0c4KhZJLr1KtdJg2WZwtUMLZLBMg",
            "app_transaction": "eyJhbGciOiJFUzI1NiIsIng1YyI6WyJNSUlFTVRDQ0E3YWdBd0lCQWdJUVI4S0h6ZG41NTRaL1VvcmFkTng5dHpBS0JnZ3Foa2pPUFFRREF6QjFNVVF3UWdZRFZRUURERHRCY0hCc1pTQlhiM0pzWkhkcFpHVWdSR1YyWld4dmNHVnlJRkpsYkdGMGFXOXVjeUJEWlhKMGFXWnBZMkYwYVc5dUlFRjFkR2h2Y21sMGVURUxNQWtHQTFVRUN3d0NSell4RXpBUkJnTlZCQW9NQ2tGd2NHeGxJRWx1WXk0eEN6QUpCZ05WQkFZVEFsVlRNQjRYRFRJMU1Ea3hPVEU1TkRRMU1Wb1hEVEkzTVRBeE16RTNORGN5TTFvd2daSXhRREErQmdOVkJBTU1OMUJ5YjJRZ1JVTkRJRTFoWXlCQmNIQWdVM1J2Y21VZ1lXNWtJR2xVZFc1bGN5QlRkRzl5WlNCU1pXTmxhWEIwSUZOcFoyNXBibWN4TERBcUJnTlZCQXNNSTBGd2NHeGxJRmR2Y214a2QybGtaU0JFWlhabGJHOXdaWElnVW1Wc1lYUnBiMjV6TVJNd0VRWURWUVFLREFwQmNIQnNaU0JKYm1NdU1Rc3dDUVlEVlFRR0V3SlZVekJaTUJNR0J5cUdTTTQ5QWdFR0NDcUdTTTQ5QXdFSEEwSUFCTm5WdmhjdjdpVCs3RXg1dEJNQmdyUXNwSHpJc1hSaTBZeGZlazdsdjh3RW1qL2JIaVd0TndKcWMyQm9IenNRaUVqUDdLRklJS2c0WTh5MC9ueW51QW1qZ2dJSU1JSUNCREFNQmdOVkhSTUJBZjhFQWpBQU1COEdBMVVkSXdRWU1CYUFGRDh2bENOUjAxREptaWc5N2JCODVjK2xrR0taTUhBR0NDc0dBUVVGQndFQkJHUXdZakF0QmdnckJnRUZCUWN3QW9ZaGFIUjBjRG92TDJObGNuUnpMbUZ3Y0d4bExtTnZiUzkzZDJSeVp6WXVaR1Z5TURFR0NDc0dBUVVGQnpBQmhpVm9kSFJ3T2k4dmIyTnpjQzVoY0hCc1pTNWpiMjB2YjJOemNEQXpMWGQzWkhKbk5qQXlNSUlCSGdZRFZSMGdCSUlCRlRDQ0FSRXdnZ0VOQmdvcWhraUc5Mk5rQlFZQk1JSCtNSUhEQmdnckJnRUZCUWNDQWpDQnRneUJzMUpsYkdsaGJtTmxJRzl1SUhSb2FYTWdZMlZ5ZEdsbWFXTmhkR1VnWW5rZ1lXNTVJSEJoY25SNUlHRnpjM1Z0WlhNZ1lXTmpaWEIwWVc1alpTQnZaaUIwYUdVZ2RHaGxiaUJoY0hCc2FXTmhZbXhsSUhOMFlXNWtZWEprSUhSbGNtMXpJR0Z1WkNCamIyNWthWFJwYjI1eklHOW1JSFZ6WlN3Z1kyVnlkR2xtYVdOaGRHVWdjRzlzYVdONUlHRnVaQ0JqWlhKMGFXWnBZMkYwYVc5dUlIQnlZV04wYVdObElITjBZWFJsYldWdWRITXVNRFlHQ0NzR0FRVUZCd0lCRmlwb2RIUndPaTh2ZDNkM0xtRndjR3hsTG1OdmJTOWpaWEowYVdacFkyRjBaV0YxZEdodmNtbDBlUzh3SFFZRFZSME9CQllFRklGaW9HNHdNTVZBMWt1OXpKbUdOUEFWbjNlcU1BNEdBMVVkRHdFQi93UUVBd0lIZ0RBUUJnb3Foa2lHOTJOa0Jnc0JCQUlGQURBS0JnZ3Foa2pPUFFRREF3TnBBREJtQWpFQStxWG5SRUM3aFhJV1ZMc0x4em5qUnBJelBmN1ZIejlWL0NUbTgrTEpsclFlcG5tY1B2R0xOY1g2WFBubGNnTEFBakVBNUlqTlpLZ2c1cFE3OWtuRjRJYlRYZEt2OHZ1dElETVhEbWpQVlQzZEd2RnRzR1J3WE95d1Iya1pDZFNyZmVvdCIsIk1JSURGakNDQXB5Z0F3SUJBZ0lVSXNHaFJ3cDBjMm52VTRZU3ljYWZQVGp6Yk5jd0NnWUlLb1pJemowRUF3TXdaekViTUJrR0ExVUVBd3dTUVhCd2JHVWdVbTl2ZENCRFFTQXRJRWN6TVNZd0pBWURWUVFMREIxQmNIQnNaU0JEWlhKMGFXWnBZMkYwYVc5dUlFRjFkR2h2Y21sMGVURVRNQkVHQTFVRUNnd0tRWEJ3YkdVZ1NXNWpMakVMTUFrR0ExVUVCaE1DVlZNd0hoY05NakV3TXpFM01qQXpOekV3V2hjTk16WXdNekU1TURBd01EQXdXakIxTVVRd1FnWURWUVFERER0QmNIQnNaU0JYYjNKc1pIZHBaR1VnUkdWMlpXeHZjR1Z5SUZKbGJHRjBhVzl1Y3lCRFpYSjBhV1pwWTJGMGFXOXVJRUYxZEdodmNtbDBlVEVMTUFrR0ExVUVDd3dDUnpZeEV6QVJCZ05WQkFvTUNrRndjR3hsSUVsdVl5NHhDekFKQmdOVkJBWVRBbFZUTUhZd0VBWUhLb1pJemowQ0FRWUZLNEVFQUNJRFlnQUVic1FLQzk0UHJsV21aWG5YZ3R4emRWSkw4VDBTR1luZ0RSR3BuZ24zTjZQVDhKTUViN0ZEaTRiQm1QaENuWjMvc3E2UEYvY0djS1hXc0w1dk90ZVJoeUo0NXgzQVNQN2NPQithYW85MGZjcHhTdi9FWkZibmlBYk5nWkdoSWhwSW80SDZNSUgzTUJJR0ExVWRFd0VCL3dRSU1BWUJBZjhDQVFBd0h3WURWUjBqQkJnd0ZvQVV1N0Rlb1ZnemlKcWtpcG5ldnIzcnI5ckxKS3N3UmdZSUt3WUJCUVVIQVFFRU9qQTRNRFlHQ0NzR0FRVUZCekFCaGlwb2RIUndPaTh2YjJOemNDNWhjSEJzWlM1amIyMHZiMk56Y0RBekxXRndjR3hsY205dmRHTmhaek13TndZRFZSMGZCREF3TGpBc29DcWdLSVltYUhSMGNEb3ZMMk55YkM1aGNIQnNaUzVqYjIwdllYQndiR1Z5YjI5MFkyRm5NeTVqY213d0hRWURWUjBPQkJZRUZEOHZsQ05SMDFESm1pZzk3YkI4NWMrbGtHS1pNQTRHQTFVZER3RUIvd1FFQXdJQkJqQVFCZ29xaGtpRzkyTmtCZ0lCQkFJRkFEQUtCZ2dxaGtqT1BRUURBd05vQURCbEFqQkFYaFNxNUl5S29nTUNQdHc0OTBCYUI2NzdDYUVHSlh1ZlFCL0VxWkdkNkNTamlDdE9udU1UYlhWWG14eGN4ZmtDTVFEVFNQeGFyWlh2TnJreFUzVGtVTUkzM3l6dkZWVlJUNHd4V0pDOTk0T3NkY1o0K1JHTnNZRHlSNWdtZHIwbkRHZz0iLCJNSUlDUXpDQ0FjbWdBd0lCQWdJSUxjWDhpTkxGUzVVd0NnWUlLb1pJemowRUF3TXdaekViTUJrR0ExVUVBd3dTUVhCd2JHVWdVbTl2ZENCRFFTQXRJRWN6TVNZd0pBWURWUVFMREIxQmNIQnNaU0JEWlhKMGFXWnBZMkYwYVc5dUlFRjFkR2h2Y21sMGVURVRNQkVHQTFVRUNnd0tRWEJ3YkdVZ1NXNWpMakVMTUFrR0ExVUVCaE1DVlZNd0hoY05NVFF3TkRNd01UZ3hPVEEyV2hjTk16a3dORE13TVRneE9UQTJXakJuTVJzd0dRWURWUVFEREJKQmNIQnNaU0JTYjI5MElFTkJJQzBnUnpNeEpqQWtCZ05WQkFzTUhVRndjR3hsSUVObGNuUnBabWxqWVhScGIyNGdRWFYwYUc5eWFYUjVNUk13RVFZRFZRUUtEQXBCY0hCc1pTQkpibU11TVFzd0NRWURWUVFHRXdKVlV6QjJNQkFHQnlxR1NNNDlBZ0VHQlN1QkJBQWlBMklBQkpqcEx6MUFjcVR0a3lKeWdSTWMzUkNWOGNXalRuSGNGQmJaRHVXbUJTcDNaSHRmVGpqVHV4eEV0WC8xSDdZeVlsM0o2WVJiVHpCUEVWb0EvVmhZREtYMUR5eE5CMGNUZGRxWGw1ZHZNVnp0SzUxN0lEdll1VlRaWHBta09sRUtNYU5DTUVBd0hRWURWUjBPQkJZRUZMdXczcUZZTTRpYXBJcVozcjY5NjYvYXl5U3JNQThHQTFVZEV3RUIvd1FGTUFNQkFmOHdEZ1lEVlIwUEFRSC9CQVFEQWdFR01Bb0dDQ3FHU000OUJBTURBMmdBTUdVQ01RQ0Q2Y0hFRmw0YVhUUVkyZTN2OUd3T0FFWkx1Tit5UmhIRkQvM21lb3locG12T3dnUFVuUFdUeG5TNGF0K3FJeFVDTUcxbWloREsxQTNVVDgyTlF6NjBpbU9sTTI3amJkb1h0MlFmeUZNbStZaGlkRGtMRjF2TFVhZ002QmdENTZLeUtBPT0iXX0.eyJyZWNlaXB0VHlwZSI6IlByb2R1Y3Rpb24iLCJhcHBBcHBsZUlkIjoxNjAwNTI1MDYxLCJidW5kbGVJZCI6ImNvbS5sb2NrZXQuTG9ja2V0IiwiYXBwbGljYXRpb25WZXJzaW9uIjoiNCIsInZlcnNpb25FeHRlcm5hbElkZW50aWZpZXIiOjg4MjY0OTM3NCwicmVjZWlwdENyZWF0aW9uRGF0ZSI6MTc3MzM2NDkxMzIxMCwicmVxdWVzdERhdGUiOjE3NzMzNjQ5MTMyMTAsIm9yaWdpbmFsUHVyY2hhc2VEYXRlIjoxNjk3NzczNzM5NTQxLCJvcmlnaW5hbEFwcGxpY2F0aW9uVmVyc2lvbiI6IjMiLCJkZXZpY2VWZXJpZmljYXRpb24iOiJhTTZWSEpJdXRwQVpTRG9mSlg2REN4bGVHdFdjZUM3YjI5aFVmV1JSUGxhWHM2UmFvQW52STRUdXBwOUNEdW1rIiwiZGV2aWNlVmVyaWZpY2F0aW9uTm9uY2UiOiIxMzc1MmNiMS1lZjlmLTQ5NDktOTZjOS04NGJiNjA5NzY0MzYiLCJhcHBUcmFuc2FjdGlvbklkIjoiNzA0NDkzMDUxOTE3OTcxNzkzIiwib3JpZ2luYWxQbGF0Zm9ybSI6ImlPUyJ9.m1YSGC5hgcUq2eXhJACCJWvE_21rX91qRupk-odSeEkpyXhRsb8nXDxOvmCdk9ZcCZWvzxY68H1BokUAbNNMYA",
            "hash_params": "app_user_id,fetch_token,app_transaction:sha256:6d0dd59f906e13a92d21e0c32b520f559a563d0ab92daeb870893ed3f38e2832",
            "hash_headers": "X-Is-Sandbox:sha256:fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa",
            "is_sandbox": True,
        }
        user_id = match.group(1)
        response = gold_badge(user_id, token_config)
        return response, 200
        # result = build_mock_response()
        # return make_response(jsonify(result), 200)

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
        body = json.dumps(FIREBASE_RESPONSE, indent=2, ensure_ascii=False)
        return body, 200
        
    # if request.method == "POST" and request.url.startswith("https://firebaseremoteconfigrealtime.googleapis.com/v1/projects"):
    #     with open("firebase_response.json", "r", encoding="utf-8") as f:
    #         data = json.load(f)

    #     return jsonify(data), 200
        

    req_headers = {
        k: v for k, v in request.headers if k.lower() not in {"host", "content-length"}
    }


    # if request.method == "POST" and request.url == "https://api.locketcamera.com/generateFilteredImage":
    #     req_headers["Authorization"] = "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJuYW1lIjoiRHVjIE5ndXllbiIsInJldmVudWVDYXRFbnRpdGxlbWVudHMiOltdLCJpc3MiOiJodHRwczovL3NlY3VyZXRva2VuLmdvb2dsZS5jb20vbG9ja2V0LTQyNTJhIiwiYXVkIjoibG9ja2V0LTQyNTJhIiwiYXV0aF90aW1lIjoxNzk3MzUyODQyLCJ1c2VyX2lkIjoiNDIzMjQyNDIzNDIiLCJzdWIiOiI0MjM0MjM0MjMiLCJpYXQiOjE3OTczNjMzMzEsImV4cCI6MTc5NzM2NjkzMSwiZW1haWwiOiJ0cmU0NDQwNkBnbWFpbC5jb20iLCJlbWFpbF92ZXJpZmllZCI6ZmFsc2UsInBob25lX251bWJlciI6IisxMjYwMzM4Njc4MyIsImZpcmViYXNlIjp7ImlkZW50aXRpZXMiOnsiZW1haWwiOlsidHJlNDQ0MDZAZ21haWwuY29tIl0sInBob25lIjpbIisxMjYwMzM4Njc4MyJdfSwic2lnbl9pbl9wcm92aWRlciI6ImN1c3RvbSJ9fQ.IQ-nrhZZ1uRZLI4eNbWdbUkkcmIlp0E-oMCkymAhNlE"
    #     with requests.Session() as client:
    #         r = client.request(
    #             method=request.method,
    #             url="https://manhlocket.click/generateFilteredImage",
    #             params=request.args,
    #             headers=req_headers,
    #             data=request.get_data(),
    #             allow_redirects=False,
    #             timeout=0,
    #             http_version="v2"
    #         )

    #     headers = [
    #         (k, v)
    #         for k, v in r.headers.items()
    #         if k.lower() not in EXCLUDED_RESP_HEADERS
    #     ]
    #     return r.content, r.status_code, headers
        
    with curl_requests.Session() as client:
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
