---
title: "Hàm của một toán tử tự liên hợp compact"
source: content/N7-functional-analysis/10-compact-spectral-theorem/04-cst-functions.md
source_hash: "21f96a6f"
translator: agent
reviewed_by: ""
---

Một hàm $f$ tác động lên một ma trận đường chéo theo từng phần tử. Khai triển @eq:cst-expansion cho phép nó tác động theo cùng cách đó lên một toán tử tự liên hợp compact.

## Hàm cho bởi khai triển

Cho $T \in B(H)$ là compact và tự liên hợp, với $\mu_n$ và $e_n$ như trong @thm:cst-spectral, và cho $P_0$ là phép chiếu trực giao lên $\ker T$. Cho $f$ là một hàm bị chặn trên tập gồm các $\mu_n$ và $0$. Định nghĩa
$$ f(T) x = \sum_n f(\mu_n) \langle e_n, x \rangle \, e_n + f(0) P_0 x . $$ {#eq:cst-function}
Theo phần 3 của @thm:cst-spectral và @thm:hilb-parseval, $\lVert f(T) x \rVert^2 = \sum_n |f(\mu_n)|^2 |\langle e_n, x \rangle|^2 + |f(0)|^2 \lVert P_0 x \rVert^2$. Vậy $f(T)$ bị chặn, với $\lVert f(T) \rVert \le \sup |f|$. Với $f(\mu) = \mu^k$ và $k \ge 1$, nó cho $T^k$, vì $T^k e_n = \mu_n^k e_n$ và $T^k P_0 = 0$, còn $f(\mu) = 1$ cho $I$. Nếu $f$ thực, thì $f(T)$ tự liên hợp.

Giả sử $f(0) = 0$ và $f(\mu_n) \to 0$. Cho $f_N(T)$ giữ lại $N$ số hạng đầu tiên của @eq:cst-function. Toán tử này có hạng hữu hạn, và $\lVert f(T) - f_N(T) \rVert \le \sup_{n > N} |f(\mu_n)| \to 0$. Các toán tử compact tạo thành một không gian con đóng của $B(H)$ (@prop:fred-ideal), nên $f(T)$ compact.

## Căn bậc hai

Một toán tử tự liên hợp $T$ được gọi là một [[positive-operator|toán tử dương]] nếu $\langle x, T x \rangle \ge 0$ với mỗi $x$. Khi đó mỗi $\mu_n = \langle e_n, T e_n \rangle$ đều dương.

::: proposition prop:cst-square-root (Căn bậc hai của một toán tử compact dương)
Cho $T \in B(H)$ là compact, tự liên hợp và dương. Khi đó toán tử
$$ R x = \sum_n \sqrt{\mu_n} \, \langle e_n, x \rangle \, e_n $$
là compact, tự liên hợp và dương, và $R^2 = T$. Nó là toán tử dương duy nhất trong $B(H)$ có bình phương bằng $T$.
:::

::: proof
Toán tử $R$ là @eq:cst-function với $f(\mu) = \sqrt{\mu}$, trong đó $f(0) = 0$ và $\sqrt{\mu_n} \to 0$. Vậy $R$ compact và tự liên hợp, $\langle x, R x \rangle = \sum_n \sqrt{\mu_n} |\langle e_n, x \rangle|^2 \ge 0$, và $R^2 = T$ vì $R^2 e_n = \mu_n e_n$ và $R^2 P_0 = 0$.

Cho $S \in B(H)$ dương với $S^2 = T$. Khi đó $S T = S^3 = T S$. Vậy $S$ ánh xạ mỗi không gian riêng $\ker(\mu - T)$ vào chính nó: nếu $T x = \mu x$, thì $T S x = S T x = \mu S x$. Với $\mu \ne 0$, không gian riêng này hữu hạn chiều, và thu hẹp của $S$ lên nó là một toán tử dương có bình phương bằng $\mu I$. Theo @thm:spec-square-root, thu hẹp đó bằng $\sqrt{\mu} \, I$. Với $x \in \ker T$, ta có $\lVert S x \rVert^2 = \langle x, S^2 x \rangle = \langle x, T x \rangle = 0$. Vậy $S$ và $R$ trùng nhau trên mỗi $e_n$ và trên $\ker T$. Cả hai đều liên tục, nên $S = R$ theo phần 3 của @thm:cst-spectral.
:::

::: lean prop:cst-square-root
:::

Toán tử $R$ là [[operator-square-root|căn bậc hai của toán tử]] $\sqrt{T}$, như trong A2. @exr:cst-sqrt-k tìm $\sqrt{K}$.

## Giá trị kỳ dị

Bây giờ cho $H_1$ và $H_2$ là các không gian Hilbert, và cho $T \colon H_1 \to H_2$ là compact. Khi đó $T^* T$ compact (@prop:fred-ideal), tự liên hợp, và dương, vì $\langle x, T^* T x \rangle = \lVert T x \rVert^2$. Cũng theo đẳng thức đó, $\ker T^* T = \ker T$.

::: definition def:cst-singular-values (Giá trị kỳ dị của một toán tử compact)
Cho $T \colon H_1 \to H_2$ là một toán tử compact giữa các không gian Hilbert. Các [[singular-value|giá trị kỳ dị]] của $T$ là các số $s_1(T) \ge s_2(T) \ge \cdots > 0$ có bình phương là các trị riêng khác không của $T^* T$, mỗi số được liệt kê đúng bằng số chiều của không gian riêng tương ứng.
:::

::: lean def:cst-singular-values
:::

Vậy với $T \ne 0$, ta có $s_1(T)^2 = \lVert T^* T \rVert = \lVert T \rVert^2$ theo @prop:cst-norm-eigenvalue và @thm:sptr-adjoint, và $s_1(T) = \lVert T \rVert$. Với một ma trận, đây là các giá trị kỳ dị của A1. Nếu $T$ tự liên hợp, thì $T^* T = T^2$ có các trị riêng $\mu_n^2$, và $s_n(T) = |\mu_n|$ sau khi các $\mu_n$ được sắp theo môđun.

::: theorem thm:cst-schmidt (Khai triển Schmidt)
Cho $T \colon H_1 \to H_2$ là một toán tử compact giữa các không gian Hilbert, với các giá trị kỳ dị $s_n = s_n(T)$. Cho $(e_n)$ là các vectơ riêng trực chuẩn của $T^* T$ với $T^* T e_n = s_n^2 e_n$, như trong @thm:cst-spectral, và đặt $\tilde e_n = T e_n / s_n$. Khi đó $(\tilde e_n)$ trực chuẩn trong $H_2$, và với mỗi $x \in H_1$
$$ T x = \sum_n s_n \langle e_n, x \rangle \, \tilde e_n . $$ {#eq:cst-schmidt}
Nếu có vô hạn các $s_n$, thì tổng của $N$ số hạng đầu tiên sai khác $T$ một toán tử có chuẩn $s_{N+1}$.
:::

::: proof
Trước hết, $\langle \tilde e_m, \tilde e_n \rangle = \langle T e_m, T e_n \rangle / (s_m s_n) = \langle e_m, T^* T e_n \rangle / (s_m s_n) = (s_n / s_m) \langle e_m, e_n \rangle$, bằng $1$ khi $m = n$ và bằng $0$ trong các trường hợp khác. Theo phần 3 của @thm:cst-spectral cho $T^* T$, mỗi $x \in H_1$ có dạng $x = \sum_n \langle e_n, x \rangle e_n + x_0$ với $x_0 \in \ker T^* T = \ker T$. Áp dụng toán tử liên tục $T$. Vì $T e_n = s_n \tilde e_n$, ta được @eq:cst-schmidt. Phần còn lại của chuỗi là $\sum_{n > N} s_n \langle e_n, x \rangle \tilde e_n$. Chuẩn của nó nhiều nhất là $s_{N+1} \lVert x \rVert$ theo bất đẳng thức Bessel, và dấu bằng xảy ra với $x = e_{N+1}$.
:::

::: lean thm:cst-schmidt
:::

Vậy khai triển Schmidt cho một chứng minh thứ hai của @prop:fred-finite-rank-limit. @exr:cst-schmidt-best chỉ ra rằng không toán tử hạng $N$ nào đến gần $T$ hơn $s_{N+1}$.

## Các giá trị kỳ dị của $V$

Toán tử Volterra $V f(x) = \int_0^x f$ không có trị riêng nào (@ex:sptr-volterra-no-eigenvalue), nhưng các giá trị kỳ dị của nó có dạng tường minh. Theo @ex:sptr-volterra-adjoint, $V^* g(x) = \int_x^1 g$.

::: proposition prop:cst-volterra-norm (Các giá trị kỳ dị của $V$) {lean="none: Mathlib does not have the complete system of cosines with half-integer frequencies on an interval"}
Toán tử $V^* V$ là toán tử tích phân trên $L^2[0, 1]$ với nhân $1 - \max(x, y)$. Các trị riêng của nó là $1/((n - \frac12)^2 \pi^2)$, $n \ge 1$, với các hàm riêng $\sqrt2 \cos((n - \frac12) \pi x)$, và các hàm riêng này tạo thành một hệ trực chuẩn đầy đủ của $L^2[0, 1]$. Vậy
$$ s_n(V) = \frac{1}{(n - \frac12) \pi} , \qquad \lVert V \rVert = s_1(V) = \frac{2}{\pi} . $$
:::

::: proof
Với $g \in L^2[0, 1]$, theo định lý Fubini (@thm:fub-fubini),
$$ V^* V g(x) = \int_x^1 \! \int_0^t g(y) \, dy \, dt = \int_0^1 g(y) \big( 1 - \max(x, y) \big) \, dy , $$
vì với $y$ cố định, biến $t$ chạy trên $[\max(x, y), 1]$. Đặt $w = V^* V u$ với một hàm liên tục $u$. Khi đó $w'(x) = -\int_0^x u$ và $w'' = -u$, với $w'(0) = 0$ và $w(1) = 0$.

Bây giờ cho $V^* V u = \mu u$ với $u \ne 0$. Khi đó $\mu > 0$, vì $\mu \lVert u \rVert^2 = \lVert V u \rVert^2$ và $V$ là đơn ánh (@prop:bop-volterra-range). Vậy $u = V^* V u / \mu$ liên tục, rồi khả vi liên tục hai lần, và $-u'' = u/\mu$ với $u'(0) = 0$ và $u(1) = 0$. Với $\omega = 1/\sqrt{\mu}$, điều này cho $u = c \cos(\omega x)$ với $\cos \omega = 0$, nên $\omega = (n - \frac12) \pi$. Ngược lại, với $u = \cos(\omega x)$, hàm $d = u - \omega^2 V^* V u$ là tuyến tính với $d'(0) = d(1) = 0$, nên $d = 0$. Hạt nhân của $V^* V$ là $\ker V = \{0\}$, và @cor:cst-eigenbasis cho hệ đầy đủ.
:::

Đây là một chứng minh thứ hai của $\lVert V \rVert = 2/\pi$ (@ex:bop-volterra-norm). Nó cũng giải thích các trọng số của phép thử Schur trong Chương 3. Cặp $\cos(\pi x/2)$, $\sin(\pi x/2)$ là cặp Schmidt thứ nhất của $V$, với $V e_1 = s_1 \tilde e_1$ và $V^* \tilde e_1 = s_1 e_1$, nên phép thử Schur với các trọng số này là chính xác. Theo cùng cách đó, $\sin(\pi x)$ là một vectơ riêng của $K$ ứng với $\lVert K \rVert$. @fig:cst-volterra vẽ bốn hàm riêng đầu tiên.

::: figure fig:cst-volterra {fig=n7-cst-volterra width=0.6}
Các hàm riêng $\cos((n - \frac12) \pi x)$ của $V^* V$ trên $[0, 1]$ với $n = 1, 2, 3, 4$.
:::

Một phép rời rạc hóa cho cùng các con số. Công thức hình thang với các nút $x_i = i/n$ và các trọng số $w_i$ biến bài toán trị riêng thành $\sum_j w_j k(x_i, x_j) u_j = \mu u_i$, một bài toán đối xứng đối với các ẩn $\sqrt{w_i} u_i$.

::: algorithm alg:cst-kernel (Các trị riêng của một nhân rời rạc hóa)
Cho $k$ là một nhân đối xứng liên tục trên $[0, 1]^2$. Lập ma trận $a_{ij} = \sqrt{w_i} \, k(x_i, x_j) \sqrt{w_j}$, tìm các trị riêng và các vectơ riêng đơn vị của nó bằng @alg:cst-jacobi, và chia các thành phần của mỗi vectơ riêng cho $\sqrt{w_i}$. Ta được các trị riêng xấp xỉ của toán tử tích phân và các hàm riêng của nó tại các nút.

```go file=examples/N7/compactspec/compactspec.go region=kernel
a := make([][]float64, n+1)
for i := range n + 1 {
    a[i] = make([]float64, n+1)
    for j := range n + 1 {
        a[i][j] = math.Sqrt(w[i]) * k(x[i], x[j]) * math.Sqrt(w[j])
    }
}
vals, vecs := Jacobi(a)
for _, u := range vecs {
    for i := range u {
        u[i] /= math.Sqrt(w[i])
    }
}
```
:::

Với nhân $1 - \max(x, y)$ và $n = 200$, hai trị riêng lớn nhất là $0.405287$ và $0.045034$, so với $4/\pi^2 = 0.405285$ và $4/(9 \pi^2) = 0.045032$.

::: check chk:cst-functions
1. Với $K$, viết $K^2$ ở dạng @eq:cst-function, và cho các trị riêng của nó.
2. Cho $T$ compact và tự liên hợp với các trị riêng $1/n$ cho $n$ lẻ và $-1/n$ cho $n$ chẵn, mỗi trị riêng là đơn. Tìm $s_1(T)$, $s_2(T)$ và $s_3(T)$.
3. Toán tử $V V^*$ có compact không, và chuẩn của nó là bao nhiêu?
:::
