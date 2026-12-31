import os,re,json,html,itertools,hashlib,collections
PRIX='/fr/prix-abonnements-maroc/';PAY='/fr/comment-payer/';GAR='/fr/garantie/';PROD='/fr/produits/chatgpt-plus-maroc/';FAQP='/fr/faq/'
REQ=[PRIX,PAY,GAR,PROD,FAQP]
STOP=set('''le la les de des du un une et est sont dans que qui quoi dont où ou au aux en sur sous par pour avec sans chez entre vers depuis pendant avant après comme mais donc car ni ne pas plus moins très trop peu beaucoup tout tous toute toutes même aussi alors ainsi afin ceci cela celui celle ceux celles il elle ils elles nous vous je tu on se sa son ses leur leurs mon ma mes ton ta tes notre nos votre vos y être avoir fait faire peut peuvent doit doivent va vont the and for with you your are this that from have has will can our all any more about into than then them they their what when where which while who how not but في من إلى على أن إن ما لا لم لن هو هي كان كانت يكون تكون هذا هذه ذلك تلك الذي التي الذين مع عن عند لدى بين غير كل أي أيضا بعد قبل عندئذ لكن بل أو ثم إذا لو حتى كي لكي ذات نفس نحو دون خلف أمام فوق تحت'''.split())
def visible(h):
 h=re.sub(r'<script.*?</script>',' ',h,flags=re.S|re.I);h=re.sub(r'<style.*?</style>',' ',h,flags=re.S|re.I)
 h=re.sub(r'<!--.*?-->',' ',h,flags=re.S);h=re.sub(r'<[^>]+>',' ',h)
 return re.sub(r'\s+',' ',html.unescape(h)).strip()
def cset(h):
 w=re.findall(r"[^\W\d_]+",visible(h).lower(),flags=re.UNICODE)
 return set(x for x in w if len(x)>2 and x not in STOP)
def pairs(files):
 sets={k:cset(open(v,encoding='utf-8').read()) for k,v in files.items()};vals=[]
 for a,b in itertools.combinations(files,2):
  vals.append((len(sets[a]&sets[b])/len(sets[a]|sets[b]),a,b))
 return vals,sets
def stats(vals):
 js=[v[0] for v in vals];return 'mean %.4f min %.4f max %.4f'%(sum(js)/len(js),min(js),max(js))
def hashes():
 out={}
 for root,dirs,fs in os.walk('.'):
  if '.git' in dirs:dirs.remove('.git')
  for f in fs:
   p=os.path.relpath(os.path.join(root,f))
   if p in ('seo-batch51.py','seo-batch51-notes.txt','.github/workflows/seo-batch51.yml'):continue
   out[p]=hashlib.sha256(open(p,'rb').read()).hexdigest()
 return out
