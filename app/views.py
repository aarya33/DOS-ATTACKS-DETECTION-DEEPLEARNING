from django.shortcuts import render 
from django.http import HttpResponse 
from datetime import date
from .models import *

# Create your views here.
def home(request):
    return render(request,'home.html')



def login(request):
    if request.method=='POST':
        uname=request.POST['uname']
        psw=request.POST['passw']

        # print(uname,psw, '\\\\\\\\\\\\\\')
        res1=log.objects.get(username=uname,password=psw)

        request.session['log'] = res1.pk



        print(request.session['log'],"++++++++++++++++")
        if res1.usertype=='admin':
            return HttpResponse("<script>alert('login success');window.location='/admin'</script>")
        
        if res1.usertype=='bank':
            users = branch.objects.get(login_id=request.session['log'])
            request.session['bank']=users.pk
            return HttpResponse("<script>alert('login success');window.location='/bank'</script>")
        
        if res1.usertype=='user':
            users = user.objects.get(login_id=request.session['log'])
            request.session['user']=users.pk
            return HttpResponse("<script>alert('login success');window.location='/user_home'</script>")
        
        

    return render(request,'login.html')



def admin(request):
    return render(request,'admin_home.html')


def users(request):
    user_result = user.objects.all()
    print(user_result,"++++++++++++++++")
    return render(request,'users.html',{'users':user_result})
    

def bank_user(request):
    # if 'user' not in request.session:  # Assuming login is required
    #     return HttpResponse("<script>alert('Login required!');window.location='/'</script>")

    # Fetch all users
    user_result = user.objects.all()
    print(user_result, "++++++++++++++++")

    # Add has_account flag to each user
    users_with_status = []
    for u in user_result:
        has_account = account.objects.filter(user_id=u.user_id).exists()
        u_dict = {
            'user_id': u.user_id,
            'name': u.name,
            'photo': u.photo,  # CharField, assumed to be a URL or path
            'phone': u.phone,
            'place': u.place,
            'pin': u.pin,
            'gender': u.gender,
            'age': u.age,
            'id_proof': u.id_proof,
            'email': u.email,
            'has_account': has_account
        }
        users_with_status.append(u_dict)

    return render(request, 'bank_user.html', {'users': users_with_status})
def complaints(request):
    complaint_result=complaint.objects.all()
    print(complaint_result,"++++++++++++")
    return render(request,'complaints.html',{'complaints':complaint_result})

def branch_reg(request):
    if request.method == 'POST':
        bname=request.POST['name']
        bplace=request.POST['place']
        bphone=request.POST['phone']
        bifsc=request.POST['ifsc']
        bemail=request.POST['email']
        bpost=request.POST['post']
        bpin=request.POST['pin']
        buname=request.POST['bruname']
        bpsw=request.POST['bpassw']

        # print(bname,bplace,bphone,bifsc,bemail,bpost,bpin,"////////////////////")
        res=log(username=buname,password=bpsw,usertype='bank')
        res.save()

        res1=branch(name=bname,place=bplace,phone=bphone,ifsc_code=bifsc,email=bemail,post=bpost,pin=bpin,login=res)
        res1.save()
        return HttpResponse("<script>alert('Branch registered');window.location='/branch_reg'</script>")
    


    branch_result = branch.objects.all()
    print(branch_result,"++++++++++++++++")
    return render(request,'branch_reg.html',{'branch':branch_result})

def notification(request):
    if request.method == 'POST':
        nots=request.POST['notification']
        # print(nots,"+++++++++++++")

        res=Notifications(notification=nots,date=date.today())
        res.save()

        return HttpResponse("<script>alert('notification added');window.location='/notifications'</script>")
    noti_result = Notifications.objects.all()
    print(noti_result,"++++++++++++++++")
    return render(request,'notifications.html',{'users':noti_result})
    

from django.shortcuts import render
from django.http import HttpResponse
from .models import user, log
import os
from django.conf import settings

