---
title: "Lời giải"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/solutions.md
source_hash: "521ef5e7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hinn-opening
1. Viết bảng dưới dạng $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Khi đó $c + d = 1$. Nếu $c = 0$, thì $a = 2$, $b = 1$, $d = 1$. Nếu $c = 1$, thì $a = 1$, $b = 2$, $d = 0$. Vậy có hai bảng, và các ma trận chuyển vị của chúng là hai bảng có tổng theo hàng $(2, 2)$ và tổng theo cột $(3, 1)$.
2. Mỗi hàng và mỗi cột có tổng $1$, nên mỗi hàng có một phần tử $1$, và các phần tử này nằm ở các cột khác nhau. Các bảng này là sáu ma trận hoán vị cỡ $3$.
3. Đặt $a_{11} = \min(\lambda_1, \mu_1)$. Khi đó hàng thứ nhất hoặc cột thứ nhất đã đầy. Bỏ nó đi, giảm tổng kia trong hai tổng $\lambda_1$, $\mu_1$ đi $a_{11}$, và tiếp tục với bảng nhỏ hơn. Hai tổng toàn phần vẫn bằng nhau ở mỗi bước, nên quá trình kết thúc khi mọi tổng đều bằng $0$.
:::

::: answer chk:hinn-transition
1. Với $R_{(2,1,1),(2,2)}$, phần $2$ đi đến một vị trí, và hai phần $1$ đi đến vị trí kia. Có hai cách chọn vị trí đó, nên $R = 2$. Với $R_{(2,2),(3,1)}$, vị trí có tổng $1$ không thể nhận một phần $2$, nên $R = 0$.
2. $p_{22} = m_4 + 2 m_{22}$. Hai phần có thể đi đến cùng một vị trí, theo $1$ cách, hoặc đến hai vị trí, theo $2! = 2$ cách. Không có $\mu$ nào khác.
3. Mọi phần của $\lambda$ đều đi đến vị trí duy nhất, và tổng của chúng là $n$. Đây là một cách.
:::

::: answer chk:hinn-kernel
1. Phần có song bậc $(2, 2)$ là $e_2(x) m_2(y) + e_{11}(x) m_{11}(y)$. Theo các tổng lũy thừa, nó bằng $-\frac{1}{2} p_2(x) p_2(y) + \frac{1}{2} p_{11}(x) p_{11}(y)$, vì $\varepsilon_{(2)} = -1$, $z_{(2)} = 2$, $\varepsilon_{(1,1)} = 1$ và $z_{(1,1)} = 2$.
2. Đơn thức này có song bậc $(3, 3)$. Trong $\sum_\lambda h_\lambda(x) m_\lambda(y)$, chỉ có $\lambda = (1,1,1)$ cho $y_1 y_2 y_3$, với hệ số $1$. Hệ số của $x_1^2 x_2$ trong $h_1^3$ là $3$. Theo cách kia, hệ số đó là số bảng có tổng theo hàng $(2, 1)$ và tổng theo cột $(1, 1, 1)$. Hàng thứ hai có phần tử $1$ của nó ở một trong ba cột, nên số đó là $3$.
3. Tích $\prod (1 - x_i y_j)$ là tổng lấy theo các ma trận $0$-$1$ $A$ của $(-1)^{\lvert A \rvert} x^{\operatorname{row}(A)} y^{\operatorname{col}(A)}$, trong đó $\lvert A \rvert$ là số phần tử bằng $1$. Phép cắt cụt $\pi_N$ của nó là tích hữu hạn của các $1 - x_i y_j$ với $i, j \le N$. Vậy $\pi_N$ của tích của nó với $K$ bằng $1$ với mỗi $N$, và tích đó bằng $1$.
:::

