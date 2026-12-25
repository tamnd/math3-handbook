---
title: Toán tử tự liên hợp và toán tử chuẩn tắc
source: content/N7-functional-analysis/08-spectrum/06-sptr-self-adjoint.md
source_hash: "8080392d"
translator: agent
reviewed_by: ""
---

Trong A2, một ma trận tự liên hợp có các trị riêng thực (@thm:cip-self-adjoint-real), và một ma trận chuẩn tắc có dạng đường chéo trong một cơ sở trực chuẩn. Trên một không gian Hilbert, sự kiện thứ nhất đúng cho phổ, và hai hệ quả của sự kiện thứ hai đúng cho các toán tử chuẩn tắc. Trong mục này $H \ne \{0\}$ là một không gian Hilbert phức và $T \in B(H)$. Như trong A2, $T$ là [[self-adjoint-operator|tự liên hợp]] nếu $T^* = T$, và [[normal-operator|chuẩn tắc]] nếu $T^* T = T T^*$.

## Miền giá trị số

Các giá trị của $\langle x, T x \rangle$ trên các vectơ đơn vị khoanh vùng phổ, giống như chúng khoanh vùng các trị riêng của một ma trận trong A2.

::: definition def:sptr-numerical-range (Miền giá trị số)
**Miền giá trị số của toán tử** $T$ là tập
$$ W(T) = \{ \langle x, T x \rangle : x \in H, \ \lVert x \rVert = 1 \} . $$
:::

::: lean def:sptr-numerical-range
:::

Theo bất đẳng thức Cauchy-Schwarz, $W(T)$ nằm trong đĩa đóng bán kính $\lVert T \rVert$. Mỗi trị riêng $z$ nằm trong $W(T)$: với một vectơ riêng đơn vị $x$, $\langle x, T x \rangle = z$. Nếu $T$ tự liên hợp, thì $\langle x, T x \rangle = \langle T x, x \rangle$, là số liên hợp của $\langle x, T x \rangle$. Vậy $W(T)$ gồm các số thực.

Toeplitz và Hausdorff đã chứng minh rằng $W(T)$ lồi. Với ma trận, đây là @exr:cip-numerical-range, và @exr:sptr-toeplitz-hausdorff mở rộng điều này cho các toán tử bị chặn. Với một ma trận $2 \times 2$, $W(A)$ là một hình elip đặc có các tiêu điểm là các trị riêng (@exr:spec-numerical-range-normal). @fig:sptr-numerical-range minh họa nó cho
$$ A = \begin{pmatrix} i & 2 \\ 0 & 1 \end{pmatrix} , $$
với các tiêu điểm $i$ và $1$. Phần tử $2$ phía trên đường chéo là độ dài của trục nhỏ. Với một ma trận chuẩn tắc $2 \times 2$, hình elip suy biến, và $W(A)$ là đoạn thẳng nối hai trị riêng. Với mọi ma trận chuẩn tắc, $W(A)$ là bao lồi của các trị riêng, vì $\langle x, A x \rangle = \sum_j \lambda_j |y_j|^2$ với các tọa độ $y_j$ của $x$ trong một cơ sở trực chuẩn gồm các vectơ riêng.

::: figure fig:sptr-numerical-range {fig=n7-sptr-numerical-range width=0.55}
Miền giá trị số của ma trận tam giác trên $A$ có đường chéo $i$, $1$ và phần tử $2$ phía trên đường chéo: một hình elip đặc với các tiêu điểm $i$ và $1$ (các chấm) và trục nhỏ $2$. Các điểm biên (các vòng tròn nhỏ) được tính bằng @alg:sptr-numerical-range với $24$ góc.
:::

Biên của $W(A)$ đến từ các ma trận Hermite. Với một góc $t$, đặt $G_t = \frac12 (e^{-it} A + e^{it} A^*)$, ma trận này tự liên hợp. Khi đó $\operatorname{Re} (e^{-it} \langle x, A x \rangle) = \langle x, G_t x \rangle$. Theo [[rayleigh-quotient|thương Rayleigh]] của A1, giá trị lớn nhất của $\langle x, G_t x \rangle$ trên các vectơ đơn vị là trị riêng lớn nhất $\mu_t$ của $G_t$, đạt được tại một vectơ riêng $x_t$. Vậy $W(A)$ nằm trong nửa mặt phẳng $\operatorname{Re} (e^{-it} w) \le \mu_t$, và điểm $\langle x_t, A x_t \rangle$ nằm trên bờ của nửa mặt phẳng đó.

