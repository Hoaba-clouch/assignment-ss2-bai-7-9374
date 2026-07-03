# Bài tập: Hệ thống kiến thức Mindmap (Phiên bản Text-based)

## Giới thiệu
Bài tập này mô phỏng việc hệ thống lại kiến thức dưới dạng Mindmap. Thay vì sử dụng các công cụ đồ họa chuyên dụng như Xmind, dự án này cung cấp một chương trình Python đơn giản để tổ chức thông tin theo cấu trúc cây (tree structure) tương tự như một Mindmap. Mục tiêu là giúp người dùng tổ chức các chủ đề, nhánh chính và nhánh con của một buổi học hoặc một lĩnh vực kiến thức cụ thể.

Chương trình tạo ra một Mindmap dựa trên văn bản, hiển thị mối quan hệ phân cấp giữa các chủ đề một cách rõ ràng.

## Chức năng chính
*   **Tạo chủ đề trung tâm**: Đặt chủ đề cốt lõi của Mindmap.
*   **Thêm nhánh và nhánh con**: Cho phép thêm các chủ đề phụ và chi tiết hóa chúng thành các nhánh con.
*   **Hiển thị Mindmap**: In ra cấu trúc Mindmap dưới dạng văn bản có phân cấp, dễ đọc.

## Hướng dẫn chạy chương trình
Để chạy chương trình này, bạn cần có Python 3 đã được cài đặt trên hệ thống của mình.

1.  **Lưu file**: Lưu mã nguồn `main.py` vào một thư mục trên máy tính của bạn.
2.  **Mở Terminal/Command Prompt**: Điều hướng đến thư mục chứa file `main.py`.
3.  **Chạy chương trình**: Thực thi lệnh sau:
    ```bash
    python main.py
    ```

Chương trình sẽ tự động tạo một Mindmap ví dụ về "Python Cơ Bản" và hiển thị cấu trúc của nó trên màn hình console.

## Cấu trúc dự án
*   `main.py`: Chứa mã nguồn chính để tạo và quản lý Mindmap.
*   `README.md`: File hướng dẫn và giới thiệu về dự án này.