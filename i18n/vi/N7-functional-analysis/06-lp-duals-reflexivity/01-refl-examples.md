---
title: Các phiếm hàm cho bởi các hàm
source: content/N7-functional-analysis/06-lp-duals-reflexivity/01-refl-examples.md
source_hash: "c38dbeb9"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Hölder biến mỗi hàm của $L^q$ thành một phiếm hàm bị chặn trên $L^p$. Mục này tính chuẩn của phiếm hàm đó, và tìm vectơ đơn vị tại đó phiếm hàm đạt chuẩn của nó.

Cho $1 \le p \le \infty$ và $g \in L^q(\mu)$. Với $f \in L^p(\mu)$, đặt
$$ \varphi_g(f) = \int f g \, d\mu . $$
Theo @thm:lsp-holder, tích $f g$ khả tích, và $|\varphi_g(f)| \le \lVert g \rVert_q \lVert f \rVert_p$. Vậy $\varphi_g$ là một phiếm hàm bị chặn trên $L^p(\mu)$ với $\lVert \varphi_g \rVert \le \lVert g \rVert_q$, và ánh xạ $g \mapsto \varphi_g$ từ $L^q$ vào $(L^p)^*$ là tuyến tính. Với độ đo đếm trên $\mathbb{N}$, đó là ánh xạ $b \mapsto \varphi_b$ của Chương 3.

## Hàm chuẩn hóa

::: definition def:refl-norming (Hàm chuẩn hóa)
Cho $1 < p < \infty$, và cho $f \in L^p(\mu)$ với $f \ne 0$. Hàm chuẩn hóa của $f$ là
$$ u_f = \frac{|f|^{p - 1} \operatorname{sgn} f}{\lVert f \rVert_p^{p - 1}} , $$
trong đó $\operatorname{sgn} f$ bằng $1$, $0$ hoặc $-1$ tại các điểm mà $f$ dương, bằng không hoặc âm.
:::

::: lean def:refl-norming
:::

Vì $(p - 1) q = p$, ta có $|u_f|^q = |f|^p / \lVert f \rVert_p^p$ và $f u_f = |f|^p / \lVert f \rVert_p^{p - 1}$. Lấy tích phân, ta được
$$ \lVert u_f \rVert_q = 1 , \qquad \varphi_{u_f}(f) = \int f u_f \, d\mu = \lVert f \rVert_p . $$
Vậy $\varphi_{u_f}$ là một phiếm hàm đạt chuẩn của $f$ theo nghĩa của @thm:hahn-norming, và ở đây nó có một công thức. Với $p = 2$, hàm chuẩn hóa là vectơ đơn vị $f / \lVert f \rVert_2$, như trong định lý Riesz-Fréchet (@thm:hilb-riesz-frechet). Định nghĩa cũng áp dụng cho $g \in L^q$ khi đổi vai trò của $p$ và $q$, và khi đó $u_g \in L^p$.

Bất đẳng thức Hölder trở thành đẳng thức khi và chỉ khi $f g \ge 0$ và $|f|^p$ và $|g|^q$ tỉ lệ với nhau, theo trường hợp dấu bằng trong @thm:lsp-holder. Cặp $f$ và $u_f$ có cả hai tính chất này, vì $|u_f|^q = |f|^p / \lVert f \rVert_p^p$. @fig:refl-holder-equality minh họa một cặp như vậy, và một cặp không tỉ lệ với nhau.

::: figure fig:refl-holder-equality {fig=n7-refl-holder-equality width=0.9}
Hàm $f(t) = 2 - 3t$ của $L^3[0, 1]$ và hai hàm $g$ với $f g \ge 0$. Trái: $g = u_f$. Các đường cong $|f|^3$ và $|g|^{3/2}$ tỉ lệ với nhau, và $\int_0^1 f g = \lVert f \rVert_3 \lVert g \rVert_{3/2}$. Phải: $g = f$. Các đường cong không tỉ lệ với nhau, và $\int_0^1 f g < \lVert f \rVert_3 \lVert g \rVert_{3/2}$.
:::

## Chuẩn của $\varphi_g$

::: proposition prop:refl-holder-norm (Chuẩn của một phiếm hàm cho bởi một hàm)
Cho $1 \le p \le \infty$ và $g \in L^q(\mu)$. Với $p = 1$, giả sử $\mu$ là $\sigma$-hữu hạn. Khi đó $\lVert \varphi_g \rVert = \lVert g \rVert_q$. Với $1 < p < \infty$ và $g \ne 0$, chuẩn đạt được trên mặt cầu đơn vị của $L^p$ tại đúng $f = u_g$.
:::

::: proof
Bất đẳng thức Hölder cho $\lVert \varphi_g \rVert \le \lVert g \rVert_q$, và ta có thể giả sử $g \ne 0$.

Cho $1 < p < \infty$. Khi đó $\lVert u_g \rVert_p = 1$ và $\varphi_g(u_g) = \lVert g \rVert_q$. Ngược lại, cho $\lVert f \rVert_p = 1$ và $\int f g \, d\mu = \lVert g \rVert_q$. Khi đó cả hai bước của $\int f g \le \int |f g| \le \lVert f \rVert_p \lVert g \rVert_q$ đều là đẳng thức. Bước thứ nhất cho $f g \ge 0$ hầu khắp nơi. Bước thứ hai cho $|f|^p = |g|^q / \lVert g \rVert_q^q$ hầu khắp nơi, theo trường hợp dấu bằng trong @thm:lsp-holder. Vậy $|f| = |u_g|$, và $f$ cùng dấu với $g$. Do đó $f = u_g$.

