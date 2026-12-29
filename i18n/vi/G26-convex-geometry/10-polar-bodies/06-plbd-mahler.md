---
title: "Các giả thuyết của Mahler"
source: content/G26-convex-geometry/10-polar-bodies/06-plbd-mahler.md
source_hash: "db9159f3"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Blaschke-Santaló là một cận trên. Mahler hỏi về giá trị nhỏ nhất của $\mathcal{P}$. Hai cận dưới mang tên ông:
$$ \operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge \frac{4^n}{n!} \quad \text{nếu } K = -K , \qquad \mathcal{P}(K) \ge \frac{(n + 1)^{n+1}}{(n!)^2} \quad \text{với mọi } K . $$
Hình lập phương đạt đến cận thứ nhất, và đơn hình đạt đến cận thứ hai. Trong không gian ba chiều, chương trình của chúng tôi cho $\mathcal{P} = 10.666667$ với hình lập phương, $7.111111 = 64/9$ với đơn hình và $17.545963$ với hình cầu. Trong mục này ta chứng minh cận thứ nhất cho các vật thể có các phép đối xứng của hình lập phương, và cho thấy ngoài hình lập phương còn nhiều vật thể khác đạt đến nó.

Giá trị của đơn hình có một chứng minh ngắn. Cho $S$ là một đơn hình đều có các đỉnh $v_0, \dots, v_n$ nằm trên mặt cầu đơn vị và có trọng tâm $0$. Khi đó $\sum_i v_i = 0$. Mọi cạnh có cùng độ dài, nên mọi $\langle v_i, v_j \rangle$ với $i \ne j$ bằng nhau, và $0 = \langle v_i, \sum_j v_j \rangle$ cho $\langle v_i, v_j \rangle = -1/n$. Hàm afin $\lambda_j(x) = (1 + n \langle v_j, x \rangle)/(n + 1)$ bằng $1$ tại $v_j$ và bằng $0$ tại các đỉnh khác, nên nó là tọa độ trọng tâm thứ $j$. Vậy $S = A^\circ$ với $A = \{ -n v_0, \dots, -n v_n \}$. Điểm $0$ nằm trong $\operatorname{conv} A$, nên phần 1 của @thm:plbd-bipolar cho $S^\circ = \operatorname{conv} A = -nS$.

Điểm Santaló của $S$ là trọng tâm $0$ của nó (@sec:plbd-santalo-point), nên $\mathcal{P}(S) = \operatorname{vol}(S) \operatorname{vol}(-nS) = n^n \operatorname{vol}(S)^2$. Các vectơ cạnh $v_i - v_0$ với $1 \le i \le n$ có ma trận Gram với các phần tử $(1 + \frac1n)(1 + \delta_{ij})$, và định thức của nó là $(1 + \frac1n)^n (n + 1)$. Thể tích của $S$ là $|\det(v_1 - v_0, \dots, v_n - v_0)|/n!$, nên
$$ \operatorname{vol}(S)^2 = \frac{(n + 1)^{n+1}}{n^n (n!)^2} , \qquad \mathcal{P}(S) = \frac{(n + 1)^{n+1}}{(n!)^2} . $$
Mỗi đơn hình trong $\mathbb{R}^n$ là ảnh của $S$ qua một ánh xạ afin khả nghịch, nên phần 5 của @thm:plbd-santalo-point cho cùng một giá trị với mọi đơn hình.

## Các vật thể không điều kiện

Một vật thể lồi $K \subseteq \mathbb{R}^n$ là một **vật thể không điều kiện** nếu $(\varepsilon_1 x_1, \dots, \varepsilon_n x_n) \in K$ với mọi $x \in K$ và mọi cách chọn dấu $\varepsilon_i = \pm 1$. Gọi $\mathbb{R}^n_+$ là tập các điểm có $x_i \ge 0$ với mọi $i$, và đặt $K_+ = K \cap \mathbb{R}^n_+$.

