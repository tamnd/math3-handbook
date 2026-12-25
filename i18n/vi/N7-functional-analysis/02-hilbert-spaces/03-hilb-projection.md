---
title: Phép chiếu trực giao
source: content/N7-functional-analysis/02-hilbert-spaces/03-hilb-projection.md
source_hash: "a67d3392"
translator: agent
reviewed_by: ""
---

Bắt đầu trong $\mathbb{R}^3$. Cho $M$ là mặt phẳng $x_1 + x_2 + x_3 = 0$ và $x = (1, 2, 3)$. Pháp vectơ của $M$ là $n = (1, 1, 1)$, và $x$ trừ đi một bội của $n$ nằm trong $M$ khi bội đó là trung bình $2$ của các tọa độ. Vậy $x = Px + (x - Px)$ với $Px = (-1, 0, 1) \in M$ và $x - Px = (2, 2, 2)$, một bội của $n$. @fig:hilb-decomposition minh họa cách tách này. Điểm $Px$ là điểm của $M$ gần $x$ nhất, ở khoảng cách $\lVert (2, 2, 2) \rVert = 2 \sqrt3$. Mục này thực hiện cùng cách tách đó trong mọi không gian Hilbert, theo mọi không gian con đóng.

::: figure fig:hilb-decomposition {fig=n7-hilb-decomposition width=0.6}
Mặt phẳng $M$ cho bởi $x_1 + x_2 + x_3 = 0$ trong $\mathbb{R}^3$, vectơ $x = (1, 2, 3)$, hình chiếu $Px = (-1, 0, 1)$ của nó trong $M$, và phần $x - Px = (2, 2, 2)$ vuông góc với $M$. Ba vectơ tạo thành một góc vuông tại $Px$.
:::

## Định lý phân tích

N6 đã chứng minh định lý hình chiếu cho các không gian Hilbert thực (@thm:lsp-projection). Với một không gian con đóng $M$, điểm gần nhất $y_0$ là điểm duy nhất của $M$ với $x - y_0 \in M^\perp$. Ở đây $M^\perp$ là [[orthogonal-complement|phần bù trực giao]] $\{ z \in H : \langle u, z \rangle = 0 \text{ với mọi } u \in M \}$, như trong A1. Bây giờ ta phát biểu nó như một cách tách không gian, với vô hướng thực hoặc phức.

::: theorem thm:hilb-decomposition (Phân tích trực giao)
Cho $M$ là một không gian con đóng của một không gian Hilbert $H$ trên $\mathbb{K}$. Khi đó $M^\perp$ là một không gian con đóng, và mỗi $x \in H$ có đúng một cách viết $x = m + z$ với $m \in M$ và $z \in M^\perp$. Vectơ $m$ là điểm của $M$ gần $x$ nhất, và $\lVert x \rVert^2 = \lVert m \rVert^2 + \lVert z \rVert^2$.
:::

::: proof
Với mỗi $u$, ánh xạ $z \mapsto \langle u, z \rangle$ tuyến tính và liên tục, theo bất đẳng thức Cauchy-Schwarz. Vậy $M^\perp$ là một giao của các không gian con đóng, và nó là một không gian con đóng.

Phần 1 của @thm:lsp-projection chỉ dùng đẳng thức hình bình hành và tính đầy đủ, nên chứng minh của nó cũng cho một điểm gần nhất $m \in M$ khi $\mathbb{K} = \mathbb{C}$. Đặt $z = x - m$. Với $u \in M$ và $t$ thực, điểm $m + t u$ nằm trong $M$, nên
$$ \lVert z \rVert^2 \le \lVert z - t u \rVert^2 = \lVert z \rVert^2 - 2 t \operatorname{Re} \langle u, z \rangle + t^2 \lVert u \rVert^2 . $$
Điều này đúng với mọi $t$ thực, nên $\operatorname{Re} \langle u, z \rangle = 0$. Áp dụng điều này cho $i u$ thay cho $u$. Vì $\langle i u, z \rangle = -i \langle u, z \rangle$, ta được $\operatorname{Im} \langle u, z \rangle = 0$. Vậy $z \in M^\perp$.

