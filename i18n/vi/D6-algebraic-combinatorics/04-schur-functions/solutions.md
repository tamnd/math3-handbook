---
title: "Lời giải"
source: content/D6-algebraic-combinatorics/04-schur-functions/solutions.md
source_hash: "6c1c8990"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:schf-opening
1. Nếu một người chơi thắng cả hai người kia, thì tích là bình phương của chữ của người đó nhân với chữ của người thắng trận thứ ba. Điều này cho sáu tích $x_1^2 x_2$, $x_1^2 x_3$, $x_1 x_2^2$, $x_2^2 x_3$, $x_1 x_3^2$ và $x_2 x_3^2$. Chúng ứng với các bảng Young $11 \mid 2$, $11 \mid 3$, $12 \mid 2$, $22 \mid 3$, $13 \mid 3$ và $23 \mid 3$. Hai chu trình cho $x_1 x_2 x_3$, và chúng ứng với $12 \mid 3$ và $13 \mid 2$.
2. Có $2^6 = 64$ giải đấu với bốn người chơi. Chúng phải tương ứng với các bảng Young có hình dạng $(3, 2, 1)$ với các số không quá $4$.
3. Hệ số này đếm các giải đấu trong đó các người chơi $1, 2, 3, 4$ thắng $2, 2, 1, 1$ trận. Nếu $1$ thắng $2$, thì $1$ thắng một trong hai người $3, 4$, và $2$ thắng cả hai người này. Điều này cho hai giải đấu, và trường hợp $2$ thắng $1$ cho thêm hai giải đấu. Vậy hệ số bằng $4$.
:::

::: answer chk:schf-tableaux
1. Các bảng Young có hình dạng $(2, 1)$ với các số không quá $2$ là $11 \mid 2$ và $12 \mid 2$. Vậy $s_{21}(x_1, x_2) = x_1^2 x_2 + x_1 x_2^2 = m_{21}(x_1, x_2)$. Điều này khớp với @eq:schf-s21, vì $m_{111}(x_1, x_2) = 0$.
2. $K_{(3,1),(2,1,1)} = 2$, từ $112 \mid 3$ và $113 \mid 2$. $K_{(2,2),(2,1,1)} = 1$, từ $11 \mid 23$.
3. Với $r = 2$ và $N = 4$, hình dạng $(4, 2)/(1, 0)$ trở thành $(4 - 0, 4 - 1)/(4 - 2, 4 - 4) = (4, 3)/(2)$. Cả hai hình dạng đều có $5$ ô.
:::

::: answer chk:schf-alternants
1. Ta có $(3, 1, 0) = (1, 0, 0) + \delta$, nên $a_{(3,1,0)}/a_\delta = s_1(x_1, x_2, x_3) = x_1 + x_2 + x_3$. Thật vậy, $a_{(3,1,0)} = (x_1 + x_2 + x_3)(x_1 - x_2)(x_1 - x_3)(x_2 - x_3)$.
2. Ma trận của $a_{(2,2,0)}$ có hai cột bằng nhau. Ma trận của $a_{(0,1,2)}$ là ma trận của $a_{(2,1,0)}$ với các cột $1$ và $3$ đổi chỗ cho nhau.
3. Ở đây $\mu + \delta = (3, 2, 0)$. Có hai cách thêm một ô vào $(1, 1, 0)$, và chúng cho $(2, 1, 0)$ và $(1, 1, 1)$. Vậy $a_{(3,2,0)} h_1 = a_{(4,2,0)} + a_{(3,2,1)}$. Một ô là một dải ngang và cũng là một dải dọc, nên điều này cũng đúng với $e_1 = h_1$.
:::

::: answer chk:schf-bialternant
1. $s_{11}(x_1, x_2, x_3) = a_{(3,2,0)}/a_{(2,1,0)} = x_1 x_2 + x_1 x_3 + x_2 x_3$. Đây là hàm sơ cấp $e_2(x_1, x_2, x_3)$.
2. Hệ số $c_\lambda$ bằng $0$ trừ khi $\lvert \lambda \rvert = \lvert \beta \rvert$, và chỉ có hữu hạn phân hoạch của $\lvert \beta \rvert$.
3. Theo @eq:schf-staircase với $n = 4$, có $2^6 = 64$ bảng Young như vậy.
:::

::: answer chk:schf-cauchy
1. $K_{(3),(2,1)} = 1$, $K_{(2,1),(2,1)} = 1$ và $K_{(1,1,1),(2,1)} = 0$. Vậy $h_{21} = s_3 + s_{21}$.
2. Phần 4 cho $\langle h_{21}, h_{21} \rangle = 1^2 + 1^2 = 2$. Các bảng là $\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$, nên có hai bảng.
3. Theo @lem:schf-first-column, $s_\lambda(x_1, \dots, x_n) = 0$ nếu $\ell(\lambda) > n$. Vậy chỉ các $\lambda$ với $\ell(\lambda) \le n$ cho các số hạng.
:::

