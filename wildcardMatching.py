import pygame
import sys
import time
import random
import math

screen_width, screen_height = 800, 600

PASTEL_BG = (162, 210, 223)  
BUTTON_COLOR = (188, 124, 124)
BUTTON_HIGHLIGHT_COLOR = (194, 114, 114)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
MATCH_COLOR = (50, 205, 50) 
MISMATCH_COLOR = (255, 0, 0)  
FONT_COLOR = (30, 30, 30)

text_input_active = False
pattern_input_active = False
text_input = ""
pattern_input = ""
selected_algorithms = []
is_running = False
result_text = ""
res = ""

input_box_text = pygame.Rect(115, 20, 600, 40)
input_box_pattern = pygame.Rect(162, 80, 600, 40)
button_backtracking = pygame.Rect(50, 380, 150, 50)
button_dp = pygame.Rect(220, 380, 200, 50)
button_iterative = pygame.Rect(435, 380, 150, 50)
button_nfa = pygame.Rect(600, 380, 150, 50)
start_button = pygame.Rect(650, 500, 100, 50)
quit_button = pygame.Rect(50, 500, 100, 50) 

icon_text = pygame.image.load("images/text_icon.png")  
icon_pattern = pygame.image.load("images/pattern_icon.png") 
icon_text = pygame.transform.scale(icon_text, (30, 30))
icon_pattern = pygame.transform.scale(icon_pattern, (30, 30))

pygame.mixer.init()
pygame.mixer.music.load("sounds/bg.mp3")  
match_sound = pygame.mixer.Sound("sounds/Match.mp3")  
no_match_sound = pygame.mixer.Sound("sounds/1_No Match.wav")  

pygame.mixer.music.play(-1)

