"""Hàng chờ phát nhạc: danh sách liên kết đơn, mỗi node giữ một chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PlayQueue:
    def __init__(self):
        self.head = None    # bài sẽ phát tiếp theo
        self.tail = None    # bài cuối hàng chờ
        self.size = 0       # số bài đang chờ
        self._codes = set() 

    def add_song(self, code, title):
        """Thêm một bài vào cuối hàng chờ. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()

        if code in self._codes:
            return f"Bài {code} đã có trong hàng chờ."

        song = f"{code} - {title}"
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self._codes.add(code)
        self.size += 1

        return f"Đã thêm: {song}"

    def play_next(self):
        """Lấy bài ở đầu hàng chờ ra để phát. Trả về thông báo (xem đề, mục 2.2)."""
        if self.head is None:
            return "Hàng chờ đang trống, không có bài để phát."

        song = self.head.value
        code = song.split(" - ", 1)[0]

        self.head = self.head.next

        if self.head is None:
            self.tail = None

        self._codes.remove(code)
        self.size -= 1

        return f"Đang phát: {song}"

    def remove_song(self, code):
        """Bỏ bài có mã code khỏi hàng chờ. Trả về thông báo (xem đề, mục 2.3)."""
        code = code.strip().upper()
        previous = None
        current = self.head

        while current is not None:
            current_code = current.value.split(" - ", 1)[0]

            if current_code == code:
                break

            previous = current
            current = current.next

        if current is None:
            return f"Không tìm thấy bài {code} trong hàng chờ."

        song = current.value

        if previous is None:
            self.head = current.next
        else:
            previous.next = current.next

        if current is self.tail:
            self.tail = previous

        if self.head is None:
            self.tail = None

        self._codes.remove(code)
        self.size -= 1

        return f"Đã bỏ: {song}"

    def to_lines(self):
        """Trả về list các dòng hiển thị hàng chờ (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Hàng chờ đang trống."]

        lines = []
        current = self.head
        index = 1

        while current is not None:
            lines.append(f"{index}. {current.value}")
            current = current.next
            index += 1

        return lines


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)
