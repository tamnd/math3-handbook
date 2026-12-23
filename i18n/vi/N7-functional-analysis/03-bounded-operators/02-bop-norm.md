---
title: Chuẩn toán tử
source: content/N7-functional-analysis/03-bounded-operators/02-bop-norm.md
source_hash: "ef37c423"
translator: agent
reviewed_by: ""
---

Chuẩn của $T \in B(X, Y)$ là $\lVert T \rVert = \sup \{ \lVert T x \rVert : \lVert x \rVert \le 1 \}$ (@def:nsp-operator-norm). Đó là số $C$ nhỏ nhất với $\lVert T x \rVert \le C \lVert x \rVert$ với mọi $x$, và $\lVert T_1 T_2 \rVert \le \lVert T_1 \rVert \, \lVert T_2 \rVert$ (@thm:nsp-bounded-continuous). Để tìm một chuẩn, ta cần hai cận. Một bất đẳng thức cho $\lVert T x \rVert \le C \lVert x \rVert$ với mọi $x$, và một vectơ thử, hoặc một dãy vectơ thử, cho thấy không có $C$ nào nhỏ hơn dùng được.

## Ma trận

Với một ma trận $A$ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$ với các chuẩn Euclid, chuẩn là giá trị kỳ dị lớn nhất $\sigma_1$, theo A1 (@thm:norm-sigma). Vậy $\lVert A \rVert^2$ là trị riêng lớn nhất của $A^{\mathsf{T}} A$. Về mặt hình học, $A$ biến mặt cầu đơn vị thành một ellipsoid, và $\lVert A \rVert$ là bán trục dài nhất của nó.

::: example ex:bop-matrix-norm (Chuẩn của một phép trượt)
Cho $A$ có các hàng $(1, 1)$ và $(0, 1)$. Khi đó $A^{\mathsf{T}} A$ có các hàng $(1, 1)$ và $(1, 2)$, với các trị riêng $(3 \pm \sqrt5)/2$. Căn bậc hai của chúng là $(1 + \sqrt5)/2 \approx 1.618$ và $(\sqrt5 - 1)/2 \approx 0.618$. Vậy $\lVert A \rVert = (1 + \sqrt5)/2$, trong khi các phần tử của $A$ và các trị riêng của nó đều không vượt quá $1$. @fig:bop-matrix-norm vẽ đường tròn đơn vị và ảnh của nó.
:::

::: figure fig:bop-matrix-norm {fig=n7-bop-matrix-norm width=0.6}
Đường tròn đơn vị và ảnh của nó qua phép trượt có các hàng $(1, 1)$ và $(0, 1)$. Ảnh là một elip với các bán trục $(1 + \sqrt5)/2 \approx 1.618$ và $(\sqrt5 - 1)/2 \approx 0.618$. Bán trục dài hơn, vẽ bằng một mũi tên, là chuẩn của phép trượt.
:::

## Tính đầy đủ của $B(X, Y)$

N3 đã chứng minh rằng $B(X, Y)$ là một không gian Banach khi $Y$ là một không gian Banach. Điều ngược lại cũng đúng, miễn là $X$ có một phiếm hàm tuyến tính bị chặn khác $0$.

::: theorem thm:bop-complete (Khi nào $B(X, Y)$ đầy đủ)
Cho $X$ và $Y$ là các không gian định chuẩn.

1. Nếu $Y$ là một không gian Banach, thì $B(X, Y)$ là một không gian Banach.
2. Giả sử có một phiếm hàm tuyến tính bị chặn $\varphi$ trên $X$, thực hay phức theo vô hướng của $X$, với $\varphi \ne 0$. Nếu $B(X, Y)$ là một không gian Banach, thì $Y$ là một không gian Banach.
:::

::: proof
Phần 1 là phần 3 của @thm:nsp-bounded-continuous. Với phần 2, chọn $x_0 \in X$ với $\varphi(x_0) = 1$. Với $y \in Y$, đặt $T_y x = \varphi(x) \, y$. Khi đó $T_y \in B(X, Y)$ và $\lVert T_y \rVert = \lVert \varphi \rVert \, \lVert y \rVert$. Cho $(y_n)$ là một dãy Cauchy trong $Y$. Khi đó $\lVert T_{y_n} - T_{y_m} \rVert = \lVert \varphi \rVert \, \lVert y_n - y_m \rVert$, nên $(T_{y_n})$ là một dãy Cauchy trong $B(X, Y)$. Nó hội tụ đến một $T$ nào đó. Khi đó $y_n = T_{y_n} x_0 \to T x_0$, vì $\lVert T_{y_n} x_0 - T x_0 \rVert \le \lVert T_{y_n} - T \rVert \, \lVert x_0 \rVert$.
:::

