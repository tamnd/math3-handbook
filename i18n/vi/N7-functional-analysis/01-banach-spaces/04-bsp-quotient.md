---
title: Không gian thương và phần bù
source: content/N7-functional-analysis/01-banach-spaces/04-bsp-quotient.md
source_hash: "d5a0b913"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng với chuẩn $\lVert (a, b) \rVert_\infty = \max(|a|, |b|)$, cho $M$ là đường thẳng đi qua $(1, 1)$. Các lớp của [[quotient-space|không gian thương]] $\mathbb{R}^2 / M$ là các đường thẳng $a - b = c$ song song với $M$. Một đường thẳng như vậy dài bao nhiêu? Một câu trả lời tự nhiên là khoảng cách của nó tới $M$. Khoảng cách từ $(a, b)$ tới điểm $(t, t)$ là $\max(|a - t|, |b - t|)$, và nó nhỏ nhất khi $t = (a + b)/2$, khi đó nó bằng $|a - b|/2$. Vậy đường thẳng $a - b = c$ nhận độ dài $|c|/2$. @fig:bsp-quotient cho thấy các đường thẳng này. Lớp của $(2, 0)$ là đường thẳng $a - b = 2$, với độ dài $1$. Điểm của đường thẳng này gần $0$ nhất, tức là có chuẩn nhỏ nhất, là $(2, 0) - (1, 1) = (1, -1)$, một đỉnh của hình cầu đơn vị.

::: figure fig:bsp-quotient {fig=n7-bsp-quotient width=0.5}
Đường thẳng $M$ đi qua $(1, 1)$ và hình vuông đơn vị của chuẩn max. Các đường thẳng $a - b = c$ với $c = \pm 1, \pm 2$ là các lớp của $\mathbb{R}^2/M$, được ghi chuẩn thương của chúng là $\frac12$ và $1$. Lớp của $(2, 0)$ chạm hình vuông đơn vị tại đỉnh $(1, -1)$, nên chuẩn của nó là $1$.
:::

## Chuẩn thương

::: definition def:bsp-quotient-norm (Chuẩn thương)
Cho $M$ là một không gian con đóng của một không gian định chuẩn $X$, và cho $[x] = x + M$ là lớp của $x$ trong không gian thương $X/M$ (@def:quo-quotient-space). **Chuẩn thương** của $[x]$ là
$$ \lVert [x] \rVert = \inf_{m \in M} \lVert x - m \rVert , $$
tức là khoảng cách từ $x$ tới $M$. Ánh xạ thương là $\pi \colon X \to X/M$, $\pi x = [x]$.
:::

::: lean def:bsp-quotient-norm
:::

Cận dưới đúng không phụ thuộc vào cách chọn $x$ trong lớp của nó, vì $x + M = x' + M$ cho cùng một tập các hiệu. Nó là một chuẩn. Với $\lambda \ne 0$, $\lVert \lambda x - m \rVert = |\lambda| \, \lVert x - m/\lambda \rVert$, và $m/\lambda$ chạy khắp $M$ cùng với $m$. Với bất đẳng thức tam giác, $\lVert x + y - (m + m') \rVert \le \lVert x - m \rVert + \lVert y - m' \rVert$; lấy cận dưới đúng theo $m$ rồi theo $m'$. Nếu $\lVert [x] \rVert = 0$, thì $x$ là giới hạn của các điểm của $M$, nên $x \in M$ vì $M$ đóng, và $[x] = 0$. Đây là bước cần $M$ đóng. Lấy $m = 0$ cho $\lVert \pi x \rVert \le \lVert x \rVert$, nên $\pi$ bị chặn với $\lVert \pi \rVert \le 1$.

::: theorem thm:bsp-quotient-banach (Thương của không gian Banach)
Cho $X$ là một không gian Banach và $M$ là một không gian con đóng. Khi đó $X/M$ với chuẩn thương là một không gian Banach.
:::

::: lean thm:bsp-quotient-banach
:::

