G='grad'; R='research'; I='intro'
def lec(ids,spk,tp,lv=G): return [(i,spk,tp,lv) for i in ids]
# 1 Les Houches 2022 (Statistical Physics and Machine Learning): one small course per lecturer
LH=[('bahri',['lwePEWAjSaQ','yt9-Leh8twQ','lRS2wiyGIlg'],'Yasaman Bahri',['dltheory','scaling']),
 ('hanin',['mEdUi8gu3vE','o4tDhCJTu0M'],'Boris Hanin',['dltheory','scaling']),
 ('biroli',['yIyLQ_UmxsY','uKHQzGXYq7w','tWKhN9CDLN8','nYVT5onfJvk','6kJ-QLcuINQ'],'Giulio Biroli',['statphys','highdim']),
 ('kempe',['j5emVzI0xxg','rBkZiD8Esqg','g7hE0xL6ap4','0wJND-FmwJ4','6zQ1gFIgd18'],'Julia Kempe',['scaling','dltheory']),
 ('lecun',['_IqJCWsSo6M','P2podqIHR98','FDIW3eAr-U0','Grhz8RXYfxw'],'Yann LeCun',['unsup','mlfound']),
 ('monasson',['cEnYF4X_QGQ','Fh-dGAqGzMQ','66D_XkfnDiE','yX3gtU4z-FM','urLYt1GRcfE','GqR1sQZfroI'],'Rémi Monasson',['statphys','physics']),
 ('montanari',['QPSMMWR-Kmk','qeHnAYVn9ro','vVLWKNRX0P0','7kBbydTjFkQ','fWIqCm9veRc'],'Andrea Montanari',['dltheory','highdim']),
 ('sompolinsky',['sJswk8JhdOk','UQJczW57u-U','h6l9QbDfVDg','jmu4kqCxaOY','Oe7bPcC4uiI','I8lfF0kSEQg'],'Haim Sompolinsky',['statphys']),
 ('srebro',['tMxdeEb5O2Q','z2g1vhFQO6k','rtSB8SStcN8','iQbKxFBrGBM','6BRH4BvhEdA','rpm2NIwriL8'],'Nathan Srebro',['mlfound','dltheory']),
 ('vanden-eijnden',['pHLPgLz7y88','KUWYL_nFqe4','ptTnFeDxkc0','vQSr4srbQ3E'],'Eric Vanden-Eijnden',['unsup','dltheory'])]
for sid,ids,spk,tp in LH:
    ser('les-houches-2022-'+sid,spk+' — Les Houches 2022','statphys','course',lec(ids,spk,tp),school='Les Houches 2022 — Statistical Physics and Machine Learning')
ser('les-houches-2022-barak','Boaz Barak — Les Houches 2022','statphys','course',lec(['PLyK7ADl0bw','LFSXmvm_scA','B6qhUuMm4kY','55hvhERFvFw','Y0wsSb5mVUQ','axooQwKVTKs','-d-mUM91NlQ'],'Boaz Barak',['dltheory','mlfound']),school='Les Houches 2022 — Statistical Physics and Machine Learning')
add('UDBH3OJaor8','Matthieu Wyart',['dltheory'],G)  # a single lecture: listed with the talks
# 2 Physics of Learning survey lectures
pol=[('A9V_VEkgkGE','Cengiz Pehlevan',['statphys','scaling']),('O3pQR4XH7UQ','Matthieu Wyart',['statphys','dltheory']),('x3DrcQs3Lk8','Julia Kempe',['statphys','scaling']),
 ('ua9wjI3805c','James Halverson',['statphys','physics']),('U0287BnDQGg','Bernd Rosenow',['statphys','dltheory']),('A2IWWceVbpk','Miranda Cheng',['statphys','physics']),
 ('nZaE_leqF6Y','Eva Silverstein',['statphys','dltheory']),('oPIqhsjwzSs','Surya Ganguli',['statphys']),('hcRN2Xo5O4I','Yuhai Tu',['statphys','dltheory']),
 ('0HC0ptZoMn4','Michael Douglas',['statphys','mlfound']),('Rx04_kAX0CA','Florent Krzakala',['statphys','dltheory']),('mZ_DpkL95os','Maissam Barkeshli',['statphys','dltheory']),
 ('6SbbTxcYqyI','Julia Kempe',['statphys','scaling']),('Oz9rGYZRXxs','Lenka Zdeborová',['statphys','dltheory'])]
