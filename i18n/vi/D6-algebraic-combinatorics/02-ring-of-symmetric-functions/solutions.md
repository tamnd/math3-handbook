---
title: "Lời giải"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/solutions.md
source_hash: "75ec61bd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:symf-opening
1. Quy tắc $p_k = p_{k-2} + p_{k-3}$ cho $p_{11} = 12 + 10 = 22$, $p_{12} = 17 + 12 = 29$, $p_{13} = 22 + 17 = 39$ và $p_{14} = 29 + 22 = 51$. Số $12$ không chia hết $29$.
2. Các số là $1, 3, 4, 7, 11, 18, 29$. Chỉ $k = 1$ và $k = 6$ chia hết số tương ứng, vì $6 \mid 18$. Với các số nguyên tố $k = 2, 3, 5, 7$, số dư là $1$. Ở đây $u + v = 1$, còn với đa thức bậc ba của phần mở đầu thì $a + b + c = 0$.
3. Tích $(a + b + c)(ab + ac + bc)$ là tổng của sáu số hạng cộng với $3abc$. Vậy tổng cần tìm là $(a + b + c)(ab + ac + bc) - 3abc$.
:::

::: answer chk:symf-polynomials
1. Đa thức thứ nhất và đa thức thứ ba thuộc $\Lambda_3$. Phép đổi chỗ $x_1$ và $x_2$ biến đa thức thứ hai thành $x_2^2 x_1 + x_1^2 x_3 + x_3^2 x_2$, và đây là một đa thức khác.
2. Các số mũ là các cách sắp xếp của $2, 2, 1, 0$, nên có $4!/2! = 12$ đơn thức.
3. Các phân hoạch của $4$ thành nhiều nhất hai phần là $(4)$, $(3, 1)$ và $(2, 2)$. Vậy hạng bằng $3$, và $x_1^4 + x_2^4$, $x_1^3 x_2 + x_1 x_2^3$, $x_1^2 x_2^2$ là một cơ sở.
:::

::: answer chk:symf-ring
1. Chỉ có $\sum_i x_i^2$. Chuỗi thứ hai có bậc không bị chặn, và phép đổi chỗ $x_1$ và $x_2$ làm nó thay đổi. Trong chuỗi thứ ba, đơn thức $x_1$ đến từ vô hạn số hạng, nên nó không có hệ số trong $\mathbb{Z}$.
2. $m_1 m_2 = m_3 + m_{21}$. Mỗi tích $x_i \cdot x_j^2$ có nhiều nhất hai biến, nên phép tính trong $x_1, x_2$ cho thấy mọi hệ số. Quy tắc tổng quát của @prop:symf-truncation đòi hỏi ba biến.
3. $f = m_{1111} = e_4$. Ánh xạ $\pi_3$ là đơn ánh trên $\Lambda^3$ theo @prop:symf-truncation.
:::

::: answer chk:symf-elementary
1. Một ma trận $0$-$1$ có tổng theo hàng $(2, 2)$ và tổng theo cột $(2, 1, 1)$ có $1, 1$ ở cột 1. Mỗi cột trong hai cột còn lại có một số $1$, ở hàng 1 hoặc ở hàng 2, và mỗi hàng có tổng bằng 2. Điều đó cho $M_{(2,2),(2,1,1)} = 2$. Với các tổng theo cột $(1, 1, 1, 1)$, ta chọn hai cột của hàng 1, nên $M = \binom{4}{2} = 6$. Với $M_{(2,2),(2,2)} = 1$ và $M_{(2,2),\mu} = 0$ khi $\mu = (4), (3, 1)$, ta được $e_{22} = m_{22} + 2 m_{211} + 6 m_{1111}$.
2. $m_{21} = e_1 e_2 - 3 e_3$. Nhân $e_1$ với $e_2$ như trong câu hỏi cuối cùng của @sec:symf-opening.
3. Bước 2 trừ đi $c \, e_{\lambda'}$ để bỏ số hạng $c \, m_\lambda$. Với một số $2$ trên đường chéo, bước này cần $\frac{c}{2} e_{\lambda'}$, và phần tử này có hệ số ngoài $\mathbb{Z}$ nếu $c$ lẻ.
:::

