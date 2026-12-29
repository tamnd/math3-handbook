---
title: "Chuẩn, đuôi và các tập nhỏ"
source: content/D9-boolean-functions/06-hypercontractivity/06-hypc-consequences.md
source_hash: "a1eb7a10"
translator: agent
reviewed_by: ""
---

Mục này rút ra bốn hệ quả từ @thm:hypc-main. Hai hệ quả đầu nói về các hàm thực bậc thấp. Hai hệ quả sau nói về một tập $A \subseteq \{-1, 1\}^n$, với $\alpha = \mu(A)$ và hàm chỉ thị $1_A$ của nó, có các giá trị $0$ và $1$.

## Chuẩn của đa thức

::: proposition prop:hypc-norms (Các chuẩn của một hàm bậc k) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $f : \{-1, 1\}^n \to \mathbb{R}$ có bậc không quá $k$.

1. Với $2 \le q < \infty$, $\lVert f \rVert_q \le (q - 1)^{k/2} \lVert f \rVert_2$.
2. Với $1 < p \le 2$, $\lVert f \rVert_2 \le (p - 1)^{-k/2} \lVert f \rVert_p$.
3. $\lVert f \rVert_2 \le e^k \lVert f \rVert_1$.
:::

::: proof
1. Cho $\rho = 1/\sqrt{q - 1}$ và $g = \sum_S \rho^{-|S|} \hat{f}(S) \chi_S$. Khi đó $T_\rho g = f$, và theo đẳng thức Parseval, $\lVert g \rVert_2 \le \rho^{-k} \lVert f \rVert_2$. Phần 1 của @thm:hypc-main với cặp $(2, q)$ cho $\lVert f \rVert_q = \lVert T_\rho g \rVert_q \le \lVert g \rVert_2 \le (q - 1)^{k/2} \lVert f \rVert_2$.
2. Cho $p' = p/(p - 1) \ge 2$, khi đó $p' - 1 = 1/(p - 1)$. Bất đẳng thức Hölder và phần 1 với $q = p'$ cho $\lVert f \rVert_2^2 = \mathbb{E}[f \cdot f] \le \lVert f \rVert_p \lVert f \rVert_{p'} \le \lVert f \rVert_p (p - 1)^{-k/2} \lVert f \rVert_2$. Nếu $f \ne 0$, chia cho $\lVert f \rVert_2$.
3. Cho $f \ne 0$ và $0 < \varepsilon < 1$, và đặt $p = 1 + \varepsilon$ và $\theta = 2/p - 1 = (1 - \varepsilon)/(1 + \varepsilon)$. Viết $\lvert f \rvert^p = \lvert f \rvert^{p \theta} \lvert f \rvert^{p (1 - \theta)}$ và áp dụng bất đẳng thức Hölder với các số mũ $1/(p \theta)$ và $2/(p (1 - \theta))$, hai số này liên hợp vì $p \theta + p (1 - \theta)/2 = 1$. Ta được $\lVert f \rVert_p \le \lVert f \rVert_1^\theta \lVert f \rVert_2^{1 - \theta}$. Cùng với phần 2,
$$ \lVert f \rVert_2 \le \varepsilon^{-k/2} \lVert f \rVert_1^\theta \lVert f \rVert_2^{1 - \theta} , \qquad \text{nên} \qquad \lVert f \rVert_2 \le \exp\Big( \frac{k}{2} \cdot \frac{1 + \varepsilon}{1 - \varepsilon} \ln \frac{1}{\varepsilon} \Big) \lVert f \rVert_1 . $$
Khi $\varepsilon \to 1$, $\ln(1/\varepsilon)/(1 - \varepsilon) \to 1$, nên số mũ dần tới $k$.
:::

Phần 3 nói rằng trung bình của $\lvert f \rvert$ ít nhất bằng $e^{-k} \lVert f \rVert_2$. Vậy một hàm bậc thấp không thể có gần như toàn bộ khối lượng $L^2$ của nó trên một tập có xác suất nhỏ hơn nhiều so với $e^{-2k}$. Hàm $\prod_{i \le k} (1 + x_i) = 2^k \cdot 1_{\{x_1 = \dots = x_k = 1\}}$ có $\lVert f \rVert_1 = 1$ và $\lVert f \rVert_2 = 2^{k/2}$. Vậy hằng số tốt nhất trong phần 3 nằm giữa $\sqrt{2}^{\,k}$ và $e^k$. Riêng bổ đề Bonami cho $3^k$ (@exr:hypc-three-k).

## Đuôi của đa thức

::: proposition prop:hypc-tail (Các đuôi của một hàm bậc k) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $k \ge 1$, cho $f : \{-1, 1\}^n \to \mathbb{R}$ có bậc không quá $k$ và $f \ne 0$, và cho $t \ge (2e)^{k/2}$. Khi đó
$$ \Pr\big[ \lvert f(x) \rvert \ge t \lVert f \rVert_2 \big] \le \exp\Big( -\frac{k}{2e} \, t^{2/k} \Big) . $$
:::