Nếu $x = m + z = m' + z'$ là hai cách viết như vậy, thì $m - m' = z' - z$ nằm trong $M$ và trong $M^\perp$. Nó trực giao với chính nó, nên nó bằng $0$. Cuối cùng, $\langle m, z \rangle = 0$ cho $\lVert m + z \rVert^2 = \lVert m \rVert^2 + \lVert z \rVert^2$.
:::

::: lean thm:hilb-decomposition
:::

Vectơ $m$ là [[orthogonal-projection|phép chiếu trực giao]] $P_M x$ của $x$ lên $M$, như trong A1. Ta viết $P$ thay cho $P_M$ khi $M$ đã rõ. Người ta nói rằng $H$ là tổng trực giao $M \oplus M^\perp$.

::: example ex:hilb-half-interval (Các hàm triệt tiêu trên một nửa)
Trong $L^2[0, 1]$, cho $M$ là tập các $f$ với $f = 0$ hầu khắp nơi trên $[0, \frac12]$. Khi đó $M^\perp$ là tập các $g$ với $g = 0$ hầu khắp nơi trên $(\frac12, 1]$, và
$$ f = \mathbf{1}_{(1/2, 1]} f + \mathbf{1}_{[0, 1/2]} f $$
là phân tích đó, nên $P f = \mathbf{1}_{(1/2, 1]} f$. Với $f(x) = x$, khoảng cách từ $f$ đến $M$ là $\lVert \mathbf{1}_{[0, 1/2]} f \rVert = \big( \int_0^{1/2} x^2 \, dx \big)^{1/2} = \frac{1}{\sqrt{24}} \approx 0.204$.
:::

## Phép chiếu như một toán tử

Trong ví dụ về $\mathbb{R}^3$, ánh xạ $x \mapsto Px$ là ma trận $I - \frac13 n n^{\mathsf T}$. Mệnh đề tiếp theo liệt kê các tính chất của ma trận này còn đúng với mọi không gian con đóng.

::: proposition prop:hilb-projection-operator (Các tính chất của phép chiếu)
Cho $M \ne \{0\}$ là một không gian con đóng của một không gian Hilbert $H$, và $P = P_M$.

1. $P$ tuyến tính, $P^2 = P$, ảnh của $P$ là $M$ và hạt nhân của $P$ là $M^\perp$.
2. $\lVert P x \rVert \le \lVert x \rVert$ với mọi $x$, có dấu bằng khi $x \in M$. Vậy $P$ bị chặn, và chuẩn của nó là $1$.
3. $\langle P x, y \rangle = \langle x, P y \rangle$ với mọi $x, y \in H$.
4. $M^{\perp}$ đóng, và $I - P$ là phép chiếu $P_{M^\perp}$.
:::

::: proof
1. Cho $x = m + z$ và $x' = m' + z'$ là hai phân tích. Khi đó $a x + b x' = (a m + b m') + (a z + b z')$ là phân tích của $a x + b x'$, theo tính duy nhất. Vậy $P$ tuyến tính. Với $m \in M$, phân tích là $m = m + 0$, nên $P m = m$ và $P^2 = P$. Và $P x = 0$ đúng khi $x = z \in M^\perp$.
2. Theo định lý, $\lVert P x \rVert^2 = \lVert x \rVert^2 - \lVert z \rVert^2 \le \lVert x \rVert^2$. Với $x \in M$, $P x = x$.
3. Viết $y = m' + z'$. Khi đó $\langle P x, y \rangle = \langle m, m' + z' \rangle = \langle m, m' \rangle$, và $\langle x, P y \rangle = \langle m + z, m' \rangle = \langle m, m' \rangle$.
4. Cách tách $x = z + m$ có $z \in M^\perp$ và $m \in M \subseteq (M^\perp)^\perp$. Theo tính duy nhất trong định lý cho không gian con đóng $M^\perp$, $P_{M^\perp} x = z = x - P x$.
:::

::: lean prop:hilb-projection-operator
:::