::: answer chk:symf-complete
1. $h_2 - e_1 h_1 + e_2 = (m_2 + m_{11}) - (m_2 + 2 m_{11}) + m_{11} = 0$.
2. Với $e_3 = 0$ trong hai biến, $h_3 = e_1^3 - 2 e_1 e_2$. Tại $x_1 = x_2 = 1$, cả hai vế bằng $4$: có bốn đơn thức bậc 3, và $8 - 2 \cdot 2 = 4$.
3. Từ $m_{21} = e_2 e_1 - 3 e_3$, ta được $\omega(m_{21}) = h_2 h_1 - 3 h_3 = (m_3 + 2 m_{21} + 3 m_{111}) - 3 (m_3 + m_{21} + m_{111}) = -2 m_3 - m_{21}$.
:::

::: answer chk:symf-power-sums
1. $p_1 = h_1$, $p_2 = 2 h_2 - h_1^2$ và $p_3 = 3 h_3 - p_1 h_2 - p_2 h_1 = 3 h_3 - 3 h_1 h_2 + h_1^3$.
2. $z_3 = 3$, $z_{21} = 2$ và $z_{111} = 6$. Tổng là $\frac{1}{3} + \frac{1}{2} + \frac{1}{6} = 1$.
3. Ở đây $p_1 = 1$, nên $p_5 \equiv p_1^5 = 1 \pmod{5}$. Thật vậy, $p_5 = 11 = 2 \cdot 5 + 1$.
:::

::: answer chk:symf-specializations
1. Tính trực tiếp, $e_2(1, q, q^2) = q + q^2 + q^3$. Mệnh đề cho $q \binom{3}{2}_q = q (1 + q + q^2)$, và đây là cùng một đa thức.
2. Giá trị $1 + 1 + 1 + \cdots$ có vô hạn số hạng khác 0 bậc $0$, nên nó không là một phần tử của $\mathbb{Z}$. Với $x_i = q^{i-1}$, bậc của các số hạng tăng lên, và mỗi hệ số của chuỗi theo $q$ là một tổng hữu hạn.
3. Cả $\operatorname{ex}$ và $\operatorname{ex} \circ \omega$ là các đồng cấu vành trên $\Lambda_{\mathbb{Q}} = \mathbb{Q}[p_1, p_2, \dots]$. Chúng bằng nhau trên các phần tử sinh: $\omega(p_1) = p_1$, và $\omega(p_k) = \pm p_k$ được biến thành $0$ khi $k \ge 2$. Vậy chúng bằng nhau.
:::

::: answer chk:symf-plethysm
1. Với $h_2 = \frac{1}{2}(p_1^2 + p_2)$, ta được $p_2[h_2] = \frac{1}{2}(p_2^2 + p_4)$ và $h_2[p_2] = \frac{1}{2}(p_2^2 + p_4)$. Hai hàm này bằng nhau.
2. Với $e_2 = \frac{1}{2}(p_1^2 - p_2)$ và $p_k[c] = c$, ta được $e_2[2] = \frac{1}{2}(4 - 2) = 1$ và $e_2[-2] = \frac{1}{2}(4 + 2) = 3$.
3. $h_2[p_1 + p_1] = h_2 + h_1 h_1 + h_2 = 2 h_2 + h_1^2$. Đây là $h_2(x_1, x_1, x_2, x_2, \dots)$, theo phần 2 của @prop:symf-plethysm.
:::

## Bài tập

