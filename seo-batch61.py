# SEO batch 61: ChatGPT Pro vs Claude Max 5x differentiation (AR/FR/EN, 6 files)
# Sources read 2027-01-01 (documented in results before any page write):
#  https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers
#    Pro = choice of usage tiers; weekly usage; monthly API credits; Codex extra usage; ChatGPT Space; cancel anytime; API credits stop when Pro ends.
#  https://chatgpt.com/pricing/  Pro tiers, expanded Codex, maximum memory/context, maximum deep research,
#    Instant 128K / Reasoning 400K context, input ~250 / ~680 pages, ChatGPT Space, monthly API credits.
#  https://support.claude.com/en/articles/11049741-what-is-the-max-plan
#    Max 5x/20x Pro usage every 5 hours and weekly; priority access; early access; larger output limits; Claude Code.
#  https://claude.com/pricing  Max 5x Pro usage; context up to 1M tokens varying by model across tiers; Projects, Research, Claude Code.
import re, json, html, os, glob, hashlib
from collections import Counter
FILES={
 'en':{'chatgpt':'en/products/chatgpt-pro/index.html','claude':'en/products/claude-max-5x/index.html'},
 'fr':{'chatgpt':'fr/produits/chatgpt-pro-maroc/index.html','claude':'fr/produits/claude-max-5x-maroc/index.html'},
 'ar':{'chatgpt':'produits/chatgpt-pro-maroc/index.html','claude':'produits/claude-max-5x-maroc/index.html'}}