Cho $K$ là một vật thể không điều kiện có điểm trong. Khi đó $0$ là trung bình cộng của $2^n$ ảnh của một điểm trong qua các phép đổi dấu, nên $0 \in \operatorname{int} K$. Các phép đổi dấu biến $K_+$ thành $2^n$ ảnh. Các ảnh này phủ $K$ và chỉ gặp nhau trong các siêu phẳng tọa độ, nên $\operatorname{vol}(K) = 2^n \operatorname{vol}(K_+)$. Theo phần 4 của @prop:plbd-polar-rules với các ma trận chéo có các phần tử chéo là các dấu, $K^\circ$ cũng là một vật thể không điều kiện. Với $x \in K$, đặt $|x|_+ = (|x_1|, \dots, |x_n|)$, điểm này nằm trong $K_+$. Với $y \in \mathbb{R}^n_+$ ta có $\langle x, y \rangle \le \langle |x|_+, y \rangle$, nên
$$ y \in K^\circ_+ \iff y \in \mathbb{R}^n_+ \text{ và } \langle x, y \rangle \le 1 \text{ với mọi } x \in K_+ . $$ {#eq:plbd-plus}
Thiết diện $K \cap e_i^\perp$ bằng hình chiếu $K | e_i^\perp$: với $x \in K$, ảnh $x'$ của $x$ qua phép đối xứng qua $e_i^\perp$ nằm trong $K$, và hình chiếu của $x$ là trung điểm của $x$ và $x'$.

::: theorem thm:plbd-unconditional (Cận Mahler cho các vật thể không điều kiện) {lean="none: Mathlib không có tích thể tích"}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể không điều kiện có điểm trong. Khi đó $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge 4^n/n!$.
:::

Đây là kế hoạch của chứng minh, theo Meyer [@meyer1986].

- Từ một điểm $x \in K_+$, các nón trên các mặt $K_+ \cap e_i^\perp$ lấp đầy một phần của $K_+$. Điều này đưa một vectơ $y$ gồm các diện tích của các mặt vào $K^\circ_+$.
- Các nón tương tự cho $K^\circ$, dựng từ điểm $y$, cho một bất đẳng thức giữa diện tích các mặt của $K_+$ và của $K^\circ_+$.
- Các mặt này là phần dương của một vật thể không điều kiện trong số chiều $n - 1$ và phần dương của vật thể cực của nó, nên phép quy nạp áp dụng được.

::: proof
Ta chứng minh $\operatorname{vol}(K_+) \operatorname{vol}(K^\circ_+) \ge 1/n!$ bằng quy nạp theo $n$. Vì $4^n = 2^n \cdot 2^n$, đây là điều cần chứng minh. Với $n = 1$, $K = [-p, p]$ và $\operatorname{vol}(K_+) \operatorname{vol}(K^\circ_+) = p \cdot p^{-1} = 1$.

Cho $n \ge 2$, và gọi $a_i$ là thể tích $(n - 1)$ chiều của $F_i = K_+ \cap e_i^\perp$. Cho $x \in K_+$, và đặt $C_i = \operatorname{conv}(\{ x \} \cup F_i)$. Thiết diện của $C_i$ ở khoảng cách $t$ từ $e_i^\perp$ là một bản sao của $F_i$ co lại theo hệ số $1 - t/x_i$, nên @thm:fub-tonelli cho
$$ \operatorname{vol}(C_i) = \int_0^{x_i} \Big( 1 - \frac{t}{x_i} \Big)^{n-1} a_i \, dt = \frac{x_i a_i}{n} . $$
Gọi $I$ là tập các $i$ có $x_i > 0$. Một điểm $y = (1 - \lambda) x + \lambda f$ của $C_i$, với $f \in F_i$ và $i \in I$, có $y_i = (1 - \lambda) x_i$ và $y_j \ge (1 - \lambda) x_j$ với mọi $j$. Vậy $y_i/x_i \le y_j/x_j$ với mọi $j \in I$. Với $i \ne j$ trong $I$, tập $C_i \cap C_j$ nằm trong siêu phẳng $y_i/x_i = y_j/x_j$. Vì $C_i \subseteq K_+$,
$$ \operatorname{vol}(K_+) \ge \sum_{i \in I} \operatorname{vol}(C_i) = \frac1n \sum_{i=1}^n x_i a_i . $$
Điều này đúng với mọi $x \in K_+$, nên vectơ $y$ có $y_i = a_i/(n \operatorname{vol}(K_+))$ nằm trong $K^\circ_+$ theo @eq:plbd-plus.

Gọi $b_i$ là thể tích $(n - 1)$ chiều của $K^\circ_+ \cap e_i^\perp$. Cùng lập luận đó cho vật thể không điều kiện $K^\circ$ tại điểm $y \in K^\circ_+$ cho
$$ \operatorname{vol}(K^\circ_+) \ge \frac1n \sum_{i=1}^n y_i b_i = \frac{1}{n^2 \operatorname{vol}(K_+)} \sum_{i=1}^n a_i b_i . $$
Bây giờ, $K \cap e_i^\perp$ là một vật thể không điều kiện trong $E = e_i^\perp$ và có điểm trong. Vì nó bằng $K | e_i^\perp$, phần 1 của @prop:plbd-sections cho $(K \cap E)^{\circ_E} = K^\circ \cap E$. Phần dương của hai vật thể này là $F_i$ và $K^\circ_+ \cap e_i^\perp$. Vậy giả thiết quy nạp cho $a_i b_i \ge 1/(n - 1)!$, và
$$ \operatorname{vol}(K_+) \operatorname{vol}(K^\circ_+) \ge \frac{1}{n^2} \cdot \frac{n}{(n - 1)!} = \frac{1}{n!} . $$
:::

@fig:plbd-cones cho thấy các nón cho một vật thể trong mặt phẳng và cho vật thể cực của nó.

::: figure fig:plbd-cones {fig=g26-plbd-cones width=0.8}
Trái: phần tư $K_+$ của một vật thể không điều kiện, một điểm $x$ và hai nón từ $x$ trên các mặt nằm trên hai trục. Phải: phần tư tương ứng của vật thể cực, điểm $y$ có $y_i = a_i/(2 \operatorname{vol}(K_+))$ và hai nón của nó. Các nón không chồng lên nhau.
:::

Với hình lập phương $[-1, 1]^n$, mỗi $a_i$ bằng $1$, và $y = (1/n, \dots, 1/n)$ nằm trên biên của đơn hình $K^\circ_+$. Mọi bất đẳng thức trong chứng minh đều là đẳng thức.

## Đa diện Hanner

Ngoài hình lập phương, còn nhiều vật thể khác đạt đến cận này. Cho $K \subseteq \mathbb{R}^k$ và $L \subseteq \mathbb{R}^l$ là các vật thể lồi có $0$ là điểm trong. Ta viết $K \times L \subseteq \mathbb{R}^{k+l}$ cho tích của chúng, và $K \oplus L$ cho bao lồi của $(K \times \{ 0 \}) \cup (\{ 0 \} \times L)$.

Đoạn thẳng $[-1, 1]$ là một **đa diện Hanner** trong $\mathbb{R}^1$. Nếu $H \subseteq \mathbb{R}^k$ và $H' \subseteq \mathbb{R}^l$ là các đa diện Hanner, thì $H \times H'$ và $H \oplus H'$ là các đa diện Hanner trong $\mathbb{R}^{k+l}$, và $TH$ cũng vậy với mỗi ánh xạ tuyến tính khả nghịch $T$ của $\mathbb{R}^k$. Hình lập phương và đa diện chữ thập là các đa diện Hanner.

::: proposition prop:plbd-hanner (Tích, bao lồi và đa diện Hanner) {lean="none: Mathlib không có tích thể tích"}
Cho $K \subseteq \mathbb{R}^k$ và $L \subseteq \mathbb{R}^l$ là các vật thể lồi có $0$ là điểm trong. Khi đó:

1. $(K \times L)^\circ = K^\circ \oplus L^\circ$ và $(K \oplus L)^\circ = K^\circ \times L^\circ$.
2. $\operatorname{vol}(K \times L) \operatorname{vol}((K \times L)^\circ) = \operatorname{vol}(K) \operatorname{vol}(K^\circ) \operatorname{vol}(L) \operatorname{vol}(L^\circ) \dfrac{k! \, l!}{(k + l)!}$.
3. Mỗi đa diện Hanner $H \subseteq \mathbb{R}^n$ thỏa mãn $H = -H$, đa diện cực của nó là một đa diện Hanner, và $\operatorname{vol}(H) \operatorname{vol}(H^\circ) = 4^n/n!$.
:::

::: proof
Phần 1. Cận trên đúng của $\langle x_1, y_1 \rangle + \langle x_2, y_2 \rangle$ trên $K \times L$ là $h_K(y_1) + h_L(y_2)$, nên $(y_1, y_2) \in (K \times L)^\circ$ khi và chỉ khi $h_K(y_1) + h_L(y_2) \le 1$. Một điểm $\lambda (y_1', 0) + (1 - \lambda)(0, y_2')$ với $y_1' \in K^\circ$ và $y_2' \in L^\circ$ thỏa mãn điều kiện này. Ngược lại, cho $\alpha = h_K(y_1)$ và $\beta = h_L(y_2)$ với $\alpha + \beta \le 1$. Vì $0 \in \operatorname{int} K$, $\alpha = 0$ chỉ khi $y_1 = 0$, và với $\beta$ cũng vậy. Nếu $\alpha, \beta > 0$, thì
$$ (y_1, y_2) = \alpha \, (y_1/\alpha, 0) + \beta \, (0, y_2/\beta) + (1 - \alpha - \beta) \, (0, 0) $$
nằm trong $K^\circ \oplus L^\circ$, và các trường hợp khác tương tự. Khẳng định thứ hai suy ra từ khẳng định thứ nhất cho $K^\circ$ và $L^\circ$ và từ @thm:plbd-bipolar.

Phần 2. Theo @thm:fub-tonelli, $\operatorname{vol}(K \times L) = \operatorname{vol}(K) \operatorname{vol}(L)$. Theo phần 1, và theo phần 1 của @prop:plbd-radial cho $K^\circ$ và $L^\circ$ cùng với @thm:plbd-bipolar, $(K \times L)^\circ$ là tập các $(y_1, y_2)$ thỏa mãn $\| y_1 \|_{K^\circ} + \| y_2 \|_{L^\circ} \le 1$. Thiết diện của nó tại $y_1 \in K^\circ$ là $(1 - \| y_1 \|_{K^\circ}) L^\circ$. Theo tọa độ cực (@thm:cvar-polar) và phần 3 của @prop:plbd-radial, $\int_{K^\circ} \phi(\| y \|_{K^\circ}) \, dy = k \operatorname{vol}(K^\circ) \int_0^1 \phi(s) s^{k-1} \, ds$ với mọi hàm liên tục $\phi$. Vậy
$$ \operatorname{vol}((K \times L)^\circ) = \operatorname{vol}(L^\circ) \, k \operatorname{vol}(K^\circ) \int_0^1 (1 - s)^l s^{k-1} \, ds = \operatorname{vol}(K^\circ) \operatorname{vol}(L^\circ) \frac{k! \, l!}{(k + l)!} , $$
trong đó $l$ lần tích phân từng phần cho giá trị của tích phân.

Phần 3. Ta dùng quy nạp theo cách dựng. Với $[-1, 1]$ các khẳng định đúng, và tích là $2 \cdot 2 = 4$. Phần 1 ở trên và phần 4 của @prop:plbd-polar-rules cho thấy vật thể cực của $H \times H'$, $H \oplus H'$ và $TH$ là $H^\circ \oplus H'^\circ$, $H^\circ \times H'^\circ$ và $(T^{\mathsf T})^{-1} H^\circ$, và chúng là các đa diện Hanner. Theo phần 2, giá trị của $H \times H'$ là
$$ \frac{4^k}{k!} \cdot \frac{4^l}{l!} \cdot \frac{k! \, l!}{(k + l)!} = \frac{4^{k+l}}{(k + l)!} . $$
Vật thể $H \oplus H'$ là vật thể cực của tích $H^\circ \times H'^\circ$ của hai đa diện Hanner, nên nó có cùng giá trị này. Một ánh xạ tuyến tính không làm thay đổi giá trị. Tính đối xứng là hiển nhiên ở mỗi bước.
:::

Trong $\mathbb{R}^3$, sai khác một ánh xạ tuyến tính, cách dựng này chỉ cho hình lập phương và đa diện chữ thập. Với $I = [-1, 1]$, vật thể $I \times (I \oplus I)$ là một hình lăng trụ có đáy là hình vuông, và $I \oplus (I \times I)$ là một hình chóp kép có đáy là hình vuông.

::: check chk:plbd-mahler

1. Kiểm tra @eq:plbd-plus cho hình vuông $[-1, 1]^2$ và điểm $y = (\frac12, \frac12)$.
2. Dùng phần 2 của @prop:plbd-hanner để tính $\operatorname{vol}(K) \operatorname{vol}(K^\circ)$ cho hình trụ $K = B_2 \times [-1, 1]$ trong $\mathbb{R}^3$, trong đó $B_2$ là hình tròn đơn vị.
3. Vì sao trong chứng minh của @thm:plbd-unconditional, $x$ phải nằm trong $K_+$ chứ không chỉ trong $K$?
:::
