"""NEON DODGE — avoid falling blocks. Controls: arrows/A-D; R restart; Esc quit."""
import random, pygame
pygame.init()
W,H=640,720
s=pygame.display.set_mode((W,H)); pygame.display.set_caption("Neon Dodge")
clock=pygame.time.Clock(); font=pygame.font.SysFont(None,34); small=pygame.font.SysFont(None,24)
def reset():
    return pygame.Rect(W//2-22,H-90,44,44), [], 0, 0, False
player, blocks, score, spawn, over = reset()
running=True
while running:
    dt=clock.tick(60)/1000
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_ESCAPE: running=False
            if e.key==pygame.K_r: player,blocks,score,spawn,over=reset()
    keys=pygame.key.get_pressed()
    if not over:
        player.x += ((keys[pygame.K_RIGHT] or keys[pygame.K_d])-(keys[pygame.K_LEFT] or keys[pygame.K_a]))*360*dt
        player.clamp_ip(s.get_rect())
        spawn += dt
        if spawn>.45:
            spawn=0; blocks.append(pygame.Rect(random.randint(0,W-36),-40,random.randint(20,45),random.randint(25,55)))
        for b in blocks[:]:
            b.y += (220+score*2)*dt
            if b.top>H: blocks.remove(b); score+=1
            elif b.colliderect(player): over=True
    s.fill((8,12,30))
    for x in range(0,W,40): pygame.draw.line(s,(18,27,52),(x,0),(x,H))
    pygame.draw.rect(s,(52,245,220),player,border_radius=8)
    for b in blocks: pygame.draw.rect(s,(255,65,115),b,border_radius=5)
    s.blit(font.render(f"Score: {score}",True,(245,245,255)),(18,18))
    if over: s.blit(font.render("CRASHED! Press R to retry",True,(255,90,130)),(125,H//2))
    pygame.display.flip()
pygame.quit()