for a,b,c in pol: add(a,b,c,G)  # separate talks, listed with the talks
# 3 Simons collaboration meeting 2026
mt=[('Qp_lTq2zC2Y','Surya Ganguli',['statphys'],'20260924'),('w2thrO5Xkug','Cengiz Pehlevan',['scaling','statphys'],'20260924'),
 ('2JBPy2NdIXw','Andrea Montanari',['dltheory','highdim'],'20260924'),('1mjxmQbrQos','Yasaman Bahri',['dltheory','statphys'],'20260924'),
 ('HI7c6cT_BO0','Eva Silverstein',['dltheory','statphys'],'20260924'),('pI1VzLYuxlM','Andrew Saxe',['dltheory'],'20260925'),
 ('6rNv0YSqOos','Michael Douglas',['mlfound','statphys'],'20260925'),('J2Sje7qVQw4','Matthieu Wyart',['unsup','statphys'],'20260925')]
for a,b,c,d in mt: add(a,b,c,R,d)  # separate talks, listed with the talks
# 4 APS 2025 summer school
APS='Applied Probability Society Summer School 2025 — Theory of Neural Networks'
ser('aps-2025-loureiro','Bruno Loureiro — APS Summer School 2025','dltheory','course',lec(['jPEE8h_Sy1U','ah4ehCyUTOo','0biIjmxJmvc','Pdaog70Wik8','lHtrKQXDgy8'],'Bruno Loureiro',['dltheory','statphys']),school=APS)
ser('aps-2025-telgarsky','Matus Telgarsky — APS Summer School 2025','dltheory','course',lec(['OjyPVFX-fAY','rLFNU9c1hr4','Tp8XV_u1vxw'],'Matus Telgarsky',['dltheory']),school=APS)
ser('aps-2025-koltchinskii','Vladimir Koltchinskii — APS Summer School 2025','highdim','course',lec(['DTqK6YoOJAM','gdf--j2oPyg','jsrbe0xYlzk'],'Vladimir Koltchinskii',['highdim','mlfound']),school=APS)
# 5 ICTP spring college 2026
ser('ictp-2026-statphys-ml','ICTP Spring College 2026 — A Statistical Physics Perspective on the Theory of Machine Learning','statphys','course',
  lec(['RXzWXf5PzEE','HGGkMr-LVZc','ng3udztmv0U','5-1EBobEjj4','qaKKkGmqCZ0','UfpV8kmTU5I','HQ0KrRHPRJk','pDsi7ZJwdqY','tsopdw8429I'],'Mauro Pastore',['statphys']))
# 6 Simons DLT summer school 2022
dl=[('pb9LQV3fytE','Spencer Frei',['mlfound','dltheory'],'20220801'),('PqentqYpUXk','Spencer Frei',['mlfound','dltheory'],'20220802'),
 ('bSJZQVNiLP0','Matus Telgarsky',['dltheory'],'20220802'),('NeTUt5TJOiY','Nathan Srebro',['dltheory'],'20220802'),
 ('8mO1CFfpbRE','Nathan Srebro',['dltheory'],'20220803'),('cg9s7jpWgck','Neil Mallinar & Jamie Simon',['scaling','dltheory'],'20220803'),
 ('D1goNoWi_3U','Ahmed El Alaoui',['statphys','highdim'],'20220803'),('as2RSNAUPzU','Ahmed El Alaoui',['statphys','highdim'],'20220804'),
 ('E63sQnG1dz0','Ahmed El Alaoui',['statphys','highdim'],'20220804'),('DD0RBODEE78','Song Mei',['scaling','dltheory'],'20220805'),
 ('33m_TabqhGw','Subhabrata Sen',['highdim'],'20220805'),('Jpu3kQv39L4','Ethan Dyer',['scaling'],'20220805')]
