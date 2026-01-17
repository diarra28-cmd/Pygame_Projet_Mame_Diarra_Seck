import pygame
import random
import math

# Initialisation
pygame.init()

# Dimensions
largeur = 900
hauteur = 700
ecran = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption("🌟 Chasse aux Étoiles Cosmique 🌟")

# Couleurs
BLEU_NUIT = (15, 15, 45)
BLEU_JOUEUR = (100, 200, 255)
JAUNE_ETOILE = (255, 220, 0)
ROUGE_METEORE = (255, 50, 50)
VERT_BONUS = (50, 255, 150)
VIOLET_SUPER = (200, 50, 255)
BLANC = (255, 255, 255)

# Polices
police_score = pygame.font.Font(None, 40)
police_titre = pygame.font.Font(None, 80)
police_texte = pygame.font.Font(None, 36)

# Classes
class Joueur:
    def __init__(self):
        self.x = largeur // 2
        self.y = hauteur - 120
        self.taille = 50
        self.vitesse = 8
        self.invincible = 0
        self.vitesse_boost = 0
        
    def deplacer(self, touches):
        vitesse = self.vitesse * 1.5 if self.vitesse_boost > 0 else self.vitesse
        if touches[pygame.K_LEFT] and self.x > 0:
            self.x -= vitesse
        if touches[pygame.K_RIGHT] and self.x < largeur - self.taille:
            self.x += vitesse
        if touches[pygame.K_UP] and self.y > 0:
            self.y -= vitesse
        if touches[pygame.K_DOWN] and self.y < hauteur - self.taille:
            self.y += vitesse
    
    def dessiner(self, ecran, frame):
        # Effet invincibilité
        if self.invincible > 0:
            if frame % 10 < 5:
                couleur = (255, 255, 100)
            else:
                couleur = BLEU_JOUEUR
        else:
            couleur = BLEU_JOUEUR
            
        # Corps du joueur
        pygame.draw.rect(ecran, couleur, (self.x, self.y, self.taille, self.taille), border_radius=12)
        pygame.draw.rect(ecran, (50, 150, 255), (self.x, self.y, self.taille, self.taille), 4, border_radius=12)
        
        # Visage
        pygame.draw.circle(ecran, BLANC, (self.x + 15, self.y + 18), 7)
        pygame.draw.circle(ecran, BLANC, (self.x + 35, self.y + 18), 7)
        pygame.draw.circle(ecran, (0, 0, 0), (self.x + 15, self.y + 18), 3)
        pygame.draw.circle(ecran, (0, 0, 0), (self.x + 35, self.y + 18), 3)
        pygame.draw.arc(ecran, BLANC, (self.x + 12, self.y + 25, 26, 18), 3.14, 0, 3)
        
        # Indicateur de boost
        if self.vitesse_boost > 0:
            for i in range(3):
                x_trail = self.x + 25 + random.randint(-5, 5)
                y_trail = self.y + self.taille + i * 8
                pygame.draw.circle(ecran, (100, 200, 255), (x_trail, y_trail), 4)

class Etoile:
    def __init__(self):
        self.x = random.randint(60, largeur - 60)
        self.y = random.randint(60, hauteur - 200)
        self.taille = 35
        self.pulse = 0
        self.valeur = 1
        
    def dessiner(self, ecran, frame):
        self.pulse = math.sin(frame * 0.1) * 8
        taille_actuelle = self.taille + self.pulse
        
        # Halo
        for r in range(int(taille_actuelle) + 25, int(taille_actuelle), -6):
            pygame.draw.circle(ecran, (255, 255, 150), (self.x, self.y), r, 2)
        
        # Étoile
        pygame.draw.circle(ecran, JAUNE_ETOILE, (self.x, self.y), int(taille_actuelle))
        pygame.draw.circle(ecran, (255, 255, 100), (self.x, self.y), int(taille_actuelle), 4)

class SuperEtoile(Etoile):
    def __init__(self):
        super().__init__()
        self.taille = 45
        self.valeur = 5
        
    def dessiner(self, ecran, frame):
        self.pulse = math.sin(frame * 0.15) * 10
        taille_actuelle = self.taille + self.pulse
        
        # Halo arc-en-ciel
        couleurs = [(255, 0, 0), (255, 165, 0), (255, 255, 0), (0, 255, 0), (0, 100, 255), (128, 0, 255)]
        for i, r in enumerate(range(int(taille_actuelle) + 40, int(taille_actuelle), -8)):
            pygame.draw.circle(ecran, couleurs[i % len(couleurs)], (self.x, self.y), r, 3)
        
        # Super étoile
        pygame.draw.circle(ecran, VIOLET_SUPER, (self.x, self.y), int(taille_actuelle))
        pygame.draw.circle(ecran, (255, 100, 255), (self.x, self.y), int(taille_actuelle), 5)