Chứng minh dùng tiêu chuẩn của @thm:nsp-absolute-series. Giả sử $\sum \lVert \xi_k \rVert$ hội tụ trong $X/M$. Theo định nghĩa của cận dưới đúng, mỗi lớp $\xi_k$ có một phần tử $x_k$ với $\lVert x_k \rVert < \lVert \xi_k \rVert + 2^{-k}$. Khi đó $\sum x_k$ hội tụ tuyệt đối trong $X$, nên nó có một tổng $x$. Vì $\pi$ tuyến tính và bị chặn, $\sum \xi_k = \pi x$. @exr:bsp-quotient-proof yêu cầu bạn viết chi tiết.

::: example ex:bsp-quotient-c01 (Các hàm theo môđulô các hàm triệt tiêu tại $0$)
Trong $X = C[0, 1]$ cho $M = \{ f : f(0) = 0 \}$. Nó đóng, vì $|f(0)| \le \lVert f \rVert_\infty$. Với $g \in M$, $\lVert f - g \rVert_\infty \ge |f(0) - g(0)| = |f(0)|$, và $g = f - f(0)$ cho dấu bằng. Vậy $\lVert [f] \rVert = |f(0)|$, và ánh xạ $[f] \mapsto f(0)$ là một song ánh tuyến tính từ $X/M$ lên $\mathbb{R}$ bảo toàn chuẩn.
:::

Với một đường thẳng $M$ đi qua $0$ và một vectơ $v$ trong $\mathbb{R}^n$, chuẩn thương của $[x]$ là giá trị nhỏ nhất của hàm lồi $t \mapsto \lVert x - t v \rVert_p$. Nếu $|t| \, \lVert v \rVert > 2 \lVert x \rVert$, thì $\lVert x - t v \rVert > \lVert x \rVert$, giá trị tại $t = 0$. Vậy giá trị nhỏ nhất nằm trong $[-T, T]$ với $T = 2 \lVert x \rVert / \lVert v \rVert$, và phép tìm kiếm lát cắt vàng tìm ra nó.

::: algorithm alg:bsp-quotient (Chuẩn thương theo môđulô một đường thẳng)
1. cho $x$, $v \ne 0$ trong $\mathbb{R}^n$ và $p$; đặt $g(t) = \lVert x - t v \rVert_p$
2. đặt $T = 2 \lVert x \rVert_p / \lVert v \rVert_p$, $a = -T$, $b = T$ và $r = (\sqrt5 - 1)/2$
3. khi $b - a$ chưa nhỏ
4. | đặt $c = b - r(b - a)$ và $d = a + r(b - a)$
5. | nếu $g(c) \le g(d)$, đặt $b = d$; ngược lại đặt $a = c$
6. trả về $g((a + b)/2)$
:::

```go file=examples/N7/normspace/normspace.go region=quotient
T := 2 * PNorm(x, p) / PNorm(v, p)
a, b := -T, T
r := (math.Sqrt(5) - 1) / 2
for b-a > 1e-12*(1+T) {
    c, d := b-r*(b-a), a+r*(b-a)
    if g(c) <= g(d) {
        b = d
    } else {
        a = c
    }
}
return g((a + b) / 2)
```

Với $g$ lồi, nếu $g(c) \le g(d)$ thì một điểm nhỏ nhất nằm trong $[a, d]$, nên mỗi bước giữ lại một điểm như vậy. Các phép thử tìm được $1$, $\sqrt2$ và $2$ cho lớp của $(2, 0)$ theo môđulô đường thẳng đi qua $(1, 1)$, với $p = \infty$, $2$ và $1$.

## Không gian con có bù

Trong đại số tuyến tính, mỗi không gian con $M$ có một phần bù $N$, với $M \cap N = \{0\}$ và $M + N = X$. Trong một không gian Banach ta muốn $N$ cũng đóng.

::: definition def:bsp-complemented (Không gian con có bù)
Một không gian con đóng $M$ của một không gian Banach $X$ là **có bù** nếu có một không gian con đóng $N$ với $M \cap N = \{0\}$ và $M + N = X$.
:::

::: lean def:bsp-complemented
:::

Một ánh xạ tuyến tính bị chặn $P \colon X \to X$ với $P^2 = P$ là một [[projection-operator|phép chiếu]] bị chặn. Nếu ảnh của nó là $M$, thì $M$ có bù. Thật vậy, hạt nhân $N$ của $P$ đóng, $x = Px + (x - Px)$ với $x - Px \in N$, và $x \in M \cap N$ cho $x = Px = 0$. Mục 5.6 chứng minh chiều ngược lại bằng định lý đồ thị đóng.