::: lean thm:bop-complete
:::

Trong mọi không gian của cuốn sách này, ta có thể viết ra một phiếm hàm $\varphi \ne 0$, chẳng hạn $x \mapsto x_1$ trên $\ell^p$ hoặc $f \mapsto \int_0^1 f$ trên $L^2[0, 1]$. Chương 4 chứng minh rằng mọi không gian định chuẩn $X \ne \{0\}$ đều có một phiếm hàm như vậy, nhờ định lý Hahn-Banach. Vậy $B(X, Y)$ đầy đủ đúng khi $Y$ đầy đủ.

## Phép dịch và phép nhân

Phép dịch phải bảo toàn mọi chuẩn, nên $\lVert S \rVert = 1$ trên mỗi $\ell^p$. Phép dịch trái có $\lVert S^* x \rVert_p \le \lVert x \rVert_p$ và $S^* e_2 = e_1$, trong đó $e_k$ là dãy có $1$ ở vị trí $k$ và $0$ ở các vị trí khác. Vậy $\lVert S^* \rVert = 1$ cũng vậy. Một toán tử nhân có chuẩn bằng chuẩn của hàm của nó.

::: proposition prop:bop-mult-norm (Chuẩn của một toán tử nhân)
Với $g \in L^\infty[0, 1]$, $\lVert M_g \rVert = \lVert g \rVert_\infty$.
:::

::: proof
Mục 3.1 đã cho $\lVert M_g \rVert \le \lVert g \rVert_\infty$. Cho $0 < c < \lVert g \rVert_\infty$. Theo @def:lsp-ess-sup, tập $A = \{ x : |g(x)| > c \}$ có độ đo $m(A) > 0$. Đặt $f = \mathbb{1}_A$. Khi đó $\lVert M_g f \rVert^2 = \int_A g^2 \ge c^2 m(A) = c^2 \lVert f \rVert^2$. Vậy $\lVert M_g \rVert \ge c$ với mọi $c$ như vậy.
:::

::: lean prop:bop-mult-norm
:::

Với $M$, chuẩn bằng $1$, nhưng không có $f \ne 0$ nào có $\lVert M f \rVert = \lVert f \rVert$. Thật vậy, $x^2 f(x)^2 < f(x)^2$ tại mọi chỗ mà $0 < x < 1$ và $f(x) \ne 0$, nên $\lVert M f \rVert < \lVert f \rVert$. Các hàm $f_n = \sqrt{n} \, \mathbb{1}_{[1 - 1/n, 1]}$ có $\lVert f_n \rVert = 1$ và $\lVert M f_n \rVert \ge 1 - 1/n$. Chúng dồn khối lượng về gần $x = 1$, nơi $x$ lớn nhất.

## Toán tử Volterra

Mục 3.1 đã cho $|V f(x)| \le \sqrt{x} \, \lVert f \rVert$. Bình phương rồi lấy tích phân cho $\lVert V f \rVert^2 \le \frac12 \lVert f \rVert^2$, nên $\lVert V \rVert \le 1/\sqrt2 \approx 0.707$. Để có một cận dưới, thử $f(x) = \cos(\pi x/2)$. Khi đó $V f(x) = (2/\pi) \sin(\pi x/2)$. Vì $\int_0^1 \cos^2(\pi x/2) \, dx = \int_0^1 \sin^2(\pi x/2) \, dx = \frac12$, ta có $\lVert V f \rVert = (2/\pi) \lVert f \rVert$. Vậy $0.637 \approx 2/\pi \le \lVert V \rVert \le 0.707$. Phép thử Schur dưới đây lấp khoảng cách này.

Cận nhờ bất đẳng thức Cauchy-Schwarz dùng được cho mọi nhân bình phương khả tích trên hình vuông. Nó là bản tương tự cho $L^2$ của cận $\max_x \int_a^b |k(x, y)| \, dy$ trên $C[a, b]$, vốn là chuẩn chính xác ở đó (@exr:nsp-integral-operator-norm).

