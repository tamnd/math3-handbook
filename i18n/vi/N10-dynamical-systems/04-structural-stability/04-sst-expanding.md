---
title: Các ánh xạ giãn của đường tròn
source: content/N10-dynamical-systems/04-structural-stability/04-sst-expanding.md
source_hash: "1c69518d"
translator: agent
reviewed_by: ""
---

Ánh xạ nhân đôi $E_2(x) = 2x \bmod 1$ của Chương 1 kéo giãn mọi cung của đường tròn theo hệ số $2$. Các điểm tuần hoàn của nó trù mật, và các quỹ đạo của nó được mô tả bằng các chữ số nhị phân (@eq:orb-doubling-binary). Một thay đổi nhỏ của $E_2$ vẫn là một ánh xạ kéo giãn mọi cung. Mục này chỉ ra rằng một ánh xạ như vậy liên hợp với $E_2$, bằng một ánh xạ co trong không gian các hàm tuần hoàn, và tính phép liên hợp từ các chữ số nhị phân.

## Các ánh xạ giãn

Viết $E_d(x) = dx \bmod 1$ với một số nguyên $d$ thỏa $|d| \ge 2$. Với một ánh xạ $C^1$ $f$ của đường tròn có một phép nâng $F$, đạo hàm $f'(x) = F'(\tilde x)$ không phụ thuộc vào phép nâng $\tilde x$ của $x$ hay vào việc chọn $F$.

::: definition def:sst-expanding (Ánh xạ giãn)
Một ánh xạ $C^1$ $f$ của đường tròn là một **ánh xạ giãn** nếu $|f'(x)| > 1$ với mọi $x$.
:::

Đường tròn là compact, nên một ánh xạ giãn có $|f'| \ge \mu$ với một $\mu > 1$ nào đó. Đạo hàm không có không điểm, nên nó có một dấu. Nếu $F' \ge \mu$ thì $d = F(x + 1) - F(x) \ge \mu > 1$, nên bậc của $f$ ít nhất là $2$; nếu $F' \le -\mu$ thì bậc nhiều nhất là $-2$. Ánh xạ $E_d$ là giãn với $f' = d$. Phép nâng $F(x) = 2x + 0.12 \sin 2\pi x$ của @fig:orb-lift có $F' \ge 2 - 0.24\pi > 1.24$, nên nó là giãn với bậc $2$.

Một ánh xạ giãn không phải là đơn ánh: mỗi điểm có $|d|$ nghịch ảnh. Mọi $x$ có một quỹ đạo kéo giãn các khoảng cách. Nếu $x$ và $y$ gần nhau và $f^n$ ánh xạ cung ngắn giữa chúng lên một cung ngắn với $n = 0, \ldots, k$, thì cung giữa $f^k(x)$ và $f^k(y)$ có độ dài ít nhất bằng $\mu^k$ lần cung đầu tiên. Vậy các điểm gần nhau tách xa nhau nhanh theo hàm mũ, cho đến khi khoảng cách của chúng có bậc độ lớn $1$.

## Phép liên hợp

