from django.shortcuts import render
import random
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.cache import cache
# 1. Import get_redis_connection instead of cache

@csrf_exempt
def request_otp(request):
    if request.method != "POST":
        return JsonResponse({"error": "Onlye POST method is allowed"},status = 405)
    try:
        data = json.loads(request.body)
        mobile = data.get("mobile_no")
        if mobile is None:
            return JsonResponse({"error":"Mobile number is required"},status = 400)
        
        otp = str(random.randint(100000,999999))
        redis_key = f"otp:{mobile}"

        raw_redis = cache.client.get_client()

        raw_redis.setex(redis_key, 120, otp)


        # 3. Simulate sending an SMS by printing it directly to your server console
        print("\n" + "="*50)
        print(f"--- [SMS SIMULATION] ---")
        print(f"Sending OTP to Mobile: {mobile}")
        print(f"Your Secret Code is: {otp}")
        print("="*50 + "\n")

        return JsonResponse({"message":"Otp is set succesfully ! valid for 2 minutes"})

    except Exception as e:
        print("error is ========",e)
        return JsonResponse({"error": f'{e}'})
    

@csrf_exempt
def verify_otp(request):
    if request.method != "POST":
        return JsonResponse({"error":"Ooly POST method is allowed"},status=405)
    

    try:
        data = json.loads(request.body)
        otp_val = data.get("otp")
        mobile = data.get("mobile_no")

        print(otp_val,mobile,"---------------------")

        raw_redis = cache.client.get_client()
        redis_key = f"otp:{mobile}"



        r_val = raw_redis.get(redis_key)
        r_val = r_val.decode("utf-8")

        print(otp_val,"99999999",r_val,"88888888")

        if otp_val == r_val:
            print(otp_val,"this is otp valude")
            return JsonResponse({"message":"Otp is verified succedlly !"})
        return JsonResponse({"message":"Enter valid otp"})



    except Exception as e:
        print("error is =============",e)
        return JsonResponse({"error":f"error is {e}"})
    