::: solution exr:symf-m21-three
Các đơn thức là $x_1^2 x_2$, $x_1^2 x_3$, $x_2^2 x_1$, $x_2^2 x_3$, $x_3^2 x_1$ và $x_3^2 x_2$. Tại $(1, 2, 3)$, chúng bằng $2, 3, 4, 12, 9, 18$, với tổng $48$. Ngoài ra $e_1 = 6$, $e_2 = 2 + 3 + 6 = 11$ và $e_3 = 6$, và $6 \cdot 11 - 3 \cdot 6 = 48$.
:::

::: solution exr:symf-p3
Đẳng thức thứ hai của @eq:symf-newton với $n = 1, 2, 3$ cho $p_1 = e_1$, rồi $p_2 = e_1 p_1 - 2 e_2 = e_1^2 - 2 e_2$, rồi

$$ p_3 = e_1 p_2 - e_2 p_1 + 3 e_3 = e_1^3 - 3 e_1 e_2 + 3 e_3 . $$

Theo @eq:symf-vieta, $t^3 - t - 1 = t^3 - e_1 t^2 + e_2 t - e_3$ tại các nghiệm. Vậy $e_1 = 0$, $e_2 = -1$, $e_3 = 1$ và $p_3 = 3$, như trong bảng của @sec:symf-opening.
:::

::: solution exr:symf-h3
Theo @eq:symf-eh, $h_n = \sum_{i=1}^{n} (-1)^{i-1} e_i h_{n-i}$. Vậy $h_1 = e_1$, $h_2 = e_1 h_1 - e_2 = e_1^2 - e_2$ và

$$ h_3 = e_1 h_2 - e_2 h_1 + e_3 = e_1^3 - 2 e_1 e_2 + e_3 . $$

Ánh xạ $\omega$ là một đồng cấu vành với $\omega(e_i) = h_i$ và $\omega(h_3) = e_3$ theo @thm:symf-omega. Vậy $e_3 = h_1^3 - 2 h_1 h_2 + h_3$.
:::

::: solution exr:symf-e21-h21
Trong $m_{11} \cdot m_1$, một số hạng $x_i x_j \cdot x_k$ với $k \in \{i, j\}$ cho một đơn thức $x_a^2 x_b$. Mỗi đơn thức như vậy xuất hiện một lần, từ cặp $\{a, b\}$ và $k = a$. Một số hạng với $k \notin \{i, j\}$ cho $x_i x_j x_k$, và mỗi đơn thức như vậy đến từ ba cách chọn $k$. Vậy $e_2 e_1 = m_{21} + 3 m_{111}$, như trong @ex:symf-matrices-21. Tương tự, $m_2 m_1 = m_3 + m_{21}$. Với $h_2 = m_2 + m_{11}$, ta được

$$ h_2 h_1 = m_3 + 2 m_{21} + 3 m_{111} . $$
:::

::: solution exr:symf-z-four
Các giá trị là $z_4 = 4$, $z_{31} = 3$, $z_{22} = 2^2 \cdot 2! = 8$, $z_{211} = 2 \cdot 2! = 4$ và $z_{1111} = 4! = 24$. Khi đó

$$ \frac{1}{4} + \frac{1}{3} + \frac{1}{8} + \frac{1}{4} + \frac{1}{24} = \frac{6 + 8 + 3 + 6 + 1}{24} = 1 . $$

Tại $x_1 = 1$ và $x_i = 0$ với $i \ge 2$, mỗi $p_k$ nhận giá trị $1$, nên mỗi $p_\lambda$ cũng vậy. Ngoài ra $h_4$ nhận giá trị $1$. Vậy @eq:symf-power-expansions cho $\sum_{\lambda \vdash 4} 1/z_\lambda = 1$. Theo ngôn ngữ của D2: có $4!/z_\lambda$ hoán vị có kiểu chu trình $\lambda$, và tất cả các hoán vị này hợp lại là $4!$ hoán vị.
:::