::: proposition prop:bop-kernel-bound (Cận bởi chuẩn của nhân)
Cho $k \in L^2([0, 1]^2)$. Khi đó $k$ là nhân của một toán tử tích phân $T_k$ trên $L^2[0, 1]$, và
$$ \lVert T_k \rVert \le \lVert k \rVert_{L^2} = \Big( \int_0^1 \!\! \int_0^1 k(x, y)^2 \, dy \, dx \Big)^{1/2} . $$
:::

::: proof
Cho $f \in L^2[0, 1]$. Theo bất đẳng thức Cauchy-Schwarz trên hình vuông, $\iint |k(x, y) f(y)| \, dy \, dx \le \lVert k \rVert_{L^2} \lVert f \rVert$. Vậy $k(x, y) f(y)$ khả tích trên hình vuông, và theo định lý Fubini, $T_k f(x)$ xác định với hầu hết $x$ và đo được theo $x$. Theo định lý Tonelli, $\int_0^1 k(x, y)^2 \, dy$ hữu hạn với hầu hết $x$. Với các $x$ như vậy, bất đẳng thức Cauchy-Schwarz cho $|T_k f(x)|^2 \le \int_0^1 k(x, y)^2 \, dy \, \lVert f \rVert^2$. Lấy tích phân theo $x$.
:::

::: lean prop:bop-kernel-bound
:::

Với $V$, cận này lại là $1/\sqrt2$. Với $K$, nó tốt hơn: $\lVert k \rVert_{L^2}^2 = \frac1{90}$, nên $\lVert K \rVert \le 1/\sqrt{90} \approx 0.1054$. Giá trị này gần giá trị thật $1/\pi^2 \approx 0.1013$.

## Phép thử Schur

Một cận sắc hơn dùng hai hàm trọng dương, mỗi hàm cho một biến.

::: proposition prop:bop-schur (Phép thử Schur)
Cho $(A, \mu)$ và $(B, \nu)$ là các không gian độ đo $\sigma$-hữu hạn, và cho $k \ge 0$ đo được trên $A \times B$. Giả sử có các hàm đo được $p$ trên $A$ và $q$ trên $B$ dương hầu khắp nơi, và các số $\alpha, \beta > 0$, với
$$ \int_B k(x, y) \, q(y) \, d\nu(y) \le \alpha \, p(x) , \qquad \int_A k(x, y) \, p(x) \, d\mu(x) \le \beta \, q(y) $$
với hầu hết $x \in A$ và hầu hết $y \in B$. Khi đó $(T f)(x) = \int_B k(x, y) f(y) \, d\nu(y)$ xác định một toán tử bị chặn $T \colon L^2(\nu) \to L^2(\mu)$ với $\lVert T \rVert \le \sqrt{\alpha \beta}$.
:::

::: proof
Cho $f \in L^2(\nu)$. Viết $k |f| = (k q)^{1/2} \cdot (k/q)^{1/2} |f|$ và áp dụng bất đẳng thức Cauchy-Schwarz theo $y$:
$$ \Big( \int_B k(x, y) |f(y)| \, d\nu(y) \Big)^2 \le \alpha \, p(x) \int_B k(x, y) \frac{f(y)^2}{q(y)} \, d\nu(y) . $$
Lấy tích phân theo $x$. Theo định lý Tonelli, ở vế phải ta có thể lấy tích phân theo $x$ trước:
$$ \int_A \Big( \int_B k |f| \, d\nu \Big)^2 d\mu \le \alpha \int_B \frac{f(y)^2}{q(y)} \Big( \int_A k(x, y) \, p(x) \, d\mu(x) \Big) d\nu(y) \le \alpha \beta \lVert f \rVert^2 . $$
Vậy tích phân xác định $T f(x)$ hội tụ tuyệt đối với hầu hết $x$, và $\lVert T f \rVert^2 \le \alpha \beta \lVert f \rVert^2$.
:::

::: lean prop:bop-schur
:::

Các hàm trọng nên gần với các hàm mà tại đó $T$ kéo giãn nhiều nhất. Với $V$, phép tính ở trên gợi ý $p(x) = \sin(\pi x/2)$ và $q(y) = \cos(\pi y/2)$. Cả hai đều dương trên $(0, 1)$.

