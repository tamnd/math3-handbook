---
title: Bảng Young nửa chuẩn
source: content/D2-combinatorics/02-lgv/06-lgv-tableaux.md
source_hash: "870a8d5e"
translator: agent
reviewed_by: ""
---

Một phân hoạch có một bức tranh, biểu đồ Ferrers của @def:integer-partition. Điền vào các ô của nó các số tăng dọc theo các hàng và tăng ngặt xuống theo các cột, và bạn được một bảng Young. Các cách điền này là đối tượng chính của lý thuyết hàm đối xứng trong D6. Mục này đếm chúng bằng các đường đi.

## Bảng Young

Cho $\lambda = (\lambda_1, \dots, \lambda_k)$ là một phân hoạch với $\lambda_1 \ge \dots \ge \lambda_k \ge 1$. [Biểu đồ Young]{.idx} của nó có một hàng gồm $\lambda_i$ ô cho mỗi $i$, căn thẳng lề trái, với hàng 1 ở trên cùng. Đây là biểu đồ Ferrers của D1 với các ô thay cho các chấm. Ô $(i, j)$ là ô thứ $j$ trong hàng $i$.

::: definition def:lgv-semistandard-tableau (Bảng Young nửa chuẩn)
Cho $\lambda$ là một phân hoạch có $k$ phần và cho $n \ge 1$. Một **bảng Young nửa chuẩn** có hình dạng $\lambda$ với các phần tử nhiều nhất là $n$ là một cách điền $T$ vào các ô của biểu đồ Young của $\lambda$ bằng các số trong $\{1, \dots, n\}$. Các số tăng không ngặt dọc theo mỗi hàng và tăng ngặt xuống theo mỗi cột: $T(i, j) \le T(i, j + 1)$ và $T(i, j) < T(i + 1, j)$.
:::

::: lean def:lgv-semistandard-tableau
:::

Với hình dạng $(2, 1)$ và $n = 2$ có hai bảng: các hàng $1\,1$ trên $2$, và $1\,2$ trên $2$. Một cột có các phần tử đôi một khác nhau, nên một cột dài hơn $n$ không thể điền được. Không có bảng nào khi $k > n$.

## Bảng Young dưới dạng đường đi

Các đường đi đến từ các hàng. Hàng $i$ của $T$ cho đường đi trên lưới $L_i$ từ $A_i = (1 - i, 1)$ tới $B_i = (\lambda_i - i + 1, n)$ có các bước E nằm ở các độ cao $T(i, 1), \dots, T(i, \lambda_i)$. Mọi bước khác của nó là N. @fig:lgv-tableau-paths cho thấy ba đường đi của một bảng có hình dạng $(3, 2, 1)$.

::: figure fig:lgv-tableau-paths {fig=d2-lgv-tableau-paths width=1.0}
Bảng có các hàng $1\,1\,3$, $2\,3$ và $4$, hình dạng $(3, 2, 1)$ với các phần tử nhiều nhất là 4, và ba đường đi của nó, tô màu theo hàng. Các bước E của đường đi của hàng $i$ nằm ở độ cao của các phần tử của hàng $i$.
:::