::: answer chk:hinn-inner-product
1. Với $h_2 = (p_2 + p_{11})/2$, $e_2 = (p_{11} - p_2)/2$ và $z_{(2)} = z_{(1,1)} = 2$: $\langle h_2, h_2 \rangle = \frac{1}{4}(2 + 2) = 1$, $\langle h_2, e_2 \rangle = \frac{1}{4}(-2 + 2) = 0$ và $\langle e_2, e_2 \rangle = 1$.
2. Hệ số của $p_n$ trong $h_n$ là $1/z_{(n)} = 1/n$, và trong $e_n$ là $(-1)^{n-1}/n$. Ghép với $p_n$, phần tử có chuẩn $z_{(n)} = n$.
3. $v_\lambda = m_\lambda$, theo @eq:hinn-kernel-hm. Ở mỗi bậc, các $h_\lambda$ là một cơ sở, nên @thm:hinn-dual-bases làm cho $v$ là cơ sở đối ngẫu của $h$. Các phương trình $\langle h_\lambda, v_\mu \rangle = \delta_{\lambda\mu}$ xác định các hệ số của $v_\mu$ trong cơ sở $m$.
:::

::: answer chk:hinn-orthonormal
1. Theo @prop:hinn-orthonormal-unique, mỗi cơ sở như vậy là $\{\pm h_2, \pm e_2\}$ theo một thứ tự nào đó. Hai thứ tự và bốn cách chọn dấu cho $8$ cơ sở có thứ tự.
2. Theo gợi ý, $\langle h_n, e_n \rangle$ là hệ số của $x_1^n$ trong $e_n$. Mỗi đơn thức của $e_n$ có $n$ biến khác nhau, nên hệ số này bằng $0$ với $n \ge 2$.
3. Từ $p_{21} = m_3 + m_{21}$ và $p_3 = m_3$, ta được $m_{21} = p_{21} - p_3$. Với $\varepsilon_{(2,1)} = -1$ và $\varepsilon_{(3)} = 1$, ta có $f_{21} = -p_{21} - p_3 = -2 m_3 - m_{21}$.
:::

::: answer chk:hinn-coproduct
1. $m_{211}(x, y) = m_{211}(x) + m_{21}(x) m_1(y) + m_{11}(x) m_2(y) + m_2(x) m_{11}(y) + m_1(x) m_{21}(y) + m_{211}(y)$. Đa tập $\{2, 1, 1\}$ có sáu đa tập con, nên có $6$ số hạng.
2. $\langle p_n, g w \rangle = \langle p_n(x) \cdot 1 + 1 \cdot p_n(y), \, g(x) w(y) \rangle = \langle p_n, g \rangle \langle 1, w \rangle + \langle 1, g \rangle \langle p_n, w \rangle$. Cả hai số hạng đều bằng $0$, vì $1$ trực giao với mọi hàm thuần nhất có bậc dương.
3. $m_1 m_2 = m_3 + m_{21}$, nên giá trị là $1$. Theo cách kia, các số hạng có song bậc $(1, 2)$ của $h_{21}(x, y) = (h_2(x) + h_1(x) h_1(y) + h_2(y))(h_1(x) + h_1(y))$ là $h_1(x) h_2(y)$ và $h_1(x) h_{11}(y)$. Chúng ghép với $m_1(x) m_2(y)$ cho $1 \cdot 1 + 1 \cdot 0 = 1$.
:::

::: answer chk:hinn-skewing
1. Trong $m_{211}(x, y)$, các số hạng chứa $y^1$ tạo thành $y \, m_{21}(x)$, và các số hạng chứa $y^2$ tạo thành $y^2 m_{11}(x)$. Vậy $h_1^\perp m_{211} = m_{21}$ và $h_2^\perp m_{211} = m_{11}$.
2. Ta có $h_0^\perp h_1 = h_1$, $h_1^\perp h_1 = 1$ và $h_i^\perp h_1 = 0$ với $i \ge 2$. Áp dụng hai lần, phần 4 cho một tổng lấy theo các cách tách $2$ thành ba phần, mỗi phần không lớn hơn $1$. Có ba cách như vậy, nên $h_2^\perp (h_1^3) = 3 h_1$. Với phần 2: theo phần 1, $h_2^\perp = \frac{1}{2}(p_2^\perp + (p_1^\perp)^2)$, và toán tử này gửi $p_1^3$ đến $\frac{1}{2}(0 + 6 p_1) = 3 p_1$.
3. $p_{21}^\perp p_{321} = p_1^\perp (p_2^\perp p_{321}) = p_1^\perp (2 p_{31}) = 2 p_3$.
:::

