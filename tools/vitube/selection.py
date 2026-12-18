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

# ==== Added 2026-12-18 (people followed on arXiv) ====
# Guilhem Semerjian
for vid,tp in [('qyoFsBE9b7g',['statphys']),('TVD2_bslGZI',['statphys']),('tXx56rifQ1w',['statphys','highdim']),('7UK1ARq0Uq0',['statphys']),('4TQOjqvI8KQ',['statphys','highdim'])]:
    add(vid,'Guilhem Semerjian',tp,R)
# Francis Bach
ser('les-houches-2022-bach','Francis Bach — Les Houches 2022','mlfound','course',lec(['xyH7iZ7fs9o','armgQuJHuts','8OYTTqhDUSc','P8n31_xUOq0'],'Francis Bach',['mlfound','dltheory']),school='Les Houches 2022 — Statistical Physics and Machine Learning')
course('hcm-bach','Francis Bach — Large-scale machine learning and convex optimization (Hausdorff Center)',None,'Francis Bach',['V7lBkV9-kgc','4C65WnxoWPg','naXDNOMNazo','KGx23IxC_Fk'],['mlfound'])
course('cirm-bach','Francis Bach — Large-scale machine learning and convex optimization (CIRM)',None,'Francis Bach',['RPIfP00emcs','nM4lK9ORQx8'],['mlfound'])
course('mlss-cadiz-bach','Francis Bach — Stochastic optimization (MLSS Cadiz)','Machine Learning Summer School, Cadiz','Francis Bach',['CMNOcjSB9j4','ZD_vgLQMqwE'],['mlfound'])
course('mlss-2018-bach','Francis Bach — MLSS 2018 Madrid','Machine Learning Summer School 2018, Madrid','Francis Bach',['kMIQp8H2qI0','-pbw3t_AJL4','FLoaKxS9ee4'],['mlfound'])
course('mlss-2020-bach','Francis Bach — Optimization (MLSS 2020)','Machine Learning Summer School 2020, Tübingen','Francis Bach',['0MeNygohD6c','hg2h53bU5ic'],['mlfound'])
for vid,tp in [('OJEvpjiBfds',['scaling','mlfound']),('4qOG2Yl4_hc',['mlfound']),('gg9R9LgzVEE',['mlfound','dltheory']),('WVIjHWb0Ck0',['mlfound']),
  ('AMyK9ZmDni4',['mlfound']),('xvAm3wmmO3g',['mlfound']),('19IXayufFv4',['mlfound'])]:
    add(vid,'Francis Bach',tp,R)
# Alex Damian
add('WopNCEVk5BQ','Alex Damian',['dltheory'],R)
def talks(spk, items, lv=R):
    for vid, tp in items: add(vid, spk, tp, lv)
talks('Surya Ganguli', [('SSzPOKtCMUM',['statphys']),('alDG5yaOETo',['scaling']),('J_7U4msD2bQ',['statphys']),('VFI5N7kNhW8',['statphys']),('rAwsJGy9VL8',['unsup','scaling']),
  ('RRbgxs5JX04',['dltheory']),('iqUjMX4GklY',['statphys']),('10j_G2X45zA',['dltheory']),('FKi6sWK9Qo0',['dltheory']),('CSGONuMrj2s',['dltheory']),('3Kfei1_hAiY',['statphys']),
  ('Qf_L9V3g8Mc',['dltheory']),('jLmK0l5SKm4',['statphys']),('HebR8QF1plk',['statphys']),('KmfbkR1bIDE',['statphys']),('ZGU3AcJbC3U',['highdim']),('UJ6FToAg7Ks',['dltheory']),
  ('D_TyXVzD3hs',['statphys']),('zmr0B8D6vwk',['dltheory']),('MhZ_QjZKzHU',['dltheory']),('uEJjdCL6i_k',['highdim'])])
talks('Yasaman Bahri', [('70BmdmI6OHs',['dltheory']),('EzjgQKB70po',['unsup','interp']),('xIo5er6jR9U',['dltheory']),('QShZGggNyEQ',['dltheory']),('tECNnHxJH_M',['dltheory']),
  ('m76CBPdlCpc',['mlfound']),('gBFmS8qyuFQ',['dltheory']),('sn7z9Bdu8ik',['dltheory']),('WbHfM774bKc',['scaling']),('atgLeT2Z4xY',['dltheory'])])