::: solution exr:symf-quartic
Theo @eq:symf-vieta, $e_1 = -a$, $e_2 = b$, $e_3 = -c$ và $e_4 = d$. Vậy $\sum x_i^2 = p_2 = e_1^2 - 2 e_2 = a^2 - 2b$.

Với tổng thứ hai, ta cần $m_{22}$. Theo @prop:symf-zero-one, $e_2^2 = m_{22} + 2 m_{211} + 6 m_{1111}$, với các số $M_{(2,2),(2,1,1)} = 2$ và $M_{(2,2),(1,1,1,1)} = 6$. Như trong @exr:symf-e21-h21, $e_1 e_3 = m_{211} + 4 m_{1111}$, và $e_4 = m_{1111}$. Vậy

$$ m_{22} = e_2^2 - 2 e_1 e_3 + 2 e_4 = b^2 - 2ac + 2d . $$

Với $x^4 - 1$, ta có $a = b = c = 0$ và $d = -1$. Các nghiệm là $1, -1, i, -i$, và bình phương của chúng là $1, 1, -1, -1$. Tổng các bình phương là $0 = a^2 - 2b$. Các tích của hai trong các bình phương này là $1$ hai lần và $-1$ bốn lần, với tổng $-2 = 2d$.
:::

::: solution exr:symf-newton-short
Chứng minh thứ nhất. Áp dụng $\pi_n$ vào đẳng thức thứ hai của @eq:symf-newton với chỉ số $k$. Ánh xạ này biến $e_j$ thành $0$ khi $j > n$. Vế trái $k e_k$ trở thành $0$, và các số hạng có $k - j > n$ cũng vậy. Đặt $i = k - j$. Phần còn lại là

$$ \sum_{i=0}^{n} (-1)^{k-i-1} p_{k-i} e_i = 0 . $$

Nhân với $(-1)^{k-1}$ và chuyển số hạng $i = 0$ sang vế kia. Điều này cho quy tắc.

Chứng minh thứ hai. Đặt $t = x_j$ trong @eq:symf-vieta. Khi đó $x_j^n - e_1 x_j^{n-1} + \cdots + (-1)^n e_n = 0$. Nhân với $x_j^{k-n}$ và cộng trên $j = 1, \dots, n$. Điều này cho $p_k - e_1 p_{k-1} + \cdots + (-1)^n e_n p_{k-n} = 0$.

Với phần mở đầu, $n = 3$, $e_1 = 0$, $e_2 = -1$ và $e_3 = 1$. Quy tắc là $p_k = p_{k-2} + p_{k-3}$ với $k \ge 4$.
:::

::: solution exr:symf-transpose
Chuyển vị của một ma trận $0$-$1$ có tổng theo hàng $\lambda$ và tổng theo cột $\mu$ là một ma trận $0$-$1$ có tổng theo hàng $\mu$ và tổng theo cột $\lambda$. Phép chuyển vị là một song ánh giữa hai tập này, vì nó là nghịch đảo của chính nó. Vậy $M_{\lambda\mu} = M_{\mu\lambda}$.

Với $n = 3$, ta có $e_3 = m_{111}$, $e_{21} = m_{21} + 3 m_{111}$ và $e_{111} = e_1^3 = m_3 + 3 m_{21} + 6 m_{111}$. Theo thứ tự $(3), (2, 1), (1, 1, 1)$ cho các hàng và các cột, ma trận là

$$ \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 3 \\ 1 & 3 & 6 \end{pmatrix} , $$

và ma trận này đối xứng.
:::

::: solution exr:symf-ex-m
Cho $\lambda \vdash n$. Theo @prop:symf-exponential, $\operatorname{ex}(m_\lambda)$ bằng $t^n/n!$ nhân với hệ số của $x_1 x_2 \cdots x_n$ trong $m_\lambda$. Đơn thức đó có trong $m_\lambda$ khi và chỉ khi $\lambda = (1^n)$, và khi đó nó xuất hiện một lần. Vậy $\operatorname{ex}(m_{(1^n)}) = t^n/n!$, và $\operatorname{ex}(m_\lambda) = 0$ với mọi $\lambda$ khác.

