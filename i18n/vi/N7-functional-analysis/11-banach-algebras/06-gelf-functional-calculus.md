---
title: "Phép tính hàm liên tục"
source: content/N7-functional-analysis/11-banach-algebras/06-gelf-functional-calculus.md
source_hash: "3018aeae"
translator: agent
reviewed_by: ""
---

Một ma trận chuẩn tắc $T$ có dạng $\sum_j \lambda_j P_j$, với các trị riêng phân biệt $\lambda_j$ của nó và các phép chiếu trực giao $P_j$ lên các không gian riêng của nó (@thm:spec-complex). Với mỗi hàm $f$ trên các trị riêng, A2 khi đó đặt $f(T) = \sum_j f(\lambda_j) P_j$. Mục này định nghĩa $f(T)$ cho một toán tử chuẩn tắc $T$ trên một không gian Hilbert $H \ne \{0\}$ và mỗi hàm liên tục $f$ trên $\sigma(T)$. Trong mục này, $\sigma(T)$ là phổ trong $B(H)$, và $u(z) = z$ là hàm đồng nhất.

## Phổ trong một đại số con

Phổ của $T$ trong $C^*(T)$ có thể lớn hơn phổ của nó trong $B(H)$, như với $e_1$ trong $\ell^1(\mathbb{N})$ và trong $\ell^1(\mathbb{Z})$. Với các C*-đại số, điều này không xảy ra.

::: lemma lem:gelf-permanence (Phổ trong một C*-đại số con)
Cho $B$ là một đại số con đóng của $B(H)$ chứa $I$ và chứa $T^*$ cùng với mỗi $T \in B$. Nếu $b \in B$ có nghịch đảo trong $B(H)$, thì $b^{-1} \in B$. Vậy phổ của $b$ trong $B$ là $\sigma(b)$.
:::

::: proof
Trước hết cho $b$ tự liên hợp. $B$ là một C*-đại số, nên phổ của $b$ trong $B$ là thực, theo @prop:gelf-self-adjoint-real. Vậy các điểm $z_n = i / n$ có nghịch đảo $(z_n - b)^{-1}$ trong $B$. Khi $n \to \infty$, các nghịch đảo này dần tới $(-b)^{-1}$ trong $B(H)$, theo phần 3 của @prop:gelf-units-open. $B$ đóng, nên $(-b)^{-1} \in B$, và $b^{-1} \in B$. Với $b$ tổng quát, toán tử $b^* b$ tự liên hợp và có nghịch đảo trong $B(H)$, nên $(b^* b)^{-1} \in B$. Khi đó $b^{-1} = (b^* b)^{-1} b^* \in B$.
:::

::: lean lem:gelf-permanence
:::

## Định lý

::: theorem thm:gelf-functional-calculus (Phép tính hàm liên tục)
Cho $T \in B(H)$ chuẩn tắc. Có đúng một ánh xạ $f \mapsto f(T)$ từ $C(\sigma(T))$ vào $B(H)$ tuyến tính, nhân tính và thỏa mãn
$$ \overline{f}(T) = f(T)^* , \qquad \lVert f(T) \rVert = \max_{z \in \sigma(T)} |f(z)| , \qquad 1(T) = I , \qquad u(T) = T . $$
Ảnh của nó là $C^*(T)$. Với một đa thức $p(z) = \sum_{j, k} c_{j k} z^j \overline{z}^k$, ta có $p(T) = \sum_{j, k} c_{j k} T^j (T^*)^k$.
:::

::: proof
Đặt $B = C^*(T)$. Nó là một C*-đại số giao hoán, và theo @thm:gelf-naimark, biến đổi Gelfand $\Gamma$ của nó là một song ánh từ $B$ lên $C(\Delta(B))$ bảo toàn chuẩn, tích và phép đối hợp. Đặt $\Phi(\varphi) = \varphi(T)$ với $\varphi \in \Delta(B)$. Đây là biến đổi của $T$, nên $\Phi$ liên tục, và ảnh của nó là phổ của $T$ trong $B$ (@thm:gelf-transform). Theo @lem:gelf-permanence, ảnh này là $\sigma(T)$. Nếu $\varphi(T) = \psi(T)$, thì $\varphi(T^*) = \psi(T^*)$ theo @thm:gelf-naimark. Vậy $\varphi$ và $\psi$ trùng nhau trên các đa thức theo $T$ và $T^*$, vốn trù mật trong $B$, và $\varphi = \psi$. Theo @thm:tcpt-homeomorphism, $\Phi$ là một phép đồng phôi từ $\Delta(B)$ lên $\sigma(T)$.

