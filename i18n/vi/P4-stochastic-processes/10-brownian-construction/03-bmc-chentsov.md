---
title: Định lý Kolmogorov-Chentsov
source: content/P4-stochastic-processes/10-brownian-construction/03-bmc-chentsov.md
source_hash: "8f546ec1"
translator: agent
reviewed_by: ""
---

Giả sử ta biết một quá trình tại các thời điểm nhị phân. Nếu quỹ đạo của nó ở đó liên tục đều, thì nó mở rộng thành một quỹ đạo liên tục trên mọi thời điểm. Vậy câu hỏi là các bước trên các lưới nhị phân có co lại đủ nhanh hay không, đồng thời cho mọi lưới. Một cận cho các mômen của các số gia trả lời câu hỏi này.

Nhắc lại từ N3 rằng một hàm $f$ trên một tập $A \subseteq \mathbb{R}$ là liên tục Hölder bậc $\gamma > 0$ nếu có một số $L$ với $\lvert f(t) - f(s) \rvert \le L \lvert t - s \rvert^\gamma$ với mọi $s, t \in A$. Trên một tập bị chặn, $\gamma$ càng lớn thì đòi hỏi càng mạnh. N3 lấy $\gamma \le 1$. Ta cũng cho phép $\gamma > 1$, nhưng khi đó trên một khoảng chỉ các hàm hằng có tính chất này.

