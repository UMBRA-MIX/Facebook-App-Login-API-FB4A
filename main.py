import json,httpx
import time
import uuid

class LGFB:
    def __init__(self):
        self.ua = "[FBAN/FB4A;FBAV/514.0.0.65.72;FBBV/737691764;FBDM/{density=2.75,width=1080,height=2400};FBLC/en_US;FBRV/0;FBCR/Zain;FBMF/Xiaomi;FBBD/Redmi;FBPN/com.facebook.Sui;FBDV/2201117TG;FBSV/13;FBOP/1;FBCA/arm64-v8a:;]"
        self.device_id = str(uuid.uuid4())
        self.session = httpx.Client(http2=True, headers={
            'Host': 'b-graph.facebook.com',
            'X-FB-Connection-Type': 'MOBILE.LTE',
            'Authorization': 'OAuth 350685531728|62f8ce9f74b12f84c123cc23437a4a32',
            'Content-Type': 'application/x-www-form-urlencoded',
            'x-graphql-client-library': 'graphservice',
            'X-FB-Friendly-Name': 'FbBloksActionRootQuery-com.bloks.www.bloks.caa.login.async.send_login_request',
            'User-Agent': self.ua,
            'Accept-Encoding': 'gzip, deflate',
            'X-FB-HTTP-Engine': 'Tigon/Liger',
            'Connection': 'keep-alive'
        })

    def login(self, user, pas):
        p_enc = f"#PWD_FB4A:0:{int(time.time())}:{pas}"
        w_id = str(uuid.uuid4())
        inner = {
            "client_input_params": {
                "sim_phones": [],
                "aymh_accounts": [],
                "secure_family_device_id": str(uuid.uuid4()),
                "has_granted_read_contacts_permissions": 0,
                "has_whatsapp_installed": 1,
                "password": p_enc,
                "event_flow": "login_manual",
                "password_contains_non_ascii": "false",
                "device_id": self.device_id,
                "login_attempt_count": 1,
                "family_device_id": self.device_id,
                "try_num": 1,
                "event_step": "home_page",
                "contact_point": user
            },
            "server_params": {
                "credential_type": "password",
                "login_source": "Login",
                "server_login_source": "login",
                "waterfall_id": w_id,
                "two_step_login_type": "one_step_login",
                "INTERNAL__latency_qpl_marker_id": 36707139,
                "INTERNAL__latency_qpl_instance_id": str(int(time.time() * 1000000)),
                "is_caa_perf_enabled": 1,
                "caller": "gslr",
                "access_flow_version": "pre_mt_behavior"
            }
        }
        
        variables = {
            "params": {
                "params": json.dumps({"params": json.dumps(inner)}),
                "bloks_versioning_id": "6f82da56d4941f29d29a00051f35fa01601ed8b76afb3dfe4a7fcc2814618368",
                "app_id": "com.bloks.www.bloks.caa.login.async.send_login_request"
            },
            "scale": "2.75",
            "nt_context": {"bloks_version": "6f82da56d4941f29d29a00051f35fa01601ed8b76afb3dfe4a7fcc2814618368", "styles_id": "1ad80955a57e06e26a0a35b25e4d63a2", "pixel_ratio": 2.75}
        }
        
        data = {
            'method': 'post', 'pretty': 'false', 'format': 'json', 'server_timestamps': 'true',
            'locale': 'en_US', 'purpose': 'fetch', 'fb_api_req_friendly_name': 'FbBloksActionRootQuery-com.bloks.www.bloks.caa.login.async.send_login_request',
            'fb_api_caller_class': 'graphservice', 'client_doc_id': '11994080421956939841922321146',
            'variables': json.dumps(variables), 'fb_api_analytics_tags': '["GraphServices"]', 'client_trace_id': str(uuid.uuid4())
        }
        
        r = self.session.post('https://b-graph.facebook.com/graphql', data=data)
        print(r.text)
        return '"authenticated":true' in r.text

if __name__ == "__main__":
    LGFB().login(input("User: "), input("Pass: "))
