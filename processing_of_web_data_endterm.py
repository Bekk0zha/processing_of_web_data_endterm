import requests
from bs4 import BeautifulSoup
import networkx as nx
import matplotlib.pyplot as plt
from urllib.parse import urljoin
import time

BASE_URL = "https://en.wikipedia.org"
start_article = "/wiki/Kazakhstan"
max_depth = 2  # два уровня
max_links_per_page = 10  

visited = set()
G = nx.DiGraph()

def crawl(article, depth):
    if depth > max_depth or article in visited:
        return
    visited.add(article)

    url = urljoin(BASE_URL, article)
    try:
        resp = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
        soup = BeautifulSoup(resp.text, "html.parser")
        links = [a['href'] for a in soup.select('a[href^="/wiki/"]')
                 if not ':' in a['href'] and not '#' in a['href']]
        links = links[:max_links_per_page]
    except Exception as e:
        print("Ошибка при загрузке:", e)
        return

    source_title = article.replace("/wiki/", "").replace("_", " ")
    for link in links:
        target_title = link.replace("/wiki/", "").replace("_", " ")
        G.add_edge(source_title, target_title)
        # рекурсивно идём глубже
        if depth + 1 <= max_depth:
            crawl(link, depth + 1)

crawl(start_article, 0)


print(f"🔹 Собрано {len(G.nodes())} статей и {len(G.edges())} связей.")


degree_centrality = nx.degree_centrality(G)
top_nodes = sorted(degree_centrality.items(), key=lambda x: x[1], reverse=True)[:10]

print("\nТоп-10 статей по центральности:")
for n, c in top_nodes:
    print(f"{n}: {c:.3f}")


top_node_names = [n for n, _ in top_nodes]


plt.figure(figsize=(14, 10))
pos = nx.spring_layout(G, k=0.4, seed=42)
nx.draw(G, pos, with_labels=False, node_size=150, node_color="skyblue", arrows=False)
# Выделим топ-узлы
nx.draw_networkx_nodes(G, pos, nodelist=top_node_names, node_color='red', node_size=300)
nx.draw_networkx_labels(G, pos, {n: n[:12] for n in top_node_names}, font_size=8, font_color='black')

plt.title("Wikipedia Web Graph – Kazakhstan Topic (Top Central Nodes Highlighted)", fontsize=14)
plt.axis("off")
plt.show()

import matplotlib.pyplot as plt

degrees = [deg for _, deg in G.degree()]


plt.figure(figsize=(10, 6))
plt.hist(degrees, bins=20)
plt.title("Distribution of Node Degrees in the Web Graph")
plt.xlabel("Degree")
plt.ylabel("Number of Nodes")
plt.grid(True)
plt.show()



from networkx.algorithms.community import girvan_newman
import matplotlib.pyplot as plt


communities = next(girvan_newman(G))


communities = [list(c) for c in communities]

import networkx as nx
from networkx.algorithms.community import girvan_newman
import matplotlib.pyplot as plt


communities = next(girvan_newman(G))
communities = [list(c) for c in communities]


color_map = {}
for idx, com in enumerate(communities):
    for node in com:
        color_map[node] = idx

node_colors = [color_map[node] for node in G.nodes()]

plt.figure(figsize=(14, 10))
pos = nx.spring_layout(G, seed=42)
nx.draw(
    G, pos,
    node_color=node_colors,
    cmap=plt.cm.tab20,
    node_size=200,
    with_labels=False,
    arrows=False
)
plt.title("Community Structure of the Web Graph (Girvan–Newman)")
plt.axis("off")
plt.show()



top_node_names = [n for n, _ in top_nodes]

plt.figure(figsize=(14, 10))
pos = nx.spring_layout(G, k=0.4, seed=42)


nx.draw(
    G, pos,
    node_color="skyblue",
    node_size=180,
    with_labels=False,
    arrows=False
)

nx.draw_networkx_nodes(
    G, pos,
    nodelist=top_node_names,
    node_color="red",
    node_size=350
)


nx.draw_networkx_labels(
    G, pos,
    labels={n: n[:12] for n in top_node_names},
    font_size=9,
    font_color="black"
)

plt.title("Highlighted Key Nodes in the Web Graph (Top Centrality)")
plt.axis("off")
plt.show()


degrees = [d for n, d in G.degree()]  # total degree (in + out)

plt.figure(figsize=(10, 6))
counts, bins, _ = plt.hist(degrees, bins=30, edgecolor='black', alpha=0.7, color='steelblue')
plt.yscale('log')  # рекомендуется для power-law
plt.xscale('log')  # делает power-law прямой линией (опционально, но обычно используется)
plt.title('Figure 7: Degree Distribution Histogram (log-log scale)')
plt.xlabel('Degree')
plt.ylabel('Number of nodes')
plt.grid(True, which="both", ls="--", alpha=0.5)


for i in range(len(counts)):
    if counts[i] > 0:
        plt.text(bins[i], counts[i], str(int(counts[i])), ha='center', va='bottom')

plt.tight_layout()
plt.show()





top_node_names = [n for n, _ in top_10]

fig, axs = plt.subplots(1, 2, figsize=(20, 10))

# ------------------ Spring layout (left) ------------------
pos_spring = nx.spring_layout(G, k=0.35, iterations=50, seed=42)

nx.draw(G, pos_spring,
        ax=axs[0],
        node_color='lightgray',
        node_size=120,
        edge_color='gray',
        arrows=False,
        with_labels=False)

nx.draw_networkx_nodes(G, pos_spring,
                       ax=axs[0],
                       nodelist=top_node_names,
                       node_color='red',
                       node_size=400)

nx.draw_networkx_labels(G, pos_spring,
                        ax=axs[0],
                        labels={n: n.replace(" ", "\n") for n in top_node_names},
                        font_size=9,
                        font_color='black')

axs[0].set_title('Figure 9 (left): Force-directed (Spring) Layout\nwith top-10 central nodes highlighted in red',
                 fontsize=14)
axs[0].axis('off')

# ------------------ Circular layout (right) ------------------
pos_circ = nx.circular_layout(G)

nx.draw(G, pos_circ,
        ax=axs[1],
        node_color='lightgray',
        node_size=120,
        edge_color='gray',
        arrows=False,
        with_labels=False)

nx.draw_networkx_nodes(G, pos_circ,
                       ax=axs[1],
                       nodelist=top_node_names,
                       node_color='red',
                       node_size=400)

nx.draw_networkx_labels(G, pos_circ,
                        ax=axs[1],
                        labels={n: n.replace(" ", "\n") for n in top_node_names},
                        font_size=9,
                        font_color='black')

axs[1].set_title('Figure 9 (right): Circular Layout\nwith top-10 central nodes highlighted in red',
                 fontsize=14)
axs[1].axis('off')

plt.suptitle('Figure 9: Comparison of Visualization Layouts', fontsize=18, y=0.95)
plt.tight_layout()
plt.show()
