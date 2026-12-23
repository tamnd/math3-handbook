---
title: Định lý Banach-Alaoglu
source: content/N7-functional-analysis/07-weak-topologies/05-wtop-alaoglu.md
source_hash: "059fe611"
translator: agent
reviewed_by: ""
---

G1 đã hứa ở Mục 9.4 rằng cuốn sách này sẽ chứng minh định lý tiếp theo, **định lý Banach-Alaoglu**, bằng định lý Tychonoff. Chứng minh đặt hình cầu đơn vị đóng của $X^*$ thành một tập con đóng của một tích các đoạn compact, mỗi đoạn ứng với một vectơ của $X$.

::: theorem thm:wtop-alaoglu (Định lý Banach-Alaoglu)
Cho $X$ là một không gian định chuẩn. Hình cầu đơn vị đóng $\overline{B}_{X^*}$ của đối ngẫu là compact trong tôpô yếu-sao.
:::

::: proof
Với mỗi $x \in X$, đặt $I_x = [-\lVert x \rVert, \lVert x \rVert]$, và đặt
$$ P = \prod_{x \in X} I_x , $$
với tôpô tích (@def:spq-product). Một điểm $p$ của $P$ là một hàm trên $X$ thỏa $|p(x)| \le \lVert x \rVert$ với mỗi $x$. Mỗi $I_x$ đều compact, nên $P$ compact theo @thm:tych-tychonoff.

Bước 1: hình cầu nằm trong $P$. Mỗi $f \in \overline{B}_{X^*}$ có $|f(x)| \le \lVert x \rVert$, nên $f$ là một điểm của $P$. Gọi $\iota$ là ánh xạ bao hàm này từ $\overline{B}_{X^*}$ vào $P$. Tôpô yếu-sao là tôpô đầu của các ánh xạ $f \mapsto f(x)$, và tôpô tích là tôpô đầu của các phép chiếu $p \mapsto p(x)$. Các ánh xạ này trùng nhau trên $\overline{B}_{X^*}$, nên $\iota$ là một phép đồng phôi từ $\overline{B}_{X^*}$, với tôpô yếu-sao, lên ảnh $\iota(\overline{B}_{X^*})$ của nó, với tôpô của một không gian con của $P$.

Bước 2: ảnh là tập đóng. Một điểm $p \in P$ nằm trong ảnh đúng khi $p$ tuyến tính, vì khi đó $|p(x)| \le \lVert x \rVert$ cho $p \in \overline{B}_{X^*}$. Vậy ảnh là giao của các tập
$$ \{ p \in P : p(x + y) = p(x) + p(y) \} , \qquad \{ p \in P : p(t x) = t \, p(x) \} , $$
với mọi $x, y \in X$ và $t \in \mathbb{R}$. Các phép chiếu $p \mapsto p(x)$ liên tục, nên mỗi tập trên là tập mà tại đó hai ánh xạ liên tục vào $\mathbb{R}$ trùng nhau, và nó đóng.

Bước 3: ảnh là compact. Một tập con đóng của một không gian compact là compact (@thm:tcpt-closed-subset), nên $\iota(\overline{B}_{X^*})$ compact. Ảnh đồng phôi $\overline{B}_{X^*}$ của nó là compact.
:::

::: lean thm:wtop-alaoglu
:::

Với vô hướng phức, cùng chứng minh đó vẫn dùng được, với các đĩa $\{ |z| \le \lVert x \rVert \}$ của $\mathbb{C}$ thay cho các đoạn. @fig:wtop-alaoglu cho thấy bước 1 với $X = \mathbb{R}^2$ và ba vectơ.

::: figure fig:wtop-alaoglu {fig=n7-wtop-alaoglu width=0.6}
Hình cầu đối ngẫu của mặt phẳng Euclid, được ánh xạ bởi $f \mapsto (f(e_1), f(e_2), f(e_1 + e_2))$ vào tích $[-1, 1] \times [-1, 1] \times [-\sqrt2, \sqrt2]$ của ba đoạn. Ảnh là một đĩa elip phẳng. Nó nằm trong mặt phẳng $p_3 = p_1 + p_2$, một trong các điều kiện tuyến tính của bước 2.
:::