::: proof
Cho $q = t^{2/k}/e$, khi đó $q \ge 2$ và $t = (e q)^{k/2}$. Theo bất đẳng thức Markov (@thm:markov-inequality) cho $\lvert f \rvert^q$ và phần 1 của @prop:hypc-norms,
$$ \Pr\big[ \lvert f \rvert \ge t \lVert f \rVert_2 \big] \le \frac{\lVert f \rVert_q^q}{t^q \lVert f \rVert_2^q} \le \Big( \frac{(q - 1)^{k/2}}{(e q)^{k/2}} \Big)^q \le e^{-k q/2} = \exp\Big( -\frac{k}{2e} t^{2/k} \Big) . $$
:::

Với $k = 1$, cận là $\exp(-t^2/(2e))$. Bất đẳng thức Hoeffding (@thm:hoeffding) cho $2 \exp(-t^2/2)$ với một dạng tuyến tính, nên hằng số trong số mũ yếu hơn, nhưng dạng $e^{-c t^2}$ là như nhau. Với $k = 2$ và $t = 30$, cận là $e^{-30/e} \approx 1.6 \cdot 10^{-5}$. Bất đẳng thức Markov (@thm:markov-inequality) cho $f^2$ chỉ cho $1/t^2 \approx 1.1 \cdot 10^{-3}$. Với mỗi $k$ cố định, đuôi giảm như $\exp(-c \, t^{2/k})$, nhanh hơn mọi lũy thừa của $t$.

## Các tập nhỏ dưới nhiễu

Cho một tập $A$ có độ đo nhỏ $\alpha$ và một cặp đầu vào $(x, y)$ tương quan với hệ số $\rho$: khả năng cả hai điểm cùng nằm trong $A$ là bao nhiêu? Nếu $x$ và $y$ độc lập thì câu trả lời là $\alpha^2$. Nếu $y = x$ thì câu trả lời là $\alpha$. Với một hình lập phương con có đối chiều $m$, tập các điểm có $x_1 = \dots = x_m = 1$, câu trả lời là $((1 + \rho)/4)^m$, vì mỗi cặp trong $m$ cặp tọa độ phải là $(1, 1)$.

::: proposition prop:hypc-small-set (Các tập nhỏ nở ra dưới nhiễu) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $A \subseteq \{-1, 1\}^n$ với $\alpha = \mu(A)$, cho $0 \le \rho \le 1$, và cho $(x, y)$ là một cặp đầu vào tương quan với hệ số $\rho$. Khi đó
$$ \Pr[x \in A, \ y \in A] = \operatorname{Stab}_\rho[1_A] \le \alpha^{2/(1 + \rho)} . $$
Vậy $\Pr[y \in A \mid x \in A] \le \alpha^{(1 - \rho)/(1 + \rho)}$ nếu $\alpha > 0$.
:::

::: proof
Đẳng thức thứ nhất là @def:nstb-noise-operator với $f = 1_A$. Với $\rho = 0$, hai điểm độc lập, và cả hai vế bằng $\alpha^2$. Với $\rho > 0$, áp dụng phần 2 của @thm:hypc-main với $f = g = 1_A$ và $r = s = \rho$. Vì $\lVert 1_A \rVert_{1 + \rho} = \alpha^{1/(1 + \rho)}$, ta được cận $\alpha^{2/(1 + \rho)}$. Chia cho $\alpha$ để được dạng thứ hai.
:::

Đây là **tính nở của các tập nhỏ trên hình lập phương có nhiễu**. Với $\rho < 1$, số mũ $(1 - \rho)/(1 + \rho)$ dương. Vậy nếu $A$ nhỏ thì bản sao có nhiễu của một điểm của $A$ rời khỏi $A$ với xác suất gần $1$. Cận này chính xác tại $\rho = 0$ và tại $\rho = 1$. Giữa hai giá trị đó, với một hình lập phương con có đối chiều $m$, cận không vượt quá $e^{0.06 m}$ lần giá trị thật, theo phép tính ở dưới với $m$ thay cho $10$.

@fig:hypc-small-sets so sánh hai vế với $\alpha = 2^{-10}$. Tại $\rho = \frac{1}{2}$, $\operatorname{Stab}_\rho[1_A] \approx 5.50 \cdot 10^{-5}$ và cận là $\approx 9.69 \cdot 10^{-5}$. Viết $\ln$ của tỉ số dưới dạng $10 \, g(1 + \rho)$, trong đó $g(s) = 2 \ln 2 - 2 \ln 2/s - \ln s$. Khi đó tỉ số lớn nhất đạt tại $s = 2 \ln 2$, tức là $\rho \approx 0.386$, và nó bằng $e^{10 \, g(2 \ln 2)} \approx 1.82$.

