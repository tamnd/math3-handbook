---
title: "Các câu trả lời riêng tư"
source: content/P7-mathematical-statistics/08-minimax-bounds/09-mnlb-privacy.md
source_hash: "c35f3da6"
translator: agent
reviewed_by: ""
---

Một cuộc điều tra hỏi mỗi người có dùng một loại ma túy nào đó hay không. Nhiều người không muốn cho bất kỳ ai biết câu trả lời này.

Trong phương pháp **trả lời ngẫu nhiên hóa**, mỗi người bí mật rút một số ngẫu nhiên. Với xác suất $p > \frac12$, người đó gửi câu trả lời thật, và nếu không thì gửi câu trả lời ngược lại. Stanley Warner đề xuất một phương pháp như vậy năm 1965 [@warner1965]. Không câu trả lời riêng lẻ nào chứng minh được điều gì, nhưng tỉ phần câu trả lời “có” vẫn cho biết thông tin về tỉ lệ $\pi$ những người có câu trả lời thật là “có”. Kỳ vọng của tỉ phần này là $p \pi + (1 - p)(1 - \pi)$, nên
$$ \hat\pi = \frac{\bar Z - (1 - p)}{2p - 1} $$ {#eq:mnlb-warner}
không chệch, trong đó $\bar Z$ là tỉ phần câu trả lời “có” trong $n$ câu trả lời. Cái giá của sự bảo vệ này là bao nhiêu?

## Định nghĩa

Trong mục này, $\varepsilon > 0$ là một mức riêng tư, không phải mức nhiễu. Người thứ $i$ có giá trị $X_i$ và gửi $Z_i$. Phân phối của $Z_i$ chỉ phụ thuộc vào $X_i$: với giá trị $x$, đó là phân phối $Q_i(\cdot \mid x)$, và $Q_i(A \mid x)$ đo được theo $x$ với mỗi biến cố $A$.

::: definition def:mnlb-privacy (Tính riêng tư vi phân địa phương)
Một họ phân phối $Q(\cdot \mid x)$ có **tính riêng tư vi phân địa phương** ở mức $\varepsilon$ nếu
$$ Q(A \mid x) \le e^\varepsilon \, Q(A \mid x') \quad \text{với mọi biến cố } A \text{ và mọi giá trị } x, x' . $$ {#eq:mnlb-privacy}
:::

Phương pháp trả lời ngẫu nhiên hóa có tính chất này nếu $\frac{p}{1 - p} \le e^\varepsilon$. Ta lấy $p = \frac{e^\varepsilon}{1 + e^\varepsilon}$. Với $\varepsilon = 1$, đó là $p = 0.7311$.

Ở đây mỗi người trả lời một lần, không xem câu trả lời của những người khác. Bài báo của Duchi, Jordan và Wainwright cũng xét những phương pháp mà trong đó một câu hỏi có thể phụ thuộc vào các câu trả lời trước [@duchi2018].

## Các câu trả lời riêng tư làm mất thông tin

::: lemma lem:mnlb-privacy-contraction (Sự co) {lean="none: dự định, với InformationTheory.klDiv"}
Cho $Q$ thỏa mãn @eq:mnlb-privacy. Cho $P_1$ và $P_2$ là hai phân phối của $X$, và gọi $M_k(A) = \int Q(A \mid x) \, P_k(dx)$ với $k = 1, 2$ là các phân phối của câu trả lời. Khi đó
$$ D(M_1 \Vert M_2) + D(M_2 \Vert M_1) \le (e^\varepsilon - 1)^2 \, d_{TV}(P_1, P_2)^2 . $$ {#eq:mnlb-contraction}
:::

::: proof
Đặt $\kappa = (e^\varepsilon - 1) \, d_{TV}(P_1, P_2)$. Cố định một biến cố $A$, và gọi $a$ và $b$ là cận dưới đúng và cận trên đúng của $Q(A \mid x)$ theo $x$. Khi đó $b \le e^\varepsilon a$, và $a \le M_k(A)$ với $k = 1, 2$. Một hàm nhận giá trị trong $[a, b]$ có hai kỳ vọng dưới $P_1$ và $P_2$ khác nhau nhiều nhất $(b - a) \, d_{TV}(P_1, P_2)$. Vậy
$$ \begin{aligned} \lvert M_1(A) - M_2(A) \rvert &\le (e^\varepsilon - 1) \, a \, d_{TV}(P_1, P_2) \\ &\le \kappa \min \big( M_1(A), M_2(A) \big) . \end{aligned} $$ {#eq:mnlb-event-bound}
Do đó $M_1$ và $M_2$ có cùng các tập có xác suất $0$. Gọi $r$ là mật độ của $M_1$ đối với $M_2$. Vì @eq:mnlb-event-bound đúng với mọi $A$, ta có $\lvert r - 1 \rvert \le \kappa$ và $\lvert r - 1 \rvert \le \kappa r$ hầu khắp nơi. Với $r \ge 1$, ta suy ra $\ln r \le r - 1 \le \kappa$, và với $r < 1$, ta suy ra $\ln \frac1r \le \frac1r - 1 \le \kappa$. Vậy $\lvert \ln r \rvert \le \kappa$, và
$$ D(M_1 \Vert M_2) + D(M_2 \Vert M_1) = \int (r - 1) \ln r \, dM_2 \le \kappa^2 . $$
:::

Với $n$ người có các giá trị độc lập, các câu trả lời $Z_1, \ldots, Z_n$ độc lập, và các entropy tương đối cộng lại với nhau. Một trong hai entropy tương đối của các mẫu không vượt quá $\frac n2 \kappa^2$. Theo bất đẳng thức Pinsker, các phân phối của toàn bộ các câu trả lời, mà ta viết là $M_1^n$ và $M_2^n$, thỏa mãn
$$ d_{TV}(M_1^n, M_2^n) \le \tfrac12 \sqrt n \, (e^\varepsilon - 1) \, d_{TV}(P_1, P_2) . $$ {#eq:mnlb-private-sample}

::: proposition prop:mnlb-private-mean (Cái giá cho một tỉ lệ) {lean="none: dự định, sau bổ đề về sự co"}
Cho $X_1, \ldots, X_n$ độc lập với $P(X_i = 1) = \pi = 1 - P(X_i = 0)$. Giả sử mỗi người gửi một câu trả lời thỏa mãn @eq:mnlb-privacy, như đã mô tả ở trên.

1. Nếu $n (e^\varepsilon - 1)^2 \ge \frac{16}{9}$ thì mỗi ước lượng $T$ từ các câu trả lời có
$$ \sup_{0 \le \pi \le 1} E_\pi (T - \pi)^2 \ge \frac{4}{27} \cdot \frac{1}{n (e^\varepsilon - 1)^2} . $$ {#eq:mnlb-private-lower}
2. Phương pháp trả lời ngẫu nhiên hóa với $p = \frac{e^\varepsilon}{1 + e^\varepsilon}$ và ước lượng @eq:mnlb-warner có sai số
$$ \frac1n \Big( \pi (1 - \pi) + \frac{e^\varepsilon}{(e^\varepsilon - 1)^2} \Big) . $$ {#eq:mnlb-private-variance}
Với $\varepsilon \le 1$, sai số này không vượt quá $\frac{3.46}{n (e^\varepsilon - 1)^2}$.
:::

::: proof
*Phần 1.* Lấy $\pi = \frac12 \pm s$, hai phân phối với $d_{TV} = 2s$. Theo @eq:mnlb-private-sample, các phân phối của những câu trả lời có $d_{TV} \le v$ với $v = \sqrt n \, (e^\varepsilon - 1) s$. Theo @eq:mnlb-direct, rủi ro lớn hơn trong hai rủi ro ít nhất là $s^2 (1 - v)$. Với $v = \frac23$, đây là khẳng định cần chứng minh. Điều kiện nói rằng $s \le \frac12$.

*Phần 2.* Đặt $\rho = p \pi + (1 - p)(1 - \pi)$. Phương sai của một câu trả lời là $\rho(1 - \rho) = p(1 - p) + (2p - 1)^2 \pi (1 - \pi)$. Chia cho $n (2p - 1)^2$, và dùng $\frac{p (1 - p)}{(2p - 1)^2} = \frac{e^\varepsilon}{(e^\varepsilon - 1)^2}$. Với khẳng định cuối, ta có $\frac14 (e^\varepsilon - 1)^2 + e^\varepsilon = \frac14 (e^\varepsilon + 1)^2$, và $\frac14 (e + 1)^2 < 3.46$.
:::

Vậy với $\varepsilon \le 1$ và $n (e^\varepsilon - 1)^2 \ge \frac{16}{9}$, không phương pháp nào dùng một câu trả lời như vậy từ mỗi người có cấp tốt hơn $\frac{1}{n (e^\varepsilon - 1)^2}$, và phương pháp của Warner đạt cấp này (@fig:mnlb-privacy).

::: example ex:mnlb-private-survey (Một câu trả lời riêng tư có giá trị bằng bao nhiêu?)
Cho $\pi = \frac12$. Một câu trả lời công khai có phương sai $\frac14$, và một câu trả lời riêng tư có phương sai $\frac14 \big( \frac{e^\varepsilon + 1}{e^\varepsilon - 1} \big)^2$. Với $\varepsilon = 1$, tỉ số là $4.683$. Vậy $1000$ câu trả lời riêng tư có giá trị bằng $214$ câu trả lời công khai, và một câu trả lời riêng tư có giá trị bằng $0.21$ câu trả lời công khai. Với $\varepsilon = 0.1$, tỉ số là $400.7$.
:::

::: figure fig:mnlb-privacy {fig=p7-mnlb-privacy width=0.8}
Cái giá của sự riêng tư cho tỉ lệ $\frac12$, trên một trục lôgarit. Đường cong nét liền là $n$ nhân với phương sai của ước lượng từ phương pháp trả lời ngẫu nhiên hóa. Đường chấm là giá trị $\frac14$ cho các câu trả lời công khai. Đường cong nét đứt là $\frac{4}{27 (e^\varepsilon - 1)^2}$. Đây là $n$ nhân với cận dưới của @prop:mnlb-private-mean cho sai số lớn nhất trên mọi tỉ lệ.
:::

::: check chk:mnlb-privacy
1. Xác suất $p = 0.75$ của một câu trả lời thật ứng với $\varepsilon$ nào?
2. Với $\varepsilon = 0$, @eq:mnlb-privacy nói gì?
3. Với $\varepsilon = 1$, tỉ phần câu trả lời “có” trong các câu trả lời riêng tư là $0.4$. Khi đó $\hat\pi$ bằng bao nhiêu?
:::
