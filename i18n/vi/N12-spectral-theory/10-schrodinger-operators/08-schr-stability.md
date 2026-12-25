---
title: "Tính ổn định của một nguyên tử"
source: content/N12-spectral-theory/10-schrodinger-operators/08-schr-stability.md
source_hash: "16771ecf"
translator: agent
reviewed_by: ""
---

Một electron cổ điển trong trường $-Z/|x|$ có thể rơi vào hạt nhân, và năng lượng của nó không có cận dưới. Năng lượng lượng tử thì có. Theo @prop:schr-ground-state và phép đổi tỉ lệ ở cuối @sec:schr-hydrogen,
$$ -\Delta - \frac{Z}{|x|} \ge -\frac{Z^2}{4} \qquad \text{với } Z > 0 , $$ {#eq:schr-stability}
với đẳng thức xảy ra ở trạng thái cơ bản $e^{-Z|x|/2}$. Khi bị nén vào một hình cầu bán kính $R$, $f$ có động năng cỡ $1/R^2$, lớn hơn hẳn thế năng cỡ $Z/R$ khi $R$ nhỏ: đây là tính ổn định của một nguyên tử.

Phương pháp của Kato cho một cận với mọi $V = V_1 + V_2$, trong đó $V_1 \in L^2(\mathbb{R}^3)$ và $V_2 \in L^\infty(\mathbb{R}^3)$ là các hàm thực, nhưng cận này không phải là tốt nhất. Cho $N = \lVert V_1 \rVert_2$ và $0 < \alpha < 1$. Với $a = \alpha/N$ trong @eq:krel-kato-bound, $V$ bị chặn tương đối đối với $-\Delta$ với cận tương đối $\alpha$ và hằng số $b = N^4/(64\pi^2 \alpha^3) + \lVert V_2 \rVert_\infty$. Phần 3 của @thm:krel-kato-rellich, với $-\Delta \ge 0$, cho
$$ -\Delta + V \ge -\frac{1}{1 - \alpha} \Big( \frac{N^4}{64 \pi^2 \alpha^3} + \lVert V_2 \rVert_\infty \Big) . $$ {#eq:schr-explicit-bound}

::: example ex:schr-growing-charge (Trạng thái cơ bản khi $Z$ tăng)
Với $V = -Z/|x|$ được tách tại bán kính $R$, $N^2 = 4\pi Z^2 R$ và $\lVert V_2 \rVert_\infty = Z/R$, nên $N^4/(64\pi^2) = Z^4 R^2/4$. Với $R = 1$ và $\alpha = \frac12$, @eq:schr-explicit-bound cho $-4Z^4 - 2Z$, và với $Z = 1$ đây là cận $-6$ của @ex:krel-hydrogen. Đáy đúng $-Z^2/4$ của phổ là $-0.25, -1, -2.25, -25$ với $Z = 1, 2, 3, 10$, còn $-4Z^4 - 2Z$ là $-6, -68, -330, -40020$. Cận này sai về bậc theo $Z$, vì việc tách tại một bán kính cố định bỏ qua cỡ $1/Z$ của trạng thái cơ bản. Với $R = 1/Z$ và $\alpha = \frac12$, cận là $-2(2Z^2 + Z^2) = -6Z^2$, có bậc đúng. Không cách tách nào có thể vượt qua bậc $Z^2$ của đáy đúng.
:::

Cận @eq:schr-explicit-bound kiểm soát trị riêng thấp nhất. Bất đẳng thức Lieb-Thirring [@liebthirring1975] kiểm soát tất cả các trị riêng cùng một lúc. Có một hằng số $L$ sao cho với mọi $V$ thực có $V \in L^2 + L^\infty$ và phần âm $V_- = \max(-V, 0) \in L^{5/2}(\mathbb{R}^3)$, các trị riêng âm $E_1 \le E_2 \le \cdots$ của $-\Delta + V$, kể cả bội, thỏa mãn
$$ \sum_j |E_j| \le L \int_{\mathbb{R}^3} V_-(x)^{5/2} \, dx . $$ {#eq:schr-lieb-thirring}
Với hiđrô, cả hai vế đều vô hạn: $\sum_n n^2 \cdot \frac{1}{4n^2} = \infty$, và $|x|^{-5/2}$ không khả tích tại vô cực. Số mũ $\frac52$ là bắt buộc do phép đổi tỉ lệ của @prop:ston-dilation. Dyson và Lenard là những người đầu tiên chứng minh tính ổn định của vật chất. Bằng một dạng đối ngẫu của bất đẳng thức, tức là một cận dưới cho động năng của các fermion, Lieb và Thirring đưa ra một chứng minh ngắn. Chứng minh này cho thấy năng lượng của $N$ electron và $K$ hạt nhân, với điện tích hạt nhân bị chặn, không nhỏ hơn $-C(N + K)$. Quyển dự kiến C39 Hệ lượng tử nhiều hạt trình bày điều này; [@liebseiringer2010, Chapter 4] chứng minh bất đẳng thức.

::: check chk:schr-stability
1. Dùng @eq:schr-stability để tìm một cận dưới cho $-\Delta - 1/|x| - 1/|x - y|$ với $y \in \mathbb{R}^3$ cố định.
2. Với những $\beta > 0$ nào thì $\int_{|x| > 1} |x|^{-5\beta/2} \, dx$ hữu hạn, để thế $-|x|^{-\beta}$ được cắt bỏ ở gần $0$ thỏa mãn điều kiện của @eq:schr-lieb-thirring tại vô cực?
:::
