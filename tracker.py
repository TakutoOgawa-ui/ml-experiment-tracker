"""
tracker.py の Docstring
コアロジックの作成（実験の保存・読み込み）
"""
import json
import uuid
from datetime import datetime
from pathlib import Path

EXPERIMENTS_DIR = Path("experiments")

def save_experiment(name, model, params, metrics, note=""):
    EXPERIMENTS_DIR.mkdir(exist_ok=True)
    
    exp = {
        "id": str(uuid.uuid4())[:8],
        "name": name,
        "model": model,
        "params": params,
        "metrics": metrics,
        "note": note,
        "timestamp": datetime.now().isoformat()
    }
    
    filepath = EXPERIMENTS_DIR / f"{exp['id']}.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(exp, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 保存完了: {exp['id']} ({name})")
    return exp

def load_all_experiments():
    if not EXPERIMENTS_DIR.exists():
        return []
    
    experiments = []
    for filepath in sorted(EXPERIMENTS_DIR.glob("*.json")):
        with open(filepath, "r", encoding="utf-8") as f:
            experiments.append(json.load(f))
    
    # 新しい順に並べる
    return sorted(experiments, key=lambda x: x["timestamp"], reverse=True)

def delete_experiment(exp_id):
    for filepath in EXPERIMENTS_DIR.glob("*.json"):
        with open(filepath) as f:
            exp = json.load(f)
        if exp["id"] == exp_id:
            filepath.unlink()
            print(f"🗑️ 削除: {exp_id}")
            return True
    print(f"❌ 見つからない: {exp_id}")
    return False