::: algorithm alg:sptr-numerical-range (Biên của miền giá trị số)
1. cho một ma trận phức cỡ $n \times n$, ký hiệu $A$, và một số góc $m$
2. với $k = 0, \dots, m - 1$: đặt $t = 2 \pi k/m$ và $G_t = \frac12 (e^{-it} A + e^{it} A^*)$
3. tìm một vectơ riêng đơn vị $x$ ứng với trị riêng lớn nhất của $G_t$, bằng phương pháp lũy thừa áp dụng cho $G_t + c I$, trong đó $c$ là chuẩn Frobenius của $G_t$
4. trả về $p_k = \langle x, A x \rangle$
:::

```go file=examples/N7/spectrum/spectrum.go region=numerical-range
p := make([]complex128, m)
for k := 0; k < m; k++ {
    t := 2 * math.Pi * float64(k) / float64(m)
    h := rotatedHermitian(a, t)
    x := topVector(h, frobenius(h))
    p[k] = inner(x, apply(a, x))
}
```

Việc cộng thêm $c I$ làm cho mọi trị riêng của $G_t + c I$ lớn hơn hoặc bằng $0$, nên phương pháp lũy thừa tìm ra trị riêng lớn nhất. Với khối Jordan có các hàng $(0, 1)$ và $(0, 0)$, các điểm $p_k$ có môđun $\frac12$, sai khác một sai số làm tròn.

## Toán tử tự liên hợp

::: theorem thm:sptr-self-adjoint (Phổ của một toán tử tự liên hợp)
Cho $T \in B(H)$ tự liên hợp, và đặt
$$ a = \inf \{ \langle x, T x \rangle : \lVert x \rVert = 1 \} , \qquad b = \sup \{ \langle x, T x \rangle : \lVert x \rVert = 1 \} . $$
Khi đó $\sigma(T) \subseteq [a, b]$, và cả $a$ lẫn $b$ đều thuộc $\sigma(T)$. Đặc biệt, $\sigma(T)$ gồm các số thực.
:::

::: lean thm:sptr-self-adjoint
:::

@exr:sptr-self-adjoint đưa ra chứng minh, với cận dưới $\lVert (z - T) x \rVert \ge \operatorname{dist}(z, [a, b]) \, \lVert x \rVert$.

Với một ma trận đối xứng $2 \times 2$, các số $a$ và $b$ là hai trị riêng. @fig:sptr-self-adjoint minh họa ma trận có các hàng $(2, 1)$ và $(1, 0)$. Trên vectơ đơn vị $x = (\cos\theta, \sin\theta)$,
$$ \langle x, T x \rangle = 2 \cos^2\theta + 2 \sin\theta \cos\theta = 1 + \cos 2\theta + \sin 2\theta = 1 + \sqrt2 \, \sin \Big( 2\theta + \frac{\pi}{4} \Big) . $$
Vậy $a = 1 - \sqrt2$ và $b = 1 + \sqrt2$, là các nghiệm của $\lambda^2 - 2\lambda - 1 = 0$.

::: figure fig:sptr-self-adjoint {fig=n7-sptr-self-adjoint width=0.8}
Các giá trị $\langle x, T x \rangle$ của ma trận đối xứng có các hàng $(2, 1)$ và $(1, 0)$ trên các vectơ đơn vị $x = (\cos\theta, \sin\theta)$, với $0 \le \theta \le \pi$. Các đường nét đứt là giá trị nhỏ nhất $a$ và giá trị lớn nhất $b$, và các chấm đánh dấu các góc tại đó hai giá trị này đạt được.
:::

Toán tử nhân $M$ tự liên hợp, và $\langle f, M f \rangle = \int_0^1 x |f(x)|^2 \, dx$ nằm trong $[0, 1]$ khi $\lVert f \rVert = 1$. Vậy $\sigma(M) \subseteq [0, 1]$ theo @thm:sptr-self-adjoint. Các vectơ riêng xấp xỉ của @fig:sptr-approximate, khi được dời tới một $z \in [0, 1]$ bất kỳ, cho bao hàm thức ngược lại. Vậy ta lại có $\sigma(M) = [0, 1]$, lần này không phải tính nghịch đảo nào.

::: proposition prop:sptr-numerical-norm (Chuẩn qua miền giá trị số)
Cho $T \in B(H)$ tự liên hợp. Khi đó $\lVert T \rVert = \sup \{ |\langle x, T x \rangle| : \lVert x \rVert = 1 \}$.
:::