class Graphics:
    def __init__(self, screen):
        self.screen = screen

    def render_text(self, text, x, y, font, color):
        text_surface = font.render(text, True, color)
        self.screen.blit(text_surface, (x, y))

    def play_result_sound(is_match):
        if is_match:
            match_sound.play()
        else:
            no_match_sound.play()
    
    def display_content(self, text_input, pattern_input, fonts, selected_algorithms):
        font, small_font, buttons_font, new_font, result_font = fonts
        pygame.draw.rect(self.screen, FONT_COLOR, input_box_text, 2, border_radius=10)
        pygame.draw.rect(self.screen, FONT_COLOR, input_box_pattern, 2, border_radius=10)
        self.screen.blit(icon_text, (75, 20)) 
        self.screen.blit(icon_pattern, (122, 80)) 
        self.render_text("Text", 25, 30, font, FONT_COLOR)
        self.render_text("Pattern", 25, 90, font, FONT_COLOR)
        self.render_text(text_input, input_box_text.x + 10, input_box_text.y + 5, font, BUTTON_COLOR)
        self.render_text(pattern_input, input_box_pattern.x + 10, input_box_pattern.y + 5, font, BUTTON_COLOR)

        pygame.draw.rect(self.screen, BUTTON_HIGHLIGHT_COLOR if "Backtracking" in selected_algorithms else BUTTON_COLOR, button_backtracking, border_radius=10)
        pygame.draw.rect(self.screen, BUTTON_HIGHLIGHT_COLOR if "Dynamic Programming" in selected_algorithms else BUTTON_COLOR, button_dp, border_radius=10)
        pygame.draw.rect(self.screen, BUTTON_HIGHLIGHT_COLOR if "Iterative" in selected_algorithms else BUTTON_COLOR, button_iterative, border_radius=10)
        pygame.draw.rect(self.screen, BUTTON_HIGHLIGHT_COLOR if "NFA" in selected_algorithms else BUTTON_COLOR, button_nfa, border_radius=10)
        self.render_text("Backtracking", button_backtracking.x + 20, button_backtracking.y + 12, buttons_font, WHITE)
        self.render_text("Dynamic Programming", button_dp.x + 6, button_dp.y + 12, buttons_font, WHITE)
        self.render_text("Iterative", button_iterative.x + 40, button_iterative.y + 12, buttons_font, WHITE)
        self.render_text("NFA", button_nfa.x + 55, button_nfa.y + 12, buttons_font, WHITE)
        
        pygame.draw.rect(self.screen, BUTTON_COLOR, start_button, border_radius=10)
        self.render_text("Start", start_button.x + 20, start_button.y + 10, font, WHITE)
        pygame.draw.rect(self.screen, BUTTON_COLOR, quit_button, border_radius=10)
        self.render_text("Quit", quit_button.x + 25, quit_button.y + 10, font, WHITE)
        
        self.draw_text_pattern_boxes(text_input, pattern_input, small_font, None, None, None)

    def display_fireworks(self, text_input, pattern_input, fonts, selected_algorithms):
        particles = []
        for _ in range(100):  
            x, y = screen_width // 2, screen_height // 2 
            angle = random.uniform(0, 2 * 3.14159)  
            speed = random.uniform(2, 7)  
            color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255)) 
            particles.append([x, y, angle, speed, color])

        for _ in range(60): 
            self.screen.fill(PASTEL_BG)  

            self.display_content(text_input, pattern_input, fonts, selected_algorithms)

            for particle in particles:
                particle[0] += particle[3] * math.cos(particle[2])  
                particle[1] += particle[3] * math.sin(particle[2]) 
                particle[3] *= 0.95  
                pygame.draw.circle(self.screen, particle[4], (int(particle[0]), int(particle[1])), 3) 

            overlay = pygame.Surface((screen_width, screen_height)) 
            overlay.set_alpha(50) 
            overlay.fill(PASTEL_BG) 
            self.screen.blit(overlay, (0, 0)) 

            pygame.display.flip()
            pygame.time.delay(20) 

    def display_crosses(self, text_input, pattern_input, fonts, selected_algorithms):
        crosses = []
        for _ in range(40): 
            x = random.randint(100, screen_width - 100)
            y = random.randint(-100, 0)  
            speed = random.uniform(2, 5)  
            crosses.append([x, y, speed])

        for _ in range(60):  
            self.screen.fill(PASTEL_BG)
            self.display_content(text_input, pattern_input, fonts, selected_algorithms)

            for cross in crosses:
                cross[1] += cross[2]  
                pygame.draw.line(self.screen, MISMATCH_COLOR, (cross[0] - 5, cross[1] - 5), (cross[0] + 5, cross[1] + 5), 3)
                pygame.draw.line(self.screen, MISMATCH_COLOR, (cross[0] + 5, cross[1] - 5), (cross[0] - 5, cross[1] + 5), 3)

            pygame.display.flip()
            pygame.time.delay(20)

    def draw_text_pattern_boxes(self, text, pattern, font, text_index=None, pattern_index=None, match=None):
        box_width = 50
        text_total_width = len(text) * box_width
        pattern_total_width = len(pattern) * box_width
        start_x_text = (screen_width - text_total_width) // 2
        start_x_pattern = (screen_width - pattern_total_width) // 2
        
        y_text = 150
        y_pattern = 250

        for i, char in enumerate(text):
            color = MATCH_COLOR if match and i == text_index else MISMATCH_COLOR if match is False and i == text_index else BUTTON_COLOR
            pygame.draw.rect(self.screen, color, (start_x_text + i * box_width, y_text, 40, 40), 2)
            self.render_text(char, start_x_text + 10 + i * box_width, y_text + 5, font, FONT_COLOR)

        for j, char in enumerate(pattern):
            color = MATCH_COLOR if match and j == pattern_index else MISMATCH_COLOR if match is False and j == pattern_index else BUTTON_COLOR
            pygame.draw.rect(self.screen, color, (start_x_pattern + j * box_width, y_pattern, 40, 40), 2)
            self.render_text(char, start_x_pattern + 10 + j * box_width, y_pattern + 5, font, FONT_COLOR)

        pygame.display.flip()

    def setResult(self, result_text, res, new_font, result_font):
        if result_text == "Dynamic Programming":
            self.render_text(result_text, 184, 440, new_font, FONT_COLOR)
        elif result_text == "NFA":
            self.render_text(result_text, 380, 450, new_font, FONT_COLOR)
        elif result_text == "Iterative":
            self.render_text(result_text, 330, 450, new_font, FONT_COLOR)
        elif result_text == "Backtracking":
            self.render_text(result_text, 280, 440, new_font, FONT_COLOR)

        if res == "Match":
            self.render_text(res, 310, 510, result_font, FONT_COLOR)
            Graphics.play_result_sound(True)            

        elif res == "No Match":
            self.render_text(res, 220, 510, result_font, FONT_COLOR)
            Graphics.play_result_sound(False)

    def ripple_effect(self, button):
        ripple_color = (200, 230, 255)
        center_x = button.x + button.width // 2
        center_y = button.y + button.height // 2
        max_radius = max(button.width, button.height) // 2 + 20  

        for radius in range(0, max_radius, 5):
            pygame.draw.circle(self.screen, ripple_color, (center_x, center_y), radius, 2)
            pygame.display.flip()
            pygame.time.delay(20)
            self.screen.fill(PASTEL_BG)  
