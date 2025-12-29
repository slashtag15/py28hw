class sev:
    def __init__(self,cos):
        self.cos=cos
    def dis(self):
        print("the fee of the space travel is ",self.cos)
class shutt(sev):
    def __init__(self,ss_mac,cos,ss_flc,ss_ttl):
        self.ss_mac=ss_mac
        self.ss_flc=ss_flc
        self.ss_ttl=ss_ttl
        sev. __init__(self,cos)
    def ssdiss(self):
       sev.dis(self)
       print("and the cost for maintaince is ",self.ss_mac,"and the cost for fule is ",self.ss_flc,"and the total cost for the space shuttl is ",self.ss_ttl)
ssmac=8930000000/20
ssflc=8930000000/40
ssttl=ssmac+ssflc+8930000000+1
ss=shutt(ssmac,8930000000,ssflc,ssttl)
ss.ssdiss()

class lshutt(sev):
    def __init__(self,lss_mac,cos,lss_flc,lss_ttl):
        self.lss_mac=lss_mac
        self.lss_flc=lss_flc
        self.lss_ttl=lss_ttl
        sev. __init__(self,cos)
    def lssdiss(self):
       sev.dis(self)
       print("and the cost for maintaince is ",self.lss_mac,"and the cost for fule is ",self.lss_flc,"and the total cost for the space shuttl is ",self.lss_ttl)
lssmac=9860000000/10
lssflc=9860000000/20
lssttl=lssmac+lssflc+9860000000+1
llss=lshutt(lssmac,9860000000,lssflc,lssttl)
llss.lssdiss()