---
title: "Ước lượng không chệch tốt nhất"
source: content/P7-mathematical-statistics/03-unbiased-estimation/02-unbi-umvu.md
source_hash: "4e31db52"
translator: agent
reviewed_by: ""
---

Cho $\{P_\theta : \theta \in \Theta\}$ là một mô hình cho dữ liệu $X$, và cho $\psi \colon \Theta \to \mathbb{R}$ là một hàm. Một [[unbiased-estimator|ước lượng không chệch]] của $\psi(\theta)$ là một thống kê $\delta = \delta(X)$ với $E_\theta \lvert \delta \rvert < \infty$ và $E_\theta \delta = \psi(\theta)$ với mọi $\theta \in \Theta$.

Ta nói $\delta$ là *không chệch tốt nhất tại* $\theta_0$ nếu $\operatorname{Var}_{\theta_0} \delta < \infty$ và không ước lượng không chệch nào của $\psi(\theta)$ có phương sai nhỏ hơn tại $\theta_0$. Nếu điều này đúng tại mọi $\theta_0 \in \Theta$, thì $\delta$ là một ước lượng *không chệch tốt nhất*, tức là [[umvu-estimator|ước lượng không chệch phương sai nhỏ nhất]] của P2.

## Các ước lượng của số 0

::: definition def:unbi-zero (Ước lượng không chệch của số 0)
Một **ước lượng không chệch của số 0** là một thống kê $U = U(X)$ với $E_\theta \lvert U \rvert < \infty$ và $E_\theta U = 0$ với mọi $\theta \in \Theta$.
:::

Nếu $\delta$ là một ước lượng không chệch của $\psi(\theta)$, thì mọi ước lượng không chệch khác là $\delta + U$ với một $U$ như vậy. Ước lượng tốt nhất tại $\theta_0$ là vectơ ngắn nhất trong tập này (@fig:unbi-zero-estimators).

::: theorem thm:unbi-zero-covariance (Tốt nhất nghĩa là không tương quan với các ước lượng của số 0) {lean="none: một bài tập có phần đại số"}
Cho $\delta$ là một ước lượng không chệch của $\psi(\theta)$, cho $\theta_0 \in \Theta$, và cho $\operatorname{Var}_{\theta_0} \delta < \infty$.

1. Ước lượng $\delta$ là không chệch tốt nhất tại $\theta_0$ khi và chỉ khi $E_{\theta_0}(\delta U) = 0$ với mọi ước lượng không chệch $U$ của số 0 có $E_{\theta_0} U^2 < \infty$.
2. Nếu cả $\delta$ và $\delta'$ đều là không chệch tốt nhất tại $\theta_0$, thì $\delta = \delta'$ $P_{\theta_0}$-hầu chắc chắn.
:::

