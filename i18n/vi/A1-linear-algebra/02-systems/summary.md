---
title: Tóm tắt
source: content/A1-linear-algebra/02-systems/summary.md
source_hash: "f1ca05f7"
translator: agent
reviewed_by: ""
---

1. Một hệ phương trình tuyến tính có thể đọc theo hai cách. Trong hình ảnh theo hàng, mỗi phương trình là một đường thẳng hay một mặt phẳng, và một nghiệm là một điểm nằm trên tất cả chúng. Trong hình ảnh theo cột, một nghiệm là một danh sách hệ số làm cho một tổ hợp các cột bằng vế phải.
2. Hệ được viết là $A\mathbf{x} = \mathbf{b}$, trong đó $A\mathbf{x}$ là tổ hợp các cột của $A$ với các thành phần của $\mathbf{x}$ làm hệ số. Ánh xạ $\mathbf{x} \mapsto A\mathbf{x}$ bảo toàn tổng và bội.
3. Ba phép biến đổi hàng (đổi chỗ hai hàng, nhân một hàng với một số khác không, cộng một bội của một hàng vào hàng khác) đều hoàn tác được và không làm thay đổi tập nghiệm. Phép khử dùng các phép biến đổi này, tiếp theo là thế ngược, giải được bài toán thóc ở đầu chương: mỗi bó của ba loại lúa cho $9\frac{1}{4}$, $4\frac{1}{4}$ và $2\frac{3}{4}$ đấu thóc.
4. Thuật toán Gauss-Jordan đưa mọi ma trận về dạng bậc thang rút gọn, và dạng đó là duy nhất. Các phần tử trụ của nó là các phần tử trụ của ma trận, và số phần tử trụ là hạng.
5. Các ẩn ứng với cột trụ là biến trụ; các ẩn còn lại là biến tự do. Mỗi biến tự do cho một nghiệm đặc biệt của $A\mathbf{x} = \mathbf{0}$, và mỗi nghiệm của $A\mathbf{x} = \mathbf{0}$ biểu diễn được theo đúng một cách thành tổ hợp của $n - \operatorname{rank} A$ nghiệm đặc biệt.
6. $A\mathbf{x} = \mathbf{b}$ có nghiệm khi và chỉ khi $\operatorname{rank}[A \mid \mathbf{b}] = \operatorname{rank} A$; trong trường hợp ngược lại, rút gọn hàng sinh ra phương trình $0 = 1$.
7. Nghiệm tổng quát của một hệ tương thích là một nghiệm riêng cộng với mọi nghiệm của $A\mathbf{x} = \mathbf{0}$: $\mathbf{x} = \mathbf{x}_p + c_1\mathbf{s}_1 + \dots + c_k\mathbf{s}_k$. Do đó một hệ trên tập số thực hoặc vô nghiệm, hoặc có một nghiệm, hoặc có vô số nghiệm.
8. Một hệ thuần nhất có số ẩn nhiều hơn số phương trình thì có một nghiệm khác $\mathbf{0}$. Một nghiệm đặc biệt ghi lại cách một cột tự do được dựng từ các cột trụ.
9. Các định luật bảo toàn cho ta các hệ phương trình tuyến tính: định luật Kirchhoff cho dòng điện, lưu lượng tại các giao lộ, nguyên tử trong một phản ứng. Hạng đếm số phương trình mang thông tin, còn các biến tự do đếm những gì dữ liệu không xác định được.
10. Phép khử trên $n$ phương trình tốn khoảng $\frac{2}{3}n^3$ phép tính. Phân số chính xác cho đáp số chính xác; dấu phẩy động thì làm tròn, chọn trụ một phần giữ cho sai số làm tròn trong tầm kiểm soát, và một hệ gần suy biến thì nhạy cảm với mọi kiểu số học.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A\mathbf{x}$ | tích ma trận với vectơ, một tổ hợp các cột của $A$ | @sec:two-pictures |
| $a_{ij}$ | phần tử của $A$ ở hàng $i$, cột $j$ | @sec:two-pictures |
| $[A \mid \mathbf{b}]$ | ma trận mở rộng | @sec:elimination |
| $R_i \leftrightarrow R_j$ | đổi chỗ hàng $i$ và hàng $j$ | @sec:elimination |
| $R_i \to cR_i$ | nhân hàng $i$ với $c \ne 0$ | @sec:elimination |
| $R_i \to R_i + cR_j$ | cộng $c$ lần hàng $j$ vào hàng $i$ | @sec:elimination |
| $A \sim B$ | $A$ và $B$ tương đương hàng | @sec:elimination |
| $\operatorname{rref}(A)$ | dạng bậc thang rút gọn của $A$ | @sec:row-reduction |
| $\operatorname{rank} A$ | hạng của $A$, số phần tử trụ | @sec:row-reduction |
| $\mathbf{s}_f$ | nghiệm đặc biệt ứng với biến tự do $x_f$ | @sec:row-reduction |
| $\mathbf{x}_p$ | một nghiệm riêng | @sec:general-solution |
