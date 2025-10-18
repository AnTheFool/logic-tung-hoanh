# scenes/base_scene.py

class BaseScene:
    """
    Một lớp cơ sở (template) cho tất cả các "scene" (màn hình) trong game.
    Mỗi scene sẽ kế thừa từ lớp này.
    """
    def __init__(self, game_manager):
        self.game_manager = game_manager

    def handle_events(self, events):
        """
        Xử lý input của người dùng (bàn phím, chuột) cho scene này.
        """
        raise NotImplementedError("Hàm này phải được định nghĩa ở lớp con")

    def update(self):
        """
        Cập nhật logic của scene này (ví dụ: di chuyển đối tượng).
        """
        raise NotImplementedError("Hàm này phải được định nghĩa ở lớp con")

    def draw(self, screen):
        """
        Vẽ mọi thứ của scene này lên màn hình.
        """
        raise NotImplementedError("Hàm này phải được định nghĩa ở lớp con")