def register(request):
    if request.method == 'POST':
        user_name = request.POST['name']
        user_phone = request.POST['phone']
        user_place = request.POST['place']
        user_pin = request.POST['pin']
        user_gender = request.POST['gender']
        user_age = request.POST['age']
        user_email = request.POST['email']
        user_uname = request.POST['user_uname']
        user_psw = request.POST['user_upsw']

        # Handle File Uploads to STATIC folder
        user_photo = request.FILES['img']
        user_id_proof = request.FILES['id_proof']
        
        photo_path = f'static/uploads/{user_photo.name}'
        id_proof_path = f'static/uploads/{user_id_proof.name}'

        # Save files in static/uploads/
        with open(os.path.join(settings.BASE_DIR, photo_path), 'wb+') as destination:
            for chunk in user_photo.chunks():
                destination.write(chunk)

        with open(os.path.join(settings.BASE_DIR, id_proof_path), 'wb+') as destination:
            for chunk in user_id_proof.chunks():
                destination.write(chunk)

        # Save login details
        res = log(username=user_uname, password=user_psw, usertype='user')
        res.save()

        # Save user details with image file paths
        res1 = user(
            name=user_name,
            photo=photo_path,  # Store file path as string
            phone=user_phone,
            place=user_place,
            pin=user_pin,
            gender=user_gender,
            age=user_age,
            id_proof=id_proof_path,  # Store file path as string
            email=user_email,
            login=res
        )
        res1.save()

        return HttpResponse("<script>alert('User registered');window.location='/'</script>")

    return render(request, 'register.html')


def branch_update(request,id):
    # result = ''

    result = branch.objects.get(login_id=id)

    result1=branch.objects.get(login=id)
    result2=log.objects.get(login_id=id)

    if request.method == 'POST':
        result1.name=request.POST['name']
        result1.place=request.POST['place']
        result1.phone=request.POST['phone']
        result1.ifsc_code=request.POST['ifsc_code']
        result1.email=request.POST['email']
        result1.post=request.POST['post']
        result1.pin=request.POST['pin']
        result2.username=request.POST['bruname']
        result2.password=request.POST['bpassw']
        

        # print(result.name,result.place,result.phone,result.ifsc_code,result.email,result.post,result.pin,result.login.username,result.login.password,"////////////////////")
        result1.save()
        result2.save()
        # res=log(username=result.login.username,password=result.login.password,usertype='branch',login=id)
        # res.save()

        # res1=branch(name=result.name,place=result.place,phone=result.phone,ifsc_code=result.ifsc_code,email=result.email,post=result.post,pin=result.pin,login=id)
        # res1.save()
        return HttpResponse("<script>alert('updated');window.location='/branch_reg'</script>")
    


    
        # print(result.branch.log.username)
    # print(result.name,"+++++++++++++++")
    

    return render(request,'branch_update.html',{'branch':result})

def branch_delete(request,id):
    result1=branch.objects.get(login=id)
    result2=log.objects.get(login_id=id)

    result1.delete()
    result2.delete()
    return HttpResponse("<script>alert('deleted');window.location='/branch_reg'</script>")
    # return render(request,'branch_update.html')


def bank(request):
    return render(request,'bank.html')



def noti_delete(request,id):
    result1=Notifications.objects.get(notification_id=id)
    result1.delete()
    return HttpResponse("<script>alert('deleted');window.location='/notifications'</script>")
    # return render(request,'branch_update.html')


def user_home(request):
    return render(request,'user_home.html')

def view_user(request):
    view_user=user.objects.filter(user_id=request.session['user'])
    return render(request,'view_user.html',{'view_user':view_user})

def user_complaint(request):

    if request.method == 'POST':
        nots=request.POST['user_complaint']
        # print(nots,"+++++++++++++")

        res=complaint(complaint=nots,date=date.today(),sender_id=request.session['user'])
        res.save()

        return HttpResponse("<script>alert('complaint submitted');window.location='/user_complaint'</script>")
    
    result=complaint.objects.filter(sender_id=request.session['user'])
    return render(request,'user_complaint.html',{'reply':result})

def send_reply(request,id):
    result = complaint.objects.get(complaint_id=id)
    if request.method == 'POST':
        result.reply=request.POST['reply']
        result.save()
        return HttpResponse("<script>alert('reply sent');window.location='/complaints'</script>")


    return render(request,'send_reply.html')

def trans_history(request):
    if 'user' not in request.session:
        return HttpResponse("<script>alert('Login required!');window.location='/'</script>")

    # Fetch transactions directly by user_id from session
    result = transaction.objects.filter(user_id=request.session['user'])

    # If no transactions exist, show a message
    if not result.exists():
        return HttpResponse("<script>alert('No transactions found.');window.location='/bank_user'</script>")

    return render(request, 'transaction_history.html', {'trans': result})