class Meteore:
    def __init__(self):
        self.x = random.randint(0, largeur)
        self.y = -50
        self.taille = 40
        self.vitesse = random.randint(4, 8)
        self.rotation = 0
        
    def bouger(self):
        self.y += self.vitesse
        self.rotation += 0.1
        
    def dessiner(self, ecran):
        # Traînée
        for i in range(5):
            y_trail = self.y - i * 15
            taille_trail = self.taille - i * 5
            if taille_trail > 0:
                pygame.draw.circle(ecran, (255, 100, 50), (self.x, y_trail), taille_trail, 2)
        
        # Météore
        pygame.draw.circle(ecran, ROUGE_METEORE, (self.x, self.y), self.taille)
        pygame.draw.circle(ecran, (200, 30, 30), (self.x, self.y), self.taille - 8)
        pygame.draw.circle(ecran, (255, 150, 100), (self.x - 8, self.y - 8), 8)

class Bonus:
    def __init__(self, type_bonus):
        self.x = random.randint(60, largeur - 60)
        self.y = random.randint(60, hauteur - 200)
        self.taille = 30
        self.type = type_bonus  # 'bouclier' ou 'vitesse'
        self.duree_vie = 300
        
    def dessiner(self, ecran, frame):
        if self.type == 'bouclier':
            couleur = (100, 255, 200)
            # Dessin bouclier
            pygame.draw.circle(ecran, couleur, (self.x, self.y), self.taille, 5)
            pygame.draw.circle(ecran, couleur, (self.x, self.y), self.taille - 10, 3)
        else:  # vitesse
            couleur = (255, 200, 50)
            # Dessin éclair
            points = [
                (self.x, self.y - self.taille),
                (self.x + 10, self.y),
                (self.x - 5, self.y + 5),
                (self.x + 5, self.y + self.taille)
            ]
            pygame.draw.polygon(ecran, couleur, points)

# Fonction pour vérifier collision
def collision(obj1_x, obj1_y, obj1_taille, obj2_x, obj2_y, obj2_taille):
    distance = math.sqrt((obj1_x - obj2_x)**2 + (obj1_y - obj2_y)**2)
    return distance < (obj1_taille + obj2_taille) / 2

