SLUGS=['abonnement-pas-cher','abonnement-pas-cher-maroc','acheter-chatgpt-plus','chatgpt-plus-pas-cher-maroc','compte-prive-chatgpt-plus','abonnements-europe-francophone']
for s in SLUGS:
 f='fr/blog/'+s+'/index.html';h=open(f,encoding='utf-8').read()
 assert '212612039090' in h,s
 h=h.replace('212612039090','212726634456')
 assert 'wa.me/212726634456?text=Bonjour%20Said%20Digital%20(from%20/fr/blog/'+s+'/))' in h or 'wa.me/212726634456' in h
 open(f,'w',encoding='utf-8').write(h);print('fixed',s)
open('seo-batch51-notes.txt','a',encoding='utf-8').write('WhatsApp CTA number corrected to site number 212726634456 on all 6 pages (source tag preserved).\n')
