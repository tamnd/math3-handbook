---
title: Tính vững
source: content/P2-statistics/03-point-estimation/03-pest-consistency.md
source_hash: "de57d35e"
translator: agent
reviewed_by: ""
---

Một ước lượng tính từ một mẫu nhỏ có thể ở xa sự thật, dù chất lượng của nó thế nào. Nhưng thêm dữ liệu thì phải có ích. Nếu Lan cứ thêm các quan sát, giá trị ước lượng phải ổn định dần gần giá trị thật, và nó phải làm vậy dù giá trị thật là gì. @fig:pest-consistency biểu diễn ba lần chạy của ước lượng phương sai $\hat\sigma_n^2$ với dữ liệu mũ có phương sai 1. Khi $n$ tăng, chúng thu hẹp dần về 1 bên trong một cái phễu có độ rộng tỉ lệ với $\frac{1}{\sqrt n}$.

::: figure fig:pest-consistency {fig=p2-pest-consistency width=0.75}
Ba đường đi của $\hat\sigma_n^2$, phương sai có số chia $n$, với $n = 2, \dots, 1000$, từ các quan sát mũ độc lập với tốc độ 1, sao cho $\sigma^2 = 1$. Các đường cong xám $1 \pm 2\sqrt{8/n}$, vẽ từ $n = 50$, đánh dấu khoảng hai sai số chuẩn, vì $\operatorname{Var} \hat\sigma_n^2 \approx \frac{8}{n}$ với phân phối này.
:::

## Ước lượng vững

Bây giờ một ước lượng là một dãy $T_n = t_n(X_1, \dots, X_n)$, mỗi số hạng ứng với một cỡ mẫu. Ta dùng [[convergence-in-probability|hội tụ theo xác suất]] của P1 (@def:convergence-in-probability), dưới mỗi phân phối của mô hình.

::: definition def:pest-consistent (Ước lượng vững)
Một dãy các ước lượng $T_n$ của $g(\theta)$ là một **ước lượng vững** của $g(\theta)$, hay vững, khi với mọi $\theta \in \Theta$ và mọi $\varepsilon > 0$,
$$ \lim_{n \to \infty} P_\theta \big( |T_n - g(\theta)| > \varepsilon \big) = 0 . $$
Nó **vững mạnh** khi $T_n \to g(\theta)$ hầu chắc chắn dưới $P_\theta$, với mọi $\theta$ (@def:almost-sure-convergence).
:::

Tính vững mạnh kéo theo tính vững (@prop:as-implies-probability). Trong cuốn sách này, “vững” không kèm từ bổ nghĩa nghĩa là loại thứ nhất. Điều kiện phải đúng với mọi $\theta$, như với tính không chệch, vì ta không biết $\theta$ nào là thật. Tính vững là một đòi hỏi yếu: nó không nói gì về độ lớn của sai số với một $n$ cho trước. Ước lượng $T_n = 7$ với $n \le 10^6$ và $T_n = \bar X_n$ với $n$ lớn hơn là vững cho kỳ vọng, và vô dụng.

## Tính vững từ sai số bình phương trung bình

Phương pháp thứ nhất dùng ý tưởng của Chebyshev: một sai số bình phương trung bình nhỏ để lại ít chỗ cho các sai số lớn.

::: proposition prop:pest-mse-consistent (Sai số bình phương trung bình và tính vững)
Nếu $\operatorname{MSE}_{T_n}(\theta) \to 0$ khi $n \to \infty$ với mọi $\theta \in \Theta$ thì $T_n$ vững cho $g(\theta)$. Điều kiện này đúng khi và chỉ khi độ chệch và phương sai của $T_n$ cùng tiến về 0, với mọi $\theta$.
:::