ser('simons-dlt-summer-school-2022','Simons Institute 2022 — Deep Learning Theory Workshop and Summer School','dltheory','school',[(a,b,c,G,d) for a,b,c,d in dl])
# 7 Hanin UChicago
ser('hanin-math-of-deep-learning','Boris Hanin — Mathematics of Deep Learning (UChicago lectures)','dltheory','course',
  lec(['4SVWo5kspR8','nz5I9Nze6CM','2rSi7iYuhRU','PlQs3IdWBmg','4mtlk_HnwV8'],'Boris Hanin',['dltheory']))
# 8 Krzakala Beg Rohu
ser('krzakala-beg-rohu-2017','Florent Krzakala — Compressed Sensing, Neural Networks, Machine Learning (Beg Rohu 2017)','statphys','school',
  lec(['ervdNlDoXzY','TMUY84fDjXY','RAhWMXTNLI4','bVINYdSnm1E'],'Florent Krzakala',['statphys','highdim']))
# 9 IHES Biroli
ser('ihes-biroli-diffusion','Giulio Biroli — Generative AI and Diffusion Models: a Statistical Physics Analysis (IHES)','unsup','course',
  lec(['9b26lbsIt8c','2yXN6uIaXB4','3UDPi0UQ90E'],'Giulio Biroli',['unsup','statphys']))
# 10 IHES Ben Arous
ser('ihes-ben-arous-rmt','Gérard Ben Arous — Random Matrices and Dynamics of Optimization in Very High Dimensions (IHES)','highdim','course',
  lec(['nzr5C0W0nnc','9dayqi1-dhE','FeQAPrae13A','irJ_GK_yXqg'],'Gérard Ben Arous',['highdim','dltheory']))
# 11 Neel Nanda
ser('neel-nanda-walkthroughs','Neel Nanda — Mechanistic Interpretability Walkthroughs','interp','course',
  lec(['bOYE6E8JrtU','dsjUDacBw8o'],'Neel Nanda',['interp','mlfound'],I)
 +lec(['KV5gbOmHbjU','dCkQQYwPxdM','R3nbXgMnVqQ','gzwj0jWbvbo','b9xfYBKIaX4','ob4vuiqG2Go','o0FppeD_xXQ','IQEDEZYJS8E','kkfLHmujzO8','Tgq7E4YcPKQ','XZX_CFfVgIc','_KoUcwCoID4'],'Neel Nanda',['interp']))
# 12 Goodfire Stanford
ser('stanford-mech-interp-goodfire','Stanford guest lectures on mechanistic interpretability (Goodfire)','interp','course',
  [('78Xa8VkH7-g','Atticus Geiger',['interp'],G),('Cx3JlXDwMaU','Jack Merullo',['interp'],G),('q-yo6TPRPVk','Ekdeep Singh Lubana',['interp'],G)])

