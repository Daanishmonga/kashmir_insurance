"""Creates synthetic policies.csv. Not real Policybazaar data."""
import csv, random, datetime as dt
random.seed(7)
districts = {'Srinagar':30,'Anantnag':14,'Baramulla':13,'Budgam':10,'Pulwama':8,'Kupwara':8,'Kulgam':5,'Bandipora':4,'Shopian':4,'Ganderbal':4}
# product: (weight, min premium, max premium, commission rate, chance of purchase); all assumed
products = {'Health':(30,6000,30000,.15,.34),'Term Life':(15,8000,40000,.20,.22),'Car':(22,3000,25000,.12,.45),
            'Two-Wheeler':(25,900,4000,.10,.55),'Travel':(3,500,5000,.12,.40),'Home':(5,2000,12000,.15,.25)}
pick = lambda d, w: random.choices(list(d), w)[0]
with open('policies.csv','w',newline='') as f:
    out = csv.writer(f)
    out.writerow(['quote_id','quote_date','district','product','channel','issued','premium_inr','commission_inr'])
    for i in range(1,3001):
        p = pick(products,[v[0] for v in products.values()])
        _,lo,hi,rate,chance = products[p]
        sold = int(random.random() < chance)
        prem = random.randrange(lo,hi,100) if sold else 0
        out.writerow([f'Q{i:05}', dt.date(2026,1,1)+dt.timedelta(random.randrange(365)),
            pick(districts,list(districts.values())), p, random.choices(['Online','Phone','Agent'],[50,30,20])[0],
            sold, prem, round(prem*rate,2)])