::: answer chk:schf-pieri
1. Các dải ngang gồm hai ô trên $(1, 1)$ cho $s_{11} h_2 = s_{31} + s_{211}$. Các dải dọc cho $s_{11} e_2 = s_{22} + s_{211} + s_{1111}$.
2. $s_{21} h_2 = s_{41} + s_{32} + s_{311} + s_{221}$, và theo hai biến thì còn lại $s_{41} + s_{32}$.
3. $\langle s_{31/1}, s_\nu \rangle = \langle s_{31}, s_1 s_\nu \rangle$, và theo quy tắc Pieri, $s_1 s_\nu$ chứa $s_{31}$ chỉ khi $\nu = (3)$ hoặc $\nu = (2, 1)$. Vậy $s_{31/1} = s_3 + s_{21}$.
:::

::: answer chk:schf-jacobi-trudi
1. Với $r = 2$, $s_{22} = \det \begin{pmatrix} h_2 & h_3 \\ h_1 & h_2 \end{pmatrix} = h_2^2 - h_1 h_3$.
2. Ở đây $\lambda' = (2, 2)$ và $r \ge \lambda_1 = 2$. Vậy $s_{22} = \det \begin{pmatrix} e_2 & e_3 \\ e_1 & e_2 \end{pmatrix} = e_2^2 - e_1 e_3$, với cỡ $2$.
3. $f^{(2,2)} = 4! \, \bigl( \frac{1}{2!} \cdot \frac{1}{2!} - \frac{1}{3!} \cdot \frac{1}{1!} \bigr) = 24 \cdot \frac{1}{12} = 2$.
:::

::: answer chk:schf-hook-content
1. Các số nội dung là $0, 1, -1, 0$ và các móc là $3, 2, 2, 1$. Vậy $s_{22}(1^3) = (3 \cdot 4 \cdot 2 \cdot 3)/(3 \cdot 2 \cdot 2 \cdot 1) = 6$. Các bảng Young là $11 \mid 22$, $11 \mid 23$, $11 \mid 33$, $12 \mid 23$, $12 \mid 33$ và $22 \mid 33$.
2. Các ô $(1, 1), (1, 2), (1, 3), (2, 1)$ có các móc $4, 2, 1, 1$ và các số nội dung $0, 1, 2, -1$, và $n(\lambda) = 1$. Vậy $s_{31}(1, q, q^2) = q [3][4][5][2]/([4][2][1][1]) = q [3][5]$.
3. Số nội dung của $(i, j)$ là $j - i$, và $1 - (n + 1) = -n$.
:::

::: answer chk:schf-plane-partitions
1. Phép xoay cho các hàng $0, 1$ và $1, 1$. Cộng $1$ vào hàng $1$ và $2$ vào hàng $2$ cho bảng Young với các hàng $1, 2$ và $3, 3$. Trọng số của nó là $q^{0 + 1 + 2 + 2} = q^5 = q^{\lvert \pi \rvert + n(\lambda)}$, với $\lvert \pi \rvert = 3$ và $n(\lambda) = 2$.
2. Với $a = b = 1$, công thức cho $[c + 1] = 1 + q + \dots + q^c$. Nó đếm các chồng gồm $0, 1, \dots, c$ khối lập phương trên một ô, mỗi thể tích một chồng.
3. Các phân hoạch phẳng của $3$ có một hàng là $3$, rồi $2, 1$ và $1, 1, 1$. Các phân hoạch phẳng có một cột là $2 \mid 1$ và $1 \mid 1 \mid 1$. Phân hoạch phẳng thứ sáu có hai hàng $1, 1$ và $1$.
:::

## Bài tập

::: solution exr:schf-s22-three
Một bảng Young có hình dạng $(2, 2)$ có các hàng $a \le b$ và $c \le d$, với $a < c$ và $b < d$. Với các số không quá $3$, có sáu bảng: $11 \mid 22$, $11 \mid 23$, $11 \mid 33$, $12 \mid 23$, $12 \mid 33$ và $22 \mid 33$. Vậy

$$ s_{22}(x_1, x_2, x_3) = x_1^2 x_2^2 + x_1^2 x_3^2 + x_2^2 x_3^2 + x_1 x_2 x_3 (x_1 + x_2 + x_3) = m_{22} + m_{211} . $$

Theo @eq:schf-jacobi-trudi-h với $r = 2$, $s_{22} = h_2^2 - h_1 h_3$. Theo @eq:hinn-transition, hệ số của $m_\mu$ trong $h_\nu$ là số $N_{\nu\mu}$ các bảng có tổng biên cho trước. Với $\mu = (2, 2)$ ta được $N_{22,22} - N_{31,22} = 3 - 2 = 1$. Với $\mu = (2, 1, 1)$ ta được $4 - 3 = 1$. Với $\mu = (4)$ và $\mu = (3, 1)$ ta được $1 - 1 = 0$ và $2 - 2 = 0$. Theo ba biến thì $m_{1111} = 0$, nên hai kết quả khớp nhau.
:::

::: solution exr:schf-kostka-four
Các hàng là $\lambda$ và các cột là $\mu$, cả hai theo thứ tự $(4), (3,1), (2,2), (2,1,1), (1^4)$:

$$ \begin{pmatrix} 1 & 1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 2 & 3 \\ 0 & 0 & 1 & 1 & 2 \\ 0 & 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix} $$

Ví dụ, các bảng Young có hình dạng $(3, 1)$ và trọng số $(1^4)$ là $123 \mid 4$, $124 \mid 3$ và $134 \mid 2$. Các bảng có hình dạng $(2, 2)$ là $12 \mid 34$ và $13 \mid 24$. Một bảng Young có trọng số $(1^4)$ là một bảng Young chuẩn, nên cột cuối là $f^\lambda = 1, 3, 2, 3, 1$. Khi đó $1 + 9 + 4 + 9 + 1 = 24 = 4!$. Ma trận có dạng tam giác với các số $1$ trên đường chéo, như @prop:schf-basis nói.
:::