Ngược lại, một ánh xạ tuyến tính bị chặn $Q$ với $Q^2 = Q$ và $\langle Q x, y \rangle = \langle x, Q y \rangle$ là phép chiếu lên ảnh của nó. @exr:hilb-projection-char chứng minh điều này, và cho thấy $Q^2 = Q$ là chưa đủ.

## Phần bù kép

Trong $\mathbb{R}^n$, mọi không gian con $M$ đều có $(M^\perp)^\perp = M$. Trong số chiều vô hạn, một không gian con không nhất thiết đóng, và phần bù kép chỉ thấy bao đóng của nó.

::: proposition prop:hilb-perp-perp (Phần bù kép)
Cho $M$ là một không gian con của một không gian Hilbert $H$, đóng hay không. Khi đó $(M^\perp)^\perp = \overline{M}$. Đặc biệt, $M$ trù mật trong $H$ khi và chỉ khi $M^\perp = \{0\}$.
:::

::: lean prop:hilb-perp-perp
:::

@exr:hilb-perp-perp đưa ra chứng minh. Nó áp dụng @thm:hilb-decomposition cho bao đóng của $M$.

Phép thử “$M^\perp = \{0\}$” là cách thông thường để chứng minh một không gian con trù mật. Sau đây là hai không gian con của $\ell^2$, một đóng và một trù mật.

::: example ex:hilb-l2-hyperplanes (Hai siêu phẳng trong $\ell^2$)
Cho $a = (2^{-k})_{k \ge 1}$, nên $\lVert a \rVert^2 = \sum 4^{-k} = \frac13$. Tập $M = \{ x \in \ell^2 : \langle a, x \rangle = 0 \}$ là một không gian con đóng, với $M^\perp = \overline{\operatorname{span} \{a\}} = \operatorname{span} \{a\}$ theo @prop:hilb-perp-perp. Phân tích của $e_1$ là $e_1 = (e_1 - \frac32 a) + \frac32 a$, vì $\langle a, e_1 \rangle / \lVert a \rVert^2 = \frac32$, và khoảng cách từ $e_1$ đến $M$ là $\frac32 \lVert a \rVert = \frac{\sqrt3}{2} \approx 0.866$.

Bây giờ cho $D \subseteq c_{00}$ là tập các dãy hữu hạn với $\sum_k x_k = 0$. Nếu $y \perp D$, thì $y \perp e_1 - e_k$, nên $y_k = y_1$ với mọi $k$, và $y = 0$ vì $y \in \ell^2$. Vậy $D$ trù mật trong $\ell^2$, dù trong $\mathbb{R}^n$ các vectơ có tổng $0$ tạo thành một siêu phẳng, một không gian con đóng và không trù mật. @exr:hilb-dense-perp tìm thêm hai không gian con trù mật.
:::

## Xấp xỉ tốt nhất từ một hệ hữu hạn

Cho $u_1, \dots, u_m$ là các vectơ độc lập tuyến tính trong $H$, và $M$ là bao tuyến tính của chúng. Một không gian con hữu hạn chiều là đầy đủ (@sec:bsp-finite-dim), nên $M$ đóng. Viết $P x = \sum_j c_j u_j$. Điều kiện $x - P x \perp u_i$ với mỗi $i$ được viết thành
$$ \sum_{j = 1}^{m} \langle u_i, u_j \rangle c_j = \langle u_i, x \rangle \qquad (i = 1, \dots, m) . $$
Đây là [[normal-equations|hệ phương trình chuẩn]] của A1, trong mọi không gian Hilbert. Ma trận $G = (\langle u_i, u_j \rangle)$ là ma trận Gram của hệ. Nó khả nghịch, vì $\overline{c}^{\mathsf T} G c = \lVert \sum c_j u_j \rVert^2 > 0$ với $c \ne 0$. Sai số suy ra từ định lý: $\lVert x - P x \rVert^2 = \lVert x \rVert^2 - \lVert P x \rVert^2$, và $\lVert P x \rVert^2 = \langle P x, x \rangle$.