talks('Miranda Cheng', [('Ff_jllXzMfk',['physics','mlfound']),('cE1mR4rsMT0',['mlfound']),('k_J4CZsHw08',['physics','mlfound']),('C8b0q8EOpl8',['physics','mlfound'])])
talks('Michael R. Douglas', [('-75IcM8Axf8',['mlfound']),('ryW9wfQ9hLo',['mlfound','physics']),('2QSVXzpn4fw',['mlfound']),('cy9jY031gZQ',['mlfound']),('dGHFAphB_6g',['physics']),('ZWFI3fArT1c',['physics'])])
course('tasi-halverson-physics4ml','James Halverson — Physics for machine learning (TASI)','TASI','James Halverson',['to9Srqa_nes','7SH2cE9I7-8','n4Lgv48hgNw'],['statphys','physics'])
talks('James Halverson', [('3t8DpMqHCik',['statphys']),('tOjx8mDp1nY',['mlfound']),('bGKJRBYj-MI',['statphys','physics']),('qseSPgHHFtQ',['mlfound']),('10Qh55EQ90s',['interp']),
  ('-O9_BjREtmo',['physics']),('uj6w2Wfy3Yg',['dltheory']),('54ldO72hhnc',['physics']),('8GIibRPR-dM',['statphys','physics']),('SipMBhiThvk',['statphys','physics']),
  ('dNoVjb07DAE',['dltheory']),('O39J0a2UYGE',['statphys'])])
talks('Julia Kempe', [('SjmgN6FP0lw',['mlfound'])])
course('icts-krzakala-info-to-learning','Florent Krzakala — From information theory to learning via statistical physics (ICTS)',None,'Florent Krzakala',['i0N6mn9L-GA','lV9EW5vklNc','8S6spV57P8U'],['statphys','highdim'])
talks('Florent Krzakala', [('yMIpR__AhV4',['dltheory','highdim']),('k65KqtJsEVU',['statphys']),('rQeKsYFnXJE',['unsup']),('6pf4cQ5R1r8',['statphys']),('XFYdf0dhsaQ',['statphys']),
  ('HyieQD-O9Tc',['statphys']),('dFCghDh2aQE',['statphys']),('eA2CodjYNRs',['statphys']),('_mucaD_tQPo',['statphys'])])
talks('Brice Ménard', [('alhwyzOPDhA',['mlfound'])])
talks('Cengiz Pehlevan', [('qsYx-6rZmoU',['statphys']),('6vBAk21TqH0',['statphys']),('rfFixOP1DM8',['scaling']),('AWBRognuelc',['statphys']),('4O9NirKL8gU',['dltheory']),
  ('Bg-4KlFAF6o',['dltheory']),('rCCb9dBWGF8',['statphys']),('0WdXpSNramk',['scaling']),('Cv9Y1Hq5PU0',['dltheory']),('c7X74_i1eBc',['dltheory']),('n7GIqQqVjis',['statphys'])])
talks('Irina Rish', [('S1VNfd-ojNE',['mlfound']),('5wwbOBFBMbs',['mlfound']),('nRN9aQ_k6do',['scaling']),('6pYksGXatKQ',['scaling']),('QzmYQjrGFmM',['mlfound']),
  ('FdXkjFmQSiE',['mlfound']),('jct3NvqGOAU',['scaling']),('5Y9wYbhfYkM',['mlfound']),('XTt-hmHKrSA',['mlfound']),('UR0h9yv3qvg',['scaling'])])
talks('Eva Silverstein', [('6jOeI-5QSfg',['mlfound']),('AT5sRjfjb1Q',['dltheory']),('dzSdM9RYVcg',['dltheory'])])
talks('Matthieu Wyart', [('nmN0lwL6cMY',['scaling']),('RYQ-EepzuvU',['dltheory','unsup']),('o0JRMtNieXg',['dltheory','statphys'])])
course('mit-simons-zdeborova','Lenka Zdeborová — Simons Lectures at MIT',None,'Lenka Zdeborová',['94XXGGNDeCc','lgfXgk92_HQ'],['statphys','highdim'])
course('icts-zdeborova-csp','Lenka Zdeborová — A journey through the statistical physics of constraint satisfaction and inference (ICTS)',None,'Lenka Zdeborová',['nfB4Ucccws0','6M9A4Odz0Fs','Wwj8rO9FLKc'],['statphys','highdim'])
talks('Lenka Zdeborová', [('ui_nFsQpShw',['statphys']),('IqeP-xzNue8',['statphys']),('ew3xTcEeht0',['statphys']),('0wANiD2umcQ',['statphys']),('B1VKyRrHz0w',['highdim']),
  ('FA38XhGplfU',['statphys']),('cqYemUC51Yg',['dltheory']),('9GkxEEqEGhg',['statphys']),('PPlyN93dJno',['statphys']),('Dp18yN-fGjc',['statphys']),('TOiVKb_rnFI',['highdim']),
  ('sKlleeD855U',['statphys']),('oWPq7s4r_ag',['statphys']),('tRKInNzZYOM',['statphys']),('LSkuh_3KPfw',['statphys']),('8xhza0jI7uo',['highdim']),('G6vORyQ02zY',['statphys']),
  ('sY-xUYiH_AA',['dltheory']),('C1U2PodpnsI',['statphys']),('eI0_UjW0jk0',['mlfound']),('MnaLdyov6zg',['dltheory']),('Dz7_bqH-6Vs',['statphys'])])