# ---- single talks
S=[
# statphys / feature learning
('TLHYwbrhGJc','Lenka Zdeborová',['statphys'],I),('hECIITnOGho','Lenka Zdeborová',['dltheory','statphys'],R),
('uUUeTYzMu0Q','Florent Krzakala',['statphys','dltheory'],R),('SevHEAo2MHg','Florent Krzakala',['dltheory','highdim'],R),
('hJUroPhcMRg','Florent Krzakala',['dltheory'],R),('-7ehdGhHM7g','Florent Krzakala',['statphys','dltheory'],R),
('R_Tl5GheXWg','Bruno Loureiro',['dltheory'],R),('sgZ1P1wu14I','Denny Wu',['dltheory'],R),('ABJwRIDQkkM','Denny Wu',['dltheory'],R),
('nKoeBwgMLpQ','Denny Wu',['dltheory','scaling'],R),('cE-Q5jPRRik','Lénaïc Chizat',['dltheory'],R),
('eMFqg-B0oPE','Andrea Montanari',['dltheory'],R),('bjRqmlI_SFs','Andrea Montanari',['dltheory','highdim'],R),
('NgRWunFqitI','Emmanuel Abbe',['dltheory'],R),('07PXcIr79VA','Emmanuel Abbe',['dltheory'],R),
('MYyBMsBwEy4','Joan Bruna',['dltheory'],R),('CjtXrWJj16c','Joan Bruna',['dltheory','mlfound'],G),
('26Iqd_Pv94U','Song Mei',['dltheory'],R),('XpU3mDKJOak','Greg Yang',['dltheory','scaling'],R),
('YzR2gZrsdJc','Dan Roberts',['dltheory','statphys'],G),('JR2Ox3BZ1rc','Jamie Simon',['dltheory'],G),
('-QF_jX8L0nw','Surya Ganguli',['statphys','dltheory'],G),('opMnuRnfaX0','Surya Ganguli',['statphys','dltheory'],G),
('qXEuY6qLISE','Surya Ganguli',['mlfound','statphys'],G),('u8Vm1n_LAZU','Marylou Gabrié',['statphys'],R),
# scaling
('sNfkZFVm_xs','Jared Kaplan',['scaling'],I),('Suhp3OLASSo','Jared Kaplan',['scaling'],G),('MUvFuZpxLU8','Yasaman Bahri',['scaling'],R),
('8kax6scOskM','Cengiz Pehlevan',['scaling'],R),('PC-eaqv5EnI','Cengiz Pehlevan',['scaling'],G),
('WcWFFiPRslM','Blake Bordelon',['scaling','dltheory'],R),('0998FJhPdj8','Blake Bordelon',['scaling','dltheory'],R),('XZyFwz5_vro','Blake Bordelon',['dltheory','statphys'],R),
('XC0M1CA51xU','Elliot Paquette',['scaling','highdim'],R),('D9x3DT16mGg','Julia Kempe',['scaling'],R),
('FQk2YSgYLmU','Sasha Rush',['scaling'],G),('6Q-ESEmDf4Q',None,['scaling'],I),
# unsup / data structure
('x1Zu14DYcdE','Sebastian Goldt',['unsup','dltheory'],G),('ZSwFnMzy00Y','Sebastian Goldt',['unsup','dltheory'],R),('roL-YAKcKmQ','Sebastian Goldt',['unsup','dltheory'],R),
('lmm3rCFyzm8','Giulio Biroli',['unsup','statphys'],R),('yLYUgC-RsVo','Marc Mézard',['unsup','statphys'],R),
('lbdol4hEydw','Marylou Gabrié',['unsup'],R),('lzYwzIkO89Q','Dmitry Krotov',['unsup'],R),('a6TGURU_wLE','Qing Qu',['unsup'],R),
('yUmDRxV0krg','Yann LeCun',['unsup'],G),('m17B-cXcZFI','Yann LeCun',['unsup'],G),('TIOZX4MqJO4','Surya Ganguli',['unsup'],R),
('AKMuA_TVz3A','Ilya Sutskever',['unsup','mlfound'],G),
# interp
('2Rdp9GvcYOE','Chris Olah',['interp'],G),('vRQs7qfIDaU','Josh Batson',['interp'],G),('sQar5NNGbw4',None,['interp'],G),
('fN5x8X48Hic','Andy Arditi',['interp'],R),('tILPh-DBZQA','Andy Arditi',['interp'],R),
('JcvM3ey-eEI',None,['interp','dltheory'],R),('uA19kr95zG8','Victor Veitch',['interp'],R),('nbuCGBhf_Og',None,['interp'],R),
('1_xH2mUFpZw',None,['interp','unsup'],R),('37CUO4WGiQ4','David Bau',['interp'],I),('eVlGeHA2Cnw','Joshua Engels',['interp'],R),
('M7nxLfKC9pY','David Chanin',['interp'],G),('n6Dcl6Uf73s','Neel Nanda',['interp'],I),('yG3TxLPO_Uc','Neel Nanda',['interp'],G),
('nRrt7AczYV4','Max Tegmark',['interp'],R),('lfwT79Hgytc',None,['interp'],I),
# mlfound
('uIsej_SIIQU','Ankur Moitra',['mlfound'],G),('9L3i4rqcGG8','Daniel Hsu',['mlfound'],I),
# highdim
('19437CA7sCg','Cynthia Rush',['highdim'],G),('5tdFGcdYUDI','Cynthia Rush',['highdim'],G),
('K39u-TDwN4E','Michael W. Mahoney',['highdim'],G),('pK7nXj0ObXo','Jeffrey Pennington',['highdim','dltheory'],R),
('LDewS5arvXA','Zhenyu Liao',['highdim'],R),('qjsareg0Evs','Romain Couillet',['highdim'],R),
# physics
('-J5lPwhGt6Y','Giorgio Parisi',['physics'],I),('bi8dOrME5yo','Marc Mézard',['physics'],G),('NAGttyeGVGY','Marc Mézard',['physics','statphys'],G),
('ZsOtmbQTKW4','Marc Mézard',['physics','statphys'],G),('qk9iQIL4olM','Marc Mézard',['physics','statphys'],G),
('8zt9TYvYLxg','Marc Mézard',['physics','statphys'],G),('6XYi00BuCng','Andrea Montanari',['physics','highdim'],R),
('j70NgYLjapM','James Halverson',['physics','dltheory'],G),('Bm0W6LfzQhs','James Halverson',['physics'],R),
]
for it in S: add(*it)