::: solution exr:schf-s211-determinants
Với $r = \ell(\lambda) = 3$, @eq:schf-jacobi-trudi-h cho

$$ s_{211} = \det \begin{pmatrix} h_2 & h_3 & h_4 \\ 1 & h_1 & h_2 \\ 0 & 1 & h_1 \end{pmatrix} = h_2 h_1^2 - h_2^2 - h_3 h_1 + h_4 . $$

Ở đây $\lambda' = (3, 1)$, và @eq:schf-jacobi-trudi-e cần $r \ge \lambda_1 = 2$. Với $r = 2$, nó cho $s_{211} = \det \begin{pmatrix} e_3 & e_4 \\ 1 & e_1 \end{pmatrix} = e_1 e_3 - e_4$. Vậy dạng theo $h$ cần cỡ $3$ và dạng theo $e$ cần cỡ $2$. Để kiểm tra, $s_{31} = h_1 h_3 - h_4$, và theo @thm:schf-omega, $\omega$ biến nó thành $e_1 e_3 - e_4 = s_{211}$.
:::

::: solution exr:schf-s31-h2
Theo @thm:schf-pieri, ta thêm vào $(3, 1)$ một dải ngang gồm hai ô, không có hai ô nào trong cùng một cột. Điều này cho

$$ s_{31} h_2 = s_{51} + s_{42} + s_{411} + s_{33} + s_{321} . $$

Hình dạng $(3, 1, 1, 1)$ không xuất hiện, vì hai ô mới của nó nằm trong cột $1$. Áp dụng $\operatorname{ex}$, ánh xạ biến $s_\lambda$ thành $f^\lambda t^{\lvert \lambda \rvert}/\lvert \lambda \rvert!$ như trong @sec:schf-jacobi-trudi. Vế trái cho $(3 t^4/4!)(t^2/2!)$, nên vế phải phải có $\sum f^\lambda = 6! \cdot 3/48 = 45$. Thật vậy, $5 + 9 + 10 + 5 + 16 = 45$.
:::

::: solution exr:schf-s22-ones
Các số nội dung của $(2, 2)$ là $0, 1, -1, 0$ và các móc là $3, 2, 2, 1$. Vậy @eq:schf-hook-content-one cho $(4 \cdot 5 \cdot 3 \cdot 4)/12 = 20$. Tại $x_1 = \dots = x_4 = 1$, $h_k$ là số các đơn thức bậc $k$ theo bốn biến, tức là $\binom{k+3}{3}$. Vậy $h_1 = 4$, $h_2 = 10$, $h_3 = 20$, và $h_2^2 - h_1 h_3 = 100 - 80 = 20$.
:::

::: solution exr:schf-one-row
Từ các bảng Young: một bảng Young có hình dạng $(k)$ là một hàng $i_1 \le \dots \le i_k$. Vậy mỗi đơn thức bậc $k$ xuất hiện đúng một lần, và $s_{(k)} = h_k$. Một bảng Young có hình dạng $(1^k)$ là một cột $i_1 < \dots < i_k$, nên $s_{(1^k)} = e_k$.

Từ @eq:schf-bialternant: lấy @lem:schf-alternant-pieri với $\mu = \varnothing$. Hình dạng $\lambda/\varnothing$ là một dải ngang chỉ khi không có cột nào có hai ô, tức là chỉ khi $\lambda = (k)$. Vậy $a_\delta h_k = a_{(k) + \delta}$ theo $n \ge 1$ biến, và $h_k = a_{(k)+\delta}/a_\delta = s_{(k)}$. Tương tự, $\lambda/\varnothing$ là một dải dọc chỉ khi $\lambda = (1^k)$, và $\ell(\lambda) = k \le n$. Vậy $e_k = a_{(1^k)+\delta}/a_\delta = s_{(1^k)}$ theo $n \ge k$ biến. Cả hai đẳng thức đều có bậc $k$, nên theo @prop:symf-truncation chúng đúng trong $\Lambda$.

Từ @thm:schf-jacobi-trudi: phần 1 với $r = 1$ cho $s_{(k)} = \det(h_k) = h_k$. Với $(1^k)$ ta có $\lambda_1 = 1$ và $\lambda' = (k)$, nên phần 2 với $r = 1$ cho $s_{(1^k)} = \det(e_k) = e_k$.
:::

::: solution exr:schf-full-column
Bằng các bảng Young: cho $T$ là một bảng Young có hình dạng $\lambda$ với các số không quá $n$. Cột $1$ có $n$ ô với các số $1 \le T_{11} < \dots < T_{n1} \le n$, nên $T_{i1} = i$. Bỏ cột $1$ và dời phần còn lại sang trái một vị trí. Các hàng vẫn không giảm và các cột vẫn tăng ngặt, nên điều này cho một bảng Young $T'$ có hình dạng $\lambda - (1^n)$. Ngược lại, đặt cột $1, \dots, n$ vào trước một bảng Young $T'$ có hình dạng $\lambda - (1^n)$. Hàng $i$ vẫn không giảm, vì $T'_{i1} \ge i$ trong mỗi bảng Young. Vậy ánh xạ này là một song ánh, và $x^T = x_1 \cdots x_n \, x^{T'}$.

