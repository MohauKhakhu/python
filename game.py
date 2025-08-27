import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Git Branching Visualization")

# Colors
BACKGROUND = (25, 25, 30)
TEXT_COLOR = (220, 220, 220)
BRANCH_COLORS = [(52, 152, 219), (46, 204, 113), (155, 89, 182), (241, 196, 15)]
MAIN_BRANCH_COLOR = (231, 76, 60)

# Fonts
font_large = pygame.font.SysFont("Arial", 28, bold=True)
font_medium = pygame.font.SysFont("Arial", 22)
font_small = pygame.font.SysFont("Arial", 18)

class Commit:
    def __init__(self, x, y, message, branch_index=0):
        self.x = x
        self.y = y
        self.message = message
        self.branch_index = branch_index
        self.radius = 15
        
    def draw(self, surface):
        color = MAIN_BRANCH_COLOR if self.branch_index == 0 else BRANCH_COLORS[self.branch_index % len(BRANCH_COLORS)]
        pygame.draw.circle(surface, color, (self.x, self.y), self.radius)
        pygame.draw.circle(surface, (255, 255, 255), (self.x, self.y), self.radius, 2)
        
        text = font_small.render(self.message, True, TEXT_COLOR)
        surface.blit(text, (self.x + 25, self.y - 10))

class Branch:
    def __init__(self, name, start_x, start_y, branch_index):
        self.name = name
        self.start_x = start_x
        self.start_y = start_y
        self.commits = []
        self.branch_index = branch_index
        
    def add_commit(self, x, y, message):
        self.commits.append(Commit(x, y, message, self.branch_index))
        
    def draw(self, surface):
        color = MAIN_BRANCH_COLOR if self.branch_index == 0 else BRANCH_COLORS[self.branch_index % len(BRANCH_COLORS)]
        
        # Draw branch name
        text = font_medium.render(self.name, True, color)
        surface.blit(text, (50, 100 + self.branch_index * 40))
        
        # Draw branch line
        if self.commits:
            pygame.draw.line(surface, color, (self.start_x, self.start_y), 
                            (self.commits[-1].x, self.commits[-1].y), 3)
        
        # Draw commits
        for commit in self.commits:
            commit.draw(surface)

def main():
    clock = pygame.time.Clock()
    
    # Create branches
    branches = [
        Branch("main", 100, 200, 0),
        Branch("feature/login", 250, 250, 1),
        Branch("bugfix/issue-123", 400, 300, 2)
    ]
    
    # Add commits to main branch
    branches[0].add_commit(100, 200, "Initial commit")
    branches[0].add_commit(100, 280, "Add project structure")
    branches[0].add_commit(100, 360, "Implement basic UI")
    
    # Add commits to feature branch
    branches[1].add_commit(250, 250, "Start login feature")
    branches[1].add_commit(250, 330, "Add authentication service")
    branches[1].add_commit(250, 410, "Style login form")
    
    # Add commits to bugfix branch
    branches[2].add_commit(400, 300, "Start bugfix")
    branches[2].add_commit(400, 380, "Fix memory leak")
    
    current_step = 0
    max_steps = 10
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT and current_step < max_steps:
                    current_step += 1
                if event.key == pygame.K_LEFT and current_step > 0:
                    current_step -= 1
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Draw everything
        screen.fill(BACKGROUND)
        
        # Draw title
        title = font_large.render("Git Branching Visualization", True, TEXT_COLOR)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 20))
        
        # Draw instructions
        instructions = font_small.render("Use LEFT/RIGHT arrows to navigate, ESC to exit", True, TEXT_COLOR)
        screen.blit(instructions, (WIDTH // 2 - instructions.get_width() // 2, HEIGHT - 40))
        
        # Draw step description
        steps = [
            "Initial commit on main branch",
            "Adding more commits to main",
            "Creating a new feature branch from main",
            "Working on the feature branch",
            "Adding more commits to feature branch",
            "Creating a bugfix branch from main",
            "Working on the bugfix branch",
            "Merging bugfix back to main",
            "Continuing work on feature branch",
            "Merging feature to main"
        ]
        
        if current_step < len(steps):
            step_text = font_medium.render(f"Step {current_step + 1}: {steps[current_step]}", True, TEXT_COLOR)
            screen.blit(step_text, (WIDTH // 2 - step_text.get_width() // 2, 60))
        
        # Draw branches based on current step
        for i, branch in enumerate(branches):
            if (i == 0 and current_step >= 0) or (i == 1 and current_step >= 2) or (i == 2 and current_step >= 5):
                branch.draw(screen)
        
        # Draw merge arrows
        if current_step >= 7:
            pygame.draw.line(screen, BRANCH_COLORS[2], (400, 380), (100, 440), 3)
            pygame.draw.polygon(screen, BRANCH_COLORS[2], [(100, 440), (90, 430), (90, 450)])
        
        if current_step >= 9:
            pygame.draw.line(screen, BRANCH_COLORS[1], (250, 410), (100, 520), 3)
            pygame.draw.polygon(screen, BRANCH_COLORS[1], [(100, 520), (90, 510), (90, 530)])
        
        pygame.display.flip()
        clock.tick(30)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()