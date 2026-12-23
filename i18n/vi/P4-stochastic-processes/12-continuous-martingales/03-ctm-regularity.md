---
title: "Tính chính quy và các bất đẳng thức"
source: content/P4-stochastic-processes/12-continuous-martingales/03-ctm-regularity.md
source_hash: "638bd0d8"
translator: agent
reviewed_by: ""
---

Một quá trình liên tục phải trên $[0, T]$ được xác định bởi các giá trị của nó trên một tập đếm được trù mật. Vì vậy các bất đẳng thức của P3 chuyển sang thời gian liên tục bằng cách lấy giới hạn.

::: proposition prop:ctm-doob (Các bất đẳng thức Doob) {lean="none: Mathlib chỉ có maximal_ineq cho thời gian rời rạc, và phép chuyển sang quỹ đạo liên tục phải là dài"}
Cho $T > 0$.

1. Cho $X$ là một martingale dưới, và cho mọi quỹ đạo của nó liên tục phải. Khi đó $\lambda \, \mathbb{P}\big(\sup_{t \le T} X_t \ge \lambda\big) \le \mathbb{E}[X_T^+]$ với $\lambda > 0$.
2. Cho $M$ là một martingale, và cho mọi quỹ đạo của nó liên tục phải. Khi đó với $p > 1$
$$ \big\lVert \sup_{t \le T} \lvert M_t \rvert \big\rVert_p \le \frac{p}{p - 1} \, \lVert M_T \rVert_p . $$ {#eq:ctm-doob-lp}
:::

::: proof
Đặt $D_n = \{k 2^{-n} T : 0 \le k \le 2^n\}$. Do tính liên tục phải, cận trên đúng trên $[0, T]$ là cận trên đúng trên $\bigcup_n D_n$, và nó là giới hạn tăng của các cực đại trên $D_n$. Nói riêng, nó đo được. Các giá trị trên $D_n$ tạo thành một martingale dưới trong thời gian rời rạc.

1. Với $0 < \nu < \lambda$, các biến cố $\{\max_{D_n} X > \nu\}$ tăng tới $\{\sup X > \nu\}$. Vậy $\nu \, \mathbb{P}(\sup X > \nu) \le \mathbb{E}[X_T^+]$ theo @thm:mart-doob-maximal. Cho $\nu \uparrow \lambda$.
2. Nếu $\lVert M_T \rVert_p = \infty$ thì không có gì phải chứng minh. Nếu không, dùng @thm:mart-doob-lp trên $D_n$, và định lý hội tụ đơn điệu.
:::

::: example ex:ctm-exponential-bound (Một cận mũ)
Cho $a, t, \theta > 0$. Quá trình $e^{\theta B_s - \theta^2 s/2}$ là một martingale, nên $e^{\theta B_s}$ là một martingale dưới với trung bình $e^{\theta^2 s/2}$. Theo phần 1 với $\lambda = e^{\theta a}$, $\mathbb{P}(\max_{s \le t} B_s \ge a) \le e^{-\theta a + \theta^2 t/2}$. Lựa chọn tốt nhất là $\theta = \frac at$:
$$ \mathbb{P}\Big(\max_{s \le t} B_s \ge a\Big) \le e^{-a^2/(2t)} . $$
Với $a = 2$ và $t = 1$, cận này là $0.1353$. @cor:ctm-maximum cho giá trị chính xác $0.0455$. Cận này có số mũ đúng, và chứng minh của nó không cần tính đối xứng. Vì vậy nó cũng dùng được cho các quá trình khác có một martingale mũ.
:::

::: proposition prop:ctm-convergence (Sự hội tụ) {lean="none: chứng minh cần cận số lần vượt lên trên các thời điểm nhị phân, mà Lean chưa có"}
Cho $X$ là một martingale dưới, cho mọi quỹ đạo của nó liên tục phải, và cho $\sup_t \mathbb{E}[X_t^+] < \infty$. Khi đó $X_t$ hội tụ hầu chắc chắn khi $t \to \infty$ tới một biến khả tích $X_\infty$. Nếu $M$ là một martingale khả tích đều và mọi quỹ đạo của nó liên tục phải, thì ta còn có $M_t \to M_\infty$ trong $L^1$, và $M_t = \mathbb{E}[M_\infty \mid \mathcal{F}_t]$ hầu chắc chắn với mỗi $t$.
:::

::: proof
Cho $a < b$ hữu tỉ. Gọi $U_n$ là số lần vượt lên khoảng $[a, b]$ của $X$ tại các thời điểm $k 2^{-n} \le n$. Theo @thm:mconv-upcrossing, $(b - a) \mathbb{E}[U_n] \le \sup_t \mathbb{E}[X_t^+] + \lvert a \rvert$. Các $U_n$ tăng, nên $U = \lim_n U_n$ có trung bình hữu hạn và hữu hạn hầu chắc chắn. Giả sử $\liminf_t X_t < a < b < \limsup_t X_t$. Khi đó, do tính liên tục phải, tại các thời điểm nhị phân quỹ đạo lần lượt ở dưới $a$ rồi ở trên $b$ vô hạn lần, nên $U = \infty$. Hợp theo các cặp $a < b$ là một biến cố không đáng kể, và ở ngoài nó $X_t$ có một giới hạn trong $[-\infty, \infty]$. Theo bổ đề Fatou, $\mathbb{E} \lvert X_\infty \rvert \le \sup_t \mathbb{E} \lvert X_t \rvert \le 2 \sup_t \mathbb{E}[X_t^+] - \mathbb{E}[X_0] < \infty$.

Đối với $M$, theo @thm:mconv-ui, ta có $M_n \to M_\infty$ trong $L^1$ dọc theo các số nguyên. Với $n \ge t$ ta có $M_t = \mathbb{E}[M_n \mid \mathcal{F}_t]$, và $n \to \infty$ cho $M_t = \mathbb{E}[M_\infty \mid \mathcal{F}_t]$. Vậy với $t \ge n$ ta có $\mathbb{E} \lvert M_t - M_n \rvert = \mathbb{E} \big\lvert \mathbb{E}[M_\infty - M_n \mid \mathcal{F}_t] \big\rvert \le \mathbb{E} \lvert M_\infty - M_n \rvert$, và $M_t \to M_\infty$ trong $L^1$.
:::

Cả hai kết quả đều cần quỹ đạo liên tục phải. Với các bất đẳng thức, @ex:ctm-bad-version cho thấy điều này. Với sự hội tụ, lấy $U$ của ví dụ đó, và đặt $M_t = 1$ nếu $t - U$ là một trong các số $0, 1, 2, \ldots$ và $M_t = 0$ trong trường hợp ngược lại. Lần này cũng vậy, $M_t = 0$ hầu chắc chắn với mỗi $t$, nhưng không quỹ đạo nào hội tụ. Định lý tiếp theo nói rằng ta có thể có được các quỹ đạo tốt. Hai quá trình $M$ và $N$ là bản sửa đổi của nhau nếu $\mathbb{P}(M_t = N_t) = 1$ với mỗi $t$ (@def:bmc-modification).

::: theorem thm:ctm-cadlag (Bản sửa đổi càdlàg) {lean="none: bản sửa đổi càdlàg cần cận số lần vượt lên và các điều kiện thông thường, mà Lean chưa có"}
Cho bộ lọc thỏa mãn các điều kiện thông thường, và cho $M$ là một martingale. Khi đó $M$ có một bản sửa đổi $N$ là một martingale và có mọi quỹ đạo đều càdlàg.
:::

::: proof
Gọi $D$ là tập các số hữu tỉ nhị phân $k 2^{-n} \ge 0$.

*Các giới hạn tồn tại.* Cho $T \in \{1, 2, \ldots\}$, và cho $a < b$ hữu tỉ. Trên các thời điểm $k 2^{-n} \le T$, số lần vượt lên trung bình của khoảng $[a, b]$ nhiều nhất là $(\mathbb{E} \lvert M_T \rvert + \lvert a \rvert)/(b - a)$, và $\lambda \, \mathbb{P}(\max \lvert M \rvert \ge \lambda) \le \mathbb{E} \lvert M_T \rvert$ theo @thm:mart-doob-maximal cho $\lvert M \rvert$. Cho $n \to \infty$. Ở ngoài một biến cố không đáng kể $\Lambda$, với mọi $T$, $a$ và $b$, các giá trị trên $D \cap [0, T]$ bị chặn và chỉ vượt lên khoảng $[a, b]$ hữu hạn lần. Lấy một quỹ đạo ở ngoài $\Lambda$. Nếu $M_q$ không có giới hạn khi $q \downarrow t$ trong $D$, thì có các số hữu tỉ $a < b$ nằm giữa giới hạn dưới và giới hạn trên, và có vô hạn lần vượt lên. Điều tương tự đúng khi $q \uparrow t$. Vậy với mọi $t$, các giới hạn $M_{t+} = \lim_{q \downarrow t, \, q \in D, \, q > t} M_q$ và $M_{t-}$ (với $t > 0$) tồn tại và hữu hạn.

*Quá trình.* Đặt $N_t = M_{t+}$ ở ngoài $\Lambda$ và $N_t = 0$ trên $\Lambda$. Nếu $\lvert M_q - N_t \rvert \le \varepsilon$ với mọi $q \in D \cap (t, t + \delta)$, thì $\lvert N_s - N_t \rvert \le \varepsilon$ với $s \in [t, t + \delta)$. Vậy $N$ liên tục phải, và tương tự, các giới hạn bên trái của nó là $M_{t-}$. Biến cố không đáng kể $\Lambda$ thuộc $\mathcal{F}_0$. Vậy $N_t$ là $\mathcal{F}_s$-đo được với mỗi $s > t$, và nó là $\mathcal{F}_t$-đo được do bộ lọc liên tục phải.

*Bản sửa đổi.* Cho $q_n \in D$ giảm dần tới $t$, với $t < q_n \le T$. Các biến $M_{q_n} = \mathbb{E}[M_T \mid \mathcal{F}_{q_n}]$ khả tích đều theo @prop:mconv-cexp-ui, và chúng hội tụ tới $N_t$ hầu chắc chắn. Theo @thm:mct-vitali, chúng hội tụ trong $L^1$. Với $A \in \mathcal{F}_t$ ta có $\mathbb{E}[M_{q_n} ; A] = \mathbb{E}[M_t ; A]$, nên $\mathbb{E}[N_t ; A] = \mathbb{E}[M_t ; A]$. Cả hai biến đều $\mathcal{F}_t$-đo được, nên $N_t = M_t$ hầu chắc chắn. Khi đó $N$ cũng là một martingale.
:::

Chứng minh cho thấy rằng $M_t = \mathbb{E}[M_{t+} \mid \mathcal{F}_t]$ với mỗi bộ lọc. Tính liên tục phải của bộ lọc loại bỏ kỳ vọng có điều kiện này.

::: example ex:ctm-no-version (Một bước nhảy mà không bản sửa đổi nào loại bỏ được)
Cho $\xi = \pm 1$ với xác suất $\frac12$ mỗi giá trị. Cho $\mathcal{F}_t$ chứa các biến cố có xác suất $0$ và $1$ khi $t \le 1$, và chứa mọi biến cố khi $t > 1$. Quá trình $M_t = \xi \mathbf{1}_{\{t > 1\}}$ là một martingale. Một bản sửa đổi liên tục phải $N$ sẽ có $N_1 = \lim_n N_{1 + 1/n} = \xi$ hầu chắc chắn, nhưng $N_1 = M_1 = 0$ hầu chắc chắn. Vậy không có bản sửa đổi nào như thế. Bộ lọc này không liên tục phải tại $1$.
:::

::: check chk:ctm-regularity
1. Vì sao @prop:ctm-doob không đúng với quá trình của @ex:ctm-bad-version? Hãy nêu bước của chứng minh bị hỏng.
2. Chứng minh của @thm:ctm-cadlag dùng ở đâu điều kiện $\mathcal{F}_0$ chứa các tập có độ đo không?
3. Cho $\lvert M_t \rvert \le 1$ với mọi $t$, với các quỹ đạo liên tục phải. Khi đó $M_t$ có hội tụ hầu chắc chắn không, và có hội tụ trong $L^1$ không?
:::