Ánh xạ $P f = f - f(0)$ là một phép chiếu bị chặn từ $C[0, 1]$ lên không gian con $M$ của @ex:bsp-quotient-c01, với hạt nhân là các hàm hằng. Theo cùng cách đó, $P x = x - (\lim x_n) \mathbf{1}$, với $\mathbf{1} = (1, 1, \ldots)$, chiếu $c$ lên $c_0$. Trong cả hai trường hợp $X/M$ có số chiều $1$, và đây là dạng tổng quát.

::: proposition prop:bsp-finite-codim (Đối chiều hữu hạn)
Cho $M$ là một không gian con đóng của một không gian Banach $X$ với $X/M$ có số chiều hữu hạn $n$. Khi đó $M$ có bù.
:::

::: proof
Lấy một cơ sở $\xi_1, \dots, \xi_n$ của $X/M$ và các điểm $x_k \in X$ với $\pi x_k = \xi_k$. Viết mỗi $\xi \in X/M$ dưới dạng $\xi = \sum_k c_k(\xi) \xi_k$. Các ánh xạ tọa độ $c_k$ tuyến tính trên một không gian hữu hạn chiều, nên chúng bị chặn (@cor:nsp-finite-dim). Vậy $Q x = \sum_k c_k(\pi x) \, x_k$ là một ánh xạ tuyến tính bị chặn với $\pi Q x = \pi x$. Đặt $P = I - Q$. Khi đó $\pi P x = 0$, nên $P x \in M$. Với $m \in M$, $\pi m = 0$ cho $Q m = 0$ và $P m = m$. Vậy $P$ là một phép chiếu bị chặn với ảnh $M$.
:::

::: lean prop:bsp-finite-codim
:::

::: example ex:bsp-codim-two (Các hàm triệt tiêu tại cả hai đầu)
Trong $X = C[0, 1]$ cho $M = \{ f : f(0) = f(1) = 0 \}$. Ánh xạ $f \mapsto (f(0), f(1))$ tuyến tính từ $X$ lên $\mathbb{R}^2$ với hạt nhân $M$, nên $X/M$ có số chiều $2$. Chứng minh trên, với $x_1(t) = 1 - t$ và $x_2(t) = t$, cho $Q f(t) = f(0) (1 - t) + f(1) t$, đường thẳng đi qua các điểm mút của đồ thị của $f$, và phép chiếu $P f = f - Q f$ lên $M$. Mỗi giá trị $Q f(t)$ nằm giữa $f(0)$ và $f(1)$, nên
$$ \lVert Q f \rVert_\infty = \max(|f(0)|, |f(1)|) \le \lVert f \rVert_\infty , \qquad \lVert P \rVert \le 2 . $$
Với $q(x) = 1 - 8x(1 - x)$ của @ex:bsp-quadratics, $Q q = 1$ và $P q(\frac12) = -2$, trong khi $\lVert q \rVert_\infty = 1$. Vậy $\lVert P \rVert = 2$. Mỗi $g \in M$ có $\lVert f - g \rVert_\infty \ge |f(0)|$ và $\lVert f - g \rVert_\infty \ge |f(1)|$, và $g = P f$ cho $f - g = Q f$. Vậy chuẩn thương là $\lVert [f] \rVert = \max(|f(0)|, |f(1)|)$.
:::

Chương 4 chứng minh rằng một không gian con hữu hạn chiều cũng có bù. Không phải mọi không gian con đóng đều có bù: Mục 5.6 phát biểu định lý Phillips rằng $c_0$ không có bù trong $\ell^\infty$.

::: check chk:bsp-quotient
1. Trong mặt phẳng với $\lVert \cdot \rVert_1$, tìm chuẩn của lớp của $(2, 0)$ theo môđulô đường thẳng đi qua $(1, 1)$.
2. Chứng minh rằng $P x = x - (\lim x_n) \mathbf{1}$ có $\lVert P \rVert = 2$ trên $c$.
3. Vì sao $M$ phải đóng trong @def:bsp-quotient-norm?
:::