::: proof
Cho $U$ như trong phần 1. Với $t$ thực, thống kê $\delta + tU$ là một ước lượng không chệch của $\psi(\theta)$, và tại $\theta_0$
$$ \operatorname{Var}_{\theta_0} (\delta + tU) = \operatorname{Var}_{\theta_0} \delta + 2t \, E_{\theta_0}(\delta U) + t^2 E_{\theta_0} U^2 , $$ {#eq:unbi-parabola}
vì $E_{\theta_0} U = 0$. Cho $\delta$ là không chệch tốt nhất tại $\theta_0$. Khi đó vế phải không bao giờ nhỏ hơn giá trị của nó tại $t = 0$, nên đạo hàm của nó tại $t = 0$ triệt tiêu. Đó chính là $E_{\theta_0}(\delta U) = 0$.

Ngược lại, giả sử $E_{\theta_0}(\delta U) = 0$ với mọi $U$ như vậy. Cho $\delta'$ là một ước lượng không chệch của $\psi(\theta)$ có phương sai hữu hạn tại $\theta_0$. Khi đó $U = \delta' - \delta$ là một ước lượng không chệch của số 0 với $E_{\theta_0} U^2 < \infty$. Theo @eq:unbi-parabola với $t = 1$, phương sai của $\delta'$ lớn hơn phương sai của $\delta$ một lượng $E_{\theta_0} U^2 \ge 0$. Nếu hai phương sai bằng nhau, thì $E_{\theta_0} U^2 = 0$. Đó là phần 2.
:::

::: figure fig:unbi-zero-estimators {fig=p7-unbi-zero-estimators width=0.7}
Các ước lượng được xem như các vectơ, cho mô hình của @ex:unbi-integers tại $p = \frac12$. Gốc là hằng số $p$, và các độ dài là độ lệch chuẩn. Đường thẳng chứa mọi ước lượng không chệch $\delta + aX$ của $p$. Ước lượng tốt nhất là chân đường vuông góc hạ từ gốc. Nó có độ dài $0.354$, còn $\delta$ có độ dài $0.5$.
:::

::: example ex:unbi-integers (Một mô hình trên các số nguyên từ $-1$)
Cho $0 < p < 1$ và $q = 1 - p$, và cho $X$ nhận các giá trị $-1, 0, 1, 2, \ldots$ với
$$ P_p(X = -1) = p , \qquad P_p(X = j) = q^2 p^j \quad (j = 0, 1, 2, \ldots) . $$ {#eq:unbi-integers}

*Mọi ước lượng của số 0.* Cho $U$ là một ước lượng không chệch của số 0. Khi đó $\sum_{j \ge 0} U(j) p^j = -U(-1) \, p \, (1 - p)^{-2} = -U(-1) \sum_{j \ge 0} j p^j$ với mọi $p \in (0, 1)$. Cả hai chuỗi lũy thừa hội tụ với $\lvert p \rvert < 1$, và hiệu của chúng bằng $0$ trên $(0, 1)$. Cho $p \to 0$: hệ số đầu tiên của hiệu là $0$. Chia cho $p$ rồi lặp lại. Vậy mọi hệ số bằng nhau, như trong @cor:ps-uniqueness, và $U(j) = -U(-1) \, j$. Vậy các ước lượng không chệch của số 0 là đúng các bội $aX$. Phương sai của $X$ là $p + q^2 \sum_j j^2 p^j = \frac{2p}{q}$.

*Các ước lượng tốt nhất tại mỗi $p$.* Cho $\delta$ là không chệch tốt nhất cho một hàm $\psi(p)$ nào đó, tại mọi $p$. Theo @thm:unbi-zero-covariance, $E_p(\delta X) = 0$ với mọi $p$. Vậy $\delta X$ là một ước lượng không chệch của số 0, và $\delta(j) j = aj$ với một số $a$ nào đó. Do đó $\delta(j) = a$ với $j \ne 0$, còn $\delta(0) = b$ là tùy ý. Ngược lại, mỗi $\delta$ như vậy bị chặn, và $\delta X = aX$ có trung bình $0$, nên $\delta$ là không chệch tốt nhất. Trung bình của nó là $a + (b - a) q^2$. Vậy các hàm có một ước lượng không chệch tốt nhất là đúng các hàm $a + c \, (1 - p)^2$.

*Bản thân tham số.* Hàm chỉ thị $\delta$ của $\{X = -1\}$ là một ước lượng không chệch của $p$, với phương sai $pq$. Mọi ước lượng không chệch khác là $\delta + aX$. Vì $E_p(\delta X) = -p$, ước lượng tốt nhất tại một điểm $p_0$ có $a = \frac{p_0}{2p_0/q_0} = \frac{1 - p_0}{2}$. Phương sai của nó tại đó là $\frac12 p_0 q_0$, bằng một nửa phương sai của $\delta$. Ước lượng này phụ thuộc vào $p_0$, nên không có ước lượng không chệch tốt nhất của $p$.
:::

## Thống kê đầy đủ

Nếu một [[sufficient-statistic|thống kê đủ]] cũng là [[complete-statistic|đầy đủ]], thì không ước lượng nào của số 0 gây trở ngại. P2 có định lý sau cho $\psi$ thực và phương sai (@thm:pest-lehmann-scheffe).

::: theorem thm:unbi-convex-loss (Tốt nhất với mọi tổn thất lồi) {lean="none: Mathlib không có thống kê đầy đủ"}
Cho $T$ là một thống kê đủ và đầy đủ, cho $\psi \colon \Theta \to \mathbb{R}^m$, và giả sử $\psi(\theta)$ có một ước lượng không chệch.

1. Có một hàm đo được $\eta$ sao cho $\eta(T)$ là một ước lượng không chệch của $\psi(\theta)$. Nếu $\eta_1(T)$ là một ước lượng khác như vậy, thì $\eta_1(T) = \eta(T)$ $P_\theta$-hầu chắc chắn với mọi $\theta$.
2. Cho $a \mapsto L(\theta, a)$ là một tổn thất lồi trên $\mathbb{R}^m$ với mỗi $\theta$, có rủi ro $R$ như trong @def:dcsn-risk. Khi đó $R(\theta, \eta(T)) \le R(\theta, \delta)$ với mọi $\theta$ và mọi ước lượng không chệch $\delta$ của $\psi(\theta)$.
3. Trong phần 2, cho $L(\theta, \cdot)$ lồi ngặt tại một $\theta$, và cho $R(\theta, \eta(T)) < \infty$. Nếu $R(\theta, \delta) = R(\theta, \eta(T))$, thì $\delta = \eta(T)$ $P_\theta$-hầu chắc chắn.
:::

::: proof
Cho $\delta$ là một ước lượng không chệch bất kỳ của $\psi(\theta)$. Khi đó $E_\theta \lvert \delta \rvert < \infty$ với mọi $\theta$, và tập các hành động là $\mathbb{R}^m$. Vậy phần 2 của @thm:dcsn-rao-blackwell cho một hàm đo được $\eta_\delta$ với $\eta_\delta(T) = E_\theta(\delta \mid T)$ và $R(\theta, \eta_\delta(T)) \le R(\theta, \delta)$ với mọi $\theta$. Trung bình của $\eta_\delta(T)$ là $E_\theta \delta = \psi(\theta)$.

Nếu cả $\eta(T)$ và $\eta_1(T)$ đều không chệch cho $\psi(\theta)$, thì mỗi tọa độ của hiệu có trung bình $0$ dưới mọi $P_\theta$. Theo tính đầy đủ, nó bằng $0$ hầu chắc chắn. Đó là phần 1. Vậy $\eta_\delta(T) = \eta(T)$ hầu chắc chắn dưới mọi $P_\theta$, và phần 2 suy ra từ đó. Trong phần 3, hai rủi ro bằng nhau và hữu hạn, nên phần 3 của @thm:dcsn-rao-blackwell áp dụng được.
:::

Với $m = 1$ và tổn thất bình phương, rủi ro là phương sai. Nếu nó hữu hạn với mọi $\theta$, thì $\eta(T)$ là ước lượng không chệch tốt nhất. Với mười số đếm, $S$ là đủ và đầy đủ (@thm:smod-full-rank-complete). Vậy $0.9^S$ là ước lượng không chệch tốt nhất, cả với sai số tuyệt đối trung bình.

::: check chk:unbi-umvu
1. Cho $\delta_1$ và $\delta_2$ là các ước lượng không chệch tốt nhất của $\psi_1(\theta)$ và $\psi_2(\theta)$. Vì sao $\delta_1 + \delta_2$ là không chệch tốt nhất cho $\psi_1(\theta) + \psi_2(\theta)$?
2. Trong @ex:unbi-integers, tìm ước lượng không chệch tốt nhất của $p(2 - p)$.
3. Cho $X$ có phân phối $N(\theta, 1)$, $\theta \in \mathbb{R}$. Tìm một ước lượng không chệch của $\theta^2$, và chứng minh rằng nó là tốt nhất. Những giá trị nào của nó không có nghĩa?
:::
