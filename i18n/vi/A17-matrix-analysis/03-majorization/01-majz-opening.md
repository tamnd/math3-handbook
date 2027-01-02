---
title: Chia mười hai đơn vị
source: content/A17-matrix-analysis/03-majorization/01-majz-opening.md
source_hash: "f07c3e6c"
translator: agent
reviewed_by: ""
---

Ta làm việc với các danh sách thực $x = (x_1, \dots, x_n)$ trong $\mathbb{R}^n$, và trước hết ta cố định ký hiệu. Danh sách $x^\downarrow$ có các phần tử của $x$, tính cả bội, theo thứ tự giảm dần, nên $x^\downarrow_1 \ge x^\downarrow_2 \ge \dots \ge x^\downarrow_n$. Danh sách $x^\uparrow$ có các phần tử đó theo thứ tự tăng dần. Trong chương này, các từ tăng và giảm cho phép các giá trị bằng nhau: một hàm $\varphi$ là tăng khi $s \le t$ kéo theo $\varphi(s) \le \varphi(t)$. Với $0 \le k \le n$, tổng của $k$ phần tử lớn nhất là
$$ S_k(x) = x^\downarrow_1 + \dots + x^\downarrow_k , $$ {#eq:majz-partial-sum}
với $S_0(x) = 0$. Vậy $S_n(x)$ là tổng của mọi phần tử, và $S_k(x)$ không thay đổi khi ta sắp các phần tử của $x$ theo một thứ tự khác.

## Ví dụ

Cho $y = (7, 3, 2, 0)$ và $x = (4, 4, 2, 2)$. Khi đó $S_k(y)$ là $7, 10, 12, 12$ và $S_k(x)$ là $4, 8, 10, 12$ với $k = 1, 2, 3, 4$. Mỗi tổng riêng của $x$ nhiều nhất bằng tổng riêng tương ứng của $y$, và các tổng toàn bộ bằng nhau. Đây là hình của @fig:majz-opening.

Một phép chuyển lấy một lượng $\delta$ từ một phần tử $y_j$ và cộng lượng đó vào một phần tử $y_k$ với $y_k \le y_j$, trong đó $0 \le \delta \le y_j - y_k$. Sau phép chuyển, cả hai phần tử mới đều nằm giữa $y_k$ và $y_j$. Hai phép chuyển đưa $y$ tới $x$. Trước hết, người 1 cho người 2 $1$ đơn vị, và $y$ trở thành $(6, 4, 2, 0)$. Sau đó người 1 cho người 4 $2$ đơn vị, và danh sách trở thành $(4, 4, 2, 2)$. @fig:majz-transfer cho thấy hai bước này.

::: figure fig:majz-transfer {fig=a17-majz-transfer width=0.95}
Hai phép chuyển từ $y = (7, 3, 2, 0)$ tới $x = (4, 4, 2, 2)$. Mỗi khung cho thấy bốn phần tử dưới dạng các cột. Phép chuyển thứ nhất chuyển $1$ đơn vị từ cột 1 sang cột 2, và phép chuyển thứ hai chuyển $2$ đơn vị từ cột 1 sang cột 4. Các lượng được chuyển được tô bóng.
:::

Mỗi phép chuyển là một ma trận. Gọi $P_{jk}$ là ma trận hoán vị đổi chỗ các phần tử $j$ và $k$ của một danh sách. Phép chuyển thứ nhất thay cặp $(7, 3)$ bằng $\tfrac34 (7, 3) + \tfrac14 (3, 7) = (6, 4)$, nên nó là ma trận $T_1 = \tfrac34 I + \tfrac14 P_{12}$. Phép chuyển thứ hai thay cặp $(6, 0)$ ở các vị trí 1 và 4 bằng $\tfrac23 (6, 0) + \tfrac13 (0, 6) = (4, 2)$, nên nó là $T_2 = \tfrac23 I + \tfrac13 P_{14}$. Tích của chúng là
$$ D = T_2T_1 = \begin{pmatrix} 1/2 & 1/6 & 0 & 1/3 \\ 1/4 & 3/4 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 1/4 & 1/12 & 0 & 2/3 \end{pmatrix}, \qquad x = Dy . $$ {#eq:majz-opening-d}

Mọi phần tử của $D$ đều $\ge 0$, và mỗi hàng và mỗi cột có tổng $1$. Một ma trận như vậy được gọi là ma trận ngẫu nhiên kép. Một hàng của $D$ cho một phần tử của $x$ dưới dạng một trung bình của các phần tử của $y$ với các trọng số này: $x_1 = \tfrac12 \cdot 7 + \tfrac16 \cdot 3 + \tfrac13 \cdot 0 = 4$. Nếu ta nhân khai triển tích, ta cũng được
$$ D = \tfrac12 I + \tfrac16 P_{12} + \tfrac14 P_{14} + \tfrac1{12} P_{14}P_{12} , $$
một trung bình của bốn [[permutation-matrix|ma trận hoán vị]] với các trọng số $\tfrac12, \tfrac16, \tfrac14, \tfrac1{12}$, có tổng bằng $1$.

## Ba câu hỏi

Có phải mỗi cặp danh sách có hình như @fig:majz-opening đều đến từ các phép chuyển không? Có phải mỗi ma trận ngẫu nhiên kép là một trung bình của các ma trận hoán vị không? Mục 3.3 và 3.4 chỉ ra rằng câu trả lời cho cả hai câu hỏi là có. Và những hàm nào của một danh sách tăng lên dưới phép ngược của một phép chuyển? Mục 3.6 trả lời câu hỏi này.

Cùng thứ tự này xuất hiện với các trị riêng. Với các ma trận Hermite $A$ và $B$, Chương 2 đã chỉ ra rằng các trị riêng của $A + B$ có các tổng riêng nhiều nhất bằng các tổng riêng của $\lambda(A) + \lambda(B)$, với cùng tổng toàn bộ (@cor:wmin-fan-sum). Chương 4 và Chương 5 biến các sự kiện như vậy thành các bất đẳng thức cho các trị riêng, các giá trị kỳ dị và các chuẩn, với các công cụ của chương này.

::: check chk:majz-opening
1. Tìm $S_k(z)$ với $z = (5, 5, 1, 1)$ và $k = 1, 2, 3, 4$. So sánh chúng với các tổng riêng của $x$ và của $y$.
2. Trong $x = (4, 4, 2, 2)$, một phép chuyển từ người 2 sang người 3 cho $(4, 3, 3, 2)$. Tìm số $t$ với $T = tI + (1 - t)P_{23}$ cho phép chuyển này.
3. Dùng hàng thứ hai của @eq:majz-opening-d để tính $x_2$ từ $y$.
:::
