class Game:
    def handle_input(self, input):
        match input:
            case "move_left": pass
            case "move_right": pass
            case "rotate_ccw": pass
            case "rotate_cw": pass
            case x: print("Unhandled input:", x)
        print(input)
    def render(self, screen):
        pass
