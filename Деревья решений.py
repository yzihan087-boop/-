import pandas as pd

applicant_data = [
    {"Ball": 53, "Final": 0},
    {"Ball": 59, "Final": 0},
    {"Ball": 66, "Final": 1},
    {"Ball": 72, "Final": 1},
    {"Ball": 50, "Final": 0},
    {"Ball": 69, "Final": 1},
    {"Ball": 76, "Final": 1},
    {"Ball": 62, "Final": 0}
]
df = pd.DataFrame(applicant_data)

def gini_measure(target):
    if target.empty:
        return 0.0
    prob_list = target.value_counts(normalize=True)
    return 1.0 - sum(p ** 2 for p in prob_list)

def split_dataset(data, feature, border_value):
    lower_part = data[data[feature] < border_value]
    upper_part = data[data[feature] >= border_value]
    return lower_part, upper_part

def find_best_division(data):
    best_gain = -1
    best_rule = None
    base_gini = gini_measure(data["Final"])
    features = data.columns.drop("Final")

    for col in features:
        unique_vals = sorted(data[col].unique())
        mid_borders = [(unique_vals[i] + unique_vals[i+1]) / 2 for i in range(len(unique_vals)-1)]

        for limit in mid_borders:
            left, right = split_dataset(data, col, limit)
            if len(left) == 0 or len(right) == 0:
                continue

            weighted_gini = (len(left) / len(data)) * gini_measure(left["Final"]) + \
                            (len(right) / len(data)) * gini_measure(right["Final"])
            info_gain = base_gini - weighted_gini

            if info_gain > best_gain:
                best_gain = info_gain
                best_rule = {
                    "col": col,
                    "border": limit,
                    "gain": info_gain
                }
    return best_rule

def build_decision_tree(data, depth=0, max_depth=3):
    current_gini = gini_measure(data["Final"])
    if current_gini == 0 or depth >= max_depth:
        return data["Final"].mode().iloc[0]

    division = find_best_division(data)
    if not division or division["gain"] <= 0:
        return data["Final"].mode().iloc[0]

    left_branch, right_branch = split_dataset(data, division["col"], division["border"])

    tree_node = {
        "feature": division["col"],
        "edge": division["border"],
        "info_gain": division["gain"],
        "yes": build_decision_tree(left_branch, depth + 1, max_depth),
        "no": build_decision_tree(right_branch, depth + 1, max_depth)
    }
    return tree_node

def print_decision_tree(node, indent=""):
    if not isinstance(node, dict):
        print(f"{indent}→ Итоговый результат: {node}")
        return

    print(f"{indent}[{node['feature']} < {node['edge']}] | Прирост: {node['info_gain']:.4f}")
    print(f"{indent}  Да:")
    print_decision_tree(node["yes"], indent + "    ")
    print(f"{indent}  Нет:")
    print_decision_tree(node["no"], indent + "    ")

if __name__ == "__main__":
    tree_model = build_decision_tree(df)
    print("Дерево решений CART (работа выполнена: Ян)")
    print_decision_tree(tree_model)