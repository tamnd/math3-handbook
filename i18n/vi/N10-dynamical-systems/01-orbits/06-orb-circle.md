---
title: Ánh xạ của đường tròn
source: content/N10-dynamical-systems/01-orbits/06-orb-circle.md
source_hash: "9b44f765"
translator: agent
reviewed_by: ""
---

Một ánh xạ của đường tròn là một ánh xạ của một khoảng có hai đầu được dán lại. Làm việc với một ánh xạ của đường thẳng phủ lên nó, tức là phép nâng của nó, sẽ dễ hơn. Phép nâng cho mỗi ánh xạ đường tròn một số nguyên, bậc của nó, và nó làm cho các phép quay của đường tròn dễ nghiên cứu.

## Đường tròn và các phép nâng của nó

Ta viết đường tròn là $\mathbb{S} = \mathbb{R}/\mathbb{Z}$, tập các số thực modulo $1$, với phép chiếu $\pi \colon \mathbb{R} \to \mathbb{S}$ và khoảng cách
$$ d(\pi(x), \pi(y)) = \min_{k \in \mathbb{Z}} |x - y - k| . $$
Vậy đường tròn có độ dài $1$, và $d$ là độ dài của cung ngắn hơn. Ánh xạ $\pi(x) \mapsto (\cos 2\pi x, \sin 2\pi x)$ là một phép đồng phôi lên đường tròn đơn vị $S^1$ của mặt phẳng. Một hàm liên tục trên $\mathbb{S}$ là một hàm liên tục trên $\mathbb{R}$ có chu kỳ $1$.

::: definition def:orb-lift (Phép nâng)
Cho $f \colon \mathbb{S} \to \mathbb{S}$ liên tục. Một **phép nâng của ánh xạ đường tròn** $f$ là một ánh xạ liên tục $F \colon \mathbb{R} \to \mathbb{R}$ với $\pi \circ F = f \circ \pi$.
:::

Vậy $F$ theo dõi các giá trị của $f$ như các số thực, không rút gọn chúng modulo $1$. Phép quay $R_\alpha$ có phép nâng $F(x) = x + \alpha$, và ánh xạ nhân đôi có phép nâng $F(x) = 2x$. Phép nâng của $R_\alpha$ không duy nhất: $x + \alpha + 3$ là một phép nâng khác.

