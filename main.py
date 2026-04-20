import json

class ReflectionAgent:
    def __init__(self, data_path):
        with open(data_path, 'r') as f:
            self.tree = json.load(f)
        self.nodes = {n['id']: n for n in self.tree['nodes']}
        self.state = {
            "axis1": {"internal": 0, "external": 0},
            "axis2": {"contribution": 0, "entitlement": 0},
            "axis3": {"self": 0, "altro": 0}
        }

    def get_dominant(self, axis):
        scores = self.state[axis]
        return max(scores, key=scores.get)

    def run(self):
        curr = self.nodes["START"]
        while True:
            # Handle text interpolation for summary
            display_text = curr['text'].replace("{axis1.dominant}", self.get_dominant("axis1"))\
                                     .replace("{axis2.dominant}", self.get_dominant("axis2"))\
                                     .replace("{axis3.dominant}", self.get_dominant("axis3"))
            
            print(f"\n[Tree]: {display_text}")
            if curr['type'] == "end": break

            if curr['type'] == "question":
                for i, opt in enumerate(curr['options']):
                    print(f"{i+1}. {opt['text']}")
                choice = int(input("Select: ")) - 1
                selected = curr['options'][choice]
                
                if 'signal' in selected:
                    ax, val = selected['signal'].split(':')
                    self.state[ax][val] += 1
                curr = self.nodes[selected['target']]
            
            elif curr['type'] == "decision":
                # Deterministic logic
                logic_target = "A1_R_INTERNAL" if self.state['axis1']['internal'] >= 1 else "A1_R_EXTERNAL"
                curr = self.nodes[logic_target]
            else:
                input("[Enter to continue]")
                curr = self.nodes[curr['next']]

if __name__ == "__main__":
    agent = ReflectionAgent('../tree/reflection-tree.json')
    agent.run()