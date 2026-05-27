from django.db import models

# Create your models here.
class TB_User(models.Model):
    name=models.CharField(max_length=50,default='')
    phone=models.CharField(max_length=10,default='')
    email=models.EmailField(default='')
    password=models.CharField(max_length=10,default='')
    user_role=models.CharField(max_length=50,default='')

class TB_Products(models.Model):
    seller = models.ForeignKey(TB_User,on_delete=models.CASCADE,blank=True,null=True)
    pro_name=models.CharField(max_length=50,default='')
    pro_price=models.CharField(max_length=25,default='')
    pro_qnty=models.CharField(max_length=100,default='')
    pro_img=models.ImageField(upload_to='pro_img/',default='')


class TB_Cart(models.Model):
    product_id=models.ForeignKey(TB_Products,on_delete=models.CASCADE,blank=True,null=True)
    user_id=models.ForeignKey(TB_User,on_delete=models.CASCADE,blank=True,null=True)
    total_qunatity=models.CharField(max_length=50,default='')
    total_price=models.CharField(max_length=25,default='')
    status=models.CharField(max_length=25,default='')

class TB_Order(models.Model):
    product_id=models.ForeignKey(TB_Products,on_delete=models.CASCADE,blank=True,null=True)
    user_id=models.ForeignKey(TB_User,on_delete=models.CASCADE,blank=True,null=True)
    cart_id=models.ForeignKey(TB_Cart,on_delete=models.CASCADE,blank=True,null=True)
    # seller_id=models.ForeignKey(TB_User,on_delete=models.CASCADE,blank=True,null=True)
    total_amount=models.CharField(max_length=50,default='')
    date=models.CharField(max_length=25,default='')
    status=models.CharField(max_length=25,default='')
    payment_status=models.CharField(max_length=25,default='')


class TB_Payment(models.Model):
    order_id=models.ForeignKey(TB_Order,on_delete=models.CASCADE,blank=True,null=True)
    product_id=models.ForeignKey(TB_Products,on_delete=models.CASCADE,blank=True,null=True)
    user_id=models.ForeignKey(TB_User,on_delete=models.CASCADE,blank=True,null=True)
    total_amount=models.CharField(max_length=50,default='')
    date=models.CharField(max_length=25,default='')
    card_number=models.CharField(max_length=20,default='')
    payment_status=models.CharField(max_length=25,default='')

class TB_Review(models.Model):
    user_id = models.ForeignKey(TB_User, on_delete=models.CASCADE,blank=True,null=True)
    review = models.CharField(max_length=80,default='')
    rating = models.IntegerField(max_length=50,default='')
    date = models.DateTimeField(max_length=20,default='')


