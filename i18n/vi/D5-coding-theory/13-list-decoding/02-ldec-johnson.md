---
title: "Cận Johnson"
source: content/D5-coding-theory/13-list-decoding/02-ldec-johnson.md
source_hash: "98efd3ca"
translator: agent
reviewed_by: ""
---

Các từ mã ở gần cùng một từ $y$ thì cũng ở gần nhau. Nếu chúng phải cách nhau ít nhất $d$ thì không thể có nhiều từ mã như vậy (@fig:ldec-ball).

Cho $A$ có $q \ge 2$ chữ cái, và cho $\theta = 1 - 1/q$ như trong @eq:cbd-theta. Với $0 \le \delta \le \theta$, đặt
$$ J_q(\delta) = \theta \Bigl( 1 - \sqrt{1 - \frac{\delta}{\theta}} \Bigr) . $$ {#eq:ldec-johnson-radius}
Với $\delta > \theta$, căn bậc hai không xác định. Khi đó cận Plotkin (@thm:cbd-plotkin) đã cho nhiều nhất $d/(d - \theta n)$ từ mã trong toàn bộ mã.

::: figure fig:ldec-ball {fig=d5-ldec-ball width=0.62}
Quả cầu quanh $y$ có bán kính lớn hơn một nửa khoảng cách tối thiểu. Nó chứa nhiều từ mã, và các từ mã này cách xa nhau. Các vòng tròn nhỏ có bán kính $d/2$.
:::

::: theorem thm:ldec-johnson (Cận Johnson) {lean="none: chứng minh cần nhúng các từ vào một không gian thực và một cận cho tổng các tích vô hướng; chứng minh dài"}
Cho $C \subseteq A^n$, và giả sử hai từ khác nhau bất kỳ của $C$ cách nhau ít nhất $d$, với $1 \le d \le \theta n$. Cho $e \ge 0$ là một số nguyên với $e/n < J_q(d/n)$. Khi đó với mọi $y \in A^n$
$$ |C \cap B(y, e)| \le \frac{d}{d - 2e + e^2/(\theta n)} \le qdn . $$ {#eq:ldec-johnson}
:::

Đây là **cận Johnson**.

::: proof
*Từ dưới dạng vectơ.* Gán cho mỗi chữ cái $a \in A$ vectơ $u_a \in \mathbb{R}^q$ có tọa độ $1 - 1/q$ tại vị trí $a$ và $-1/q$ tại các vị trí khác. Khi đó $u_a \cdot u_a = \theta$, và $u_a \cdot u_b = -1/q = \theta - 1$ với $a \ne b$. Viết các vectơ của $n$ chữ cái của $x \in A^n$ nối tiếp nhau. Ta được một vectơ $\varphi(x) \in \mathbb{R}^{qn}$ với
$$ \varphi(x) \cdot \varphi(z) = \theta n - d(x, z) . $$ {#eq:ldec-inner}

*Hai ước lượng.* Cho $c_1, \dots, c_M$ là các từ mã trong $B(y, e)$, với $M \ge 1$, và đặt $S = \sum_i \varphi(c_i)$. Có $M$ tích ứng với $i = j$, và chúng bằng $\theta n$. Các tích còn lại không quá $\theta n - d$. Vậy
$$ S \cdot S \le M^2 (\theta n - d) + Md , \qquad S \cdot \varphi(y) = \sum_i \bigl( \theta n - d(c_i, y) \bigr) \ge M(\theta n - e) . $$
Vì $e < n J_q(d/n) \le \theta n$, số cuối cùng là dương.

*Cauchy-Schwarz.* Theo @thm:cauchy-schwarz, $(S \cdot \varphi(y))^2 \le (S \cdot S)(\varphi(y) \cdot \varphi(y))$, và $\varphi(y) \cdot \varphi(y) = \theta n$. Chia cho $M$, ta được $M (\theta n - e)^2 \le \theta n \bigl( M(\theta n - d) + d \bigr)$. Điều này tương đương với
$$ M (\theta n d - 2 \theta n e + e^2) \le \theta n d . $$ {#eq:ldec-johnson-count}

*Dấu.* Điều kiện $e < n J_q(d/n)$ nói rằng $\theta n - e > \sqrt{\theta n (\theta n - d)}$. Cả hai vế đều không âm, nên $(\theta n - e)^2 > \theta n(\theta n - d)$. Vậy biểu thức trong ngoặc ở @eq:ldec-johnson-count là dương, và chia cho nó ta được bất đẳng thức thứ nhất của @eq:ldec-johnson.

*Bất đẳng thức thứ hai.* Biểu thức trong ngoặc nhân với $q$ là một số nguyên, vì $q\theta = q - 1$. Số này dương, nên nó ít nhất bằng 1. Khi đó $M \le q \theta n d = (q - 1)nd \le qdn$.
:::

Biểu thức trong ngoặc ở @eq:ldec-johnson-count cũng dương ở phía trên nghiệm lớn hơn của nó. Khi đó $e > \theta n$, và chứng minh không còn dùng được.

::: example ex:ldec-johnson (Hai mã)
Với $\operatorname{RS}_5[5, 2]$, ta có $d = 4 = \theta n$, nên $J_5(4/5) = 4/5$ và mọi $e \le 3$ đều được phép. Cận bằng 4 khi $e = 2$ và bằng 16 khi $e = 3$. Một phép tìm kiếm qua tất cả $5^5$ từ cho thấy thực tế có nhiều nhất 2 và nhiều nhất 10 từ mã. Với $\operatorname{RS}_{32}[32, 4]$ và $e = 22$, cận bằng 47.
:::

## Bán kính lớn đến đâu

::: proposition prop:ldec-johnson-range (Giữa một nửa khoảng cách và toàn bộ khoảng cách)
Cho $0 < \delta \le \theta$. Khi đó $\delta/2 < J_q(\delta) \le \delta$, và $J_q(\delta) = \delta$ chỉ khi $\delta = \theta$.
:::

::: proof
Đặt $s = \delta/\theta$, khi đó $0 < s \le 1$. Từ $1 - s < (1 - s/2)^2$ ta được $\sqrt{1 - s} < 1 - s/2$. Vì $0 \le 1 - s < 1$, ta có $\sqrt{1 - s} \ge 1 - s$, và dấu bằng chỉ xảy ra khi $s = 1$. Vậy $s/2 < 1 - \sqrt{1 - s} \le s$. Nhân các vế với $\theta$.
:::

::: lean prop:ldec-johnson-range
:::

Vậy một danh sách gồm nhiều nhất $qdn$ từ mã luôn bao quát được nhiều lỗi hơn một nửa khoảng cách (@fig:ldec-johnson).

::: figure fig:ldec-johnson {fig=d5-ldec-johnson width=0.62}
Bán kính tương đối $J_2(\delta)$ của cận Johnson cho mã nhị phân. Nó nằm giữa $\delta/2$ và $\delta$.
:::

::: proposition prop:ldec-rs-johnson (Bán kính cho mã Reed-Solomon) {lean="none: dựa trên thm:ldec-johnson"}
1. Nếu $0 \le \delta \le \theta$ thì $1 - \sqrt{1 - \delta} \le J_q(\delta)$.
2. Cho $k \ge 2$. Với mọi $e < n - \sqrt{n(k - 1)}$, mỗi quả cầu bán kính $e$ chứa nhiều nhất $qdn$ từ mã của $\operatorname{RS}_q[n, k]$, trong đó $d = n - k + 1$.
:::

::: proof
Với phần 1, đặt $g(\tau) = \tau - \sqrt{\tau^2 - \tau\delta}$ với $\tau \ge \delta$, $\tau > 0$. Khi đó $g(\theta) = J_q(\delta)$ và $g(1) = 1 - \sqrt{1 - \delta}$. Với $\tau > \delta$, đạo hàm là $g'(\tau) = 1 - (2\tau - \delta)/(2\sqrt{\tau^2 - \tau\delta})$. Đạo hàm này nhỏ hơn hoặc bằng 0, vì $(2\tau - \delta)^2 = 4(\tau^2 - \tau\delta) + \delta^2$. Vậy $g$ không tăng, và $g(1) \le g(\theta)$.

Với phần 2, đặt $\delta = d/n = 1 - (k - 1)/n$. Vì $k \ge 2$ và $n \le q$, ta có $\delta \le 1 - 1/n \le \theta$. Ngoài ra $n(1 - \sqrt{1 - \delta}) = n - \sqrt{n(k - 1)}$. Vậy $e/n < 1 - \sqrt{1 - \delta} \le J_q(\delta)$ theo phần 1, và @thm:ldec-johnson áp dụng được.
:::

Biểu thức $1 - \sqrt{1 - \delta}$ không phụ thuộc vào $q$. Với một mã Reed-Solomon có tốc độ $R = k/n$, nó lớn hơn $1 - \sqrt{R}$ một chút. Với $k = 1$, các từ mã là các từ hằng. Có nhiều nhất $n/(n - e)$ từ mã như vậy cách $y$ không quá $e < n$, vì mỗi từ mã đó phải khớp với $n - e$ chữ cái của $y$.

## Cận Elias-Bassalygo

Nếu một mã lớn thì có một quả cầu chứa nhiều từ mã, và theo @thm:ldec-johnson thì điều này không thể xảy ra. Vậy ta có thể chứng minh @prop:cbd-elias của Chương 4.

::: proposition prop:ldec-elias-bassalygo (Cận Elias-Bassalygo, có chứng minh) {lean="none: dựa trên thm:ldec-johnson"}
Cho $q \ge 2$ và $0 < \delta < \theta$. Khi đó $\alpha_q(\delta) \le 1 - h_q(J_q(\delta))$, với $\alpha_q(\delta)$ lấy từ @eq:cbd-alpha.
:::

::: proof
Đặt $d = \lceil \delta n \rceil$, và cho $n$ đủ lớn để $d \le \theta n$. Cho $C \subseteq A^n$ có $|C| = A_q(n, d)$ và khoảng cách tối thiểu ít nhất $d$. Lấy $\rho$ với $0 < \rho < J_q(\delta)$ và đặt $e = \lfloor \rho n \rfloor$. Vì $J_q$ tăng, ta có $e/n \le \rho < J_q(\delta) \le J_q(d/n)$.

Đếm các cặp gồm một từ $y$ và một từ mã trong $B(y, e)$. Mỗi từ mã nằm trong $V_q(n, e)$ quả cầu. Theo @thm:ldec-johnson, mỗi quả cầu chứa nhiều nhất $qdn \le qn^2$ từ mã. Vậy
$$ |C| \, V_q(n, e) \le q^n \cdot q n^2 . $$ {#eq:ldec-average}
Ta có $e/n \le \theta$, nên @thm:chan-ball-entropy cho $V_q(n, e) \ge q^{h_q(e/n) n}/(n + 1)$. Khi đó
$$ \frac{1}{n} \log_q |C| \le 1 - h_q\Bigl( \frac{e}{n} \Bigr) + \frac{1}{n} \log_q \bigl( q n^2 (n + 1) \bigr) . $$
Khi $n \to \infty$, ta có $e/n \to \rho$, và số hạng cuối dần tới 0. Vì $h_q$ liên tục nên $\alpha_q(\delta) \le 1 - h_q(\rho)$. Điều này đúng với mọi $\rho < J_q(\delta)$. Cho $\rho \to J_q(\delta)$.
:::

Theo @prop:ldec-johnson-range, số $J_q(\delta)$ lớn hơn $\delta/2$, nên cận này tốt hơn cận Hamming cho các mã dài với $0 < \delta < \theta$.

::: check chk:ldec-johnson
1. Tính $J_2(3/8)$. Với một mã nhị phân độ dài 16 có $d = 6$, @thm:ldec-johnson cho phép những $e$ nào, và cận bằng bao nhiêu với giá trị lớn nhất trong số đó? Định lý cần $d \le \theta n$.
2. Chứng minh của @thm:ldec-johnson dùng việc các từ của $C$ khác nhau ở đâu?
3. Những số $e$ nào thỏa mãn điều kiện của @prop:ldec-rs-johnson với $\operatorname{RS}_{64}[64, 4]$?
:::
