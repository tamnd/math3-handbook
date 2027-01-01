---
title: "Co giãn trong số chiều cao"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/08-mhgs-scaling.md
source_hash: "8fbc0500"
translator: agent
reviewed_by: ""
---

Trong số chiều $d$, ta có thể tính bước tốt nhất của Metropolis bước ngẫu nhiên cho một mục tiêu chuẩn. Cho $\pi = \mathcal{N}(0, I_d)$ và đề xuất $Y = x + (\ell / \sqrt{d}) Z$, với $Z \sim \mathcal{N}(0, I_d)$ và một bước đã co giãn $\ell > 0$. Cho $a_d(\ell) = \mathbb{E}[\alpha(X, Y)]$ với $X \sim \pi$, tức là tỉ lệ chấp nhận trung bình của xích dừng.

::: proposition prop:mhgs-gaussian-acceptance (Tỉ lệ chấp nhận trong số chiều cao) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
Cho $R \sim \chi^2_d$. Với mọi $d \ge 1$ và $\ell > 0$,
$$ \begin{aligned} a_d(\ell) &= \mathbb{E}\Bigl[ 2 \Phi\Bigl( -\frac{\ell}{2} \sqrt{R / d} \Bigr) \Bigr] , \\ \bigl| a_d(\ell) - 2 \Phi(-\ell / 2) \bigr| &\le \frac{\ell}{\sqrt{2\pi}} \sqrt{\frac{2}{d}} . \end{aligned} $$ {#eq:mhgs-acceptance-limit}
Nói riêng, $a_d(\ell) \to 2 \Phi(-\ell / 2)$ khi $d \to \infty$.
:::

::: proof
*Một đẳng thức Gauss.* Cho $W \sim N(-v/2, v)$ với $v > 0$. Ta khẳng định rằng $\mathbb{E} \min(1, e^W) = 2 \Phi(-\sqrt{v}/2)$. Trước hết, $\mathbb{P}(W > 0) = \Phi(-\sqrt{v}/2)$. Tiếp theo, $e^w$ nhân với mật độ của $W$ là
$$ \frac{1}{\sqrt{2 \pi v}} \exp\Bigl( w - \frac{(w + v/2)^2}{2v} \Bigr) = \frac{1}{\sqrt{2 \pi v}} \exp\Bigl( -\frac{(w - v/2)^2}{2v} \Bigr) , $$
tức là mật độ của $N(v/2, v)$. Vậy $\mathbb{E}[e^W ; W \le 0]$ là khối lượng của $(-\infty, 0]$ dưới $N(v/2, v)$, và khối lượng này bằng $\Phi(-\sqrt{v}/2)$. Tổng là $2 \Phi(-\sqrt{v}/2)$.

*Tỉ lệ chấp nhận.* Cho $h = \ell / \sqrt{d}$. Đề xuất là đối xứng, nên $\alpha(X, Y) = \min(1, e^{W})$ với
$$ W = \log \frac{\pi(Y)}{\pi(X)} = \frac{|X|^2 - |X + hZ|^2}{2} = -h \langle X, Z \rangle - \frac{h^2 |Z|^2}{2} . $$
Khi biết $Z$, biến $\langle X, Z \rangle$ có phân phối $N(0, |Z|^2)$, vì $X$ và $Z$ độc lập. Vậy khi biết $Z$, $W \sim N(-v/2, v)$ với $v = h^2 |Z|^2 = \ell^2 R / d$ và $R = |Z|^2 \sim \chi^2_d$. Đẳng thức trên và quy tắc tháp cho khẳng định thứ nhất, vì $R > 0$ hầu chắc chắn.

*Cận.* Hàm $s \mapsto 2 \Phi(-\ell s / 2)$ có đạo hàm với giá trị tuyệt đối không vượt quá $\ell / \sqrt{2 \pi}$. Với $s \ge 0$, $|\sqrt{s} - 1| = |s - 1| / (\sqrt{s} + 1) \le |s - 1|$. Vì $\mathbb{E} R = d$ và $\operatorname{Var} R = 2d$, bất đẳng thức Cauchy-Schwarz cho
$$ \bigl| a_d(\ell) - 2 \Phi(-\ell / 2) \bigr| \le \frac{\ell}{\sqrt{2 \pi}} \, \mathbb{E} \Bigl| \frac{R}{d} - 1 \Bigr| \le \frac{\ell}{\sqrt{2 \pi}} \sqrt{\frac{2}{d}} . $$
:::

Chương trình tính $a_d(\ell)$ bằng cầu phương theo mật độ $\chi^2_d$.

| $\ell$ | $2\Phi(-\ell/2)$ | $d = 1$ | $d = 10$ | $d = 100$ | $d = 1000$ | $\frac{\ell}{\sqrt{2\pi}}\sqrt{2/1000}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $1$ | $0.6171$ | $0.7048$ | $0.6279$ | $0.6182$ | $0.6172$ | $0.0178$ |
| $2.38$ | $0.2340$ | $0.4449$ | $0.2615$ | $0.2369$ | $0.2343$ | $0.0425$ |
| $4$ | $0.0455$ | $0.2952$ | $0.0734$ | $0.0482$ | $0.0458$ | $0.0714$ |

Sai số thực sự nhỏ hơn cận rất nhiều. Ta cho một xích trong số chiều $1000$ với $\ell = 2.38$ xuất phát từ một lần rút từ $\pi$, với hạt giống $(2026, 78)$. Trong $20000$ bước, nó chấp nhận $0.240$ số đề xuất của nó, với sai số chuẩn $0.0031$ theo phương pháp trung bình theo lô.

## Giới hạn khuếch tán

Bước $\ell / \sqrt{d}$ dời mỗi tọa độ khoảng $\ell / \sqrt{d}$, nên một tọa độ cần khoảng $d$ bước để đi qua phần chính của $\pi$. Roberts, Gelman và Gilks đã làm cho điều này chính xác.

::: theorem thm:mhgs-optimal-scaling (Co giãn tối ưu) {lean="none: stated without proof; Mathlib has no diffusion limits"}
Cho $f$ là một mật độ dương lớp $C^2$ trên $\mathbb{R}$ với $f'/f$ Lipschitz, $\mathbb{E}_f[(f'/f)^8] < \infty$ và $\mathbb{E}_f[(f''/f)^4] < \infty$. Cho $\pi_d = f^{\otimes d}$, và chạy Metropolis bước ngẫu nhiên với đề xuất $N(x, \ell^2/(d - 1) \, I_d)$ từ một lần rút từ $\pi_d$. Cho $U^d_t$ là tọa độ thứ nhất sau $\lfloor d t \rfloor$ bước. Khi đó $U^d$ hội tụ yếu, khi $d \to \infty$, tới khuếch tán Langevin
$$ \begin{aligned} dU_t &= \sqrt{h(\ell)} \, dB_t + h(\ell) \frac{f'(U_t)}{2 f(U_t)} \, dt , \\ h(\ell) &= 2 \ell^2 \Phi\Bigl( -\frac{\ell \sqrt{I}}{2} \Bigr) , \qquad I = \mathbb{E}_f \bigl[ (f'/f)^2 \bigr] . \end{aligned} $$
Ở đây $B$ là một chuyển động Brown và $U_0 \sim f$. Tỉ lệ chấp nhận trung bình tiến tới $a(\ell) = 2 \Phi(-\ell \sqrt{I} / 2)$.
:::