::: answer chk:hinn-regular-graphs
1. Phần bậc $2$ của hàm mũ là số hạng $m = 1$ của số mũ, $(p_1^2 - p_2)/2 = e_2$. Vậy $G_2 = e_2$, và $r_1(2) = \langle h_1^2, e_2 \rangle$ là hệ số của $x_1 x_2$ trong $e_2$, tức là $1$.
2. Mỗi cạnh cộng thêm $2$ vào bậc của $x^\Gamma$. Trong công thức, mỗi số hạng của số mũ có bậc chẵn, nên mọi số hạng của hàm mũ đều có bậc chẵn.
3. $5 \cdot 12 + 10 \cdot 1 = 70$.
:::

## Bài tập

::: solution exr:hinn-n-three
Sắp các phân hoạch theo thứ tự $(3), (2, 1), (1, 1, 1)$. Một bảng có một hàng được xác định bởi các tổng theo cột của nó, nên $N_{(3),\mu} = 1$. Với tổng theo hàng $(2, 1)$ và tổng theo cột $(2, 1)$, phần tử $a_{21}$ bằng $0$ hoặc $1$, và nó xác định phần còn lại: $N = 2$. Với tổng theo cột $(1, 1, 1)$, hàng thứ hai có phần tử $1$ của nó ở một trong ba cột: $N = 3$. Các ma trận hoán vị cho $N_{(1,1,1),(1,1,1)} = 6$. Ma trận là $((1, 1, 1), (1, 2, 3), (1, 3, 6))$, như trong @ex:hinn-matrices-three. Với $\lambda = (2, 2)$ và $\mu = (4), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)$, hàng thứ nhất xác định hàng thứ hai. Hàng thứ nhất là một hàng có các phần tử $a_j \le \mu_j$ với tổng $2$. Vậy $N_{(2,2),\mu}$ lần lượt bằng $1, 2, 3, 4, 6$.
:::

::: solution exr:hinn-h21-p21
Cách thứ nhất: $h_{21} = h_2 h_1 = \frac{1}{2}(p_{21} + p_{111})$, và $z_{(2,1)} = 2$, nên $\langle h_{21}, p_{21} \rangle = \frac{1}{2} \cdot 2 = 1$. Cách thứ hai: theo @def:hinn-hall-inner-product, $\langle h_{21}, p_{21} \rangle$ là hệ số của $m_{21}$ trong $p_{21}$, tức là $R_{(2,1),(2,1)} = 1! \cdot 1! = 1$.
:::

::: solution exr:hinn-e3-h3
Theo tính đối xứng của dạng, $\langle e_\lambda, h_\mu \rangle$ là hệ số của $m_\mu$ trong $e_\lambda$. Hàm $e_3$ không có số hạng $x_1^3$, nên $\langle e_3, h_3 \rangle = 0$. Từ $e_{21} = m_{21} + 3 m_{111}$, ta được $\langle e_{21}, h_{21} \rangle = 1$.
:::

::: solution exr:hinn-p21-m
$R_{(2,1),(3)} = 1$, $R_{(2,1),(2,1)} = 1$ (phần $2$ đi đến vị trí thứ nhất), và $R_{(2,1),(1,1,1)} = 0$. Vậy $p_{21} = m_3 + m_{21}$. Kiểm tra: $(x_1^2 + x_2^2 + \dots)(x_1 + x_2 + \dots)$ có các số hạng $x_i^3$ và $x_i^2 x_j$ với $i \ne j$, mỗi số hạng một lần.
:::

::: solution exr:hinn-skew-small
Vì $e_1 = p_1$, @ex:hinn-skew-h4 cho $e_1^\perp h_n = h_{n-1}$ với $n \ge 1$, và $e_1^\perp h_0 = 0$. Với ý thứ hai, dùng phần 3 của @prop:hinn-skewing. Với thêm một biến $y$, ta có $e_n(x, y) = e_n(x) + y \, e_{n-1}(x)$, vì không đơn thức nào của $e_n$ chứa $y^2$. Vậy $h_2^\perp e_n = 0$ với mọi $n$.
:::

