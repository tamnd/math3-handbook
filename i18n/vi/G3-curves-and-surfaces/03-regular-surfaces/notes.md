---
title: Ghi chú
source: content/G3-curves-and-surfaces/03-regular-surfaces/notes.md
source_hash: "b298bcb4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1827 của Gauss về các mặt cong là khởi điểm của chương này [@gauss1827]. Trong Mục 3, ông giới hạn việc nghiên cứu vào các điểm tại đó mặt có mặt phẳng tiếp xúc, và ông nêu đỉnh của một mặt nón là một điểm tại đó điều này không còn đúng. Trong Mục 4, ông mô tả một mặt theo ba cách: bởi một phương trình $W = 0$, bởi các tọa độ là hàm của hai biến $p$ và $q$, và bởi $z$ là hàm của $x$ và $y$. Đó là các tập mức, các bản đồ và các đồ thị của chương này. Với mỗi cách, ông tìm pháp tuyến, là $\pm\nabla W/\lVert \nabla W \rVert$, từ $\mathbf{x}_p \times \mathbf{x}_q$, và là $\pm(-z_x, -z_y, 1)/\sqrt{1 + z_x^2 + z_y^2}$. Trong Mục 5, ông chọn pháp tuyến hướng ra ngoài bằng dấu của một định thức (@exr:rsf-gauss-tangent, @exr:rsf-gauss-orientation). Gauss làm việc với từng cách mô tả một và không hỏi hai cách mô tả khớp với nhau thế nào.

Định nghĩa mặt chính quy bằng một tập bản đồ, với các điều kiện của @def:rsf-regular-surface, là dạng của định nghĩa đa tạp cho các mặt trong không gian. Chúng tôi theo do Carmo [@docarmo2016, Section 2-2]. Hans Samelson chứng minh năm 1969 rằng một siêu mặt compact của $\mathbb{R}^n$ là định hướng được [@samelson1969], nên một mặt chính quy compact trong $\mathbb{R}^3$ không thể giống dải Möbius.

## Hướng phát triển

Chương 4 đo độ dài, góc và diện tích trên một mặt chính quy bằng dạng cơ bản thứ nhất, là tích trong thu hẹp lên $T_{\mathbf{p}}S$. Chương 5 biến trường pháp tuyến đơn vị của @sec:rsf-orientation thành ánh xạ Gauss $\mathbf{N} \colon S \to S^2$, và vi phân của nó thành toán tử hình dạng. Chương 6 định nghĩa độ cong Gauss là định thức của toán tử hình dạng, không phụ thuộc vào cách chọn pháp tuyến. Các định lý toàn cục của Chương 10 cần các mặt compact định hướng được, và Chương 11 trở lại với mặt dây xích, mặt đinh ốc và mặt Enneper như các mặt cực tiểu. Cuốn sách về đa tạp thay tập $S \subseteq \mathbb{R}^3$ bằng một không gian có tập bản đồ và không có không gian bao quanh.

## Sách khác

[@docarmo2016, Sections 2-2 to 2-6] định nghĩa mặt chính quy, chứng minh định lý đổi tham số, định nghĩa mặt phẳng tiếp xúc và vi phân, và xét định hướng. Chứng minh định lý đổi tham số ở đó cũng mở rộng nghịch đảo của một bản đồ thành một ánh xạ trơn trên một tập mở của $\mathbb{R}^3$, như trong @lem:rsf-smooth-inverse. [@pressley2010, Chapters 4 and 5] định nghĩa mặt trơn bằng các tập bản đồ gồm các mảnh mặt chấp nhận được và xét mặt kẻ, mặt tròn xoay và tính định hướng được với nhiều ví dụ. Mathlib có định lý hàm ngược và định lý hàm ẩn, và mặt cầu dưới dạng `Metric.sphere`. Nó không có mặt chính quy trong $\mathbb{R}^3$, nhưng có đa tạp với tập bản đồ [@mathlib2026].