talks('Andrea Montanari', [('EQEONo7QSOQ',['dltheory']),('Z0tG-8OU4Iw',['highdim']),('gu8Kcuaz8oA',['dltheory']),('ZIaf4_sIoIU',['highdim']),('9KI7tRuS3Ss',['dltheory']),
  ('HwHGsgJzO1g',['highdim','statphys']),('rrbhF2Q1BP8',['statphys']),('FiX-u9hkuo0',['dltheory']),('cO02mQicZ0A',['unsup']),('bOwMty9ugfw',['dltheory']),('XzfS92PW3D8',['highdim']),
  ('cZlxYXhr5AQ',['highdim']),('xahHi0z-Lrk',['dltheory']),('eVzY8PA24Tc',['dltheory']),('S-1fhoUfQIE',['dltheory']),('ekglaIGjT-Y',['highdim']),('1q6moQLR53w',['dltheory']),
  ('GRTlfSoWWGI',['highdim'])])
talks('Blake Bordelon', [('YIXyKwU-Qig',['statphys','highdim']),('7tehWWs_mw0',['scaling'])])
talks('Elliot Paquette', [('K7uv-W27VlE',['highdim']),('YmPe-GBu9Ts',['highdim']),('ymXxnbhKrkc',['highdim','scaling']),('THWNc72Jrj4',['highdim']),('ve6SADm9POo',['highdim']),
  ('q1qd67AxQk8',['highdim']),('9mPDSS_XYpI',['highdim']),('AFxvKSLTRxE',['highdim'])])
talks('Courtney Paquette', [('2xW3LM4gzas',['highdim','scaling']),('Jx6sth0-3QU',['scaling']),('5TT0CJ3Tz78',['scaling']),('koSvZkgBzyM',['highdim']),('sefbcirkxhY',['highdim']),
  ('hGtnDHB5ezo',['mlfound']),('ixSFXMekd2M',['highdim']),('21m5ns7IHpY',['highdim']),('ruJfSH616_Q',['highdim'])])
course('luxembourg-hanin','Boris Hanin — Lectures on deep learning (University of Luxembourg)',None,'Boris Hanin',['G5W_oOnKMgc','-Mq3_mhEaYw','bIigKIm9B2s','yj9dWhefDe0','WvqcQshIl0s'],['dltheory'])
course('romads-hanin','Boris Hanin — Neural networks and Gaussian processes (RoMaDS)',None,'Boris Hanin',['k3hVE_rx0mE','qANuMTwvsx8','xQ6fpaDDD-g'],['dltheory'])
talks('Boris Hanin', [('JrggzPASSDA',['unsup']),('QLz_Lu9pOnQ',['dltheory']),('XKEaicP5jiU',['dltheory']),('0PJJ29jYIsg',['dltheory']),('jCmnKzYSxcs',['dltheory']),
  ('A1Xc3V6KkR8',['dltheory','physics']),('DRSvhtOAaXs',['dltheory']),('XuC2KHqH0Gk',['dltheory']),('ZjIc_mh8qRQ',['dltheory']),('EC9oVJTTtgQ',['dltheory']),
  ('Ksgr1a9ofMY',['dltheory']),('8yT4Q21jMbQ',['dltheory']),('6gDibuhHt3k',['dltheory']),('bBuZXD2p-_g',['dltheory']),('cqk_JnH8GBw',['dltheory']),('L-zMXCjeqmY',['dltheory','scaling'])])
