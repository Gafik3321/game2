0,80), bn.collidepoint(mx,my))
            
        else:
            t1 = F_B.render(T("title1"), True, (255,255,255))
            t2 = F_B.render(T("title2"), True, (255,255,255))
            scr.blit(t1, (W//2 - t1.get_width()//2, sc(40)))
            scr.blit(t2, (W//2 - t2.get_width()//2, sc(40) + t1.get_height()))
            bw = int(W*0.4); bh = sc(55); bx = W//2 - bw//2
            b1 = pygame.Rect(bx, sc(160), bw, bh)
            b2 = pygame.Rect(bx, sc(160) + bh + sc(12), bw, bh)
            b3 = pygame.Rect(bx, sc(160) + 2*(bh+sc(12)), bw, bh)
            b4 = pygame.Rect(bx, sc(160) + 3*(bh+sc(12)), bw, bh)
            b5 = pygame.Rect(bx, sc(160) + 4*(bh+sc(12)), bw, bh)
            b6 = pygame.Rect(bx, sc(160) + 5*(bh+sc(12)), bw, bh)
            btn(b1, T("play"), (50,200,80), b1.collidepoint(mx,my))
            btn(b2, T("shop"), (50,120,255), b2.collidepoint(mx,my))
            btn(b3, T("promo"), (150,50,255), b3.collidepoint(mx,my))
            btn(b4, T("stats"), (255,140,0), b4.collidepoint(mx,my))
            btn(b5, f"{T('lang')}: {'EN' if lang=='en' else 'RU'}", (100,100,100), b5.collidepoint(mx,my))
            btn(b6, T("exit"), (220,60,60), b6.collidepoint(mx,my))
            info_txt = F_S.render(f"{T('lvl')}: {lvl} | $: {m}", True, (255,255,255))
            scr.blit(info_txt, (sc(20), sc(15)))

        for e in pygame.event.get():
            if e.type == pygame.QUIT: save_game(); pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                snd_click.play()
                if st == 0:
                    if b_en.collidepoint(e.pos): lang = "en"; st = 1; save_game()
                    if b_ru.collidepoint(e.pos): lang = "ru"; st = 1; save_game()
                elif st in (1, 2, 3):
                    if bn.collidepoint(e.pos):
                        st += 1
                        if st > 3: tut = True; save_game()
                else:
                    if b1.collidepoint(e.pos): play()
                    if b2.collidepoint(e.pos): shop()
                    if b3.collidepoint(e.pos): promo()
                    if b4.collidepoint(e.pos): stats()
                    if b5.collidepoint(e.pos):
                        lang = "ru" if lang == "en" else "en"
                        save_game()
                    if b6.collidepoint(e.pos): 
                        save_game()
                        pygame.quit()
                        sys.exit()
        pygame.display.flip(); clk.tick(60)

if __name__ == "__main__":
    main()