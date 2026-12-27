---
title: "Tập tham số hữu hạn"
source: content/P7-mathematical-statistics/02-decision-theory/07-dcsn-finite.md
source_hash: "f0303b7c"
translator: agent
reviewed_by: ""
---

Cho $\Theta = \{\theta_1, \ldots, \theta_k\}$. Khi đó một tiên nghiệm là một vectơ $\pi = (\pi_1, \ldots, \pi_k)$ gồm các số $\pi_i \ge 0$ có tổng $1$, và một quy tắc có $k$ rủi ro.

## Tập rủi ro

*Vectơ rủi ro* của một quy tắc $\delta$ là $(R(\theta_1, \delta), \ldots, R(\theta_k, \delta))$. **Tập rủi ro** $S$ là tập các vectơ rủi ro của mọi quy tắc, ngẫu nhiên hóa hay không, có cả $k$ rủi ro hữu hạn. Ta giả thiết rằng có ít nhất một quy tắc như vậy, và gọi nó là $\delta_0$.

Tập $S \subseteq [0, \infty)^k$ là lồi. Cho $\delta$ và $\delta'$ có các vectơ rủi ro $s$ và $s'$, và cho $0 \le t \le 1$. Hạch $t \, \delta(x, \cdot) + (1 - t) \, \delta'(x, \cdot)$ là quy tắc chọn $\delta$ với xác suất $t$ và $\delta'$ với xác suất $1 - t$. Vectơ rủi ro của nó là $t s + (1 - t) s'$.

Rủi ro Bayes của một quy tắc có vectơ rủi ro $s$ là $\langle \pi, s \rangle = \sum_i \pi_i s_i$. Các quy tắc có rủi ro vô hạn tại một $\theta_i$ nào đó không cho điểm nào trong $S$. Điều này không gây trở ngại.

::: lemma lem:dcsn-risk-set (Rủi ro Bayes từ tập rủi ro) {lean="none: một khẳng định về tập rủi ro, là khái niệm mà Mathlib không có"}
Với mỗi tiên nghiệm $\pi$ trên $\Theta$, ta có $r(\pi) = \inf_{s \in S} \, \langle \pi, s \rangle$.
:::

::: proof
Vế trái là cận dưới đúng trên nhiều quy tắc hơn, nên nó không vượt quá vế phải. Cho $\delta$ là một quy tắc với $r(\pi, \delta) < \infty$. Với $N \ge 1$, gọi $T_N$ là tập mọi $a \in A$ với $\max_i L(\theta_i, a) \le N$. Cho $\delta_N$ rút $a$ từ $\delta(x, \cdot)$, dùng nó nếu $a \in T_N$, còn nếu không thì rút một hành động mới từ $\delta_0(x, \cdot)$. Khi đó
$$ \begin{aligned} R(\theta_i, \delta_N) &= \int \int_{T_N} L(\theta_i, a) \, \delta(x, da) \, P_{\theta_i}(dx) \\ &\quad + \int \delta(x, A \setminus T_N) \int L(\theta_i, a) \, \delta_0(x, da) \, P_{\theta_i}(dx) . \end{aligned} $$
Biểu thức này không vượt quá $N + R(\theta_i, \delta_0) < \infty$, nên $\delta_N$ có vectơ rủi ro trong $S$. Cho $N \to \infty$. Mọi tổn thất đều hữu hạn, nên các tập $A \setminus T_N$ giảm về tập rỗng. Số hạng thứ nhất không vượt quá $R(\theta_i, \delta)$, và số hạng thứ hai tiến đến $0$ theo hội tụ bị trội. Cộng theo các $i$ có $\pi_i > 0$: giới hạn trên của $r(\pi, \delta_N)$ không vượt quá $r(\pi, \delta)$.
:::

## Định lý minimax

Đặt $V = \inf_\delta \max_i R(\theta_i, \delta)$, tức rủi ro lớn nhất nhỏ nhất. Theo @eq:dcsn-prior-bound, mọi tiên nghiệm có $r(\pi) \le V$.

::: theorem thm:dcsn-minimax-finite (Định lý minimax cho một tập tham số hữu hạn) {lean="none: Mathlib chỉ có bất đẳng thức ProbabilityTheory.iSup_bayesRisk_le_minimaxRisk"}
Cho $\Theta$ hữu hạn, và giả sử một quy tắc nào đó có các rủi ro hữu hạn.

1. Có một tiên nghiệm $\pi^*$ với $r(\pi^*) = V$. Vậy $V = \max_\pi r(\pi)$, và $\pi^*$ là bất lợi nhất.
2. Nếu $S$ đóng thì có một quy tắc minimax. Mỗi quy tắc minimax là một quy tắc Bayes đối với $\pi^*$.
:::