Định lý có một dạng ngắn: mỗi tập con bị chặn và đóng yếu-sao của $X^*$ đều compact yếu-sao. Một tập như vậy nằm trong một hình cầu $r \overline{B}_{X^*}$, và hình cầu này compact yếu-sao vì nó là ảnh của $\overline{B}_{X^*}$ qua phép đồng phôi yếu-sao $f \mapsto r f$. Một tập con đóng của nó là compact. Vậy các độ đo xác suất Radon trên một không gian Hausdorff compact $K$ tạo thành một tập con compact yếu-sao của $C(K)^*$. Chúng là các $\nu \in \overline{B}_{C(K)^*}$ với $\nu(1) = 1$ và $\nu(u) \ge 0$ với mỗi $u \ge 0$, và các điều kiện này xác định một tập đóng yếu-sao.

## Không gian khả li và dãy

Tính compact cho một lưới con hội tụ của mỗi lưới, theo @thm:fil-compact-nets. Nó không phải lúc nào cũng cho một dãy con hội tụ. Trên $\ell^\infty$, đặt $e_n^*(x) = x_n$, một phiếm hàm có chuẩn $1$. Với mọi dãy con $(e_{n_k}^*)$, dãy $x$ với $x_{n_k} = (-1)^k$ và các số hạng khác bằng $0$ cho $e_{n_k}^*(x) = (-1)^k$, và dãy số này không hội tụ. Vậy dãy $(e_n^*)$ trong tập compact $\overline{B}_{(\ell^\infty)^*}$ không có dãy con nào hội tụ yếu-sao. Một tập trù mật đếm được loại bỏ vấn đề này.

::: proposition prop:wtop-sequential (Không gian khả li)
Cho $X$ là một không gian định chuẩn khả li, và cho $(x_k)$ là một dãy trù mật trong $\overline{B}_X$.

1. Hàm $d(f, g) = \sum_k 2^{-k} |f(x_k) - g(x_k)|$ là một mêtric trên $\overline{B}_{X^*}$, và tôpô của nó là tôpô yếu-sao.
2. Mỗi dãy bị chặn trong $X^*$ có một dãy con hội tụ yếu-sao.
:::

::: lean prop:wtop-sequential
:::

@exr:wtop-sequential yêu cầu bạn viết chứng minh. Phần 2 cũng có thể được chứng minh trực tiếp bằng một lập luận đường chéo. Cho $(f_n)$ bị chặn. Các số $f_n(x_1)$ bị chặn, nên một dãy con hội tụ tại $x_1$. Một dãy con của dãy con đó hội tụ tại $x_2$, và cứ thế tiếp tục. Dãy đường chéo hội tụ tại mỗi $x_k$, và một cận cho các chuẩn cho sự hội tụ tại mỗi $x \in X$.

Không gian $\ell^\infty$ không khả li (@prop:bsp-ellinfty-nonseparable), nên ví dụ trên không mâu thuẫn với mệnh đề.

## Độ đo bất biến

Cho $K$ là một không gian mêtric compact, và cho $\tau \colon K \to K$ liên tục. Một độ đo xác suất Radon $\mu$ trên $K$ là bất biến đối với $\tau$ nếu $\int u \circ \tau \, d\mu = \int u \, d\mu$ với mỗi $u \in C(K)$. Với một phép quay đường tròn, độ đo Lebesgue là bất biến. Với mỗi ánh xạ liên tục, mệnh đề tiếp theo tìm một độ đo bất biến dưới dạng một giới hạn yếu-sao.

::: proposition prop:wtop-invariant-measure (Độ đo bất biến)
Cho $K$ là một không gian mêtric compact, và cho $\tau \colon K \to K$ liên tục. Có một độ đo xác suất Radon trên $K$ bất biến đối với $\tau$.
:::