def admin_trans_history(request, id):
    # if 'user' not in request.session:
    #     return HttpResponse("<script>alert('Login required!');window.location='/'</script>")

    # Fetch transactions directly by user_id from the parameter
    result = transaction.objects.filter(user_id=id)

    # If no transactions exist, show a message
    if not result.exists():
        return HttpResponse("<script>alert('No transactions found for this user.');window.location='/bank_user'</script>")

    return render(request, 'transaction_history.html', {'trans': result})
def bank_view_noti(request):
    result=Notifications.objects.all()
    return render(request,'bank_view_noti.html',{'noti':result})

def user_balance(request):
    result = account.objects.filter(user_id=request.session['user']).select_related('branch')
    return render(request, 'user_balance.html', {'balance': result})


def bank_deposit(request, id):
    try:
        # Try to get an existing account by account_id (pk)
        res = account.objects.get(account_id=id)
        if request.method == 'POST':
            user_amount = request.POST.get('amount')
            if not user_amount:
                return HttpResponse(f"<script>alert('Amount is required');window.location='/bank_deposit/{id}'</script>")
            try:
                user_amount = int(user_amount)  # Convert to int for calculation
                if user_amount <= 0:
                    return HttpResponse(f"<script>alert('Amount must be positive');window.location='/bank_deposit/{id}'</script>")
                # Use user from the account (assuming user is the ForeignKey)
                x = transaction(user=res.user, amount=str(user_amount), type='Deposit', date=str(date.today()))
                x.save()
                # Update balance (convert to int, add, then back to str)
                res.balance_amount = str(int(res.balance_amount) + user_amount)
                res.save()
                return HttpResponse("<script>alert('Amount deposited');window.location='/bank_user'</script>")
            except ValueError:
                return HttpResponse(f"<script>alert('Invalid amount');window.location='/bank_deposit/{id}'</script>")
        result = [res]  # Wrap in list for template consistency
    except account.DoesNotExist:
        # No account with account_id=id, treat id as user pk
        result = account.objects.filter(user_id=id)  # Use user_id for filter
        if request.method == 'POST':
            user_account_no = request.POST.get('account_no')
            user_ifsc_code = request.POST.get('ifsc')
            user_amount = request.POST.get('amount')

            if user_account_no and user_ifsc_code and user_amount:
                try:
                    user_amount = int(user_amount)
                    if user_amount <= 0:
                        return HttpResponse(f"<script>alert('Amount must be positive');window.location='/bank_deposit/{id}'</script>")
                    branch_id = request.session.get('bank')
                    if not branch_id:
                        return HttpResponse("<script>alert('Branch ID not found');window.location='/bank_user'</script>")
                    # Fetch branch object (assuming branch_id is the pk of branch)
                    from .models import branch
                    branch_obj = branch.objects.get(pk=branch_id)
                    # Fetch user object (assuming id is user pk)
                    user_obj = user.objects.get(pk=id)
                    res1 = account(
                        account_no=user_account_no,
                        branch=branch_obj,
                        balance_amount=str(user_amount),
                        ifsc_code=user_ifsc_code,
                        user=user_obj
                    )
                    res1.save()
                    # Log transaction for the new account
                    x = transaction(user=user_obj, amount=str(user_amount), type='Deposit', date=str(date.today()))
                    x.save()
                    return HttpResponse("<script>alert('Amount deposited');window.location='/bank_user'</script>")
                except (ValueError, branch.DoesNotExist, user.DoesNotExist):
                    return HttpResponse(f"<script>alert('Invalid input or branch/user not found');window.location='/bank_deposit/{id}'</script>")
            else:
                return HttpResponse(f"<script>alert('Missing required fields');window.location='/bank_deposit/{id}'</script>")

    return render(request, 'bank_deposit.html', {'balance': result, 'id': id})