Bằng @eq:schf-bialternant: các số mũ $\lambda_j + n - j$ đều ít nhất bằng $1$, vì $\lambda_n \ge 1$. Với mỗi $i$, đưa nhân tử $x_i$ ra khỏi hàng $i$ của ma trận. Điều này cho $a_{\lambda+\delta} = x_1 \cdots x_n \, a_{\lambda - (1^n) + \delta}$. Chia cho $a_\delta$.
:::

::: solution exr:schf-disjoint-skew
Cho $A$ là tập các ô của $\lambda/\mu$ trong các hàng $1, \dots, p$, và cho $B$ là tập các ô còn lại. Khi đó $A$ là biểu đồ của $\lambda^\uparrow/\mu^\uparrow$, và $B$ là biểu đồ của $\lambda^\downarrow/\mu^\downarrow$ dời xuống $p$ hàng. Một ô $(i, j)$ của $A$ có $j > \mu_i \ge \mu_p$. Một ô $(i, j)$ của $B$ có $j \le \lambda_i \le \lambda_{p+1} \le \mu_p$. Vậy không có cột nào chứa ô của cả hai tập.

Các điều kiện của @def:ptab-skew-tableau so sánh các ô trong một hàng hoặc trong một cột. Mỗi hàng và mỗi cột của $\lambda/\mu$ nằm trong $A$ hoặc trong $B$. Vậy một cách điền $T$ vào $\lambda/\mu$ là một bảng Young khi và chỉ khi các thu hẹp $T_A$ và $T_B$ của nó là các bảng Young của $\lambda^\uparrow/\mu^\uparrow$ và $\lambda^\downarrow/\mu^\downarrow$. Đây là một song ánh lên các cặp bảng Young, và $x^T = x^{T_A} x^{T_B}$. Lấy tổng trên mọi $T$.

Với $(3, 1)/(1)$, lấy $p = 1$, vì $\lambda_2 = 1 \le \mu_1 = 1$. Khi đó $s_{31/1} = s_{(3)/(1)} \, s_{(1)} = h_2 h_1 = s_3 + s_{21}$, như trong @chk:schf-pieri.
:::

::: solution exr:schf-hooks-pieri
Ta có $s_{(a)} = h_a$ theo @exr:schf-one-row. Theo @thm:schf-pieri, $h_a e_b$ là tổng của các $s_\nu$ trên các dải dọc $\nu/(a)$ gồm $b$ ô. Một dải dọc có nhiều nhất một ô trong mỗi hàng. Vậy hàng $1$ của $\nu$ có độ dài $a$ hoặc $a + 1$. Mỗi hàng $i \ge 2$ rỗng trong $(a)$, nên nó có nhiều nhất một ô trong $\nu$. Do đó $\nu = (a + \theta, 1^{b - \theta})$ với $\theta \in \{0, 1\}$. Cả hai đều là phân hoạch, vì $a \ge 1$, và cả hai đều khác $(a)$ một dải dọc.

Đặt $T_k = s_{(a+k, 1^{b-k})}$ với $0 \le k \le b$. Phần thứ nhất, với $a + k$ và $b - k$ thay cho $a$ và $b$, cho $h_{a+k} e_{b-k} = T_k + T_{k+1}$ với $k < b$. Ngoài ra $h_{a+b} e_0 = T_b$. Vậy

$$ \sum_{k=0}^{b} (-1)^k h_{a+k} e_{b-k} = \sum_{k=0}^{b-1} (-1)^k (T_k + T_{k+1}) + (-1)^b T_b = T_0 , $$

vì tổng này rút gọn liên tiếp.
:::

::: solution exr:schf-staircase
Hàng $i$ của $\delta$ có các ô $(i, j)$ với $1 \le j \le n - i$. Cột $j$ có các ô $(1, j), \dots, (n - j, j)$. Ô $(i, j)$ có $n - i - j$ ô ở bên phải nó trong hàng của nó, và $n - j - i$ ô ở bên dưới nó trong cột của nó. Vậy độ dài móc của nó là $2(n - i - j) + 1$. Số nội dung của nó là $j - i$.

Đặt $m = n - i$. Ở hàng $i$, các số $n + j - i$ là $m + 1, m + 2, \dots, 2m$, và các móc là các số lẻ $1, 3, \dots, 2m - 1$. Ta có $(2m)! = 2^m \, m! \cdot 1 \cdot 3 \cdots (2m - 1)$, vì các thừa số chẵn cho $2^m m!$. Vậy hàng này cho thừa số

$$ \frac{(m + 1)(m + 2) \cdots (2m)}{1 \cdot 3 \cdots (2m - 1)} = \frac{(2m)!}{m! \cdot 1 \cdot 3 \cdots (2m - 1)} = 2^m . $$

Các hàng $i = 1, \dots, n - 1$ có $m = n - 1, \dots, 1$, và hàng $n$ rỗng. Theo @eq:schf-hook-content-one, $s_\delta(1^n) = 2^{1 + 2 + \dots + (n-1)} = 2^{n(n-1)/2}$.
:::