::: example ex:hilb-best-quadratic (Đa thức bậc hai tốt nhất trong $L^2$)
Lấy $f(x) = |x|$ trong $L^2[-1, 1]$, và $u_1, u_2, u_3 = 1, x, x^2$. Các tích trong là $\langle x^i, x^j \rangle = \frac{2}{i + j + 1}$ khi $i + j$ chẵn và $0$ khi $i + j$ lẻ, và $\langle x^i, |x| \rangle = \frac{2}{i + 2}$ khi $i$ chẵn. Vậy hệ phương trình chuẩn là
$$ \begin{pmatrix} 2 & 0 & 2/3 \\ 0 & 2/3 & 0 \\ 2/3 & 0 & 2/5 \end{pmatrix} \begin{pmatrix} c_0 \\ c_1 \\ c_2 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \\ 1/2 \end{pmatrix} . $$
Hàng thứ hai cho $c_1 = 0$. Ba lần hàng thứ ba trừ hàng thứ nhất cho $\frac{8}{15} c_2 = \frac12$, nên $c_2 = \frac{15}{16}$. Khi đó hàng thứ nhất cho $c_0 = \frac{3}{16}$. Vậy $p = \frac{3}{16} + \frac{15}{16} x^2$, như @sec:hilb-examples đã khẳng định. Với $\lVert f \rVert^2 = \frac23$ và $\langle p, f \rangle = \frac{3}{16} \cdot 1 + \frac{15}{16} \cdot \frac12 = \frac{21}{32}$, sai số là
$$ \lVert f - p \rVert^2 = \frac23 - \frac{21}{32} = \frac{1}{96} . $$
:::

Ma trận Gram của các đơn thức có điều kiện xấu, nên thuật toán dưới đây làm việc với các phân số chính xác.

::: algorithm alg:hilb-best (Xấp xỉ tốt nhất bằng hệ phương trình chuẩn)
1. cho ma trận Gram $G$ của $u_1, \dots, u_m$ và vectơ $b$ với $b_i = \langle u_i, x \rangle$
2. với $k = 1, \dots, m$
3. | với $i = k + 1, \dots, m$
4. | | trừ $G_{ik}/G_{kk}$ lần hàng $k$ của $[G \mid b]$ khỏi hàng $i$
5. với $i = m, \dots, 1$
6. | đặt $c_i = \big( b_i - \sum_{j > i} G_{ij} c_j \big) / G_{ii}$
7. trả về $c_1, \dots, c_m$, các hệ số của $P x = \sum c_i u_i$
:::

Phần tử trụ $G_{kk}$ ở bước 4 là tỉ số của hai định thức con chính góc của ma trận xác định dương $G$, nên nó dương. Hàm Go làm việc với các phân số của `math/big`.

```go file=examples/N7/hilbert/hilbert.go region=best
for k := 0; k < m; k++ {
    // G is positive definite, so the pivot A[k][k] is positive
    for i := k + 1; i < m; i++ {
        r := new(big.Rat).Quo(A[i][k], A[k][k])
        for j := k; j <= m; j++ {
            A[i][j].Sub(A[i][j], new(big.Rat).Mul(r, A[k][j]))
        }
    }
}
c := make([]*big.Rat, m)
for i := m - 1; i >= 0; i-- {
    s := new(big.Rat).Set(A[i][m])
    for j := i + 1; j < m; j++ {
        s.Sub(s, new(big.Rat).Mul(A[i][j], c[j]))
    }
    c[i] = s.Quo(s, A[i][i])
}
return c
```

::: check chk:hilb-projection
1. Tìm hình chiếu của $x = (1, 0, 0)$ lên mặt phẳng $x_1 + x_2 + x_3 = 0$, và khoảng cách từ $x$ đến mặt phẳng đó.
2. Trong $L^2[0, 1]$, cho $M$ như trong @ex:hilb-half-interval. Tìm $P f$ và khoảng cách từ $f$ đến $M$ với $f = 1$.
3. Cho $M$ là một không gian con của $H$ với $M^\perp = \{0\}$. Có nhất thiết $M$ bằng $H$ không?
:::