def bank_withdrawal(request, id):
    try:
        # Get the account by account_id (pk)
        res = account.objects.get(account_id=id)
        if request.method == 'POST':
            user_amount = request.POST.get('amount')
            if not user_amount:
                return HttpResponse(f"<script>alert('Amount is required');window.location='/bank_withdrawal/{id}'</script>")
            try:
                user_amount = int(user_amount)
                if user_amount <= 0:
                    return HttpResponse(f"<script>alert('Amount must be positive');window.location='/bank_withdrawal/{id}'</script>")
                current_balance = int(res.balance_amount)
                if user_amount > current_balance:
                    return HttpResponse(f"<script>alert('Insufficient balance');window.location='/bank_withdrawal/{id}'</script>")
                # Use user from the account for transaction
                x = transaction(user=res.user, amount=str(user_amount), type='Withdrawal', date=str(date.today()))
                x.save()
                # Update balance
                res.balance_amount = str(current_balance - user_amount)
                res.save()
                return HttpResponse("<script>alert('Amount withdrawn');window.location='/bank_user'</script>")
            except ValueError:
                return HttpResponse(f"<script>alert('Invalid amount');window.location='/bank_withdrawal/{id}'</script>")
        # Wrap single object in a list for template consistency
        result = [res]
    except account.DoesNotExist:
        return HttpResponse(f"<script>alert('Account not found');window.location='/bank_user'</script>")

    return render(request, 'bank_withdrawal.html', {'balance': result})
def bank_account(request,id):
    branch_result = account.objects.filter(user_id=id)
    
    if request.method == 'POST':
        acc_no=request.POST['account_no']
        balance=request.POST['balance_amount']
        ifsc=request.POST['ifsc_code']
       

        # print(bname,bplace,bphone,bifsc,bemail,bpost,bpin,"////////////////////")


        res1=account(account_no=acc_no,balance_amount=balance,ifsc_code=ifsc,branch_id=request.session['bank'],user_id=id)
        res1.save()
        return HttpResponse(f"<script>alert('Account created');window.location='/bank_account/{id}'</script>")
    


    
    print(branch_result,"++++++++++++++++")
    return render(request,'bank_account.html',{'branch':branch_result})









from datetime import datetime
from django.utils.timezone import now
from collections import Counter
from django.http import JsonResponse
from .models import iprequest, blocked
import numpy as np
import tensorflow as tf
import os
from django.conf import settings

MODEL_PATH = os.path.join(settings.BASE_DIR, 'static', 'model1.json')
WEIGHTS_PATH = os.path.join(settings.BASE_DIR, 'static', 'model1.h5')
print(f"Resolved MODEL_PATH: {MODEL_PATH}")
print(f"Resolved WEIGHTS_PATH: {WEIGHTS_PATH}")
print(f"Model path exists: {os.path.exists(MODEL_PATH)}")
print(f"Weights path exists: {os.path.exists(WEIGHTS_PATH)}")
print(f"TensorFlow version: {tf.__version__}")