C={
'en':{
'chatgpt':{'h2':['Pro or Plus: where the ceiling actually moves','What we confirm about your Pro tier before payment','Why the account type matters for a Pro subscription','When Plus is enough and Pro is wasted money','Paying from Morocco without an international card','Check the Pro price for your country first','Questions about ChatGPT Pro tiers and limits','Choosing between Pro, Cursor, Grok and Gemini'],
'paras':{0:'Use the table as a workload test, not a badge. If your week is mostly short prompts, the extra headroom stays unused. Pro starts to pay when long documents, extended Codex sessions or repeated deep research regularly push you against Plus limits, because the official pricing page lists expanded Codex access, maximum memory and context, and maximum deep research for Pro.',2:'A ready private account, activation on your own email, or another agreed form changes who controls recovery, billing history and chat history. We state that form in writing on WhatsApp before payment, so the tier you receive is not quietly swapped for a shared login afterwards. Never send your ChatGPT or Google password.',3:'Stay on Plus if you only occasionally hit a limit. Move up when interruptions are weekly, when inputs are routinely long, or when Codex sessions end before the work does. OpenAI describes Pro as a choice of usage tiers, so the right question is which ceiling matches your real pace, not whether Pro sounds stronger.',4:'Moroccan buyers can pay locally by bank transfer (CIH, Attijariwafa, Banque Populaire, Barid Bank, BMCE), Cash Plus or Wafacash, with no international card needed. Outside Morocco, we confirm the available method on WhatsApp first; international cards and PayPal are not promised.'},
'faq':[('How much is ChatGPT Pro in Morocco for one month?',None),('Does Pro give a larger context window than Plus?','Yes. The official pricing page lists a 128K Instant context and a 400K Reasoning context for Pro, against 54K and 256K for Plus, so long files and long threads fit more comfortably.'),('How much text can I paste into Pro at once?','The official comparison gives input maxima of about 250 pages in Instant and about 680 pages in Reasoning for Pro. Those are ceilings, not a promise that every huge paste will be used perfectly.'),('What do the Pro usage tiers change?','OpenAI says Pro offers a choice of 3 usage tiers. The tier sets how much weekly usage you get and the monthly API credits that come with it, so match the tier to your workload before ordering.'),('Is ChatGPT Space included with Pro?','The official pricing table lists ChatGPT Space for Pro and not for Plus. If that workspace matters to you, say so before payment so we confirm the exact tier supplied.'),('Does Pro include API credits?','The pricing page lists monthly API credits for Pro tiers, with the amount depending on the tier. API credit is separate from the ChatGPT subscription itself, so do not treat the two balances as one.'),('Is Pro worth it for occasional use?','Usually not. If Plus limits rarely interrupt you, the larger 128K and 400K context windows and the 250-page or 680-page input ceilings will mostly sit idle; Pro earns its price under sustained heavy use across its 3 tiers.')],
'card':('Sizing the tier to your documents and sessions','This page answers one question: is your bottleneck the size of what you feed ChatGPT, or the length of the sessions you run? Pro is built for both, with expanded Codex access and longer sessions listed on the official pricing page.','If neither bottleneck sounds familiar, a cheaper plan is the honest recommendation. If both do, tell us your typical document size and session length on WhatsApp and we will confirm the tier before any payment.')},
'claude':{'h2':['What the 5x allowance changes during a working day','What we confirm about your Max tier before payment','Why the account form matters for Claude Max','When Claude Pro is enough and Max is overkill','Paying for Claude Max from Morocco','Check the Max price for your country first','Questions about Claude Max usage windows','Choosing between Max, Cursor, Grok and Gemini'],
'paras':{0:'Max is about headroom, not a smarter model. Anthropic lists Max as 5x the Pro usage in both the five-hour window and the weekly window, with priority access at high-traffic times and early access to advanced features. If Pro rarely stops you, that headroom changes nothing.',2:'The exact tier is written to you before payment, together with the account form: a ready private account that is not shared, or activation on your own email if that is what we agree. That choice decides who controls recovery and conversation history, so it is settled before money moves, not after.',3:'Stay on Pro for everyday writing, questions and occasional coding. Max makes sense when long Claude Code sessions, large Projects or repeated Research runs regularly exhaust Pro before the window resets. Anthropic positions Max for all-day work, which is the honest test to apply.',4:'In Morocco you can pay by local bank transfer (CIH, Attijariwafa, Banque Populaire, Barid Bank, BMCE), Cash Plus or Wafacash, without an international card. Outside Morocco, ask on WhatsApp first; international cards and PayPal are not promised.'},
'faq':[('How is the Claude Max price confirmed?',None),('Does 5x mean Claude answers five times faster?','No. The 5x figure is a usage allowance: Anthropic lists Max at 5x Pro usage every five hours and every week. It does not multiply answer speed or intelligence.'),('Does Max give a bigger context window than Pro?','Not according to the official pricing table, which lists a context window of up to 1M tokens, varying by model, across the tiers. What Max adds is allowance, not context size.'),('Is Claude Code included with Max?','Yes. The official pricing page lists Claude Code on Pro, Max and Ultra, and Max carries the larger 5x allowance for long coding sessions.'),('What happens at busy times on Max?','Anthropic lists priority access at high-traffic times for Max. That helps when demand is heavy, but the five-hour and weekly usage windows still apply.'),('Does Max include Projects and Research?','Anthropic lists Projects and Research on the paid tiers, including Max. The practical difference on Max is how much of that work you can do before the 5x allowance runs out.'),('Who should skip Max and stay on Pro?','Anyone who finishes most days without hitting a Pro limit. Max only earns its place when the five-hour or weekly window repeatedly interrupts coding, writing or research; otherwise the extra allowance is unused.')],
'card':('Deciding whether the extra allowance is worth it','This page answers a different question from a tier comparison: how often does a usage window stop your work mid-task? If the answer is several times a week, the 5x allowance is the feature you are buying.','Tell us how you use Claude, whether Claude Code, long documents, Projects or Research, and we will confirm whether Max fits before payment, with no obligation if it does not.')}},
'fr':{
'chatgpt':{'h2':['Pro ou Plus : où le plafond bouge vraiment','Ce que nous confirmons sur votre niveau Pro avant paiement','Pourquoi le type de compte compte pour un abonnement Pro','Quand Plus suffit et quand Pro est de l’argent perdu','Payer depuis le Maroc sans carte internationale','Vérifiez d’abord le prix Pro pour votre pays','Questions sur les niveaux et limites de ChatGPT Pro','Choisir entre Pro, Cursor, Grok et Gemini'],
'paras':{0:'Utilisez le tableau comme un test de charge, pas comme un badge. Si vos semaines sont faites de prompts courts, la marge supplémentaire restera inutilisée. Pro devient rentable quand de longs documents, de longues sessions Codex ou des recherches approfondies répétées vous poussent contre les limites de Plus, car la page tarifaire officielle annonce un accès Codex élargi, une mémoire et un contexte maximaux, et une recherche approfondie maximale pour Pro.',2:'Un compte privé prêt, une activation sur votre propre e-mail ou une autre forme convenue change qui contrôle la récupération, l’historique de facturation et l’historique des conversations. Nous écrivons cette forme sur WhatsApp avant le paiement, pour que le niveau reçu ne soit pas discrètement remplacé par un accès partagé. N’envoyez jamais votre mot de passe ChatGPT ou Google.',3:'Restez sur Plus si vous touchez rarement une limite. Montez en gamme quand les interruptions sont hebdomadaires, quand vos entrées sont longues ou quand les sessions Codex se terminent avant le travail. OpenAI décrit Pro comme un choix de niveaux d’utilisation : la vraie question est quel plafond correspond à votre rythme réel.',4:'Les acheteurs marocains peuvent payer localement par virement bancaire (CIH, Attijariwafa, Banque Populaire, Barid Bank, BMCE), Cash Plus ou Wafacash, sans carte internationale. Hors du Maroc, nous confirmons d’abord le moyen disponible sur WhatsApp ; les cartes internationales et PayPal ne sont pas promis.'},
'faq':[('Combien coûte ChatGPT Pro au Maroc pour un mois ?',None),('Pro offre-t-il une fenêtre de contexte plus grande que Plus ?','Oui. La page tarifaire officielle indique un contexte Instant de 128K et un contexte Reasoning de 400K pour Pro, contre 54K et 256K pour Plus, donc les longs fichiers et les longs fils tiennent plus confortablement.'),('Quelle quantité de texte puis-je coller dans Pro ?','La comparaison officielle donne des maxima d’entrée d’environ 250 pages en Instant et d’environ 680 pages en Reasoning pour Pro. Ce sont des plafonds, pas une promesse que chaque énorme collage sera parfaitement exploité.'),('Que changent les niveaux d’utilisation Pro ?','OpenAI indique que Pro propose un choix de 3 niveaux d’utilisation. Le niveau fixe votre utilisation hebdomadaire et les crédits API mensuels inclus, donc choisissez le niveau selon votre charge avant de commander.'),('ChatGPT Space est-il inclus avec Pro ?','Le tableau tarifaire officiel liste ChatGPT Space pour Pro et pas pour Plus. Si cet espace de travail compte pour vous, dites-le avant le paiement pour que nous confirmions le niveau exact fourni.'),('Pro inclut-il des crédits API ?','La page tarifaire liste des crédits API mensuels pour les niveaux Pro, le montant dépendant du niveau. Le crédit API est séparé de l’abonnement ChatGPT lui-même, ne confondez pas les deux soldes.'),('Pro vaut-il le coup pour un usage occasionnel ?','En général non. Si les limites de Plus vous interrompent rarement, les fenêtres de 128K et 400K et les plafonds d’entrée de 250 ou 680 pages resteront surtout inutilisés ; Pro se justifie sous un usage intensif et soutenu, parmi ses 3 niveaux.')],
'card':('Dimensionner le niveau selon vos documents et sessions','Cette page répond à une question : votre goulot est-il la taille de ce que vous donnez à ChatGPT, ou la longueur de vos sessions ? Pro est conçu pour les deux, avec un accès Codex élargi et des sessions plus longues selon la page tarifaire officielle.','Si aucun de ces goulots ne vous parle, un plan moins cher est la recommandation honnête. Si les deux vous parlent, dites-nous la taille typique de vos documents et la durée de vos sessions sur WhatsApp, et nous confirmerons le niveau avant tout paiement.')},
'claude':{'h2':['Ce que l’allocation 5x change dans une journée de travail','Ce que nous confirmons sur votre niveau Max avant paiement','Pourquoi la forme du compte compte pour Claude Max','Quand Claude Pro suffit et quand Max est excessif','Payer Claude Max depuis le Maroc','Vérifiez d’abord le prix Max pour votre pays','Questions sur les fenêtres d’utilisation de Claude Max','Choisir entre Max, Cursor, Grok et Gemini'],
'paras':{0:'Max est une question de marge, pas de modèle plus intelligent. Anthropic présente Max comme 5x l’utilisation de Pro, à la fois sur la fenêtre de cinq heures et sur la fenêtre hebdomadaire, avec un accès prioritaire aux heures de pointe et un accès anticipé aux fonctions avancées. Si Pro vous arrête rarement, cette marge ne change rien.',2:'Le niveau exact vous est écrit avant le paiement, avec la forme du compte : un compte privé prêt et non partagé, ou une activation sur votre propre e-mail si c’est ce que nous convenons. Ce choix décide qui contrôle la récupération et l’historique des conversations, donc il se règle avant que l’argent bouge.',3:'Restez sur Pro pour l’écriture quotidienne, les questions et le code occasionnel. Max prend son sens quand de longues sessions Claude Code, de grands Projects ou des Research répétés épuisent Pro avant la réinitialisation de la fenêtre. Anthropic positionne Max pour le travail toute la journée : c’est le test honnête à appliquer.',4:'Au Maroc, vous pouvez payer par virement bancaire local (CIH, Attijariwafa, Banque Populaire, Barid Bank, BMCE), Cash Plus ou Wafacash, sans carte internationale. Hors du Maroc, demandez d’abord sur WhatsApp ; les cartes internationales et PayPal ne sont pas promis.'},
'faq':[('Comment le prix de Claude Max est-il confirmé ?',None),('Le 5x signifie-t-il que Claude répond cinq fois plus vite ?','Non. Le chiffre 5x est une allocation d’utilisation : Anthropic présente Max à 5x l’utilisation de Pro toutes les cinq heures et chaque semaine. Il ne multiplie ni la vitesse ni l’intelligence des réponses.'),('Max offre-t-il une fenêtre de contexte plus grande que Pro ?','Pas selon le tableau tarifaire officiel, qui indique une fenêtre de contexte jusqu’à 1M de tokens, variable selon le modèle, sur les différents niveaux. Ce que Max ajoute, c’est l’allocation, pas la taille du contexte.'),('Claude Code est-il inclus avec Max ?','Oui. La page tarifaire officielle liste Claude Code sur Pro, Max et Ultra, et Max porte l’allocation 5x plus large pour les longues sessions de code.'),('Que se passe-t-il aux heures de pointe sur Max ?','Anthropic liste un accès prioritaire aux heures de forte demande pour Max. Cela aide quand la demande est élevée, mais les fenêtres d’utilisation de cinq heures et hebdomadaire s’appliquent toujours.'),('Max inclut-il Projects et Research ?','Anthropic liste Projects et Research sur les niveaux payants, y compris Max. La différence pratique sur Max est la quantité de ce travail que vous pouvez faire avant d’épuiser l’allocation 5x.'),('Qui devrait éviter Max et rester sur Pro ?','Toute personne qui termine la plupart de ses journées sans toucher une limite Pro. Max ne se justifie que lorsque la fenêtre de cinq heures ou la fenêtre hebdomadaire interrompt régulièrement le code, l’écriture ou la recherche.')],
'card':('Décider si l’allocation supplémentaire vaut le coup','Cette page répond à une autre question qu’une comparaison de niveaux : à quelle fréquence une fenêtre d’utilisation arrête-t-elle votre travail en pleine tâche ? Si la réponse est plusieurs fois par semaine, l’allocation 5x est la fonction que vous achetez.','Dites-nous comment vous utilisez Claude, que ce soit Claude Code, de longs documents, Projects ou Research, et nous confirmerons si Max vous convient avant le paiement, sans obligation si ce n’est pas le cas.')}},
'ar':{
'chatgpt':{'h2':['Pro أم Plus: أين يتحرك السقف فعلا','ما نؤكده عن مستوى Pro قبل الدفع','لماذا يهم نوع الحساب في اشتراك Pro','متى يكفي Plus ومتى يكون Pro هدرا للمال','الدفع من المغرب دون بطاقة دولية','تحقق أولا من سعر Pro لبلدك','أسئلة حول مستويات ChatGPT Pro وحدوده','الاختيار بين Pro وCursor وGrok وGemini'],
'paras':{0:'استعمل الجدول كاختبار لحجم عملك لا كشارة. إذا كان أسبوعك مليئا بطلبات قصيرة فستبقى المساحة الإضافية دون استعمال. يصبح Pro مجديا عندما تدفعك الوثائق الطويلة أو جلسات Codex الممتدة أو البحث المعمق المتكرر نحو حدود Plus، لأن صفحة الأسعار الرسمية تذكر وصول Codex موسعا وذاكرة وسياقا في الحد الأقصى وبحثا معمقا في الحد الأقصى لباقة Pro.',2:'الحساب الخاص الجاهز أو التفعيل على بريدك الخاص أو أي صيغة أخرى متفق عليها يغير من يتحكم في الاسترداد وسجل الفواتير وسجل المحادثات. نكتب هذه الصيغة على واتساب قبل الدفع حتى لا يستبدل المستوى الذي تتلقاه لاحقا بدخول مشترك دون إخبارك. لا ترسل أبدا كلمة مرور ChatGPT أو Google الخاصة بك.',3:'ابق على Plus إذا كنت نادرا ما تصل إلى حد. انتقل إلى مستوى أعلى عندما تصبح الانقطاعات أسبوعية أو عندما تكون مدخلاتك طويلة عادة أو عندما تنتهي جلسات Codex قبل انتهاء العمل. تصف OpenAI باقة Pro بأنها اختيار بين مستويات استعمال، فالسؤال الصحيح هو أي سقف يناسب إيقاعك الحقيقي.',4:'يمكن للمشترين في المغرب الدفع محليا بالتحويل البنكي (CIH وAttijariwafa وBanque Populaire وBarid Bank وBMCE) أو Cash Plus أو Wafacash دون حاجة إلى بطاقة دولية. خارج المغرب نؤكد وسيلة الدفع المتاحة على واتساب أولا، ولا نعد بالبطاقات الدولية أو PayPal.'},
'faq':[('كم يكلف ChatGPT Pro في المغرب لشهر واحد؟',None),('هل يمنح Pro نافذة سياق أكبر من Plus؟','نعم. تذكر صفحة الأسعار الرسمية سياق Instant بقدر 128K وسياق Reasoning بقدر 400K لباقة Pro مقابل 54K و256K لباقة Plus، فيتسع للملفات الطويلة والمحادثات الطويلة براحة أكبر.'),('ما كمية النص التي يمكنني لصقها في Pro دفعة واحدة؟','يعطي المقارن الرسمي حدود إدخال تقارب 250 صفحة في Instant و680 صفحة في Reasoning لباقة Pro. هذه سقوف وليست وعدا بأن كل لصق ضخم سيستعمل بصورة كاملة.'),('ماذا تغير مستويات استعمال Pro؟','تقول OpenAI إن Pro يتيح الاختيار بين 3 مستويات استعمال. يحدد المستوى مقدار استعمالك الأسبوعي وأرصدة API الشهرية المرافقة، فطابق المستوى مع حجم عملك قبل الطلب.'),('هل ChatGPT Space مشمول في Pro؟','يدرج جدول الأسعار الرسمي ChatGPT Space لباقة Pro لا لباقة Plus. إذا كانت مساحة العمل هذه مهمة لك فاذكر ذلك قبل الدفع حتى نؤكد المستوى المضبوط الذي سيقدم.'),('هل يشمل Pro أرصدة API؟','تدرج صفحة الأسعار أرصدة API شهرية لمستويات Pro ويعتمد المبلغ على المستوى. رصيد API منفصل عن اشتراك ChatGPT نفسه فلا تعامل الرصيدين كرصيد واحد.'),('هل يستحق Pro للاستعمال العرضي؟','في الغالب لا. إذا كانت حدود Plus نادرا ما تقاطعك فستبقى نافذتا 128K و400K وسقفا الإدخال 250 أو 680 صفحة دون استعمال في معظم الوقت، ويبرر Pro سعره تحت استعمال مكثف ومستمر ضمن مستوياته الثلاثة.')],
'card':('مطابقة المستوى مع وثائقك وجلساتك','تجيب هذه الصفحة عن سؤال واحد: هل عنق الزجاجة لديك هو حجم ما تغذيه إلى ChatGPT أم طول الجلسات التي تديرها؟ صمم Pro للأمرين معا مع وصول Codex موسع وجلسات أطول كما تذكر صفحة الأسعار الرسمية.','إذا لم يكن أي من هذين مألوفا لديك فالخطة الأرخص هي التوصية الصادقة. أما إذا كانا معا فأخبرنا على واتساب بالحجم المعتاد لوثائقك ومدة جلساتك وسنؤكد المستوى قبل أي دفع.')},
'claude':{'h2':['ماذا تغير حصة 5x في يوم عمل','ما نؤكده عن مستوى Max قبل الدفع','لماذا تهم صيغة الحساب في Claude Max','متى يكفي Claude Pro ومتى يكون Max مبالغة','دفع Claude Max من المغرب','تحقق أولا من سعر Max لبلدك','أسئلة حول نوافذ استعمال Claude Max','الاختيار بين Max وCursor وGrok وGemini'],
'paras':{0:'Max مسألة مساحة إضافية لا نموذج أذكى. تقدم Anthropic باقة Max بأنها 5x استعمال Pro في نافذة الخمس ساعات وفي النافذة الأسبوعية معا، مع وصول أولوية في أوقات الذروة ووصول مبكر إلى الميزات المتقدمة. إذا كان Pro نادرا ما يوقفك فلن تغير هذه المساحة شيئا.',2:'يكتب لك المستوى المضبوط قبل الدفع مع صيغة الحساب: حساب خاص جاهز غير مشترك أو تفعيل على بريدك الخاص إذا كان ذلك ما نتفق عليه. يقرر هذا الاختيار من يتحكم في الاسترداد وسجل المحادثات، فيحسم قبل تحرك المال لا بعده.',3:'ابق على Pro للكتابة اليومية والأسئلة والبرمجة العرضية. يصبح Max منطقيا عندما تستنفد جلسات Claude Code الطويلة أو Projects الكبيرة أو تشغيلات Research المتكررة باقة Pro قبل إعادة ضبط النافذة. تضع Anthropic باقة Max للعمل طوال اليوم وهذا هو الاختبار الصادق.',4:'في المغرب يمكنك الدفع بالتحويل البنكي المحلي (CIH وAttijariwafa وBanque Populaire وBarid Bank وBMCE) أو Cash Plus أو Wafacash دون بطاقة دولية. خارج المغرب اسأل على واتساب أولا، ولا نعد بالبطاقات الدولية أو PayPal.'},
'faq':[('كيف يؤكد سعر Claude Max؟',None),('هل يعني 5x أن Claude يجيب أسرع بخمس مرات؟','لا. رقم 5x حصة استعمال: تقدم Anthropic باقة Max بأنها 5x استعمال Pro كل خمس ساعات وكل أسبوع. لا يضاعف سرعة الإجابة ولا ذكاءها.'),('هل يمنح Max نافذة سياق أكبر من Pro؟','ليس وفق جدول الأسعار الرسمي الذي يذكر نافذة سياق تصل إلى 1M رمز وتختلف بحسب النموذج عبر المستويات. ما يضيفه Max هو الحصة لا حجم السياق.'),('هل Claude Code مشمول في Max؟','نعم. تدرج صفحة الأسعار الرسمية Claude Code في Pro وMax وUltra، وتحمل باقة Max حصة 5x الأكبر لجلسات البرمجة الطويلة.'),('ماذا يحدث في أوقات الذروة على Max؟','تدرج Anthropic وصول أولوية في أوقات الطلب المرتفع لباقة Max. يساعد ذلك عندما يكون الطلب كبيرا لكن نافذتي الخمس ساعات والأسبوع تبقيان ساريتين.'),('هل يشمل Max كلا من Projects وResearch؟','تدرج Anthropic كلا من Projects وResearch في المستويات المدفوعة بما فيها Max. الفرق العملي في Max هو مقدار هذا العمل الذي يمكنك إنجازه قبل نفاد حصة 5x.'),('من يجب أن يتجاوز Max ويبقى على Pro؟','كل من ينهي معظم أيامه دون بلوغ حد Pro. لا يبرر Max مكانه إلا عندما تقاطع نافذة الخمس ساعات أو النافذة الأسبوعية البرمجة أو الكتابة أو البحث مرارا، وإلا بقيت الحصة الإضافية دون استعمال.')],
'card':('تقرير ما إذا كانت الحصة الإضافية تستحق','تجيب هذه الصفحة عن سؤال مختلف عن مقارنة المستويات: كم مرة توقف نافذة استعمال عملك في منتصف مهمة؟ إذا كان الجواب مرات عدة في الأسبوع فحصة 5x هي الميزة التي تشتريها.','أخبرنا كيف تستعمل Claude سواء في Claude Code أو الوثائق الطويلة أو Projects أو Research وسنؤكد ما إذا كان Max يناسبك قبل الدفع دون أي التزام إن لم يناسبك.')}}}
def vis(s):
 s=re.sub(r'(?is)<script.*?</script>|<style.*?</style>|<head.*?</head>',' ',s)
 s=re.sub(r'(?s)<[^>]+>',' ',s); return re.sub(r'\s+',' ',html.unescape(s)).strip()
