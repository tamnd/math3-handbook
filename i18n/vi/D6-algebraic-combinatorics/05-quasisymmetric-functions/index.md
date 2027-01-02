---
title: "Hàm tựa đối xứng và P-phân hoạch"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/index.md
source_hash: "20cdd4a9"
translator: agent
reviewed_by: ""
---

Một hàm đối xứng không thay đổi khi ta hoán vị các biến. Một hàm tựa đối xứng có một tính chất yếu hơn. Hai đơn thức có cùng hệ số nếu các số mũ khác 0 của chúng xuất hiện theo cùng một thứ tự. Các hàm như vậy đếm các ánh xạ từ một tập sắp thứ tự vào tập các số nguyên, tăng dọc theo thứ tự. Chúng cũng tách mỗi hàm Schur lệch thành các mảnh, mỗi mảnh ứng với một bảng Young chuẩn. Chương này dùng các mảnh đó để đếm các bảng Young chuẩn theo các điểm giảm và chỉ số chính của chúng, và để đếm các cách tô màu đúng của một đồ thị. @fig:qsym-pieces cho một trường hợp nhỏ: hàm Schur $s_{21}$ theo ba biến tách thành hai mảnh, mỗi mảnh có bốn số hạng.

::: figure fig:qsym-pieces {fig=d6-qsym-pieces width=0.97}
Tám bảng Young nửa chuẩn có hình dạng $(2, 1)$ với các số không quá $3$, được nhóm theo bảng nhận được khi đưa về bảng chuẩn. Mỗi bảng có các số $a, b$ ở hàng đầu và $c$ ở hàng thứ hai. Bốn bảng Young dưới $1\,2 \mid 3$ có $a \le b < c$ và cho $F_{3, \{2\}}$. Bốn bảng dưới $1\,3 \mid 2$ có $a < c \le b$ và cho $F_{3, \{1\}}$. Vậy $s_{21}(x_1, x_2, x_3) = F_{3, \{2\}} + F_{3, \{1\}}$ theo ba biến.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- khai triển một hàm tựa đối xứng theo các cơ sở $M_\alpha$ và $F_\alpha$, và nhân trong cả hai cơ sở;
- viết hàm sinh của các P-phân hoạch của một tập sắp thứ tự được gán nhãn thành một tổng theo các mở rộng tuyến tính của nó;
- khai triển một hàm Schur lệch theo các tập điểm giảm của các bảng Young chuẩn, và tìm hàm sinh của chỉ số chính;
- tính toán với các hàm Schur dải băng và với hàm đối xứng sắc độ của một đồ thị.

## Kiến thức cần có

Từ Chương 1, bạn cần các [[skew-tableau|bảng Young lệch]] (@def:ptab-skew-tableau) và các dải của chúng (@lem:ptab-strips). Từ Chương 2, bạn cần vành $\Lambda$ (@sec:symf-ring), hằng đẳng thức Newton (@eq:symf-newton) và phép đặc biệt hóa chính (@def:symf-principal). Từ Chương 3, bạn cần tích trong Hall (@def:hinn-hall-inner-product). Từ Chương 4, bạn cần các [[schur-function|hàm Schur]] (@def:schf-schur) và công thức móc (@cor:schf-stable-hook). Từ D2, bạn cần các [[composition-of-integer|hợp thành]] (@def:smb-composition), các [[descent-of-permutation|tập điểm giảm]] (@def:pst-descent), chỉ số chính (@def:pst-major-index) và các $q$-số nguyên (@def:qan-q-integer). Từ D1, bạn cần các [[coloring|cách tô màu]] (@def:coloring), và từ F1, bạn cần các [[partial-order|tập sắp thứ tự]].