# ==== Added 2026-12-18 ====
# (talks already in the catalog above are left out here)
def course(sid,title,school,spk,ids,tp,lv=G,kind='course'):
    ser(sid,title,tp[0],kind,lec(ids,spk,tp,lv),school=school)
# Beg Rohu 2018: Deep Learning and Statistical Physics (one course per lecturer; single lectures go to the talks)
BR18='Beg Rohu 2018 — Deep Learning and Statistical Physics'
course('beg-rohu-2018-kurchan','Jorge Kurchan — Beg Rohu 2018',BR18,'Jorge Kurchan',['6Mgmwv1gr0E','ug_1iOBenYc','y152TB07NeE','7-nnha72IAo','fIp0Az66tQw'],['statphys','physics'])
course('beg-rohu-2018-bottou','Léon Bottou — Beg Rohu 2018',BR18,'Léon Bottou',['5S0YEleyPas','5mpU_IA6qho','k0mmjNEeqFo'],['mlfound','dltheory'])
course('beg-rohu-2018-ben-arous','Gérard Ben Arous — Beg Rohu 2018',BR18,'Gérard Ben Arous',['SMQMc47GHas','jWU1SVIcdfk','GKs4BN2Ocls','SZ66RLHRQng','WZ3AE1RQ_es','Pyx3ImWAt9Q'],['highdim','statphys'])
course('beg-rohu-2018-mezard','Marc Mézard — Beg Rohu 2018',BR18,'Marc Mézard',['IiupsyYM8fQ','bXr6HyrMR_4','hZECzgY23Bs','OaxFpq3bu84'],['statphys'])
course('beg-rohu-2018-mallat','Stéphane Mallat — Beg Rohu 2018',BR18,'Stéphane Mallat',['PVirThf1iyY','Zq2PiNys6fs','-hl6rMv-v6Q','PCOe_xF4_i8'],['dltheory','mlfound'])
course('beg-rohu-2018-sompolinsky','Haim Sompolinsky — Beg Rohu 2018',BR18,'Haim Sompolinsky',['542QXIFlw6Y','c_ez2O2QnCM','s7QIGFOJTvE','6w-41I57QHE','Q5VDFVJgPFw','1Kha53xM7W8','m85lyfYzTyc','c_AeKLXagxs'],['statphys'])
add('kLN613yeI2Q','Florent Krzakala',['statphys'],G)
add('m56aSOtI3NA','Joan Bruna',['dltheory'],G)
# ICTS Statistical Physics of Machine Learning 2020 (all of it)
IC20='ICTS 2020 — Statistical Physics of Machine Learning'
course('icts-2020-ben-arous','Gérard Ben Arous — Exploring the random landscapes of inference (ICTS 2020)',IC20,'Gérard Ben Arous',['pEt46b43xlw','rrxfjhPFoSs','GAZS7UoOPXw'],['highdim','statphys'])
course('icts-2020-mezard','Marc Mézard — Statistical physics, inference and AI (ICTS 2020)',IC20,'Marc Mézard',['BATiiKZFsCk','8A7OvKeOgus','r3E1bZ3atqs'],['statphys'])
course('icts-2020-netrapalli','Praneeth Netrapalli — First-order convex optimization (ICTS 2020)',IC20,'Praneeth Netrapalli',['C81FvUxKtiU','F2t1ieqCItQ'],['mlfound'])
for vid,spk,tp in [('p3zZTthoLIQ','Praneeth Netrapalli',['mlfound']),('qZtW0l20DB8','Pratik Chaudhari',['dltheory']),('4enxUOEOP2Q','Hariharan Narayanan',['highdim']),
  ('BfoBQTF55Ro','Simona Cocco',['statphys','unsup']),('_M9B2FuZu7M','David Saad',['statphys','dltheory']),('Klxhyv3yXdY','Piyush Srivastava',['statphys']),
  ('aj17gHNZNIo','Serge Gratton',['mlfound']),('P-KEYIi-QA0','Serge Gratton',['mlfound']),('-Tk1B_H4Kd8','Lénaïc Chizat',['dltheory']),
  ('3wtG03VMSic','Cynthia Rush',['statphys','highdim']),('OG3WQFuiQzw','Nisheeth Vishnoi',['mlfound']),('uKYrU2LNGZY','Stefano Spigler',['dltheory','statphys']),('KDURMipDQpg','Mario Geiger',['dltheory'])]:
    add(vid,spk,tp,G)
