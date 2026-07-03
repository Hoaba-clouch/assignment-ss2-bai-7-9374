# Bài tập: Hệ thống kiến thức Mindmap

## 1. Giới thiệu

Bài tập này yêu cầu sinh viên hệ thống lại kiến thức của một buổi học cụ thể bằng cách sử dụng Mindmap. Mục tiêu là giúp sinh viên hiểu rõ tổng quan đến chi tiết của buổi học, cũng như rèn luyện kỹ năng phân tích, tổng hợp và cấu trúc thông tin.

Mặc dù việc tạo Mindmap trực quan thường được thực hiện bằng các công cụ chuyên dụng như XMind, MindManager hoặc Draw.io, dự án Python này cung cấp một cách tiếp cận để **biểu diễn cấu trúc phân cấp của một Mindmap dưới dạng văn bản** trong môi trường console. Nó minh họa cách các chủ đề và chủ đề con có thể được tổ chức và hiển thị theo một cấu trúc cây.

## 2. Chức năng của chương trình Python

Chương trình `main.py` này có hai chức năng chính:

1.  **Hiển thị Mindmap mẫu:** Tự động tạo và in ra một cấu trúc Mindmap ví dụ về chính bài tập "Hệ thống kiến thức Mindmap" này. Cấu trúc này được định nghĩa sẵn trong mã nguồn để minh họa cách một Mindmap có thể được xây dựng và hiển thị.
2.  **Tạo Mindmap đơn giản tương tác:** Cho phép người dùng nhập vào một chủ đề chính và sau đó thêm các chủ đề con (ở cấp độ đầu tiên) thông qua giao diện dòng lệnh đơn giản. Sau khi hoàn thành, chương trình sẽ in ra cấu trúc Mindmap đã tạo.

Chương trình sử dụng một lớp `MindmapNode` để đại diện cho mỗi nút (chủ đề/chủ đề con) trong Mindmap, bao gồm tiêu đề và danh sách các nút con.

## 3. Hướng dẫn chạy chương trình

Để chạy chương trình này, bạn cần có Python 3 đã được cài đặt trên máy tính của mình.

1.  **Lưu file:** Lưu nội dung của `main.py` vào một file có tên `main.py` trong một thư mục bất kỳ.
2.  **Mở Terminal/Command Prompt:** Điều hướng đến thư mục chứa file `main.py`.
3.  **Chạy chương trình:** Thực thi lệnh sau:

    ```bash
    python main.py
    ```

4.  **Tương tác:**
    *   Chương trình sẽ tự động hiển thị cấu trúc Mindmap mẫu.
    *   Sau đó, nó sẽ yêu cầu bạn nhập "chủ đề chính" cho Mindmap của riêng bạn.
    *   Tiếp theo, bạn có thể nhập các "chủ đề con". Nhập `q` (hoặc `Q`) và nhấn Enter để dừng việc thêm chủ đề con và hiển thị Mindmap của bạn.

**Lưu ý:** Chương trình này chỉ mang tính chất minh họa cấu trúc dữ liệu và hiển thị Mindmap dưới dạng văn bản. Để tạo Mindmap trực quan và đầy đủ tính năng, bạn nên sử dụng các công cụ chuyên dụng như XMind, FreeMind, MindMeister, hoặc thậm chí là các công cụ vẽ như Draw.io hay Miro.