course('cinvestav-loureiro','Bruno Loureiro — A physicist\'s view of neural networks (Cinvestav)',None,'Bruno Loureiro',['F4vm75MxK_4','JoYhm6vWmDE'],['statphys','dltheory'])
talks('Bruno Loureiro', [('yknXuSzIzFI',['dltheory']),('LQLknU9ctE0',['statphys']),('AlGVI6YRRRY',['dltheory']),('bEtoWuGcZFs',['statphys'])])
talks('Theodor Misiakiewicz', [('i81psWdnugk',['dltheory']),('qxGECQW4clU',['dltheory'])])
course('ammi-2022-bruna','Joan Bruna — Geometric Deep Learning (AMMI 2022)','AMMI 2022 — Geometric Deep Learning','Joan Bruna',['plIJYzVKfdI','DpnA8NNUtyU','Mj7UoabhWYQ'],['dltheory','highdim'])
talks('Joan Bruna', [('hGQOTJsSUuY',['dltheory','highdim']),('ZO3pD2ashIQ',['dltheory']),('L7K0SYYj0A0',['dltheory']),('od1yqfm0UD4',['dltheory']),('zuzO9JqeWN0',['mlfound']),
  ('jirKF9CkO7g',['dltheory']),('pyS0Qf-o9Bk',['dltheory']),('oDgX10BLLEY',['unsup']),('_sNEYmS0BdI',['mlfound','physics']),('jh1laqgAN8k',['unsup']),('Txxi7RpjD70',['dltheory']),
  ('zF2boWRsvMU',['dltheory']),('zeb2mHkBAA0',['dltheory']),('KzYsl65kvbQ',['dltheory']),('RHvEpA4G8Js',['dltheory']),('FOj_H-8g8SI',['highdim','dltheory']),('ZSIZSVRvd4Q',['dltheory']),
  ('WEraTUv0jJs',['dltheory']),('nH_4wWs0uHs',['dltheory']),('Zxky2vSxrcI',['dltheory']),('gpxX1RTIrFY',['mlfound']),('1pMrMj5gnpc',['dltheory'])])
talks('Alberto Bietti', [('o5ENlzzOqS4',['dltheory']),('ncAhx70jTIc',['interp']),('tn4C__Kxm18',['dltheory']),('A4F6-32_n40',['highdim','dltheory'])])
course('icts-chizat-particle','Lénaïc Chizat — Particle methods for optimization over measures (ICTS)',None,'Lénaïc Chizat',['9JCTeORXsts','kJUWODntOZ4','-6BbWABoSWs'],['dltheory','mlfound'])
course('cirm-chizat-schrodinger','Lénaïc Chizat — Trajectory inference with Schrödinger bridges (CIRM)',None,'Lénaïc Chizat',['GPR0QTAdZdE','8z3VgnQPRrM','71x1JKMU1WU'],['mlfound'])
talks('Lénaïc Chizat', [('vs7iDdeKY0s',['dltheory']),('jV0TGfqfFKw',['dltheory']),('oz6fUUMUDWM',['dltheory']),('VJrffTrjD4M',['dltheory']),('sYbC-jX-6xo',['mlfound']),('fWKoYHo6wEM',['mlfound'])])
talks('Andrew Saxe', [('AUSaSiKO7hU',['dltheory']),('VQzp2gPOxEI',['dltheory']),('C0PmJZR5rFE',['dltheory']),('8gRkJ463Ouw',['dltheory']),('PQtIXTWkmK0',['dltheory']),
  ('DuynTHJ8y8Y',['dltheory','highdim']),('XbjHT_FC3-g',['dltheory']),('kmupDwKLgPQ',['dltheory']),('m88ZaeIb2uI',['dltheory'])])
talks('Alex Damian', [('04E8r76TetQ',['dltheory'])])
talks('Sebastian Goldt', [('b6HGDXYXiaU',['unsup','dltheory']),('pXHEDw5VflQ',['unsup','dltheory'])])
talks('Giulio Biroli', [('Mt7d--uioRM',['unsup','statphys']),('_BDexXDapH8',['statphys']),('vYwC1UNuRgU',['statphys','highdim']),('lPXo0N9CQ10',['statphys']),('aBMIdlJfYRU',['physics','mlfound']),
  ('mz9YU-8NDOA',['unsup','statphys']),('G7Cp1YNJFHo',['physics','mlfound']),('UGYjuyvIgYE',['dltheory']),('BSuJx_lJ4bA',['statphys','highdim']),('gwEi61gOXwU',['statphys'])])