Cho $p = \infty$ và $q = 1$. Khi đó $f = \operatorname{sgn} g$ có $\lVert f \rVert_\infty \le 1$ và $\varphi_g(f) = \int |g| \, d\mu = \lVert g \rVert_1$.

Cho $p = 1$, $q = \infty$, và $0 < c < \lVert g \rVert_\infty$. Tập $A = \{ |g| > c \}$ có $\mu(A) > 0$. Vì $\mu$ là $\sigma$-hữu hạn, $A$ có một tập con $B$ với $0 < \mu(B) < \infty$. Đặt $f = \mu(B)^{-1} \mathbf{1}_B \operatorname{sgn} g$. Khi đó $\lVert f \rVert_1 = 1$ và $\varphi_g(f) = \mu(B)^{-1} \int_B |g| \, d\mu \ge c$. Vậy $\lVert \varphi_g \rVert \ge c$ với mỗi $c < \lVert g \rVert_\infty$.
:::

::: lean prop:refl-holder-norm
:::

Vậy $g \mapsto \varphi_g$ bảo toàn chuẩn, và nó là đơn ánh. Với $p = 1$, giả thiết về $\mu$ là cần thiết, và chuẩn không nhất thiết đạt được (@exr:refl-l1-not-attained).

::: example ex:refl-infinite-atom (Một điểm có độ đo vô hạn)
Cho $\Omega = \{ a \}$ với $\mu(\{ a \}) = \infty$. Một hàm $f$ với $\int |f| \, d\mu < \infty$ phải có $f(a) = 0$, nên $L^1(\mu) = \{ 0 \}$. Mỗi hằng số nằm trong $L^\infty(\mu)$, nên $L^\infty(\mu)$ là đường thẳng $\mathbb{R}$. Mỗi $\varphi_g$ là phiếm hàm $0$ trên $L^1(\mu)$, và $\lVert \varphi_g \rVert = 0 < \lVert g \rVert_\infty$ với $g \ne 0$.
:::

## Kế hoạch của chương

Ánh xạ $g \mapsto \varphi_g$ là một phép đẳng cự từ $L^q$ vào $(L^p)^*$, với $p = 1$ khi $\mu$ là $\sigma$-hữu hạn. Câu hỏi là nó có là toàn ánh hay không. Mục 6.2 chứng minh rằng nó là toàn ánh với $1 < p < \infty$ và mọi độ đo, và Mục 6.3 làm điều tương tự với $p = 1$ và một độ đo $\sigma$-hữu hạn. Với $p = \infty$, nó không là toàn ánh. Sau đó Mục 6.4 định nghĩa các không gian phản xạ, và các Mục 6.5 đến 6.7 nghiên cứu chúng.

Với một hàm bậc thang trên $[0, 1]$, hàm chuẩn hóa cũng là một hàm bậc thang, và một chương trình có thể tính nó. Cho $f$ nhận giá trị $f_i$ trên khoảng thứ $i$ trong $m$ khoảng có độ dài $1 / m$.

::: algorithm alg:refl-norming (Hàm chuẩn hóa của một hàm bậc thang)
1. cho $1 < p < \infty$ và các giá trị $f_1, \dots, f_m$ của một hàm bậc thang $f$, không đồng thời bằng $0$
2. đặt $N = \big( \frac1m \sum_i |f_i|^p \big)^{1/p}$, chuẩn $\lVert f \rVert_p$
3. với mỗi $i$, đặt $g_i = (|f_i| / N)^{p - 1} \operatorname{sgn} f_i$, giá trị của $u_f$ trên khoảng thứ $i$
4. trả về $g_1, \dots, g_m$ và giá trị ghép cặp $\frac1m \sum_i f_i g_i$
:::

```go file=examples/N7/lpdual/lpdual.go region=norming
m := float64(len(f))
n := 0.0
for _, v := range f {
    n += math.Pow(math.Abs(v), p)
}
n = math.Pow(n/m, 1/p)
g := make([]float64, len(f))
pair := 0.0
for i, v := range f {
    g[i] = math.Copysign(math.Pow(math.Abs(v)/n, p-1), v)
    pair += v * g[i] / m
}
return g, pair
```

Giá trị ghép cặp bằng $N$ sai khác sai số làm tròn, điều này kiểm tra đẳng thức $\int f u_f = \lVert f \rVert_p$. Với các giá trị của $1 - 2t$ tại trung điểm của $1000$ khoảng và $p = 3$, chương trình cho $N \approx 0.62996$, gần với $4^{-1/3}$.

::: check chk:refl-examples
1. Tìm hàm chuẩn hóa của $\mathbf{1}_{[0, 1/2]}$ trong $L^p[0, 1]$, với $1 < p < \infty$.
2. Cho $g(t) = t^2$ trên $[0, 1]$. Tìm chuẩn của $\varphi_g$ trên $L^4[0, 1]$, và vectơ đơn vị tại đó chuẩn này đạt được.
3. Trong @ex:refl-infinite-atom, $L^p(\mu)$ là gì với $1 < p < \infty$? Điều này có mâu thuẫn với @prop:refl-holder-norm không?
:::