def disclaimer(s):
 m=re.search(r'(?is)<footer.*?</footer>',s)
 if not m: return ''
 t=vis(m.group(0)); return t.split('. ')[0]+'.' if '. ' in t else t
def sim(a,b):
 def toks(x): return re.findall(r'[^\W_]+',x.lower(),flags=re.UNICODE)
 ta,tb=toks(a),toks(b); sa,sb=set(ta),set(tb)
 jac=len(sa&sb)/len(sa|sb) if sa|sb else 0
 ga=set(zip(ta,ta[1:],ta[2:])); gb=set(zip(tb,tb[1:],tb[2:]))
 tri=len(ga&gb)/len(ga|gb) if ga|gb else 0
 return round(jac,4),round(tri,4)
def transform(s,c):
 h2s=re.findall(r'(?is)<h2[^>]*>(.*?)</h2>',s)
 if len(h2s) not in (8,9,10): raise ValueError('h2 count %d: %s'%(len(h2s),[vis(x) for x in h2s]))
 titles=c['h2'] if len(h2s)==8 else [c['h2'][i] for i in (1,2,3,4,5,0)]+[c['card'][0],c['h2'][6],c['h2'][7]]+([c['faq'][6][0]] if len(h2s)==10 else []); it=iter(titles); s=re.sub(r'(?is)(<h2[^>]*>).*?(</h2>)',lambda m:m.group(1)+next(it)+m.group(2),s)
 parts=re.split(r'(?is)(<h2[^>]*>.*?</h2>)',s)
 # parts: pre, h2, body, h2, body...
 for idx,para in (c['paras'] if len(h2s)==8 else {5:c['paras'][0],1:c['paras'][2],2:c['paras'][3],3:c['paras'][4]}).items():
  bi=2+idx*2
  if bi>=len(parts): raise ValueError('section %d missing'%idx)
  body=parts[bi]
  # replace first plain <p> without currency/price tokens
  done=False
  def repl(m):
   nonlocal done
   if done: return m.group(0)
   inner=m.group(2)
   if re.search(r'MAD|USD|EUR|GBP|درهم|price-line|(?<![0-9])(500|120|30)(?![0-9])',vis(inner)): return m.group(0)
   done=True; return m.group(1)+para+m.group(3)
  body=re.sub(r'(?is)(<p[^>]*>)(.*?)(</p>)',repl,body)
  if not done: body='<p>'+para+'</p>'+body
  parts[bi]=body
 s=''.join(parts)
 dets=re.findall(r'(?is)<details.*?</details>',s)
 if len(dets) not in (5,6): raise ValueError('faq count %d'%len(dets))
 fi=iter(c['faq'][:len(dets)])
 def drepl(m):
  q,a=next(fi); block=m.group(0)
  block=block if re.search(r'(?<![0-9])(500|120|30)(?![0-9])',vis(re.search(r'(?is)<summary[^>]*>(.*?)</summary>',block).group(1))) else re.sub(r'(?is)(<summary[^>]*>).*?(</summary>)',lambda x:x.group(1)+q+x.group(2),block,count=1)
  if a is not None and not re.search(r'(?<![0-9])(500|120|30)(?![0-9])',vis(block)):
   # answer is text after </summary> up to </details>, possibly in <p>
   if re.search(r'(?is)</summary>\s*<p[^>]*>',block):
    block=re.sub(r'(?is)(</summary>\s*<p[^>]*>).*?(</p>)',lambda x:x.group(1)+a+x.group(2),block,count=1)
   else:
    block=re.sub(r'(?is)(</summary>).*?(</details>)',lambda x:x.group(1)+a+x.group(2),block,count=1)
  return block
 s=re.sub(r'(?is)<details.*?</details>',drepl,s)
 h,p1,p2=c['card']
 card='' if len(h2s)>=9 else '<div class="card"><h2>%s</h2><p>%s</p><p>%s</p></div>'%(h,p1,p2)
 if '<footer' not in s: raise ValueError('no footer')
 s=s.replace('<footer',card+'<footer',1)
 # rebuild FAQ JSON-LD from visible details
 qa=[]
 for d in re.findall(r'(?is)<details.*?</details>',s):
  q=vis(re.search(r'(?is)<summary[^>]*>(.*?)</summary>',d).group(1))
  rest=re.sub(r'(?is)<summary.*?</summary>','',d); a=vis(rest)
  qa.append((q,a))
 faqobj={'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in qa]}
 newscript='<script type="application/ld+json">'+json.dumps(faqobj,ensure_ascii=False)+'</script>'
 found=False
 def srepl(m):
  nonlocal found
  if 'FAQPage' in m.group(0) and not found: found=True; return newscript
  return m.group(0)
 s=re.sub(r'(?is)<script type="application/ld\+json">.*?</script>',srepl,s)
 if not found: raise ValueError('no FAQ JSON-LD')
 return s,qa
orig={}; cand={}; log=[]; ok=True
for lang in FILES:
 for prod,path in FILES[lang].items(): orig[path]=open(path,encoding='utf-8').read()
# shared blocks + sources documented BEFORE publishing
log.append('SEO BATCH 61 RESULTS 2027-01-01')
log.append('SOURCES READ TODAY BEFORE PUBLISHING:')
log.append('- https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers supports: Pro choice of usage tiers, weekly usage, monthly API credits, extra Codex usage, ChatGPT Space, cancel anytime.')
log.append('- https://chatgpt.com/pricing/ supports: Pro tiers, expanded Codex, maximum memory/context, maximum deep research, Instant 128K and Reasoning 400K context, input about 250 and about 680 pages, ChatGPT Space, monthly API credits.')
log.append('- https://support.claude.com/en/articles/11049741-what-is-the-max-plan supports: Max 5x/20x Pro usage every 5 hours and weekly, priority access, early access, larger output limits, Claude Code.')
log.append('- https://claude.com/pricing supports: Max 5x Pro usage, context up to 1M tokens varying by model across tiers, Projects, Research, Claude Code.')
log.append('SHARED TEMPLATE BLOCKS IDENTIFIED BEFORE WRITING:')
for lang in FILES:
 a=[vis(x) for x in re.findall(r'(?is)<h2[^>]*>(.*?)</h2>',orig[FILES[lang]['chatgpt']])]
 b=[vis(x) for x in re.findall(r'(?is)<h2[^>]*>(.*?)</h2>',orig[FILES[lang]['claude']])]
 log.append(lang+' chatgpt H2: '+' | '.join(a)); log.append(lang+' claude H2: '+' | '.join(b))
 log.append(lang+' shared H2 verbatim: '+' | '.join(sorted(set(a)&set(b))))
log.append('CLAIMS REMOVED (unsourced / duplicate): Claude message-count estimates (about 200 messages per window, 1000+ per week and language equivalents) replaced by sourced 5x allowance wording; duplicate FAQ questions in the trailing AI section replaced with unique questions now included in JSON-LD; any unlimited-messages phrasing in replaced paragraphs removed. Table/context claims retained only where the official pricing pages read today support them.')
try:
 for lang in FILES:
  for prod,path in FILES[lang].items():
   cand[path],qa=transform(orig[path],C[lang][prod])
   log.append(path+' faq pairs='+str(len(qa))+' unique_q='+str(len(set(q for q,a in qa))))
except Exception as e:
 ok=False; log.append('TRANSFORM FAIL: '+repr(e))
if ok:
 for lang in FILES:
  pa,pb=FILES[lang]['chatgpt'],FILES[lang]['claude']
  da,db=disclaimer(orig[pa]),disclaimer(orig[pb])
  before=sim(vis(orig[pa]).replace(da,''),vis(orig[pb]).replace(db,''))
  after=sim(vis(cand[pa]).replace(da,''),vis(cand[pb]).replace(db,''))
  log.append('%s similarity tokenJaccard/trigram before=%s after=%s disclaimer_excluded=%r'%(lang,before,after,da[:80]))
  if not(after[0]<before[0] and after[1]<before[1]): ok=False; log.append(lang+' SIMILARITY GATE FAIL')
 for path in cand:
  o,n=orig[path],cand[path]
  if disclaimer(o)!=disclaimer(n) or disclaimer(o) not in vis(n): ok=False; log.append(path+' DISCLAIMER CHANGED')
  for tok in ['500','120','30']:
   co=len(re.findall(r'(?<![0-9])'+tok+r'(?![0-9])',vis(o))); cn=len(re.findall(r'(?<![0-9])'+tok+r'(?![0-9])',vis(n)))
   log.append('%s price token %s count %d->%d'%(path,tok,co,cn))
   if co!=cn: ok=False; log.append(path+' PRICE TOKEN GATE FAIL '+tok)
  btn=len(re.findall(r'class="btn"',n)); log.append(path+' btn CTA count='+str(btn))
  if btn!=1: ok=False; log.append(path+' CTA GATE FAIL')
  for m in re.findall(r'(?is)<script type="application/ld\+json">(.*?)</script>',n):
   try: json.loads(m)
   except Exception as e: ok=False; log.append(path+' JSON-LD INVALID '+repr(e))
  # visible FAQ == JSON-LD
  qa=[]
  for d in re.findall(r'(?is)<details.*?</details>',n):
   qa.append((vis(re.search(r'(?is)<summary[^>]*>(.*?)</summary>',d).group(1)),vis(re.sub(r'(?is)<summary.*?</summary>','',d))))
  fj=[json.loads(m) for m in re.findall(r'(?is)<script type="application/ld\+json">(.*?)</script>',n) if 'FAQPage' in m]
  jq=[(e['name'],e['acceptedAnswer']['text']) for e in fj[0]['mainEntity']] if fj else []
  if qa!=jq: ok=False; log.append(path+' FAQ JSON-LD MISMATCH')
  if len(set(q for q,a in qa))!=len(qa): ok=False; log.append(path+' DUPLICATE FAQ Q')
  log.append(path+' digit runs before='+str(sorted(Counter(re.findall(r'[0-9]+',vis(o))).items())))
  log.append(path+' digit runs after ='+str(sorted(Counter(re.findall(r'[0-9]+',vis(n))).items())))
 # FR broken apostrophes sitewide (candidate substituted)
 frbad=0; frfiles=glob.glob('fr/**/*.html',recursive=True)
 for f in frfiles:
  t=vis(cand.get(f,open(f,encoding='utf-8').read()))
  hits=re.findall(r"(?i)\b(?:l|d|j|n|s|t|c|m|qu) (?:a|e|i|o|u|y|h)[a-zà-ÿ]+",t)
  if hits: frbad+=len(hits); log.append('FR elision hits '+f+': '+str(hits[:10]))
 log.append('FR broken-apostrophe count=%d across %d FR files'%(frbad,len(frfiles)))
 if frbad: ok=False
 # title/H1/meta uniqueness for target files sitewide
 allhtml=glob.glob('**/*.html',recursive=True)
 def field(s,kind):
  if kind=='title': m=re.search(r'(?is)<title>(.*?)</title>',s)
  elif kind=='h1': m=re.search(r'(?is)<h1[^>]*>(.*?)</h1>',s)
  else: m=re.search(r'(?is)<meta name="description" content="([^"]*)"',s)
  return vis(m.group(1)) if m else ''
 for kind in ['title','h1','meta']:
  vals={}
  for f in allhtml:
   v=field(cand.get(f,open(f,encoding='utf-8',errors='ignore').read()),kind)
   if v: vals.setdefault(v,[]).append(f)
  for path in cand:
   v=field(cand[path],kind)
   if len(vals.get(v,[]))>1: ok=False; log.append('DUPLICATE '+kind+' '+path+' '+str(vals[v]))
  log.append(kind+' uniqueness checked over '+str(len(allhtml))+' html files')
 # 349 / 700 visible counts target pages
 for path in cand:
  log.append(path+' 349 count='+str(vis(cand[path]).count('349'))+' 700 count='+str(len(re.findall(r'(?<![0-9])700(?![0-9])',vis(cand[path])))))
  if '349' in vis(cand[path]) and '349' not in vis(orig[path]): ok=False
 # sitemap
 sm=open('sitemap.xml',encoding='utf-8').read(); locs=re.findall(r'<loc>(.*?)</loc>',sm)
 log.append('sitemap loc count='+str(len(locs)))
 if len(locs)!=700: ok=False; log.append('SITEMAP COUNT GATE FAIL')
 newsitemap=sm
 for path in cand:
  url='https://saiddigital.dpdns.org/'+path.replace('index.html','')
  pat=re.compile(r'(<loc>'+re.escape(url)+r'</loc>\s*<lastmod>)[^<]*(</lastmod>)')
  if pat.search(newsitemap): newsitemap=pat.sub(r'\g<1>2027-01-01\g<2>',newsitemap)
  else: log.append('sitemap lastmod pattern not found for '+url)
 if re.findall(r'<loc>(.*?)</loc>',newsitemap)!=locs: ok=False; log.append('SITEMAP SET/ORDER CHANGED')
 # frozen hashes
 frozen=[f for f in allhtml if 'apple-tv' in f or 'peacock' in f]
 log.append('frozen apple-tv/peacock files='+str(sorted(frozen)))
 for f in sorted(frozen): log.append('frozen sha256 '+f+' '+hashlib.sha256(open(f,'rb').read()).hexdigest())
log.append('GATE RESULT: '+('PASS' if ok else 'FAIL - NOT PUBLISHING'))
open('seo-batch61-gate.txt','w',encoding='utf-8').write('\n'.join(log)+'\n')
open('seo-batch61-results.txt','w',encoding='utf-8').write('\n'.join(log)+'\n')
if ok:
 for path,s in cand.items(): open(path,'w',encoding='utf-8').write(s)
 open('sitemap.xml','w',encoding='utf-8').write(newsitemap)
 with open('seo-batch61-results.txt','a',encoding='utf-8') as fh: fh.write('PUBLISHED: 6 pages rewritten, sitemap lastmod only for changed files, loc set/order unchanged at 700.\n')
print('\n'.join(log[-20:]))
