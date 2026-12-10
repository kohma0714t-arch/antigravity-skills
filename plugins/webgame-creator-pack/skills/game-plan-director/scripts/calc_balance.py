#!/usr/bin/env python3
"""
calc_balance.py - 24年目ゲームプランナー式 数値バランス＆成長曲線自動計算スクリプト
Based on eremes81 game-design-ai-practice & claude-gamedev-kit
"""

import sys
import json
import math
import argparse

def calculate_exp_curve(max_level=30, base_exp=100, growth_factor=1.5):
    """
    レベルアップに必要な経験値曲線を計算
    Level N required exp = base_exp * (N - 1) ** growth_factor
    """
    levels = []
    total_exp = 0
    for lvl in range(1, max_level + 1):
        if lvl == 1:
            req_exp = 0
        else:
            req_exp = int(round(base_exp * math.pow(lvl - 1, growth_factor)))
        total_exp += req_exp
        levels.append({
            "level": lvl,
            "required_exp": req_exp,
            "total_exp": total_exp
        })
    return levels

def calculate_combat_stats(max_level=30, base_hp=100, hp_growth=1.15, base_atk=15, atk_growth=1.12, base_def=5, def_growth=1.10):
    """
    レベルに応じたステータス推移を計算
    """
    stats = []
    for lvl in range(1, max_level + 1):
        hp = int(round(base_hp * math.pow(hp_growth, lvl - 1)))
        atk = int(round(base_atk * math.pow(atk_growth, lvl - 1)))
        defense = int(round(base_def * math.pow(def_growth, lvl - 1)))
        stats.append({
            "level": lvl,
            "hp": hp,
            "atk": atk,
            "def": defense
        })
    return stats

def simulate_battle(player_stat, enemy_stat):
    """
    プレイヤーと敵の簡易戦闘シミュレーション (ターン数と勝敗)
    ダメージ計算式: max(1, ATK - DEF * 0.5)
    """
    p_hp = player_stat["hp"]
    e_hp = enemy_stat["hp"]
    p_dmg = max(1, int(round(player_stat["atk"] - enemy_stat["def"] * 0.5)))
    e_dmg = max(1, int(round(enemy_stat["atk"] - player_stat["def"] * 0.5)))

    turns = 0
    max_turns = 100
    while p_hp > 0 and e_hp > 0 and turns < max_turns:
        turns += 1
        # Player attacks enemy
        e_hp -= p_dmg
        if e_hp <= 0:
            break
        # Enemy attacks player
        p_hp -= e_dmg
        if p_hp <= 0:
            break

    win = e_hp <= 0 and p_hp > 0
    ttk_player = math.ceil(enemy_stat["hp"] / p_dmg)
    ttk_enemy = math.ceil(player_stat["hp"] / e_dmg)

    return {
        "turns": turns,
        "player_won": win,
        "player_remaining_hp": max(0, p_hp),
        "player_damage_per_turn": p_dmg,
        "enemy_damage_per_turn": e_dmg,
        "ttk_enemy": ttk_player,  # 敵を倒すのにかかるターン
        "ttk_player": ttk_enemy   # プレイヤーが倒されるまでのターン
    }

def generate_markdown_report(exp_data, stat_data, battle_sim=None):
    lines = []
    lines.append("# ゲーム数値バランス設計レポート\n")
    lines.append("## 1. 成長・経験値曲線\n")
    lines.append("| レベル | 必要EXP | 累計EXP | HP | ATK | DEF |")
    lines.append("| :--- | :--- | :--- | :--- | :--- | :--- |")
    for e, s in zip(exp_data, stat_data):
        lines.append(f"| Lv.{e['level']:02d} | {e['required_exp']:,} | {e['total_exp']:,} | {s['hp']:,} | {s['atk']:,} | {s['def']:,} |")
    
    if battle_sim:
        lines.append("\n## 2. 戦闘テストシミュレーション (同格Lvでの対決)\n")
        lines.append(f"- 結果: {'勝利' if battle_sim['player_won'] else '敗北'}")
        lines.append(f"- 所要ターン数: {battle_sim['turns']} ターン (目標TTK: 3〜5ターン)")
        lines.append(f"- プレイヤー残存HP: {battle_sim['player_remaining_hp']}")
        lines.append(f"- 1撃の与ダメージ: {battle_sim['player_damage_per_turn']} / 被ダメージ: {battle_sim['enemy_damage_per_turn']}")
    
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description="ゲームバランス計算＆シミュレーター")
    parser.add_argument("--max-level", type=int, default=20, help="最大計算レベル")
    parser.add_argument("--base-exp", type=int, default=100, help="初期レベルアップ必要経験値")
    parser.add_argument("--exp-factor", type=float, default=1.6, help="経験値増加指数")
    parser.add_argument("--base-hp", type=int, default=120, help="初期HP")
    parser.add_argument("--base-atk", type=int, default=18, help="初期攻撃力")
    parser.add_argument("--base-def", type=int, default=6, help="初期防御力")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="出力形式")
    parser.add_argument("--out", type=str, default="", help="出力ファイルパス")

    args = parser.parse_args()

    exp_data = calculate_exp_curve(args.max_level, args.base_exp, args.exp_factor)
    stat_data = calculate_combat_stats(args.max_level, args.base_hp, 1.12, args.base_atk, 1.10, args.base_def, 1.08)

    # 簡易敵ステータス（同Lvプレイヤーの80%程度の敵）
    test_enemy = {
        "hp": int(round(stat_data[4]["hp"] * 0.75)),
        "atk": int(round(stat_data[4]["atk"] * 0.70)),
        "def": int(round(stat_data[4]["def"] * 0.60)),
    }
    battle_sim = simulate_battle(stat_data[4], test_enemy)

    if args.format == "json":
        result = {
            "exp_curve": exp_data,
            "stat_curve": stat_data,
            "sample_battle": battle_sim
        }
        output = json.dumps(result, indent=2, ensure_ascii=False)
    else:
        output = generate_markdown_report(exp_data, stat_data, battle_sim)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Report saved to {args.out}")
    else:
        print(output)

if __name__ == "__main__":
    main()