Theo @prop:symf-zero-one, $e_\lambda = \sum_\mu M_{\lambda\mu} m_\mu$, nên $\operatorname{ex}(e_\lambda) = M_{\lambda,(1^n)} \, t^n/n!$. Một ma trận $0$-$1$ có các tổng theo cột bằng $1$ có một số $1$ ở mỗi cột trong $n$ cột của nó. Hàng $i$ có $\lambda_i$ số $1$ như vậy. Vậy ma trận là một cách đặt $n$ cột vào các hàng có cỡ $\lambda_1, \lambda_2, \dots$, và $M_{\lambda,(1^n)} = n!/\prod_i \lambda_i!$. Điều này cho $\operatorname{ex}(e_\lambda) = t^n / \prod_i \lambda_i! = \prod_i t^{\lambda_i}/\lambda_i!$, đúng như tính chất đồng cấu cho biết.
:::

::: solution exr:symf-fermat-roots
Gọi $x_1, \dots, x_n$ là các nghiệm. Theo @eq:symf-vieta, các số $e_k(x_1, \dots, x_n)$ là các hệ số của $f$, sai khác một dấu, nên chúng là số nguyên. Cho $g \in \Lambda$. Theo @thm:symf-fundamental, $g = G(e_1, e_2, \dots)$ với một đa thức $G$ có hệ số trong $\mathbb{Z}$. Khi đó $\pi_n(g) = G(e_1, \dots, e_n, 0, 0, \dots)$, và giá trị của nó tại các nghiệm là một số nguyên.

Theo @prop:symf-prime, có một $g \in \Lambda$ sao cho $p_1^q - p_q = q g$. Tại các nghiệm, điều này cho $p_q \equiv p_1^q \pmod{q}$, vì $g$ có giá trị nguyên. Ở đây $p_1$ là một số nguyên. Số này đồng dư theo môđun $q$ với một số nguyên dương, nên [[fermat-little-theorem|định lý Fermat nhỏ]] (@cor:pol-fermat) cho $p_1^q \equiv p_1 \pmod{q}$.
:::

::: solution exr:symf-perrin-compute
Với mỗi $k$, chạy quy tắc $p_j = p_{j-2} + p_{j-3}$ của @exr:symf-newton-short theo môđun $k$, từ $p_1 = 0$, $p_2 = 2$, $p_3 = 3$, đến $j = k$. Việc này mất khoảng $k$ phép cộng các số nhỏ hơn $k$, nên khoảng $500\,000$ bước cho mọi $k \le 1000$. Không số nào vượt quá $2k$.

Với $k = 1, \dots, 12$, các số dư là $0, 0, 0, 2, 0, 5, 0, 2, 3, 7, 0, 5$. Đến $1000$, các số $k$ sao cho $k \mid p_k$ là $k = 1$ và $168$ số nguyên tố không quá $1000$. Không có hợp số nào không quá $1000$ chia hết $p_k$ tương ứng. Điều này phù hợp với @ex:symf-271441, trong đó hợp số $k$ đầu tiên sao cho $k \mid p_k$ là $271441$.
:::

::: solution exr:symf-lean-newton
Với $k = 2$, định lý nói rằng $p_2 = (-1)^3 \cdot 2 \, e_2 - \sum (-1)^{a_1} e_{a_1} p_{a_2}$, trong đó tổng lấy trên các cặp $(a_1, a_2)$ với $a_1 + a_2 = 2$ và $0 < a_1 < 2$. Cặp duy nhất là $(1, 1)$, nên $p_2 = -2 e_2 + e_1 p_1$. Với $e_1 = p_1$, đây là khẳng định cần chứng minh.

