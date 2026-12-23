---
title: "Các hàm tự chặn"
source: content/P8-high-dimensional-probability/05-entropy-method/07-lsi-self-bounding.md
source_hash: "2cab19ea"
translator: agent
reviewed_by: ""
---

Với xích tăng dài nhất, @thm:lsi-bounded-differences với $c_i = 1$ cho một cửa sổ cỡ $\sqrt n$. Nhưng theo @eq:lsi-chain, độ lệch chuẩn không vượt quá $\sqrt{\mathbb{E}L_n}$, và số này nhỏ hơn nhiều.

::: theorem thm:lsi-modified (Bất đẳng thức Sobolev lôgarit sửa đổi) {lean="none: dựa trên thm:lsi-tensorization"}
Cho $Z = f(X)$, và với mỗi $i$ cho $Z_i$ là một hàm thực đo được của các tọa độ $X_j$ với $j \ne i$. Đặt $\phi(u) = e^u - 1 - u$. Nếu $\lambda \in \mathbb{R}$ và $\mathbb{E} e^{\lambda Z} < \infty$ thì
$$ \operatorname{Ent}(e^{\lambda Z}) \le \sum_{i=1}^n \mathbb{E}\big[ e^{\lambda Z} \phi\big( -\lambda (Z - Z_i) \big) \big] . $$ {#eq:lsi-modified}
:::

Ý tưởng giống như trong @eq:lsi-leave-out: phương sai là giá trị nhỏ nhất của kỳ vọng của $(Y - u)^2$, còn entropy là giá trị nhỏ nhất của kỳ vọng của một biểu thức tương tự.

::: proof
Cho $Y \ge 0$ có kỳ vọng $m > 0$, và cho $u > 0$. Khi đó
$$ \mathbb{E}\Big[ Y \log \frac Yu - Y + u \Big] = \operatorname{Ent}(Y) + m \log \frac mu - m + u \ge \operatorname{Ent}(Y) , $$ {#eq:lsi-entropy-least}
vì $\log \frac um \le \frac um - 1$. Áp dụng điều này cho kỳ vọng theo $X_i$, với $Y = e^{\lambda Z}$ và $u = e^{\lambda Z_i}$. Biến ở vế trái trở thành
$$ e^{\lambda Z} \lambda (Z - Z_i) - e^{\lambda Z} + e^{\lambda Z_i} = e^{\lambda Z} \phi\big( -\lambda(Z - Z_i) \big) . $$
Lấy kỳ vọng rồi lấy tổng và dùng @thm:lsi-tensorization.
:::

::: definition def:lsi-self-bounding (Hàm tự chặn)
Một hàm đo được $f \ge 0$ trên $S_1 \times \cdots \times S_n$ là một **hàm tự chặn** nếu có các hàm đo được $f_i$, trong đó $f_i$ không phụ thuộc vào $x_i$, sao cho với mọi $x$
$$ 0 \le f(x) - f_i(x) \le 1 \quad (i = 1, \ldots, n) , \qquad \sum_{i=1}^n \big( f(x) - f_i(x) \big) \le f(x) . $$ {#eq:lsi-self-bounding}
:::

Nếu $x$ và $y$ chỉ khác nhau ở tọa độ thứ $i$ thì $f(x) \le f_i(x) + 1 = f_i(y) + 1 \le f(y) + 1$. Vậy một hàm tự chặn là một hàm bị chặn. Theo @eq:lsi-chain, độ dài $L_n$ là một hàm tự chặn. Một ví dụ khác là số giá trị khác nhau trong $x_1, \ldots, x_n$. Khi bỏ $x_i$, số này giảm $1$ nếu $x_i$ chỉ xuất hiện một lần, còn nếu không thì nó không đổi.

::: theorem thm:lsi-self-bounding (Các đuôi của một hàm tự chặn) {lean="none: dựa trên thm:lsi-modified"}
Cho $f$ là hàm tự chặn, $Z = f(X)$, và giả sử $m = \mathbb{E}Z > 0$. Khi đó với mọi $\lambda \in \mathbb{R}$
$$ \log \mathbb{E} e^{\lambda(Z - m)} \le m \big( e^\lambda - 1 - \lambda \big) . $$ {#eq:lsi-poisson-mgf}
Đặt $h(u) = (1 + u) \log(1 + u) - u$ với $u \ge -1$. Ta có
$$ \mathbb{P}(Z \ge m + t) \le e^{-m h(t/m)} \quad (t \ge 0) , \qquad \mathbb{P}(Z \le m - t) \le e^{-m h(-t/m)} \le e^{-t^2/(2m)} \quad (0 \le t \le m) . $$ {#eq:lsi-self-bounding-tails}
:::

Vế phải của @eq:lsi-poisson-mgf là lôgarit của chính kỳ vọng đó đối với một biến Poisson có kỳ vọng $m$.

::: proof
Hàm $\phi$ lồi với $\phi(0) = 0$, nên $\phi(-\lambda u) \le u \, \phi(-\lambda)$ với $0 \le u \le 1$. Lấy $Z_i = f_i(X)$. Theo @thm:lsi-modified và phần thứ hai của @eq:lsi-self-bounding, ta được
$$ \operatorname{Ent}(e^{\lambda Z}) \le \phi(-\lambda) \, \mathbb{E}\Big[ e^{\lambda Z} \sum_{i=1}^n (Z - Z_i) \Big] \le \phi(-\lambda) \, \mathbb{E}[Z e^{\lambda Z}] . $$
Đặt $G(\lambda) = \log \mathbb{E} e^{\lambda Z}$. Theo @eq:lsi-herbst-identity, chia cho $\mathbb{E} e^{\lambda Z}$, ta được $\lambda G' - G \le \phi(-\lambda) G'$. Vì $\lambda - \phi(-\lambda) = 1 - e^{-\lambda}$, điều này có nghĩa là
$$ (1 - e^{-\lambda}) G'(\lambda) \le G(\lambda) . $$ {#eq:lsi-self-bounding-ode}
Với phân phối Poisson, ta có $G(\lambda) = m(e^\lambda - 1)$ và đẳng thức xảy ra. Vì vậy ta so sánh với hàm này. Với $\lambda \ne 0$
$$ \frac{d}{d\lambda} \, \frac{G(\lambda)}{e^\lambda - 1} = \frac{e^\lambda \big( (1 - e^{-\lambda}) G'(\lambda) - G(\lambda) \big)}{(e^\lambda - 1)^2} \le 0 . $$
Thương này tiến tới $G'(0) = m$ khi $\lambda \to 0$. Vậy nó không vượt quá $m$ với $\lambda > 0$ và ít nhất là $m$ với $\lambda < 0$, khi mẫu số $e^\lambda - 1$ âm. Trong cả hai trường hợp, $G(\lambda) \le m(e^\lambda - 1)$, và đây là @eq:lsi-poisson-mgf.

Bây giờ dùng cận Chernoff. Với đuôi trên, lấy $\lambda = \log(1 + \frac tm)$. Với đuôi dưới và $t < m$, lấy $\lambda = \log(1 - \frac tm)$, còn với $t = m$, cho $\lambda \to -\infty$. Các số mũ là $-m h(\pm \frac tm)$. Từ chuỗi lũy thừa của lôgarit, $h(-u) = \sum_{k \ge 2} \frac{u^k}{k(k-1)} \ge \frac{u^2}2$ với $0 \le u \le 1$.
:::

Theo @eq:sgv-h-lower, đuôi trên không vượt quá $\exp\big( -\frac{t^2}{2m + 2t/3} \big)$.

::: example ex:lsi-chain-tails (Trở lại xích tăng dài nhất)
Với $n = 10^4$, lấy $m = 192.3$ là trung bình của các mẫu. Các cận trong @eq:lsi-self-bounding-tails bằng $0.025$ tại $m - 36.4$ và tại $m + 38.9$. Khoảng cách lồi đã cho một cửa sổ từ $58.1$ phía dưới đến $67.5$ phía trên trung vị (@sec:tcd-limits). Cả hai cửa sổ đều có cỡ $n^{1/4}$, còn cỡ thật sự là $n^{1/6}$ (@thm:tcd-bdj). @fig:lsi-self-bounding cho thấy trường hợp $n = 1000$.
:::

::: figure fig:lsi-self-bounding {fig=p8-lsi-self-bounding width=0.9 panels=1}
Các đuôi của độ dài $L_n$ với $n = 1000$ điểm, trên thang lôgarit. Nét liền: tỉ lệ các mẫu, trong $20000$ mẫu, có $L_n \le x$ (bên trái trung bình) và có $L_n \ge x$ (bên phải trung bình). Nét đứt: các cận của @eq:lsi-self-bounding-tails với trung bình $58.2$ của các mẫu.
:::

Phương pháp entropy cũng xử lý được cận trên đúng của các tổng. Ta phát biểu định lý sau mà không chứng minh.

::: theorem thm:lsi-bousquet (Bất đẳng thức Bousquet) {lean="none: không có trong Mathlib; phát biểu được trích dẫn"}
Cho $X_1, \ldots, X_n$ độc lập và có cùng phân phối, và cho $\mathcal{F} \ne \emptyset$ là một tập đếm được các hàm đo được $f$ với $\mathbb{E}f(X_1) = 0$ và $f \le 1$. Cho $\sigma^2 < \infty$ là một số ít nhất bằng phương sai của $f(X_1)$ với mỗi $f \in \mathcal{F}$. Đặt $Z = \sup_{f \in \mathcal{F}} \sum_{i=1}^n f(X_i)$ và $v = n\sigma^2 + 2\mathbb{E}Z$, và giả sử $v > 0$. Khi đó với $t \ge 0$
$$ \mathbb{P}(Z \ge \mathbb{E}Z + t) \le e^{-v h(t/v)} . $$ {#eq:lsi-bousquet}
:::

Đây là định lý chính của [@bousquet2002]. Chứng minh trong [@boucheron2013, Chương 12] dùng phương pháp entropy. Khi chỉ có một hàm $f$, ta có $\mathbb{E}Z = 0$, và định lý trở thành bất đẳng thức Bennett.

::: check chk:lsi-self-bounding
1. Hãy chứng tỏ một tổng các biến độc lập nhận giá trị trong $[0, 1]$ là một hàm tự chặn. Bạn được cận đuôi nào?
2. Số lớn nhất trong $n$ số thuộc $[0, 1]$ có là một hàm tự chặn không?
:::
