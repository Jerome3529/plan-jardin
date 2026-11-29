import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyArrow
from matplotlib.lines import Line2D

fig, ax = plt.subplots(figsize=(14, 11), dpi=110)
ax.set_aspect("equal")
ax.axis("off")

# Terrain ~ 16 m (facade) x 20 m = 320 m2
ax.add_patch(Polygon([(0, 20), (16, 20), (16, 0), (0.6, 0)], closed=True,
                     facecolor="#f7f5ef", edgecolor="#333333", lw=2.5))

# MAISON (3 corps) en partie haute
house_cols = [("#d9cbb2", "Séjour"), ("#cfc0a5", "Chambres"), ("#c4b498", "Buanderie / cellier")]
x0 = 1.6
for w, (c, lbl) in zip([4.6, 4.2, 3.6], house_cols):
    ax.add_patch(Rectangle((x0, 15.4), w, 4.2, facecolor=c, edgecolor="#5b4a32", lw=1.6, hatch="//"))
    ax.text(x0 + w / 2, 17.5, lbl, ha="center", va="center", fontsize=10, color="#3d3325", weight="bold")
    x0 += w
ax.text(8, 20.45, "MAISON (~ 72 m² au sol, 3 corps)", ha="center", fontsize=12, weight="bold", color="#3d3325")

# Terrasse devant séjour
ax.add_patch(Rectangle((1.8, 12.6), 5.4, 2.6, facecolor="#c98d5a", edgecolor="#7a4a22", lw=1.4))
ax.text(4.5, 13.9, "TERRASSE\n~ 18 m² + voile d'ombrage", ha="center", va="center", fontsize=9, weight="bold", color="#4a2a10")

# Bande de service le long de la maison (est)
ax.add_patch(Rectangle((10.6, 13.0), 4.4, 2.2, facecolor="#e4ddd0", edgecolor="#8a8272", lw=1.2))
ax.text(12.8, 14.6, "Service : citerne, compost,\nétendoir à linge", ha="center", va="center", fontsize=8, color="#55503f")

# Chemin principal en L
ax.add_patch(Rectangle((7.5, 1.6), 1.2, 12.8, facecolor="#d8c9a3", edgecolor="#9a8a63", lw=1.1))
ax.add_patch(Rectangle((1.8, 1.6), 6.9, 1.2, facecolor="#d8c9a3", edgecolor="#9a8a63", lw=1.1))
ax.text(8.1, 7.4, "chemin\n1,20 m", ha="center", va="center", fontsize=8, color="#6b5c38", rotation=90)

# Pelouse centrale
ax.add_patch(Rectangle((0.9, 3.6), 6.4, 8.6, facecolor="#a8cf8e", edgecolor="#6fa052", lw=1.3))
ax.text(4.1, 8.6, "PELOUSE ~ 60 m²\njeux · ballon · détente", ha="center", va="center", fontsize=10, weight="bold", color="#2f5c1f")

# Coin enfants (sud de la pelouse)
ax.add_patch(Circle((2.4, 4.9), 0.55, facecolor="#f2b134", edgecolor="#a97b0d", lw=1.2))
ax.text(2.4, 4.9, "B", ha="center", va="center", fontsize=9, weight="bold")
ax.plot([3.4, 3.4], [4.2, 5.6], color="#a97b0d", lw=3)
ax.plot([3.0, 3.8], [4.2, 4.2], color="#a97b0d", lw=2)
ax.plot([3.0, 3.8], [5.6, 5.6], color="#a97b0d", lw=2)
ax.text(4.6, 4.6, "Balançoire\n+ bac à sable", fontsize=8, color="#7a5a0a")

# Potager côté est
for i in range(3):
    ax.add_patch(Rectangle((11.4, 9.2 + i * 1.35), 3.0, 1.0, facecolor="#7ba05b", edgecolor="#4c6b33", lw=1.2, hatch="'"))
ax.text(12.9, 12.6, "POTAGER 8-10 m²\n3 planches surélevées + serre", ha="center", fontsize=8.5, color="#3a5222", weight="bold")

# Arbre fruitier palissé sur limite est
ax.add_patch(Circle((15.3, 7.2), 0.8, facecolor="#5e8c46", edgecolor="#375a26", lw=1.3, alpha=0.9))
ax.text(15.3, 7.2, "fruitier\npalissé", ha="center", va="center", fontsize=7, color="white", weight="bold")

# Haies de limite
for (x, y, w, h) in [(0.05, 0.6, 0.35, 19.0), (15.6, 0.6, 0.35, 19.0), (0.6, 19.65, 15.0, 0.35)]:
    ax.add_patch(Rectangle((x, y), w, h, facecolor="#4c7a3a", edgecolor="none"))

# Dépendance + parking (bas)
ax.add_patch(Rectangle((1.0, 0.7), 4.2, 2.6, facecolor="#d9cbb2", edgecolor="#5b4a32", lw=1.6, hatch="//"))
ax.text(3.1, 2.0, "DÉPENDANCE\natelier / vélos", ha="center", va="center", fontsize=8.5, weight="bold", color="#3d3325")
ax.add_patch(Rectangle((5.6, 0.7), 8.4, 2.6, facecolor="#cfcac0", edgecolor="#8a8272", lw=1.3))
ax.text(9.8, 2.0, "PARKING ~ 25 m² (gravier stabilisé)", ha="center", va="center", fontsize=8.5, color="#55503f")

# Accès
ax.add_patch(FancyArrow(8.4, -0.9, 0, 0.7, width=0.12, head_width=0.5, head_length=0.4, color="#b33a2b"))
ax.text(8.4, -1.5, "ACCÈS / PORTAIL", ha="center", fontsize=10, weight="bold", color="#b33a2b")

# Arbre existant conservé
ax.add_patch(Circle((13.6, 5.2), 0.9, facecolor="#3f6b2e", edgecolor="#2a4a1d", lw=1.3))
ax.text(13.6, 5.2, "arbre\nexistant", ha="center", va="center", fontsize=7, color="white")

# Nord (orientation à confirmer)
ax.add_patch(FancyArrow(17.4, 18.6, 0, 1.6, width=0.06, head_width=0.4, head_length=0.5, color="#333333"))
ax.text(17.4, 20.7, "N", ha="center", fontsize=12, weight="bold")
ax.text(17.4, 17.9, "orientation\nà confirmer", ha="center", fontsize=6.5, color="#555555")

# Echelle graphique
ax.plot([0.6, 5.6], [-2.4, -2.4], color="#333333", lw=3)
for xx in (0.6, 3.1, 5.6):
    ax.plot([xx, xx], [-2.6, -2.2], color="#333333", lw=2)
ax.text(3.1, -3.0, "0        2,5        5 m", ha="center", fontsize=8)
ax.text(12.0, -2.6, "Terrain ≈ 320 m² (16 × 20 m)", ha="center", fontsize=9, style="italic", color="#444444")

ax.set_title("Plan d'aménagement — jardin familial ~ 320 m²", fontsize=15, weight="bold", pad=18)

plt.tight_layout()
plt.savefig("/workspace/plan-amenagement-320m2.png", bbox_inches="tight", facecolor="white")
print("OK")