PAGES=[
 dict(slug='abonnement-pas-cher',title='Abonnement pas cher : lequel vaut vraiment le coup ? | Said Digital',meta='Choisir un abonnement numérique pas cher sans se tromper : ChatGPT Plus privé à 120 MAD/mois, Canva Pro à 30 MAD/an, et les questions à se poser avant.',h1='Abonnement pas cher : lequel mérite votre argent ?',alt='Illustration du choix entre plusieurs abonnements numériques bon marché',cta='Demander quel abonnement me convient',official=('https://www.canva.com/pro/','la présentation officielle de Canva Pro'),sections=[
  ('Ici, « abonnement » ne parle pas de téléphone',['Précisons-le dès le départ : sur cette page, un abonnement désigne un service numérique auquel on accède en ligne, par exemple un assistant d’intelligence artificielle ou un outil de création graphique. Il ne s’agit ni d’un forfait mobile, ni d’une ligne internet, ni d’une recharge téléphonique. Cette distinction change tout, car le bon choix dépend de l’usage quotidien que vous ferez du service, pas du volume de données ou des minutes d’appel.','Un tarif bas ne suffit donc pas à décider. Un service bon marché mais rarement ouvert reste de l’argent dormant, tandis qu’un outil utilisé chaque matin pour rédiger, étudier, concevoir ou vendre peut devenir rentable très vite. La vraie question n’est pas « quel est le moins cher ? », mais « lequel vais-je réellement exploiter, semaine après semaine ? ».']),
  ('Trois questions avant de choisir',['Première question : quelle tâche précise voulez-vous accomplir ? Rédiger des courriels, préparer des cours, résumer des documents et brainstormer relèvent plutôt de ChatGPT Plus. Créer des affiches, des publications pour les réseaux sociaux, des présentations ou des logos oriente vers Canva Pro. Deuxième question : à quelle fréquence ? Un besoin ponctuel supporte une formule courte, alors qu’un usage professionnel régulier justifie une durée plus longue. Troisième question : travaillez-vous seul ou en équipe, et vos fichiers doivent-ils rester dans votre propre espace ?','Répondre honnêtement à ces trois points évite l’erreur classique : acheter le produit dont tout le monde parle alors que votre besoin réel se situe ailleurs. Un étudiant qui prépare un mémoire, une commerçante qui publie des visuels chaque jour et un développeur qui débogue du code ne tireront pas la même valeur du même abonnement.']),
  ('Deux repères de prix confirmés',['Chez Said Digital, le compte privé ChatGPT Plus est proposé à 120 MAD par mois, avec une formule annuelle à 700 MAD par an pour celles et ceux qui savent déjà qu’ils s’en serviront longtemps. Canva Pro, activé sur votre propre adresse e-mail, est à 30 MAD par an. Ces deux montants sont les repères confirmés de cette page ; tout le reste du catalogue se vérifie au cas par cas plutôt que d’être deviné.','Comparez ces chiffres à votre usage, pas seulement entre eux. Trente dirhams pour une année de création graphique ne remplacent pas un assistant de rédaction, et inversement. Le « pas cher » intelligent consiste à payer pour la fonction qui vous fait gagner du temps, puis à laisser de côté les options décoratives que vous n’ouvrirez jamais.']),
  ('Ce qui est confirmé, et ce qui se confirme sur WhatsApp',['Sont confirmés ici : les deux prix ci-dessus, la nature privée du compte ChatGPT Plus et l’activation de Canva Pro sur l’e-mail du client. En revanche, la disponibilité immédiate, le moyen de règlement adapté à votre situation et le délai exact d’activation se confirment sur WhatsApp au moment de la demande, parce qu’ils dépendent du jour et de votre contexte.','Cette séparation est volontaire. Elle vous évite de payer sur la base d’une promesse vague : vous décrivez votre besoin, on vous répond avec le produit, la durée et le montant exacts, et vous décidez ensuite. Si votre usage reste flou, dites-le simplement ; un conseil honnête vaut mieux qu’un abonnement inadapté.']),
  ('Vérifier avant de trancher',['Pour comparer l’ensemble des tarifs, consultez <a href="'+PRIX+'">la grille des prix des abonnements au Maroc</a>. Le déroulement du règlement est détaillé sur <a href="'+PAY+'">la page qui explique comment payer</a>, et les engagements en cas de souci figurent sur <a href="'+GAR+'">la page garantie</a>. Si votre hésitation porte surtout sur l’assistant d’OpenAI, la <a href="'+PROD+'">fiche du compte ChatGPT Plus au Maroc</a> décrit le produit, tandis que la <a href="'+FAQP+'">foire aux questions générale</a> répond aux interrogations les plus fréquentes.','Pour juger Canva Pro sur ses fonctions plutôt que sur des rumeurs, lisez aussi '+ 'OFFICIAL' +' : elle décrit les outils de création inclus, ce qui aide à décider si le design fait vraiment partie de votre quotidien.'])] ,faqs=[
  ('Un abonnement pas cher, est-ce un forfait téléphonique ?','Non. Ici, il s’agit de services numériques en ligne comme ChatGPT Plus ou Canva Pro, pas d’un forfait mobile ni d’une ligne internet.'),
  ('Quel abonnement choisir si je débute ?','Partez de votre tâche la plus fréquente : écrire et réfléchir avec ChatGPT Plus, ou créer des visuels avec Canva Pro. En cas de doute, décrivez votre usage sur WhatsApp avant de payer.'),
  ('Quels prix sont confirmés sur cette page ?','Le compte privé ChatGPT Plus à 120 MAD par mois et Canva Pro à 30 MAD par an sur votre propre e-mail. La disponibilité et le délai d’activation se confirment sur WhatsApp.'),
  ('Vaut-il mieux payer au mois ou à l’année ?','Au mois si vous testez encore votre usage, à l’année si le service fait déjà partie de votre routine de travail ou d’études.'),
  ('Puis-je changer d’avis après la confirmation WhatsApp ?','Oui, tant que le paiement n’est pas effectué, vous pouvez renoncer ou choisir un autre produit sans frais.')],faqh2='Questions pour choisir le bon abonnement'),
 dict(slug='abonnement-pas-cher-maroc',title='Abonnement pas cher au Maroc : le vrai prix à payer | Said Digital',meta='Le vrai coût d’un abonnement au Maroc : carte internationale, frais de change, renouvellements automatiques, et ChatGPT Plus privé à 120 MAD/mois.',h1='Abonnement pas cher au Maroc : le prix réel, sans surprise',alt='Illustration du coût réel d’un abonnement numérique payé depuis le Maroc',cta='Vérifier le prix exact depuis le Maroc',official=('https://help.openai.com/en/articles/7232927-canceling-your-chatgpt-subscription','l’aide officielle d’OpenAI sur l’annulation d’un abonnement ChatGPT'),sections=[
  ('Pas un forfait télécom, un service en ligne',['Au Maroc, le mot « abonnement » évoque d’abord l’opérateur mobile ou le fournisseur internet. Cette page parle d’autre chose : de services numériques comme ChatGPT Plus ou Canva Pro, accessibles depuis un navigateur ou une application. Le piège n’est donc pas la couverture réseau, mais la manière dont le paiement en devise étrangère se transforme en dirhams sur votre relevé.','Le prix affiché sur un site international n’est presque jamais le montant final débité chez vous. Entre la conversion monétaire, les frais bancaires et le renouvellement automatique, l’écart peut surprendre celles et ceux qui n’ont regardé que le chiffre en dollars ou en euros.']),
  ('Carte internationale et frais de change',['Payer directement un service étranger suppose souvent une carte internationale, une dotation en devises à jour et l’acceptation de frais de conversion appliqués par votre banque. Le taux retenu le jour du débit n’est pas celui que vous aviez estimé la veille, et chaque renouvellement mensuel repasse par le même mécanisme. Résultat : un montant qui semblait stable varie d’un mois à l’autre.','S’y ajoutent les refus de paiement, les cartes bloquées pour suspicion de fraude et les plafonds atteints au mauvais moment. Pour un outil de travail, cette incertitude a un coût caché : le service s’interrompt précisément quand un dossier urgent attend.']),
  ('Le piège du renouvellement automatique',['La plupart des services en ligne renouvellent l’abonnement sans vous redemander votre accord, jusqu’à ce que vous annuliez vous-même dans les réglages du compte. Si vous aviez souscrit pour un besoin ponctuel — un examen, un projet, une campagne — les débits continuent pendant que vous n’utilisez plus rien. C’est le « pas cher » qui devient cher en silence.','Avant toute souscription directe, notez la date de renouvellement et la procédure d’annulation. Pour ChatGPT, '+ 'OFFICIAL' +' explique où se trouve l’option et ce qui se passe après l’annulation ; la lire avant de payer évite bien des relevés incompris.']),
  ('Un prix en dirhams, connu d’avance',['Said Digital propose le compte privé ChatGPT Plus à 120 MAD par mois et Canva Pro à 30 MAD par an, activé sur votre propre adresse e-mail. Le montant est annoncé en dirhams avant le règlement, sans conversion surprise ni frais de change à calculer. Le paiement peut se faire par virement bancaire, Cash Plus ou Wafacash, selon ce qui vous convient.','Cette prévisibilité est le cœur de l’offre pour un client marocain : vous savez ce que vous payez, pour quelle durée, et vous renouvelez seulement si vous le décidez. Aucun débit automatique ne vient prolonger un service que vous avez cessé d’utiliser.']),
  ('Comparer le coût complet, pas le prix affiché',['Pour situer ces montants dans l’ensemble du catalogue, parcourez <a href="'+PRIX+'">les prix des abonnements au Maroc</a>. Les modalités locales de règlement sont décrites sur <a href="'+PAY+'">la page comment payer</a>, les engagements du vendeur sur <a href="'+GAR+'">la page garantie</a>, et le détail du produit le plus demandé sur la <a href="'+PROD+'">fiche ChatGPT Plus Maroc</a>. La <a href="'+FAQP+'">page des questions fréquentes</a> couvre les cas particuliers.','Faites l’addition complète avant de conclure qu’une offre étrangère est moins chère : conversion, frais, renouvellements oubliés et interruptions. C’est ce total, et non le prix vitrine, qui doit être comparé aux 120 MAD mensuels annoncés ici.'])] ,faqs=[
  ('Pourquoi le prix débité diffère-t-il du prix affiché à l’étranger ?','À cause de la conversion en dirhams et des frais de change de votre banque, recalculés à chaque débit, y compris lors des renouvellements automatiques.'),
  ('Faut-il une carte internationale avec Said Digital ?','Non. Le paiement se fait en dirhams, par virement, Cash Plus ou Wafacash, pour le montant confirmé avant le règlement.'),
  ('L’abonnement se renouvelle-t-il automatiquement ?','Non, vous renouvelez seulement si vous le demandez. Aucun débit automatique ne prolonge le service à votre insu.'),
  ('Quel est le prix confirmé de ChatGPT Plus au Maroc ?','Le compte privé est à 120 MAD par mois. Canva Pro est à 30 MAD par an sur votre propre e-mail.'),
  ('Cette page concerne-t-elle les forfaits mobiles ?','Non, uniquement les services numériques en ligne comme ChatGPT Plus et Canva Pro, pas les opérateurs télécom.')],faqh2='Questions sur le prix réel au Maroc'),
 dict(slug='acheter-chatgpt-plus',title='Acheter ChatGPT Plus : les étapes, de WhatsApp à l’activation | Said Digital',meta='Acheter ChatGPT Plus pas à pas : confirmation sur WhatsApp, paiement de 120 MAD/mois, activation du compte privé et garantie expliquée.',h1='Acheter ChatGPT Plus, étape par étape',alt='Illustration des étapes d’achat et d’activation de ChatGPT Plus',cta='Commencer mon achat ChatGPT Plus',official=('https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus','la page d’aide officielle « What is ChatGPT Plus? » d’OpenAI'),sections=[
  ('Avant de payer : ce qui doit être clair',['Acheter ChatGPT Plus ne devrait jamais commencer par un paiement. La première étape consiste à écrire sur WhatsApp en précisant la durée souhaitée et l’usage prévu. En réponse, vous recevez la confirmation du produit exact — un compte privé —, du montant et du délai d’activation. Tant que ces trois éléments ne sont pas écrits noir sur blanc, ne réglez rien.','Cette confirmation préalable protège les deux côtés : vous savez ce que vous achetez, et le vendeur sait ce qu’il doit livrer. Si une réponse reste floue sur la durée ou sur la nature du compte, posez la question avant, pas après.']),
  ('Le parcours, de la demande à la connexion',['Le déroulement tient en quelques gestes. Vous envoyez votre demande sur WhatsApp, vous validez le récapitulatif reçu, puis vous réglez par le moyen convenu : virement bancaire, Cash Plus ou Wafacash. Une fois le paiement vérifié, les accès du compte privé vous sont transmis et vous vous connectez pour vérifier que tout fonctionne.','Gardez la conversation WhatsApp : elle sert de trace de la commande, de la durée convenue et des engagements pris. En cas de question pendant la période couverte, c’est dans ce fil que le suivi se fait, sans formulaire ni ticket anonyme.']),
  ('Combien coûte l’achat, concrètement',['Le compte privé ChatGPT Plus est à 120 MAD par mois. Pour un usage durable, la formule annuelle est à 700 MAD par an. Canva Pro, pour celles et ceux qui créent aussi des visuels, est à 30 MAD par an sur votre propre adresse e-mail. Ces montants sont confirmés sur WhatsApp avant tout règlement.','Prix pays développés + Grille complète : dans les pays développés, ChatGPT Plus est proposé à 15 USD/EUR/GBP par mois et Canva Pro à 9 USD/EUR/GBP par an. La grille complète des tarifs Said Digital se consulte sur <a href="'+PRIX+'">la page des prix des abonnements</a>. Aucun paiement PayPal n’est promis : le moyen de règlement exact est confirmé sur WhatsApp avant de payer.']),
  ('Garantie et suivi après activation',['L’achat comprend un suivi pendant la durée convenue : si l’accès cesse de fonctionner pour une raison qui ne vient pas de vous, signalez-le sur WhatsApp et le problème est traité selon les termes de <a href="'+GAR+'">la garantie Said Digital</a>. Lisez cette page avant de commander pour connaître précisément ce qui est couvert.','Pour comprendre ce que contient l’offre d’OpenAI elle-même, consultez '+ 'OFFICIAL' +'. Elle décrit les avantages du plan Plus par rapport à la version gratuite, ce qui vous permet de vérifier que le produit correspond à votre besoin avant l’achat.']),
  ('Les pages utiles avant de commander',['Le détail du produit figure sur la <a href="'+PROD+'">fiche ChatGPT Plus au Maroc</a>, les moyens de règlement acceptés sur <a href="'+PAY+'">la page comment payer</a>, et les réponses aux hésitations courantes sur la <a href="'+FAQP+'">foire aux questions</a>. Prenez le temps de les parcourir : un achat compris est un achat sans mauvaise surprise.','Quand tout est clair, le bouton WhatsApp ci-dessous ouvre la conversation avec la référence de cette page, pour que votre demande soit traitée dans le bon contexte dès le premier message.'])] ,faqs=[
  ('Comment se déroule l’achat de ChatGPT Plus ?','Vous écrivez sur WhatsApp, vous validez le récapitulatif (produit, durée, montant), vous payez par le moyen convenu, puis vous recevez les accès du compte privé.'),
  ('Que faut-il confirmer avant de payer ?','La nature privée du compte, la durée choisie, le montant exact en dirhams et le délai d’activation, tous écrits dans la conversation WhatsApp.'),
  ('Quels moyens de paiement sont acceptés ?','Virement bancaire, Cash Plus ou Wafacash, selon ce qui est confirmé sur WhatsApp. Aucun paiement PayPal n’est promis.'),
  ('Que couvre la garantie après l’achat ?','Un suivi pendant la durée convenue si l’accès cesse de fonctionner pour une raison indépendante de vous, selon les termes de la page garantie.'),
  ('Combien coûte le compte privé ChatGPT Plus ?','120 MAD par mois, montant confirmé sur WhatsApp avant le règlement.')],faqh2='Questions sur l’achat de ChatGPT Plus'),
 dict(slug='chatgpt-plus-pas-cher-maroc',title='ChatGPT Plus pas cher au Maroc : privé ou partagé ? | Said Digital',meta='ChatGPT Plus moins cher au Maroc : compte privé à 120 MAD/mois ou compte partagé, les différences réelles et comment payer moins sans risque.',h1='ChatGPT Plus pas cher au Maroc : le type de compte change tout',alt='Illustration comparant compte ChatGPT Plus privé et compte partagé au Maroc',cta='Demander le compte privé à 120 MAD',official=('https://chatgpt.com/pricing/','la page officielle des plans et tarifs de ChatGPT'),sections=[
  ('Comment payer moins cher ChatGPT Plus ?',['Répondons honnêtement à la question que tout le monde tape dans Google. Il existe trois manières de réduire la facture : choisir une durée plus longue, accepter un compte partagé avec d’autres utilisateurs, ou rester sur la version gratuite en acceptant ses limites. Chacune a un prix caché différent, et c’est ce prix-là qu’il faut regarder.','La version gratuite convient pour découvrir l’outil, mais elle plafonne vite dès qu’on travaille sérieusement. Le compte partagé semble bon marché, mais vous partagez l’espace, l’historique et parfois les limites d’utilisation avec des inconnus. La durée longue, elle, baisse le coût mensuel sans rien sacrifier.']),
  ('Privé ou partagé : ce que le prix ne dit pas',['Un compte privé vous appartient : vos conversations restent les vôtres, votre mot de passe ne dépend de personne, et les limites d’usage ne sont pas consommées par quelqu’un d’autre à l’autre bout du pays. Un compte partagé, au contraire, peut voir ses accès modifiés, ses conversations consultées ou son quota épuisé sans que vous y soyez pour rien.','Quand un vendeur affiche un tarif très bas sans préciser le type de compte, demandez toujours : privé ou partagé ? Si la réponse esquive, vous avez votre réponse. Le pas cher qui expose vos documents de travail n’est pas une économie, c’est un risque déguisé.']),
  ('Le tarif privé confirmé au Maroc',['Chez Said Digital, le compte privé ChatGPT Plus est à 120 MAD par mois, et la formule annuelle à 700 MAD par an pour celles et ceux qui veulent le coût mensuel le plus bas sans partager leur compte. C’est, concrètement, la réponse honnête à « comment payer moins cher » : la durée plutôt que le partage.','Pour comparer avec les autres produits du catalogue, voyez <a href="'+PRIX+'">la grille des prix au Maroc</a> et la <a href="'+PROD+'">fiche détaillée de ChatGPT Plus</a>. Les moyens de règlement locaux sont sur <a href="'+PAY+'">la page comment payer</a>, les engagements sur <a href="'+GAR+'">la page garantie</a>, et les cas particuliers sur la <a href="'+FAQP+'">foire aux questions</a>.']),
  ('Vérifier l’offre officielle avant de comparer',['Pour savoir ce que le plan Plus contient réellement, lisez '+ 'OFFICIAL' +' : elle présente les plans d’OpenAI et leurs différences. Comparer un prix marocain en dirhams à cette référence aide à juger si une offre est cohérente ou trop belle pour être honnête.','Méfiez-vous des promesses impossibles : un compte « à vie », un accès « illimité garanti » ou un prix divisé par dix sans explication sont des signaux d’alarme. Un vendeur sérieux annonce un type de compte, une durée et un montant, puis les confirme par écrit avant le paiement.'])] ,faqs=[
  ('Comment payer moins cher ChatGPT Plus au Maroc ?','En choisissant la durée annuelle du compte privé plutôt qu’un compte partagé : le coût mensuel baisse sans exposer vos conversations ni vos limites d’usage.'),
  ('Quelle est la différence entre compte privé et compte partagé ?','Le compte privé n’appartient qu’à vous : conversations, mot de passe et quota personnels. Le compte partagé est utilisé par plusieurs personnes, avec les risques que cela implique.'),
  ('Quel est le prix du compte privé ?','120 MAD par mois, confirmé sur WhatsApp avant le paiement, avec une formule annuelle pour un coût mensuel réduit.'),
  ('Un prix très bas est-il forcément une bonne affaire ?','Non. Sans précision sur le type de compte et la durée, un tarif anormalement bas cache souvent un partage ou une durée très courte.'),
  ('La version gratuite suffit-elle ?','Pour découvrir l’outil oui, mais ses limites deviennent vite contraignantes pour un travail régulier, d’où l’intérêt du plan Plus privé.')],faqh2='Questions sur ChatGPT Plus moins cher'),
 dict(slug='compte-prive-chatgpt-plus',title='Compte privé ChatGPT Plus : confidentialité et contrôle | Said Digital',meta='Compte privé ChatGPT Plus à 120 MAD/mois : qui voit vos conversations, qui contrôle le mot de passe, et pourquoi cela compte pour un usage pro.',h1='Compte privé ChatGPT Plus : vos conversations restent les vôtres',alt='Illustration de la confidentialité d’un compte ChatGPT Plus privé',cta='Demander un compte privé ChatGPT Plus',official=('https://openai.com/policies/privacy-policy/','la politique de confidentialité officielle d’OpenAI'),sections=[
  ('Qui peut lire vos conversations ?',['C’est la question centrale, et elle mérite une réponse nette. Sur un compte privé, vos échanges avec ChatGPT ne sont visibles que par vous, dans votre historique personnel. Sur un compte partagé, toute personne connectée au même compte peut ouvrir l’historique et lire ce que les autres y ont écrit : brouillons de courriels, idées de projets, documents collés pour résumé.','Pour un usage personnel léger, certains s’en accommodent. Dès qu’il s’agit de travail — devis, contrats, données clients, stratégie commerciale — partager son historique revient à laisser un classeur ouvert sur un comptoir. Le compte privé ferme ce classeur.']),
  ('Qui contrôle le mot de passe ?',['Le second enjeu est le contrôle de l’accès. Sur un compte partagé, n’importe quel utilisateur peut changer le mot de passe et verrouiller les autres dehors, volontairement ou par maladresse. Vous dépendez alors du vendeur pour récupérer un accès que vous aviez payé. Sur un compte privé, les identifiants sont les vôtres et personne d’autre ne peut les modifier.','Ce contrôle a aussi une valeur pratique : vous réglez vos propres paramètres, vos instructions personnalisées et vos préférences de confidentialité, sans qu’un inconnu les écrase le lendemain. Votre espace de travail reste stable d’une semaine à l’autre.']),
  ('Un usage professionnel sans arrière-pensée',['Avocats, comptables, enseignants, commerçants, créateurs de contenu : dès que l’outil touche à des informations sensibles, la confidentialité cesse d’être un luxe. Le compte privé ChatGPT Plus est proposé à 120 MAD par mois chez Said Digital, avec un suivi pendant la durée convenue. Canva Pro, activé sur votre propre e-mail à 30 MAD par an, suit la même logique : vos créations restent dans votre espace.','Pour comprendre comment OpenAI traite les données de ses utilisateurs, lisez '+ 'OFFICIAL' +'. Elle explique quelles informations sont collectées et les choix dont vous disposez ; la consulter fait partie d’un usage professionnel responsable.']),
  ('Vérifier les engagements avant de commander',['Le détail du produit est sur la <a href="'+PROD+'">fiche ChatGPT Plus Maroc</a>, l’ensemble des tarifs sur <a href="'+PRIX+'">la page des prix des abonnements</a>, les modalités de règlement sur <a href="'+PAY+'">la page comment payer</a> et les engagements du vendeur sur <a href="'+GAR+'">la page garantie</a>. La <a href="'+FAQP+'">foire aux questions</a> traite des situations particulières.','Avant de payer, faites confirmer par écrit sur WhatsApp qu’il s’agit bien d’un compte privé, sa durée et son montant. Cette phrase dans la conversation vaut engagement : si l’accès livré ne correspond pas, vous avez une trace claire de ce qui avait été promis.'])] ,faqs=[
  ('Qui voit mes conversations sur un compte privé ?','Vous seul. Votre historique n’est pas partagé avec d’autres utilisateurs, contrairement à un compte partagé où chacun peut lire les échanges des autres.'),
  ('Qui peut changer le mot de passe ?','Sur un compte privé, vous seul contrôlez les identifiants. Sur un compte partagé, tout utilisateur peut modifier le mot de passe et bloquer les autres.'),
  ('Le compte privé convient-il à un usage professionnel ?','Oui, c’est précisément son intérêt : documents de travail, données clients et projets restent dans un espace que vous contrôlez.'),
  ('Combien coûte le compte privé ChatGPT Plus ?','120 MAD par mois chez Said Digital, avec confirmation écrite sur WhatsApp avant le paiement.'),
  ('Comment vérifier qu’un compte est vraiment privé ?','Demandez une confirmation écrite du type de compte, de la durée et du montant avant de payer, et gardez la conversation comme trace.')],faqh2='Questions sur la confidentialité du compte privé'),
 dict(slug='abonnements-europe-francophone',title='Abonnements en Europe francophone : prix en euros confirmés | Said Digital',meta='Abonnements numériques pour la France, la Belgique et la Suisse : prix en euros confirmé sur WhatsApp avant de payer, sans surprise de conversion.',h1='Abonnements pour l’Europe francophone, en toute clarté',alt='Illustration d’abonnements numériques pour les francophones d’Europe',cta='Demander mon prix en euros',official=('https://www.canva.com/pricing/','la page officielle des tarifs de Canva'),sections=[
  ('Francophones d’Europe, même besoin, autre monnaie',['Vous vivez en France, en Belgique, en Suisse ou au Luxembourg et vous cherchez un abonnement numérique sans vous battre avec des pages en anglais ? Le besoin est le même qu’ailleurs — travailler, étudier, créer — mais la monnaie change : ici, tout se raisonne en euros, et c’est dans cette devise que le montant doit vous être annoncé.','Said Digital accompagne aussi les clients francophones d’Europe, en français, sur WhatsApp. Pas de tunnel de commande incompréhensible : vous décrivez le produit souhaité, on vous répond avec le prix en euros et la durée, et vous décidez en connaissance de cause.']),
  ('Le prix en euros, confirmé avant de payer',['Le principe est simple et il ne souffre aucune exception : le montant exact en euros, la durée et la nature du compte sont confirmés sur WhatsApp avant tout paiement. Vous ne payez jamais un prix « à peu près » ni une estimation susceptible de changer entre la conversation et le débit.','Cette confirmation préalable est particulièrement importante depuis l’Europe, où les habitudes de paiement et les délais bancaires diffèrent. Le moyen de règlement adapté à votre pays vous est indiqué dans la conversation, avant que vous ne vous engagiez, afin qu’il n’y ait aucune improvisation au moment de régler.']),
  ('Ce qui change par rapport au Maroc',['Trois choses changent : la devise, le moyen de règlement proposé et parfois le délai d’activation selon l’heure à laquelle vous écrivez. Ce qui ne change pas : la nature des produits, le suivi pendant la durée convenue et l’exigence d’une confirmation écrite avant paiement.','Pour comparer les produits entre eux, la <a href="'+PRIX+'">page des prix des abonnements</a> donne les repères du catalogue, la <a href="'+PROD+'">fiche ChatGPT Plus</a> décrit le compte privé, <a href="'+PAY+'">la page comment payer</a> explique le déroulement général, <a href="'+GAR+'">la page garantie</a> précise les engagements et la <a href="'+FAQP+'">foire aux questions</a> répond aux interrogations courantes. Votre prix en euros, lui, se confirme dans la conversation.']),
  ('Comparer avec les tarifs officiels',['Pour juger une offre, rien ne vaut la source : '+ 'OFFICIAL' +' présente les formules de Canva et leurs tarifs selon les pays. La consulter vous aide à situer ce qui vous est proposé et à poser les bonnes questions sur la durée et le type d’accès.','Un vendeur sérieux ne craint pas cette comparaison. Il annonce un produit, une durée et un montant en euros, les écrit dans la conversation, puis seulement vous invite à payer. Si l’un de ces éléments reste vague, demandez-le avant de continuer.'])] ,faqs=[
  ('Dans quelle monnaie le prix m’est-il annoncé ?','En euros, avec le montant exact, la durée et la nature du compte confirmés sur WhatsApp avant tout paiement.'),
  ('Quels pays francophones sont concernés ?','Principalement la France, la Belgique, la Suisse et le Luxembourg, avec un accompagnement en français sur WhatsApp.'),
  ('Comment se passe le paiement depuis l’Europe ?','Le moyen de règlement adapté à votre pays vous est indiqué dans la conversation WhatsApp, avant que vous ne vous engagiez.'),
  ('Le suivi est-il le même qu’au Maroc ?','Oui, le suivi pendant la durée convenue et la confirmation écrite préalable s’appliquent de la même manière.'),
  ('Puis-je comparer avec les tarifs officiels ?','Oui, et c’est recommandé : les pages officielles des éditeurs présentent leurs formules, ce qui aide à situer l’offre proposée.')],faqh2='Questions des francophones d’Europe'),
]
FILES={p['slug']:'fr/blog/'+p['slug']+'/index.html' for p in PAGES}
before_vals,before_sets=pairs(FILES)
# AR produits audit (measure only): 16 equivalents of EN products family
AR=['chatgpt-plus','canva-pro','capcut-pro','claude-pro','netflix','youtube-premium','spotify-premium','gemini-pro','perplexity-pro','disney-plus','duolingo-super','shahid-vip','prime-video','surfshark-vpn','cursor-pro','grok']
arfiles={s:'produits/'+s+'-maroc/index.html' for s in AR}
missing=[f for f in arfiles.values() if not os.path.exists(f)]
assert not missing,missing
ar_vals,ar_sets=pairs(arfiles)
ar_wc={s:len(visible(open(f,encoding='utf-8').read()).split()) for s,f in arfiles.items()}
hash_before=hashes()
faq_before={};links_before={}
for p in PAGES:
 h=open(FILES[p['slug']],encoding='utf-8').read()
 faq_before[p['slug']]=h.count('"@type": "Question"')+h.count('"@type":"Question"')
 links_before[p['slug']]={u:h.count('href="'+u+'"') for u in REQ}
