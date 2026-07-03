class Node:
    """
    Đại diện cho một nút (chủ đề/khái niệm) trong Mindmap.
    Mỗi nút có một tiêu đề và một danh sách các nút con.
    """
    def __init__(self, title, description=None):
        self.title = title
        self.description = description
        self.children = []

    def add_child(self, child_node):
        """Thêm một nút con vào nút hiện tại."""
        if not isinstance(child_node, Node):
            raise TypeError("Child must be an instance of Node.")
        self.children.append(child_node)

    def __repr__(self):
        return f"Node('{self.title}')"

class Mindmap:
    """
    Quản lý cấu trúc của toàn bộ Mindmap.
    Có một nút gốc (chủ đề trung tâm) và các phương thức để thêm, tìm và hiển thị các chủ đề.
    """
    def __init__(self, central_topic_title, central_topic_description=None):
        self.root = Node(central_topic_title, central_topic_description)

    def _find_node(self, title, start_node=None):
        """
        Tìm kiếm một nút theo tiêu đề trong Mindmap bằng BFS (Breadth-First Search).
        Trả về nút nếu tìm thấy, ngược lại trả về None.
        """
        if start_node is None:
            start_node = self.root

        queue = [start_node]
        visited = set()

        while queue:
            current_node = queue.pop(0)
            if current_node.title == title:
                return current_node
            visited.add(current_node)
            for child in current_node.children:
                if child not in visited:
                    queue.append(child)
        return None

    def add_topic(self, parent_title, new_topic_title, new_topic_description=None):
        """
        Thêm một chủ đề mới làm con của một chủ đề hiện có.
        parent_title: Tiêu đề của chủ đề cha.
        new_topic_title: Tiêu đề của chủ đề mới.
        new_topic_description: Mô tả tùy chọn của chủ đề mới.
        """
        parent_node = self._find_node(parent_title)
        if parent_node:
            new_node = Node(new_topic_title, new_topic_description)
            parent_node.add_child(new_node)
            print(f"Đã thêm '{new_topic_title}' vào '{parent_title}'.")
        else:
            print(f"Lỗi: Không tìm thấy chủ đề cha '{parent_title}'.")

    def display_map(self):
        """
        Hiển thị toàn bộ Mindmap dưới dạng văn bản có phân cấp.
        """
        print("\n--- CẤU TRÚC MINDMAP ---")
        self._print_node(self.root, 0)
        print("-------------------------")

    def _print_node(self, node, level):
        """
        Hàm đệ quy để in từng nút và các nút con của nó với thụt lề thích hợp.
        """
        indent = "  " * level
        prefix = "- " if level > 0 else ""
        print(f"{indent}{prefix}{node.title}")
        if node.description:
            print(f"{indent}  (Mô tả: {node.description})")
        for child in node.children:
            self._print_node(child, level + 1)

