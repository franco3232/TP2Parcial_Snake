import os

SCORES_FILE = "assets/puntajes.txt"

# guarda puntaje
def save_score(nickname: str, score: int):
    """guarda o actualiza el puntaje del jugador enel archivo
   
    """
    scores = {}

    # leer puntajes si existen
    if os.path.exists(SCORES_FILE):
        try:
            with open(SCORES_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    if ":" in line:
                        name, pts = line.strip().split(":")
                        try:
                            scores[name] = int(pts)
                        except ValueError:
                            pass
        except Exception:
            # si rompe no hacemos nada, dejamos scores vacio y seguimos
            pass

    # actualizar con el nuevo puntaje (guardamos el mejor)
    if nickname in scores:
        scores[nickname] = max(scores[nickname], score)
    else:
        scores[nickname] = score

    # escribir ordenado de mayor a menor
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    try:
        os.makedirs(os.path.dirname(SCORES_FILE), exist_ok=True)
        with open(SCORES_FILE, "w", encoding="utf-8") as f:
            for name, pts in sorted_scores:
                f.write(f"{name}:{pts}\n")
    except Exception:
        # si se erra al escribir, no crashea, solo ignora
        pass

def load_scores():
    """devuelve lista de tuplas (nick, puntos) ordenada de mayor a menor
    si no hay archivo devuelve lista vacia
    """
    scores = []
    if os.path.exists(SCORES_FILE):
        try:
            with open(SCORES_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    if ":" in line:
                        name, pts = line.strip().split(":")
                        try:
                            scores.append((name, int(pts)))
                        except ValueError:
                            pass
        except Exception:
            pass

    return sorted(scores, key=lambda x: x[1], reverse=True)