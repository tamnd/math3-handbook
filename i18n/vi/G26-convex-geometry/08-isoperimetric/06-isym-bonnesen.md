---
title: "Bất đẳng thức Bonnesen"
source: content/G26-convex-geometry/08-isoperimetric/06-isym-bonnesen.md
source_hash: "7fb3bbf0"
translator: agent
reviewed_by: ""
---

Bất đẳng thức đẳng chu nói rằng $L^2 - 4\pi A \ge 0$ với một vật thể lồi trong mặt phẳng, có chu vi $L$ và diện tích $A$. Trong mặt phẳng có một điều mạnh hơn: hiệu này còn chặn khoảng cách từ vật thể tới một hình tròn. Ta đo khoảng cách này bằng bán kính nội tiếp $r$ và bán kính ngoại tiếp $R$ của @def:isym-radii.

::: theorem thm:isym-bonnesen (Bất đẳng thức Bonnesen) {lean="none: Mathlib không có chu vi của vật thể lồi"}
Cho $K \subseteq \mathbb{R}^2$ là một vật thể lồi có diện tích $A$, chu vi $L$, bán kính nội tiếp $r$ và bán kính ngoại tiếp $R$. Khi đó
$$ L^2 - 4\pi A \ge \pi^2 (R - r)^2 . $$ {#eq:isym-bonnesen}
:::

Đây là **bất đẳng thức Bonnesen**. Nếu $L^2 = 4\pi A$, thì $R = r$. Vì $K$ là tập compact, cận trên đúng và cận dưới đúng trong @def:isym-radii đều đạt được, nên có các hình tròn $x + rB \subseteq K$ và $y + rB \supseteq K$. Hai hình tròn như vậy có cùng bán kính thì phải trùng nhau, nên $K$ là một hình tròn. Điều này lại cho trường hợp dấu bằng xảy ra của @thm:isym-isoperimetric trong mặt phẳng. Với hình vuông đơn vị, $L^2 - 4\pi A = 16 - 4\pi = 3.4336$ và $\pi^2 (\frac{\sqrt2}{2} - \frac12)^2 = 0.4233$. Với hình chữ nhật có các cạnh $2$ và $1$, hai số đó là $36 - 8\pi = 10.8673$ và $\pi^2 (\frac{\sqrt5}{2} - \frac12)^2 = 3.7699$.

## Đếm điểm trên các đường tròn

Chứng minh đếm các điểm mà một đường tròn bán kính $t$ cắt biên, như trong @fig:isym-bonnesen, rồi lấy tích phân số này theo tâm của các đường tròn. Với $x \in \mathbb{R}^2$ và $t > 0$, đặt $C(x, t) = \{y : |y - x| = t\}$. Với một tập $E \subseteq \mathbb{R}^2$, gọi $N_E(x)$ là số điểm của $E \cap C(x, t)$, một số trong $\{0, 1, 2, \dots\} \cup \{\infty\}$.

::: lemma lem:isym-segment-count (Các đường tròn cắt một đoạn thẳng) {lean="none: Mathlib không có tích phân này"}
Cho $e$ là một đoạn thẳng có độ dài $a$ trong mặt phẳng, và cho $t > 0$. Khi đó $\int_{\mathbb{R}^2} N_e(x) \, dx = 4at$.
:::

::: proof
Theo @prop:cvar-rotation và tính bất biến của diện tích qua các phép tịnh tiến, ta có thể cho $e = [0, a] \times \{0\}$. Viết $x = (x_1, x_2)$. Nếu $|x_2| > t$, đường tròn $C(x, t)$ không cắt đường thẳng $\mathbb{R} \times \{0\}$. Nếu $|x_2| < t$, nó cắt đường thẳng này tại hai điểm $x_1 \pm s$ với $s = \sqrt{t^2 - x_2^2}$. Vậy ngoài tập có độ đo không $|x_2| = t$, $N_e(x)$ là số điểm trong hai điểm $x_1 + s$ và $x_1 - s$ nằm trong $[0, a]$. Với $x_2$ cố định, tích phân theo $x_1$ bằng $a + a$. Theo @thm:fub-tonelli, tích phân bằng $\int_{-t}^{t} 2a \, dx_2 = 4at$.
:::

::: figure fig:isym-bonnesen {fig=g26-isym-bonnesen width=0.75}
Một đa giác lồi $P$ và một đường tròn bán kính $t$ với $r \le t \le R$. Tâm $x$ của đường tròn nằm trong $P + tB$, và đường tròn cắt biên của $P$ tại một số chẵn điểm, ở đây là bốn điểm.
:::

## Chứng minh

::: proof
Bước 1: đa giác. Cho $P$ là một đa giác lồi có điểm trong, với diện tích $A$, chu vi $L$, bán kính nội tiếp $r$ và bán kính ngoại tiếp $R$, và cho $r \le t \le R$, $t > 0$. Biên $\partial P$ là hợp của các cạnh, và một điểm của $\partial P$ không phải là đỉnh thì nằm trong đúng một cạnh. Vậy $N_{\partial P}(x) = \sum_e N_e(x)$, trừ khi $x$ cách một đỉnh một khoảng $t$, và các điểm $x$ như vậy lập thành một tập có độ đo không. Mỗi $N_e$ đo được theo công thức trong chứng minh của @lem:isym-segment-count, nên $N_{\partial P}$ cũng đo được, và bổ đề cho
$$ \int_{\mathbb{R}^2} N_{\partial P}(x) \, dx = 4Lt . $$

Bước 2: mỗi đường tròn có tâm trong $P + tB$ cắt $\partial P$. Cho $x \in P + tB$, tức là có một điểm của $P$ nằm trong hình tròn $x + tB$, và giả sử $C = C(x, t)$ không cắt $\partial P$. Đường tròn liên thông và nằm trong hợp của hai tập mở rời nhau $\operatorname{int} P$ và $\mathbb{R}^2 \setminus P$, nên nó nằm trong một trong hai tập đó. Nếu $C \subseteq \operatorname{int} P$, thì cả một lân cận $C + \varepsilon B$ nằm trong $P$, vì $C$ là tập compact. Hình tròn $x + (t + \varepsilon)B$ là bao lồi của đường tròn $C(x, t + \varepsilon)$, và đường tròn này nằm trong $C + \varepsilon B$, nên $x + (t + \varepsilon)B \subseteq P$. Khi đó $r \ge t + \varepsilon > r$, điều này sai. Nếu $C \subseteq \mathbb{R}^2 \setminus P$, thì tập liên thông $P$ không cắt $C$ và cắt hình tròn mở $x + \operatorname{int}(tB)$, nên nó nằm trong hình tròn mở này. Vì $P$ là tập compact, $P \subseteq x + (t - \varepsilon)B$ với một $\varepsilon > 0$ nào đó. Khi đó $R \le t - \varepsilon < R$, điều này sai.

Bước 3: hầu hết mọi đường tròn như vậy cắt $\partial P$ ít nhất hai lần. Gọi $Z$ là hợp của các đường tròn bán kính $t$ có tâm tại các đỉnh của $P$ và các đường thẳng cách các đường thẳng chứa các cạnh một khoảng $t$. Nó là một tập có độ đo không. Cho $x \in (P + tB) \setminus Z$ và $C = C(x, t)$. Mỗi đường thẳng cắt $C$ tại nhiều nhất hai điểm, nên $N_{\partial P}(x)$ hữu hạn. Mỗi điểm $y \in C \cap \partial P$ nằm trong phần trong tương đối của một cạnh $e$, và $C$ không tiếp xúc với đường thẳng chứa $e$ tại $y$. Gần $y$, đa giác $P$ trùng với nửa mặt phẳng của $e$, vì theo phần 1 của @thm:pltp-facets, các bất đẳng thức của các cạnh khác là ngặt tại $y$. Vậy trên $C$ gần $y$, các điểm ở một phía của $y$ nằm trong $\operatorname{int} P$, còn các điểm ở phía kia nằm ngoài $P$. Giữa hai giao điểm kề nhau, cung mở của $C$ không cắt $\partial P$, nên nó nằm trong $\operatorname{int} P$ hoặc nằm ngoài $P$. Do đó, khi đi một vòng quanh $C$, các cung đổi giữa trong và ngoài tại mỗi giao điểm, và số lần đổi là số chẵn. Theo bước 2, số này ít nhất là $1$, nên $N_{\partial P}(x) \ge 2$.

Bước 4: tam thức bậc hai. Theo bước 3 và bước 1, $2\operatorname{vol}(P + tB) \le \int_{P + tB} N_{\partial P} \le 4Lt$. Trong mặt phẳng, @thm:mixv-steiner và @def:isym-surface-area cho $\operatorname{vol}(P + tB) = A + Lt + \pi t^2$. Vậy
$$ q(t) = \pi t^2 - L t + A = \pi \Big( t - \frac{L}{2\pi} \Big)^2 - \frac{L^2 - 4\pi A}{4\pi} \le 0 \quad \text{với } r \le t \le R . $$ {#eq:isym-bonnesen-quadratic}
Giá trị $q(r) \le 0$ cho $L^2 - 4\pi A \ge 0$, và khi đó $q(t) \le 0$ khi và chỉ khi $t$ nằm giữa hai nghiệm $\frac{L}{2\pi} \pm \frac{1}{2\pi}\sqrt{L^2 - 4\pi A}$. Cả $r$ lẫn $R$ đều nằm trong khoảng này, nên $R - r \le \frac1\pi \sqrt{L^2 - 4\pi A}$, và đây là @eq:isym-bonnesen cho $P$.

Bước 5: mọi vật thể lồi. Nếu $K$ là một đoạn thẳng có độ dài $a$, thì $L = 2a$, $A = 0$, $r = 0$ và $R = \frac{a}{2}$, và $4a^2 \ge \frac{\pi^2 a^2}{4}$. Nếu $K$ là một điểm, cả hai vế bằng $0$. Vậy xét trường hợp $K$ có điểm trong. Sau một phép tịnh tiến, ta có thể coi $0 \in \operatorname{int} K$. Theo phần 2 của @thm:cbod-polytopes, có các đa giác $P_k$ với $P_k \subseteq K \subseteq (1 + \frac1k)P_k$. Chúng có điểm trong, và $P_k \to K$. Diện tích liên tục theo @prop:cbod-volume, và chu vi liên tục theo phần 1 của @prop:isym-surface-area. Các bán kính cũng liên tục: cho $d_H(M, N) \le \varepsilon$. Nếu $N \subseteq y + RB$, thì $M \subseteq N + \varepsilon B \subseteq y + (R + \varepsilon) B$. Nếu $x + \varrho B \subseteq N$ với $\varrho \ge \varepsilon$, thì $h_M \ge h_N - \varepsilon \ge h_{x + (\varrho - \varepsilon)B}$ trên các vectơ đơn vị, nên $x + (\varrho - \varepsilon) B \subseteq M$ theo @eq:cbod-body-of-h. Vậy $|R(M) - R(N)| \le \varepsilon$ và $|r(M) - r(N)| \le \varepsilon$. Bây giờ cho $k \to \infty$ trong @eq:isym-bonnesen cho $P_k$.
:::

Tam thức bậc hai @eq:isym-bonnesen-quadratic cho nhiều thông tin hơn @eq:isym-bonnesen. Chẳng hạn, $q(r) \le 0$ cho $L^2 - 4\pi A \ge (L - 2\pi r)^2$ (@exr:isym-bonnesen-r). Với hình vuông đơn vị, $L - 2\pi r = 4 - \pi = 0.8584$, và $(4 - \pi)^2 = 0.7369$ là một cận tốt hơn $0.4233$.

Ý tưởng đếm các giao điểm với các đường tròn di động là chứng minh bằng hình học tích phân của Santaló. Gage [@gage2024] điểm lại chứng minh này, viết tam thức bậc hai dưới dạng phiếm hàm Bonnesen $B(r) = -\pi r^2 + Lr - A = -q(r)$, và cho một cách mới để chứng minh $B \ge 0$ trên toàn bộ khoảng từ $r$ tới $R$. Ở bước 2 trên, ta dùng các định nghĩa của $r$ và $R$ cho việc này.

::: check chk:isym-bonnesen

1. Kiểm tra @eq:isym-bonnesen cho tam giác đều cạnh $1$, với $r = \frac{1}{2\sqrt3}$ và $R = \frac{1}{\sqrt3}$.
2. Bước 3 dùng điều kiện $x \notin Z$ ở đâu?
3. Với những vật thể lồi nào trong mặt phẳng thì vế phải của @eq:isym-bonnesen bằng $0$?
:::