::: theorem thm:bmc-kolmogorov-chentsov (Định lý Kolmogorov-Chentsov) {lean="none: Mathlib có điều kiện mômen IsKolmogorovProcess nhưng không có định lý Kolmogorov-Chentsov"}
Cho $(X_t)_{t \ge 0}$ là một quá trình thực. Giả sử có $\alpha, \beta > 0$, và với mỗi $T > 0$ có một hằng số $C_T$, sao cho
$$ \mathbb{E} \lvert X_t - X_s \rvert^\alpha \le C_T \lvert t - s \rvert^{1 + \beta} \qquad \text{với mọi } s, t \in [0, T] . $$ {#eq:bmc-moment}
Khi đó $X$ có một bản sửa đổi $\tilde X$ có mọi quỹ đạo đều liên tục. Hơn nữa, với mỗi $\gamma \in (0, \beta/\alpha)$ và mỗi $T > 0$, mọi quỹ đạo của $\tilde X$ đều liên tục Hölder bậc $\gamma$ trên $[0, T]$.
:::

Đây là **định lý Kolmogorov-Chentsov**. Hằng số Hölder $L$ phụ thuộc vào quỹ đạo, vào $\gamma$ và vào $T$.

Số mũ gồm hai phần. Trong $[0, 1]$ có $2^n$ bước độ dài $2^{-n}$, và bước lớn nhất trong số đó bị chặn bởi tổng của tất cả. Số $1$ trong $1 + \beta$ trả giá cho số bước này, còn $\beta$ là phần còn lại dành cho độ trơn.

@fig:bmc-dyadic vẽ ý tưởng của chứng minh. Để so sánh hai thời điểm nhị phân $s < t$, ta bắt đầu ở thang mà tại đó chúng kề nhau rồi đi xuống các thang mịn hơn. Mỗi thang thêm nhiều nhất một bước ở mỗi phía.

::: figure fig:bmc-dyadic {fig=p4-bmc-dyadic width=1.0}
Chuỗi nối giữa hai thời điểm nhị phân $s = \frac{15}{64}$ và $t = \frac{21}{64}$. Mỗi hàng là một lưới $D_n$ với bước lưới $2^{-n}$. Hai chuỗi bắt đầu tại hai điểm kề nhau $s_3 = \frac18$ và $t_3 = \frac14$ của $D_3$ và đến $s$ và $t$ ở mức $6$. Giữa hai hàng, một chuỗi đứng yên hoặc dịch đi một bước của lưới mịn hơn.
:::

::: proof
Cho $D_n = \{k 2^{-n} : k = 0, 1, 2, \ldots\}$ và $D = \bigcup_n D_n$. Cố định một số nguyên $N \ge 1$, và cho
$$ M_n = \max_{0 \le k < N 2^n} \big\lvert X_{(k+1) 2^{-n}} - X_{k 2^{-n}} \big\rvert $$
là bước lớn nhất của lưới $D_n$ trong $[0, N]$.

*Bước 1: các bước co lại.* Cực đại của các số không âm không vượt quá tổng của chúng. Vậy theo @eq:bmc-moment với $T = N$,
$$ \mathbb{E}[M_n^\alpha] \le \sum_{k < N 2^n} \mathbb{E} \big\lvert X_{(k+1) 2^{-n}} - X_{k 2^{-n}} \big\rvert^\alpha \le N 2^n \, C_N \, 2^{-n(1 + \beta)} = N C_N 2^{-n \beta} . $$ {#eq:bmc-max-step}
Cho $0 < \gamma < \beta/\alpha$. Theo định lý hội tụ đơn điệu, $\mathbb{E} \sum_n (2^{n \gamma} M_n)^\alpha \le N C_N \sum_n 2^{-n(\beta - \alpha \gamma)} < \infty$. Vậy tổng này hữu hạn hầu chắc chắn, và khi đó
$$ K = \sup_n 2^{n \gamma} M_n < \infty \quad \text{hầu chắc chắn} . $$ {#eq:bmc-steps}

*Bước 2: xâu chuỗi.* Cho $K(\omega) < \infty$, và cho $s < t$ là các điểm của $D \cap [0, N]$ với $t - s < 1$. Chọn $m \ge 0$ với $2^{-(m+1)} \le t - s < 2^{-m}$. Với $n \ge m$, cho $s_n$ là điểm lớn nhất của $D_n$ với $s_n \le s$, và định nghĩa $t_n$ theo cùng cách. Khi đó $s_m$ và $t_m$ bằng nhau hoặc kề nhau trong $D_m$, vì $t - s < 2^{-m}$. Hiệu $s_{n+1} - s_n$ bằng $0$ hoặc $2^{-(n+1)}$, nên $\lvert X_{s_{n+1}} - X_{s_n} \rvert \le M_{n+1}$, và điều tương tự đúng cho $t$. Vì $s, t \in D$, ta có $s_n = s$ và $t_n = t$ với mọi $n$ đủ lớn. Bất đẳng thức tam giác dọc theo chuỗi từ $s$ đến $s_m$, đến $t_m$ rồi đến $t$ cho
$$ \lvert X_t - X_s \rvert \le M_m + 2 \sum_{n > m} M_n \le 2 K \sum_{n \ge m} 2^{-n \gamma} = \frac{2K}{1 - 2^{-\gamma}} \, 2^{-m \gamma} \le \frac{2^{1 + \gamma} K}{1 - 2^{-\gamma}} \, (t - s)^\gamma . $$ {#eq:bmc-chain}
Ở bước cuối, $2^{-m} \le 2 (t - s)$. Nếu $t - s \ge 1$, cắt $[s, t]$ tại các điểm $s + \frac12, s + 1, \ldots$ thành nhiều nhất $2N$ mảnh rồi cộng các cận của các mảnh. Vậy $X$ liên tục Hölder bậc $\gamma$ trên $D \cap [0, N]$.

*Bước 3: bản sửa đổi.* Cho $\Omega_0$ là tập mọi $\omega$ sao cho với mỗi số nguyên $N \ge 1$ và mỗi số hữu tỉ $\gamma \in (0, \beta/\alpha)$, các thương $\lvert X_t - X_s \rvert / \lvert t - s \rvert^\gamma$ bị chặn trên các cặp $s \ne t$ trong $D \cap [0, N]$. Đây là đếm được điều kiện trên đếm được biến. Vậy $\Omega_0$ là một biến cố, và $\mathbb{P}(\Omega_0) = 1$ theo hai bước đầu.

Với $\omega \in \Omega_0$, quỹ đạo trên $D \cap [0, N]$ liên tục đều với mỗi $N$. Vậy theo @thm:cmpl-extension, nó có một mở rộng liên tục duy nhất $t \mapsto \tilde X_t(\omega)$ lên $[0, \infty)$. Với $\omega \notin \Omega_0$, đặt $\tilde X_t(\omega) = 0$ với mọi $t$. Các cận cho các thương được bảo toàn khi qua giới hạn, và một cận cho một bậc trên $[0, N]$ cho một cận cho mỗi bậc nhỏ hơn. Vậy mọi quỹ đạo của $\tilde X$ có các tính chất đã nêu. Cho $\tau_n(t)$ là điểm lớn nhất của $D_n$ trong $[0, t]$. Khi đó $\tilde X_t = \lim_n X_{\tau_n(t)} \mathbf{1}_{\Omega_0}$ là một giới hạn của các biến ngẫu nhiên, nên $\tilde X_t$ là một biến ngẫu nhiên.

*Bước 4: đây là một bản sửa đổi.* Cố định $t$. Theo bất đẳng thức Markov và @eq:bmc-moment, với $\varepsilon > 0$ và $T \ge t$,
$$ \mathbb{P}\big(\lvert X_{\tau_n(t)} - X_t \rvert > \varepsilon\big) \le \varepsilon^{-\alpha} \, C_T \, 2^{-n (1 + \beta)} \to 0 . $$
Vậy $X_{\tau_n(t)} \to X_t$ theo xác suất, và $X_{\tau_n(t)} \to \tilde X_t$ hầu chắc chắn. Giới hạn theo xác suất là duy nhất nếu bỏ qua các tập có độ đo không, do đó $\tilde X_t = X_t$ hầu chắc chắn.
:::

Chứng minh sửa $X_t$ trên một tập có độ đo không phụ thuộc vào $t$. Điều này được phép, vì Bước 4 chỉ xét một thời điểm cố định. Chứng minh cũng chỉ ra những giá trị nào quan trọng: $\tilde X$ chỉ phụ thuộc vào $X$ tại các thời điểm nhị phân.

::: example ex:bmc-poisson-fails (Số mũ 1 là không đủ)
Cho $N$ là một quá trình Poisson cường độ $1$. Với $\lvert t - s \rvert \le 1$ và mỗi $\alpha > 0$, ta có $\mathbb{E} \lvert N_t - N_s \rvert^\alpha \le c_\alpha \lvert t - s \rvert$ với $c_\alpha = \sum_{k \ge 1} k^\alpha / k!$, vì $\mathbb{P}(N_h = k) \le h^k / k! \le h / k!$ với $h \le 1$ và $k \ge 1$. Với $\lvert t - s \rvert > 1$, vế trái bị chặn trên $[0, T]$. Vậy @eq:bmc-moment đúng với $\beta = 0$, với mọi $\alpha$. Nhưng không bản sửa đổi nào của $N$ có quỹ đạo liên tục. Một bản sửa đổi liên tục sẽ không phân biệt được với $N$ theo @prop:bmc-indistinguishable, mà các quỹ đạo của $N$ có bước nhảy. Vậy không thể bỏ điều kiện $\beta > 0$.
:::

::: remark rem:bmc-metric (Các không gian trạng thái khác)
Chứng minh chỉ dùng bất đẳng thức tam giác và tính đầy đủ của $\mathbb{R}$. Nó đúng nguyên văn cho các quá trình nhận giá trị trong một không gian mêtric khả li đầy đủ $(S, \rho)$, với $\rho(X_s, X_t)$ thay cho $\lvert X_t - X_s \rvert$. Ngoài $\Omega_0$, lấy một điểm cố định của $S$ làm giá trị.
:::

::: check chk:bmc-chentsov
1. Một quá trình thỏa mãn $\mathbb{E} \lvert X_t - X_s \rvert^6 \le 5 \lvert t - s \rvert^2$ trên $[0, \infty)$. Với những bậc nào thì định lý cho các quỹ đạo liên tục Hölder?
2. Chứng minh dùng $\beta > 0$ ở đâu, và dùng $\gamma < \beta/\alpha$ ở đâu?
3. Trong @fig:bmc-dyadic, chuỗi dùng những bước nào giữa các mức $3$ và $6$ ở phía của $s$, và những bước nào ở phía của $t$?
:::