```lean
import Mathlib.RingTheory.MvPolynomial.Symmetric.NewtonIdentities

open MvPolynomial Finset

variable (σ : Type*) [Fintype σ] (R : Type*) [CommRing R]

example : 2 * esymm σ R 2 = psum σ R 1 ^ 2 - psum σ R 2 := by
  have h := psum_eq_mul_esymm_sub_sum σ R 2 (by norm_num)
  have h1 : esymm σ R 1 = psum σ R 1 := by rw [esymm_one, psum_one]
  have hs : {a ∈ antidiagonal 2 | a.1 ∈ Set.Ioo 0 2} = ({(1, 1)} : Finset (ℕ × ℕ)) := by
    decide
  rw [hs, sum_singleton, h1] at h
  rw [h]
  push_cast
  ring
```

Các bổ đề `esymm_one` và `psum_one` viết $e_1$ và $p_1$ thành $\sum_i X_i$. Tập các cặp là một phép tính hữu hạn, và `decide` thực hiện phép tính đó. Phần còn lại là một phép tính trong một vành giao hoán.
:::

::: solution exr:symf-m-denominators
Trong $\Lambda^2$, ta có $p_2 = m_2$ và $p_{11} = m_2 + 2 m_{11}$. Vậy $a p_2 + b p_{11} = (a + b) m_2 + 2b \, m_{11}$, và hệ số của $m_{11}$ là số chẵn. Vậy $m_{11}$ không thuộc nhóm con này.

Trong trường hợp tổng quát, một số hạng của tích $p_\lambda = \prod_j p_{\lambda_j}$ là một tích các lũy thừa $x_{i_j}^{\lambda_j}$. Số hạng đó là $x_1 x_2 \cdots x_n$ chỉ khi mọi $\lambda_j$ bằng $1$. Với $\lambda = (1^n)$, hệ số của $x_1 \cdots x_n$ trong $p_1^n$ là $n!$, mỗi thứ tự của các biến cho một. Vậy hệ số của $m_{(1^n)}$ trong mỗi phần tử của nhóm con là một bội của $n!$. Vì $e_n = m_{(1^n)}$, ta cần $n! \mid N$.

Ngược lại, @eq:symf-power-expansions cho $n! \, e_n = \sum_{\lambda \vdash n} \varepsilon_\lambda \frac{n!}{z_\lambda} p_\lambda$. Theo @lem:pol-cycle-type-count, $n!/z_\lambda$ là số các hoán vị có kiểu chu trình $\lambda$, một số nguyên. Vậy $N = n!$. Với $n = 2$, đây lại là phần thứ nhất, vì $e_2 = m_{11}$.
:::

::: solution exr:symf-power-index
Viết $p_\lambda = \sum_\mu R_{\lambda\mu} m_\mu$. Hệ số $R_{\lambda\mu}$ là hệ số của $x^\mu = x_1^{\mu_1} x_2^{\mu_2} \cdots$. Một số hạng của $\prod_j p_{\lambda_j}$ là một cách chọn một biến $x_{i(j)}$ cho mỗi phần $\lambda_j$. Số hạng đó cho $x^\mu$ khi và chỉ khi, với mỗi $i$, tổng của các phần $\lambda_j$ có $i(j) = i$ bằng $\mu_i$.

Bước 1: $R_{\lambda\mu} \ne 0$ kéo theo $\lambda \le \mu$. Mỗi phần của $\mu$ là tổng của một khối gồm các phần của $\lambda$, và các khối rời nhau. Các phần $\lambda_1, \dots, \lambda_k$ nằm trong nhiều nhất $k$ khối. Tổng của các khối này ít nhất bằng $\lambda_1 + \cdots + \lambda_k$, và nhiều nhất bằng $\mu_1 + \cdots + \mu_k$.