# Écran de démarrage
def ecran_demarrage():
    en_attente = True
    while en_attente:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                return True
        
        ecran.fill(BLEU_NUIT)
        
        # Étoiles de fond
        for i in range(100):
            x = random.randint(0, largeur)
            y = random.randint(0, hauteur)
            pygame.draw.circle(ecran, (200, 200, 200), (x, y), 1)
        
        titre = police_titre.render("CHASSE AUX ÉTOILES", True, JAUNE_ETOILE)
        ecran.blit(titre, (largeur//2 - titre.get_width()//2, 100))
        
        instructions = [
            "🌟 Attrapez les étoiles jaunes (+1 point)",
            "⭐ Étoiles violettes = +5 points !",
            "☄️ Évitez les météores rouges (-5 points)",
            "🛡️ Bonus bouclier = invincibilité 5 sec",
            "⚡ Bonus éclair = vitesse boost 5 sec",
            "",
            "Appuyez sur une touche pour commencer"
        ]
        
        y_pos = 250
        for instruction in instructions:
            texte = police_texte.render(instruction, True, BLANC)
            ecran.blit(texte, (largeur//2 - texte.get_width()//2, y_pos))
            y_pos += 50
        
        pygame.display.flip()

# Écran de fin
def ecran_fin(score_final):
    en_attente = True
    while en_attente:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                return True
        
        ecran.fill(BLEU_NUIT)
        
        titre = police_titre.render("GAME OVER", True, ROUGE_METEORE)
        ecran.blit(titre, (largeur//2 - titre.get_width()//2, 200))
        
        score_texte = police_titre.render(f"Score: {score_final}", True, JAUNE_ETOILE)
        ecran.blit(score_texte, (largeur//2 - score_texte.get_width()//2, 300))
        
        rejouer = police_texte.render("Appuyez sur une touche pour rejouer", True, BLANC)
        ecran.blit(rejouer, (largeur//2 - rejouer.get_width()//2, 450))
        
        pygame.display.flip()

# Boucle principale
def jeu_principal():
    joueur = Joueur()
    etoiles = [Etoile()]
    meteores = []
    bonus_liste = []
    
    score = 0
    vies = 3
    frame = 0
    niveau = 1
    compteur_spawn = 0
    
    horloge = pygame.time.Clock()
    jeu_actif = True
    
    while jeu_actif:
        frame += 1
        compteur_spawn += 1
        
        # Événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        
        # Déplacements
        touches = pygame.key.get_pressed()
        joueur.deplacer(touches)
        
        # Décrémenter timers
        if joueur.invincible > 0:
            joueur.invincible -= 1
        if joueur.vitesse_boost > 0:
            joueur.vitesse_boost -= 1
        
        # Spawn objets
        if compteur_spawn > 90:
            compteur_spawn = 0
            if random.random() < 0.7:
                meteores.append(Meteore())
            if random.random() < 0.15 and len(bonus_liste) < 2:
                bonus_liste.append(Bonus(random.choice(['bouclier', 'vitesse'])))
            if random.random() < 0.1 and score > 10:
                etoiles.append(SuperEtoile())
        
        # Bouger météores
        for meteore in meteores[:]:
            meteore.bouger()
            if meteore.y > hauteur + 50:
                meteores.remove(meteore)
            elif collision(joueur.x + 25, joueur.y + 25, joueur.taille, meteore.x, meteore.y, meteore.taille):
                if joueur.invincible == 0:
                    vies -= 1
                    score = max(0, score - 5)
                    joueur.invincible = 60
                meteores.remove(meteore)
        
        # Vérifier collisions étoiles
        for etoile in etoiles[:]:
            if collision(joueur.x + 25, joueur.y + 25, joueur.taille, etoile.x, etoile.y, etoile.taille):
                score += etoile.valeur
                etoiles.remove(etoile)
                etoiles.append(Etoile() if random.random() > 0.2 else SuperEtoile())
        
        # Vérifier collisions bonus
        for bonus in bonus_liste[:]:
            bonus.duree_vie -= 1
            if bonus.duree_vie <= 0:
                bonus_liste.remove(bonus)
            elif collision(joueur.x + 25, joueur.y + 25, joueur.taille, bonus.x, bonus.y, bonus.taille):
                if bonus.type == 'bouclier':
                    joueur.invincible = 300
                else:
                    joueur.vitesse_boost = 300
                bonus_liste.remove(bonus)
        
        # Game Over
        if vies <= 0:
            return score
        
        # Dessin
        ecran.fill(BLEU_NUIT)
        
        # Étoiles de fond
        for i in range(80):
            x = (i * 137 + frame) % largeur
            y = (i * 197) % hauteur
            taille = 1 + (i % 3)
            pygame.draw.circle(ecran, (150, 150, 200), (x, y), taille)
        
        # Dessiner tout
        for etoile in etoiles:
            etoile.dessiner(ecran, frame)
        for meteore in meteores:
            meteore.dessiner(ecran)
        for bonus in bonus_liste:
            bonus.dessiner(ecran, frame)
        joueur.dessiner(ecran, frame)
        
        # Interface
        texte_score = police_score.render(f"⭐ Score: {score}", True, JAUNE_ETOILE)
        ecran.blit(texte_score, (20, 20))
        
        texte_vies = police_score.render(f"❤️ Vies: {vies}", True, ROUGE_METEORE)
        ecran.blit(texte_vies, (20, 65))
        
        if joueur.invincible > 0:
            shield_text = police_texte.render("🛡️ BOUCLIER ACTIF", True, VERT_BONUS)
            ecran.blit(shield_text, (largeur - 280, 20))
        
        if joueur.vitesse_boost > 0:
            speed_text = police_texte.render("⚡ VITESSE BOOST", True, (255, 200, 50))
            ecran.blit(speed_text, (largeur - 280, 60))
        
        pygame.display.flip()
        horloge.tick(60)
    
    return score

# Boucle du jeu
continuer = True
while continuer:
    if not ecran_demarrage():
        break
    score_final = jeu_principal()
    if score_final is False:
        break
    if not ecran_fin(score_final):
        break

pygame.quit()