::: proposition prop:orb-lift-exists (Phép nâng tồn tại)
Mọi ánh xạ liên tục $f \colon \mathbb{S} \to \mathbb{S}$ đều có một phép nâng. Hai phép nâng sai khác nhau một hằng số nguyên. Với mọi phép nâng $F$ có một số nguyên $d$ với
$$ F(x + 1) = F(x) + d \qquad (x \in \mathbb{R}) , $$ {#eq:orb-degree}
và $d$ như nhau với mọi phép nâng của $f$.
:::

::: proof
Cho $e(x) = (\cos 2\pi x, \sin 2\pi x)$ và $u(s) = e(\tilde f(s))$ với $s \in [0, 1]$, trong đó $\tilde f(s)$ là một số thực bất kỳ trong lớp $f(\pi(s))$. Khi đó $u \colon [0, 1] \to S^1$ liên tục. Theo @lem:phpl-lift của N4, có một hàm liên tục $\theta \colon [0, 1] \to \mathbb{R}$ với $u(s) = (\cos \theta(s), \sin \theta(s))$. Đặt $F_0(s) = \theta(s)/2\pi$. Khi đó $\pi(F_0(s)) = f(\pi(s))$ với $s \in [0, 1]$. Vì $\pi(0) = \pi(1)$, số $d = F_0(1) - F_0(0)$ là một số nguyên. Định nghĩa $F(x) = F_0(x - j) + jd$ với $j \le x \le j + 1$; hai công thức trùng nhau tại các số nguyên, nên $F$ liên tục, và $\pi \circ F = f \circ \pi$.

Nếu $F$ và $G$ là các phép nâng, thì $\pi(F(x)) = \pi(G(x))$, nên $F(x) - G(x)$ là một số nguyên với mỗi $x$. Một hàm liên tục nhận giá trị nguyên trên $\mathbb{R}$ là hàm hằng. Tương tự, $F(x + 1) - F(x)$ là một hàm liên tục nhận giá trị nguyên, vì $\pi(F(x + 1)) = f(\pi(x + 1)) = f(\pi(x)) = \pi(F(x))$. Vậy nó là một hằng số $d$, và cộng một hằng số vào $F$ không làm thay đổi nó.
:::

::: definition def:orb-degree (Bậc)
Số nguyên $d$ của @eq:orb-degree là **bậc của ánh xạ đường tròn** $f$, ký hiệu $\deg f$.
:::

Bậc đếm số lần $f(x)$ đi vòng quanh đường tròn trong khi $x$ đi một vòng. Các phép quay có bậc $1$, ánh xạ nhân đôi có bậc $2$ và một ánh xạ hằng có bậc $0$. Một phép nâng của $f \circ g$ là $F \circ G$, và $F(G(x + 1)) = F(G(x) + \deg g) = F(G(x)) + \deg f \deg g$, nên
$$ \deg(f \circ g) = \deg f \, \deg g , \qquad \deg f^n = (\deg f)^n . $$
Một phép đồng phôi $f$ có một nghịch đảo $g$ với $\deg f \deg g = \deg \mathrm{id} = 1$, nên bậc của nó là $1$ hoặc $-1$. Phép phản xạ $x \mapsto -x$ có bậc $-1$.

@fig:orb-lift cho thấy một ánh xạ đường tròn bậc $2$ có phép nâng không tuyến tính. Đồ thị của nó trên $[0, 1)$ có hai nhánh, mỗi nhánh chạy một vòng quanh đường tròn. Vì $F'(x) \ge 2 - 0.24\pi > 1$, ánh xạ kéo giãn mọi cung ngắn, như ánh xạ nhân đôi. Chương 4 chỉ ra rằng một ánh xạ giãn bậc $2$ như vậy liên hợp với ánh xạ nhân đôi.

::: figure fig:orb-lift {fig=n10-orb-lift panels=2 width=1.0}
Một ánh xạ đường tròn bậc $2$. (a) Phép nâng $F(x) = 2x + 0.12 \sin 2\pi x$ của nó trên $[0, 2]$, với $F(x + 1) = F(x) + 2$ và $F' > 0$. (b) Ánh xạ $f(x) = F(x) \bmod 1$ trên $[0, 1)$: đồ thị của nó có hai nhánh tăng, bị ngắt tại $x = \frac12$, nơi $F$ đi qua $1$.
:::

Một ánh xạ đường tròn bậc $d \ne 1$ có ít nhất $|d - 1|$ điểm bất động. Một điểm bất động của $f$ là một điểm $x$ với $F(x) - x \in \mathbb{Z}$, và hàm $F(x) - x$ tăng thêm $d - 1$ trên $[0, 1]$, nên nó nhận ít nhất $|d - 1|$ giá trị nguyên trên $[0, 1)$, mỗi giá trị tại một điểm khác nhau. Với ánh xạ nhân đôi, điều này cho một điểm bất động $0$, và với $D^n$, có bậc $2^n$, nó cho cận $2^n - 1$ của @prop:orb-doubling-periodic.

## Phép quay

Một phép quay $R_\alpha$ với $\alpha$ hữu tỉ quay lại điểm xuất phát, còn một phép quay với $\alpha$ vô tỉ thì không bao giờ.

::: theorem thm:orb-irrational-rotation (Phép quay đường tròn)
Cho $R_\alpha$ là phép quay đường tròn một góc $\alpha$.

1. Nếu $\alpha = p/q$ với $q \ge 1$ và $p, q$ nguyên tố cùng nhau, mọi điểm đều tuần hoàn với chu kỳ nguyên tố $q$.
2. Nếu $\alpha$ vô tỉ, không có điểm nào tuần hoàn, và mọi quỹ đạo đều trù mật trong đường tròn.
:::

::: proof
Ta có $R_\alpha^n(x) = x$ khi và chỉ khi $n\alpha$ là một số nguyên. Với $\alpha = p/q$ ở dạng tối giản, điều này đúng khi và chỉ khi $q$ chia hết $n$, điều này chứng minh 1 và khẳng định đầu tiên của 2.

Cho $\alpha$ vô tỉ, cho $x \in \mathbb{S}$ và cho $N \ge 1$. Cắt đường tròn thành $N$ cung $[j/N, (j + 1)/N)$. Trong $N + 1$ điểm $R_\alpha^n(x)$, $0 \le n \le N$, có hai điểm nằm trong cùng một cung, theo nguyên lý chuồng bồ câu. Nếu đó là $R_\alpha^m(x)$ và $R_\alpha^n(x)$ với $m < n$, thì $k = n - m \ge 1$ có $d(R_\alpha^k(x), x) < 1/N$. Vì $R_\alpha^k = R_{k\alpha}$ là một phép quay, nó di chuyển mọi điểm cùng một khoảng cách $\beta = d(R_\alpha^k(x), x)$, luôn theo cùng một hướng. Ta có $\beta > 0$, vì $k\alpha$ không là số nguyên. Các điểm $x, R_\alpha^k(x), R_\alpha^{2k}(x), \ldots$ đi vòng quanh đường tròn theo các bước có độ dài $\beta < 1/N$, nên chúng gặp mọi cung có độ dài $1/N$. Chúng nằm trong quỹ đạo của $x$. Vì $N$ tùy ý, quỹ đạo gặp mọi cung mở, và nó trù mật.
:::

@fig:orb-rotation cho thấy quỹ đạo của $0$ dưới phép quay một góc bằng tỉ số vàng $\alpha = (\sqrt5 - 1)/2$. Các điểm lấp đầy đường tròn một cách đều đặn. Ở mỗi giai đoạn, chúng cắt đường tròn thành các cung có nhiều nhất ba độ dài khác nhau, đó là nội dung của định lý ba khoảng cách. Với $300$ điểm, các độ dài là $0.0019$, $0.0031$ và $0.0050$, và độ dài lớn nhất là tổng của hai độ dài kia. Khoảng trống lớn nhất giữa $N$ điểm đầu tiên nhỏ hơn $2/N$ với $N = 30$, $100$ và $300$. Chương 11 chỉ ra rằng quỹ đạo dành cho mỗi cung một phần thời gian bằng độ dài của cung đó.

::: figure fig:orb-rotation {fig=n10-orb-rotation panels=3 width=1.0}
$30$, $100$ và $300$ điểm đầu tiên của quỹ đạo của $0$ dưới phép quay đường tròn một góc bằng tỉ số vàng $\alpha = (\sqrt5 - 1)/2$, được vẽ như các vạch tại các góc $2\pi n\alpha$. Ở mỗi giai đoạn, các khoảng trống giữa các điểm kề nhau có nhiều nhất ba độ dài, và khoảng trống lớn nhất nhỏ hơn $\frac1{10}$ với $30$ điểm và nhỏ hơn $\frac1{100}$ với $300$ điểm.
:::

Các quỹ đạo của ánh xạ nhân đôi cũng có thể trù mật. Viết các khối nhị phân độ dài $1$, rồi các khối độ dài $2$, và cứ thế, khối này sau khối kia, và cho $x$ là số có các chữ số này: $x = 0.0\,1\,00\,01\,10\,11\,000\ldots$. Mọi khối chữ số đều xuất hiện trong $x$, nên theo @eq:orb-doubling-binary có một lần lặp $D^n(x)$ bắt đầu bằng một khối cho trước bất kỳ. Các lần lặp này đến gần mọi điểm trong phạm vi $2^{-m}$, với mọi $m$. Vậy ánh xạ nhân đôi có một quỹ đạo trù mật và một tập trù mật các điểm tuần hoàn. Chương 10 chỉ ra rằng hai tính chất này, cùng với sự tách xa của các quỹ đạo gần nhau, tạo nên sự hỗn loạn.

::: check chk:orb-circle
1. Tìm một phép nâng của $f(x) = 3x \bmod 1$ và bậc của $f$. $f$ có bao nhiêu điểm bất động?
2. Những điểm nào của đường tròn là tuần hoàn dưới phép quay một góc $\frac{3}{8}$, và với chu kỳ nguyên tố nào?
3. Với $\alpha = \sqrt2$, tìm một $n$ với $d(R_\alpha^n(0), 0) < \frac1{10}$.
:::