Bước 2: $R_{\lambda\lambda} = \prod_i m_i(\lambda)!$. Đặt $\ell = \ell(\lambda)$. Mỗi biến trong $x_1, \dots, x_\ell$ cần một tổng dương, nên nó nhận ít nhất một trong $\ell$ phần. Vậy nó nhận đúng một phần, và ánh xạ $j \mapsto i(j)$ là một hoán vị của $\{1, \dots, \ell\}$ với $\lambda_{i(j)} = \lambda_j$. Có $\prod_i m_i(\lambda)!$ hoán vị như vậy.

Bước 3: chỉ số. Ta sắp các phân hoạch của $n$ theo thứ tự từ điển của @sec:symf-elementary, thứ tự này mở rộng thứ tự trội. Các $m_\mu$ là một cơ sở của $\Lambda^n$ theo @prop:symf-ring-basis. Theo Bước 1, hàng $\lambda$ của $R$ có các phần tử khác 0 tại các $\mu \ge \lambda$, và theo Bước 2, phần tử của hàng này tại $\lambda$ là $d_\lambda = \prod_i m_i(\lambda)! > 0$. Gọi $H$ là nhóm con được sinh bởi các hàng. Gọi $N$ là số phân hoạch của $n$. Mỗi vectơ $v \in \mathbb{Z}^N$ đồng dư theo môđun $H$ với một vectơ sao cho $0 \le v_\mu < d_\mu$ với mọi $\mu$. Để được vectơ đó, ta đi qua các $\mu$ theo thứ tự tăng và trừ đi một bội của hàng $\mu$; việc này chỉ thay đổi các phần tử đứng sau. Hai vectơ như vậy không đồng dư với nhau. Nếu hiệu của chúng là $\sum_\lambda c_\lambda \cdot (\text{hàng } \lambda)$ với các $c_\lambda$ không đồng thời bằng $0$, gọi $\lambda$ là chỉ số nhỏ nhất sao cho $c_\lambda \ne 0$. Phần tử của hiệu tại $\lambda$ là $c_\lambda d_\lambda$, và giá trị tuyệt đối của nó nhỏ hơn $d_\lambda$. Điều đó không thể xảy ra. Vậy chỉ số là $\prod_{\lambda \vdash n} d_\lambda$.

Với $n = 1, \dots, 6$, chỉ số là $1, 2, 6, 96, 2880, 9953280$.
:::

::: solution exr:symf-graphs
Hàm $e_2 = \sum_{i < j} x_i x_j$ là một tổng của các đơn thức $y_{ij} = x_i x_j$ có hệ số 1. Theo phần 2 của @prop:symf-plethysm, $h_n[e_2] = h_n(y_{12}, y_{13}, y_{23}, \dots)$. Đây là tổng của mọi đơn thức bậc $n$ theo các $y_{ij}$, mỗi đơn thức một lần. Một đơn thức như vậy là một danh sách $n$ cặp $\{i, j\}$ với $i \ne j$, có lặp và không kể thứ tự. Đó là một đồ thị $G$ có $n$ cạnh và không có khuyên, trong đó hai đỉnh có thể được nối bởi nhiều cạnh. Đơn thức này là $\prod_i x_i^{d_G(i)}$, trong đó $d_G(i)$ là bậc của đỉnh $i$.

Hệ số của $m_\lambda$ là hệ số của $x_1^{\lambda_1} \cdots x_\ell^{\lambda_\ell}$, với $\ell = \ell(\lambda)$. Vậy nó là số các đồ thị như vậy sao cho $d_G(i) = \lambda_i$ với $i \le \ell$ và không có cạnh nào tại các đỉnh khác. Đó là các đồ thị trên các đỉnh $1, \dots, \ell$ của bài tập. Các đỉnh có tên, nên hai đồ thị chỉ khác nhau bởi một phép đổi tên được đếm là hai đồ thị khác nhau.