# ICTS Data Science: Probabilistic and Optimization Methods II (only the on-topic lectures)
ICDS='ICTS — Data Science: Probabilistic and Optimization Methods II'
course('icts-ds2-montanari','Andrea Montanari — The mathematics of large ML models (ICTS)',ICDS,'Andrea Montanari',['_fF6z1wMhCI','mGuKFFQXjmc','yRDauxgj3wU'],['dltheory','highdim'])
course('icts-ds2-pehlevan','Cengiz Pehlevan — Mean-field theory of neural feature dynamics (ICTS)',ICDS,'Cengiz Pehlevan',['fUw0IsnSs4E','CT8x7Ntwee8'],['dltheory','scaling'])
course('icts-ds2-nagaraj','Dheeraj Nagaraj — An introduction to diffusion and flow models (ICTS)',ICDS,'Dheeraj Nagaraj',['SPgj84dG3vk','-tdGK3UqeAs','Qugn4w9qyPM','zBpi-P3mZm0'],['unsup'])
course('icts-ds2-makkuva','Ashok Makkuva — How LLMs learn structured data (ICTS)',ICDS,'Ashok Makkuva',['2LI989JkRgE','eiDZ9nQuPsE'],['dltheory','unsup'])
# Beg Rohu 2021 (only the on-topic lecturers)
BR21='Beg Rohu 2021'
course('beg-rohu-2021-ganguli','Surya Ganguli — Beg Rohu 2021',BR21,'Surya Ganguli',['OmSzWFjSOZs','a8x9Yhoku3Q','T7jrDiEdQns','ZMvDX4kTXtg'],['statphys','dltheory'])
course('beg-rohu-2021-vanden-eijnden','Eric Vanden-Eijnden — Beg Rohu 2021',BR21,'Eric Vanden-Eijnden',['DTeh7-BqlDo','Gaj0GOprEF0'],['unsup','dltheory'])
# Montanari, Online Open Probability School
course('oops-montanari','Andrea Montanari — Mean field methods in high-dimensional statistics and nonconvex optimization (OOPS)',None,'Andrea Montanari',['6a8zWbdzelU','K1T6TCHXTpE','xplAu4F4ALU','doOxBlPoapc','Jlqqk4I5fpI'],['highdim','statphys'])
# Speicher, Random Matrices and Machine Learning
course('speicher-rm-ml','Roland Speicher — High-dimensional analysis: random matrices and machine learning',None,'Roland Speicher',
  ['ueMufuzD3RA','WzudInluI-0','kIBoJEXPB4w','m_-XXrWlBmA','Knobw35s6RU','qBopYmi0p5Q','cCtWiyPqJio','mFllGQPX0KM','rJ0sTwqD7iY','3FFaopNV7xw','isLIlb4GAss','Ehy_sU_muEM','ifOKsbktbok','ekV6rWW5tAA','BIHQxBQSCGM',
   '0sP_l_lif3o','tzuABpmgPFY','b-DkVBoMKms','jGvQB3bKVyQ','Es59qcUoryo','FHaNH45fbkU','QiEZgbrJuc8','KsoCB1pQg_o','nk8MIpI6Beo','u0IIq5DVOe0','AJPg0khuGZQ','jzG94AQg2Xc','FRnq2SmqKeY','j4wnlPZvQV0','_kx2ugJ1_wA'],['highdim','dltheory'])
