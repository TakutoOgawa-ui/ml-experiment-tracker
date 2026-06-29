import argparse
import json
from tracker import save_experiment, load_all_experiments, delete_experiment

def cmd_log(args):
    params = json.loads(args.params) if args.params else {}
    metrics = json.loads(args.metrics)
    save_experiment(
        name=args.name,
        model=args.model,
        params=params,
        metrics=metrics,
        note=args.note or ""
    )

def cmd_list(args):
    experiments = load_all_experiments()
    if not experiments:
        print("実験がまだありません")
        return
    
    print(f"\n{'ID':<10} {'名前':<25} {'モデル':<20} {'メトリクス'}")
    print("-" * 80)
    for exp in experiments:
        metrics_str = ", ".join(f"{k}={v:.3f}" for k, v in exp["metrics"].items())
        print(f"{exp['id']:<10} {exp['name']:<25} {exp['model']:<20} {metrics_str}")
    print(f"\n合計: {len(experiments)}件\n")

def cmd_show(args):
    experiments = load_all_experiments()
    for exp in experiments:
        if exp["id"] == args.id:
            print(json.dumps(exp, ensure_ascii=False, indent=2))
            return
    print(f"❌ 見つからない: {args.id}")

def cmd_delete(args):
    delete_experiment(args.id)

def main():
    parser = argparse.ArgumentParser(description="ML実験トラッカー")
    subparsers = parser.add_subparsers()

    # log コマンド
    p_log = subparsers.add_parser("log", help="実験を記録")
    p_log.add_argument("--name", required=True, help="実験名")
    p_log.add_argument("--model", required=True, help="モデル名")
    p_log.add_argument("--params", help='パラメータ JSON例: \'{"lr": 0.01}\'')
    p_log.add_argument("--metrics", required=True, help='メトリクス JSON例: \'{"accuracy": 0.82}\'')
    p_log.add_argument("--note", help="メモ")
    p_log.set_defaults(func=cmd_log)

    # list コマンド
    p_list = subparsers.add_parser("list", help="実験一覧")
    p_list.set_defaults(func=cmd_list)

    # show コマンド
    p_show = subparsers.add_parser("show", help="実験の詳細")
    p_show.add_argument("id", help="実験ID")
    p_show.set_defaults(func=cmd_show)

    # delete コマンド
    p_delete = subparsers.add_parser("delete", help="実験を削除")
    p_delete.add_argument("id", help="実験ID")
    p_delete.set_defaults(func=cmd_delete)

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()