::: proof
Gọi $c$ là cận trên đúng đó. Khi đó $c \le \lVert T \rVert$ theo bất đẳng thức Cauchy-Schwarz, và $|\langle u, T u \rangle| \le c \lVert u \rVert^2$ với mọi $u$. Cho $x$ và $y$ là các vectơ đơn vị. Vì $\langle x, T y \rangle = \langle T x, y \rangle$ là số liên hợp của $\langle y, T x \rangle$,
$$ \langle x + y, T (x + y) \rangle - \langle x - y, T (x - y) \rangle = 2 \langle y, T x \rangle + 2 \langle x, T y \rangle = 4 \operatorname{Re} \langle y, T x \rangle . $$
Theo đẳng thức hình bình hành, vế trái có môđun không quá $c (\lVert x + y \rVert^2 + \lVert x - y \rVert^2) = 4 c$. Nếu $T x \ne 0$, lấy $y = T x/\lVert T x \rVert$. Khi đó $\operatorname{Re} \langle y, T x \rangle = \lVert T x \rVert \le c$. Vậy $\lVert T \rVert \le c$.
:::

::: lean prop:sptr-numerical-norm
:::

## Toán tử chuẩn tắc

Một toán tử tự liên hợp là chuẩn tắc, và một toán tử unita, với $U^* U = U U^* = I$, cũng vậy. Toán tử chuẩn tắc có chung hai tính chất với ma trận chuẩn tắc.

::: theorem thm:sptr-normal-radius (Toán tử chuẩn tắc)
Cho $T \in B(H)$ chuẩn tắc.

1. $\lVert T x \rVert = \lVert T^* x \rVert$ với mỗi $x \in H$, và $\ker (z - T) = \ker (\overline{z} - T^*)$ với mỗi $z \in \mathbb{C}$.
2. $T$ không có phổ dư.
3. $\lVert T^2 \rVert = \lVert T \rVert^2$, và $r(T) = \lVert T \rVert$.
:::

::: proof
Với phần 1, $\lVert T x \rVert^2 = \langle T x, T x \rangle = \langle x, T^* T x \rangle = \langle x, T T^* x \rangle = \lVert T^* x \rVert^2$. Toán tử $z - T$ có liên hợp $\overline{z} - T^*$, và nó chuẩn tắc, vì cả hai tích của $z - T$ và $\overline{z} - T^*$ đều bằng $|z|^2 - \overline{z} T - z T^* + T^* T$. Vậy $\lVert (z - T) x \rVert = \lVert (\overline{z} - T^*) x \rVert$, và hai hạt nhân bằng nhau.

Với phần 2, cho $z - T$ là đơn ánh. Theo phần 1, $\overline{z} - T^*$ là đơn ánh, nên ảnh của $z - T$ trù mật theo @prop:sptr-kernel-range. Vậy $z \notin \sigma_r(T)$.

Với phần 3, áp dụng phần 1 cho vectơ $T x$: $\lVert T^2 x \rVert = \lVert T^* T x \rVert$. Vậy $\lVert T^2 \rVert = \lVert T^* T \rVert = \lVert T \rVert^2$ theo @thm:sptr-adjoint. Mỗi lũy thừa của $T$ đều chuẩn tắc, nên bằng quy nạp $\lVert T^{2^k} \rVert = \lVert T \rVert^{2^k}$. Dọc theo các lũy thừa $n = 2^k$, công thức Gelfand (@thm:sptr-gelfand) cho $r(T) = \lVert T \rVert$.
:::

::: lean thm:sptr-normal-radius
:::

Với toán tử tự liên hợp $M$, điều này cho $r(M) = \lVert M \rVert = 1$. Với $V$ nó cho một phép thử: $r(V) = 0 < 2/\pi = \lVert V \rVert$, nên $V$ không chuẩn tắc. Phép dịch phải cũng không chuẩn tắc, vì $S^* S = I$ và $S S^* \ne I$, và quả thật nó có phổ dư.

::: check chk:sptr-self-adjoint
1. Tìm $W(T)$ với ma trận đường chéo có các phần tử $1$ và $i$.
2. Cho $T = S + S^*$ trên $\ell^2$. Chứng tỏ rằng $T$ tự liên hợp, và $\sigma(T) \subseteq [-2, 2]$.
3. Tìm $a$ và $b$ của @thm:sptr-self-adjoint với $T = M^2$.
:::
