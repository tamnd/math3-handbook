---
title: Một entropy tương đối giảm dần
source: content/C23-mathematical-biology/03-structured-populations/07-popm-relative-entropy.md
source_hash: "0d3da623"
translator: agent
reviewed_by: ""
---

@thm:popm-growth cho giới hạn của $\lambda^{-t} A^t n$ từ các trị riêng. Một chứng minh thứ hai chỉ dùng một bất đẳng thức, là bất đẳng thức Jensen, và cho cả một họ các đại lượng giảm dọc theo mọi nghiệm. Mỗi hàm lồi cho một đại lượng như vậy.

## Bối cảnh

Cho $A$ là một ma trận thực cỡ $m \times m$ với $a_{ij} \ge 0$ khi $i \ne j$, và cho $A + cI$ bất khả quy với một $c > 0$ sao cho $A + cI \ge 0$. Với $n(0) \in \mathbb{R}^m$, đặt $n(t) = e^{tA} n(0)$, nghiệm của $n' = A n$ ([[matrix-exponential|hàm mũ ma trận]]). Nghiệm Perron của $A + cI$, trừ đi $c$, là một trị riêng thực $\lambda$ của $A$. Mỗi trị riêng $\mu$ của $A$ có $\operatorname{Re} \mu + c \le \lvert \mu + c \rvert \le \lambda + c$, nên $\lambda = s(A)$, phần thực lớn nhất. Theo @thm:man-perron-frobenius, áp dụng cho $A + cI$ và cho ma trận chuyển vị của nó,
$$ A w = \lambda w , \qquad v^{\mathsf T} A = \lambda v^{\mathsf T} , \qquad w > 0 , \quad v > 0 , \quad \sum_{i=1}^m v_i w_i = 1 . $$ {#eq:popm-entropy-vectors}
So sánh mỗi $n_i(t)$ với nghiệm ổn định $e^{\lambda t} w$, và đặt
$$ u_i(t) = \frac{e^{-\lambda t} n_i(t)}{w_i} . $$ {#eq:popm-entropy-ratio}
Nếu $n(0)$ là một bội $c_0 w$, thì $u_i(t) = c_0$ với mọi $i$ và $t$.

::: definition def:popm-general-entropy (Entropy tương đối tổng quát) {lean="none: một đại lượng của bộ sách, không có tương ứng trong Mathlib"}
Cho $J \subseteq \mathbb{R}$ là một khoảng và $H : J \to \mathbb{R}$ lồi, và cho $u_i(t) \in J$ với mọi $i$. **Entropy tương đối tổng quát** của $n(t)$ ứng với $H$ là
$$ \mathcal{H}(t) = \sum_{i=1}^m v_i w_i \, H\big( u_i(t) \big) . $$ {#eq:popm-general-entropy}
:::

Tên gọi này lấy từ tiêu đề một bài báo của Michel, Mischler và Perthame [@michelmischlerperthame2005]. Với $H(x) = x \ln x$ trên $[0, \infty)$, nó là một dạng có trọng số của [[relative-entropy|entropy tương đối]] trong xác suất. Với $H(x) = x$, nó là $e^{-\lambda t} v^{\mathsf T} n(t)$, tổng giá trị sinh sản chia cho $e^{\lambda t}$.

## Bất đẳng thức

::: theorem thm:popm-relative-entropy (Entropy tương đối giảm) {lean="none: Mathlib có bất đẳng thức Jensen cho các tổng hữu hạn, ConvexOn.map_sum_le, nhưng không có các vectơ Perron của một ma trận có các phần tử mang cả hai dấu"}
Cho $A$, $\lambda$, $v$ và $w$ như trong @eq:popm-entropy-vectors, và cho $H : J \to \mathbb{R}$ lồi, với $u_i(0) \in J$ với mọi $i$.

1. Với mọi $t \ge 0$, ta có $u_i(t) \in J$, và $\mathcal{H}$ không tăng trên $[0, \infty)$.
2. Nếu $J$ mở và $H$ thuộc lớp $C^1$, thì $\mathcal{H}$ khả vi và
$$ \frac{d \mathcal{H}}{dt} = - \sum_{i \ne j} v_i \, a_{ij} \, w_j \Big[ H(u_j) - H(u_i) - H'(u_i) (u_j - u_i) \Big] \le 0 . $$ {#eq:popm-entropy-derivative}
:::

::: proof
*Phần 1.* Cố định $h > 0$ và đặt $P = e^{hA}$. Đặt $B = A + cI \ge 0$. Các ma trận $hA$ và $chI$ giao hoán, nên $P = e^{-ch} e^{hB}$. Chuỗi của $e^{hB}$ có các số hạng $\ge 0$, nên $P \ge 0$. Từ $A w = \lambda w$, chuỗi này cho $P w = e^{\lambda h} w$, và cũng như vậy $v^{\mathsf T} P = e^{\lambda h} v^{\mathsf T}$. Đặt
$$ \pi_{ij} = e^{-\lambda h} \, P_{ij} \, \frac{w_j}{w_i} \ge 0 , \qquad \sum_j \pi_{ij} = \frac{e^{-\lambda h} (P w)_i}{w_i} = 1 . $$
Vậy mỗi hàng của $(\pi_{ij})$ là một vectơ xác suất. Vì $n(t + h) = P n(t)$,
$$ u_i(t + h) = \frac{e^{-\lambda (t + h)}}{w_i} \sum_j P_{ij} \, w_j u_j(t) \, e^{\lambda t} = \sum_j \pi_{ij} \, u_j(t) . $$
Vậy $u_i(t + h)$ là một trung bình của các $u_j(t)$, và nó nằm trong $J$ vì $J$ lồi. Bất đẳng thức Jensen cho các tổng hữu hạn, suy ra từ định nghĩa của tính lồi bằng quy nạp theo số số hạng, cho $H(u_i(t + h)) \le \sum_j \pi_{ij} H(u_j(t))$. Nhân với $v_i w_i$ và cộng theo $i$:
$$ \mathcal{H}(t + h) \le \sum_j H(u_j(t)) \sum_i v_i w_i \, e^{-\lambda h} P_{ij} \frac{w_j}{w_i} = \sum_j H(u_j(t)) \, w_j \, e^{-\lambda h} (v^{\mathsf T} P)_j = \mathcal{H}(t) . $$

*Phần 2.* Từ $n' = A n$, ta được $u_i' = -\lambda u_i + \sum_j a_{ij} w_j u_j / w_i$. Vì $\sum_j a_{ij} w_j = \lambda w_i$, điều này là
$$ u_i' = \sum_{j \ne i} a_{ij} \frac{w_j}{w_i} (u_j - u_i) , \qquad \text{nên} \qquad \mathcal{H}' = \sum_{i \ne j} v_i a_{ij} w_j \, H'(u_i) (u_j - u_i) . $$
Tiếp theo, $\sum_{i, j} v_i a_{ij} w_j H(u_j) = \sum_j (v^{\mathsf T} A)_j w_j H(u_j) = \lambda \sum_j v_j w_j H(u_j)$, và $\sum_{i, j} v_i a_{ij} w_j H(u_i) = \sum_i v_i (A w)_i H(u_i)$ có cùng giá trị. Vậy $\sum_{i, j} v_i a_{ij} w_j [H(u_j) - H(u_i)] = 0$. Các số hạng với $i = j$ bằng $0$, nên tổng theo $i \ne j$ cũng bằng $0$. Trừ tổng này khỏi $\mathcal{H}'$ để được @eq:popm-entropy-derivative. Một hàm lồi thuộc lớp $C^1$ nằm trên các tiếp tuyến của nó, nên mỗi biểu thức trong ngoặc vuông là $\ge 0$, và $v_i a_{ij} w_j \ge 0$ khi $i \ne j$.
:::

Phần 1 không cần đạo hàm của $H$, và không cần đạo hàm theo $t$: nó chỉ dùng tính chất $e^{hA}$ có các phần tử $\ge 0$. Với một ma trận Leslie hoặc một ma trận $A \ge 0$ khác với $\lambda = \rho(A) > 0$ và các vectơ Perron $v, w > 0$, đặt $u_i(t) = \lambda^{-t} n_i(t) / w_i$ cho $n(t + 1) = A n(t)$. Cùng chứng minh đó với $P = A$ và $e^{\lambda h}$ được thay bằng $\lambda$ cho $\mathcal{H}(t + 1) \le \mathcal{H}(t)$ (@exr:popm-entropy-discrete).

## Sự hội tụ

Định lý cho một sự giảm. Với $e^{hA} > 0$, nó cho sự hội tụ. Vì các trọng số $v_i w_i$ có tổng bằng $1$, số
$$ m^* = \sum_i v_i w_i \, u_i(t) = e^{-\lambda t} v^{\mathsf T} n(t) = v^{\mathsf T} n(0) $$
không phụ thuộc vào $t$, theo $v^{\mathsf T} e^{tA} = e^{\lambda t} v^{\mathsf T}$.

::: corollary cor:popm-convergence (Hội tụ về nghiệm ổn định) {lean="none: chứng minh dùng định lý Perron-Frobenius của A2, định lý này chưa có chứng minh Lean trong bộ sách này"}
Cho $A$, $\lambda$, $v$ và $w$ như trong @eq:popm-entropy-vectors, và đặt $m^* = v^{\mathsf T} n(0)$. Khi đó:

1. Khoảng cách có trọng số $\sum_i v_i \lvert e^{-\lambda t} n_i(t) - m^* w_i \rvert$ không tăng theo $t$.
2. Có $\delta \in (0, 1]$, chỉ phụ thuộc vào $A$, sao cho $D(t) = \sum_i v_i w_i (u_i(t) - m^*)^2$ thỏa mãn $D(t + 1) \le (1 - \delta) D(t)$ với mọi $t \ge 0$.
3. Khi $t \to \infty$, $e^{-\lambda t} n(t) \to m^* w$.
:::

::: proof
*Phần 1.* Lấy $H(x) = \lvert x - m^* \rvert$ trên $J = \mathbb{R}$, một hàm lồi không có đạo hàm tại $m^*$. Khi đó $v_i w_i H(u_i) = v_i \lvert e^{-\lambda t} n_i - m^* w_i \rvert$, và phần 1 của @thm:popm-relative-entropy áp dụng được.

*Phần 2.* Trước hết, $e^{A} > 0$. Thật vậy, $B = A + cI \ge 0$ bất khả quy, nên $(I + B)^{m-1} = \sum_{k=0}^{m-1} \binom{m-1}{k} B^k > 0$ theo @lem:man-irreducible-positive. Mỗi $B^k \ge 0$, nên $e^{B} \ge \sum_{k=0}^{m-1} B^k / k! \ge \frac{1}{(m-1)!} \frac{1}{2^{m-1}} (I + B)^{m-1} > 0$, và $e^{A} = e^{-c} e^{B} > 0$. Với $h = 1$ trong chứng minh của định lý, đặt $\delta = \min_{i, j} \pi_{ij} > 0$. Vì mỗi hàng của $\pi$ có tổng bằng $1$, $\delta \le 1$.

Cố định $t$, viết $u_j = u_j(t)$, và đặt $\bar u_i = \sum_j \pi_{ij} u_j = u_i(t + 1)$. Với mỗi $i$, khai triển trực tiếp cho
$$ \sum_j \pi_{ij} (u_j - m^*)^2 = (\bar u_i - m^*)^2 + \sum_j \pi_{ij} (u_j - \bar u_i)^2 . $$
Nhân với $v_i w_i$ và cộng theo $i$. Vế trái cho $D(t)$, theo phép tính ở cuối chứng minh của định lý. Số hạng thứ nhất ở vế phải cho $D(t + 1)$. Vậy
$$ D(t) - D(t + 1) = \sum_i v_i w_i \sum_j \pi_{ij} (u_j - \bar u_i)^2 \ge \delta \sum_i v_i w_i \sum_j v_j w_j (u_j - \bar u_i)^2 , $$
vì $\pi_{ij} \ge \delta$ và $v_j w_j \le 1$. Một trung bình có trọng số của các bình phương $\sum_j v_j w_j (u_j - c)^2$ nhỏ nhất tại trung bình có trọng số $c = m^*$. Vậy tổng bên trong ít nhất là $D(t)$, và $D(t) - D(t + 1) \ge \delta D(t)$.

*Phần 3.* Theo phần 1 của định lý cho $H(x) = (x - m^*)^2$, $D$ không tăng. Vậy $D(t) \le D(\lfloor t \rfloor) \le (1 - \delta)^{\lfloor t \rfloor} D(0) \to 0$. Vì $v_i w_i > 0$, mỗi $u_i(t) \to m^*$, và đó là điều cần chứng minh.
:::

Tốc độ $1 - \delta$ là kém, nhưng chứng minh không dùng trị riêng nào ngoài $\lambda$, và không dùng vectơ nào ngoài $v$ và $w$.

::: example ex:popm-entropy-toy (Hai giai đoạn cân bằng)
Trong @ex:popm-two-stages, lấy $g = 1$, $d_1 = 0$, $d_2 = 2$ và $b = 2$. Khi đó $R_0 = 1$ và
$$ A = F - V = \begin{pmatrix} -1 & 2 \\ 1 & -2 \end{pmatrix} , $$
với các trị riêng $0$ và $-3$. Vậy $\lambda = 0$, $w = (2, 1)$ và $v = (1/3, 1/3)$, với $\sum v_i w_i = 1$. Xuất phát với $n(0) = (0, 3)$. Khi đó $m^* = 1$, và $n(0) - w = (-2, 2)$ là một vectơ riêng ứng với $-3$. Vậy
$$ n(t) = (2, 1) + e^{-3t} (-2, 2) , \qquad u(t) = \big( 1 - e^{-3t} , \ 1 + 2 e^{-3t} \big) . $$
Với $H(x) = (x - 1)^2$, ta được $D(t) = \frac23 e^{-6t} + \frac13 \cdot 4 e^{-6t} = 2 e^{-6t}$. Trong @eq:popm-entropy-derivative, biểu thức trong ngoặc vuông là $(u_j - u_i)^2 = 9 e^{-6t}$, và $v_1 a_{12} w_2 = v_2 a_{21} w_1 = 2/3$. Vậy $D' = -\frac43 \cdot 9 e^{-6t} = -12 e^{-6t}$, khớp với kết quả trên. Khoảng cách có trọng số của phần 1 của @cor:popm-convergence là $\frac43 e^{-3t}$.
:::

```go file=examples/C23/structured/entropy.go region=entropy
// Entropy returns sum_i v_i w_i H(u_i) with u_i = n_i / (c w_i), the general relative
// entropy of n against c w with the weights v_i w_i.
func Entropy(h func(float64) float64, n, v, w []float64, c float64) float64 {
    s := 0.0
    for i := range n {
        s += v[i] * w[i] * h(n[i]/(c*w[i]))
    }
    return s
}
```

Phép thử `TestEntropyDecreases` theo dõi con bọ đã đổi @eq:popm-beetle-two trong 60 năm và kiểm tra dạng rời rạc với $H(x) = x^2$, $H(x) = \lvert x - 0.3 \rvert$ và $H(x) = x \ln x$.

::: pitfall pit:popm-entropy-constant (Giảm không có nghĩa là hội tụ)
Với $A = I$, mọi $w > 0$ đều là một vectơ bên phải, và mọi $u_i(t) = u_i(0)$ đều là hằng số. Vậy mọi $\mathcal{H}$ đều là hằng số, và các tỉ phần của các lớp không bao giờ thay đổi. Ma trận $I$ không bất khả quy, và $e^{A}$ không $> 0$. Chứng minh phần 1 của @thm:popm-relative-entropy đúng với mọi $v, w > 0$ thỏa mãn $A w = \lambda w$ và $v^{\mathsf T} A = \lambda v^{\mathsf T}$, nhưng phần 2 của @cor:popm-convergence không đúng ở đây. Sự hội tụ đến từ $\delta > 0$. Sự giảm của $\mathcal{H}$ không cho sự hội tụ.
:::

::: check chk:popm-relative-entropy
1. Chỉ ra rằng $\mathcal{H}(t) \ge H(m^*)$ với mọi hàm lồi $H$, từ bất đẳng thức Jensen với các trọng số $v_i w_i$.
2. @thm:popm-relative-entropy nói gì với $H(x) = x$ và với $H(x) = -x$?
3. Trong @ex:popm-entropy-toy, tính $\mathcal{H}$ với $H(x) = x \ln x$ tại $t = 0$, và giới hạn của nó.
:::
