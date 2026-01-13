from django.shortcuts import render
from django.http import HttpResponse

def str2int(s):
    try:
        return int(s)
    except:
        return 0

def str2float(s):
    try:
        return float(s)
    except:
        return 0

def homePage(request):
    res={'author' : 'Stalin'}
    return render(request,'app1er1/er1.html',res)

def er1ucalculate(request):
    rno=sname=m1=m2=total=avg=result=''

    if request.method == 'POST':
        rno=request.POST['numrno']
        rno=str2int(rno)

        sname=request.POST['tbxsname']

        m1=request.POST['numm1']
        m1=str2float(m1)

        m2=request.POST['numm2']
        m2=str2float(m2)

        total = m1 + m2
        avg= total/2
        result='Pass' if m1 > 34.4 and m2 > 34.4 else 'Fail'
    
    res={
        'rno':rno,
        'sname':sname,
        'm1':m1,
        'm2':m2,
        'total':total,
        'avg':avg,
        'result':result,
        'author':'Stalin'
    }

    return render(request,'app1er1/er1.html',res)