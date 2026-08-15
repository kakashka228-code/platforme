import pygame
import sys
import random
from PIL import Image, ImageDraw

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Космічний Скафандр")
clock = pygame.time.Clock()
FPS = 60

settings_data = {
    "volume": 70,
    "laser_color": 0,
    "controls": "WASD"
}

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PANEL_COLOR = (35, 42, 64)
BUTTON_COLOR = (50, 110, 180)
BUTTON_HOVER = (70, 140, 220)

font_large = pygame.font.SysFont(None, 48)
font_medium = pygame.font.SysFont(None, 30)
font_small = pygame.font.SysFont(None, 18)


class ParticleSnow:
    def __init__(self):
        self.x = random.randint(0, SCREEN_WIDTH)
        self.y = random.randint(-50, SCREEN_HEIGHT)
        self.speed = random.uniform(1, 3)
        self.size = random.randint(2, 6)
        self.color = random.choice([
            (255, 255, 255),
            (0, 255, 255),
            (255, 215, 0),
            (255, 100, 100),
            (100, 255, 100),
            (200, 150, 255)
        ])

    def update(self):
        self.y += self.speed
        if self.y > SCREEN_HEIGHT:
            self.y = random.randint(-20, -5)
            self.x = random.randint(0, SCREEN_WIDTH)


snow_particles = [ParticleSnow() for _ in range(60)]


def pil_to_pygame(pil_img):
    return pygame.image.fromstring(
        pil_img.tobytes(),
        pil_img.size,
        pil_img.mode
    ).convert_alpha()