::: solution exr:schf-box-compute
Phép thử `TestBox` trong `examples/D6/schur/schur_test.go` thực hiện phép so sánh này, và hai đa thức bằng nhau với mọi $a, b, c \le 4$. Tại $q = 1$, công thức tích cho các số đếm $\prod_{i \le a, \, j \le b} (i + j + c - 1)/(i + j - 1)$. Các số này là $980$ với hộp $3 \times 3 \times 3$ và $232848$ với hộp $4 \times 4 \times 4$.

Để chứng minh tính đối xứng, cho $\pi$ ứng với bảng có các số $c - \pi_{a+1-i, \, b+1-j}$. Các số của nó lại không tăng dọc theo các hàng và các cột, và các số của nó nằm trong $\{0, \dots, c\}$. Ánh xạ này là nghịch đảo của chính nó, và nó biến thể tích $v$ thành $abc - v$. Vậy các hệ số của $q^v$ và $q^{abc - v}$ bằng nhau.
:::

::: solution exr:schf-lean-rows
Các hàng $0$ và $1$ của ma trận bằng nhau, và hai chỉ số khác nhau. Bổ đề `Matrix.det_zero_of_row_eq` nhận chứng minh của `(0 : Fin 3) ≠ 1` và đẳng thức của hai hàng. Điều thứ nhất được kiểm tra bằng `decide`, và điều thứ hai đúng theo `rfl`.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.Notation

open Matrix

theorem det_two_equal_rows (a b c d e f : ℤ) :
    det !![a, b, c; a, b, c; d, e, f] = 0 :=
  det_zero_of_row_eq (i := 0) (j := 1) (by decide) rfl
