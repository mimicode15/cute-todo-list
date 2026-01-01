import pygame
import sys

#Initialize Pygame
pygame.init()

#Screen Dimensions
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 800

#Colors
BACKGROUND_COLOR = (198,218,203) #Pale green
DARK_GRAY = (80,80,80)
WHITE = (255,255,255)
BLACK = (0,0,0)
TEXT_COLOR = (60,60,60)

#Create Screen
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("To-Do List")

#Load sprites
try:
    unchecked_box = pygame.image.load("assets/unchecked_box.png")
    checked_box = pygame.image.load("assets/checked_box.png")
    plus_button = pygame.image.load("assets/plus_button.png")
    bear = pygame.image.load("assets/bear.png")

    #Scale sprites
    BOX_SIZE = 40
    unchecked_box = pygame.transform.scale(unchecked_box,(BOX_SIZE, BOX_SIZE))
    checked_box = pygame.transform.scale(checked_box,(BOX_SIZE, BOX_SIZE))
    plus_button = pygame.transform.scale(plus_button,(50,50))
    bear = pygame.transform.scale(bear,(500,500))
except pygame.error as e:
    print(f"Error loading images: {e}")
    sys.exit()

#Fonts
font = pygame.font.SysFont('Barrio', 24)
bear_font = pygame.font.SysFont('Barrio', 34)

class Task:
    def __init__(self, text, y_pos):
        self.text = text
        self.completed = False
        self.y_pos = y_pos
        self.editing = False
    def toggle(self):
        self.completed = not self.completed
    def get_checkbox_rect(self):
        return pygame.Rect(50, self.y_pos, BOX_SIZE, BOX_SIZE)
    def get_text_rect(self):
        return pygame.Rect(110, self.y_pos, 400, BOX_SIZE)
    
#Initial tasks
tasks = [
    Task('Go to the gym', 100),
    Task('Study for exams', 160),
    Task('Read a book', 220)
    ]


    # Plus button rectangle
plus_button_rect = pygame.Rect(50, 300, 50, 50)

# Track which task is being edited
active_task = None

# Timer for auto-reset after completion
completion_timer = 0
RESET_DELAY = 180


def add_new_task():
    if tasks:
        last_y = tasks[-1].y_pos + 60
    else:
        last_y = 100
    
    if last_y < 400:
        new_task = Task('', last_y)
        new_task.editing = True
        tasks.append(new_task)
        return new_task
    return None

def update_plus_button_position():
    if tasks:
        plus_button_rect.y = tasks[-1].y_pos + 60
    else:
        plus_button_rect.y = 300


def all_tasks_completed():
        return len(tasks) > 0 and all(task.completed for task in tasks)

#Game loop
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        
        # Check if user closed the window
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos  # Get (x, y) coordinates of click
            
            # Check each task to see if user clicked on it
            for task in tasks:
                # Did they click the checkbox?
                if task.get_checkbox_rect().collidepoint(mouse_pos):
                    task.toggle()  # Toggle completion status
                    break  # Stop checking other tasks
                
                # Did they click the text to edit?
                elif task.get_text_rect().collidepoint(mouse_pos):
                    # Turn off editing for previous task
                    if active_task and active_task != task:
                        active_task.editing = False
                    # Turn on editing for this task
                    task.editing = True
                    active_task = task
                    break
            else:
                
                if active_task:
                    active_task.editing = False
                    active_task = None
            
            # Did they click the plus button?
            if plus_button_rect.collidepoint(mouse_pos):
                new_task = add_new_task()
                if new_task:
                    active_task = new_task
                    update_plus_button_position()
        elif event.type == pygame.KEYDOWN:
            if active_task and active_task.editing:
                
                # Enter key 
                if event.key == pygame.K_RETURN:
                    active_task.editing = False
                    active_task = None
                
                # Backspace
                elif event.key == pygame.K_BACKSPACE:
                    active_task.text = active_task.text[:-1]
                
                # Escape - cancel editing
                elif event.key == pygame.K_ESCAPE:
                    active_task.editing = False
                    active_task = None
                
                # Any other key 
                else:
                    if len(active_task.text) < 40: 
                        active_task.text += event.unicode



                   

    #Fill background
    screen.fill(BACKGROUND_COLOR)

      # Check if all tasks completed and handle reset
    if all_tasks_completed():
        completion_timer += 1
        if completion_timer >= RESET_DELAY:
            # Reset all tasks
            for task in tasks:
                task.completed = False
            completion_timer = 0
    else:
        completion_timer = 0

    # Draw the title at the top center
    title = font.render("My To-Do List", True, TEXT_COLOR)
    title_x = WINDOW_WIDTH // 2 - title.get_width() // 2  # Center it
    screen.blit(title, (title_x, 30))

    # Draw each task
    for task in tasks:
        # Draw the appropriate checkbox sprite
        if task.completed:
            screen.blit(checked_box, (50, task.y_pos))
        else:
            screen.blit(unchecked_box, (50, task.y_pos))
        
        # Draw the task text
        if task.editing:
            # Add a blinking cursor indicator
            text_surface = font.render(task.text + "|", True, BLACK)
        else:
            text_surface = font.render(task.text, True, TEXT_COLOR)
        
        # Position text next to checkbox
        screen.blit(text_surface, (110, task.y_pos + 8))
        # Draw the plus button
    screen.blit(plus_button, plus_button_rect)

        # Draw each task
    for task in tasks:
        # Draw the appropriate checkbox sprite
        if task.completed:
            screen.blit(checked_box, (50, task.y_pos))
        else:
            screen.blit(unchecked_box, (50, task.y_pos))
        
        # Draw the task text
        if task.editing:
            # Add a blinking cursor indicator
            text_surface = font.render(task.text + "|", True, BLACK)
        else:
            text_surface = font.render(task.text, True, TEXT_COLOR)
        
        # Position text next to checkbox 
        screen.blit(text_surface, (110, task.y_pos + 8))

        # Draw the bear at the bottom
    bear_y = 350
    bear_x = WINDOW_WIDTH // 2 - 250  # Center the bear
    screen.blit(bear, (bear_x, bear_y))
    
    # Choose message based on completion status
    if all_tasks_completed():    
        message = "Nice job!"
    else:
        message = "You got this!"
    
    # Draw the message centered below the bear
    message_surface = bear_font.render(message, True, TEXT_COLOR)
    message_x = bear_x + 350
    message_y = bear_y + 250
    screen.blit(message_surface, (message_x, bear_y + 200))


    # Update the entire display
    pygame.display.flip()
    
    # Wait to maintain 60 frames per second
    clock.tick(60)

    # Quit pygame and exit program
pygame.quit()
sys.exit()






       