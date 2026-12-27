---
title: "Định lý minimax đối với phép dịch chuyển chuẩn"
source: content/P7-mathematical-statistics/12-convolution-theorem/05-cvlm-gaussian-minimax.md
source_hash: "cfec6d3c"
translator: agent
reviewed_by: ""
---

Bây giờ ta chấp nhận mọi ước lượng. Ta bắt đầu với một quan sát $X$ có phân phối $N(h, I^{-1})$, trong đó $h \in \mathbb{R}^k$ chưa biết.

## Bài toán

Cho $I$ đối xứng với các trị riêng dương, $\dot\psi$ là một ma trận cỡ $m \times k$, và $\ell$ là một hàm tổn thất hình bát trên $\mathbb{R}^m$. Ta ước lượng $\dot\psi h$ bằng một hành động $a \in \mathbb{R}^m$ và chịu tổn thất $\ell(a - \dot\psi h)$. Một [[randomized-decision-rule|quy tắc ngẫu nhiên hóa]] $\delta$ rút $a$ từ một phân phối $\delta(X, \cdot)$ (@def:dcsn-risk). Rủi ro của quy tắc này tại $h$ là
$$ R(h, \delta) = E_h \int \ell(a - \dot\psi h) \, \delta(X, da) . $$ {#eq:cvlm-shift-risk}

Quy tắc $\dot\psi X$ có sai số $\dot\psi (X - h) \sim N(0, \Sigma)$ với mọi $h$, với $\Sigma$ như trong @eq:cvlm-sigma. Vậy rủi ro của quy tắc này là hằng số $E \, \ell(Z)$ với $Z \sim N(0, \Sigma)$. Ta dùng các tiên nghiệm chuẩn để chỉ ra rằng không quy tắc nào có rủi ro lớn nhất nhỏ hơn số này.

## Tiên nghiệm chuẩn

Cho $\tau > 0$, cho $h$ có phân phối tiên nghiệm $N(0, \tau^2 \mathbf{1}_k)$, và đặt
$$ V_\tau = \Big( I + \frac{1}{\tau^2} \mathbf{1}_k \Big)^{-1} . $$ {#eq:cvlm-posterior-cov}
Mật độ của $N(h, I^{-1})$ chia cho mật độ của $N(0, I^{-1})$ tại điểm $x$ là
$$ e^{h^{\mathsf T} I x - \frac12 h^{\mathsf T} I h} . $$ {#eq:cvlm-shift-ratio}
Với $x$ cố định, tích của mật độ tiên nghiệm và tỉ số này là một hằng số nhân với $e^{h^{\mathsf T} I x - \frac12 h^{\mathsf T} V_\tau^{-1} h}$. Đây là một hằng số nhân với mật độ của $N(V_\tau I x, V_\tau)$ tại $h$. Vậy phân phối chuẩn này là phân phối hậu nghiệm của $h$ khi biết $X = x$. Cho $\zeta \sim N(0, V_\tau)$. Với mọi $x$ và mọi hành động $a$, kỳ vọng hậu nghiệm của tổn thất là
$$ E \, \ell \big( a - \dot\psi V_\tau I x - \dot\psi \zeta \big) \ge E \, \ell(\dot\psi \zeta) , $$ {#eq:cvlm-posterior-loss}
theo @lem:cvlm-anderson cho vectơ chuẩn $- \dot\psi \zeta$ và $W$ là hằng. Với $a = \dot\psi V_\tau I x$, hai vế bằng nhau. Vậy tích của $\dot\psi$ và kỳ vọng hậu nghiệm là một [[bayes-rule|quy tắc Bayes]] cho mọi hàm tổn thất hình bát, và rủi ro Bayes nhỏ nhất là
$$ r_\tau = E \, \ell(Z_\tau) , \qquad Z_\tau \sim N \big( 0, \, \dot\psi V_\tau \dot\psi^{\mathsf T} \big) . $$ {#eq:cvlm-bayes-risk}

::: theorem thm:cvlm-gaussian-minimax (Minimax đối với phép dịch chuyển chuẩn) {lean="none: dựa trên lem:cvlm-anderson"}
Cho $\ell$ có hình bát và $Z \sim N(0, \Sigma)$. Khi đó $r_\tau \to E \, \ell(Z)$ khi $\tau \to \infty$, và
$$ \inf_\delta \sup_{h \in \mathbb{R}^k} R(h, \delta) = E \, \ell(Z) , $$ {#eq:cvlm-shift-minimax}
trong đó $\delta$ chạy trên mọi quy tắc ngẫu nhiên hóa. Quy tắc $\dot\psi X$ đạt giá trị này.
:::

::: proof
*Giới hạn của $r_\tau$.* Các trị riêng của $I$ và của $V_\tau^{-1} = I + \tau^{-2} \mathbf{1}_k$ ứng với cùng các vectơ riêng. Vậy $V_\tau \le I^{-1}$ và $V_\tau \to I^{-1}$. Khi đó $Z$ có phân phối của $Z_\tau + W$, trong đó $W$ có phân phối chuẩn với hiệp phương sai $\dot\psi (I^{-1} - V_\tau) \dot\psi^{\mathsf T}$ và độc lập với $Z_\tau$. Vậy $r_\tau \le E \, \ell(Z)$ theo @eq:cvlm-noise. Mặt khác, $Z_\tau \Rightarrow Z$, vì các hàm đặc trưng hội tụ. Theo @eq:cvlm-lsc, $\liminf r_\tau \ge E \, \ell(Z)$.

*Rủi ro minimax.* Rủi ro lớn nhất của một quy tắc $\delta$ ít nhất bằng trung bình của rủi ro theo tiên nghiệm. Trung bình này là một tích phân của vế trái của @eq:cvlm-posterior-loss theo $x$ và $a$, nên ít nhất bằng $r_\tau$. Cho $\tau \to \infty$. Vậy không quy tắc nào có rủi ro lớn nhất nhỏ hơn $E \, \ell(Z)$, và $\dot\psi X$ có đúng rủi ro này.
:::

Định lý cũng bao gồm trường hợp $E \, \ell(Z) = \infty$: khi đó mọi quy tắc đều có rủi ro không bị chặn.

::: example ex:cvlm-three-losses (Kỳ vọng của một phân phối chuẩn)
Cho $k = m = 1$, $I = 1$ và $\dot\psi = 1$, nên $X \sim N(h, 1)$. Các rủi ro minimax với ba hàm tổn thất của @ex:cvlm-interval là $1$, $0.798$ và $0.317$. Quy tắc là $X$ trong cả ba trường hợp. Với tiên nghiệm có $\tau = 3$, ta có $V_\tau = 0.9$, và rủi ro Bayes nhỏ nhất với tổn thất bình phương là $0.9$.
:::

Quy tắc $\dot\psi X$ là minimax, nhưng không nhất thiết là quy tắc minimax duy nhất. Với $X \sim N(h, \mathbf{1}_d)$, $d \ge 3$ và tổn thất $\lvert a - h \rvert^2$, ước lượng James-Stein có rủi ro nhỏ hơn rủi ro của $X$ tại mọi $h$ (@thm:dcsn-james-stein). Rủi ro lớn nhất của ước lượng này vẫn bằng rủi ro lớn nhất của $X$ (Mục 12.8).

::: check chk:cvlm-gaussian-minimax
1. Cho $k = m = 1$ và $I = 4$. Rủi ro minimax với tổn thất tuyệt đối là bao nhiêu?
2. Hàm tổn thất là $\mathbf{1}\{\lvert x \rvert > 1\}$, và phân phối hậu nghiệm là $N(3, 0.9)$. Hành động tốt nhất là gì?
3. Chứng minh dùng tính đối xứng của $\ell$ ở chỗ nào?
:::