::: theorem thm:sst-expanding (Các ánh xạ giãn liên hợp với $E_d$)
Cho $f$ là một ánh xạ giãn của đường tròn có bậc $d \ge 2$, với $f' > 1$. Khi đó $f$ liên hợp với $E_d$: có một phép đồng phôi $h$ của đường tròn với $h \circ f = E_d \circ h$. Phép nâng của nó là $H = I + u$ với $u$ liên tục và tuần hoàn, và
$$ H(x) = \lim_{n \to \infty} \frac{F^n(x)}{d^n} . $$ {#eq:sst-expanding-limit}
Nói riêng, mọi ánh xạ giãn với $f' > 1$ đều ổn định cấu trúc, và @exr:sst-expanding-reversing cho kết quả tương tự với $f' < -1$.
:::

::: proof
Cho $F$ là một phép nâng của $f$, nên $F(x + 1) = F(x) + d$ và $F' \ge \mu > 1$. Ta tìm $H = I + u$ với $u$ tuần hoàn và
$$ H(F(x)) = d \, H(x) . $$ {#eq:sst-expanding-equation}
Một $H$ như vậy thỏa $H(x + 1) = H(x) + 1$, nên nó cảm sinh một ánh xạ $h$ của đường tròn với $h \circ f = E_d \circ h$. Viết ra, @eq:sst-expanding-equation nói rằng $F(x) + u(F(x)) = dx + d\,u(x)$, tức là $u = S(u)$ với
$$ S(u)(x) = \frac{F(x) - dx + u(F(x))}{d} . $$
Cho $P$ là không gian Banach các hàm liên tục có chu kỳ $1$ với chuẩn sup. Nếu $u \in P$ thì $S(u) \in P$, vì $F(x) - dx$ có chu kỳ $1$ và $u(F(x + 1)) = u(F(x) + d) = u(F(x))$. Với $u, v \in P$, $\lVert S(u) - S(v) \rVert_\infty \le \lVert u - v \rVert_\infty / d$. Vậy $S$ là một ánh xạ co, và theo @thm:cmap-banach nó có đúng một điểm bất động $u \in P$.

Các lần lặp $u_n = S^n(0)$ hội tụ tới $u$. Đặt $H_n = I + u_n$. Khi đó $H_0 = I$ và
$$ H_{n+1}(x) = x + \frac{F(x) - dx + u_n(F(x))}{d} = \frac{H_n(F(x))}{d} , $$
nên $H_n = F^n / d^n$, điều này chứng minh @eq:sst-expanding-limit. Mỗi $H_n$ đều tăng, nên giới hạn $H$ là không giảm.

Giả sử $H(x) = H(y)$ với một cặp $x < y$ nào đó. Khi đó $H$ là hằng trên $[x, y]$. Theo @eq:sst-expanding-equation, $H(F^n(z)) = d^n H(z)$ với mọi $z$, nên $H$ là hằng trên khoảng $[F^n(x), F^n(y)]$, có độ dài ít nhất $\mu^n (y - x)$. Với $n$ lớn, độ dài vượt quá $1$, và khi đó $H(z + 1) = H(z) + 1$ dẫn tới mâu thuẫn. Vậy $H$ tăng ngặt. Nó liên tục với $H(z + 1) = H(z) + 1$, nên nó là một phép đồng phôi của $\mathbb{R}$, và $h$ là một phép đồng phôi của đường tròn.

Với khẳng định cuối, cho $\mu > 1$ là giá trị nhỏ nhất của $f'$ và cho $g$ là một ánh xạ $C^1$ với $d_1(f, g) < \mu - 1$. Khi đó $g' > 1$, và $g$ có cùng bậc với $f$ vì $d_1(f, g)$ hữu hạn. Theo phần đầu, cả $f$ và $g$ đều liên hợp với $E_d$, nên chúng liên hợp với nhau.
:::

Với một ánh xạ có $f' < -1$, và do đó có bậc $d \le -2$, cùng chứng minh đó dùng được với $H_n = F^n/d^n$, lại là một hàm tăng (@exr:sst-expanding-reversing). Phép liên hợp chỉ là một phép đồng phôi. Tại một điểm bất động $p$ của $f$, một phép liên hợp $C^1$ sẽ cho $f'(p) = d$, nên $h$ không phải là một vi phôi $C^1$ trừ khi mọi điểm tuần hoàn của $f$ có nhân tử của $E_d$.

## Tính phép liên hợp bằng các chữ số nhị phân

Cho $d = 2$ và giả sử $F(0) = 0$; một điểm bất động luôn tồn tại, vì $F(x) - x$ nhận mọi giá trị thực, và một phép quay dời nó về $0$. Khi đó $u(0) = u(0)/2$, nên $H(0) = 0$. Có đúng một $c \in (0, 1)$ với $F(c) = 1$, và $H(c) = H(F(c))/2 = H(1)/2 = \frac12$. Vậy $h$ ánh xạ $[0, c)$ lên $[0, \frac12)$ và $[c, 1)$ lên $[\frac12, 1)$. Chữ số nhị phân đầu tiên của $h(x)$ bằng $1$ đúng khi $x \in [c, 1)$. Vì $h(f(x)) = 2h(x) \bmod 1$ dịch các chữ số nhị phân, chữ số thứ $k$ của $h(x)$ bằng $1$ đúng khi $f^k(x) \in [c, 1)$. Vậy
$$ h(x) = \sum_{k \ge 0} b_k 2^{-k-1} , \qquad b_k = \begin{cases} 1 & f^k(x) \in [c, 1) , \\ 0 & f^k(x) \in [0, c) . \end{cases} $$ {#eq:sst-coding}
Các chữ số $b_k$ ghi lại quỹ đạo đi qua cung nào trong hai cung nghịch ảnh, $[0, c)$ hay $[c, 1)$, ở mỗi bước. Đây là phép mã hóa các điểm bằng các nghịch ảnh của chúng. Các điểm có $n$ chữ số đầu cho trước tạo thành một cung có độ dài không quá $\mu^{-n}$, vì $f^n$ ánh xạ nó lên đường tròn với hệ số kéo giãn ít nhất $\mu^n$.

::: algorithm alg:sst-circle-conjugacy (Phép liên hợp với ánh xạ nhân đôi)
1. đầu vào: một phép nâng tăng $F$ của một ánh xạ giãn bậc $2$ với $F(0) = 0$, một điểm $x \in [0, 1)$, một số chữ số $n$
2. tìm $c$ với $F(c) = 1$ bằng phương pháp chia đôi trên $[0, 1]$
3. đặt $y = x$, $h = 0$, $w = \frac12$; lặp lại $n$ lần: nếu $y \ge c$ thì cộng $w$ vào $h$; thay $y$ bởi $F(y) \bmod 1$ và $w$ bởi $w/2$
4. trả về $h$, cách $h(x)$ không quá $2^{-n}$
:::

```go file=examples/N10/torus/torus.go region=conjugacy
lo, hi := 0.0, 1.0
for k := 0; k < 100; k++ {
    m := (lo + hi) / 2
    if F(m) < 1 {
        lo = m
    } else {
        hi = m
    }
}
c := (lo + hi) / 2
y, h, w := x-math.Floor(x), 0.0, 0.5
for k := 0; k < n; k++ {
    if y >= c {
        h += w
    }
    y = F(y)
    y -= math.Floor(y)
    w /= 2
}
```

Với $F(x) = 2x + 0.12 \sin 2\pi x$ ta có $F(\frac12) = 1$, nên $c = \frac12$. @fig:sst-expanding cho thấy phép liên hợp tính bằng @alg:sst-circle-conjugacy, trùng với giới hạn @eq:sst-expanding-limit tới $10^{-12}$. Vì $F(1 - x) = 2 - F(x)$, phép liên hợp thỏa $h(1 - x) = 1 - h(x)$. Nó luôn cách ánh xạ đồng nhất không quá $0.0635$, nhưng hiệu $h(x) - x$ là một hàm gồ ghề: một thay đổi nhỏ của $x$ làm thay đổi các chữ số xa $b_k$, và mỗi thay đổi dời $h$ đi một lũy thừa của $\frac12$.

::: figure fig:sst-expanding {fig=n10-sst-expanding panels=2 width=1.0}
Phép liên hợp $h$ từ ánh xạ giãn có phép nâng $F(x) = 2x + 0.12 \sin 2\pi x$ tới ánh xạ nhân đôi, tính bằng @alg:sst-circle-conjugacy với $50$ chữ số. (a) Đồ thị của $h$ (màu nhấn) gần đường chéo (màu xám). (b) Hiệu $h(x) - x$, có độ lớn không quá $0.0635$, phần lớn dương trên $(0, \frac12)$ và âm trên $(\frac12, 1)$, và gồ ghề ở mọi tỉ lệ.
:::

::: check chk:sst-expanding
1. $f(x) = 3x + 0.1 \sin 2\pi x \bmod 1$ có phải là ánh xạ giãn không? Có bậc bao nhiêu?
2. Với $F(x) = 2x + 0.12 \sin 2\pi x$, tính ba chữ số đầu $b_0, b_1, b_2$ của $h(0.3)$.
3. Vì sao phải có $H(0) = 0$ khi $F(0) = 0$, và vì sao $H$ phải ánh xạ điểm bất động $0$ của $f$ tới một điểm bất động của $E_2$?
:::
