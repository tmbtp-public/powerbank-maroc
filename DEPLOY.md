# Déploiement et rafraîchissement des prix — sites tmbtpstudio.com

Ce document doit suffire à quelqu'un qui n'a jamais vu le travail. Il couvre deux choses :
mettre un site en ligne sur un sous-domaine, et rafraîchir les prix d'un site existant.

Chaque site vit dans son propre dépôt `tmbtp-public/<niche>-maroc`, avec la même structure :

| Fichier | Rôle |
|---|---|
| `content.py` | Tout le texte : accueil, guides, pages légales. Les prix ne sont jamais écrits ici. |
| `data/prix.json` | Les prix, avec la date de relevé et l'enseigne pour chaque ligne. |
| `build.py` | Génère les pages HTML, `sitemap.xml`, `robots.txt`, `CNAME`, `404.html`. |
| `assets/style.css` | La feuille de style commune. |
| `DEPLOY.md` | Ce document. |

---

## 1. Rafraîchir les prix (le travail récurrent)

### a. Relire les fiches revendeurs
Ouvrir `data/prix.json`. Chaque entrée a cette forme :

```json
{"modele": "Crown CT10128 — 600 W, mandrin 13 mm", "categorie": "filaire",
 "prix": 355, "prix_barre": 405, "enseigne": "Bricoma", "releve": "22/12/2026"}
```

- `prix` : le prix effectivement affiché aujourd'hui, en dirhams, sans séparateur de milliers.
- `prix_barre` : facultatif, uniquement si la fiche affiche un prix barré. C'est le prix avant remise.
- `enseigne` : le nom du revendeur. Si le prix a été lu sur une page d'agrégateur, écrire `Electroplanet (via leprix.ma)`.
- `releve` : la date de lecture, au format `JJ/MM/AAAA`.

Règles non négociables :
1. **Aucun prix inventé ou estimé.** Si la fiche ne s'ouvre plus, on retire la ligne ou on la marque, on ne devine pas.
2. **Chaque ligne porte sa date.** Une ligne dont la date a plus de quelques jours doit être relue ou retirée.
3. **Un prix barré n'est repris que s'il est affiché.** Sinon on laisse le champ vide.

### b. Mettre à jour la date du relevé
En haut de `data/prix.json` :

```json
"releve": "23 décembre 2026",
"note": "Prix en dirhams (MAD) relevés le 23 décembre 2026 sur des pages publiques de revendeurs marocains. ..."
```

Puis, dans `build.py`, la ligne de fraîcheur au-dessus du tableau reprend `data["releve"]` automatiquement : rien à changer ailleurs.

Si le nombre de lignes change, mettre à jour les phrases qui le citent, dans `content.py` :
« Vingt modèles, leur prix en dirhams… », « Il couvre les modèles… ».

### c. Reconstruire et vérifier
```
python3 build.py
```
Le script affiche `OK 9 pages, N octets de HTML, prix au <date>`. Vérifier ensuite, à la main :

- `grep -o '<la date>' guides/prix-*.html | wc -l` doit donner le nombre de lignes du tableau + 1 (la ligne de fraîcheur).
- Ouvrir `guides/prix-*.html` dans un navigateur : le tableau doit avoir le bon nombre de lignes, et la ligne de fraîcheur doit afficher la bonne date.
- Vérifier qu'aucun lien interne ne casse :
  ```
  python3 - <<'PY'
  import re, glob, os
  links=set()
  for f in glob.glob('*.html')+glob.glob('guides/*.html'):
      links |= set(re.findall(r'href="(/[^"#]*)"', open(f, encoding='utf-8').read()))
  bad=[l for l in links if not l.endswith(('.xml','.txt')) and not os.path.exists(l.lstrip('/') or 'index.html')]
  print(len(links), 'liens,', len(bad), 'cassés', bad)
  PY
  ```

### d. Publier
```
git add -A
git commit -m "prix: relevé du JJ/MM/AAAA"
git push "https://x-access-token:$TOKEN@github.com/tmbtp-public/<repo>.git" main
```
Le jeton est dans `/tmp/ghtoken2` (workspace) et dans le vault sous « GitHub deploy token (cafe.tmbtpstudio.com) ». Il expire le 21 janvier 2027 : le noter, et le remplacer avant.

Attendre une à deux minutes, puis vérifier en ligne :
```
curl -s https://<sous-domaine>.tmbtpstudio.com/guides/prix-<niche>-maroc.html | grep -c "<la date>"
```
Le compte doit correspondre au nombre de lignes + 1.

### e. Ce qu'il faut faire quand une fiche revendeur change de forme
Les pages produit changent : refonte, nouveau format de prix, produit retiré.

