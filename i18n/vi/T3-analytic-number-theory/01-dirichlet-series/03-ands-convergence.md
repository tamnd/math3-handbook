---
title: "Chuỗi Dirichlet hội tụ ở đâu"
source: content/T3-analytic-number-theory/01-dirichlet-series/03-ands-convergence.md
source_hash: "09980bb2"
translator: agent
reviewed_by: ""
---

::: definition def:ands-dirichlet-series (Chuỗi Dirichlet)
Cho $a_1, a_2, \dots$ là các số phức. Chuỗi Dirichlet với các hệ số này là chuỗi $F(s) = \sum_{n = 1}^{\infty} a_n n^{-s}$ với biến phức $s = \sigma + it$. Nó hội tụ tại $s$ nếu các tổng riêng $\sum_{n \le N} a_n n^{-s}$ có giới hạn.
:::

Một chuỗi lũy thừa hội tụ trong một đĩa, và nó hội tụ tuyệt đối tại mỗi điểm bên trong. Với chuỗi Dirichlet, cả hai phần của bức tranh này đều thay đổi. Hãy xét chuỗi đan dấu
$$ \sum_{n = 1}^{\infty} \frac{(-1)^{n + 1}}{n^s} = 1 - \frac{1}{2^s} + \frac{1}{3^s} - \frac{1}{4^s} + \cdots . $$ {#eq:ands-alternating}
Với $s > 0$ thực, các số hạng giảm về 0 với dấu đan nhau, nên chuỗi hội tụ. Với $\sigma \le 0$, các số hạng không tiến tới 0, và chuỗi phân kỳ. Nhưng chuỗi các giá trị tuyệt đối là $\zeta(\sigma)$, và chuỗi này cần $\sigma > 1$. Trong dải $0 < \sigma \le 1$, chuỗi chỉ hội tụ nhờ các dấu. Tại $s = \frac12$, các tổng riêng $S_{1000} = 0.5891$ và $S_{1001} = 0.6207$ nằm ở hai phía của giới hạn $0.6049$. Tại $s = -\frac15$, chúng là $-1.5371$ và $2.4448$. @fig:ands-half-planes cho thấy điều tương tự tại ba điểm phức.

::: figure fig:ands-half-planes {fig=t3-ands-half-planes width=1}
(a) Chuỗi đan dấu hội tụ với $\sigma > 0$ (màu nhạt), và hội tụ tuyệt đối với $\sigma > 1$ (màu đậm). Ba điểm được đánh dấu có $t = 5$. (b) tới (d) Các tổng riêng $S_1, \dots, S_{40}$ của chuỗi trong mặt phẳng phức tại các điểm này, được nối theo thứ tự. Vòng tròn rỗng trong (b) và (c) là giới hạn.
:::

## Nửa mặt phẳng và góc

::: theorem thm:ands-convergence (Sự hội tụ trong một nửa mặt phẳng)
Cho chuỗi Dirichlet $F(s) = \sum a_n n^{-s}$ hội tụ tại $s_0 = \sigma_0 + it_0$. Sự hội tụ này có thể chỉ là hội tụ có điều kiện.

(a) Chuỗi hội tụ tại mọi $s$ với $\sigma > \sigma_0$. Với mỗi góc $0 < \alpha < \frac\pi2$, nó hội tụ đều trên tập gồm $s_0$ và mọi $s$ với $\lvert \arg(s - s_0) \rvert \le \alpha$.

(b) Hàm $F$ chỉnh hình với $\sigma > \sigma_0$, và ở đó $F^{(k)}(s) = \sum_{n = 1}^{\infty} \frac{(-\log n)^k a_n}{n^s}$ với mỗi $k \ge 1$.
:::

::: proof
(a) Cho $\varepsilon > 0$. Chọn $N$ sao cho $R(u) = \sum_{N < n \le u} a_n n^{-s_0}$ thỏa mãn $\lvert R(u) \rvert \le \varepsilon$ với mọi $u > N$. Cho $w = s - s_0$ có phần thực $\delta > 0$. Với $M > N$, phép lấy tổng từng phần với các hệ số $a_n n^{-s_0}$, với $f(u) = u^{-w}$ và với $m = N + 1$ cho
$$ \sum_{N < n \le M} \frac{a_n}{n^s} = R(M) M^{-w} + w \int_{N + 1}^{M} R(u)\, u^{-w - 1}\, du . $$ {#eq:ands-tail}
Ở đây $\lvert u^{-w - 1} \rvert = u^{-\delta - 1}$, và $\int_1^\infty u^{-\delta - 1}\, du = \frac1\delta$. Vậy
$$ \Big\lvert \sum_{N < n \le M} \frac{a_n}{n^s} \Big\rvert \le \varepsilon + \varepsilon\, \frac{\lvert w \rvert}{\delta} = \varepsilon \Big( 1 + \frac{1}{\cos \arg w} \Big) \le \varepsilon \Big( 1 + \frac{1}{\cos \alpha} \Big) , $$
khi $\lvert \arg w \rvert \le \alpha$. Số $N$ không phụ thuộc vào $s$. Tại $s = s_0$, tổng có giá trị tuyệt đối không vượt quá $\varepsilon$. Theo tiêu chuẩn Cauchy, chuỗi hội tụ đều trên tập đó. Mỗi $s$ với $\sigma > \sigma_0$ nằm trong một tập như vậy.

(b) Trên một đĩa đóng trong nửa mặt phẳng $\sigma > \sigma_0$, hàm liên tục $\lvert \arg(s - s_0) \rvert$ có một giá trị lớn nhất, và giá trị này nhỏ hơn $\frac\pi2$. Vậy theo (a), các tổng riêng hội tụ đều trên mỗi đĩa đóng. Theo @thm:cif-weierstrass, giới hạn là hàm chỉnh hình, và ta có thể lấy đạo hàm từng số hạng.
:::

Thừa số $\frac{\lvert w \rvert}{\delta} = \frac{1}{\cos \arg w}$ là cái giá duy nhất ta phải trả (@fig:ands-sector). Nó không bị chặn khi $s$ tới gần đường thẳng $\sigma = \sigma_0$ ở xa $s_0$. Một chứng minh tốt hơn có thể cho sự hội tụ đều trên cả nửa mặt phẳng không? Ví dụ sau trả lời là không.

::: figure fig:ands-sector {fig=t3-ands-sector width=0.9}
(a) Góc có đỉnh $s_0$ mà trong đó sự hội tụ là đều. Với $w = s - s_0$, tỉ số của $\lvert w \rvert$ và phần thực $\delta$ là $1/\cos \arg w$. (b) Tỉ số này, xem như một hàm của góc.
:::

::: example ex:ands-not-uniform (Không đều trong nửa mặt phẳng)
Cho $F(s) = \sum_{n \ge 2} \frac{1}{n^s \log n}$ và $s_0 = 1 + i$.

Chuỗi hội tụ tại $s_0$. Để thấy điều này, hãy so sánh $n^{-1 - i}$ với một tích phân. Với $n \le u \le n + 1$ ta có $\lvert n^{-1 - i} - u^{-1 - i} \rvert \le \frac{2}{n^2}$, vì đạo hàm của $u^{-1 - i}$ có giá trị tuyệt đối $\sqrt2\, u^{-2}$. Và $\int_1^x u^{-1 - i}\, du = i(x^{-i} - 1)$ bị chặn. Vậy các tổng $S(x) = \sum_{2 \le n \le x} n^{-1 - i}$ bị chặn. Theo phép lấy tổng từng phần, tổng của $\frac{1}{n^{1 + i} \log n}$ tới $x$ là $\frac{S(x)}{\log x} + \int_2^x \frac{S(u)}{u \log^2 u}\, du$, và biểu thức này có giới hạn.

Tại $s = 1$, chuỗi $\sum \frac{1}{n \log n}$ phân kỳ theo tiêu chuẩn tích phân. Các số hạng đều dương, nên $F(\sigma)$ không bị chặn khi $\sigma \to 1$ từ bên phải. Nếu sự hội tụ là đều với $\sigma > 1$, thì $F$ sẽ sai khác một tổng riêng của nó không quá 1 tại mọi $s$ này. Nhưng một tổng riêng thì bị chặn gần $s = 1$, còn $F$ thì không. Vậy sự hội tụ không đều với $\sigma > 1$. Một góc có đỉnh $1 + i$ tránh điểm 1.
:::

## Hai hoành độ

Gọi $\sigma_c$ là cận dưới đúng của các phần thực của những điểm mà tại đó chuỗi hội tụ. Theo @thm:ands-convergence, chuỗi hội tụ với $\sigma > \sigma_c$, và nó phân kỳ với $\sigma < \sigma_c$. Số $\sigma_c$ là **hoành độ hội tụ** của chuỗi. Ta đặt $\sigma_c = -\infty$ nếu chuỗi hội tụ khắp nơi và $\sigma_c = \infty$ nếu nó không hội tụ ở đâu cả. Trên đường thẳng $\sigma = \sigma_c$, cả hai khả năng đều có thể xảy ra.

Sự hội tụ tuyệt đối chỉ phụ thuộc vào $\sigma$, và $\sigma$ càng lớn thì càng tốt. Vậy cũng có một số $\sigma_a$ sao cho chuỗi hội tụ tuyệt đối với $\sigma > \sigma_a$ và không hội tụ tuyệt đối với $\sigma < \sigma_a$. Đó là **hoành độ hội tụ tuyệt đối**.

::: proposition prop:ands-abscissas (Khoảng cách giữa hai hoành độ)
Với mọi chuỗi Dirichlet, $\sigma_c \le \sigma_a \le \sigma_c + 1$.
:::

::: proof
Hội tụ tuyệt đối kéo theo hội tụ, nên $\sigma_c \le \sigma_a$. Với bất đẳng thức thứ hai, cho chuỗi hội tụ tại $s_0$, và cho $\sigma > \sigma_0 + 1$. Các số hạng $a_n n^{-s_0}$ tiến tới 0, nên $\lvert a_n \rvert \le C n^{\sigma_0}$ với một hằng số $C$. Khi đó $\lvert a_n n^{-s} \rvert \le C n^{-(\sigma - \sigma_0)}$, và $\sum n^{-(\sigma - \sigma_0)}$ hội tụ.
:::

Chuỗi đan dấu có $\sigma_c = 0$ và $\sigma_a = 1$, nên khoảng cách 1 có xảy ra. Với các hệ số $\ge 0$, hai số này bằng nhau. Trong @exr:ands-gap, bạn dựng một chuỗi cho mỗi khoảng cách giữa 0 và 1.

## Hàm dưới dạng một tích phân

::: proposition prop:ands-integral-formula (Công thức tích phân)
Đặt $A(x) = \sum_{n \le x} a_n$, và gọi $\sigma_c$ là hoành độ hội tụ của $F(s) = \sum a_n n^{-s}$. Với mỗi $\theta > \max(0, \sigma_c)$ ta có $A(x) = O(x^\theta)$ với $x \ge 1$. Hằng số phụ thuộc vào $\theta$ và dãy. Với $\sigma > \max(0, \sigma_c)$
$$ F(s) = s \int_1^\infty \frac{A(x)}{x^{s + 1}}\, dx , $$ {#eq:ands-integral-formula}
và tích phân hội tụ tuyệt đối.
:::

::: proof
Chuỗi hội tụ tại $\theta$, nên các tổng $B(x) = \sum_{n \le x} a_n n^{-\theta}$ bị chặn, $\lvert B(x) \rvert \le C$. Phép lấy tổng từng phần với các hệ số $a_n n^{-\theta}$ và $f(u) = u^\theta$ cho
$$ \lvert A(x) \rvert = \Big\lvert B(x) x^\theta - \theta \int_1^x B(u) u^{\theta - 1}\, du \Big\rvert \le C x^\theta + C (x^\theta - 1) \le 2C x^\theta . $$
Bây giờ cho $\sigma > \max(0, \sigma_c)$, và chọn $\theta$ nằm giữa hai số này. Phép lấy tổng từng phần với $a_n$ và $f(u) = u^{-s}$ cho
$$ \sum_{n \le x} \frac{a_n}{n^s} = \frac{A(x)}{x^s} + s \int_1^x \frac{A(u)}{u^{s + 1}}\, du . $$
Số hạng thứ nhất có giá trị tuyệt đối không vượt quá $2C x^{\theta - \sigma}$ và tiến tới 0. Hàm dưới dấu tích phân có giá trị tuyệt đối không vượt quá $2C u^{\theta - \sigma - 1}$, nên tích phân hội tụ tuyệt đối.
:::

Với chuỗi đan dấu, $A(x)$ chỉ là 1 hoặc 0, và tích phân hội tụ tuyệt đối với $\sigma > 0$, mặc dù chuỗi không hội tụ tuyệt đối với $\sigma \le 1$.

::: pitfall pit:ands-zero
Điều kiện $\sigma > 0$ là cần thiết. Đặt $a_1 = 1$ và $a_n = 0$ với $n \ge 2$. Khi đó $F(s) = 1$ với mọi $s$. Nhưng $A(x) = 1$ với $x \ge 1$, và $\int_1^\infty x^{-s - 1}\, dx$ phân kỳ với $\sigma \le 0$.
:::

Điều gì thay đổi khi chuỗi hội tụ tại $0$? Khi đó $A(x)$ có giới hạn $F(0)$, và nói chung giới hạn này khác 0. Ta lấy phần đuôi $R(x) = F(0) - A(x) = \sum_{n > x} a_n$ thay cho $A(x)$. Với mọi $\sigma > \sigma_c$, kể cả $\sigma$ âm, ta được
$$ F(s) = F(0) - s \int_1^\infty \frac{R(x)}{x^{s + 1}}\, dx . $$ {#eq:ands-tail-formula}
Thay $A = F(0) - R$ vào đẳng thức cuối cùng của chứng minh. Các số hạng có $F(0)$ cộng lại thành $F(0)$, và các số hạng khác là $-\frac{R(x)}{x^s} - s \int_1^x \frac{R(u)}{u^{s + 1}}\, du$. Giả sử $\sigma_c < 0$, và lấy $\theta$ với $\sigma_c < \theta < \min(0, \sigma)$. Lập luận đầu tiên của chứng minh, dùng cho một tổng theo $n > x$, cho $R(x) = O(x^\theta)$. Vậy số hạng biên tiến tới 0 và tích phân hội tụ. Nếu $\sigma_c = 0$, thì $\sigma > 0$, và chỉ cần $R(x)$ bị chặn.

::: check chk:ands-convergence
1. Một chuỗi hội tụ tại $2 + 3i$ và phân kỳ tại $1 - i$. Bạn biết gì về $\sigma_c$ và $\sigma_a$?
2. Các hệ số thỏa mãn $\lvert a_n \rvert \le 5 \sqrt n$. Với những $s$ nào bạn có thể chắc chắn rằng chuỗi hội tụ?
3. Dùng @eq:ands-integral-formula để chứng tỏ rằng $\big\lvert \sum (-1)^{n + 1} n^{-s} \big\rvert \le \frac{\lvert s \rvert}{\sigma}$ với $\sigma > 0$.
:::