::: proof
*Phần 1.* Đặt $Q = \{y \in \mathbb{R}^k : y_i < V \text{ với mọi } i\}$. Tập này mở, lồi và khác rỗng. Nó không giao với $S$, vì không quy tắc nào có rủi ro lớn nhất dưới $V$. Theo @thm:hahn-separation-open có một vectơ $w \ne 0$ và một số $c$ với
$$ \langle w, y \rangle < c \le \langle w, s \rangle \qquad \text{với mọi } y \in Q , \ s \in S . $$ {#eq:dcsn-separate}
Một tọa độ của $y \in Q$ có thể tiến đến $-\infty$ trong khi các tọa độ khác cố định. Vậy không có $w_i$ nào âm. Chia cho $\sum_i w_i > 0$. Khi đó $w$ là một tiên nghiệm $\pi^*$. Cho $y \to (V, \ldots, V)$ trong @eq:dcsn-separate. Ta được $V \le c \le \langle \pi^*, s \rangle$ với mọi $s \in S$, và $r(\pi^*) \ge V$ theo @lem:dcsn-risk-set.

*Phần 2.* Chọn $s^{(1)}, s^{(2)}, \ldots$ trong $S$ với $\max_i s^{(m)}_i \to V$. Các điểm này nằm trong một phần bị chặn của $[0, \infty)^k$. Theo @thm:bolzano-weierstrass-rn, một dãy con hội tụ, và giới hạn $s$ của nó thuộc $S$ với $\max_i s_i = V$. Một quy tắc có vectơ rủi ro $s$ là minimax. Nếu $\delta$ là một quy tắc minimax bất kỳ thì $r(\pi^*, \delta) \le \max_i R(\theta_i, \delta) = V = r(\pi^*)$, nên $\delta$ là một quy tắc Bayes đối với $\pi^*$.
:::

Nếu $\mathcal{X}$ và $A$ hữu hạn thì một quy tắc ngẫu nhiên hóa là một bảng hữu hạn các xác suất. Các bảng này tạo thành một tập lồi compact, và vectơ rủi ro là một hàm tuyến tính của bảng. Vậy $S$ compact, và nó là bao lồi của các vectơ rủi ro của hữu hạn quy tắc không ngẫu nhiên hóa. Nói chung $S$ không nhất thiết đóng, và khi đó có thể không có quy tắc minimax (@exr:dcsn-not-closed).

::: example ex:dcsn-coin (Hai đồng xu, ba lần tung)
Một đồng xu có xác suất ngửa $\frac13$ hoặc $\frac23$. Ta tung nó ba lần, đếm số mặt ngửa $X$, rồi nói tên một trong hai giá trị. Một câu trả lời sai có tổn thất $1$. Các quy tắc “nói $\frac23$ nếu $X \ge m$” với $m = 0, 1, 2, 3, 4$ có các vectơ rủi ro $(1, 0)$, $(\frac{19}{27}, \frac{1}{27})$, $(\frac{7}{27}, \frac{7}{27})$, $(\frac{1}{27}, \frac{19}{27})$ và $(0, 1)$. Đây là các đỉnh ở phía dưới bên trái của $S$ trong @fig:dcsn-risk-set (a). Quy tắc với $m = 2$ có hai rủi ro bằng nhau, và nó là quy tắc Bayes đối với tiên nghiệm $(\frac12, \frac12)$. Theo @thm:dcsn-minimax nó là minimax, và giá trị là $V = \frac{7}{27}$.

Bây giờ cho hai xác suất là $\frac12$ và $\frac34$. Quy tắc với $m = 2$ có các rủi ro $(\frac12, \frac{10}{64})$, và quy tắc với $m = 3$ có $(\frac18, \frac{37}{64})$. Đoạn thẳng nối hai điểm cắt đường chéo (@fig:dcsn-risk-set (b)). Quy tắc minimax dùng $m = 3$ với xác suất $\frac{22}{51}$ và dùng $m = 2$ trong trường hợp còn lại. Cả hai rủi ro là $\frac{23}{68} = 0.338$. Đường thẳng chứa đoạn thẳng đó vuông góc với $\pi^* = (\frac{9}{17}, \frac{8}{17})$, tiên nghiệm bất lợi nhất.
:::

::: figure fig:dcsn-risk-set {fig=p7-dcsn-risk-set width=1.0 panels=2}
Tập rủi ro $S$ (tô màu) cho hai đồng xu và ba lần tung. Hình vuông ở phía dưới giá trị $V$ chạm vào $S$, và một đường thẳng tách hai tập. (a) Các xác suất $\frac13$ và $\frac23$: hai tập chạm nhau tại đỉnh $(\frac{7}{27}, \frac{7}{27})$. (b) Các xác suất $\frac12$ và $\frac34$: hai tập chạm nhau tại điểm $(\frac{23}{68}, \frac{23}{68})$ ở bên trong một cạnh, nên quy tắc minimax là ngẫu nhiên hóa.
:::

## Mọi quy tắc chấp nhận được là một quy tắc Bayes

Một tập $\mathcal{C}$ các quy tắc là một **lớp đầy đủ** nếu với mọi quy tắc ngoài $\mathcal{C}$ có một quy tắc trong $\mathcal{C}$ tốt hơn hẳn nó. Một lớp đầy đủ là *cực tiểu* nếu không có phần nhỏ hơn nào của nó là đầy đủ. Mọi lớp đầy đủ chứa tất cả các quy tắc chấp nhận được, vì không quy tắc nào tốt hơn hẳn một quy tắc chấp nhận được.

::: theorem thm:dcsn-complete-class (Định lý lớp đầy đủ cho một tập tham số hữu hạn) {lean="none: Mathlib không có quy tắc chấp nhận được và không có tập rủi ro"}
Cho $\Theta$ hữu hạn.

1. Mỗi quy tắc chấp nhận được với các rủi ro hữu hạn là một quy tắc Bayes đối với một tiên nghiệm nào đó.
2. Giả sử mọi quy tắc có các rủi ro hữu hạn và $S$ đóng. Khi đó các quy tắc chấp nhận được tạo thành một lớp đầy đủ, và lớp này là cực tiểu. Vậy các quy tắc Bayes cũng tạo thành một lớp đầy đủ.
:::

::: proof
*Phần 1.* Cho $\delta$ chấp nhận được với vectơ rủi ro $s \in S$, và đặt $Q = \{y : y_i < s_i \text{ với mọi } i\}$. Một điểm của $Q \cap S$ sẽ thuộc về một quy tắc tốt hơn hẳn. Vậy hai tập rời nhau. Như trong chứng minh trước, có một tiên nghiệm $\pi$ với $\langle \pi, s \rangle \le \langle \pi, s' \rangle$ với mọi $s' \in S$. Theo @lem:dcsn-risk-set, $\delta$ là một quy tắc Bayes đối với $\pi$.

*Phần 2.* Cho $\delta$ không chấp nhận được với vectơ rủi ro $s$. Tập $K = \{s' \in S : s'_i \le s_i \text{ với mọi } i\}$ đóng, bị chặn và khác rỗng. Vậy tổng các tọa độ có giá trị nhỏ nhất trên $K$, tại một $s^*$ nào đó (@thm:bolzano-weierstrass-rn). Cho $\delta^*$ có vectơ rủi ro $s^*$. Một quy tắc tốt hơn hẳn $\delta^*$ sẽ có vectơ rủi ro trong $K$ với tổng nhỏ hơn, và điều đó không thể xảy ra. Vậy $\delta^*$ chấp nhận được. Khi đó $s^* \ne s$, vì $\delta$ không chấp nhận được, và $\delta^*$ tốt hơn hẳn $\delta$. Điều này chứng minh rằng các quy tắc chấp nhận được tạo thành một lớp đầy đủ. Mọi lớp đầy đủ chứa chúng, nên lớp này là cực tiểu. Khẳng định cuối được suy ra từ phần 1.
:::

Chiều đảo của phần 1 sai với các tiên nghiệm có thành phần bằng $0$.

::: example ex:dcsn-zero-prior (Một quy tắc Bayes không chấp nhận được)
Trên ba điểm, cho $P_1 = (\frac12, \frac12, 0)$ và $P_2 = (0, \frac12, \frac12)$, với tổn thất $0$ hoặc $1$. Đối với tiên nghiệm $(1, 0)$, quy tắc luôn nói $1$ là một quy tắc Bayes. Vectơ rủi ro của nó là $(0, 1)$. Quy tắc chỉ nói $2$ tại điểm thứ ba có vectơ rủi ro $(0, \frac12)$, nên nó tốt hơn hẳn. Nếu mọi $\pi_i$ đều dương thì một quy tắc Bayes có rủi ro Bayes hữu hạn là chấp nhận được, vì một quy tắc tốt hơn hẳn nó có rủi ro Bayes nhỏ hơn.
:::

Với $\Theta$ vô hạn, khẳng định này cần đến giới hạn của các quy tắc Bayes, như với trung bình của dữ liệu chuẩn.

::: check chk:dcsn-finite
1. Trong @ex:dcsn-coin (a), tìm một tiên nghiệm mà đối với nó các quy tắc với $m = 2$ và $m = 3$ đều là quy tắc Bayes.
2. Những quy tắc nào ứng với các đỉnh ở phía trên bên phải của $S$ trong @fig:dcsn-risk-set (a)? Điểm $(1, 1)$ có thuộc $S$ không?
3. Hai phân phối $P_1 \ne P_2$ có giá rời nhau. Với tổn thất $0$ hoặc $1$, hãy tìm $S$, $V$ và các tiên nghiệm bất lợi nhất.
:::