::: proof
Lấy $x_0 \in K$, và đặt $\mu_n = \frac1n \sum_{j=0}^{n-1} \delta_{\tau^j x_0}$, các độ đo thực nghiệm của quỹ đạo. Mỗi $\mu_n$ là một phiếm hàm dương với $\mu_n(1) = 1$, nên nó nằm trong $\overline{B}_{C(K)^*}$. Không gian $C(K)$ khả li theo @cor:sw-separable. Theo @prop:wtop-sequential, một dãy con $\mu_{n_k}$ dần yếu-sao tới một $\mu \in C(K)^*$ nào đó. Nếu $u \ge 0$, thì $\mu(u) = \lim_k \mu_{n_k}(u) \ge 0$, và $\mu(1) = 1$. Vậy $\mu$ là một phiếm hàm dương, và nó là một độ đo xác suất Radon theo @thm:rmk-dual. Với $u \in C(K)$, tổng thu gọn lại:
$$ \Big| \int u \circ \tau \, d\mu_n - \int u \, d\mu_n \Big| = \frac1n \big| u(\tau^n x_0) - u(x_0) \big| \le \frac{2 \lVert u \rVert_\infty}{n} . $$
Dọc theo dãy con, vế trái dần tới $\big| \int u \circ \tau \, d\mu - \int u \, d\mu \big|$, và vế phải dần tới $0$.
:::

::: lean prop:wtop-invariant-measure
:::

Với phép quay $\tau x = x + \theta$ theo môđulô $1$ trên $[0, 1)$, với hai đầu được dán lại thành một đường tròn, ta tính được các độ đo thực nghiệm. Thuật toán tiếp theo ghép cặp chúng với các hàm $\cos(2 \pi k x)$.

::: algorithm alg:wtop-empirical (Các độ đo thực nghiệm của một phép quay)
1. cho $\theta$, một điểm xuất phát $x_0$, số điểm $n$ và tần số lớn nhất $m$
2. với $j = 0, \dots, n - 1$, đặt $x_{j+1} = x_j + \theta$ trừ đi phần nguyên của nó
3. với $k = 1, \dots, m$, trả về $c_k = \frac1n \sum_{j=0}^{n-1} \cos(2 \pi k x_j)$, tích phân của $\cos(2 \pi k x)$ theo $\mu_n$
:::

```go file=examples/N7/weak/weak.go region=empirical
c := make([]float64, m)
x := x0
for j := 0; j < n; j++ {
    for k := 1; k <= m; k++ {
        c[k-1] += math.Cos(2 * math.Pi * float64(k) * x)
    }
    x += theta
    x -= math.Floor(x)
}
for k := range c {
    c[k] /= float64(n)
}
```

Với $x_0 = 0$, tổng là phần thực của một tổng cấp số nhân với công bội $e^{2 \pi i k \theta}$. Vậy
$$ |c_k| \le \frac{1}{n \, |\sin(\pi k \theta)|} $$ {#eq:wtop-geometric}
nếu $k \theta$ không là số nguyên. Với $\theta$ vô tỉ, mỗi $c_k$ dần tới $0 = \int_0^1 \cos(2 \pi k x) \, dx$. @exr:wtop-empirical-compute dùng điều này để xác định giới hạn yếu-sao.

::: check chk:wtop-alaoglu
1. Cho $X = \mathbb{R}$. Mô tả $\overline{B}_{X^*}$ và tập $P$ trong chứng minh của @thm:wtop-alaoglu khi chỉ dùng các vectơ $x = 1$ và $x = 2$.
2. Hình cầu đơn vị đóng của $\ell^1 = c_0^*$ có compact trong tôpô yếu-sao không? Nó có compact theo chuẩn không?
3. Cho $\tau x = x^2$ trên $K = [0, 1]$. Tìm hai độ đo xác suất bất biến khác nhau.
:::