Đặt $f(T) = \Gamma^{-1}(f \circ \Phi)$. Ánh xạ $f \mapsto f \circ \Phi$ là một song ánh từ $C(\sigma(T))$ lên $C(\Delta(B))$ bảo toàn chuẩn, tích và phép liên hợp phức. Vậy $f \mapsto f(T)$ có mọi tính chất đã nêu, với ảnh $B$. Vì $u \circ \Phi = \Gamma(T)$, ta có $u(T) = T$, và $\overline{u}(T) = T^*$ cho công thức của $p(T)$.

Hai ánh xạ có các tính chất này trùng nhau trên mỗi đa thức $p$ theo $z$ và $\overline{z}$. Các đa thức này tạo thành một đại số con tự liên hợp của $C(\sigma(T))$ chứa các hàm hằng và tách điểm, vì nó chứa $u$. Theo @lem:gelf-complex-sw, chúng trù mật. Cả hai ánh xạ đều bảo toàn chuẩn, nên chúng trùng nhau trên $C(\sigma(T))$.
:::

::: lean thm:gelf-functional-calculus
:::

Ánh xạ $f \mapsto f(T)$ được gọi là **phép tính hàm liên tục** của $T$. Với một đa thức $p$ chỉ theo $z$, $p(T)$ là toán tử của @prop:sptr-polynomial-mapping. Với một toán tử tự liên hợp compact $T$, Chương 10 đã định nghĩa $f(T)$ bằng @eq:cst-function. Ánh xạ đó tuyến tính và nhân tính, vì $f(T) g(T)$ và $(f g)(T)$ trùng nhau trên mỗi $e_n$ và trên $\ker T$. Nó biến $1$ thành $I$ và $u$ thành $T$, và thỏa mãn $\lVert f(T) \rVert \le \max |f|$. Vậy nó trùng với ánh xạ của ta trên các đa thức, rồi trên $C(\sigma(T))$ theo @lem:gelf-complex-sw.

::: proposition prop:gelf-spectral-mapping (Ánh xạ phổ)
Cho $T \in B(H)$ chuẩn tắc, và cho $f \in C(\sigma(T))$.

1. $f(T)$ chuẩn tắc, và $\sigma(f(T)) = f(\sigma(T))$.
2. Với mỗi $g \in C(f(\sigma(T)))$, ta có $(g \circ f)(T) = g(f(T))$.
:::

::: proof
Với phần 1, $f(T)$ giao hoán với $f(T)^* = \overline{f}(T)$, vì $f \overline{f} = \overline{f} f$. Theo @lem:gelf-permanence, phổ của $f(T)$ là phổ của nó trong $C^*(T)$. Ánh xạ của @thm:gelf-functional-calculus là một đẳng cấu đại số từ $C(\sigma(T))$ lên $C^*(T)$, nên $z - f(T)$ khả nghịch trong $C^*(T)$ đúng khi $z - f$ khả nghịch trong $C(\sigma(T))$. Điều này xảy ra đúng khi $z - f$ không có không điểm, tức là khi $z \notin f(\sigma(T))$.

Với phần 2, vế phải là phép tính hàm của toán tử chuẩn tắc $f(T)$, có phổ là $f(\sigma(T))$ theo phần 1. Vế trái, xem như một ánh xạ theo $g$, là tuyến tính và nhân tính, biến $\overline{g}$ thành toán tử liên hợp, $1$ thành $I$ và $u$ thành $f(T)$, và có chuẩn $\max_{\sigma(T)} |g \circ f| = \max_{f(\sigma(T))} |g|$. Theo tính duy nhất trong @thm:gelf-functional-calculus, hai ánh xạ trùng nhau.
:::

::: lean prop:gelf-spectral-mapping
:::

## Căn bậc hai

Một toán tử tự liên hợp $T \in B(H)$ được gọi là một [[positive-operator|toán tử dương]] nếu $\langle x, T x \rangle \ge 0$ với mỗi $x \in H$. Khi đó, theo @thm:sptr-self-adjoint, phổ của nó nằm trong $[0, \infty)$, vì cận dưới đúng của $\langle x, T x \rangle$ trên các vectơ đơn vị là điểm nhỏ nhất của phổ. Ngược lại, cũng theo định lý đó, một toán tử tự liên hợp có phổ nằm trong $[0, \infty)$ là dương. Với ma trận, @thm:spec-square-root đã cho một căn bậc hai dương duy nhất. Phép tính hàm cho căn bậc hai này với mỗi toán tử dương.

