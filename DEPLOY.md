# Déploiement d'un sous-domaine statique sur tmbtpstudio.com

Recette vérifiée les 22 décembre 2026 (outils et aspirateur). Compter 10 minutes, plus l'attente du certificat.

## 1. Construire et pousser
```
python3 build.py                 # régénère les pages depuis content.py + data/prix.json
git add -A && git commit -m "..."
git push "https://x-access-token:$TOKEN@github.com/tmbtp-public/<repo>.git" main
```
Le jeton GitHub est dans `/tmp/ghtoken2` (workspace) et dans le vault sous « GitHub deploy token (cafe.tmbtpstudio.com) ».
Le fichier `CNAME` à la racine du dépôt doit contenir le sous-domaine, `build.py` l'écrit.

## 2. Créer le dépôt et activer Pages
`tmbtp-public` est un compte utilisateur, pas une organisation : créer le dépôt avec `POST /user/repos`, pas `/orgs/.../repos` (sinon « Not Found »).
```
curl -X POST -H "Authorization: token $TOKEN" https://api.github.com/user/repos -d '{"name":"<repo>","private":false}'
curl -X POST -H "Authorization: token $TOKEN" https://api.github.com/repos/tmbtp-public/<repo>/pages \
  -d '{"source":{"branch":"main","path":"/"},"cname":"<sous-domaine>.tmbtpstudio.com"}'
```

## 3. DNS chez Spaceship
Panneau : `https://www.spaceship.com/fr/application/advanced-dns-application/?userProductId=975b8a21-84b8-4d91-b524-bde694e24834`
(ou : Gestionnaire de domaine → tmbtpstudio.com → DNS avancé).
Ajouter un enregistrement : type **CNAME**, hôte = le sous-domaine seul (ex. `outils`), valeur `tmbtp-public.github.io`, TTL 30 min.
La liste des enregistrements est un tableau éditable : le bouton « Ajouter un enregistrement » ouvre un menu (A, AAAA, MX, CNAME, SRV, TXT, CAA) ; choisir CNAME crée une ligne vide, remplir hôte et valeur, puis « Ajouter ».

Vérifier : `getent hosts <sous-domaine>.tmbtpstudio.com` doit renvoyer `tmbtp-public.github.io`.

## 4. Certificat HTTPS : le point qui fait perdre du temps
GitHub Pages n'émet pas toujours le certificat tout seul, même quand le DNS est bon. Symptôme : `GET /repos/.../pages` renvoie `"https_certificate": null` pendant 20 minutes ou plus, et `curl https://...` échoue (le serveur présente le certificat `*.github.io`).

**Recette qui a marché les deux fois : supprimer et recréer le site Pages avec le domaine déjà en place.**
```
curl -X DELETE -H "Authorization: token $TOKEN" https://api.github.com/repos/tmbtp-public/<repo>/pages
sleep 4
curl -X POST -H "Authorization: token $TOKEN" https://api.github.com/repos/tmbtp-public/<repo>/pages \
  -d '{"source":{"branch":"main","path":"/"},"cname":"<sous-domaine>.tmbtpstudio.com"}'
```
Puis surveiller : `"https_certificate": {"state":"approved"}` et `curl -sI https://<sous-domaine>.tmbtpstudio.com/`.
Pour `outils`, le certificat est arrivé moins d'une minute après la recréation ; pour `aspirateur`, la première tentative n'a rien donné dans les 5 minutes et il a fallu attendre.

## 5. Forcer HTTPS et vérifier
```
curl -X PUT -H "Authorization: token $TOKEN" https://api.github.com/repos/tmbtp-public/<repo>/pages \
  -d '{"https_enforced":true}'
```
Puis vérifier que les 9 pages, `sitemap.xml` et `robots.txt` répondent 200 en https, et que `http://` renvoie un 301 vers `https://`.

## 6. Après
- Capture d'écran de l'accueil en https, envoyée au parent avec l'URL.
- Ne pas soumettre à AdSense : c'est le parent qui décide.
- Les prix vivent dans `data/prix.json` avec leur date ; pour rafraîchir, relire les fiches revendeurs, mettre à jour le fichier et la date, relancer `build.py`, pousser.
