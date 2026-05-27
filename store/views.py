from django.shortcuts import render
from .models import TB_User, TB_Products, TB_Cart, TB_Order, TB_Payment, TB_Review
from django.http import HttpResponseRedirect
import datetime
from django.contrib import messages


# Create your views here.
def home(request):

    products = TB_Products.objects.all()

    return render(request, "home.html", {"products": products})


def register(request):
    if request.method=="POST":
        name=request.POST["name"]
        phone=request.POST["phone"]
        email=request.POST["email"]
        password=request.POST["pass"]
        role = request.POST['role']
        # print(".......",role)
        user_data=TB_User(name=name,phone=phone,email=email,password=password,user_role=role)
        user_data.save()
        # print(".......",user_data)
        return render(request,'login.html')
    else:
        return render(request,'register.html')
    
def login(request):
    if request.method=="POST":
        email=request.POST["email"]
        password=request.POST["pass"]
        user_data=TB_User.objects.all().filter(email=email,password=password,user_role='user')
        seller_data=TB_User.objects.all().filter(email=email,password=password,user_role='seller')
        admin_data=TB_User.objects.all().filter(email=email,password=password,user_role='admin')
        # print('...............................',seller_data)
        if user_data:
            for x in user_data:
                request.session["id"]=x.id
            # return render (request, "home.html")
            return HttpResponseRedirect("/home/")
        
        elif seller_data:
            for x in seller_data:
                # print('......................')
                request.session["id"]=x.id
            return render(request,"seller_home.html")
        
        elif admin_data:
            for x in admin_data:
                request.session["id"]=x.id
            return render(request,"admin_home.html") 
        
        else:
            return render(request,'login.html')
    else:
        return render(request,'login.html')
    
def admin_user(request):
    user_data=TB_User.objects.all()
    return render(request,'admin_users.html',{'user_data': user_data})
    
    
def add_product(request):
    if request.method=="POST":
        pro_name=request.POST["name"]
        pro_price=request.POST["price"]
        pro_qnty=request.POST["quantity"]
        pro_img=request.FILES["img"]
        seller_id = request.session["id"]
        seller = TB_User.objects.get(id=seller_id)
        product_data=TB_Products(seller=seller,pro_name=pro_name,pro_price=pro_price,pro_qnty=pro_qnty,pro_img=pro_img).save()
        return render(request,'seller_home.html')
    else:
        return render(request,'seller_add_pro.html')
    

def seller_products(request):
    seller_id = request.session["id"]
    product_data = TB_Products.objects.filter(seller_id=seller_id)
    return render(request,"seller_prods.html",{'product_data':product_data})



def delete_product(request, id):
    # pro_id=request.GET["id"]
    pro_data=TB_Products.objects.filter(id=id)
    pro_data.delete()
    return HttpResponseRedirect("/seller_products/")



def edit_product(request, id):
    if request.method=="POST":
        product_name=request.POST["name"]
        product_price=request.POST["price"]
        product_qunty=request.POST["quantity"]
        pro_id=request.POST["p_id"]
        product_data=TB_Products.objects.filter(id=pro_id).update(pro_name=product_name,pro_price=product_price,pro_qnty=product_qunty)
        return HttpResponseRedirect("/seller_products/")
    else:
        # product_id=request.GET["id"]
        product_data=TB_Products.objects.filter(id=id)
        return render(request,"seller_edit_pro.html",{'product_data':product_data,'product_id':id})
    

# Users

def user_view_pro(request):
    products=TB_Products.objects.all()
    return render(request,"products.html",{'product_data':products})

def user_product_details(request,id):
    # product_id=request.GET["id"]
    product_details=TB_Products.objects.filter(id=id)
    return render(request,"product_details.html",{'product_details':product_details})




def add_to_cart(request, id):
    my_id = request.session['id']
    pro_id = TB_Products.objects.get(id=id)
    user_id = TB_User.objects.get(id=my_id)
    number = request.GET['number']
    actual_qty = int(pro_id.pro_qnty)
    user_qty = int(number)
    if actual_qty < user_qty:
        messages.error(request, "Quantity not available")
        return HttpResponseRedirect(f'/product_details/{id}/')
    check = TB_Cart.objects.filter(product_id=pro_id,user_id=user_id,status='pending').exists()
    if check:
        messages.warning(request, "Product already in cart")
    else:
        actual_price = int(pro_id.pro_price)
        total = actual_price * user_qty
        TB_Cart(product_id=pro_id,user_id=user_id,total_qunatity=user_qty,total_price=total,status='pending').save()
        messages.success(request, "Product added to cart")
    return HttpResponseRedirect('/home/')


def view_cart(request):
    my_id=request.session['id']
    user=TB_User.objects.get(id=my_id)
    cart_data=TB_Cart.objects.filter(user_id=user)
    total=0
    for x in cart_data:
        total += int(x.total_price)
    return render(request,'cart.html',
    {
        'cart_data':cart_data,
        'total':total
    })


def order_items(request):
    my_id=request.session['id']
    if request.method=="POST":
        u_id=TB_User.objects.get(id=my_id)
        total_amount=request.POST['sub_total']
        date=datetime.datetime.now()
        cartlist=request.POST.getlist('cart_id')
        for x in cartlist:
            c_id=x
            cart_query=TB_Cart.objects.all().filter(id=c_id)
            for i in cart_query:
                p_id=i.product_id.id
                cart_item_id=i.id
                pr_id=TB_Products.objects.get(id=p_id)
                cr_id=TB_Cart.objects.get(id=cart_item_id)
                TB_Order(product_id=pr_id,user_id=u_id,cart_id=cr_id,total_amount=total_amount,date=date,status='Order placed',payment_status='Pending').save()
                last_orderid=TB_Order.objects.last().id
                obj_lastorderid=TB_Order.objects.get(id=last_orderid)
                TB_Payment(user_id=u_id, product_id=pr_id, order_id=obj_lastorderid).save()
        return render(request,'payment.html')
    else:
        return render(request,'payment.html')


def seller_orders(request):
    seller_id = request.session["id"]
    order_data = TB_Order.objects.filter(
        product_id__seller__id=seller_id
    )
    return render(
        request,
        'seller_order.html',
        {'order_data': order_data}
    )

def seller_dashboard(request):
    return render(request,'seller_home.html')

def admin_dashboard(request):
    return render(request,'admin_home.html')

def review(request):
    my_id = request.session['id']
    user = TB_User.objects.get(id=my_id)
    if request.method == "POST":
        review = request.POST['review']
        rating = request.POST['rating']
        date = datetime.datetime.now()
        TB_Review(user_id=user,review=review,rating=rating,date=date).save()
        return HttpResponseRedirect('/home/')
    else:
        return render(request, 'reviews.html')
    
def admin_review(request):
    review_data=TB_Review.objects.all()
    return render(request,'admin_reviews.html',{'review_data': review_data})
    
    

def payment(request):
    my_id=request.session['id']
    if request.method=="POST":
        card_number=request.POST['cardnumber']
        date=datetime.datetime.now()
        or_id=TB_Order.objects.last().id
        TB_Payment.objects.all().filter(order_id=or_id).update(date=date,card_number=card_number, payment_status='paid')
        TB_Cart.objects.all().filter(user_id=my_id).update(status='paid')
        TB_Order.objects.all().filter(id=or_id).update(payment_status='paid')
        messages.success(request, "Your order has been placed successfully!")
        return HttpResponseRedirect('/home/')
    else:
        return render(request,'payment.html')
    


    

def logout(request):
    request.session.flush()
    return render(request,'login.html')
    

    
    



    