class Algorithms:

    @staticmethod
    def is_match_backtrack(text, pattern, font, graphics):
        def backtracking(i, j):
            if j == len(pattern):
                return i == len(text)
            graphics.draw_text_pattern_boxes(text, pattern, font, i, j, None)
            time.sleep(0.5)
            if pattern[j] == '*':
                return backtracking(i, j + 1) or (i < len(text) and backtracking(i + 1, j))
            match = i < len(text) and (pattern[j] == text[i] or pattern[j] == '?')
            graphics.draw_text_pattern_boxes(text, pattern, font, i, j, match)
            time.sleep(0.5)
            return match and backtracking(i + 1, j + 1)
        return backtracking(0, 0)


    @staticmethod
    def dynamicProgramming(text, pattern, font, graphics):
        n, m = len(text), len(pattern)
        dp = [[False] * (m + 1) for _ in range(n + 1)]
        dp[0][0] = True

        for j in range(1, m + 1):
            if pattern[j - 1] == '*':
                dp[0][j] = dp[0][j - 1]

        for i in range(1, n + 1):
            for j in range(1, m + 1):
                graphics.draw_text_pattern_boxes(text, pattern, font, i-1, j-1, None)
                time.sleep(0.3)
                if pattern[j - 1] == '?' or pattern[j - 1] == text[i - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                elif pattern[j - 1] == '*':
                    dp[i][j] = dp[i - 1][j] or dp[i][j - 1]
                match = dp[i][j]
                graphics.draw_text_pattern_boxes(text, pattern, font, i-1, j-1, match)
                time.sleep(0.3)
        return dp[n][m]

    @staticmethod
    def iterative(text, pattern, font, graphics):
        s, p = 0, 0
        locp, locs = -1, -1
        while s < len(text):
            graphics.draw_text_pattern_boxes(text, pattern, font, s, p, None)
            time.sleep(0.5)
            if p < len(pattern) and pattern[p] == '*':
                locp, locs = p + 1, s
                p += 1
                if p == len(pattern):
                    return True
                continue
            match = p < len(pattern) and (text[s] == pattern[p] or pattern[p] == '?')
            graphics.draw_text_pattern_boxes(text, pattern, font, s, p, match)
            time.sleep(0.5)
            if not match:
                if locp == -1:
                    return False
                s = locs + 1
                locs = s
                p = locp
                continue
            p += 1
            s += 1
        while p < len(pattern) and pattern[p] == '*':
            p += 1
        return p == len(pattern)

    @staticmethod
    def nfa(text, pattern, font, graphics):
        star = ""
        match = [pattern]
        for s in range(len(text)):
            graphics.draw_text_pattern_boxes(text, pattern, font, s, None, None)
            time.sleep(0.5)
            if star and (star[0] == text[s] or star[0] == '?'):
                match.append(star)
            for i in range(len(match)):
                p = match[i]
                if p[0] == '*':
                    while p and p[0] == '*':
                        p = p[1:]
                    star = p
                    if not star:
                        return True
                    match.clear()
                    s -= 1
                    break
                match_result = (p[0] == text[s] or p[0] == '?')
                graphics.draw_text_pattern_boxes(text, pattern, font, s, i, match_result)
                time.sleep(0.5)
                if match_result:
                    match[i] = p[1:]
                if not match_result:
                    match.pop(i)
                    i -= 1
        for p in match:
            while p and p[0] == '*':
                p = p[1:]
            if not p:
                return True
        return False



class MainApp:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Wildcard Matching Visualizer")
        
        self.font = pygame.font.Font("fonts/CHICKEN Pie.ttf", 22)
        self.small_font = pygame.font.Font("fonts/CHICKEN Pie.ttf", 20)
        self.buttons_font = pygame.font.Font("fonts/CHICKEN Pie.ttf", 17)
        self.result_font = pygame.font.Font("fonts/Cute Notes.ttf", 50)
        self.new_font = pygame.font.Font("fonts/Hanged Letters.ttf", 50)

        self.graphics = Graphics(self.screen)
        self.selected_algorithms = []

    def run(self):
        global text_input, pattern_input, text_input_active, pattern_input_active, is_running, result_text, selected_algorithms, res
        while True:
            self.screen.fill(PASTEL_BG)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if quit_button.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()

                    if input_box_text.collidepoint(event.pos):
                        text_input_active = True
                        pattern_input_active = False
                    elif input_box_pattern.collidepoint(event.pos):
                        pattern_input_active = True
                        text_input_active = False
                    else:
                        text_input_active = pattern_input_active = False
                    
                    if button_backtracking.collidepoint(event.pos):
                        if "Backtracking" in selected_algorithms:
                            selected_algorithms.remove("Backtracking")
                        else:
                            selected_algorithms.append("Backtracking")

                    elif button_dp.collidepoint(event.pos):
                        if "Dynamic Programming" in selected_algorithms:
                            selected_algorithms.remove("Dynamic Programming")
                        else:
                            selected_algorithms.append("Dynamic Programming")

                    elif button_iterative.collidepoint(event.pos):
                        if "Iterative" in selected_algorithms:
                            selected_algorithms.remove("Iterative")
                        else:
                            selected_algorithms.append("Iterative")

                    elif button_nfa.collidepoint(event.pos): 
                        if "NFA" in selected_algorithms:
                            selected_algorithms.remove("NFA")
                        else:
                            selected_algorithms.append("NFA")
                    elif start_button.collidepoint(event.pos):
                        self.graphics.ripple_effect(start_button)
                        is_running = True
                        result_text = ""

                if event.type == pygame.KEYDOWN:
                    if text_input_active:
                        if event.key == pygame.K_BACKSPACE:
                            text_input = text_input[:-1]
                        else:
                            text_input += event.unicode
                    elif pattern_input_active:
                        if event.key == pygame.K_BACKSPACE:
                            pattern_input = pattern_input[:-1]
                        else:
                            pattern_input += event.unicode
                            
            self.graphics.display_content(text_input, pattern_input, (self.font, self.small_font, self.buttons_font, self.new_font, self.result_font), selected_algorithms)
            
            if is_running:
                result_text = ""
                for algo in selected_algorithms:
                    if algo == "Backtracking":
                        result = Algorithms.is_match_backtrack(text_input, pattern_input, self.small_font,self.graphics)
                    elif algo == "Dynamic Programming":
                        result = Algorithms.dynamicProgramming(text_input, pattern_input, self.small_font, self.graphics)
                    elif algo == "Iterative":
                        result = Algorithms.iterative(text_input, pattern_input, self.small_font, self.graphics)
                    elif algo == "NFA":
                        result = Algorithms.nfa(text_input, pattern_input, self.small_font, self.graphics)

                    result_text += f"{algo}"
                    res = f"{'Match' if result else 'No Match'}"
                    if result:
                        self.graphics.display_fireworks(text_input, pattern_input, (self.font, self.small_font, self.buttons_font, self.new_font, self.result_font), selected_algorithms)
                    else:
                        self.graphics.display_crosses(text_input, pattern_input, (self.font, self.small_font, self.buttons_font, self.new_font, self.result_font), selected_algorithms)

                    pygame.draw.rect(self.screen, BUTTON_COLOR, start_button)
                    self.graphics.render_text("Start", start_button.x + 15, start_button.y + 10, self.font, WHITE)

                is_running = False
                selected_algorithms = []
            
            self.graphics.setResult(result_text, res, self.new_font, self.result_font)
            
            pygame.display.flip()
            time.sleep(0.1)

if __name__ == "__main__":
    try:
        app = MainApp()
        app.run()
    except Exception as e:
        pygame.quit()
        print(f"An error occurred: {e}")