::: proof
Cố định $\theta$ và $\varepsilon > 0$. Bất đẳng thức Markov (@thm:markov-inequality) áp dụng cho $(T_n - g(\theta))^2$ cho
$$ P_\theta \big( |T_n - g(\theta)| > \varepsilon \big) \le P_\theta \big( (T_n - g(\theta))^2 \ge \varepsilon^2 \big) \le \frac{\operatorname{MSE}_{T_n}(\theta)}{\varepsilon^2} \to 0 . $$
Theo @thm:pest-bias-variance, sai số bình phương trung bình là tổng của hai số hạng $\operatorname{Var}_\theta T_n \ge 0$ và $b_{T_n}(\theta)^2 \ge 0$, và một tổng của hai số hạng không âm tiến về 0 khi và chỉ khi cả hai số hạng đều tiến về 0.
:::

::: example ex:pest-mse-consistent-cases
1. Nếu các $X_i$ có phương sai $\sigma^2 < \infty$ thì $\bar X_n$ không chệch với phương sai $\frac{\sigma^2}{n} \to 0$, nên nó vững cho kỳ vọng. Đây là luật yếu số lớn (@thm:weak-law) cho các phân phối có phương sai hữu hạn.
2. Với một mẫu chuẩn, $S_n^2$ có sai số bình phương trung bình $\frac{2\sigma^4}{n-1}$, và $\hat\sigma_n^2$ có $\frac{2n-1}{n^2}\sigma^4$ (@prop:pest-s2-mse). Cả hai đều tiến về 0, nên cả hai ước lượng đều vững.
3. Trong mô hình đều, $M_n$ có độ chệch $-\frac{\theta}{n+1}$ và phương sai $\frac{n\theta^2}{(n+1)^2(n+2)}$, nên nó vững cho $\theta$, dù nó bị chệch với mỗi $n$.
:::

Trường hợp thứ ba cho thấy một ước lượng bị chệch có thể vững. Độ chệch chỉ cần biến mất ở giới hạn. Một ước lượng như vậy được gọi là không chệch tiệm cận.

## Tính vững từ luật số lớn

Phương pháp thứ hai không cần phương sai nào cả. Theo luật mạnh số lớn (@thm:strong-law), nếu $E_\theta |X_1|^k < \infty$ thì mômen mẫu bậc $k$ hội tụ:
$$ \hat m_k = \frac1n \sum_{i=1}^n X_i^k \to E_\theta X_1^k \quad \text{hầu chắc chắn.} $$
Vậy mỗi [[moment|mômen]] mẫu là một ước lượng vững mạnh của mômen tương ứng của phân phối. Phần lớn các ước lượng là hàm của một vài mômen mẫu, và bổ đề tiếp theo chuyển tính vững qua những hàm như vậy.

::: lemma lem:pest-continuous-map (Ánh xạ liên tục giữ tính vững)
Cho $U_n$ và $V_n$ là các biến ngẫu nhiên với $U_n \to a$ và $V_n \to b$ theo xác suất, với các số $a$ và $b$. Nếu $h$ là một hàm trên $\mathbb{R}^2$ liên tục tại $(a, b)$ thì $h(U_n, V_n) \to h(a, b)$ theo xác suất. Điều tương tự đúng với hội tụ hầu chắc chắn, và với một số hữu hạn bất kỳ các dãy.
:::

::: proof
Cho $\varepsilon > 0$. Theo tính liên tục, có một $\delta > 0$ sao cho $|h(u, v) - h(a, b)| \le \varepsilon$ mỗi khi $|u - a| < \delta$ và $|v - b| < \delta$. Vậy biến cố $\{|h(U_n, V_n) - h(a, b)| > \varepsilon\}$ nằm trong $\{|U_n - a| \ge \delta\} \cup \{|V_n - b| \ge \delta\}$, và
$$ \mathbb{P} \big( |h(U_n, V_n) - h(a, b)| > \varepsilon \big) \le \mathbb{P}(|U_n - a| \ge \delta) + \mathbb{P}(|V_n - b| \ge \delta) \to 0 . $$
Với hội tụ hầu chắc chắn, cố định một kết cục $\omega$ với $U_n(\omega) \to a$ và $V_n(\omega) \to b$. Khi đó $h(U_n(\omega), V_n(\omega)) \to h(a, b)$ theo tính liên tục, và những kết cục như vậy có xác suất 1. Nhiều dãy hơn chỉ cần nhiều số hạng hơn trong phép hợp.
:::