::: solution exr:hinn-hh-tables
Theo @prop:hinn-transition, $h_\mu = \sum_\nu N_{\mu\nu} m_\nu$. Theo định nghĩa của dạng, $\langle h_\lambda, h_\mu \rangle = N_{\mu\lambda}$. Việc chuyển vị một bảng đổi chỗ các tổng theo hàng và các tổng theo cột, nên $N_{\mu\lambda} = N_{\lambda\mu}$.
:::

::: solution exr:hinn-eh-matrices
Theo @cor:hinn-isometry, $\langle e_\lambda, h_\mu \rangle = \langle h_\mu, e_\lambda \rangle$. Đây là hệ số của $m_\mu$ trong $e_\lambda = \sum_\nu M_{\lambda\nu} m_\nu$ (@prop:symf-zero-one), tức là $M_{\lambda\mu}$.
:::

::: solution exr:hinn-h1n
Viết $f = \sum_\mu c_\mu m_\mu$. Khi đó $\langle f, h_1^n \rangle = \langle h_{(1^n)}, f \rangle = c_{(1^n)}$, và hệ số của $x_1 \cdots x_n$ trong $f$ là $c_{(1^n)}$. Với $f = h_1^n = (x_1 + x_2 + \dots)^n$, hệ số của $x_1 \cdots x_n$ là số cách sắp thứ tự $n$ biến, tức là $n!$. Nó cũng bằng $N_{(1^n),(1^n)}$, số ma trận hoán vị.
:::

::: solution exr:hinn-kernel-finite
Đặt $x_i = 0$ với $i > a$ và $y_j = 0$ với $j > b$ trong @eq:hinn-kernel-hm. Giống như với $\pi_N$, đây là một đồng cấu vành, và nó giữ lại đúng các số hạng theo $x_1, \dots, x_a, y_1, \dots, y_b$. Ở vế trái, nó giữ các ma trận có $a_{ij} = 0$ bên ngoài hình chữ nhật $i \le a$, $j \le b$, nên ta được tích hữu hạn. Ở vế phải, $m_\lambda(y_1, \dots, y_b) = 0$ nếu $\ell(\lambda) > b$, theo @prop:symf-truncation.
:::

::: solution exr:hinn-omega-skew
Theo @cor:hinn-isometry và $\omega^2 = 1$, ta có $\langle \omega u, w \rangle = \langle \omega^2 u, \omega w \rangle = \langle u, \omega w \rangle$. Vậy với mỗi $w \in \Lambda$,
$$ \langle \omega(f^\perp g), w \rangle = \langle f^\perp g, \omega w \rangle = \langle g, f \, \omega w \rangle = \langle \omega g, \omega(f \, \omega w) \rangle = \langle \omega g, (\omega f) w \rangle = \langle (\omega f)^\perp \omega g, w \rangle . $$
Ở đây ta đã dùng sự kiện rằng $\omega$ là một đồng cấu vành. Bây giờ áp dụng $\omega$ cho quy tắc của $h_k^\perp$, với $\omega f$ và $\omega g$ thay cho $f$ và $g$. Vì $\omega h_i = e_i$, ta được $e_k^\perp (fg) = \sum_i (e_i^\perp f)(e_{k-i}^\perp g)$.
:::

::: solution exr:hinn-tables-333
Số đó là $55$. Đếm trực tiếp: chọn hai hàng đầu, mỗi hàng có tổng $3$ và các phần tử không lớn hơn các tổng theo cột còn lại, khi đó hàng thứ ba được xác định. Một chương trình chạy qua các hàng này tìm được $55$. Với `symfun`, dựng $h_3^3$ bằng `H` và `Mul`, rồi gọi `Inner`. Nó cho $\langle h_3^3, h_3^3 \rangle = N_{(3,3,3),(3,3,3)} = 55$, theo @exr:hinn-hh-tables.
:::