```
:::

::: solution exr:schf-content-polynomial
Đặt $P_\lambda(t) = \prod_{c \in \lambda} (t + \operatorname{ct}(c))/h(c)$. Theo @eq:schf-hook-content-one, $P_\lambda(n) = s_\lambda(1^n)$ với mọi $n \ge 1$. Nếu một đa thức thứ hai có cùng các giá trị, thì hiệu của chúng có vô hạn nghiệm, nên hiệu bằng $0$. Đa thức $P_\lambda$ là tích của $\lvert \lambda \rvert$ nhân tử bậc $1$, nên nó có bậc $\lvert \lambda \rvert$. Các nghiệm của nó là các số nguyên $-\operatorname{ct}(c)$. Ví dụ, các ô $(2, 1), \dots, (\ell(\lambda), 1)$ cho các nghiệm $1, \dots, \ell(\lambda) - 1$, và tại các số này không có bảng Young nào.

Với khẳng định cuối,

$$ P_\lambda(-t) = \prod_{c \in \lambda} \frac{-t + \operatorname{ct}(c)}{h(c)} = (-1)^{\lvert \lambda \rvert} \prod_{c \in \lambda} \frac{t - \operatorname{ct}(c)}{h(c)} . $$

Ánh xạ $(i, j) \mapsto (j, i)$ là một song ánh từ các ô của $\lambda$ lên các ô của $\lambda'$. Nó đổi dấu số nội dung, và nó giữ nguyên độ dài móc, vì nó đổi chỗ các số hạng $\lambda_i - j$ và $\lambda'_j - i$ của @eq:ptab-hook. Vậy tích cuối cùng là $P_{\lambda'}(t)$.
:::

::: solution exr:schf-complement
Làm việc trong trường các hàm hữu tỉ theo $x_1, \dots, x_m$. Đặt $M = N + m - 1$ và $k' = m + 1 - k$. Các số mũ của $a_{\nu^\vee + \delta}$ là

$$ \nu^\vee_k + m - k = N - \nu_{k'} + m - k = M - (\nu_{k'} + m - k') . $$

Vậy phần tử $(i, k)$ của ma trận của nó là $x_i^M (1/x_i)^{\nu_{k'} + m - k'}$. Đưa $x_i^M$ ra khỏi hàng $i$, và đảo ngược thứ tự các cột. Phép đảo ngược cho một dấu $\varepsilon_m = \pm 1$ chỉ phụ thuộc vào $m$. Vậy $a_{\nu^\vee + \delta}(x) = \varepsilon_m (x_1 \cdots x_m)^M a_{\nu + \delta}(1/x)$. Cùng phép tính đó với $N = 0$ và $\nu = \varnothing$ cho $a_\delta(x) = \varepsilon_m (x_1 \cdots x_m)^{m-1} a_\delta(1/x)$. Cả $\nu$ và $\nu^\vee$ đều có nhiều nhất $m$ phần, nên @eq:schf-bialternant áp dụng được cho cả hai. Chia hai phương trình cho nhau:

$$ s_{\nu^\vee}(x) = (x_1 \cdots x_m)^{M - m + 1} \frac{a_{\nu+\delta}(1/x)}{a_\delta(1/x)} = (x_1 \cdots x_m)^N \, s_\nu(1/x) . $$
:::

::: solution exr:schf-jt-zero
Hàng $i$ của ma trận có các phần tử $h_{l_i - r + j}$ với $j = 1, \dots, r$. Nếu $l_i = l_k$ với $i \ne k$, thì các hàng $i$ và $k$ bằng nhau, và $J_\alpha = 0$. Nếu $l_i < 0$, thì $l_i - r + j \le l_i < 0$ với mọi $j \le r$, nên hàng $i$ bằng $0$ và $J_\alpha = 0$.

Bây giờ cho các $l_i$ khác nhau đôi một và ít nhất bằng $0$. Cho $\sigma \in S_r$ là hoán vị với $l_{\sigma(1)} > \dots > l_{\sigma(r)} \ge 0$, và đặt $\lambda_k = l_{\sigma(k)} - r + k$. Khi đó $\lambda_k - \lambda_{k+1} = l_{\sigma(k)} - l_{\sigma(k+1)} - 1 \ge 0$ và $\lambda_r = l_{\sigma(r)} \ge 0$, nên $\lambda$ là một phân hoạch có nhiều nhất $r$ phần. Đặt hàng $\sigma(k)$ của ma trận vào vị trí $k$. Hàng $k$ mới có các phần tử $h_{\lambda_k - k + j}$, nên ma trận mới là ma trận của @eq:schf-jacobi-trudi-h với $\lambda$ và $\mu = \varnothing$. Phép đổi chỗ các hàng nhân định thức với $\operatorname{sgn}(\sigma)$. Vậy $J_\alpha = \operatorname{sgn}(\sigma) \, s_\lambda$, và $s_\lambda \ne 0$ vì nó là một phần tử của một cơ sở.

Theo $\alpha$: $J_\alpha = 0$ khi và chỉ khi $\alpha_i - i = \alpha_k - k$ với một cặp $i \ne k$ nào đó, hoặc $\alpha_i < i - r$ với một $i$ nào đó. Ví dụ, $\alpha = (0, 2)$ cho $l = (1, 2)$, $\lambda = (1, 1)$ và $J_\alpha = h_2 - h_1^2 = -s_{11}$.
:::

::: solution exr:schf-inverse-kernel
Ánh xạ $y_j \mapsto -y_j$ với mọi $j$ là một tự đẳng cấu vành của $\mathbb{Z}[\![x, y]\!]$. Nó nhân một chuỗi thuần nhất bậc $d$ theo $y$ với $(-1)^d$. Chuỗi $s_{\lambda'}(y)$ thuần nhất bậc $\lvert \lambda \rvert$ theo @prop:schf-symmetric. Vậy ánh xạ này biến @eq:schf-dual-cauchy thành đẳng thức cần chứng minh.

Tích $\prod (1 - x_i y_j)$ là nghịch đảo của $\prod 1/(1 - x_i y_j)$. Thật vậy, cố định $L \ge 1$ và đặt $x_i = y_j = 0$ với $i, j > L$. Phép thế này biến hai tích thành các tích hữu hạn trên $i, j \le L$, và các tích hữu hạn này là nghịch đảo của nhau. Một chuỗi được xác định bởi các ảnh này với mọi $L$, vì mỗi đơn thức chỉ chứa hữu hạn biến.

Bây giờ đặt $x_i = y_i = 0$ với $i > n$. Theo @lem:schf-first-column, $s_\lambda(x_1, \dots, x_n) = 0$ nếu $\ell(\lambda) > n$, và $s_{\lambda'}(y_1, \dots, y_n) = 0$ nếu $\ell(\lambda') = \lambda_1 > n$. Vậy chỉ còn lại các $\lambda$ nằm trong hộp có $n$ hàng độ dài $n$, và

$$ \sum_{\lambda \subseteq (n^n)} (-1)^{\lvert \lambda \rvert} s_\lambda(x_1, \dots, x_n) \, s_{\lambda'}(y_1, \dots, y_n) = \prod_{i, j \le n} (1 - x_i y_j) . $$

Để kiểm tra, theo @exr:schf-full-column, số hạng của $\lambda = (n^n)$ là $(-1)^{n^2} (x_1 \cdots x_n)^n (y_1 \cdots y_n)^n$, và đây là số hạng có bậc cao nhất ở vế phải.
:::

::: solution exr:schf-bounded-sum
Chúng tôi tự viết bài tập này và chứng minh của nó, và không so sánh chúng với một nguồn nào. Chương trình kiểm thử của chúng tôi đã kiểm tra đẳng thức với $n \le 3$ và $c \le 4$, và với $n = 4$ và $c \le 2$.

Ký hiệu. Với $i = 1, \dots, n$, đặt $u_i(t) = t^{c + 2n - i} - t^{i - 1}$, và cho $\Delta_c = \det(u_i(x_j))_{i, j = 1}^{n}$. Mẫu số là $\Delta_0$. Đặt

$$ \Psi = \prod_{j=1}^{n} (x_j - 1) \prod_{1 \le i < j \le n} (x_i x_j - 1) , \qquad \Phi = a_\delta \Psi . $$

Bước 1: $\Phi$ chia hết $\Delta_c$ với mỗi $c \ge 0$, và $\Delta_0 = \Phi$. Phép đổi chỗ $x_k$ và $x_l$ đổi chỗ hai cột, nên $\Delta_c$ phản đối xứng. Theo @prop:schf-alternants, $a_\delta = \prod_{i<j} (x_i - x_j)$ chia hết $\Delta_c$. Tại $x_j = 1$, cột $j$ bằng $0$, nên $x_j - 1$ chia hết $\Delta_c$ theo @prop:pring-factor-theorem.

Tiếp theo cho $k \ne l$. Ta có $u_i(1/t) = -t^{-(c + 2n - 1)} u_i(t)$. Cho $\mathcal{A}$ là vành các đa thức theo các $x_i$ với $i \ne k$ và theo $1/x_l$. Tại $x_k = 1/x_l$, cột $k$ là một bội của cột $l$, nên $\Delta_c$ bằng $0$ tại đó. Theo @prop:pring-factor-theorem trên $\mathcal{A}$, $\Delta_c = (x_k - 1/x_l) H$ với $H \in \mathcal{A}[x_k]$. Chọn $e \ge 1$ sao cho $x_l^{e-1} H \in \mathbb{Z}[x_1, \dots, x_n]$. Khi đó $x_l^e \Delta_c = (x_k x_l - 1) \, x_l^{e-1} H$.

Đa thức $x_k x_l - 1$ bất khả quy. Nó có bậc $1$ theo $x_k$, nên trong một phân tích thành tích, một nhân tử có bậc $0$ theo $x_k$, và nhân tử này chia hết $x_l$ và $-1$. Tương tự, các $x_j - 1$ và các $x_i - x_j$ bất khả quy. Không có hai nhân tử nào trong các nhân tử bất khả quy này của $\Phi$ bằng nhau hoặc đối nhau. Nhân tử $x_k x_l - 1$ không chia hết $x_l^e$, nên nó chia hết $\Delta_c$ theo @cor:pring-z-ufd. Vậy mọi nhân tử của $\Phi$ đều chia hết $\Delta_c$, và $\Phi$ chia hết $\Delta_c$ theo tính phân tích duy nhất.

Với $c = 0$, ta so sánh bậc. Mỗi số hạng của $\Delta_0$ trong @thm:det-formula có bậc nhiều nhất $\sum_i (2n - i) = n(3n - 1)/2$, vì $2n - i > i - 1$. Bậc của $\Phi$ là $n + n(n-1)/2 + n(n-1) = n(3n-1)/2$. Vậy $\Delta_0 = \kappa \Phi$ với $\kappa \in \mathbb{Z}$. Xét đơn thức $x_1^{2n-1} x_2^{2n-2} \cdots x_n^{n}$. Trong $\Delta_0$, số mũ $2n - j \ge n$ của $x_j$ phải đến từ $x_j^{2n-i}$ với $i = j$, nên chỉ $\sigma = \mathrm{id}$ cho đơn thức này, với hệ số $1$. Trong $\Phi$, ta lần lượt đi qua $x_1, x_2, \dots$. Biến $x_k$ xuất hiện trong $2(n - k) + 1$ nhân tử có chỉ số nhỏ nhất là $k$. Nó cũng xuất hiện một lần trong các số hạng đã chọn $x_i x_k$ với $i < k$, với mỗi $i$. Vậy số mũ $2n - k$ buộc ta chọn số hạng thứ nhất của mỗi nhân tử có chỉ số nhỏ nhất là $k$. Do đó đơn thức này có hệ số $1$ trong $\Phi$, và $\kappa = 1$.

Vậy $G_c = \Delta_c/\Delta_0$ là một đa thức. Nó đối xứng, vì nó là thương của hai đa thức phản đối xứng. Theo @thm:schf-bialternant, $G_c = \sum_{\ell(\lambda) \le n} g^{(c)}_\lambda s_\lambda(x_1, \dots, x_n)$ với các số nguyên $g^{(c)}_\lambda$. Ta chứng minh rằng $g^{(c)}_\lambda = 1$ nếu $\lambda_1 \le c$, và bằng $0$ trong trường hợp còn lại.

Bước 2: $g^{(c)}_\lambda = 0$ nếu $\lambda_1 > c$. Bậc của $\Delta_c$ theo $x_1$ nhiều nhất là $c + 2n - 1$, và bậc của $\Phi$ theo $x_1$ là $2n - 1$. Vậy $G_c$ có bậc nhiều nhất là $c$ theo $x_1$. Trong một bảng Young có hình dạng $\lambda$, số $1$ chỉ xuất hiện ở hàng $1$. Vậy hệ số của $x_1^{\lambda_1}$ trong $s_\lambda$ là $s_{\bar\lambda}(x_2, \dots, x_n)$, với $\bar\lambda = (\lambda_2, \lambda_3, \dots)$. Cho $w$ là giá trị lớn nhất của $\lambda_1$ với $g^{(c)}_\lambda \ne 0$. Hệ số của $x_1^w$ trong $G_c$ là $\sum_{\lambda_1 = w} g^{(c)}_\lambda s_{\bar\lambda}(x_2, \dots, x_n)$. Các $\bar\lambda$ là các phân hoạch khác nhau có nhiều nhất $n - 1$ phần. Theo @thm:schf-bialternant theo $n - 1$ biến, hệ số này khác $0$. Với $n = 1$ điều này đúng vì $s_{(k)}(x_1) = x_1^k$. Vậy $w \le c$.

Bước 3: nếu $\lambda_1 \le c$, thì $g^{(c)}_\lambda$ không phụ thuộc vào $c$. Ta gọi một đơn thức là nhỏ nếu mọi số mũ của nó nhỏ hơn $c + n$. Khai triển $\Delta_c$ theo @thm:det-formula, và khai triển mỗi tích $\prod_j \bigl( x_j^{c + 2n - \sigma(j)} - x_j^{\sigma(j) - 1} \bigr)$. Một số hạng có dùng một phần thứ nhất thì có một số mũ ít nhất bằng $c + n$. Các số hạng còn lại cho $(-1)^n \det(x_j^{i-1}) = \varepsilon a_\delta$, với một dấu $\varepsilon$ chỉ phụ thuộc vào $n$. Vậy $\Delta_c - \varepsilon a_\delta$ không có đơn thức nhỏ nào.

Trong $\mathbb{Z}[\![x_1, \dots, x_n]\!]$, chuỗi $\Psi$ có số hạng tự do $\pm 1$, nên nó có nghịch đảo. Từ $\Delta_c = G_c a_\delta \Psi$,

$$ G_c \, a_\delta = \varepsilon a_\delta \Psi^{-1} + (\Delta_c - \varepsilon a_\delta) \Psi^{-1} . $$

Một đơn thức không nhỏ nhân với một đơn thức bất kỳ thì không nhỏ. Vậy $G_c a_\delta$ và $\varepsilon a_\delta \Psi^{-1}$ có cùng các đơn thức nhỏ với cùng các hệ số. Ta có $G_c a_\delta = \sum_\mu g^{(c)}_\mu a_{\mu + \delta}$. Đơn thức $x^{\lambda+\delta}$ có các số mũ giảm ngặt, nên nó chỉ xuất hiện trong $a_{\lambda+\delta}$, với hệ số $1$. Nếu $\lambda_1 \le c$, thì đơn thức này nhỏ, vì số mũ lớn nhất của nó là $\lambda_1 + n - 1$. Vậy $g^{(c)}_\lambda$ là hệ số của $x^{\lambda+\delta}$ trong $\varepsilon a_\delta \Psi^{-1}$, và hệ số này không phụ thuộc vào $c$.

Bước 4: phần bù. Cho $c \ge 1$ và cho $\lambda^\vee$ là phần bù của $\lambda$ trong hộp có $n$ hàng độ dài $c$. Từ $u_i(1/t) = -t^{-(c+2n-1)} u_i(t)$ ta được $\Delta_c(1/x) = (-1)^n (x_1 \cdots x_n)^{-(c + 2n - 1)} \Delta_c(x)$. Chia cho cùng đẳng thức đó với $c = 0$: $G_c(1/x) = (x_1 \cdots x_n)^{-c} G_c(x)$. Theo bước 2 và @exr:schf-complement,

$$ G_c(x) = (x_1 \cdots x_n)^c \, G_c(1/x) = \sum_{\lambda \subseteq (c^n)} g^{(c)}_\lambda s_{\lambda^\vee}(x) . $$

Ánh xạ $\lambda \mapsto \lambda^\vee$ là một song ánh từ hộp lên chính nó. So sánh các hệ số: $g^{(c)}_{\lambda^\vee} = g^{(c)}_\lambda$.

Bước 5: trường hợp $x_n = 0$. Cho $n \ge 2$, và viết $\Delta^{[n]}_c$ và $G^{[n]}_c$ cho các đối tượng theo $n$ biến. Tại $x_n = 0$, cột $n$ trở thành $(-1, 0, \dots, 0)$, vì $c + 2n - i \ge 1$. Khai triển theo cột này. Với $i \ge 2$, ta có $u_i(t) = t \cdot (t^{c + 2(n-1) - (i-1)} - t^{(i-1) - 1})$, tức là $t$ nhân với hàm $u_{i-1}$ ứng với $n - 1$. Vậy

$$ \Delta^{[n]}_c(x_1, \dots, x_{n-1}, 0) = (-1)^n x_1 \cdots x_{n-1} \, \Delta^{[n-1]}_c(x_1, \dots, x_{n-1}) . $$

Đặt $x_n = 0$ trong $\Delta^{[n]}_c = G^{[n]}_c \Delta^{[n]}_0$, và giản ước nhân tử $(-1)^n x_1 \cdots x_{n-1} \Delta^{[n-1]}_0 \ne 0$. Điều này cho $G^{[n]}_c(x_1, \dots, x_{n-1}, 0) = G^{[n-1]}_c$. Ta có $s_\lambda(x_1, \dots, x_{n-1}, 0) = s_\lambda(x_1, \dots, x_{n-1})$, và nó bằng $0$ nếu $\ell(\lambda) = n$. Vậy các hệ số của $s_\lambda$ với $\ell(\lambda) \le n - 1$ theo $n$ biến và theo $n - 1$ biến bằng nhau.

Bước 6: quy nạp theo $n$. Với $n = 1$, $G_c = (x_1^{c+1} - 1)/(x_1 - 1) = 1 + x_1 + \dots + x_1^c$, tức là tổng của các $s_{(k)}(x_1)$ với $k \le c$. Cho $n \ge 2$ và $\lambda \subseteq (c^n)$. Nếu $\lambda_n = 0$, thì $g^{(c)}_\lambda = 1$ theo bước 5 và giả thiết quy nạp. Nếu $\lambda_n \ge 1$, đặt $c' = \lambda_1$, nên $1 \le c' \le c$. Theo bước 3, $g^{(c)}_\lambda = g^{(c')}_\lambda$. Theo bước 4 trong hộp có $n$ hàng độ dài $c'$, $g^{(c')}_\lambda = g^{(c')}_{\lambda^\vee}$. Phần cuối của $\lambda^\vee$ là $c' - \lambda_1 = 0$, nên trường hợp thứ nhất cho $g^{(c')}_{\lambda^\vee} = 1$. Cùng với bước 2, điều này chứng minh đẳng thức.
:::