# Beg Rohu 2024: Speicher on free probability
course('beg-rohu-2024-speicher','Roland Speicher — Free probability and random matrices (Beg Rohu 2024)','Beg Rohu 2024 — Concepts and Methods of Statistical Physics','Roland Speicher',
  ['tqsjLEyQ94c','HDCz6HNK7rQ','pz8Cuyf1yjA','XuRX9Bmh1lc','Km22ubiMZY4'],['highdim'])
# São Paulo School on Disordered Systems (ICTP-SAIFR)
SP='São Paulo School of Advanced Science on Disordered Systems (ICTP-SAIFR)'
course('saifr-wyart','Matthieu Wyart — Machine learning (São Paulo school)',SP,'Matthieu Wyart',['Byvsa3qSQK8','QBwrZ9G7bhY','jgmh7HeDwN0'],['dltheory','statphys'])
course('saifr-cugliandolo','Leticia Cugliandolo — Complexity and mean-field theory (São Paulo school)',SP,'Leticia Cugliandolo',['gK938PeZLCA','PSUoQO-lJPY','F79J-tAlVM4'],['statphys','physics'])
# Princeton ORFE Deep Learning Theory Summer School 2021 (one long video per day)
course('princeton-dlt-2021','Princeton ORFE Deep Learning Theory Summer School 2021',None,'',['PHcodnoOlgI','PRyEApLxcSQ','OBrjyorRCxo','sS4vvt4dp5U','0BUl_5cMilM','2rRUfmo4Ays','dM1PDZ8Bgkw'],['dltheory'],kind='school')
# Simons Institute Deep Learning Boot Camp: multi-part tutorials are courses, single tutorials are talks
SDL='Simons Institute — Deep Learning Boot Camp'
course('simons-dl-bootcamp-generalization','Generalization — Simons Deep Learning Boot Camp',SDL,'',['Ntl_WNW8yGc','QO8HOqQ_6BQ','8hZD5bMBbY4','n5Zxi22801Q'],['mlfound','dltheory'])
course('simons-dl-bootcamp-overparam','Recent developments in over-parametrized neural networks — Simons Deep Learning Boot Camp',SDL,'',['uC2IGoTE2u4','NGon2JyjO6Y'],['dltheory'])
course('simons-dl-bootcamp-implicit','Implicit regularization — Simons Deep Learning Boot Camp',SDL,'',['7uRVR9hsF0g','IkuOmf7ey14'],['dltheory'])
course('simons-dl-bootcamp-nn','Nearest neighbors — Simons Deep Learning Boot Camp',SDL,'',['g4bu_6GaMK8','8zUWHvg9DM0'],['mlfound'])
for vid,tp in [('KU6IaE37B9o',['dltheory']),('QWjPGHVrcEQ',['mlfound']),('tvYpLysVmcs',['unsup'])]: add(vid,'',tp,G)
# Simons Institute LLM and Transformers Boot Camp 2025: separate talks
for vid,tp in [('gh7tff8roKw',['interp']),('4gvgWCY4eEU',['mlfound']),('hxrR39mAlR4',['dltheory']),
  ('G5KIQUt6SV0',['interp']),('sh5GrLobjXU',['mlfound']),('0_Ui4y_v0Mw',['interp'])]: add(vid,'',tp,R)