::: solution exr:hinn-no-monomial-orthonormal
Theo @exr:hinn-hh-tables, ma trận Gram của $h_2, h_{11}$ là $((1, 1), (1, 2))$. Cơ sở $m$ đối ngẫu với $h$, nên ma trận Gram của nó là ma trận nghịch đảo, $((2, -1), (-1, 1))$. Thật vậy, $m_2 = p_2$ và $m_{11} = e_2$, và $\langle p_2, e_2 \rangle = -1$. Vậy $\langle a m_2, b m_{11} \rangle = -ab$. Giá trị này bằng $0$ chỉ khi $a = 0$ hoặc $b = 0$, và khi đó hai vectơ không phải là một cơ sở.
:::

::: solution exr:hinn-lean-transpose
Phần tử `Aᵀ j i` là `A i j`. Vậy khẳng định là việc đổi thứ tự của hai tổng hữu hạn.

```lean
import Mathlib.LinearAlgebra.Matrix.Defs
import Mathlib.Algebra.BigOperators.Fin

open Finset Matrix

theorem sum_transpose_eq {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℕ) :
    ∑ j, ∑ i, Aᵀ j i = ∑ i, ∑ j, A i j := by
  simp only [Matrix.transpose_apply]
  exact Finset.sum_comm
```
:::

::: solution exr:hinn-gram-det
Các $h_\lambda$ và các $m_\lambda$ với $\lambda \vdash n$ đều là $\mathbb{Z}$-cơ sở của $\Lambda^n$ (@cor:symf-complete-generators, @prop:symf-ring-basis). Vậy $h_\lambda = \sum_\nu A_{\lambda\nu} m_\nu$ với một ma trận nguyên $A$ có ma trận nghịch đảo cũng là một ma trận nguyên. Khi đó $\det A \cdot \det A^{-1} = 1$ với hai số nguyên, nên $\det A = \pm 1$. Theo định nghĩa của dạng, $\langle h_\lambda, h_\mu \rangle = A_{\mu\lambda}$, nên ma trận Gram là $A^{\mathsf{T}}$, có định thức $\pm 1$. Dạng này xác định dương theo @cor:hinn-isometry. Một ma trận đối xứng thực của một dạng xác định dương có các trị riêng dương, nên định thức của nó dương. Do đó định thức bằng $1$. Với $n = 3$: $\det((1, 1, 1), (1, 2, 3), (1, 3, 6)) = 3 - 3 + 1 = 1$.
:::

::: solution exr:hinn-cycle-recursion
Đồ thị rỗng là đồ thị duy nhất không có đỉnh nào, nên $a_0 = 1$. Trên một hoặc hai đỉnh, không đỉnh nào có thể có hai đỉnh kề khác nhau, nên $a_1 = a_2 = 0$. Cho $n \ge 3$, và xét chu trình của một đồ thị $2$-chính quy $\Gamma$ chứa đỉnh $n$. Gọi $\ell \ge 3$ là độ dài của nó.

Nếu $\ell = 3$, chu trình là $\{n, i, j\}$ với một trong $\binom{n-1}{2}$ cặp $i < j$ nhỏ hơn $n$. Các chu trình còn lại tạo thành một đồ thị $2$-chính quy trên $n - 3$ đỉnh còn lại, sau khi ta đánh số lại các đỉnh này thành $1, \dots, n - 3$ theo thứ tự của chúng. Trường hợp này cho $\binom{n-1}{2} a_{n-3}$ đồ thị. Với $n = 3$, phần còn lại là rỗng, và $a_0 = 1$ đếm nó.

