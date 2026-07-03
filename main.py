class MindmapNode:
    def __init__(self, title, description=""):
        self.title = title
        self.description = description
        self.children = []

    def add_child(self, child_node):
        if isinstance(child_node, MindmapNode):
            self.children.append(child_node)
        else:
            raise TypeError("Child must be a MindmapNode instance.")

    def __str__(self):
        return f"{self.title}"

    def __repr__(self):
        return f"MindmapNode(title='{self.title}')"

def print_mindmap(node, level=0):
    indent = "  " * level
    print(f"{indent}- {node.title}")
    if node.description:
        print(f"{indent}  (Mô tả: {node.description})")
    for child in node.children:
        print_mindmap(child, level + 1)

def build_example_mindmap():
    # Main topic
    root = MindmapNode("Hệ thống kiến thức Mindmap", "Tổng quan về buổi học và cách hệ thống kiến thức")

    # Mục tiêu
    muc_tieu = MindmapNode("1. Mục tiêu", "Hiểu được tổng quan đến chi tiết của buổi học")
    muc_tieu.add_child(MindmapNode("Mục tiêu chính", "Phân tích, tổng hợp và cấu trúc lại thông tin."))
    muc_tieu.add_child(MindmapNode("Lợi ích", "Ghi nhớ tốt hơn, tư duy sáng tạo, lập kế hoạch hiệu quả."))
    root.add_child(muc_tieu)

    # Mô tả
    mo_ta = MindmapNode("2. Mô tả bài tập", "Sinh viên tự hệ thống kiến thức của session bằng Mindmap")
    mo_ta.add_child(MindmapNode("Công cụ gợi ý", "Xmind, MindManager, FreeMind, draw.io (hoặc giấy bút)"))
    mo_ta.add_child(MindmapNode("Nội dung", "Kiến thức trọng tâm của buổi học, các khái niệm, ví dụ."))
    root.add_child(mo_ta)

    # Đánh giá
    danh_gia = MindmapNode("3. Đánh giá", "Cách nộp bài và hoàn thành yêu cầu")
    danh_gia.add_child(MindmapNode("Yêu cầu 1", "Đưa mã nguồn lên GitHub"))
    danh_gia.add_child(MindmapNode("Yêu cầu 2", "Dán link repository lên hệ thống nộp bài"))
    root.add_child(danh_gia)

    return root

if __name__ == "__main__":
    print("----------------------------------------")
    print("HỆ THỐNG KIẾN THỨC MINDMAP (Phiên bản text)")
    print("----------------------------------------")

    # Build and print a predefined mindmap
    print("\n--- Cấu trúc Mindmap mẫu về bài tập này ---")
    example_mindmap = build_example_mindmap()
    print_mindmap(example_mindmap)

    print("\n----------------------------------------")
    print("Tạo Mindmap của riêng bạn (đơn giản)")
    print("----------------------------------------")

    main_topic_title = input("Nhập chủ đề chính của Mindmap: ")
    user_mindmap_root = MindmapNode(main_topic_title)

    while True:
        sub_topic_title = input("Nhập chủ đề con (hoặc 'q' để thoát): ")
        if sub_topic_title.lower() == 'q':
            break
        user_mindmap_root.add_child(MindmapNode(sub_topic_title))
        print(f"Đã thêm '{sub_topic_title}' vào '{main_topic_title}'.")

    print("\n--- Mindmap của bạn ---")
    print_mindmap(user_mindmap_root)
    print("----------------------------------------")
    print("Hoàn thành. Hãy sử dụng các công cụ chuyên nghiệp (XMind, v.v.)")
    print("để tạo Mindmap trực quan và chi tiết hơn.")
