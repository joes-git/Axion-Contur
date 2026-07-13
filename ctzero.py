# contur-plot contur_run.db CGtil CaPhi -eg ctzero

# Draw the bare coupling grid.
# Should all return 1 if above val, 0 otherwise.
# ---------------------------------------------------------------------

aS = 0.1184
m_top = 172.76
theta_W = 0.23
aEWM1 = 0.00781860828
fa = 1000
lam = 10000

def ctline(paramDict,val=0):
    import numpy as np
    #return 1 if  above, 0 if below
    # 'CBtil', 'CG', 'CGtil', 'CWtil', 'CaPhi', 'aEWM1', 'aS', 'max', 'pi', 'theta_W'

    pts=[]
    vals=[]
    CGtil_list=np.linspace(-1,1,500)
    CaPhi_list=np.linspace(-15,15,500)

    Ct_0_factor = aS / (8 * np.pi)
    CG_0_factor = aS * 4/(3*np.pi) * ( 3*np.log((lam/m_top)**2) - 4 - 2/3*np.pi**2 + 1/2*np.pi**2)

    for CGtil in CGtil_list: 
        for CaPhi in CaPhi_list:
            temp=dict.fromkeys(paramDict)
            temp["CaPhi"]=CaPhi
            temp["CGtil"]=CGtil
            pts.append(temp)
            CG = (CGtil + Ct_0_factor * CaPhi) / (1 + Ct_0_factor*CG_0_factor)
            Ct_0 = (CaPhi - CG_0_factor * CGtil) / (1 + Ct_0_factor * CG_0_factor)

            exc = -1
            if Ct_0 > val:
                exc = 1
            vals.append(exc)

    return pts, vals, False, "white"

def cgline(paramDict,val=0):
    import numpy as np
    #return 1 if  above, 0 if below
    # 'CBtil', 'CG', 'CGtil', 'CWtil', 'CaPhi', 'aEWM1', 'aS', 'max', 'pi', 'theta_W'

    pts=[]
    vals=[]
    CGtil_list=np.linspace(-1,1,500)
    CaPhi_list=np.linspace(-15,15,500)


    Ct_0_factor = aS / (8 * np.pi)
    CG_0_factor = aS * 4/(3*np.pi) * ( 3*np.log((lam/m_top)**2) - 4 - 2/3*np.pi**2 + 1/2*np.pi**2)

    for CGtil in CGtil_list: 
        for CaPhi in CaPhi_list:
            temp=dict.fromkeys(paramDict)
            temp["CaPhi"]=CaPhi
            temp["CGtil"]=CGtil
            pts.append(temp)
            CG = (CGtil + Ct_0_factor * CaPhi) / (1 + Ct_0_factor*CG_0_factor)
            Ct_0 = (CaPhi - CG_0_factor * CGtil) / (1 + Ct_0_factor * CG_0_factor)

            exc = -1
            if CG > val:
                exc = 1
            vals.append(exc)

    return pts, vals, False, "white"


def cghalf(paramDict):
    return cgline(paramDict,0.5)

def cgmhalf(paramDict):
    return cgline(paramDict,-0.5)

def ct5(paramDict):
    return ctline(paramDict,5)

def ctm5(paramDict):
    return ctline(paramDict,-5)

def ct10(paramDict):
    return ctline(paramDict,10)

def ctm10(paramDict):
    return ctline(paramDict,-10)