Nếu $\ell \ge 4$, gọi $u$ và $w$ là hai đỉnh kề của $n$. Hai đỉnh này không kề nhau trong $\Gamma$, vì một chu trình có độ dài ít nhất $4$ không có dây cung. Bỏ $n$ cùng với hai cạnh của nó, và thêm cạnh $\{u, w\}$. Kết quả $\Gamma'$ là một đồ thị $2$-chính quy trên $1, \dots, n - 1$ với một cạnh được đánh dấu $\{u, w\}$. Ngược lại, lấy một đồ thị $2$-chính quy trên $1, \dots, n - 1$ và một cạnh của nó. Đặt $n$ vào giữa cạnh này. Ta được một chu trình qua $n$ có độ dài ít nhất $4$, và hai ánh xạ này là nghịch đảo của nhau. Một đồ thị $2$-chính quy trên $n - 1$ đỉnh có $n - 1$ cạnh, nên trường hợp này cho $(n - 1) a_{n-1}$ đồ thị. Tổng của hai trường hợp là công thức truy hồi.
:::

::: solution exr:hinn-multigraphs
Một đa đồ thị không có khuyên trên $1, \dots, N$ là một cách chọn một bội $a_{ij} \ge 0$ cho mỗi cặp $i < j$. Đơn thức của nó là $\prod (x_i x_j)^{a_{ij}}$, một số hạng của tích các chuỗi hình học $1/(1 - x_i x_j)$. Như trong @sec:hinn-regular-graphs, tổng lấy theo mọi đa đồ thị có hữu hạn cạnh là một chuỗi có $\pi_N$ bằng tích hữu hạn này, và số cần đếm là một hệ số.

Với công thức, phần 3 của @lem:smb-exp-log với $A = t$ cho $1/(1 - t) = \exp \sum_{m \ge 1} t^m/m$. Bước 3 và Bước 4 của chứng minh @thm:hinn-regular-graphs vẫn đúng mà không cần thay đổi gì, với $1$ thay cho $(-1)^{m-1}$.

Với $k = 2$, một đa đồ thị như vậy là một tập các chu trình có độ dài ít nhất $3$ và các cạnh kép, phủ mọi đỉnh. Với $n = 1, \dots, 5$, ta được $0$, $1$, $1$, $3 + 3 = 6$ và $12 + \binom{5}{2} = 22$. Với $n = 4$, $3$ đồ thị đến từ các chu trình và $3$ đồ thị đến từ hai cạnh kép. Với $n = 5$, một cạnh kép cần một tam giác trên ba đỉnh còn lại. Một phép đếm trực tiếp bằng chương trình xác nhận các số này và cho $130$ với $n = 6$.
:::

::: solution exr:hinn-lattice-norm-one
Nếu $u_1, \dots, u_r$ là một $\mathbb{Z}$-cơ sở trực chuẩn, thì các vectơ này có chuẩn $1$ và $V$ là bao tuyến tính của chúng.

Ngược lại, gọi $S$ là tập các vectơ có chuẩn $1$, và cho $u, v \in S$. Trước hết cho $u, v$ phụ thuộc tuyến tính, nên $c v = d u$ với các số nguyên $c, d$ không đồng thời bằng $0$. Khi đó $c^2 = c^2 \langle v, v \rangle = d^2 \langle u, u \rangle = d^2$, nên $v = \pm u$. Bây giờ cho $u, v$ độc lập tuyến tính, và đặt $b = \langle u, v \rangle \in \mathbb{Z}$. Khi đó $u - b v \ne 0$, nên $0 < \langle u - b v, u - b v \rangle = 1 - 2b^2 + b^2 = 1 - b^2$. Do đó $b = 0$.

Vậy $S$ là hợp của các cặp $\{u, -u\}$, và các vectơ thuộc các cặp khác nhau trực giao với nhau. Lấy một vectơ từ mỗi cặp. Các vectơ trực giao $w_1, \dots, w_s$ có chuẩn $1$ thì độc lập tuyến tính: nếu $\sum c_i w_i = 0$, ghép với $w_j$ để được $c_j = 0$. Vậy $s \le r$, và các vectơ đã chọn tạo thành một tập hữu hạn. Theo giả thiết, $V$ là bao tuyến tính của chúng, nên chúng là một $\mathbb{Z}$-cơ sở, và cơ sở đó trực chuẩn. Với $\Lambda^n$ và dạng Hall, điều này cho lại @prop:hinn-orthonormal-unique: cơ sở đó là tập $S$, sai khác dấu.
:::