Với $n = 2$, tổng các bậc là $4$. Một đồ thị không có khuyên và có hai cạnh thì không có đỉnh nào bậc $4$ hoặc bậc $3$. Các bậc $(2, 2)$ cần hai cạnh giữa 1 và 2. Các bậc $(2, 1, 1)$ cần các cạnh $\{1, 2\}$ và $\{1, 3\}$. Các bậc $(1, 1, 1, 1)$ cần hai cạnh rời nhau, và có 3 cách. Vậy $h_2[e_2] = m_{22} + m_{211} + 3 m_{1111}$.
:::

::: solution exr:symf-integer-values
Ta có $m_{21} = \sum_{i < j} x_i x_j (x_i + x_j)$. Với các số nguyên $a, b$, số $ab(a + b)$ là số chẵn. Điều này đúng nếu $a$ hoặc $b$ chẵn, và nếu cả hai đều lẻ thì $a + b$ chẵn. Vậy mỗi số hạng của $m_{21}$ là chẵn tại một điểm của $\mathbb{Z}^n$, và $\frac{1}{2} m_{21}$ có giá trị nguyên.

Với $n \ge 2$, đa thức $m_{21}(x_1, \dots, x_n)$ khác 0. Theo @prop:symf-monomial-basis, các $m_\lambda$ với $\ell(\lambda) \le n$ là một cơ sở của $\Lambda_n$ trên $\mathbb{Z}$, và chúng độc lập tuyến tính trên $\mathbb{Q}$. Hệ số của $m_{21}$ trong $\frac{1}{2} m_{21}$ là $\frac{1}{2}$. Vậy $\frac{1}{2} m_{21} \notin \Lambda_n$.

Trong một biến, một đa thức thuần nhất là $c x^d$. Giá trị của nó tại $x = 1$ là $c$. Vậy $c \in \mathbb{Z}$ nếu mọi giá trị tại các số nguyên là số nguyên.
:::

::: solution exr:symf-quintic
Đặt $D = \prod_{i < j} (x_i - x_j)^2$. Đa thức này không đổi dưới một hoán vị của các nghiệm, nên $D \in \Lambda_5$, và nó thuần nhất bậc 20. Theo @thm:symf-fundamental, nó là một đa thức theo $e_1, \dots, e_5$ với hệ số nguyên, và mỗi đơn thức $e_1^{a_1} \cdots e_5^{a_5}$ của nó có $\sum_k k a_k = 20$. Theo @eq:symf-vieta, các nghiệm của $x^5 + ax + b$ có $e_1 = e_2 = e_3 = 0$, $e_4 = a$ và $e_5 = -b$. Các đơn thức duy nhất còn lại là $e_4^5$ và $e_5^4$, vì $4 a_4 + 5 a_5 = 20$ chỉ có các nghiệm $(5, 0)$ và $(0, 4)$ trong $\mathbb{N}$. Vậy $D = \alpha a^5 + \beta b^4$ với các số nguyên $\alpha$ và $\beta$ không phụ thuộc vào $a$ và $b$.

Gọi $f$ là đa thức $x^5 + ax + b$. Khi đó $f'(x_i) = \prod_{j \ne i} (x_i - x_j)$. Tích trên $i$ chứa mỗi cặp $i < j$ hai lần, một lần dưới dạng $x_i - x_j$ và một lần dưới dạng $x_j - x_i$. Vậy $\prod_i f'(x_i) = (-1)^{10} D = D$.

Với $a = 0$, ta được $f' = 5 x^4$ và $D = 5^5 (x_1 \cdots x_5)^4 = 3125 \, e_5^4 = 3125 \, b^4$. Vậy $\beta = 3125$.

Với $b = 0$, ta được $f = x(x^4 + a)$ và $f' = 5 x^4 + a$. Các nghiệm là $0$ và bốn số $y$ sao cho $y^4 = -a$. Khi đó $f'(0) = a$ và $f'(y) = -5a + a = -4a$. Vậy $D = a \cdot (-4a)^4 = 256 \, a^5$, và $\alpha = 256$.
:::