def create_astronaut_image():
    img = Image.new("RGBA", (30, 42), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.rectangle([6, 2, 24, 15], fill=(220, 220, 230))
    draw.rectangle([9, 6, 22, 12], fill=(255, 215, 0))
    draw.rectangle([4, 15, 26, 32], fill=(240, 240, 250))
    draw.rectangle([10, 18, 20, 28], fill=(50, 120, 220))
    draw.rectangle([6, 32, 12, 42], fill=(180, 180, 190))
    draw.rectangle([18, 32, 24, 42], fill=(180, 180, 190))

    return pil_to_pygame(img)


def create_minion_image(m_type):
    img = Image.new("RGBA", (28, 28), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    if m_type == "standard":
        draw.ellipse([2, 2, 26, 26], fill=(100, 150, 255))
        draw.ellipse([8, 6, 20, 18], fill=(255, 255, 255))

    elif m_type == "fire":
        draw.ellipse([2, 2, 26, 26], fill=(200, 80, 0))
        draw.ellipse([8, 6, 20, 18], fill=(255, 255, 0))

    elif m_type == "jumper":
        draw.ellipse([4, 4, 24, 24], fill=(34, 139, 34))
        draw.rectangle([10, 2, 18, 8], fill=(139, 69, 19))

    elif m_type == "flyer":
        draw.polygon(
            [(14, 2), (2, 14), (14, 26), (26, 14)],
            fill=(0, 191, 255)
        )

    return pil_to_pygame(img)


def create_epic_boss_image():
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.rectangle([4, 8, 60, 60], fill=(75, 0, 130))
    draw.rectangle([12, 16, 52, 52], fill=(180, 0, 0))
    draw.rectangle([14, 22, 24, 30], fill=(255, 255, 0))
    draw.rectangle([40, 22, 50, 30], fill=(255, 255, 0))
    draw.polygon([(4, 8), (16, 0), (24, 8)], fill=(200, 200, 200))
    draw.polygon([(40, 8), (48, 0), (60, 8)], fill=(200, 200, 200))

    return pil_to_pygame(img)


def create_crystal_image():
    img = Image.new("RGBA", (18, 22), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.polygon(
        [(9, 0), (18, 9), (13, 22), (5, 22), (0, 9)],
        fill=(0, 255, 255)
    )

    draw.polygon(
        [(9, 3), (15, 9), (11, 19), (7, 19), (3, 9)],
        fill=(220, 255, 255)
    )

    return pil_to_pygame(img)


def create_heart_image():
    img = Image.new("RGBA", (22, 22), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.polygon(
        [(11, 20), (2, 9), (2, 4), (6, 1),
         (11, 7), (16, 1), (20, 4), (20, 9)],
        fill=(255, 69, 0)
    )

    return pil_to_pygame(img)


def create_star_image():
    img = Image.new("RGBA", (22, 22), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.polygon(
        [(11, 0), (14, 7), (22, 8), (16, 13),
         (18, 21), (11, 17), (4, 21), (6, 13),
         (0, 8), (8, 7)],
        fill=(255, 215, 0)
    )

    return pil_to_pygame(img)


def create_bolt_image():
    img = Image.new("RGBA", (22, 22), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.polygon(
        [(13, 0), (3, 11), (11, 11),
         (7, 22), (19, 9), (11, 9)],
        fill=(0, 255, 127)
    )

    return pil_to_pygame(img)


def create_platform_image(width, height, biome_type):
    if biome_type == "Зима":
        base_color = (40, 70, 110)
        line_color = (180, 240, 255)

    elif biome_type == "Пісок":
        base_color = (130, 100, 50)
        line_color = (255, 215, 0)

    elif biome_type == "Літо":
        base_color = (46, 139, 87)
        line_color = (152, 251, 152)

    else:
        base_color = (20, 50, 120)
        line_color = (0, 191, 255)

    img = Image.new(
        "RGBA",
        (width, height),
        base_color + (255,)
    )

    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, width, 5], fill=line_color)

    return pil_to_pygame(img)


PLAYER_IMG = create_astronaut_image()
BOSS_IMG = create_epic_boss_image()
CRYSTAL_IMG = create_crystal_image()
HEART_IMG = create_heart_image()
STAR_IMG = create_star_image()
BOLT_IMG = create_bolt_image()


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, jump_timer=0, speed_timer=0):
        super().__init__()

        self.image = PLAYER_IMG
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.vel_x = 0
        self.vel_y = 0

        self.base_speed = 5
        self.base_jump_power = -13

        self.speed = self.base_speed
        self.jump_power = self.base_jump_power
        self.gravity = 0.6

        self.is_on_ground = False

        self.speed_timer = speed_timer
        self.jump_timer = jump_timer

        self.shoot_cooldown = 0
        self.sword_cooldown = 0

        self.max_hp = 100
        self.hp = self.max_hp
        self.damage_cooldown = 0

    def update(self, platforms):

        if self.speed_timer > 0:
            self.speed_timer -= 1
            self.speed = self.base_speed * 1.6
        else:
            self.speed = self.base_speed

        if self.jump_timer > 0:
            self.jump_timer -= 1
            self.jump_power = self.base_jump_power * 1.35
        else:
            self.jump_power = self.base_jump_power

        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1

        if self.sword_cooldown > 0:
            self.sword_cooldown -= 1

        if self.damage_cooldown > 0:
            self.damage_cooldown -= 1

        self.rect.x += self.vel_x
        self.collide_horizontal(platforms)

        self.vel_y += self.gravity
        self.rect.y += self.vel_y

        self.is_on_ground = False
        self.collide_vertical(platforms)

        if self.rect.left < 0:
            self.rect.left = 0

    def collide_horizontal(self, platforms):
        for p in platforms:
            if self.rect.colliderect(p.rect):

                if self.vel_x > 0:
                    self.rect.right = p.rect.left

                elif self.vel_x < 0:
                    self.rect.left = p.rect.right

    def collide_vertical(self, platforms):
        for p in platforms:
            if self.rect.colliderect(p.rect):

                if self.vel_y > 0:
                    self.rect.bottom = p.rect.top
                    self.vel_y = 0
                    self.is_on_ground = True

                elif self.vel_y < 0:
                    self.rect.top = p.rect.bottom
                    self.vel_y = 0

    def jump(self):
        if self.is_on_ground:
            self.vel_y = self.jump_power
            self.is_on_ground = False


class LaserSword(pygame.sprite.Sprite):
    def __init__(self, player_rect, direction):
        super().__init__()

        self.image = pygame.Surface(
            (40, 14),
            pygame.SRCALPHA
        )

        c_idx = settings_data["laser_color"]

        if c_idx == 0:
            color = (0, 255, 255)
        elif c_idx == 1:
            color = (0, 255, 0)
        else:
            color = (255, 0, 0)

        pygame.draw.rect(
            self.image,
            color,
            [0, 0, 40, 14],
            border_radius=4
        )

        self.rect = self.image.get_rect()

        if direction == 1:
            self.rect.left = player_rect.right
        else:
            self.rect.right = player_rect.left

        self.rect.centery = player_rect.centery
        self.lifetime = 10

    def update(self):
        self.lifetime -= 1

        if self.lifetime <= 0:
            self.kill()


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, is_fire=False):
        super().__init__()

        self.image = pygame.Surface(
            (12, 6),
            pygame.SRCALPHA
        )

        if is_fire:
            color = (255, 140, 0)
        else:
            color = (255, 50, 50)

        pygame.draw.ellipse(
            self.image,
            color,
            [0, 0, 12, 6]
        )

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.speed = 10 * direction

    def update(self):
        self.rect.x += self.speed


class Minion(pygame.sprite.Sprite):
    def __init__(
        self,
        x,
        y,
        left_bound,
        right_bound,
        m_type="standard",
        biome="Зима"
    ):
        super().__init__()

        self.m_type = m_type
        self.biome = biome

        self.image = create_minion_image(m_type)
        self.original_image = self.image.copy()

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.direction = 1

        if m_type == "flyer":
            self.speed = 3.0
        else:
            self.speed = 2.2

        self.left_bound = left_bound
        self.right_bound = right_bound

        self.shoot_timer = 0
        self.vel_y = 0

        # Пісок
        self.invisible_timer = 0
        self.invisible_cooldown = random.randint(
            180,
            360
        )

        # Вода
        self.shield_hits = 2 if biome == "Вода" else 0

    def is_invisible(self):
        return self.invisible_timer > 0

    def take_hit(self):

        # Невидимого ворога атакувати не можна
        if self.is_invisible():
            return False

        # Водяний щит блокує 2 атаки
        if self.shield_hits > 0:
            self.shield_hits -= 1
            return False

        self.kill()
        return True

    def update(self, platforms=None):

        # ПІСОК
        if self.biome == "Пісок":

            if self.invisible_timer > 0:

                self.invisible_timer -= 1

                if self.invisible_timer == 0:
                    self.image = self.original_image.copy()

            elif self.invisible_cooldown > 0:
                self.invisible_cooldown -= 1

            else:

                # 2 секунди
                self.invisible_timer = 120

                self.image = self.original_image.copy()
                self.image.set_alpha(0)

                self.invisible_cooldown = random.randint(
                    180,
                    360
                )

        if self.m_type == "flyer":

            self.rect.x += self.speed * self.direction

            if (
                self.rect.right >= self.right_bound
                or self.rect.left <= self.left_bound
            ):
                self.direction *= -1

        elif self.m_type == "jumper":

            self.rect.x += self.speed * self.direction

            self.vel_y += 0.5
            self.rect.y += self.vel_y

            if platforms:

                for p in platforms:

                    if (
                        self.rect.colliderect(p.rect)
                        and self.vel_y > 0
                    ):
                        self.rect.bottom = p.rect.top
                        self.vel_y = -9

            if self.rect.right >= self.right_bound:
                self.direction = -1

            elif self.rect.left <= self.left_bound:
                self.direction = 1

        else:

            self.rect.x += self.speed * self.direction

            if self.rect.right >= self.right_bound:
                self.direction = -1

            elif self.rect.left <= self.left_bound:
                self.direction = 1


class EpicBoss(pygame.sprite.Sprite):
    def __init__(
        self,
        x,
        y,
        level_num,
        difficulty
    ):
        super().__init__()

        self.image = BOSS_IMG
        self.original_image = BOSS_IMG.copy()

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        # 5 рівень = бос 1
        # 10 рівень = бос 2
        # 15 рівень = бос 3
        boss_number = level_num // 5

        if difficulty == "Легка":
            hp_mult = 0.7
        elif difficulty == "Середня":
            hp_mult = 1.0
        else:
            hp_mult = 1.3

        # Кожен наступний бос отримує +8 HP
        self.max_hp = int(
            (12 + (boss_number - 1) * 8) * hp_mult
        )

        self.hp = self.max_hp

        # Наступні боси швидші
        self.speed = (
            1.8 +
            (boss_number - 1) * 0.25
        )

        if difficulty == "Важка":
            self.speed += 0.5

        self.shoot_cooldown = 0
        self.spawn_cooldown = 0

        self.biome = get_biome(level_num)

        # Пісок
        self.invisible_timer = 0
        self.invisible_cooldown = random.randint(
            180,
            360
        )

        # Вода
        self.shield_hits = (
            2 if self.biome == "Вода"
            else 0
        )

    def is_invisible(self):
        return self.invisible_timer > 0

    def take_hit(self, damage):

        # Невидимого боса атакувати не можна
        if self.is_invisible():
            return False

        # Щит блокує перші 2 атаки
        if self.shield_hits > 0:
            self.shield_hits -= 1
            return False

        self.hp -= damage
        return True

    def update(self, player_x, player_y):

        # ПІСОК
        if self.biome == "Пісок":

            if self.invisible_timer > 0:

                self.invisible_timer -= 1

                if self.invisible_timer == 0:
                    self.image = self.original_image.copy()

            elif self.invisible_cooldown > 0:
                self.invisible_cooldown -= 1

            else:

                # 2 секунди
                self.invisible_timer = 120

                self.image = self.original_image.copy()
                self.image.set_alpha(0)

                self.invisible_cooldown = random.randint(
                    180,
                    360
                )

        if self.rect.centerx < player_x:
            self.rect.x += self.speed

        elif self.rect.centerx > player_x:
            self.rect.x -= self.speed

        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1

        if self.spawn_cooldown > 0:
            self.spawn_cooldown -= 1


class Crystal(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = CRYSTAL_IMG
        self.rect = self.image.get_rect()

        self.rect.x = x
        self.rect.y = y


class HeartBonus(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = HEART_IMG
        self.rect = self.image.get_rect()

        self.rect.x = x
        self.rect.y = y


class StarBonus(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = STAR_IMG
        self.rect = self.image.get_rect()

        self.rect.x = x
        self.rect.y = y


class BoltBonus(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = BOLT_IMG
        self.rect = self.image.get_rect()

        self.rect.x = x
        self.rect.y = y


class Platform(pygame.sprite.Sprite):
    def __init__(
        self,
        x,
        y,
        width,
        height,
        biome_type
    ):
        super().__init__()

        self.image = create_platform_image(
            width,
            height,
            biome_type
        )

        self.rect = self.image.get_rect()

        self.rect.x = x
        self.rect.y = y


class ExitPortal(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((25, 60))
        self.image.fill((80, 80, 80))

        self.rect = self.image.get_rect()

        self.rect.x = x
        self.rect.y = y

    def activate(self):
        self.image.fill((0, 255, 255))


def get_biome(level_num):

    cycle = ((level_num - 1) // 5) % 4

    biomes = [
        "Зима",
        "Пісок",
        "Літо",
        "Вода"
    ]

    return biomes[cycle]


def generate_level(level_num):

    is_boss_level = level_num % 5 == 0
    has_bonuses = level_num % 3 == 0

    biome_type = get_biome(level_num)

    level_length = 1300 + level_num * 100

    platforms = [
        Platform(
            0,
            520,
            level_length,
            80,
            biome_type
        )
    ]

    current_x = 220

    if is_boss_level:

        while current_x < level_length - 200:

            p_width = random.randint(90, 150)
            p_y = random.choice([
                220,
                310,
                400
            ])

            platforms.append(
                Platform(
                    current_x,
                    p_y,
                    p_width,
                    20,
                    biome_type
                )
            )

            current_x += random.randint(
                130,
                200
            )

    else:

        while current_x < level_length - 200:

            p_width = max(
                80,
                140 - level_num * 2
            )

            p_y = random.randint(
                310,
                430
            )

            platforms.append(
                Platform(
                    current_x,
                    p_y,
                    p_width,
                    20,
                    biome_type
                )
            )

            current_x += random.randint(
                180,
                260
            )

    minions = []
    boss = None

    crystals = []
    hearts = []
    stars = []
    bolts = []

    if is_boss_level:

        boss_x = level_length - 350

        boss = EpicBoss(
            boss_x,
            456,
            level_num,
            current_difficulty
        )

        for i in range(4):

            crystals.append(
                Crystal(
                    boss_x - 120 + i * 65,
                    350
                )
            )

    else:

        for p in platforms[1:]:

            if random.random() < 0.6:

                if biome_type == "Зима":
                    m_type = "standard"

                elif biome_type == "Пісок":
                    m_type = "fire"

                elif biome_type == "Літо":
                    m_type = "jumper"

                else:
                    m_type = "flyer"

                minions.append(
                    Minion(
                        p.rect.x + 10,
                        p.rect.y - 28,
                        p.rect.left,
                        p.rect.right,
                        m_type,
                        biome_type
                    )
                )

            if random.random() < 0.7:

                crystals.append(
                    Crystal(
                        p.rect.x +
                        p.rect.width // 2 - 9,
                        p.rect.y - 25
                    )
                )

            if (
                has_bonuses
                and random.random() < 0.5
            ):

                b_type = random.choice([
                    "heart",
                    "star",
                    "bolt"
                ])

                bx = p.rect.x + 20
                by = p.rect.y - 25

                if b_type == "heart":
                    hearts.append(
                        HeartBonus(bx, by)
                    )

                elif b_type == "star":
                    stars.append(
                        StarBonus(bx, by)
                    )

                else:
                    bolts.append(
                        BoltBonus(bx, by)
                    )

    portal = ExitPortal(
        level_length - 140,
        460
    )

    return {
        "player_start": (100, 400),
        "platforms": platforms,
        "minions": minions,
        "boss": boss,
        "crystals": crystals,
        "hearts": hearts,
        "stars": stars,
        "bolts": bolts,
        "portal": portal,
        "level_length": level_length,
        "is_boss": is_boss_level,
        "has_bonuses": has_bonuses,
        "biome_type": biome_type
    }


current_difficulty = "Середня"


def encyclopedia_menu():

    while True:

        screen.fill((15, 18, 30))

        for p in snow_particles:
            p.update()

            pygame.draw.circle(
                screen,
                p.color,
                (int(p.x), int(p.y)),
                p.size
            )

        panel_rect = pygame.Rect(
            80,
            40,
            SCREEN_WIDTH - 160,
            SCREEN_HEIGHT - 80
        )

        pygame.draw.rect(
            screen,
            PANEL_COLOR,
            panel_rect,
            border_radius=16
        )

        pygame.draw.rect(
            screen,
            (70, 130, 200),
            panel_rect,
            3,
            border_radius=16
        )

        title = font_large.render(
            "ІНФОРМАЦІЯ ПРО ЛОКАЦІЇ",
            True,
            (0, 255, 255)
        )

        screen.blit(
            title,
            (
                SCREEN_WIDTH // 2 -
                title.get_width() // 2,
                60
            )
        )

        entries = [
            (
                "ЗИМА",
                "Стандартні вороги."
            ),
            (
                "ПІСОК",
                "Вороги можуть ставати невидимими на 2 секунди."
            ),
            (
                "ЛІТО",
                "Вороги горять і завдають шкоди поруч."
            ),
            (
                "ВОДА",
                "Вороги мають щит на 2 атаки."
            ),
            (
                "БОСИ",
                "Кожен наступний бос сильніший."
            )
        ]

        y = 130

        for name, desc in entries:

            name_surf = font_medium.render(
                "• " + name,
                True,
                (255, 215, 0)
            )

            desc_surf = font_small.render(
                desc,
                True,
                WHITE
            )

            screen.blit(
                name_surf,
                (110, y)
            )

            screen.blit(
                desc_surf,
                (130, y + 25)
            )

            y += 65

        back_text = font_small.render(
            "Натисніть ESC щоб повернутися",
            True,
            (0, 255, 127)
        )

        screen.blit(
            back_text,
            (
                SCREEN_WIDTH // 2 -
                back_text.get_width() // 2,
                515
            )
        )

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_ESCAPE
            ):
                return

        pygame.display.flip()
        clock.tick(FPS)


def settings_menu():

    global settings_data

    while True:

        screen.fill((15, 18, 30))

        for p in snow_particles:
            p.update()

            pygame.draw.circle(
                screen,
                p.color,
                (int(p.x), int(p.y)),
                p.size
            )

        panel_rect = pygame.Rect(
            150,
            100,
            SCREEN_WIDTH - 300,
            SCREEN_HEIGHT - 200
        )

        pygame.draw.rect(
            screen,
            PANEL_COLOR,
            panel_rect,
            border_radius=16
        )

        title = font_large.render(
            "НАЛАШТУВАННЯ",
            True,
            (0, 255, 255)
        )

        screen.blit(
            title,
            (
                SCREEN_WIDTH // 2 -
                title.get_width() // 2,
                130
            )
        )

        vol_text = font_medium.render(
            f"Гучність: {settings_data['volume']}%",
            True,
            WHITE
        )

        screen.blit(
            vol_text,
            (180, 220)
        )

        ctrl_text = font_medium.render(
            f"Керування: {settings_data['controls']}",
            True,
            (255, 215, 0)
        )

        screen.blit(
            ctrl_text,
            (180, 280)
        )

        colors = [
            "Блакитний",
            "Зелений",
            "Червоний"
        ]

        col_text = font_medium.render(
            f"Колір меча: "
            f"{colors[settings_data['laser_color']]}",
            True,
            (0, 255, 127)
        )

        screen.blit(
            col_text,
            (180, 340)
        )

        back_text = font_small.render(
            "ESC - назад | C - керування | L - колір",
            True,
            WHITE
        )

        screen.blit(
            back_text,
            (
                SCREEN_WIDTH // 2 -
                back_text.get_width() // 2,
                450
            )
        )

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    return

                elif event.key == pygame.K_LEFT:
                    settings_data["volume"] = max(
                        0,
                        settings_data["volume"] - 10
                    )

                elif event.key == pygame.K_RIGHT:
                    settings_data["volume"] = min(
                        100,
                        settings_data["volume"] + 10
                    )

                elif event.key == pygame.K_c:
                    if settings_data["controls"] == "WASD":
                        settings_data["controls"] = "Стрілки"
                    else:
                        settings_data["controls"] = "WASD"

                elif event.key == pygame.K_l:
                    settings_data["laser_color"] = (
                        settings_data["laser_color"] + 1
                    ) % 3

        pygame.display.flip()
        clock.tick(FPS)


def main_menu():

    global current_difficulty

    difficulties = [
        "Легка",
        "Середня",
        "Важка"
    ]

    while True:

        screen.fill((15, 18, 30))

        for p in snow_particles:
            p.update()

            pygame.draw.circle(
                screen,
                p.color,
                (int(p.x), int(p.y)),
                p.size
            )

        panel_rect = pygame.Rect(
            120,
            45,
            SCREEN_WIDTH - 240,
            SCREEN_HEIGHT - 90
        )

        pygame.draw.rect(
            screen,
            PANEL_COLOR,
            panel_rect,
            border_radius=16
        )

        title = font_large.render(
            "КОСМІЧНИЙ АСТРОНАВТ",
            True,
            (0, 255, 255)
        )

        screen.blit(
            title,
            (
                SCREEN_WIDTH // 2 -
                title.get_width() // 2,
                70
            )
        )

        mouse_pos = pygame.mouse.get_pos()

        play_btn = pygame.Rect(
            SCREEN_WIDTH // 2 - 110,
            145,
            220,
            42
        )

        diff_btn = pygame.Rect(
            SCREEN_WIDTH // 2 - 110,
            205,
            220,
            42
        )

        wiki_btn = pygame.Rect(
            SCREEN_WIDTH // 2 - 110,
            265,
            220,
            42
        )

        set_btn = pygame.Rect(
            SCREEN_WIDTH // 2 - 110,
            325,
            220,
            42
        )

        for rect in [
            play_btn,
            diff_btn,
            wiki_btn,
            set_btn
        ]:

            color = (
                BUTTON_HOVER
                if rect.collidepoint(mouse_pos)
                else BUTTON_COLOR
            )

            pygame.draw.rect(
                screen,
                color,
                rect,
                border_radius=10
            )

        texts = [
            ("ПОЧАТИ ГРУ", play_btn),
            (
                f"Складність: {current_difficulty}",
                diff_btn
            ),
            ("БІОМИ", wiki_btn),
            ("НАЛАШТУВАННЯ", set_btn)
        ]

        for text, rect in texts:

            surf = font_medium.render(
                text,
                True,
                WHITE
            )

            screen.blit(
                surf,
                (
                    rect.centerx -
                    surf.get_width() // 2,
                    rect.centery -
                    surf.get_height() // 2
                )
            )

        info = font_small.render(
            "Біоми: Зима → Пісок → Літо → Вода",
            True,
            (0, 255, 127)
        )

        screen.blit(
            info,
            (
                SCREEN_WIDTH // 2 -
                info.get_width() // 2,
                420
            )
        )

        info2 = font_small.render(
            "Меч: ЛКМ | Бластер: F",
            True,
            WHITE
        )

        screen.blit(
            info2,
            (
                SCREEN_WIDTH // 2 -
                info2.get_width() // 2,
                445
            )
        )

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                if play_btn.collidepoint(event.pos):
                    return

                elif diff_btn.collidepoint(event.pos):

                    index = difficulties.index(
                        current_difficulty
                    )

                    current_difficulty = difficulties[
                        (index + 1) % len(difficulties)
                    ]

                elif wiki_btn.collidepoint(event.pos):
                    encyclopedia_menu()

                elif set_btn.collidepoint(event.pos):
                    settings_menu()

        pygame.display.flip()
        clock.tick(FPS)


def run_game():

    current_level_idx = 1
    score = 0

    if current_difficulty == "Легка":
        lives = 5
    elif current_difficulty == "Середня":
        lives = 3
    else:
        lives = 2

    facing_direction = 1

    def load_level(
        lvl_num,
        saved_jump_timer=0,
        saved_speed_timer=0
    ):

        data = generate_level(lvl_num)

        player = Player(
            data["player_start"][0],
            data["player_start"][1],
            saved_jump_timer,
            saved_speed_timer
        )

        platforms = pygame.sprite.Group()

        for p in data["platforms"]:
            platforms.add(p)

        minions = pygame.sprite.Group()

        for m in data["minions"]:
            minions.add(m)

        crystals = pygame.sprite.Group()

        for c in data["crystals"]:
            crystals.add(c)

        hearts = pygame.sprite.Group()

        for h in data["hearts"]:
            hearts.add(h)

        stars = pygame.sprite.Group()

        for s in data["stars"]:
            stars.add(s)

        bolts = pygame.sprite.Group()

        for b in data["bolts"]:
            bolts.add(b)

        return (
            player,
            platforms,
            minions,
            data["boss"],
            crystals,
            hearts,
            stars,
            bolts,
            data["portal"],
            data["level_length"],
            len(data["crystals"]),
            data["is_boss"],
            data["has_bonuses"],
            data["biome_type"]
        )

    (
        player,
        platforms,
        minions,
        boss,
        crystals,
        hearts,
        stars,
        bolts,
        portal,
        level_length,
        total_crystals,
        is_boss,
        has_bonuses,
        biome_type
    ) = load_level(current_level_idx)

    swords = pygame.sprite.Group()
    bullets = pygame.sprite.Group()
    boss_bullets = pygame.sprite.Group()

    running = True
    game_over = False

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if settings_data["controls"] == "Стрілки":
                    is_jump = (
                        event.key == pygame.K_SPACE
                        or event.key == pygame.K_UP
                    )
                else:
                    is_jump = (
                        event.key == pygame.K_SPACE
                        or event.key == pygame.K_w
                    )

                if is_jump:
                    player.jump()

                if event.key == pygame.K_f:

                    if player.shoot_cooldown == 0:

                        bullets.add(
                            Bullet(
                                player.rect.centerx,
                                player.rect.centery,
                                facing_direction
                            )
                        )

                        player.shoot_cooldown = 30

                if game_over and event.key == pygame.K_r:

                    current_level_idx = 1
                    score = 0

                    if current_difficulty == "Легка":
                        lives = 5
                    elif current_difficulty == "Середня":
                        lives = 3
                    else:
                        lives = 2

                    (
                        player,
                        platforms,
                        minions,
                        boss,
                        crystals,
                        hearts,
                        stars,
                        bolts,
                        portal,
                        level_length,
                        total_crystals,
                        is_boss,
                        has_bonuses,
                        biome_type
                    ) = load_level(
                        current_level_idx
                    )

                    swords.empty()
                    bullets.empty()
                    boss_bullets.empty()

                    game_over = False

                elif game_over and event.key == pygame.K_m:
                    return

            if (
                event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1
            ):

                if player.sword_cooldown == 0:

                    swords.add(
                        LaserSword(
                            player.rect,
                            facing_direction
                        )
                    )

                    player.sword_cooldown = 15

        if not game_over:

            keys = pygame.key.get_pressed()

            if settings_data["controls"] == "Стрілки":
                left_key = pygame.K_LEFT
                right_key = pygame.K_RIGHT
            else:
                left_key = pygame.K_a
                right_key = pygame.K_d

            if keys[left_key]:

                player.vel_x = -player.speed
                facing_direction = -1

            elif keys[right_key]:

                player.vel_x = player.speed
                facing_direction = 1

            else:
                player.vel_x = 0

            player.update(platforms)
            minions.update(platforms)

            # ЛІТО
            # Вороги горять і завдають шкоди поруч

            if biome_type == "Літо":

                for m in minions:

                    distance = abs(
                        player.rect.centerx -
                        m.rect.centerx
                    )

                    if distance < 70:

                        if player.damage_cooldown == 0:

                            player.hp -= 5
                            player.damage_cooldown = 30

                if boss:

                    distance = abs(
                        player.rect.centerx -
                        boss.rect.centerx
                    )

                    if distance < 100:

                        if player.damage_cooldown == 0:

                            player.hp -= 7
                            player.damage_cooldown = 30

            swords.update()
            bullets.update()
            boss_bullets.update()

            # Вогняні вороги стріляють

            for m in minions:

                if m.m_type == "fire":

                    m.shoot_timer += 1

                    if (
                        m.shoot_timer >= 120
                        and abs(
                            player.rect.x -
                            m.rect.x
                        ) < 350
                    ):

                        m.shoot_timer = 0

                        direction = (
                            1
                            if player.rect.centerx >
                            m.rect.centerx
                            else -1
                        )

                        bullets.add(
                            Bullet(
                                m.rect.centerx,
                                m.rect.centery,
                                direction,
                                is_fire=True
                            )
                        )

            # БОС

            if boss:

                boss.update(
                    player.rect.centerx,
                    player.rect.centery
                )

                if boss.shoot_cooldown == 0:

                    direction = (
                        1
                        if player.rect.centerx >
                        boss.rect.centerx
                        else -1
                    )

                    boss_bullets.add(
                        Bullet(
                            boss.rect.centerx,
                            boss.rect.centery,
                            direction
                        )
                    )

                    boss.shoot_cooldown = 180

                if (
                    boss.spawn_cooldown == 0
                    and len(minions) < 3
                ):

                    new_minion = Minion(
                        boss.rect.x +
                        random.choice([-60, 60]),
                        boss.rect.y,
                        boss.rect.x - 200,
                        boss.rect.x + 250,
                        "standard",
                        biome_type
                    )

                    minions.add(new_minion)

                    boss.spawn_cooldown = 280

            camera_x = (
                player.rect.centerx -
                SCREEN_WIDTH // 2
            )

            if camera_x < 0:
                camera_x = 0

            elif camera_x > level_length - SCREEN_WIDTH:
                camera_x = level_length - SCREEN_WIDTH

            def lose_life():

                nonlocal lives
                nonlocal game_over
                nonlocal player
                nonlocal platforms
                nonlocal minions
                nonlocal boss
                nonlocal crystals
                nonlocal hearts
                nonlocal stars
                nonlocal bolts
                nonlocal portal
                nonlocal level_length
                nonlocal total_crystals
                nonlocal is_boss
                nonlocal has_bonuses
                nonlocal biome_type

                lives -= 1

                if lives > 0:

                    (
                        player,
                        platforms,
                        minions,
                        boss,
                        crystals,
                        hearts,
                        stars,
                        bolts,
                        portal,
                        level_length,
                        total_crystals,
                        is_boss,
                        has_bonuses,
                        biome_type
                    ) = load_level(
                        current_level_idx,
                        player.jump_timer,
                        player.speed_timer
                    )

                    swords.empty()
                    bullets.empty()
                    boss_bullets.empty()

                else:
                    game_over = True

            if player.rect.top > SCREEN_HEIGHT:
                lose_life()

            if player.hp <= 0:

                lose_life()

                if not game_over:
                    player.hp = player.max_hp

            # Кристали

            collected = pygame.sprite.spritecollide(
                player,
                crystals,
                True
            )

            if collected:

                score += len(collected) * 60

                if len(crystals) == 0 and not boss:
                    portal.activate()

            # Серця

            if pygame.sprite.spritecollide(
                player,
                hearts,
                True
            ):

                if lives < 5:
                    lives += 1

                score += 150

            # Стрибок

            if pygame.sprite.spritecollide(
                player,
                stars,
                True
            ):

                player.jump_timer = 450
                score += 200

            # Швидкість

            if pygame.sprite.spritecollide(
                player,
                bolts,
                True
            ):

                player.speed_timer = 450
                score += 200

            # МЕЧ

            for sword in swords:

                hit_minions = pygame.sprite.spritecollide(
                    sword,
                    minions,
                    False
                )

                for enemy in hit_minions:

                    if enemy.take_hit():
                        score += 100

                    sword.kill()
                    break

                if (
                    boss
                    and sword.rect.colliderect(
                        boss.rect
                    )
                ):

                    if boss.take_hit(2):
                        score += 50

                    sword.kill()

                    if boss.hp <= 0:

                        boss = None
                        score += 1000

                        if len(crystals) == 0:
                            portal.activate()

            # БЛАСТЕР

            for bullet in bullets:

                hit_minions = pygame.sprite.spritecollide(
                    bullet,
                    minions,
                    False
                )

                for enemy in hit_minions:

                    if enemy.take_hit():
                        score += 100

                    bullet.kill()
                    break

                if (
                    boss
                    and bullet.rect.colliderect(
                        boss.rect
                    )
                ):

                    if boss.take_hit(1):
                        score += 50

                    bullet.kill()

                    if boss.hp <= 0:

                        boss = None
                        score += 1000

                        if len(crystals) == 0:
                            portal.activate()

            # Снаряди боса

            for bb in boss_bullets:

                if player.rect.colliderect(bb.rect):

                    bb.kill()
                    lose_life()
                    break

            # Дотик до ворогів

            for minion in minions:

                if player.rect.colliderect(
                    minion.rect
                ):

                    lose_life()
                    break

            if (
                boss
                and player.rect.colliderect(
                    boss.rect
                )
            ):

                lose_life()

            # Портал

            if player.rect.colliderect(
                portal.rect
            ):

                if (
                    len(crystals) == 0
                    and boss is None
                ):

                    current_level_idx += 1

                    (
                        player,
                        platforms,
                        minions,
                        boss,
                        crystals,
                        hearts,
                        stars,
                        bolts,
                        portal,
                        level_length,
                        total_crystals,
                        is_boss,
                        has_bonuses,
                        biome_type
                    ) = load_level(
                        current_level_idx,
                        player.jump_timer,
                        player.speed_timer
                    )

        # ==================== РИСУВАННЯ ====================

        if biome_type == "Зима":
            bg_color = (20, 25, 45)

        elif biome_type == "Пісок":
            bg_color = (50, 40, 20)

        elif biome_type == "Літо":
            bg_color = (20, 50, 30)

        else:
            bg_color = (10, 30, 60)

        screen.fill(bg_color)

        for p in snow_particles:

            p.update()

            pygame.draw.circle(
                screen,
                p.color,
                (
                    int(
                        p.x -
                        camera_x * 0.3
                    ) % SCREEN_WIDTH,
                    int(p.y)
                ),
                p.size
            )

        for platform in platforms:

            screen.blit(
                platform.image,
                (
                    platform.rect.x -
                    camera_x,
                    platform.rect.y
                )
            )

        screen.blit(
            portal.image,
            (
                portal.rect.x -
                camera_x,
                portal.rect.y
            )
        )

        for crystal in crystals:

            screen.blit(
                crystal.image,
                (
                    crystal.rect.x -
                    camera_x,
                    crystal.rect.y
                )
            )

        for heart in hearts:

            screen.blit(
                heart.image,
                (
                    heart.rect.x -
                    camera_x,
                    heart.rect.y
                )
            )

        for star in stars:

            screen.blit(
                star.image,
                (
                    star.rect.x -
                    camera_x,
                    star.rect.y
                )
            )

        for bolt in bolts:

            screen.blit(
                bolt.image,
                (
                    bolt.rect.x -
                    camera_x,
                    bolt.rect.y
                )
            )

        # Вороги

        for m in minions:

            # Вогняний ефект у Літі
            if biome_type == "Літо":

                pygame.draw.circle(
                    screen,
                    (255, 100, 0),
                    (
                        m.rect.centerx -
                        camera_x,
                        m.rect.centery
                    ),
                    22,
                    2
                )

            screen.blit(
                m.image,
                (
                    m.rect.x -
                    camera_x,
                    m.rect.y
                )
            )

            # Щит води

            if (
                biome_type == "Вода"
                and m.shield_hits > 0
            ):

                pygame.draw.circle(
                    screen,
                    (0, 191, 255),
                    (
                        m.rect.centerx -
                        camera_x,
                        m.rect.centery
                    ),
                    20,
                    2
                )

        # Бос

        if boss:

            screen.blit(
                boss.image,
                (
                    boss.rect.x -
                    camera_x,
                    boss.rect.y
                )
            )

            bar_width = 100
            bar_height = 10

            bar_x = (
                boss.rect.centerx -
                camera_x -
                bar_width // 2
            )

            bar_y = boss.rect.y - 18

            pygame.draw.rect(
                screen,
                (50, 50, 50),
                (
                    bar_x,
                    bar_y,
                    bar_width,
                    bar_height
                )
            )

            hp_width = int(
                bar_width *
                boss.hp /
                boss.max_hp
            )

            pygame.draw.rect(
                screen,
                (255, 0, 0),
                (
                    bar_x,
                    bar_y,
                    hp_width,
                    bar_height
                )
            )

            if boss.shield_hits > 0:

                shield_text = font_small.render(
                    f"Щит: {boss.shield_hits}/2",
                    True,
                    (0, 191, 255)
                )

                screen.blit(
                    shield_text,
                    (
                        bar_x,
                        bar_y - 20
                    )
                )

            boss_text = font_small.render(
                f"БОС: {boss.hp}/{boss.max_hp}",
                True,
                WHITE
            )

            screen.blit(
                boss_text,
                (
                    bar_x,
                    bar_y - 40
                )
            )

        # Гравець

        screen.blit(
            player.image,
            (
                player.rect.x -
                camera_x,
                player.rect.y
            )
        )

        # Мечі

        for sword in swords:

            screen.blit(
                sword.image,
                (
                    sword.rect.x -
                    camera_x,
                    sword.rect.y
                )
            )

        # Кулі

        for bullet in bullets:

            screen.blit(
                bullet.image,
                (
                    bullet.rect.x -
                    camera_x,
                    bullet.rect.y
                )
            )

        for bullet in boss_bullets:

            screen.blit(
                bullet.image,
                (
                    bullet.rect.x -
                    camera_x,
                    bullet.rect.y
                )
            )

        # HUD

        score_text = font_medium.render(
            f"Рахунок: {score}",
            True,
            WHITE
        )

        lives_text = font_medium.render(
            f"Життя: {lives}",
            True,
            (255, 69, 0)
        )

        level_text = font_medium.render(
            f"Рівень: {current_level_idx} "
            f"({biome_type})",
            True,
            (0, 255, 255)
        )

        crystals_text = font_medium.render(
            f"Кристали: "
            f"{len(crystals)}/{total_crystals}",
            True,
            (255, 215, 0)
        )

        hp_text = font_medium.render(
            f"HP: {player.hp}/{player.max_hp}",
            True,
            (255, 80, 80)
        )

        screen.blit(score_text, (20, 15))
        screen.blit(lives_text, (20, 45))
        screen.blit(level_text, (20, 75))
        screen.blit(crystals_text, (20, 105))
        screen.blit(hp_text, (20, 135))

        # Game Over

        if game_over:

            overlay = pygame.Surface(
                (
                    SCREEN_WIDTH,
                    SCREEN_HEIGHT
                ),
                pygame.SRCALPHA
            )

            overlay.fill(
                (0, 0, 0, 180)
            )

            screen.blit(
                overlay,
                (0, 0)
            )

            go_text = font_large.render(
                "ГРА ЗАВЕРШЕНА",
                True,
                (255, 50, 50)
            )

            score_text = font_medium.render(
                f"Ваш рахунок: {score}",
                True,
                WHITE
            )

            restart_text = font_small.render(
                "R - почати заново | M - меню",
                True,
                (0, 255, 127)
            )

            screen.blit(
                go_text,
                (
                    SCREEN_WIDTH // 2 -
                    go_text.get_width() // 2,
                    200
                )
            )

            screen.blit(
                score_text,
                (
                    SCREEN_WIDTH // 2 -
                    score_text.get_width() // 2,
                    265
                )
            )

            screen.blit(
                restart_text,
                (
                    SCREEN_WIDTH // 2 -
                    restart_text.get_width() // 2,
                    320
                )
            )

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":

    while True:
        main_menu()
        run_game() ти