::: example ex:pest-variance-consistent
Cho $X_1, X_2, \dots$ là một mẫu từ một phân phối bất kỳ có phương sai hữu hạn $\sigma^2$. Khi đó $\hat\sigma_n^2 = \frac1n \sum_i X_i^2 - \bar X_n^2 = \hat m_2 - \hat m_1^2$. Ở đây $\hat m_2 \to \sigma^2 + \mu^2$ và $\hat m_1 \to \mu$ hầu chắc chắn, và $h(u, v) = u - v^2$ liên tục, nên $\hat\sigma_n^2 \to \sigma^2$ hầu chắc chắn. Khi đó $S_n^2 = \frac{n}{n-1} \hat\sigma_n^2 \to \sigma^2$ cũng vậy, và $S_n = \sqrt{S_n^2} \to \sigma$ vì hàm căn bậc hai liên tục. Chứng minh này chỉ cần $E X_1^2 < \infty$. Chứng minh qua sai số bình phương trung bình cần phương sai của $\hat\sigma_n^2$, và do đó cần mômen bậc bốn. Với phân phối mũ có tốc độ 1, mômen trung tâm bậc bốn là 9, và $\operatorname{Var} \hat\sigma_n^2$ vào khoảng $\frac{9 - 1}{n} = \frac{8}{n}$, độ rộng của cái phễu trong @fig:pest-consistency.
:::

## Tính vững cần tính khả định

Giả sử $\theta \ne \theta'$ có cùng một phân phối, $P_\theta = P_{\theta'}$, và $g(\theta) \ne g(\theta')$. Khi đó không ước lượng nào của $g$ là vững. Thật vậy, đặt $\varepsilon = \frac13 |g(\theta) - g(\theta')|$. Hai biến cố $A_n = \{|T_n - g(\theta)| \le \varepsilon\}$ và $B_n = \{|T_n - g(\theta')| \le \varepsilon\}$ rời nhau, và mỗi biến cố có cùng một xác suất dưới $P_\theta$ cũng như dưới $P_{\theta'}$. Tính vững sẽ cho $P_\theta(A_n) \to 1$ và $P_{\theta'}(B_n) = P_\theta(B_n) \to 1$, nên $P_\theta(A_n \cup B_n) \to 2$, điều này không thể. Trong mô hình cá của hỗn hợp của Tom (@ex:pest-mixture-labels), không ước lượng nào có thể ước lượng vững $\lambda$ trên toàn bộ $(0, 1) \times \mathbb{R}^2$.

::: pitfall pit:pest-fisher-consistency (Hai nghĩa của tính vững)
R. A. Fisher đưa ra từ này năm 1922 với một nghĩa khác. Theo lời ông, “A statistic satisfies the criterion of consistency, if, when it is calculated from the whole population, it is equal to the required parameter” [@fisher1922, p. 309], tức là một thống kê thỏa mãn tiêu chuẩn vững nếu, khi được tính từ toàn bộ tổng thể, nó bằng đúng tham số cần tìm. Đây là một điều kiện về quy tắc áp dụng cho chính phân phối, ngày nay gọi là tính vững theo nghĩa Fisher. P2 dùng định nghĩa của mục này. Với các hàm của mômen mẫu, hai nghĩa trùng nhau, theo @lem:pest-continuous-map. Nói chung chúng là những điều kiện khác nhau, nên hãy kiểm tra xem một tài liệu muốn nói nghĩa nào.
:::

::: check chk:pest-consistency
1. Quan sát đầu tiên $X_1$ có phải là một ước lượng vững của kỳ vọng $\mu$ không? Vì sao có hoặc vì sao không?
2. Cho $X_1, X_2, \dots$ có phân phối Bernoulli với tham số $p$. Chứng minh rằng $\bar X_n (1 - \bar X_n)$ vững cho $p(1 - p)$.
3. Chứng minh rằng $\frac{n}{n+3}\bar X_n + \frac{5}{n}$ vững cho $\mu$ khi phương sai hữu hạn.
:::