::: figure fig:hypc-small-sets {fig=d9-hypc-small-sets width=0.85}
Với một hình lập phương con $A$ có đối chiều $10$, tức là $\alpha = 2^{-10}$: lôgarit cơ số $2$ của $\operatorname{Stab}_\rho[1_A] = ((1 + \rho)/4)^{10}$ (nét liền) và của cận $\alpha^{2/(1 + \rho)}$ (nét đứt) của @prop:hypc-small-set, với $0 \le \rho \le 1$. Hai đường cong gặp nhau tại $\rho = 0$ và $\rho = 1$, và cận không bao giờ lớn hơn $1.82$ lần giá trị thật.
:::

## Bất đẳng thức mức k

Một tập nhỏ có ít trọng lượng Fourier ở các mức thấp, ngoài trọng lượng $\alpha^2$ ở mức $0$. Viết $W^{\le k}[f] = \sum_{\lvert S \rvert \le k} \hat{f}(S)^2$.

::: proposition prop:hypc-level-k (Bất đẳng thức mức k) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $k \ge 1$, và cho $A \subseteq \{-1, 1\}^n$ với $0 < \alpha = \mu(A) \le e^{-k/2}$. Khi đó
$$ W^{\le k}[1_A] \le \Big( \frac{2e}{k} \ln \frac{1}{\alpha} \Big)^k \alpha^2 . $$
:::

::: proof
Cho $L = \ln(1/\alpha) \ge k/2$, và cho $0 < \rho \le 1$. Theo @prop:nstb-stability và @prop:hypc-small-set,
$$ \rho^k \, W^{\le k}[1_A] \le \sum_{\lvert S \rvert \le k} \rho^{\lvert S \rvert} \hat{1}_A(S)^2 \le \operatorname{Stab}_\rho[1_A] \le \alpha^{2/(1 + \rho)} \le \alpha^{2 (1 - \rho)} , $$
vì $1/(1 + \rho) \ge 1 - \rho$ và $\alpha \le 1$. Vậy $W^{\le k}[1_A] \le \alpha^2 \exp(k \ln(1/\rho) + 2 \rho L)$. Lấy $\rho = k/(2L) \le 1$. Khi đó số mũ là $k \ln(2L/k) + k$, và $\alpha^2 \exp(k \ln(2L/k) + k) = (2 e L/k)^k \alpha^2$.
:::

Đây là **bất đẳng thức mức k**. Với mỗi $A$, tổng trọng lượng là $\sum_S \hat{1}_A(S)^2 = \alpha$, lớn hơn nhiều so với $\alpha^2$ khi $\alpha$ nhỏ. Bất đẳng thức nói rằng các mức không quá $k$ chỉ mang $\alpha^2$ nhân với một lũy thừa của $\ln(1/\alpha)$. Với $k = 1$, nó cho $W^1[1_A] \le 2e \, \alpha^2 \ln(1/\alpha)$. Hằng số tốt nhất ở đó là $2$ thay cho $2e$ (@exr:hypc-level-one-sharp), và theo [@odonnell2014, Section 5.4], các quả cầu Hamming cho thấy không thể hạ $2$ xuống được.

@fig:hypc-levels dùng các quả cầu trên $101$ bit. Với $t = 21$, một chương trình cho $\alpha \approx 0.0230$ và $W^1[1_A] \approx 0.00297$, cận $2e \alpha^2 \ln(1/\alpha) \approx 0.0109$, và $2 \alpha^2 \ln(1/\alpha) \approx 0.00400$. Với $t = 1$, khi $A$ là tập mà trên đó hàm đa số bằng $1$, ta có $W^1[1_A] = \frac{1}{4} W^1[\mathrm{Maj}_{101}] \approx 0.160$.

::: figure fig:hypc-levels {fig=d9-hypc-levels width=0.85}
Trọng lượng $W^1[1_A]$ của các quả cầu Hamming $A = \{x : x_1 + \dots + x_{101} \ge t\}$, với $t = 1, 5, 9, \dots, 41$ (các chấm), theo $\alpha = \mu(A)$, trên các thang lôgarit. Đường cong nét đứt là cận $2e \, \alpha^2 \ln(1/\alpha)$ của @prop:hypc-level-k với $k = 1$. Đường cong nét liền là $2 \alpha^2 \ln(1/\alpha)$. Khi $\alpha$ nhỏ đi, các chấm tiến gần hơn tới đường cong nét liền.
:::

::: check chk:hypc-consequences

1. Dùng phần 1 của @prop:hypc-norms để chặn $\mathbb{E}[f^6]$ với $f$ bậc $2$ và $\mathbb{E}[f^2] = 1$.
2. Tính $\Pr[x \in A, \ y \in A]$ với hình lập phương con $A = \{x_1 = x_2 = 1\}$ và $\rho = \frac{1}{2}$, và so sánh nó với $\alpha^{2/(1 + \rho)}$.
3. Tại sao chứng minh của @prop:hypc-level-k cần $\alpha \le e^{-k/2}$?
:::
