---
title: "Phân phối Kolmogorov"
source: content/P7-mathematical-statistics/07-empirical-processes/05-dnkc-kolmogorov.md
source_hash: "41da52fe"
translator: agent
reviewed_by: ""
---

Theo @eq:dnkc-donsker-line, khoảng cách lớn nhất $\sqrt n \, \sup_t \lvert F_n(t) - F(t) \rvert$ có phân phối giới hạn là phân phối của $\sup \lvert B \rvert$ nếu $F$ liên tục. Ta tìm phân phối này bằng cách đếm các đường đi cho hai mẫu có cùng cỡ. Từ đó ta suy ra các phân phối giới hạn cho một mẫu và cho hai mẫu có cỡ khác nhau.

## Hai mẫu có cùng cỡ

::: theorem thm:dnkc-two-samples (Phân phối chính xác cho hai mẫu) {lean="none: Mathlib không có phép đếm đường đi này"}
Cho $X_1, \ldots, X_n, Y_1, \ldots, Y_n$ độc lập và có cùng một hàm phân phối liên tục, và gọi $D$ là khoảng cách lớn nhất giữa hai hàm phân phối thực nghiệm của hai mẫu. Với số nguyên $k$ thỏa mãn $1 \le k \le n$
$$ P \Big( D \ge \frac kn \Big) = \frac{2}{\binom{2n}{n}} \sum_{j=1}^{\lfloor n/k \rfloor} (-1)^{j+1} \binom{2n}{n + jk} . $$ {#eq:dnkc-two-samples}
:::

::: proof
Với xác suất $1$, cả $2n$ giá trị đều khác nhau. Đọc chúng theo thứ tự tăng dần, và vẽ một đường đi có một bước $+1$ cho mỗi $X_i$ và một bước $-1$ cho mỗi $Y_i$. Giữa hai giá trị, độ cao của đường đi bằng $n$ lần hiệu của hai hàm phân phối thực nghiệm. Đường đi này đi từ $0$ đến $0$ trong $2n$ bước, và tất cả $\binom{2n}{n}$ đường đi như vậy có cùng một xác suất. Vậy ta đếm các đường đi chạm đường thẳng ở độ cao $k$ hoặc đường thẳng ở độ cao $-k$.

*Bao hàm và loại trừ.* Với mỗi lần chạm, viết ra dấu của đường thẳng được chạm, theo thứ tự thời gian, và bỏ đi mỗi dấu lặp lại dấu đứng ngay trước nó. Kết quả là *từ* của đường đi. Với $j \ge 1$, gọi $A_j$ là tập các đường đi có các thời điểm $t_1 < \cdots < t_j$ mà tại đó các độ cao lần lượt là $k, -k, k, \ldots$, luân phiên và bắt đầu bằng $k$. Gọi $B_j$ là tập tương tự nhưng bắt đầu bằng $-k$. Một đường đi có từ với độ dài $m \ge 1$ và bắt đầu bằng $+$ thuộc $A_1, \ldots, A_m$ và $B_1, \ldots, B_{m-1}$, và không thuộc tập nào khác trong các tập này. Với một từ bắt đầu bằng $-$, ta đổi vai trò của $A$ và $B$. Tổng $1 - 1 + 1 - \cdots$ gồm $m$ số hạng bằng $1$ khi $m$ lẻ và bằng $0$ khi $m$ chẵn, và có đúng một trong hai số $m$ và $m - 1$ là số lẻ. Vậy với mọi đường đi có ít nhất một lần chạm
$$ \sum_{j \ge 1} (-1)^{j+1} ( \mathbf{1}_{A_j} + \mathbf{1}_{B_j} ) = 1 , $$
và với một đường đi không có lần chạm nào, tổng này bằng $0$. Lấy tổng trên mọi đường đi: số đường đi có ít nhất một lần chạm là $\sum_j (-1)^{j+1} ( \lvert A_j \rvert + \lvert B_j \rvert )$.

*Phản xạ lặp lại.* Ta chỉ ra rằng $\lvert A_j \rvert$ là số các đường đi gồm $2n$ bước từ $0$ đến độ cao $2jk$. Với một đường đi trong $A_j$, gọi $\tau_1$ là thời điểm đầu tiên đường đi ở độ cao $k$, gọi $\tau_2$ là thời điểm đầu tiên sau $\tau_1$ mà đường đi ở độ cao $-k$, và cứ thế cho đến $\tau_j$. Với $i < j$, nhân các bước giữa $\tau_i$ và $\tau_{i+1}$ với $(-1)^i$, và nhân các bước sau $\tau_j$ với $(-1)^j$ (@fig:dnkc-reflections). Từ $\tau_i$ đến $\tau_{i+1}$, đường đi cũ thay đổi một lượng $(-1)^i \, 2k$, nên đường đi mới đi lên $2k$. Sau $\tau_j$, đường đi mới đi lên $k$. Vậy đường đi mới đạt độ cao $(2i - 1) k$ lần đầu tiên tại $\tau_i$, và kết thúc tại $2jk$. Ngược lại, một đường đi từ $0$ đến $2jk$ đi qua $k, 3k, \ldots, (2j-1)k$ theo thứ tự này. Các thời điểm đầu tiên tại những độ cao đó là các $\tau_i$, và phép nhân như trên trả lại đúng một đường đi trong $A_j$.

Một đường đi từ $0$ đến $2jk$ có $n + jk$ bước đi lên. Vậy $\lvert A_j \rvert = \binom{2n}{n + jk}$, số này bằng $0$ khi $jk > n$, và $\lvert B_j \rvert = \lvert A_j \rvert$ do tính đối xứng giữa $+$ và $-$.
:::

Với $j = 1$, đây là nguyên lý phản xạ (@thm:reflection-principle).

::: figure fig:dnkc-reflections {fig=p7-dnkc-reflections width=0.95}
Một đường đi gồm $24$ bước chạm đường thẳng ở độ cao $k = 3$ rồi sau đó chạm đường thẳng ở độ cao $-3$ (nét đậm). Đường đi nét liền mảnh là ảnh đối xứng của nó qua độ cao $3$ sau lần chạm thứ nhất, và kết thúc tại $2k = 6$. Đường đi nét đứt là ảnh đối xứng của đường đi nét mảnh qua độ cao $9$ sau lần chạm thứ hai, và kết thúc tại $4k = 12$.
:::

::: example ex:dnkc-five-sets (Một đường đi thuộc năm tập)
Một đường đi có từ $+ - +$ thuộc $A_1, A_2, A_3, B_1, B_2$. Các dấu của năm tập này là $+ - +$ và $+ -$, với tổng bằng $1$.
:::

## Giới hạn

::: theorem thm:dnkc-kolmogorov (Phân phối giới hạn Kolmogorov) {lean="none: Mathlib không có cầu Brown"}
Cho $B$ là một cầu Brown trên $[0, 1]$. Với $x > 0$
$$ P \big( \sup \lvert B \rvert > x \big) = P \big( \sup \lvert B \rvert \ge x \big) = 2 \sum_{j=1}^\infty (-1)^{j+1} e^{-2 j^2 x^2} . $$ {#eq:dnkc-kolmogorov}
Cho $F$ là một hàm phân phối liên tục, và cho $F_n$ và $F_m'$ là các hàm phân phối thực nghiệm của hai mẫu độc lập từ $F$. Khi đó
$$ \sqrt n \, \sup_t \lvert F_n(t) - F(t) \rvert \Rightarrow \sup \lvert B \rvert , \qquad \sqrt{\tfrac{nm}{n + m}} \, \sup_t \lvert F_n(t) - F_m'(t) \rvert \Rightarrow \sup \lvert B \rvert , $$
trong đó hệ thức thứ hai đúng khi $n \to \infty$ và $m \to \infty$ theo bất kỳ cách nào.
:::

::: proof
*Một cận cho các số hạng.* Với $1 \le l \le n$
$$ \frac{\binom{2n}{n+l}}{\binom{2n}{n}} = \prod_{i=1}^l \Big( 1 - \frac{l}{n + i} \Big) \le \exp \Big( - \sum_{i=1}^l \frac{l}{n+i} \Big) \le e^{-l^2/(2n)} , $$ {#eq:dnkc-ratio}
vì $n + i \le 2n$. Nếu $l^2/n \to c$ thì lôgarit của tích là $-\frac{l^2}{n} + O(l^3/n^2)$, nên thương này tiến tới $e^{-c}$.

*Hai mẫu có cùng cỡ.* Cho $m = n$ và đặt $D = \sup_t \lvert F_n(t) - F_n'(t) \rvert$. Với $x > 0$, ta có $\sqrt{n/2} \, D \ge x$ khi và chỉ khi $n D \ge k$, trong đó $k = \lceil x \sqrt{2n} \rceil$. Trong @eq:dnkc-two-samples, thương với $l = jk$ tiến tới $e^{-2 j^2 x^2}$, vì $k^2/n \to 2x^2$, và theo @eq:dnkc-ratio, thương này không vượt quá $e^{-j^2 x^2}$. Vậy theo định lý hội tụ trội, $P(\sqrt{n/2} \, D \ge x)$ tiến tới chuỗi trong @eq:dnkc-kolmogorov.

*Cầu Brown.* Lấy dữ liệu đều. Khi đó
$$ \sqrt{n/2} \, (F_n - F_n') = \tfrac1{\sqrt2} \sqrt n \, (F_n - F) - \tfrac1{\sqrt2} \sqrt n \, (F_n' - F) . $$
Theo phần 2 của @cor:dnkc-slutsky và theo @prop:dnkc-mapping, vế trái hội tụ theo phân phối đến $(B - B')/\sqrt2$ với hai cầu Brown độc lập $B$ và $B'$. Đây là một quá trình Gauss có các quỹ đạo liên tục và có hiệp phương sai của $B$, nên nó là một cầu Brown. Do đó $\sqrt{n/2} \, D \Rightarrow \sup \lvert B \rvert$. Vậy chuỗi bằng $P(\sup \lvert B \rvert \ge x)$ với mỗi $x$ mà tại đó hàm này của $x$ liên tục. Đó là mọi $x > 0$, trừ một tập không quá đếm được. Chuỗi là một hàm liên tục, vì chuỗi hội tụ đều trên $[x_0, \infty)$ với $x_0 > 0$. Vậy hai hàm này trùng nhau với mọi $x > 0$, và không có $x > 0$ nào có xác suất dương.

*Các cỡ mẫu khác nhau.* Phân phối giới hạn thứ nhất suy ra từ @eq:dnkc-donsker-line và @prop:dnkc-mapping: $F$ nhận mọi giá trị trong $(0, 1)$, nên $\sup \lvert B \circ F \rvert = \sup \lvert B \rvert$. Đối với phân phối giới hạn thứ hai, ta viết
$$ \sqrt{\tfrac{nm}{n+m}} \, (F_n - F_m') = \sqrt{\tfrac{m}{n+m}} \sqrt n \, (F_n - F) - \sqrt{\tfrac{n}{n+m}} \sqrt m \, (F_m' - F) . $$
Mỗi dãy con có một dãy con tiếp theo mà dọc theo đó $\frac{n}{n+m} \to \lambda \in [0, 1]$. Dọc theo dãy này, giới hạn là $(\sqrt{1 - \lambda} \, B - \sqrt\lambda \, B') \circ F$, và quá trình này có cùng phân phối với $B \circ F$ với mọi $\lambda$.
:::

Phân phối của $\sup \lvert B \rvert$ là **phân phối Kolmogorov**. Hàm phân phối của nó là $K(x) = P(\sup \lvert B \rvert \le x)$, như đã được phát biểu mà không chứng minh trong @eq:perm-kolmogorov. Smirnov đã công bố một bảng của hàm này [@smirnov1948].

::: example ex:dnkc-exact-limit (Các xác suất đuôi chính xác và giới hạn)
Với $x = \frac kn \sqrt{n/2}$:

| $n$ | khoảng cách | xác suất chính xác | $x$ | giới hạn $1 - K(x)$ |
| --- | --- | --- | --- | --- |
| $20$ | $9/20$ | $0.0335$ | $1.4230$ | $0.0348$ |
| $50$ | $14/50$ | $0.0392$ | $1.4$ | $0.0397$ |
| $200$ | $28/200$ | $0.0396$ | $1.4$ | $0.0397$ |

Các điểm có $1 - K(x) = 0.1$, $0.05$ và $0.01$ là $1.2238$, $1.3581$ và $1.6276$. @fig:dnkc-kolmogorov cho thấy các phân phối này.
:::

::: figure fig:dnkc-kolmogorov {fig=p7-dnkc-kolmogorov width=0.85}
Hàm phân phối của $\sqrt{n/2} \, D$ cho hai mẫu cỡ $n = 10$ (các bậc thang nét mảnh) và $n = 100$ (các bậc thang nét đậm), được tính từ @eq:dnkc-two-samples, và giới hạn $K$ (đường cong trơn).
:::

::: example ex:dnkc-mean (Kỳ vọng)
Các tổng riêng của chuỗi nằm giữa $0$ và $2 e^{-2x^2}$, vì các số hạng giảm dần về giá trị tuyệt đối và đổi dấu luân phiên. Vậy ta có thể lấy tích phân từng số hạng:
$$ \begin{aligned} E \sup \lvert B \rvert &= \int_0^\infty P(\sup \lvert B \rvert > x) \, dx \\ &= 2 \sum_{j=1}^\infty (-1)^{j+1} \frac{\sqrt{\pi/2}}{2j} = \sqrt{\frac\pi2} \, \ln 2 = 0.8687 . \end{aligned} $$
:::

Khi chỉ xét một phía, một phép phản xạ là đủ: $P(\sup B > x) = e^{-2x^2}$ (@exr:dnkc-one-side).

## Các dải và các phân phối có bước nhảy

Gọi $x_\alpha$ là điểm thỏa mãn $1 - K(x_\alpha) = \alpha$. Khi đó dải $F_n(t) \pm x_\alpha / \sqrt n$ chứa một hàm phân phối liên tục $F$ cùng một lúc với mọi $t$, với một xác suất tiến tới $1 - \alpha$. Nếu $F$ có bước nhảy thì $\sup \lvert B \circ F \rvert \le \sup \lvert B \rvert$, và xác suất này tiến tới một giới hạn ít nhất bằng $1 - \alpha$. Nhưng khi đó phân phối giới hạn là một phân phối khác, và @exr:dnkc-jump tính một trường hợp.

::: check chk:dnkc-kolmogorov
1. Một đường đi có từ $- + - +$ thuộc bao nhiêu tập trong các tập $A_j$, $B_j$, và tổng các dấu của những tập đó bằng bao nhiêu?
2. Vì sao trước hết ta xét hai mẫu có cùng cỡ, chứ không xét một mẫu?
3. Hai mẫu cỡ $80$ và $120$ có khoảng cách lớn nhất $0.2$. Tìm $x$ và xác suất xấp xỉ.
:::
