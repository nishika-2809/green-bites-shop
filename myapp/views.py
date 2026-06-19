from django.shortcuts import redirect, render
from.models import *
from django.contrib.auth.models import User
from django.contrib import messages


# Create your views here.
def home(req):
    data=Productdb.objects.all()
    carousel=Productdb.objects.all()[:10]

    return render(req,'home.html',{'data':data,'carousel':carousel})
def aboutus(req):
    return render(req,'aboutus.html')
def contact(req):
    return render(req,'contact.html')
def savedata (req):
    if req.method=='POST':
        na=req.POST.get('ename')
        eem=req.POST.get('eemail')
        mes=req.POST.get('emessage')
    obj=Ecommercedb(name=na,email=eem,message=mes)
    obj.save()
    return redirect(home)

      
def cart(req):
    return render(req,'cart.html')
def cartdata(req):
    if req.method=='POST':
        na=req.POST.get('uname')
        pna=req.POST.get('pname')
        qty=req.POST.get('qty')
        pr=req.POST.get('pprice')
        tpr=req.POST.get('tprice')
        obj=Cartdb(username=na,pname=pna,quantity=qty,price=pr,tprice=tpr)
        obj.save()
        messages.info(req,'Added to Cart')

        return redirect(carttable)
def checkout(req):
    return render(req,'checkout.html')
    
def checkoutdata(req):
    if req.method=='POST':
        na=req.POST.get('name')
        ad=req.POST.get('aname')
        town=req.POST.get('tname')
        pc=req.POST.get('pname')
        mob=req.POST.get('mname')
        em=req.POST.get('ename')
        order=req.POST.get('oname')

        obj=Checkoutdb(
            username=req.session['uname'],
            name=na,
            address=ad,
            town=town,
            postcode=pc,
            mobile=mob,
            email=em,
            ordernotes=order
        )
        obj.save()

        return redirect(bill)
def carttable(request):
    data = Cartdb.objects.filter(username=request.session['uname'])

    for i in data:
        product = Productdb.objects.filter(productname=i.pname).first()
        i.product_image = product.image if product else None

    return render(request, 'carttable.html', {'data': data})
def Cartdelete(request,dataid):
    remv=Cartdb.objects.filter(id=dataid)
    remv.delete()
    return redirect(carttable)



def shop(req):
    data=Productdb.objects.all()
    return render(req,'shop.html',{'data':data})
def singlepage(req,dataid):
    pro_single=Productdb.objects.get(id=dataid)
    return render(req,'singlepage.html',{'pro_single':pro_single})



def login(req):
    return render(req,'login.html')
def signup(req):
    if req.method=='POST':
        una=req.POST.get('uname')
        email=req.POST.get('address')
        psd=req.POST.get('password')
        con=req.POST.get('confirm')
    obj=userdb(username=una,email=email,password=psd,confirm=con)
    obj.save()
    return redirect(login)
def userlogin(req):
    if req.method=='POST':
        una=req.POST.get('uname')
        psd=req.POST.get('password')
        if userdb.objects.filter(username=una,password=psd).exists():
            req.session['uname']=una
            req.session['password']=psd
            messages.success(req,'login successfully!')
            return redirect(home)
        else:
            return redirect(login)
    else:
        return redirect(login)
def logout(req):
    del req.session['uname']
    del req.session['password']
    return redirect(login)



from datetime import date

def bill(request):
    data = Checkoutdb.objects.last()

    products = Cartdb.objects.filter(
        username=request.session['uname']
    )

    grand_total = 0

    for item in products:
        grand_total += int(item.tprice)

    messages.warning(request, 'Ordered successfully')

    return render(request, 'bill.html', {
        'data': data,
        'products': products,
        'grand_total': grand_total,
        'today': date.today()
    })
