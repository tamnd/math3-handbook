---
title: Ghi chú
source: content/N9-partial-differential-equations/01-examples-classification/notes.md
source_hash: "c3c2e83e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương trình đạo hàm riêng đi vào toán học cùng với dây rung. D'Alembert tìm ra phương trình sóng và nghiệm của nó dưới dạng hai sóng chạy, trong một bài viết của Viện Hàn lâm Berlin năm 1747 [@dalembert1747]. Fourier suy ra phương trình truyền nhiệt từ sự cân bằng nhiệt và định luật của ông cho thông lượng, rồi giải nó bằng chuỗi lượng giác, trong cuốn sách năm 1822 của ông [@fourier1822].

Năm 1842, Cauchy đã dùng chuỗi trội để chứng minh rằng một số bài toán giải tích có nghiệm giải tích [@cauchy1842]. Kovalevskaya, một học trò của Weierstrass, đã độc lập tìm ra định lý tổng quát. Bà công bố nó năm 1875 như một phần của luận án tiến sĩ [@kovalevskaya1875]. Bài báo dùng phương trình truyền nhiệt để chỉ ra rằng chuỗi hình thức có thể phân kỳ, như trong @prop:pcl-heat-diverges. Vậy mặt phải không đặc trưng. Cuốn sách của Cooke đi theo các bài báo của bà [@cooke1984].

Năm 1902, Hadamard đặt câu hỏi những bài toán nào của vật lý có đúng một nghiệm [@hadamard1902]. Các bài giảng của ông tại Yale chứa ví dụ của @prop:pcl-hadamard và lý thuyết đặc trưng cho các phương trình cấp $2$ [@hadamard1923]. Phương trình Lewy năm 1957 làm các chuyên gia bất ngờ, vì họ đã nghĩ rằng các phương trình tuyến tính trơn có nghiệm địa phương [@lewy1957].

## Đi tiếp từ đây

Chương 2 giải các phương trình cấp $1$ bằng các đường cong đặc trưng của chúng. Chương 3 và 4 xét phương trình Laplace, Chương 5 xét phương trình truyền nhiệt và Chương 6 xét phương trình sóng, và mỗi chương chứng minh rằng các bài toán của nó đặt chỉnh. Chương 11 trở lại với ký hiệu: biến đổi Fourier biến một toán tử vi phân hệ số hằng thành phép nhân với một đa thức.

## Sách khác

[@strauss2008, Chapter 1] suy ra các phương trình mẫu từ vật lý, và giới thiệu các bài toán đặt chỉnh và các loại phương trình. [@evans2010, Chapter 1] là một danh sách ngắn các phương trình quan trọng, và Mục 4.6 của cùng cuốn sách chứng minh định lý Cauchy-Kovalevskaya phi tuyến bằng chuỗi trội. [@john1982, Chapters 1 to 3] xét các đặc trưng, dạng chính tắc và định lý Holmgren. [@isakov2017] là một sách nghiên cứu về các bài toán đặt không chỉnh.

Mathlib không có định nghĩa loại của một phương trình. Nó có toán tử Laplace dưới tên `InnerProductSpace.laplacian`. Các ước lượng Cauchy là `Complex.norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le` [@mathlib2026]. Định lý Cauchy-Kovalevskaya chưa có trong Mathlib.