course('ictp-salam-2020-mezard','Marc Mézard — Salam Distinguished Lectures 2020 (ICTP)',None,'Marc Mézard',['oSUnILjIZJY','w0Gl81jeqHg','cqWYS3TXDUk'],['statphys'])
talks('Marc Mézard', [('-5aTvOUNL_Q',['statphys']),('VijnxRp56Wg',['unsup','statphys']),('hoKphRCtbRQ',['statphys']),('x-DDFf6Lb0c',['statphys']),('isZm3vP0v2k',['statphys']),
  ('PfGmSgunI44',['statphys']),('WK5wWe6iLiQ',['statphys']),('fpZrHvGmvB4',['statphys'])])
talks('Marylou Gabrié', [('fKfSbVrFl6k',['statphys']),('ckwXCD86iYo',['unsup']),('sWZB7xJahgY',['unsup']),('Vjek_uDJmwE',['unsup']),('tcpCDPWazAk',['unsup']),
  ('185f1RP2FNM',['unsup']),('FlBnt4jw5RM',['unsup']),('Mh_eRAWJFMY',['unsup']),('I2HXkfGRjVU',['unsup']),('urYu8M_6W38',['unsup'])])
talks('Pierfrancesco Urbani', [('NHehT-sR20A',['dltheory','statphys']),('Bqg70_WaPA8',['statphys']),('6aA3Di_wW-g',['dltheory','statphys']),('kRdHtRNSTsI',['dltheory','statphys']),
  ('OsT6QWAK2ZI',['dltheory']),('8MjYHai4Tsw',['dltheory']),('efwzSrT9t6o',['statphys'])])
talks('Lorenzo Bardone', [('azuY7RXhHZA',['unsup']),('WUZG6jG0uY0',['unsup'])])
talks('Emanuele Troiani', [('no2Ib5IRlDY',['highdim'])])
talks('Clarissa Lauditi', [('25SW3YhK_zs',['dltheory'])])
talks('Francesca Mignacco', [('Bwvd3Qt3coY',['statphys']),('6_Nb52I6ly0',['statphys']),('az-VGBxbP_4',['statphys']),('Wn8Q4NZXpLU',['statphys'])])
course('isit-2015-abbe-montanari','Emmanuel Abbe & Andrea Montanari — Information theory meets machine learning (ISIT 2015 tutorial)','ISIT 2015','Emmanuel Abbe & Andrea Montanari',['iOyvearDP9c','et6irrSDdN0'],['highdim','statphys'])
talks('Emmanuel Abbe', [('MSzPzkDnhZ8',['dltheory']),('PeSFhplFkL4',['dltheory']),('s6gNj52z3mI',['dltheory']),('kMIxM8C0Ruo',['highdim'])])
talks('Luca Pesce', [('idPNAvb6cNQ',['dltheory','highdim'])])
talks('Francesco Cagnetta', [('wY8hMCsUyMA',['dltheory','unsup'])])
talks('Guilhem Semerjian', [('YT-ez2yAuMg',['statphys'])])
talks('Antoine Maillard', [('-9XP6duKZiQ',['highdim','statphys'])])
talks('Francis Bach', [('Nu21mTCO9Ww',['unsup']),('TpQvW9Nd_WA',['mlfound']),('hdEaHyZrJHU',['mlfound']),('skhwkAHVAP0',['mlfound']),('Op0iZLCsom8',['mlfound']),
  ('xZa03KSSWlw',['mlfound']),('lEVeg28Wyjw',['mlfound']),('_oYw7Ri1h8I',['mlfound']),('XyUM99IpZao',['mlfound']),('KDbrpxroKS8',['mlfound']),('cl_CJVrVvVw',['mlfound','dltheory']),
  ('dUUGnKxNdkg',['mlfound']),('Mza6nZJQEvI',['mlfound']),('9lc2qyjaT4E',['mlfound']),('20akEp_Z9v0',['dltheory']),('676mvkFCbcc',['dltheory']),('w1rkwkZK4RA',['scaling','mlfound']),
  ('d7Lz7NQJSLY',['mlfound']),('8ZpIrXuF3No',['mlfound']),('gx4KBFPSBBI',['mlfound']),('XOdYXJusoF8',['mlfound'])])
talks('Jean Barbier', [('fQKNNyt9fW4',['statphys','highdim']),('njiCAAKDH4w',['highdim']),('oai-NiBTtu8',['highdim','statphys'])])
talks('Jason D. Lee', [('vQsuF21tGQk',['dltheory']),('k5exMgea13U',['dltheory']),('KV5zKqnuAn8',['dltheory']),('Ahh5-hEM82A',['dltheory','interp'])])
talks('Jamie Simon', [('VjKvVOHAkCo',['dltheory','scaling']),('gT07OoBOPNo',['dltheory'])])