::: proposition prop:gelf-square-root (Căn bậc hai và phân tích cực)
1. Cho $T \in B(H)$ dương. Có đúng một $R \in B(H)$ dương với $R^2 = T$, cụ thể là $R = f(T)$ với $f(t) = \sqrt{t}$. Ta viết $R = \sqrt{T}$.
2. Cho $T \in B(H)$, và đặt $|T| = \sqrt{T^* T}$. Khi đó $\lVert |T| x \rVert = \lVert T x \rVert$ với mỗi $x$, và $T = U |T|$ với một toán tử $U$ bảo toàn chuẩn trên bao đóng của ảnh của $|T|$ và bằng $0$ trên phần bù trực giao của nó.
3. Nếu $T$ trong phần 2 có nghịch đảo trong $B(H)$, thì $U = T |T|^{-1}$ là unita.
:::

::: proof
Với phần 1, $f$ thực và liên tục trên $\sigma(T) \subseteq [0, \infty)$, nên $R = f(T)$ tự liên hợp và $R^2 = (f^2)(T) = u(T) = T$. Theo @prop:gelf-spectral-mapping, $\sigma(R) = f(\sigma(T)) \subseteq [0, \infty)$, nên $R$ dương. Cho $Q$ dương với $Q^2 = T$. Khi đó $T = g(Q)$ với $g(s) = s^2$, và $f \circ g$ là hàm đồng nhất trên $\sigma(Q) \subseteq [0, \infty)$. Phần 2 của @prop:gelf-spectral-mapping cho $\sqrt{T} = f(g(Q)) = (f \circ g)(Q) = Q$.

Với phần 2, $T^* T$ tự liên hợp và dương, vì $\langle x, T^* T x \rangle = \lVert T x \rVert^2$. Khi đó
$$ \lVert |T| x \rVert^2 = \langle |T| x, |T| x \rangle = \langle x, |T|^2 x \rangle = \langle x, T^* T x \rangle = \lVert T x \rVert^2 . $$
Vậy $U(|T| x) = T x$ được định nghĩa tốt trên ảnh của $|T|$ và bảo toàn chuẩn ở đó. Nó mở rộng theo tính liên tục lên bao đóng $L$ của ảnh. Đặt $U = 0$ trên $L^\perp$. Khi đó $U |T| = T$.

Với phần 3, $T^* T$ có nghịch đảo, nên $0 \notin \sigma(T^* T)$ và $0 \notin \sigma(|T|) = f(\sigma(T^* T))$. Vậy $|T|$ có nghịch đảo, $L = H$, và $U = T |T|^{-1}$ bảo toàn chuẩn trên $H$. Do đó $U^* U = I$. Vì $U$ có nghịch đảo, $U^* = U^{-1}$, và $U$ là unita.
:::

::: lean prop:gelf-square-root
:::

Đây là phân tích cực $T = U |T|$ của @thm:spec-polar, giờ cho các toán tử. Nếu $T$ không có nghịch đảo, thì $U$ không nhất thiết unita: với phép dịch phải $S$ trên $\ell^2$ (đánh chỉ số từ 1 như trong Chương 3), $S^* S = I$ theo @prop:bop-shift-isometry, nên $|S| = I$ và $U = S$.

::: example ex:gelf-matrix-root (Một căn bậc hai bằng phép tính hàm)
Cho $T$ là ma trận đối xứng thực với các hàng $(5, 2)$ và $(2, 2)$. Các trị riêng của nó là $6$ và $1$, với các vectơ riêng đơn vị $\frac{1}{\sqrt5}(2, 1)$ và $\frac{1}{\sqrt5}(1, -2)$. Vậy $\sigma(T) = \{1, 6\}$, và $f(T) = f(6) P_1 + f(1) P_2$ với các phép chiếu $P_1 = \frac15 \begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}$ và $P_2 = \frac15 \begin{pmatrix} 1 & -2 \\ -2 & 4 \end{pmatrix}$. Với $f(t) = \sqrt{t}$,
$$ \sqrt{T} = \frac15 \begin{pmatrix} 4 \sqrt6 + 1 & 2 \sqrt6 - 2 \\ 2 \sqrt6 - 2 & \sqrt6 + 4 \end{pmatrix} \approx \begin{pmatrix} 2.1596 & 0.5798 \\ 0.5798 & 1.2899 \end{pmatrix} . $$
:::

