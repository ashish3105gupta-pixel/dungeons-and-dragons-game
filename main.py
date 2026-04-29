        fill = health_bar.copy()
        fill.width = int(health_bar.width * (self.hero.health / self.hero.max_health))
        pygame.draw.rect(self.screen, (210, 65, 65), fill, border_radius=7)
        pygame.draw.rect(self.screen, (250, 246, 240), health_bar, width=1, border_radius=7)
        draw_text(self.screen, self.small_font, f"HP {self.hero.health}/{self.hero.max_health}", body_color, (health_bar.right + 12, health_bar.y - 5))

        portal_text = "Unlocked" if self.portal_unlocked() else "Locked"
        boss_text = "Alive" if self.boss_alive() else "Down"
        sigil_text = "Yes" if self.sigil_collected else "No"
        draw_text_right(self.screen, self.small_font, f"Sigil: {sigil_text}", body_color, (right_x, 18))
        draw_text_right(self.screen, self.small_font, f"Portal: {portal_text}", body_color, (right_x, 42))
        draw_text_right(self.screen, self.small_font, f"Boss: {boss_text}", body_color, (right_x, 66))
        draw_text_right(self.screen, self.small_font, f"Dragons left: {len(self.dragons)}", body_color, (right_x, 90))
        draw_text_right(self.screen, self.small_font, f"Time {self.elapsed_run_time:05.1f}s", muted_color, (right_x, 118))

        y = SCREEN_HEIGHT - 96
        for line in list(self.messages)[:3]:
            draw_text(self.screen, self.small_font, f"> {line}", (198, 235, 208), (24, y))
            y += 24

        controls_text = "WASD move   SPACE slash   ENTER restart"
        summary = f"Sigils {self.total_sigils_collected}/3   Dragons slain {self.total_dragons_defeated}"
        draw_text_right(self.screen, self.small_font, controls_text, muted_color, (SCREEN_WIDTH - 24, SCREEN_HEIGHT - 64))
        draw_text_right(self.screen, self.small_font, summary, muted_color, (SCREEN_WIDTH - 24, SCREEN_HEIGHT - 38))

    def draw_overlay(self, title: str, subtitle: str) -> None:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((5, 6, 10, 166))
        self.screen.blit(overlay, (0, 0))
        draw_text(self.screen, self.title_font, title, (247, 232, 192), (SCREEN_WIDTH / 2 - 160, 230))
        draw_text(self.screen, self.subtitle_font, subtitle, (167, 212, 227), (SCREEN_WIDTH / 2 - 210, 300))
        draw_text(self.screen, self.small_font, "Press ENTER to restart the run.", (235, 225, 210), (SCREEN_WIDTH / 2 - 122, 362))

    def draw_world(self) -> None:
        if not self.current_level:
            return
        view_rect = pygame.Rect(int(self.camera.x), int(self.camera.y), SCREEN_WIDTH, SCREEN_HEIGHT)
        self.screen.blit(self.level_background, (0, 0), area=view_rect)

        mist = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        mist_color = self.current_level.palette["mist"]
        for ring in range(3):
            alpha = 24 - ring * 6
            pygame.draw.ellipse(
                mist,
                (*mist_color, alpha),
                pygame.Rect(80 + ring * 50, 30 + ring * 30, SCREEN_WIDTH - (160 + ring * 100), SCREEN_HEIGHT - (90 + ring * 60)),
                width=80,
            )
        self.screen.blit(mist, (0, 0))

        for torch in self.torches:
            self.draw_torch(torch)
        for wall in self.walls:
            self.draw_wall(wall)
        self.draw_sigil()
        self.draw_portal()

        for dragon in self.dragons:
            dragon.draw(self.screen, self.camera, self.time_value)
        self.hero.draw(self.screen, self.camera, self.time_value)
        for fireball in self.fireballs:
            fireball.draw(self.screen, self.camera, self.time_value)
        for particle in self.particles:
            particle.draw(self.screen, self.camera)
        self.draw_hud()

    def render(self) -> None:
        self.screen.fill((0, 0, 0))
        if self.state == "menu":
            self.draw_menu()
        else:
            self.draw_world()
            if self.state == "transition":
                self.draw_overlay("Descending Deeper", "Brace for the next chamber.")
            elif self.state == "victory":
                self.draw_overlay("Treasure Secured", "The dragons are broken and the vault is yours.")
            elif self.state == "game_over":
                self.draw_overlay("Run Lost", "The dungeon still stands. Gather yourself and charge again.")

        pygame.display.flip()

    def smoke_test_keys(self, frame: int) -> set[int]:
        keys: set[int] = set()
        cycle = frame % 180
        if cycle < 40:
            keys.add(pygame.K_d)
        elif cycle < 80:
            keys.add(pygame.K_w)
        elif cycle < 120:
            keys.add(pygame.K_d)
            keys.add(pygame.K_w)
        elif cycle < 150:
            keys.add(pygame.K_SPACE)
        else:
            keys.add(pygame.K_s)
        return keys

    def handle_global_keydown(self, event: pygame.event.Event) -> None:
        if event.key == pygame.K_ESCAPE:
            if self.state == "menu":
                self.running = False
            else:
                self.state = "menu"
                self.log("Returned to deployment screen.")

        if event.key == pygame.K_RETURN:
            if self.state == "menu":
                self.start_run()
            elif self.state in {"victory", "game_over"}:
                self.start_run()

    def run(self) -> None:
        if self.smoke_test:
            self.start_run()

        frame = 0
        while self.running:
            dt = min(0.05, self.clock.tick(FPS) / 1000.0)
            self.time_value += dt

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    self.handle_global_keydown(event)

            pressed: object = self.smoke_test_keys(frame) if self.smoke_test else pygame.key.get_pressed()

            if self.state == "menu":
                self.boot_characters = min(
                    sum(len(line) for line in self.boot_script) + len(self.boot_script),
                    self.boot_characters + dt * 55.0,
                )
            elif self.state == "playing":
                self.update_playing(dt, pressed)
            elif self.state == "transition":
                self.update_transition(dt)

            self.render()

            if self.smoke_test:
                frame += 1
                if frame >= 360:
                    break

        pygame.quit()


def main() -> None:
    parser = argparse.ArgumentParser(description="Standalone 2D dungeon game with animated hero and dragons.")
    parser.add_argument("--smoke-test", action="store_true", help="Run a short headless rendering check and exit.")
    args = parser.parse_args()

    print("Dungeon Command booting...")
    print("Controls: WASD move | SPACE attack | ENTER start/restart | ESC menu/quit")

    game = DungeonGame(smoke_test=args.smoke_test)
    game.run()

    if args.smoke_test:
        print("Smoke test passed.")


if __name__ == "__main__":
    main()