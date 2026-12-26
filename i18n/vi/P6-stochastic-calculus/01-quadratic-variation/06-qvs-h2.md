---
title: Các martingale bị chặn trong L²
source: content/P6-stochastic-calculus/01-quadratic-variation/06-qvs-h2.md
source_hash: "fd0ec92f"
translator: agent
reviewed_by: ""
---

Chương 2 dựng tích phân ngẫu nhiên như một phép đẳng cự vào một không gian các martingale. Mục này làm cho không gian đó thành một không gian Hilbert và tính chuẩn của nó bằng móc.

Cho $M$ là một martingale liên tục với $\sup_t \mathbb{E}[M_t^2] < \infty$. Vì $\mathbb{E}[M_t^+] \le (\mathbb{E}[M_t^2])^{1/2}$, @prop:ctm-convergence cho một giới hạn $M_\infty = \lim_{t \to \infty} M_t$ hầu chắc chắn. Bất đẳng thức Doob (@prop:ctm-doob) cho $\mathbb{E}[\sup_{s \le t} M_s^2] \le 4 \, \mathbb{E}[M_t^2]$, và theo định lý hội tụ đơn điệu
$$ \mathbb{E}\Big[\sup_{t \ge 0} M_t^2\Big] \le 4 \sup_t \mathbb{E}[M_t^2] < \infty . $$ {#eq:qvs-doob-infinity}
Vậy $M_t \to M_\infty$ cả trong $L^2$, theo định lý hội tụ bị trội, và $M_t = \mathbb{E}[M_\infty \mid \mathcal{F}_t]$, vì kỳ vọng có điều kiện liên tục trên $L^2$. Do $M^2$ là một martingale dưới, $\mathbb{E}[M_t^2]$ tăng tới $\mathbb{E}[M_\infty^2]$.

::: definition def:qvs-h2 (Các martingale bị chặn trong L²)
**Không gian các martingale bị chặn trong L²** là không gian $\mathbb{H}^2$ gồm các martingale liên tục $M$ với $M_0 = 0$ và $\sup_t \mathbb{E}[M_t^2] < \infty$, với tích trong và chuẩn
$$ (M, N)_{\mathbb{H}^2} = \mathbb{E}[M_\infty N_\infty] , \qquad \lVert M \rVert_{\mathbb{H}^2} = \big(\mathbb{E}[M_\infty^2]\big)^{1/2} . $$ {#eq:qvs-h2-norm}
:::

Nếu $\lVert M \rVert_{\mathbb{H}^2} = 0$, thì $M_t = \mathbb{E}[M_\infty \mid \mathcal{F}_t] = 0$ với mỗi $t$, và $M = 0$ do tính liên tục. Vậy @eq:qvs-h2-norm là một tích trong.

::: theorem thm:qvs-h2-complete (Không gian này đầy đủ)
$\mathbb{H}^2$ là một không gian Hilbert.
:::

::: proof
Cho $(M^n)$ là một dãy Cauchy trong $\mathbb{H}^2$. Theo @eq:qvs-doob-infinity áp dụng cho $M^n - M^m$,
$$ \mathbb{E}\Big[\sup_t \lvert M^n_t - M^m_t \rvert^2\Big] \le 4 \, \lVert M^n - M^m \rVert_{\mathbb{H}^2}^2 \to 0 . $$
Như trong Bước 1 của chứng minh @thm:qvs-bracket, một dãy con $M^{n_k}$ hầu chắc chắn hội tụ đều trên $[0, \infty)$ tới một quá trình thích nghi liên tục $M$ với $M_0 = 0$, và theo bổ đề Fatou $\mathbb{E}[\sup_t \lvert M^n_t - M_t \rvert^2] \to 0$ khi $n \to \infty$. Do đó $M^n_t \to M_t$ trong $L^2$ với mỗi $t$. Qua giới hạn trong $\mathbb{E}[M^n_t \mid \mathcal{F}_s] = M^n_s$, ta thấy $M$ là một martingale. Vì $\sup_t \lvert M_t \rvert \le \sup_t \lvert M_t - M^n_t \rvert + \sup_t \lvert M^n_t \rvert$, và vế phải thuộc $L^2$, $M$ bị chặn trong $L^2$, nên $M \in \mathbb{H}^2$. Cuối cùng, $M^n_\infty - M_\infty = \lim_t (M^n_t - M_t)$, nên
$$ \lVert M^n - M \rVert_{\mathbb{H}^2}^2 \le \mathbb{E}\Big[\sup_t \lvert M^n_t - M_t \rvert^2\Big] \to 0 . $$
:::

Chuẩn của $\mathbb{H}^2$ là độ lớn của giá trị cuối. Mệnh đề tiếp theo đọc nó từ móc, và Chương 2 tính nó theo cách này.

::: proposition prop:qvs-h2-bracket (Chuẩn và móc)
Cho $M$ là một martingale địa phương liên tục với $M_0 \in L^2$. Khi đó $M$ là một martingale bị chặn trong $L^2$ khi và chỉ khi $\mathbb{E}[\langle M \rangle_\infty] < \infty$. Trong trường hợp đó $M - M_0 \in \mathbb{H}^2$, $\mathbb{E}[M_t^2] = \mathbb{E}[M_0^2] + \mathbb{E}[\langle M \rangle_t]$ với mỗi $t$, và
$$ \mathbb{E}[M_\infty^2] = \mathbb{E}[M_0^2] + \mathbb{E}[\langle M \rangle_\infty] . $$ {#eq:qvs-h2-bracket}
:::

::: proof
Cho $N = M - M_0$, và cho $T_n$ là các thời điểm của @lem:qvs-reduce. Theo phần 3 của @thm:qvs-bracket và nhận xét sau chứng minh của nó, $(N^{T_n})^2 - \langle M \rangle^{T_n}$ là một martingale có giá trị ban đầu $0$, nên
$$ \mathbb{E}\big[N_{T_n \wedge t}^2\big] = \mathbb{E}\big[\langle M \rangle_{T_n \wedge t}\big] . $$ {#eq:qvs-stopped-energy}
Cho $\mathbb{E}[\langle M \rangle_\infty] < \infty$. Bất đẳng thức Doob cho martingale $N^{T_n}$ và @eq:qvs-stopped-energy cho $\mathbb{E}[\sup_{s \le t} N_{T_n \wedge s}^2] \le 4 \, \mathbb{E}[\langle M \rangle_\infty]$. Cho $n \to \infty$ rồi $t \to \infty$, theo định lý hội tụ đơn điệu, $Y = \sup_s \lvert N_s \rvert$ thuộc $L^2$. Bây giờ $\mathbb{E}[N_{T_n \wedge t} \mid \mathcal{F}_s] = N_{T_n \wedge s}$, và mọi biến này đều bị chặn bởi $Y$, nên định lý hội tụ bị trội có điều kiện (@prop:cexp-convergence) làm cho $N$ thành một martingale. Nó bị chặn trong $L^2$ nhờ $Y$, nên $N \in \mathbb{H}^2$. Trong @eq:qvs-stopped-energy, vế trái dần tới $\mathbb{E}[N_t^2]$ theo định lý hội tụ bị trội và vế phải dần tới $\mathbb{E}[\langle M \rangle_t]$ theo định lý hội tụ đơn điệu.

Ngược lại, cho $M$ là một martingale bị chặn trong $L^2$. Khi đó $N$ cũng vậy, và theo định lý dừng tùy chọn $N_{T_n \wedge t} = \mathbb{E}[N_t \mid \mathcal{F}_{T_n \wedge t}]$, nên bất đẳng thức Jensen có điều kiện và @eq:qvs-stopped-energy cho $\mathbb{E}[\langle M \rangle_{T_n \wedge t}] \le \mathbb{E}[N_t^2] \le \sup_s \mathbb{E}[N_s^2]$. Theo định lý hội tụ đơn điệu $\mathbb{E}[\langle M \rangle_\infty] < \infty$.

Trong cả hai trường hợp $\mathbb{E}[N_t^2] = \mathbb{E}[\langle M \rangle_t]$. Vì $\mathbb{E}[M_0 N_t] = \mathbb{E}\big[M_0 \, \mathbb{E}[N_t \mid \mathcal{F}_0]\big] = 0$, ta được $\mathbb{E}[M_t^2] = \mathbb{E}[M_0^2] + \mathbb{E}[\langle M \rangle_t]$, và @eq:qvs-h2-bracket suy ra khi $t \to \infty$.
:::

Với $M \in \mathbb{H}^2$, đẳng thức này là $\lVert M \rVert_{\mathbb{H}^2}^2 = \mathbb{E}[\langle M \rangle_\infty]$. Một chuyển động Brown không thuộc $\mathbb{H}^2$, vì $\mathbb{E}[B_t^2] = t$ không bị chặn, nhưng một chuyển động Brown dừng thì có thể.

::: example ex:qvs-exit-h2 (Chuyển động Brown dừng tại thời điểm thoát)
Cho $\tau = \inf\{t \ge 0 : \lvert B_t \rvert = 1\}$ là thời điểm thoát khỏi $(-1, 1)$, một thời điểm dừng theo @prop:ctm-hitting-times. Theo @lem:qvs-stopped, $B^\tau$ là một martingale liên tục, và nó bị chặn bởi $1$, nên $B^\tau \in \mathbb{H}^2$. Ngoài ra $(B^2 - t)^\tau = (B^\tau)^2 - \tau \wedge t$ là một martingale, nên do tính duy nhất trong @thm:qvs-bracket
$$ \langle B^\tau \rangle_t = \tau \wedge t , \qquad \langle B^\tau \rangle_\infty = \tau . $$
Theo @prop:qvs-h2-bracket, $\mathbb{E}[\tau \wedge t] = \mathbb{E}[B_{\tau \wedge t}^2] \le 1$, nên $\mathbb{E}[\tau] \le 1$ theo định lý hội tụ đơn điệu và $\tau < \infty$ hầu chắc chắn. Khi đó $\lvert B_\tau \rvert = 1$, và @eq:qvs-h2-bracket cho
$$ \mathbb{E}[\langle B^\tau \rangle_\infty] = \mathbb{E}[\tau] = \mathbb{E}[B_\tau^2] = 1 , $$
nên $\lVert B^\tau \rVert_{\mathbb{H}^2} = 1$. Đây là thời gian thoát trung bình $1$ mà chương trình của P4, Chương 12 đã tìm ra bằng mô phỏng với $a = b = 1$ (@alg:ctm-exit).
:::

::: check chk:qvs-h2
1. Quá trình $(B_{t \wedge 1})_{t \ge 0}$, một chuyển động Brown dừng tại thời điểm $1$, có thuộc $\mathbb{H}^2$ không? Nếu có, hãy tìm chuẩn của nó.
2. Cho $\tau_a$ là thời điểm thoát khỏi $(-a, a)$. Hãy tìm $\mathbb{E}[\tau_a]$ và $\lVert B^{\tau_a} \rVert_{\mathbb{H}^2}$.
:::
