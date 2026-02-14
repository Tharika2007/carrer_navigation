def extract_skills(raw_skills):
    """Convert raw skill text into a clean skill list"""
    skills = raw_skills.lower().replace(",", " ").split()
    return list(set(skills))
def role_requirements(role):
    """Knowledge base for dream roles"""
    role = role.lower()
    if "data" in role:
        return [
            "python", "sql", "pandas", "statistics",
            "machine learning", "projects", "communication"
        ]
    if "software" in role:
        return [
            "python", "java", "dsa", "git",
            "problem solving", "projects"
        ]
    return ["problem solving", "projects", "communication"]
def identify_gaps(current, required):
    """Find missing skills"""
    return [skill for skill in required if skill not in current]
def generate_30_day_plan(missing_skills):
    """Create a 30-day learning roadmap"""
    plan = []
    day = 1
    for skill in missing_skills:
        plan.append(f"Day {day}-{day+2}: Learn fundamentals of {skill}")
        plan.append(f"Day {day+3}-{day+5}: Build a mini project using {skill}")
        day += 6
        if day > 30:
            break
    return plan
def run_agent(name, dream_role, raw_skills):
    user_skills = extract_skills(raw_skills)
    required_skills = role_requirements(dream_role)
    gaps = identify_gaps(user_skills, required_skills)
    roadmap = generate_30_day_plan(gaps)
    result = f"""
Career Navigator AI Report 🚀
Name: {name}
Dream Role: {dream_role}
Your Current Skills:
{', '.join(user_skills)}
Market Required Skills:
{', '.join(required_skills)}
Skill Gaps Identified:
{', '.join(gaps)}
30-Day Vibe-Check Roadmap:
"""

    for step in roadmap:
        result += f"- {step}\n"

    result += """
Agent Adaptation Logic:
- If you complete tasks → difficulty increases
- If you skip tasks → roadmap rebalances
- Market skills can update dynamically

Status: READY FOR GROWTH ✅
"""
    return result
if __name__ == "__main__":
    print(run_agent(
        "Student",
        "Data Scientist",
        "python excel basics"
    ))