::: example ex:bop-volterra-norm (Chuẩn của $V$)
Với nhân $\mathbb{1}_{y < x}$ của $V$,
$$ \int_0^x \cos \frac{\pi y}{2} \, dy = \frac2\pi \sin \frac{\pi x}{2} , \qquad \int_y^1 \sin \frac{\pi x}{2} \, dx = \frac2\pi \cos \frac{\pi y}{2} . $$
Vậy phép thử Schur áp dụng được với $\alpha = \beta = 2/\pi$, và $\lVert V \rVert \le 2/\pi$. Với hàm thử $\cos(\pi x/2)$ ở trên, $\lVert V \rVert = 2/\pi$.
:::

Cũng như vậy, hàm trọng $\sin(\pi x)$ cho $\lVert K \rVert = 1/\pi^2$ (@exr:bop-k-norm). Chương 10 giải thích vì sao các hàm trọng này dùng được. Hàm $\sin(\pi x)$ là một hàm riêng của $K$, và $\cos(\pi x/2)$ là một hàm riêng của toán tử $V^* V$ của Chương 8, trong đó $(V^* g)(x)$ là tích phân của $g$ từ $x$ đến $1$.

## Bất đẳng thức Hilbert

Phép thử Schur cũng dùng được cho tổng, với độ đo đếm trên $\mathbb{N} = \{1, 2, \ldots\}$. Bất đẳng thức tiếp theo mang tên Hilbert. Schur tìm ra hằng số tốt nhất $\pi$ vào năm 1911 [@schur1911], và chứng minh dưới đây dùng phép thử của ông.

::: theorem thm:bop-hilbert-inequality (Bất đẳng thức Hilbert)
Ma trận Hilbert $H$ với các phần tử $h_{ij} = 1/(i + j - 1)$ với $i, j \ge 1$ xác định một toán tử bị chặn trên $\ell^2$ với $\lVert H \rVert \le \pi$. Vậy với mọi $a, b \in \ell^2$,
$$ \Big| \sum_{i, j \ge 1} \frac{a_i b_j}{i + j - 1} \Big| \le \pi \, \lVert a \rVert_2 \lVert b \rVert_2 . $$
:::

::: proof
Ta dùng phép thử Schur với $p_i = q_i = (i - \frac12)^{-1/2}$. Ma trận đối xứng, nên ta chỉ cần một trong hai cận. Cố định $i$ và đặt $c = i - \frac12$. Khi đó $i + j - 1 = c + (j - \frac12)$, và
$$ \sum_{j \ge 1} h_{ij} \, q_j = \sum_{j \ge 1} u\big(j - \tfrac12\big) , \qquad u(y) = \frac{y^{-1/2}}{y + c} . $$
Các hàm $y^{-1/2}$ và $1/(y + c)$ dương, giảm và lồi trên $(0, \infty)$. Vậy tích $u$ của chúng lồi, vì $(v w)'' = v'' w + 2 v' w' + v w'' \ge 0$. Với một hàm lồi $u$, tiếp tuyến tại trung điểm của $[j - 1, j]$ nằm dưới đồ thị. Lấy tích phân tiếp tuyến trên khoảng đó cho $u(j - \frac12) \le \int_{j-1}^j u$. Lấy tổng theo $j$ và đặt $y = c t^2$:
$$ \sum_{j \ge 1} u\big(j - \tfrac12\big) \le \int_0^\infty \frac{y^{-1/2}}{y + c} \, dy = \frac{2}{\sqrt{c}} \int_0^\infty \frac{dt}{1 + t^2} = \frac{\pi}{\sqrt{c}} = \pi \, p_i . $$
Vậy $\alpha = \beta = \pi$, và $\lVert H \rVert \le \pi$. Cận cho tổng kép suy ra từ $|\langle H a, b \rangle| \le \lVert H a \rVert_2 \lVert b \rVert_2$.
:::

::: lean thm:bop-hilbert-inequality
:::

Hằng số $\pi$ là tốt nhất (@exr:bop-schur-1911). Chuẩn của các ma trận con góc cỡ $n$ nhân $n$ của $H$ tăng chậm về $\pi$, và tại $n = 1000$ chuẩn vẫn còn dưới $2.45$ (@exr:bop-compute).

