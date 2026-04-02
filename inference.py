from browsergym_env import BrowserGymEnv

def smart_agent(obs, history):
    # Goal based decision logic
    
    if not obs["opened"]:
        return "click('google')"
    
    if obs["opened"] and not obs["typed"]:
        return "type('search', 'AI')"
    
    if obs["typed"] and not obs["submitted"]:
        return "submit()"
    
    return "noop()"


def run_agent():
    env = BrowserGymEnv()
    obs = env.reset()
    history = []

    print("🚀 Running Smart Agent (No API)\n")

    for step in range(10):
        action = smart_agent(obs, history)

        obs, reward, done, _ = env.step(action)

        print(f"Step {step+1}")
        print("Action:", action)
        print("Reward:", reward)
        print("----------------------")

        history.append(action)

        if done:
            break

    print("\n🏆 FINAL STATE:", obs)


if __name__ == "__main__":
    run_agent()