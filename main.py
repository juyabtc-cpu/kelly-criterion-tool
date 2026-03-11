class KellyCalculator:
    """
    凱利公式計算器：用於計算最優下注/投資比例，以最大化長期增長率。
    """
    
    @staticmethod
    def calculate_f_star(win_probability: float, odds: float) -> dict:
        """
        計算凱利比例 (f*)。
        
        :param win_probability (p): 獲勝的機率 (0 到 1 之間)
        :param odds (b): 賠率 (贏了能賺多少倍本金。例如：投100賺50，b=0.5)
        :return: 包含建議比例與風險提示的字典
        """
        p = win_probability
        q = 1 - p
        b = odds
        
        # 凱利公式核心計算
        if b <= 0:
            return {"error": "賠率必須大於 0"}
            
        f_star = (b * p - q) / b
        
        # 解釋建議
        suggestion = ""
        if f_star <= 0:
            suggestion = "期望值為負，不建議進行此投資（別賭！）。"
        elif f_star > 0.5:
            suggestion = "公式建議倉位極高，實務上建議使用『半凱利』以降低波動性。"
        else:
            suggestion = f"建議投入總資金的 {f_star:.2%}。"

        return {
            "optimal_fraction": max(0, f_star),
            "win_probability": p,
            "loss_probability": q,
            "odds": b,
            "suggestion": suggestion
        }

# 使用範例: 高勝率、低賠率 (圖中範例：80%勝率, 0.5倍賠率)
# result = KellyCalculator.calculate_f_star(0.8, 0.5)
# print(result)