## Tính một chuẩn

Chuẩn của một ma trận là căn bậc hai của trị riêng lớn nhất của $A^{\mathsf{T}} A$, và phương pháp lũy thừa tìm ra nó. Mỗi bước áp dụng $A$ rồi đến $A^{\mathsf{T}}$, nên không bao giờ phải lập $A^{\mathsf{T}} A$.

::: algorithm alg:bop-power (Chuẩn của một ma trận bằng phương pháp lũy thừa)
1. cho một ma trận cỡ $m$ nhân $n$, ký hiệu $A$, và một dung sai $\tau$
2. đặt $v = (1, \dots, 1)/\sqrt{n}$ và $s = 0$
3. lặp: đặt $w = A v$, $s' = \lVert w \rVert$ và $u = A^{\mathsf{T}} w$
4. đặt $v = u/\lVert u \rVert$; nếu $|s' - s| \le \tau s'$, trả về $s'$; ngược lại đặt $s = s'$
:::

Nếu $v$ có thành phần theo vectơ kỳ dị đầu tiên, các ước lượng $s'$ tăng tới $\sigma_1$. Sai số giảm khoảng theo thừa số $(\sigma_2/\sigma_1)^4$ ở mỗi bước, trong đó $\sigma_2$ là giá trị kỳ dị thứ hai.

```go file=examples/N7/opnorm/opnorm.go region=power
v := make([]float64, n)
for j := range v {
    v[j] = 1 / math.Sqrt(float64(n))
}
sigma := 0.0
for it := 0; it < maxIter; it++ {
    w := MatVec(a, v)
    next := norm2(w)
    u := MatTVec(a, w)
    nu := norm2(u)
    if nu == 0 {
        return next
    }
    for j := range v {
        v[j] = u[j] / nu
    }
    if math.Abs(next-sigma) <= tol*next {
        return next
    }
    sigma = next
}
return sigma
```

Để tính chuẩn của một toán tử tích phân, ta thay nó bằng một ma trận. Chia $[0, 1]$ thành $n$ ô có độ rộng $h = 1/n$, với các trung điểm $x_i = (i - \frac12) h$.

::: algorithm alg:bop-discretize (Ma trận của một toán tử tích phân)
1. cho một nhân $k$ trên $[0, 1]^2$ và $n \ge 1$
2. đặt $h = 1/n$ và $x_i = (i - \frac12) h$ với $i = 1, \dots, n$
3. trả về ma trận cỡ $n$ nhân $n$, ký hiệu $A$, với $a_{ij} = h \, k(x_i, x_j)$
:::

```go file=examples/N7/opnorm/opnorm.go region=discretize
h := 1 / float64(n)
a := make([][]float64, n)
for i := range a {
    a[i] = make([]float64, n)
    x := (float64(i) + 0.5) * h
    for j := range a[i] {
        y := (float64(j) + 0.5) * h
        a[i][j] = h * k(x, y)
    }
}
return a
```

Với $V$, gán cho nhân giá trị $\frac12$ trên đường chéo. Khi đó $A$ có $h$ dưới đường chéo và $\frac{h}{2}$ trên đường chéo. Đây chính là ma trận của $P V P$, trong đó $P$ biến $f$ thành trung bình của nó trên mỗi ô, trong cơ sở trực chuẩn $\sqrt{n} \, \mathbb{1}_{\text{ô}}$. Vậy $\lVert A \rVert \le \lVert V \rVert$. Các chuẩn tính được là $0.6353102$ với $n = 10$, $0.6366067$ với $n = 100$ và $0.6366196$ với $n = 1000$, so với $2/\pi = 0.6366198$. Chúng khớp với $\frac{1}{2n} \cot \frac{\pi}{4n}$ đến mười hai chữ số.

::: check chk:bop-norm
1. Tìm chuẩn của ma trận đường chéo có các phần tử $3$ và $-4$, và của hàng $(1, 2, 2)$ như một ánh xạ từ $\mathbb{R}^3$ vào $\mathbb{R}$.
2. Chứng minh rằng $\lVert M_g \rVert = 2$ với $g(x) = 2 - x$, và chuẩn này không đạt được.
3. Trong chứng minh của @thm:bop-complete, vì sao $\lVert T_y \rVert = \lVert \varphi \rVert \, \lVert y \rVert$?
:::
