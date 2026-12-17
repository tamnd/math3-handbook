---
title: "Độ cong Gauss và độ cong trung bình"
source: content/G3-curves-and-surfaces/06-gauss-curvature/index.md
source_hash: "64920aa4"
translator: agent
reviewed_by: ""
---

Toán tử hình dạng của Chương 5 là một ánh xạ tự liên hợp của mỗi mặt phẳng tiếp xúc. Hai trị riêng của nó, các độ cong chính, mô tả độ uốn của mặt theo hai hướng. Hai hàm đối xứng của chúng thường hữu ích hơn chính cặp đó: [[determinant|định thức]] $K = k_1k_2$ và một nửa [[trace|vết]] $H = (k_1 + k_2)/2$. Chúng trơn ở những chỗ mà các độ cong chính không trơn, và dấu của chúng cho biết hình dạng của mặt gần một điểm. @fig:gcv-opening cho thấy một chỗ phồng có phần chỏm với $K > 0$ và phần chân với $K < 0$.

::: figure fig:gcv-opening {fig=g3-gcv-opening width=0.75}
Chỗ phồng $z = 1.8\,e^{-x^2 - y^2}$. Hai màu cho thấy dấu của độ cong Gauss. Trên phần chỏm nó dương và các điểm là eliptic. Trên phần chân nó âm và các điểm là hyperbolic. Trên đường tròn nơi hai phần gặp nhau (nét đậm) $K = 0$, và các điểm là parabolic.
:::

Số $K$ là độ cong Gauss và $H$ là độ cong trung bình. Gauss định nghĩa $K$ theo một cách khác, là tỉ số giữa diện tích mà các pháp tuyến quét trên mặt cầu đơn vị và diện tích trên mặt. Chương này chứng minh rằng hai định nghĩa trùng nhau. Độ cong trung bình đo diện tích của một mặt thay đổi thế nào khi mặt di chuyển dọc theo các pháp tuyến của nó, và công thức Steiner cho các mặt song song làm điều này trở nên chính xác. Mục cuối định nghĩa cả hai độ cong cho một lưới tam giác, là cách máy tính lưu trữ một mặt, và đo xem chúng xấp xỉ các độ cong trơn tốt đến đâu.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa độ cong Gauss và độ cong trung bình, tính chúng trong một bản đồ từ hai dạng cơ bản, và tìm các độ cong chính từ chúng;
- tính $K$ và $H$ cho các đồ thị và cho các mặt tròn xoay, và dùng dấu của $K$ để mô tả mặt gần một điểm;
- chứng minh rằng $K$ là giới hạn của tỉ số giữa diện tích của ảnh Gauss và diện tích, và tính các độ cong toàn phần;
- chứng minh rằng mỗi mặt compact có một điểm eliptic, và suy ra rằng không có mặt compact nào có $K \le 0$ hoặc $H = 0$ tại mọi điểm;
- tính các độ cong của một mặt song song và dùng công thức Steiner cho diện tích và thể tích của một ống;
- tính khuyết góc và công thức cotang trên một lưới tam giác, và đo tốc độ hội tụ của chúng.

## Kiến thức cần có

Bạn cần toán tử hình dạng (@def:gmap-shape-operator), dạng cơ bản thứ hai (@def:gmap-second-form), các độ cong chính (@def:gmap-principal-curvatures) và các công thức của @eq:gmap-det-trace từ Chương 5, và diện tích của một miền (@def:ffm-area) từ Chương 4. Từ N2 bạn cần [[hessian-matrix|ma trận Hesse]] cùng tiêu chuẩn đạo hàm cấp hai (@thm:second-derivative-test-rn), các [[compact-set|tập compact]] cùng định lý giá trị lớn nhất và nhỏ nhất (@thm:extreme-value-rn) và định lý đổi biến (@thm:change-of-variables). Từ A1 bạn cần [[determinant|định thức]], [[trace|vết]] và [[characteristic-polynomial|đa thức đặc trưng]] của một ma trận $2 \times 2$.