# --- Ví dụ sử dụng --- #
if __name__ == "__main__":
    # 1. Khởi tạo Mindmap với chủ đề trung tâm
    my_mindmap = Mindmap(
        "HỆ THỐNG KIẾN THỨC: PYTHON CƠ BẢN",
        "Tổng quan về các khái niệm nền tảng trong lập trình Python."
    )

    # 2. Thêm các nhánh chính
    my_mindmap.add_topic("HỆ THỐNG KIẾN THỨC: PYTHON CƠ BẢN", "1. Giới thiệu Python", "Lịch sử, đặc điểm và ứng dụng của Python.")
    my_mindmap.add_topic("HỆ THỐNG KIẾN THỨC: PYTHON CƠ BẢN", "2. Cấu trúc dữ liệu cơ bản", "Các loại dữ liệu có sẵn trong Python.")
    my_mindmap.add_topic("HỆ THỐNG KIẾN THỨC: PYTHON CƠ BẢN", "3. Cấu trúc điều khiển", "Điều kiện và vòng lặp.")
    my_mindmap.add_topic("HỆ THỐNG KIẾN THỨC: PYTHON CƠ BẢN", "4. Hàm và Module", "Tổ chức mã nguồn và tái sử dụng.")
    my_mindmap.add_topic("HỆ THỐNG KIẾN THỨC: PYTHON CƠ BẢN", "5. Lập trình hướng đối tượng (OOP)", "Khái niệm cơ bản về Class và Object.")

    # 3. Thêm các nhánh con cho "1. Giới thiệu Python"
    my_mindmap.add_topic("1. Giới thiệu Python", "Cài đặt Python", "Hướng dẫn cài đặt Python và môi trường phát triển.")
    my_mindmap.add_topic("1. Giới thiệu Python", "Chương trình 'Hello World' đầu tiên", "Ví dụ cơ bản.")

    # 4. Thêm các nhánh con cho "2. Cấu trúc dữ liệu cơ bản"
    my_mindmap.add_topic("2. Cấu trúc dữ liệu cơ bản", "Số (Numbers)", "Số nguyên, số thực, số phức.")
    my_mindmap.add_topic("2. Cấu trúc dữ liệu cơ bản", "Chuỗi (Strings)", "Xử lý văn bản, định dạng chuỗi.")
    my_mindmap.add_topic("2. Cấu trúc dữ liệu cơ bản", "List", "Danh sách có thứ tự, có thể thay đổi.")
    my_mindmap.add_topic("2. Cấu trúc dữ liệu cơ bản", "Tuple", "Danh sách có thứ tự, không thể thay đổi.")
    my_mindmap.add_topic("2. Cấu trúc dữ liệu cơ bản", "Set", "Tập hợp không có thứ tự, không có phần tử trùng lặp.")
    my_mindmap.add_topic("2. Cấu trúc dữ liệu cơ bản", "Dictionary", "Ánh xạ khóa-giá trị.")

    # 5. Thêm các nhánh con cho "3. Cấu trúc điều khiển"
    my_mindmap.add_topic("3. Cấu trúc điều khiển", "Câu lệnh điều kiện (if/elif/else)", "Rẽ nhánh dựa trên điều kiện.")
    my_mindmap.add_topic("3. Cấu trúc điều khiển", "Vòng lặp (for/while)", "Lặp lại các tác vụ.")
    my_mindmap.add_topic("Vòng lặp (for/while)", "Break và Continue", "Điều khiển luồng vòng lặp.")

    # 6. Thêm các nhánh con cho "4. Hàm và Module"
    my_mindmap.add_topic("4. Hàm và Module", "Định nghĩa và gọi hàm", "Tạo và sử dụng các khối mã tái sử dụng.")
    my_mindmap.add_topic("4. Hàm và Module", "Tham số và giá trị trả về", "Truyền dữ liệu vào và ra khỏi hàm.")
    my_mindmap.add_topic("4. Hàm và Module", "Phạm vi biến (Scope)", "Biến cục bộ và biến toàn cục.")
    my_mindmap.add_topic("4. Hàm và Module", "Module và Package", "Tổ chức mã nguồn lớn.")

    # 7. Thêm các nhánh con cho "5. Lập trình hướng đối tượng (OOP)"
    my_mindmap.add_topic("5. Lập trình hướng đối tượng (OOP)", "Class và Object", "Định nghĩa blueprint và tạo thể hiện.")
    my_mindmap.add_topic("5. Lập trình hướng đối tượng (OOP)", "Thuộc tính và Phương thức", "Dữ liệu và hành vi của đối tượng.")
    my_mindmap.add_topic("5. Lập trình hướng đối tượng (OOP)", "Kế thừa (Inheritance)", "Tái sử dụng mã nguồn.")

    # 8. Hiển thị Mindmap
    my_mindmap.display_map()

    # Ví dụ về việc thêm vào một chủ đề không tồn tại
    my_mindmap.add_topic("Chủ đề không tồn tại", "Một chủ đề mới", "Mô tả.")