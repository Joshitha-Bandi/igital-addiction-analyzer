class RiskAnalyzer:
    @staticmethod
    def calculate_risk(screen_time_mins: int, sleep_hours: float, cgpa: float) -> dict:
        """
        Calculates the risk level based on:
        Screen Time (daily avg) > 420 mins (7 hours) -> Bad
        Sleep Hours < 6 -> Bad
        CGPA < 3.0 -> Bad
        """
        score = 0
        factors = []
        
        # Screen Time
        if screen_time_mins > 420:
            score += 3
            factors.append("High screen time (> 7 hours)")
        elif screen_time_mins > 240:
            score += 1
            factors.append("Moderate screen time")
            
        # Sleep
        if sleep_hours > 0 and sleep_hours < 6:
            score += 3
            factors.append("Insufficient sleep (< 6 hours)")
        elif sleep_hours > 0 and sleep_hours < 7:
            score += 1
            factors.append("Sub-optimal sleep (6-7 hours)")
            
        # CGPA
        if cgpa > 0 and cgpa < 3.0:
            score += 3
            factors.append("Low CGPA (< 3.0)")
        elif cgpa > 0 and cgpa < 3.5:
            score += 1
            
        if score >= 6:
            level = "High Risk"
            color = "#EF4444" # Red
        elif score >= 3:
            level = "Medium Risk"
            color = "#F59E0B" # Orange
        else:
            level = "Low Risk"
            color = "#10B981" # Green
            if not factors:
                factors.append("Healthy digital habits detected")
                
        # Productivity Score (100 - (score * 10))
        productivity = max(0, 100 - (score * 10))
        
        recommendations = []
        if screen_time_mins > 420:
            recommendations.append("Reduce screen time by taking frequent breaks.")
        if sleep_hours > 0 and sleep_hours < 6:
            recommendations.append("Aim for at least 7-8 hours of sleep per night.")
        if cgpa > 0 and cgpa < 3.0:
            recommendations.append("Improve study schedule and minimize digital distractions.")
            
        if not recommendations:
            recommendations.append("Keep up the good work! Maintain your current habits.")
            
        return {
            "level": level,
            "color": color,
            "score": score,
            "productivity": productivity,
            "factors": factors,
            "recommendations": recommendations
        }