@fig:gelf-functional-calculus minh họa ví dụ này. Các ma trận $T$ và $\sqrt{T}$ có cùng các vectơ riêng, và các trị riêng của $\sqrt{T}$ là các giá trị của $\sqrt{t}$ trên $\sigma(T)$.

::: figure fig:gelf-functional-calculus {fig=n7-gelf-functional-calculus width=0.95}
Bên trái: đồ thị của $\sqrt{t}$, với phổ $\{1, 6\}$ của ma trận $T$ của @ex:gelf-matrix-root trên trục và các giá trị $1$ và $\sqrt6$ phía trên nó. Bên phải: đường tròn đơn vị và các ảnh của nó qua $T$ và qua $\sqrt{T}$, hai elip có cùng các trục nằm dọc theo các vectơ riêng của $T$.
:::

Với một ma trận đối xứng dương cỡ $2 \times 2$, cách làm của @ex:gelf-matrix-root là một thuật toán.

::: algorithm alg:gelf-sqrt (Căn bậc hai của một ma trận dương cỡ $2 \times 2$)
1. cho một ma trận đối xứng thực $T$ với các hàng $(p, b)$ và $(b, q)$
2. tính các trị riêng $\lambda_{1, 2} = \frac{p + q}{2} \pm \sqrt{(p - q)^2/4 + b^2}$; nếu $\lambda_2 < 0$, báo rằng $T$ không dương
3. tính một vectơ riêng đơn vị $v = (\cos \theta, \sin \theta)$ ứng với $\lambda_1$, với $\theta = \frac12 \operatorname{atan2}(2 b, p - q)$
4. trả về $\sqrt{\lambda_1} \, v v^{T} + \sqrt{\lambda_2} \, (I - v v^{T})$
:::

```go file=examples/N7/gelfand/gelfand.go region=sqrt
p, q, b := t[0][0], t[1][1], t[0][1]
m, d := (p+q)/2, math.Hypot((p-q)/2, b)
l1, l2 := m+d, m-d
if l2 < 0 {
    return Mat2{}, ErrNotPositive
}
// a unit eigenvector (c, s) for l1
theta := 0.5 * math.Atan2(2*b, p-q)
c, s := math.Cos(theta), math.Sin(theta)
f1, f2 := math.Sqrt(l1), math.Sqrt(l2)
// f(T) = f(l1) P1 + f(l2) P2 with P1 = v v^T and P2 = I - P1
return Mat2{
    {f1*c*c + f2*s*s, (f1 - f2) * c * s},
    {(f1 - f2) * c * s, f1*s*s + f2*c*c},
}, nil
```

Gói này cũng tính $\sqrt{T}$ bằng phép lặp $X \mapsto \frac12 (X + X^{-1} T)$ bắt đầu từ $X = I$. Sau $8$ bước, với ma trận của @ex:gelf-matrix-root, hai kết quả khớp với các phần tử chính xác tới sai số $10^{-14}$.

## Định lý phổ

Với một ma trận, $f(T) = \sum_j f(\lambda_j) P_j$ chỉ dùng các giá trị của $f$ trên phổ và các phép chiếu $P_j$. Với một toán tử như phép nhân $M$ trên $L^2[0, 1]$, phổ $[0, 1]$ không có trị riêng nào, và tổng trở thành một tích phân. Định lý phổ viết một toán tử tự liên hợp bị chặn dưới dạng $T = \int_{\sigma(T)} \lambda \, dE(\lambda)$, với một độ đo $E$ trên các tập Borel của $\sigma(T)$ mà các giá trị là các phép chiếu trực giao. Nó mở rộng $f(T)$ cho các hàm Borel bị chặn $f$. N12 chứng minh định lý này, rồi định lý cho các toán tử tự liên hợp không bị chặn.

::: check chk:gelf-functional-calculus
1. Với ma trận $T$ của @ex:gelf-matrix-root, tìm $f(T)$ với $f(t) = 1/t$, và kiểm tra rằng nó bằng $T^{-1}$.
2. Cho $T$ chuẩn tắc với $\sigma(T) \subseteq \mathbb{R}$. Dùng @thm:gelf-functional-calculus để chứng minh rằng $T$ tự liên hợp.
3. Tìm $|T|$ và $U$ trong phần 2 của @prop:gelf-square-root cho phép dịch trái $S^*$ trên $\ell^2$.
:::
