---
title: "Bài toán Riemann và thời gian dài"
source: content/N9-partial-differential-equations/10-conservation-laws/07-pcs-riemann.md
source_hash: "b07bcfa9"
translator: agent
reviewed_by: ""
---

Bài toán @eq:pcs-law với dữ kiện
$$ g(x) = u_- \ \text{ khi } x < 0 , \qquad g(x) = u_+ \ \text{ khi } x > 0 $$ {#eq:pcs-riemann-data}
với hai số $u_-$ và $u_+$ là **bài toán Riemann**. Dữ kiện trông giống nhau ở mọi tỉ lệ, nên nghiệm chỉ phụ thuộc vào $\frac xt$. Đó là viên gạch để xây dựng các nghiệm dài hơn và phương pháp số trong @sec:pcs-godunov.

::: theorem thm:pcs-riemann (Bài toán Riemann) {lean="none: needs the entropy solution theory with jumps and fans, which Mathlib does not have"}
Cho $f \in C^1(\mathbb{R})$ lồi ngặt. Nghiệm entropy với dữ kiện @eq:pcs-riemann-data là

1. hằng số, nếu $u_- = u_+$;
2. sóng xung kích $u = u_-$ khi $x < st$ và $u = u_+$ khi $x > st$ với tốc độ $s = \frac{f(u_+) - f(u_-)}{u_+ - u_-}$, nếu $u_- > u_+$;
3. quạt của @prop:pcs-fan, nếu $u_- < u_+$.

Nếu $f$ lõm ngặt thì sóng xung kích ứng với $u_- < u_+$ và quạt ứng với $u_- > u_+$.
:::

::: proof
Theo @cor:pcs-unique, có nhiều nhất một nghiệm entropy. Vậy ta chỉ cần kiểm tra rằng các hàm này là nghiệm entropy. Trong mỗi trường hợp, $u = g$ khi $|x| \ge Ct$ với một hằng số $C$, nên tích phân của $|u(x, t) - g(x)|$ không vượt quá $2C|u_+ - u_-|t$, và dữ kiện được nhận. Phần 1 là hiển nhiên.

Phần 2. Với $u_- > u_+$, điều kiện dây cung @eq:pcs-chord đúng, vì đồ thị của một hàm lồi nằm dưới các dây cung của nó. @prop:pcs-entropy-jump với $\sigma(t) = st$ và $D = \mathbb{R} \times (0, \infty)$ cho @eq:pcs-entropy.

Phần 3. Cho $u = \varphi(\frac xt)$ là quạt, và cho $k$ là một số. Khi đó $\max(\varphi, k)$ là hàm của @prop:pcs-fan ứng với các giá trị $\max(u_-, k)$ và $\max(u_+, k)$, hoặc là một hằng số. Điều tương tự đúng với $\min(\varphi, k)$. Vậy cả $\max(u, k)$ lẫn $\min(u, k)$ đều thỏa mãn phương trình tích phân với $t > 0$. Theo @eq:pcs-max-min, hiệu của hai phương trình là @eq:pcs-entropy, với dấu bằng.

Nếu $f$ lõm ngặt, đặt $v(x, t) = -u(x, t)$ và $F(v) = -f(-v)$. Khi đó $F$ lồi ngặt, và $u$ là một nghiệm entropy với $f$ khi và chỉ khi $v$ là một nghiệm entropy với $F$. Thật vậy, bất đẳng thức cho $u$ và $k$ chính là bất đẳng thức cho $v$ và $-k$. Thứ tự của hai giá trị bị đảo ngược.
:::

## Các sóng xung kích gặp nhau

Từ các bài toán Riemann, ta có thể tự tay xây dựng các nghiệm dài hơn. Ở nơi hai sóng gặp nhau, ta bắt đầu lại.

::: example ex:pcs-merge (Hai sóng xung kích nhập lại)
Với phương trình Burgers, cho $g = 2$ khi $x < 0$, $g = 1$ khi $0 < x < 1$ và $g = 0$ khi $x > 1$. Sóng xung kích thứ nhất có tốc độ $\frac{2 + 1}{2} = \frac32$ và sóng thứ hai có tốc độ $\frac{1 + 0}{2} = \frac12$. Chúng gặp nhau khi $\frac32 t = 1 + \frac12 t$, tại $t = 1$ và $x = \frac32$. Từ đó trở đi, dữ kiện là dữ kiện của một bài toán Riemann với $2$ ở bên trái và $0$ ở bên phải. Vậy có một sóng xung kích $x = \frac32 + (t - 1) = t + \frac12$ với tốc độ $1$ (@fig:pcs-merge). Mọi bước nhảy đều đi xuống, nên @prop:pcs-entropy-jump áp dụng được ở xa điểm $(\frac32, 1)$, và một điểm đơn lẻ không gây hại gì (@sec:pcs-integral).

Dữ kiện $2$ khi $x < \frac12$ và $0$ khi $x > \frac12$ cho cùng một nghiệm từ thời điểm $1$ trở đi. Trạng thái ở giữa đã biến mất không để lại dấu vết.
:::

::: figure fig:pcs-merge {fig=n9-pcs-merge width=0.7}
Nghiệm của @ex:pcs-merge trong mặt phẳng $(x, t)$, với các giá trị của nó trong ba miền và các đường đặc trưng mảnh. Các sóng xung kích (nét đậm) nhập lại tại $(\frac32, 1)$.
:::

::: example ex:pcs-box (Một sóng xung kích gặp một quạt)
Với phương trình Burgers, cho $g = 1$ trên $[0, 1]$ và $g = 0$ ở những nơi khác. Tại $x = 0$, dữ kiện đi lên, và một quạt $u = \frac xt$ bắt đầu giữa $x = 0$ và $x = t$. Tại $x = 1$, dữ kiện đi xuống, và một sóng xung kích bắt đầu với tốc độ $\frac12$. Mép trước $x = t$ của quạt gặp sóng xung kích $x = 1 + \frac t2$ tại $t = 2$ và $x = 2$.

Sau thời điểm này, giá trị ở bên trái sóng xung kích là $\frac{\sigma}{t}$ và giá trị ở bên phải là $0$. Vậy sóng xung kích đi theo
$$ \sigma'(t) = \frac{\sigma(t)}{2t} , \qquad \sigma(2) = 2 , \qquad \text{suy ra } \sigma(t) = \sqrt{2t} . $$ {#eq:pcs-box-shock}
Nghiệm là $\frac xt$ khi $0 < x < \sqrt{2t}$ và bằng $0$ ở những nơi khác (@fig:pcs-box). Tổng lượng không đổi: $\int_0^{\sqrt{2t}} \frac xt \, dx = 1$. Giá trị lớn nhất là $\sqrt{2/t}$.
:::

::: figure fig:pcs-box {fig=n9-pcs-box width=0.75}
Nghiệm với dữ kiện $1$ trên $[0, 1]$. Quạt được tô bóng. Sóng xung kích (nét đậm) bắt đầu tại $x = 1$ với tốc độ $\frac12$, gặp mép của quạt tại $(2, 2)$, và sau đó đi theo $x = \sqrt{2t}$.
:::

::: example ex:pcs-sine-shock (Sóng sin sau khi bị vỡ)
Cho $u_t + uu_x = 0$ với $g(x) = \sin x$. Theo @ex:pfo-breaking-sine, nghiệm trơn cho tới $t = 1$, và nó bị vỡ tại $x = \pi$. Cho $t > 1$. Theo tính đối xứng $u(2\pi - x, t) = -u(x, t)$, ta tìm một sóng xung kích đứng yên tại $x = \pi$, với giá trị $w$ ở bên trái và $-w$ ở bên phải. Tốc độ của nó là $\frac{w - w}{2} = 0$, đúng như mong đợi.

Đường đặc trưng xuất phát từ $\xi = \pi - z$ mang giá trị $\sin z$, và nó tới $x = \pi$ tại thời điểm $t$ nếu
$$ z = t \sin z . $$ {#eq:pcs-sine-shock}
Với $t > 1$, phương trình này có đúng một nghiệm $z \in (0, \pi)$, vì $\frac{z}{\sin z}$ tăng từ $1$ tới $\infty$. Ánh xạ $\xi \mapsto \xi + t\sin \xi$ là một song ánh từ $|\xi| \le \pi - z$ lên $|x| \le \pi$: đạo hàm $1 + t\cos \xi$ của nó ít nhất bằng $1 - t\cos z = 1 - z\cot z > 0$. Vậy $u$ trơn giữa các sóng xung kích, và nó tuần hoàn với chu kỳ $2\pi$. Bước nhảy đi xuống, và độ cao của nó là $2w = 2\sin z = \frac{2z}{t}$. Với $t = \frac\pi2$, ta được $z = \frac\pi2$ và độ cao lớn nhất $2$. Với $t = 2$, ta được $z = 1.8955$ và $w = 0.9477$. Với $t$ lớn, $z$ gần $\pi$ và độ cao giảm như $\frac{2\pi}{t}$.
:::

## Thời gian dài

Trong @ex:pcs-box, độ cao giảm như $\frac{1}{\sqrt t}$. Đây là một sự kiện tổng quát.

::: proposition prop:pcs-decay (Sự suy giảm) {lean="none: needs the Lax-Oleinik formula, which Mathlib does not have"}
Cho $f \in C^2(\mathbb{R})$ với $f'' \ge \theta > 0$, cho $g$ bị chặn và khả tích, và cho $u$ là nghiệm @eq:pcs-lax-oleinik. Khi đó với mọi $t > 0$ và $x \notin N_t$
$$ |u(x, t)| \le \Big( \frac{2}{\theta t} \int_{-\infty}^\infty |g(y)| \, dy \Big)^{1/2} . $$ {#eq:pcs-decay}
:::

Ý tưởng của chứng minh: nếu $u(x, t) = w > 0$ thì theo @eq:pcs-one-sided, $u$ không thể nhỏ ngay bên trái $x$. Các giá trị ở đó tạo thành ít nhất một tam giác với chiều cao $w$ và đáy $\theta tw$. Diện tích $\frac12 \theta tw^2$ của nó không vượt quá $\int |u(y, t)| \, dy \le \int |g| \, dy$. @exr:pcs-decay-proof yêu cầu các chi tiết. Với dữ kiện $1$ trên $[0, 1]$, chặn này là $\sqrt{2/t}$, nên hằng số là tốt nhất.

Với dữ kiện có giá compact, sau một thời gian dài, nghiệm của phương trình Burgers gần bằng $\frac xt$ giữa hai sóng xung kích, và bằng $0$ ở bên ngoài. Đồ thị trông giống chữ N, và hàm này được gọi là một [sóng N]{.idx}. @fig:pcs-n-wave cho một ví dụ, và trong @exr:pcs-lax1957 bạn sẽ chứng minh điều đó. Chỉ có hai con số của dữ kiện còn tồn tại.

::: figure fig:pcs-n-wave {fig=n9-pcs-n-wave width=0.9}
Nghiệm của $u_t + uu_x = 0$ với $g = -1$ trên $(-1, 0)$, $g = 2$ trên $(0, 1)$ và $g = 0$ ở những nơi khác, tại các thời điểm $t = 0$, $2$ và $8$. Từ $t = 2$ trở đi, $u = \frac xt$ khi $-\sqrt{2t} < x < 2\sqrt t$ và $u = 0$ ở bên ngoài. Diện tích của hai tam giác vẫn là $1$ và $2$.
:::

::: check chk:pcs-riemann
1. Giải bài toán Riemann cho $f(u) = u^4$ với $u_- = 1$, $u_+ = 0$, và với $u_- = 0$, $u_+ = 1$.
2. Tại thời điểm nào thì giá trị lớn nhất của nghiệm trong @ex:pcs-box bằng $\frac12$?
3. Với dữ kiện $g = 1$ trên $[0, 1]$, điều gì còn lại của dữ kiện tại thời điểm $t = 8$: các giá trị đến từ những điểm $y$ nào?
:::