Đây là Định lý 1.1 và Hệ quả 1.2 của [@roberts1997]; ở đây ta không chứng minh nó. Giới hạn chạy với tốc độ $h(\ell)$: trong thời gian $t$, nó làm được điều mà khuếch tán với $h = 1$ làm trong thời gian $h(\ell) t$. Vậy $\ell$ tốt nhất làm cực đại $h$. Với $f = \mathcal{N}(0, 1)$, ta có $I = 1$, và giới hạn của tỉ lệ chấp nhận trùng với @prop:mhgs-gaussian-acceptance. Phép tìm kiếm lát cắt vàng cho giá trị lớn nhất tại $\hat\ell = 2.381$, với $a(\hat\ell) = 0.2338$ và $h(\hat\ell) = 1.3257$. Với một $f$ tổng quát, cho $m = \ell \sqrt{I}$. Khi đó $I h(\ell) = m^2 \cdot 2 \Phi(-m/2)$ và $a(\ell) = 2 \Phi(-m/2)$ không phụ thuộc vào $f$, nên tỉ lệ chấp nhận tốt nhất là $0.234$ với mọi $f$ như vậy (@fig:mhgs-scaling).

::: figure fig:mhgs-scaling {fig=c13-mhgs-scaling width=0.8}
Tốc độ $h = \ell^2 \cdot 2\Phi(-\ell/2)$ của giới hạn khuếch tán theo tỉ lệ chấp nhận $a = 2\Phi(-\ell/2)$, với $\ell$ từ $0$ đến $8$. Các bước ngắn hầu như đều được chấp nhận nhưng di chuyển ít; các bước dài hầu như đều bị loại bỏ. Tỉ lệ tốt nhất là $0.234$.
:::

Quy tắc “chỉnh bước cho đến khi khoảng một phần tư số đề xuất được chấp nhận” đến từ định lý này. Nó là một chỉ dẫn: định lý cần một mục tiêu dạng tích và một đề xuất bước ngẫu nhiên. Trong thực hành, người ta chỉnh bước trong một lần chạy đầu tiên rồi cố định nó, để các kết quả của chương này đúng cho phần còn lại của lần chạy. MCMC *thích nghi* liên tục thay đổi bước theo quá khứ của quỹ đạo. Khi đó quá trình không phải là một xích Markov, và nó cần các điều kiện khác để hội tụ tới $\pi$; cuốn sách này không bàn về các điều kiện đó.

::: check chk:mhgs-scaling

1. Chỉ ra rằng $a_d(\ell) \to 1$ khi $\ell \to 0$ và $a_d(\ell) \to 0$ khi $\ell \to \infty$, với $d$ cố định.
2. Một xích trong số chiều $d = 1000$ chấp nhận $0.62$ số đề xuất của nó. Bước nên tăng hay giảm, và với thừa số khoảng bao nhiêu?
:::