::: theorem thm:lgv-tableau-count (Bảng Young dưới dạng một định thức) {lean="none: rests on LGV"}
Cho $\lambda$ là một phân hoạch có $k$ phần và cho $n \ge 1$. Số bảng Young nửa chuẩn có hình dạng $\lambda$ với các phần tử nhiều nhất là $n$ là
$$ \det \left( \binom{\lambda_j - j + i + n - 1}{n - 1} \right)_{i,j=1}^{k} , $$ {#eq:lgv-tableau-det}
trong đó $\binom{m}{n - 1} = 0$ với mọi số nguyên $m < n - 1$.
:::

::: proof
Một đường đi từ $A_i$ tới $B_j$ có $\lambda_j - j + i$ bước E và $n - 1$ bước N. Vậy theo @eq:lgv-lattice-count, ma trận trong @eq:lgv-tableau-det là ma trận đường đi, và phần tử bằng 0 khi $\lambda_j - j + i < 0$.

Mỗi hàng tăng không ngặt của một cách điền với các phần tử trong $\{1, \dots, n\}$ cho một đường đi từ $A_i$ tới $B_i$, và mỗi đường đi như vậy đến từ một hàng. Giờ lấy các hàng $i$ và $i + 1$. Đường đi $L_{i+1}$ bắt đầu tại $(-i, 1)$ và $L_i$ bắt đầu ở vị trí ngay bên phải nó, cùng độ cao. Đường đi $L_i$ có $\lambda_i \ge \lambda_{i+1}$ bước E. Vậy @lem:lgv-side-by-side áp dụng được với $L = L_{i+1}$ và $L' = L_i$, và chúng không gặp nhau khi và chỉ khi $T(i, t) < T(i + 1, t)$ với $t = 1, \dots, \lambda_{i+1}$. Đây là điều kiện trên các cột. Mọi đường đi đều đạt tới mọi độ cao từ 1 tới $n$. Vậy nếu mỗi cặp kề nhau tránh nhau, thì tại mỗi độ cao các đường đi nằm từ phải sang trái theo thứ tự $L_1, L_2, \dots, L_k$, và không có hai đường nào gặp nhau. Vậy các bảng tương ứng với các họ không giao nhau với $\sigma = \mathrm{id}$.

Các nguồn và các đích nằm từ phải sang trái, vì $\lambda_i - i + 1 > \lambda_{i+1} - i$. Theo các thứ tự đảo ngược $A_k, \dots, A_1$ và $B_k, \dots, B_1$, cả hai danh sách đều ở thứ tự đông nam. Vậy theo @thm:lgv-noncrossing-count, số họ bằng định thức của ma trận đường đi với các hàng và các cột theo thứ tự đảo ngược. Đảo thứ tự các hàng và các cột theo cùng một hoán vị không làm thay đổi định thức.
:::

Với một hàng, $k = 1$, công thức cho $\binom{\lambda_1 + n - 1}{n - 1}$, số các từ tăng không ngặt độ dài $\lambda_1$ trên $n$ chữ cái. Với hình dạng $(3, 2, 1)$ và $n = 4$, định thức là
$$ \det \begin{pmatrix} \binom{6}{3} & \binom{4}{3} & \binom{2}{3} \\ \binom{7}{3} & \binom{5}{3} & \binom{3}{3} \\ \binom{8}{3} & \binom{6}{3} & \binom{4}{3} \end{pmatrix} = \det \begin{pmatrix} 20 & 4 & 0 \\ 35 & 10 & 1 \\ 56 & 20 & 4 \end{pmatrix} = 64 . $$
Phép kiểm thử `TestTableaux` so sánh @eq:lgv-tableau-det với phép đếm mọi cách điền với các hình dạng nhỏ, và @exr:lgv-shape-two-one tìm ra công thức $n(n^2 - 1)/3$ cho hình dạng $(2, 1)$.

## Nhìn xa hơn: hàm Schur

Gán cho bước E tại độ cao $h$ trọng số $x_h$, với các biến $x_1, \dots, x_n$. Khi đó một bảng $T$ có trọng số $x^T = \prod_{\text{các ô}} x_{T(i,j)}$, và ma trận đường đi có trọng số có các phần tử $h_{\lambda_j - j + i}(x_1, \dots, x_n)$. Ở đây $h_m$ là tổng mọi đơn thức bậc $m$, tức là trọng số của mọi đường đi có $m$ bước E. Khi đó @thm:lgv-lemma cho đẳng thức Jacobi-Trudi: tổng của $x^T$ trên mọi bảng có hình dạng $\lambda$ là $\det(h_{\lambda_i - i + j})$. Tổng này là hàm Schur $s_\lambda$. Các Chương 1 và 4 của D6 xây dựng lý thuyết của các hàm này, và Gessel và Viennot [@gessel1985] đưa ra chứng minh này của đẳng thức.

::: check chk:lgv-tableaux
1. Liệt kê các bảng Young nửa chuẩn có hình dạng $(2, 1)$ với các phần tử nhiều nhất là 3. So sánh với $n(n^2 - 1)/3$ khi $n = 3$.
2. Vẽ ba đường đi của bảng có các hàng $1\,2\,2$, $3\,3$ và $4$, và kiểm tra rằng chúng không gặp nhau.
:::