- **Le produit n'existe plus** : retirer la ligne du fichier, et vérifier qu'aucun texte de `content.py` ne cite ce modèle nommément.
- **Le prix n'est plus lisible** (prix chargé en JavaScript, page vide) : essayer la fiche d'un autre revendeur pour le même modèle. Si aucun ne répond, retirer la ligne et noter la baisse de couverture dans le message de commit.
- **Le prix est affiché en plusieurs fois** (paiement échelonné) : ne retenir que le prix total comptant, jamais une mensualité.
- **Le prix est dans une autre devise** : ne pas convertir soi-même, retirer la ligne.
- **La fiche affiche « rupture »** : garder le prix mais le signaler, ou retirer la ligne. Ne jamais publier un prix de produit indisponible sans le dire.

---

## 2. Créer un nouveau site sur un sous-domaine

### a. Construire
```
python3 build.py
```

### b. Créer le dépôt et activer Pages
`tmbtp-public` est un compte utilisateur, pas une organisation : utiliser `POST /user/repos`
(l'endpoint `/orgs/.../repos` renvoie « Not Found »).
```
curl -X POST -H "Authorization: token $TOKEN" https://api.github.com/user/repos \
  -d '{"name":"<repo>","private":false}'
git init && git add -A && git commit -m "..." && git branch -M main
git push "https://x-access-token:$TOKEN@github.com/tmbtp-public/<repo>.git" main
curl -X POST -H "Authorization: token $TOKEN" https://api.github.com/repos/tmbtp-public/<repo>/pages \
  -d '{"source":{"branch":"main","path":"/"},"cname":"<sous-domaine>.tmbtpstudio.com"}'
```

### c. DNS chez Spaceship
Panneau : `https://www.spaceship.com/fr/application/advanced-dns-application/?userProductId=975b8a21-84b8-4d91-b524-bde694e24834`
(Gestionnaire de domaine → tmbtpstudio.com → DNS avancé).

Ajouter un enregistrement : type **CNAME**, hôte = le sous-domaine seul (ex. `outils`),
valeur `tmbtp-public.github.io`, TTL 30 min.
La liste est un tableau éditable ; « Ajouter un enregistrement » ouvre un menu (A, AAAA, MX, CNAME, SRV, TXT, CAA),
choisir CNAME crée une ligne vide, remplir hôte et valeur, puis « Ajouter ».

Vérifier : `getent hosts <sous-domaine>.tmbtpstudio.com` doit renvoyer `tmbtp-public.github.io`.

### d. Certificat HTTPS : le point qui fait perdre du temps
GitHub Pages n'émet pas toujours le certificat tout seul, même quand le DNS est bon.
Symptôme : `GET /repos/.../pages` renvoie `"https_certificate": null` pendant 20 minutes ou plus,
et `curl https://...` échoue (le serveur présente alors le certificat `*.github.io`).

**Recette qui a marché sur les cinq sites : supprimer et recréer le site Pages avec le domaine déjà en place.**
```
curl -X DELETE -H "Authorization: token $TOKEN" https://api.github.com/repos/tmbtp-public/<repo>/pages
sleep 4
curl -X POST -H "Authorization: token $TOKEN" https://api.github.com/repos/tmbtp-public/<repo>/pages \
  -d '{"source":{"branch":"main","path":"/"},"cname":"<sous-domaine>.tmbtpstudio.com"}'
```
Compter une à trois tentatives, et jusqu'à 20 minutes. Surveiller :
```
curl -s -H "Authorization: token $TOKEN" https://api.github.com/repos/tmbtp-public/<repo>/pages \
  | jq -c '{status, cert: .https_certificate.state}'
curl -s -o /dev/null -w "%{http_code}\n" https://<sous-domaine>.tmbtpstudio.com/
```
`cert: "approved"` puis `https: 200` signifie que c'est prêt. Un 404 juste après la recréation est normal : le build tourne.

### e. Forcer HTTPS et vérifier
```
curl -X PUT -H "Authorization: token $TOKEN" https://api.github.com/repos/tmbtp-public/<repo>/pages \
  -d '{"https_enforced":true}'
```
Vérifier que `http://` renvoie un 301 vers `https://`, et que les 9 pages, `sitemap.xml` et `robots.txt` répondent 200 en https.

---

## 3. Contrôles avant de dire qu'un site est prêt

- [ ] Les 9 pages + `sitemap.xml` + `robots.txt` répondent 200 en https.
- [ ] `http://` redirige en 301 vers `https://`.
- [ ] Chaque page de prix porte la ligne de fraîcheur et une date par ligne.
- [ ] Le pied de page dit la vérité sur les commissions (aujourd'hui : aucune).
- [ ] Les pages légales existent : À propos, Contact, Confidentialité et cookies.
- [ ] Aucun lien interne cassé.
- [ ] Aucun prix inventé : chaque montant correspond à une fiche vue.
- [ ] Capture d'écran de l'accueil en https envoyée au parent avec l'URL.
- [ ] **Ne pas soumettre à AdSense.** C'est le parent qui décide.