# Statistical Physics for Ambitious Interpretability workshop, Boston 2026: talks
for vid,spk,tp in [('cE7uOoIpKew','Dmitry Vaintrob',['interp','mlfound']),('pwI44IuTrAs','Logan Smith',['interp']),('s1rz9dv5dL8','Blake Bordelon',['scaling','statphys']),
  ('WwntqB_gMUQ','Haim Sompolinsky',['statphys']),('LYUiM9-gfmU','Zohar Ringel',['statphys','dltheory']),
  ('-6eqsnVdJdo','Ben Gerraty',['statphys']),('ZQeLDM6wBh4','Yevgeny Liokumovich',['interp']),('fPe4wynV-Rc','Pierfrancesco Beneventano',['mlfound']),
  ('xW9KBwMkSmc','Lucas Teixeira',['interp']),('1iwiLrw27KA','Noa Rubin',['dltheory','statphys']),('ma_wTiDLNXA','Max Hennick',['interp']),
  ('pgDb_NTYJ-E','Dan Kunin',['dltheory']),('2jVseTbTfw0','Ari Brill',['unsup','scaling']),('kwpEMIoYS-Y','Andrew Mack',['interp'])]:
    add(vid,spk,tp,R)
# IPAM 2024 Theory and Practice of Deep Learning: talks
for vid,spk,tp in [('y0KxsLJvG14','Adityanarayanan Radhakrishnan',['dltheory']),('2QwdaGIOjcw','Leena Vankadara',['scaling']),('GfAT2zkB6-U','Sam Smith',['mlfound']),
  ('qZVJuFv-wyw','Elvis Dohmatob',['scaling']),
  ('Oy_FKrC1sJU','Gintare Karolina Dziugaite',['dltheory']),('z21MmCk4ogM','Misha Belkin',['dltheory']),('9p52ku7MFEo','Cengiz Pehlevan',['interp']),
  ('e5sr9y8Xvw8','Fanny Yang',['highdim']),('SXO_VQzB8RQ','Boris Hanin',['dltheory','scaling']),('TagaYWEhrNQ','Oliver Eberle',['interp']),
  ('XQgUT-mbLG8','Paul Riechers',['interp']),('VDI3u1o9sCI','Vidya Muthukumar',['mlfound']),('pJqV2YNlkWc','Dan Roy',['scaling','mlfound']),
  ('HGMP8V2JWG0','Mauro Maggioni',['unsup']),('FkP7yxwSLRw','Mayank Mehta',['physics']),('ah6Ushan4CM','Nikos Tsilivis',['mlfound']),
  ('PPuH5SN6X78','Patrick Shafto',['mlfound']),('VmZy1Fn48zo','Shaowei Lin',['mlfound']),('ZygqsXDCISk','Wu Lin',['mlfound'])]:
    add(vid,spk,tp,R)
# ICTP 6th Youth in High-Dimensions: the two-part tutorials are courses; ML and high-dimensional talks only (no opening remarks, art or creativity talks)
YHD='ICTP — 6th Youth in High-Dimensions'
course('yhd6-sgd-glm','High-dimensional dynamics of SGD for GLMs and Gaussian mixtures (Youth in High-Dimensions)',YHD,'',['0RSEmjG8Two','ZQO4Ea6UjQM'],['highdim','dltheory'],R)
course('yhd6-transformers','Model systems for internal structure in Transformers (Youth in High-Dimensions)',YHD,'',['mdWAdOpZpZo','UJsHF3gglgA'],['interp','dltheory'],R)
for vid,tp in [('tXohuNgYjFk',['mlfound']),('e1IM7fFNHcQ',['mlfound']),('hIODT78I3RY',['highdim']),('kiCOGVXmJ9c',['unsup']),('FTGRXhPVjFc',['statphys','interp']),
  ('0MaNmvsQy78',['unsup']),('HgV84NiFL0c',['dltheory']),('91VmM8l14kI',['highdim']),('zB3e6YqpuCE',['highdim']),('h298fNGCGKk',['interp']),
  ('aD3rL7iidnA',['highdim']),('hD36QvWt824',['highdim','unsup']),('hHWRpbCKmWs',['highdim']),('krOZEphV4xs',['highdim']),('_S6jqKE7wHI',['dltheory']),
  ('IkJbAjoaBZg',['unsup']),('UWE35Fb7Y_U',['dltheory']),('YAa1R8i0VEc',['highdim']),('z8WNC5DKdCU',['statphys']),('LgCzsxK8D9o',['dltheory']),
  ('9aAEJF2Quy0',['statphys']),('Llzqpunn5_8',['dltheory']),('DtPVKyn4dRg',['highdim']),('tklwq1tkgiM',['unsup'])]:
    add(vid,'',tp,R)