def load_model():
    try:
        print(f"Attempting to load model from {MODEL_PATH}")
        if not os.path.exists(MODEL_PATH):
            print(f"Error: Model file {MODEL_PATH} does not exist")
            return None
            
        if not os.path.exists(WEIGHTS_PATH):
            print(f"Error: Weights file {WEIGHTS_PATH} does not exist")
            return None
            
        # Load model architecture from JSON
        with open(MODEL_PATH, 'r') as json_file:
            loaded_model_json = json_file.read()
            print(f"Model JSON loaded, length: {len(loaded_model_json)}")
        
        model = tf.keras.models.model_from_json(loaded_model_json)
        print("Model architecture loaded successfully")
        
        # Load weights
        model.load_weights(WEIGHTS_PATH)
        print("Model weights loaded successfully")
        
        # Compile model
        model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        print("DOS detection model loaded and compiled successfully!")
        return model
    except Exception as e:
        print(f"Error loading model: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

# Try to load the model
dos_model = load_model()
print(dos_model,"///////////////////////model")

def data(request):
    ip = request.GET.get('ip')
    print(ip, "/////////////////////////////")
    
    # Check if the IP is blocked
    if blocked.objects.filter(ipaddress=ip).exists():
        return JsonResponse({"message": "blocked"})
    
    # Insert IP request into iprequest table
    iprequest.objects.create(ipaddress=ip, date=now().date(), time=now().time())
    
    # Retrieve the last 8 requests for the given IP on the current date
    recent_requests = iprequest.objects.filter(ipaddress=ip, date=now().date()).order_by('-iprequest_id')[:8]
    print("HELLO ------------------")
    print(ip,recent_requests,"/////////////////////ipppppppppppp")
    # Count total requests from this IP today
    total_requests_today = iprequest.objects.filter(ipaddress=ip, date=now().date()).count()
    
    # Check if we have enough data points for prediction
    if len(recent_requests) == 8:
        row = []
        for req in recent_requests:
            req_time = req.time
            
            # Check if req.time is a string (for example, "12:34:56.510681")
            if isinstance(req_time, str):
                # Parse the string to datetime, including microseconds
                req_time_obj = datetime.strptime(req_time, "%H:%M:%S.%f")
            else:
                # If it's already a time object, format it into a string first
                req_time_str = req_time.strftime("%H:%M:%S")
                req_time_obj = datetime.strptime(req_time_str, "%H:%M:%S")
            
            # Calculate the time difference from now
            time_diff = now() - now().replace(hour=req_time_obj.hour, minute=req_time_obj.minute, second=req_time_obj.second, microsecond=req_time_obj.microsecond)
            row.append(time_diff.total_seconds())
        
        print(row, "////row")
        
        # Check for DOS attack using the deep learning model
        dos_detected = False
        
        if dos_model is not None:
            try:
                # Prepare the data for the model
                features = np.array(row).reshape(1, 8, 1)  # Reshape for Conv1D input
                
                # Make prediction
                prediction = dos_model.predict(features)
                predicted_class = np.argmax(prediction, axis=1)[0]
                confidence = prediction[0][predicted_class]
                
                print(f"Model prediction: {'DOS Attack' if predicted_class == 1 else 'Normal Traffic'}")
                print(f"Confidence: {confidence:.4f}")
                
                # If model predicts DOS attack (class 1)
                if predicted_class == 1:
                    dos_detected = True
                else:
                    # If normal traffic but too many requests
                    if total_requests_today > 15:
                        dos_detected = True
                        # print(f"IP blocked due to excessive normal requests ({total_requests_today} requests today)")
                        print("Dos Attack Detected")
                        
            except Exception as e:
                print(f"Error during model prediction: {e}")
        
        # If DOS attack detected by either method (model or request count), block the IP
        if dos_detected:
            blocked.objects.create(ipaddress=ip)
            return JsonResponse({"message": "blocked"})
    
    return JsonResponse({"message": "success"})


from datetime import datetime
from django.http import HttpResponse
from django.shortcuts import render
import logging

logger = logging.getLogger(__name__)

def s_log(request):
    # Handle GET request to log the IP address
  
    

    # Handle POST request for user login
    if request.method == 'POST':
        try:
            # Get IP from GET parameters
            ip = request.GET.get('ip')
            logger.info(f"Received GET request with IP: {ip}")
            
            if ip:
                # Split the IP address to remove the port if present
                ip = ip.split(':')[0]
                logger.info(f"Processed IP (without port): {ip}")
                
                # Create and save the IP request record
                try:
                    z = iprequest(
                        ipaddress=ip,
                        date=datetime.today(),
                        time=datetime.now().time()
                    )
                    z.save()
                    logger.info(f"Successfully saved IP record for {ip}")
                    return HttpResponse("IP logged successfully")
                except Exception as e:
                    logger.error(f"Failed to save IP record: {str(e)}")
                    return HttpResponse("Failed to log IP", status=500)
            else:
                logger.warning("No IP address found in GET request")
                return HttpResponse("No IP address provided", status=400)
                
        except Exception as e:
            logger.error(f"Error processing GET request: {str(e)}")
            return HttpResponse("Server error", status=500)
        try:
            uname = request.POST['uname']
            psw = request.POST['passw']
            logger.info(f"Login attempt for username: {uname}")

            res1 = log.objects.get(username=uname, password=psw)
            request.session['log'] = res1.pk

            if res1.usertype == 'admin':
                return HttpResponse("<script>alert('login success');window.location='/admin'</script>")
            elif res1.usertype == 'bank':
                users = branch.objects.get(login_id=request.session['log'])
                request.session['bank'] = users.pk
                return HttpResponse("<script>alert('login success');window.location='/bank'</script>")
            elif res1.usertype == 'user':
                users = user.objects.get(login_id=request.session['log'])
                request.session['user'] = users.pk
                return HttpResponse("<script>alert('login success');window.location='/user_home'</script>")

        except log.DoesNotExist:
            logger.warning(f"Failed login attempt for username: {uname}")
            return HttpResponse("<script>alert('Login failed. Please try again.');window.location='/login'</script>")
        except Exception as e:
            logger.error(f"Error during login: {str(e)}")
            return HttpResponse("<script>alert('An error occurred. Please try again.');window.location='/login'</script>")

    return render(request, 'login.html')