import genlayer as gl

@gl.contract
class IntelligentMiniGame:
    def init(self):
        pass

    @gl.public
    def play_game(self, user_input: str) -> str:
        # GenLayer AI motorunu kullanarak akıllı ve dinamik sonuçlar üretir
        prompt = f"The user is playing a strategy mini-game and chose: {user_input}. Based on GenLayer's decentralized AI logic, determine if they win or lose with a creative explanation."
        result = gl.nondet.call(lambda: gl.ai.complete(prompt))
        return result