for p in PAGES:
 f=FILES[p['slug']];h=open(f,encoding='utf-8').read()
 og=re.search(r'<meta property="og:image" content="([^"]*)"',h)
 img=og.group(1) if og else 'https://saiddigital.dpdns.org/assets/logos/chatgpt.webp'
 pub=re.search(r'"datePublished":\s*"([^"]*)"',h)
 pub=pub.group(1) if pub else '2026-12-19'
 url='https://saiddigital.dpdns.org/fr/blog/'+p['slug']+'/'
 def sub(pat,repl,s,flags=0):
  s2,n=re.subn(pat,repl,s,count=1,flags=flags);assert n,pat;return s2
 h=sub(r'<title>.*?</title>','<title>'+html.escape(p['title'])+'</title>',h,re.S)
 h=sub(r'(<meta name="description" content=")[^"]*(")',r'\g<1>'+html.escape(p['meta'],quote=True)+r'\g<2>',h)
 for prop,val in [('og:title',p['title']),('og:description',p['meta'])]:
  if 'property="'+prop+'"' in h:
   h=sub(r'(<meta property="'+prop+r'" content=")[^"]*(")',r'\g<1>'+html.escape(val,quote=True)+r'\g<2>',h)
 for name,val in [('twitter:title',p['title']),('twitter:description',p['meta'])]:
  if 'name="'+name+'"' in h:
   h=sub(r'(<meta name="'+name+r'" content=")[^"]*(")',r'\g<1>'+html.escape(val,quote=True)+r'\g<2>',h)
 article={"@context":"https://schema.org","@type":"Article","headline":p['h1'],"description":p['meta'],"inLanguage":"fr","datePublished":pub,"dateModified":"2026-12-31","author":{"@type":"Organization","name":"Said Digital"},"publisher":{"@type":"Organization","name":"Said Digital"},"mainEntityOfPage":url,"image":img}
 faq={"@context":"https://schema.org","@type":"FAQPage","inLanguage":"fr","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faqs']]}
 crumb={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":"https://saiddigital.dpdns.org/fr/"},{"@type":"ListItem","position":2,"name":"Blog","item":"https://saiddigital.dpdns.org/fr/blog/"},{"@type":"ListItem","position":3,"name":p['h1'],"item":url}]}
 blocks={'Article':article,'FAQPage':faq,'BreadcrumbList':crumb}
 def repl_block(m):
  body=m.group(1)
  for k,v in blocks.items():
   if '"'+k+'"' in body:
    return '<script type="application/ld+json">'+json.dumps(v,ensure_ascii=False)+'</script>'
  return m.group(0)
 h=re.sub(r'<script type="application/ld\+json">(.*?)</script>',repl_block,h,flags=re.S)
 secs=''
 for h2,paras in p['sections']:
  secs+='<h2>'+h2+'</h2>'
  for para in paras:
   para=para.replace('OFFICIAL','<a href="'+p['official'][0]+'" rel="noopener" target="_blank">'+p['official'][1]+'</a>')
   secs+='<p>'+para+'</p>'
 faq_html='<h2>'+p['faqh2']+'</h2>'+''.join('<h3>'+q+'</h3><p>'+a+'</p>' for q,a in p['faqs'])
 wa='https://wa.me/212612039090?text=Bonjour%20Said%20Digital%20(from%20/fr/blog/'+p['slug']+'/)'
 main=('<main><h1>'+p['h1']+'</h1><p class="updated">Dernière mise à jour : 31 décembre 2026</p>'
  '<img src="'+img+'" alt="'+html.escape(p['alt'],quote=True)+'" width="728" height="382" loading="lazy" style="max-width:100%;height:auto;border-radius:14px">'
  +secs+faq_html+'<p><a class="cta" href="'+wa+'">'+p['cta']+' sur WhatsApp</a></p></main>')
 h2,n=re.subn(r'</header>.*?<footer','</header>'+main+'<footer',h,count=1,flags=re.S);assert n;h=h2
 head,foot=h.split('<footer',1)
 foot=re.sub(r'\d{1,2} décembre 2026','31 décembre 2026',foot)
 h=head+'<footer'+foot
 open(f,'w',encoding='utf-8').write(h)
after_vals,after_sets=pairs(FILES)
hash_after=hashes()
changed=sorted(k for k in hash_before if hash_before[k]!=hash_after.get(k))
assert set(changed)==set(FILES.values()),changed
assert set(hash_before)==set(hash_after)
# assertions
titles=[];metas=[];h1s=[];h2all=[];links_after={};faq_after={}
for p in PAGES:
 h=open(FILES[p['slug']],encoding='utf-8').read();t=visible(h)
 titles.append(re.search(r'<title>(.*?)</title>',h,re.S).group(1))
 metas.append(re.search(r'<meta name="description" content="([^"]*)"',h).group(1))
 h1s.append(re.search(r'<h1[^>]*>(.*?)</h1>',h,re.S).group(1))
 h2all+=re.findall(r'<h2[^>]*>(.*?)</h2>',h,re.S)
 for other in FILES:
  if other!=p['slug']:assert ('/fr/blog/'+other+'/') not in h,(p['slug'],other)
 for u in REQ:assert 'href="'+u+'"' in h,(p['slug'],u)
 assert p['official'][0] in h
 assert '(from%20/fr/blog/'+p['slug']+'/))' in h or ('from%20/fr/blog/'+p['slug']+'/') in h
 assert '31 décembre 2026' in t and '2026-12-31' in h
 assert '349' not in h
 assert '700' not in p['meta']
 for q,a in p['faqs']:
  assert q in h and a in h and '700' not in a
 for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S):
  json.loads(b);assert '700' not in b
 if p['slug']!='acheter-chatgpt-plus':
  assert not re.search(r'\d+\s*(USD|EUR|GBP)',' '.join([t])),p['slug']
  assert 'Grille complète' not in t and 'pays développés' not in t.lower() or p['slug']=='x'
 links_after[p['slug']]={u:h.count('href="'+u+'"') for u in REQ}
 faq_after[p['slug']]=len(p['faqs'])
assert len(set(titles))==6 and len(set(metas))==6 and len(set(h1s))==6
assert len(h2all)==len(set(h2all)),[x for x in h2all if h2all.count(x)>1]
eu=open(FILES['abonnements-europe-francophone'],encoding='utf-8').read()
assert 'PayPal' not in eu and 'carte internationale' not in eu.lower()
ach=open(FILES['acheter-chatgpt-plus'],encoding='utf-8').read()
assert 'Prix pays développés + Grille complète' in visible(ach)
notes=[]
def log(*a):
 s=' '.join(str(x) for x in a);print(s);notes.append(s)
log('SEO batch 51 notes - 31 December 2026')
log('FR pas cher family rewritten: 6 pages (trio not previously differentiated)')
log('Method: visible text, unigram content words >2 letters, stopwords removed, set Jaccard')
log('BEFORE',stats(before_vals),'recorded baseline mean 0.6538 min 0.3723 max 0.8788')
log('AFTER',stats(after_vals))
bd={(a,b):j for j,a,b in before_vals}
for j,a,b in after_vals:log(' PAIR before %.4f after %.4f'%(bd[(a,b)],j),a,'vs',b)
log('word counts visible after',{p['slug']:len(visible(open(FILES[p['slug']],encoding='utf-8').read()).split()) for p in PAGES})
log('FAQs before',faq_before,'after',faq_after,'total after',sum(faq_after.values()))
log('internal required links before',links_before)
log('internal required links after',links_after)
log('internal link occurrences added (5 required x 6 pages in body = 30; net occurrence change)',sum(sum(links_after[s].values())-sum(links_before[s].values()) for s in FILES))
log('official outbound links',{p['slug']:p['official'][0] for p in PAGES})
log('changed files only',changed)
log('all other files byte-identical by sha256:',len(hash_before)-len(changed),'of',len(hash_before),'files (includes frozen Apple TV+/Peacock 6, sector 325, city 5, sitemap, homepage)')
FROZEN=['produits/apple-tv-plus-maroc/index.html','fr/produits/apple-tv-plus-maroc/index.html','en/products/apple-tv-plus/index.html','produits/peacock-maroc/index.html','fr/produits/peacock-maroc/index.html','en/products/peacock/index.html']
for f in FROZEN:log('FROZEN unchanged',f,hash_before.get(f)==hash_after.get(f),hash_after.get(f))
log('AR produits audit measure-only: 16 pages',list(arfiles.values()))
log('AR similarity',stats(ar_vals),'pairs',len(ar_vals))
log('AR visible word count range',min(ar_wc.values()),'-',max(ar_wc.values()),ar_wc)
log('AR content set sizes',{k:len(v) for k,v in ar_sets.items()})
log('prices: 120 MAD/month ChatGPT Plus private; 700 MAD/year body only on abonnement-pas-cher, acheter-chatgpt-plus, chatgpt-plus-pas-cher-maroc; Canva Pro 30 MAD/year; developed-country block only acheter-chatgpt-plus')
open('seo-batch51-notes.txt','w',encoding='utf-8').write('\n'.join(notes)+'\n')
print('DONE batch51')
