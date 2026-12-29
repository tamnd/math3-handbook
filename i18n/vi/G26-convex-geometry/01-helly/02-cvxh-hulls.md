---
title: "Bao lồi và số chiều"
source: content/G26-convex-geometry/01-helly/02-cvxh-hulls.md
source_hash: "59506f7a"
translator: agent
reviewed_by: ""
---

Một tập $C \subseteq \mathbb{R}^n$ là một [[convex-set|tập lồi]] nếu $(1 - t)a + tb \in C$ với mọi $a, b \in C$ và mọi $t \in [0, 1]$. Vậy $C$ chứa đoạn thẳng nối hai điểm bất kỳ của nó. Tập rỗng là tập lồi, và giao của các tập lồi cũng là tập lồi. Một tổ hợp lồi của các điểm $x_1, \dots, x_m$ là một tổng $\lambda_1 x_1 + \dots + \lambda_m x_m$ với mọi $\lambda_i \ge 0$ và $\lambda_1 + \dots + \lambda_m = 1$. Điểm $(1, 1)$ là một tổ hợp lồi của $(0, 0)$, $(3, 0)$ và $(0, 3)$, với cả ba hệ số bằng $1/3$.

Bao lồi $\operatorname{conv} A$ của một tập $A \subseteq \mathbb{R}^n$ là giao của mọi tập lồi chứa $A$. Đó là tập lồi nhỏ nhất chứa $A$. Tập rỗng là tập lồi, nên $\operatorname{conv} \varnothing = \varnothing$.

::: proposition prop:cvxh-combinations (Bao lồi là tập các tổ hợp lồi) {lean="none: Mathlib có kết quả này dưới tên convexHull_eq"}
Với mỗi $A \subseteq \mathbb{R}^n$, bao lồi $\operatorname{conv} A$ là tập mọi tổ hợp lồi của hữu hạn điểm của $A$.
:::

::: proof
Gọi $K$ là tập các tổ hợp này. Mỗi điểm $a \in A$ là tổ hợp $1 \cdot a$, nên $A \subseteq K$. Tập $K$ là tập lồi. Thật vậy, cho $x = \sum_i \lambda_i x_i$ và $y = \sum_j \mu_j y_j$ là hai tổ hợp, và cho $t \in [0, 1]$. Khi đó $(1 - t)x + ty$ là một tổ hợp của các điểm $x_i$ và $y_j$ với các hệ số $(1 - t)\lambda_i$ và $t\mu_j$. Các hệ số này không âm, và tổng của chúng là $(1 - t) + t = 1$. Vậy $\operatorname{conv} A \subseteq K$.

Bây giờ cho $C$ là một tập lồi với $A \subseteq C$. Ta chứng minh bằng quy nạp theo $m$ rằng $C$ chứa mọi tổ hợp lồi $x = \lambda_1 x_1 + \dots + \lambda_m x_m$ của các điểm của $A$. Với $m = 1$ ta có $x = x_1$. Cho $m \ge 2$. Nếu $\lambda_m = 1$, thì $x = x_m$. Nếu không, đặt $s = 1 - \lambda_m > 0$ và
$$y = \frac{\lambda_1}{s} x_1 + \dots + \frac{\lambda_{m-1}}{s} x_{m-1}.$$
Các hệ số của $y$ không âm và có tổng $1$, nên $y \in C$ theo giả thiết quy nạp. Khi đó $x = s y + \lambda_m x_m$ nằm trên đoạn thẳng từ $y$ đến $x_m$, nên $x \in C$. Vậy $K \subseteq C$ với mọi tập $C$ như vậy, và $K \subseteq \operatorname{conv} A$.
:::

## Bao afin và số chiều

Một tổ hợp afin của $x_1, \dots, x_m$ là một tổng $\sum_i \lambda_i x_i$ với $\sum_i \lambda_i = 1$, và bây giờ các $\lambda_i$ có thể âm. Các tổ hợp afin của hai điểm khác nhau lấp đầy đường thẳng đi qua chúng.

::: definition def:cvxh-affine-hull (Bao afin) {lean="none: Mathlib có khái niệm này dưới tên affineSpan"}
Bao afin $\operatorname{aff} A$ của một tập $A \subseteq \mathbb{R}^n$ là tập mọi tổ hợp afin của hữu hạn điểm của $A$. Vậy $\operatorname{aff} \varnothing = \varnothing$.
:::

Cố định một điểm $x_0 \in A$, và gọi $W = \operatorname{span}(A - x_0)$ là bao tuyến tính của các vectơ $a - x_0$ với $a \in A$. Khi đó
$$\operatorname{aff} A = x_0 + W.$$
Thật vậy, $\sum_i \lambda_i x_i = x_0 + \sum_i \lambda_i (x_i - x_0)$ khi $\sum_i \lambda_i = 1$. Ngược lại, $x_0 + \sum_i \mu_i (x_i - x_0)$ là tổ hợp afin có hệ số $1 - \sum_i \mu_i$ tại $x_0$ và $\mu_i$ tại $x_i$. Không gian $W$ là tập các hiệu $y - z$ với $y, z \in \operatorname{aff} A$, nên nó không phụ thuộc vào $x_0$. Theo cùng công thức đó, một tổ hợp afin của các điểm của $\operatorname{aff} A$ lại nằm trong $\operatorname{aff} A$.

Tập $x_0 + W$ là tập đóng. Theo @thm:complement ta có $W = (W^\perp)^\perp$. Nếu $w_k \in W$ và $w_k \to w$, thì $\langle w, v \rangle = \lim_k \langle w_k, v \rangle = 0$ với mọi $v \in W^\perp$, nên $w \in W$. Vậy $W$ là tập đóng theo @prop:top-closed-sequences, và ảnh tịnh tiến của nó cũng vậy.

Số chiều $\dim A$ của một tập khác rỗng $A$ là $\dim W$. Ta đặt $\dim \varnothing = -1$. Trong chương này ta dùng nó chủ yếu cho một tập lồi $C$, và khi đó $\dim C$ là số chiều của bao afin của $C$. Một đoạn thẳng trong $\mathbb{R}^3$ có số chiều $1$, và một tam giác có số chiều $2$.

Các điểm $x_0, \dots, x_k$ là độc lập afin nếu các số $\mu_0, \dots, \mu_k$ thỏa
$$\sum_{i=0}^{k} \mu_i x_i = 0 \quad \text{và} \quad \sum_{i=0}^{k} \mu_i = 0$$
chỉ có thể là $\mu_0 = \dots = \mu_k = 0$. Một họ $(\mu_i)$ có hai tổng này bằng $0$ là một hệ thức afin của các điểm. Vì $\sum_i \mu_i (x_i, 1) = (\sum_i \mu_i x_i, \sum_i \mu_i)$, các điểm độc lập afin khi và chỉ khi các vectơ $(x_i, 1) \in \mathbb{R}^{n+1}$ độc lập tuyến tính. Chúng cũng độc lập afin khi và chỉ khi $x_1 - x_0, \dots, x_k - x_0$ độc lập tuyến tính: một hệ thức $\sum_{i \ge 1} \mu_i (x_i - x_0) = 0$ chính là hệ thức afin với $\mu_0 = -\sum_{i \ge 1} \mu_i$. Chẳng hạn, $(0, 0)$, $(1, 0)$ và $(0, 1)$ độc lập afin, nhưng $(0, 0)$, $(1, 1)$ và $(2, 2)$ thì không.

::: lemma lem:cvxh-affine-relation (Quá nhiều điểm thì có một hệ thức afin) {lean="none: một bước ngắn của đại số tuyến tính"}
Cho $x_1, \dots, x_m$ nằm trong một không gian con afin $x_0 + W$ của $\mathbb{R}^n$ với $\dim W = d$, và cho $m \ge d + 2$. Khi đó các điểm có một hệ thức afin $(\mu_i)$ trong đó không phải mọi $\mu_i$ đều bằng $0$. Nói riêng, mỗi $m \ge n + 2$ điểm của $\mathbb{R}^n$ có một hệ thức như vậy.
:::

::: proof
Có $m - 1 \ge d + 1$ vectơ $x_2 - x_1, \dots, x_m - x_1$, và chúng nằm trong $W$. Theo @thm:exchange, một không gian có số chiều $d$ không có $d + 1$ vectơ độc lập tuyến tính. Vậy các vectơ này phụ thuộc tuyến tính, và theo nhận xét ở trên, các điểm không độc lập afin.
:::

Bây giờ cho $A$ khác rỗng với $\dim A = k$, và cố định $x_0 \in A$. Chọn các điểm $x_1, \dots, x_j \in A$ sao cho $x_1 - x_0, \dots, x_j - x_0$ độc lập tuyến tính và $j$ lớn nhất có thể. Theo @thm:exchange ta có $j \le k$. Mỗi $a - x_0$ với $a \in A$ nằm trong bao tuyến tính của các vectơ này, vì nếu không thì @prop:add-vector sẽ cho một danh sách dài hơn. Vậy các vectơ này sinh ra $W$, chúng là một cơ sở, và $j = k$. Do đó $A$ chứa $k + 1$ điểm độc lập afin, và $\operatorname{aff}\{x_0, \dots, x_k\} = x_0 + W = \operatorname{aff} A$.

Bao lồi của $k + 1$ điểm độc lập afin là một **đơn hình** có số chiều $k$, và các điểm đó là các đỉnh của nó. Một đơn hình có số chiều $1$ là một đoạn thẳng, có số chiều $2$ là một tam giác, và có số chiều $3$ là một tứ diện. Đơn hình chuẩn trong $\mathbb{R}^{k+1}$ là bao lồi của các vectơ đơn vị $e_1, \dots, e_{k+1}$.

## Phần trong tương đối

Một đoạn thẳng trong mặt phẳng không có điểm trong nào, nhưng nó mở bên trong đường thẳng chứa nó. Phần trong tương đối dùng ý tưởng này.

::: definition def:cvxh-relative-interior (Phần trong tương đối) {lean="none: Mathlib có khái niệm này dưới tên intrinsicInterior"}
Cho $A \subseteq \mathbb{R}^n$. Phần trong tương đối $\operatorname{relint} A$ là tập các điểm $x \in A$ sao cho có một $\varepsilon > 0$ với $B(x, \varepsilon) \cap \operatorname{aff} A \subseteq A$.
:::

Nếu $\operatorname{aff} A = \mathbb{R}^n$, thì $\operatorname{relint} A = \operatorname{int} A$. Phần trong tương đối của một điểm là chính điểm đó, vì $\operatorname{aff}\{x\} = \{x\}$. Phần trong tương đối của đoạn thẳng từ $(0, 0)$ đến $(2, 0)$ là đoạn thẳng đó bỏ đi hai đầu mút.

::: proposition prop:cvxh-relative-interior (Phần trong tương đối khác rỗng) {lean="none: Mathlib có kết quả này dưới tên Set.Nonempty.intrinsicInterior"}
Cho $C \subseteq \mathbb{R}^n$ là một tập lồi khác rỗng với $\dim C = k$, và cho $x_0, \dots, x_k \in C$ độc lập afin. Khi đó trọng tâm $b = \frac{1}{k+1}(x_0 + \dots + x_k)$ nằm trong $\operatorname{relint} C$. Nói riêng, $\operatorname{relint} C \ne \varnothing$.
:::

::: proof
Với $k = 0$ ta có $C = \{x_0\} = \operatorname{relint} C$. Cho $k \ge 1$, và đặt $T(t) = \sum_{i=1}^{k} t_i (x_i - x_0)$ với $t \in \mathbb{R}^k$. Ánh xạ $T$ tuyến tính và là đơn ánh, vì các vectơ $x_i - x_0$ độc lập tuyến tính. Nó biến $\mathbb{R}^k$ lên không gian $W$ với $\operatorname{aff} C = x_0 + W$, vì $\dim W = k$. Hàm $t \mapsto |T(t)|$ liên tục và dương trên mặt cầu đơn vị của $\mathbb{R}^k$, là một tập compact. Theo @thm:extreme-value-rn, hàm này có một giá trị nhỏ nhất $c > 0$ ở đó, và do đó $|T(t)| \ge c |t|$ với mọi $t$.

Đặt $\varepsilon = c/(k(k+1))$, và cho $y \in \operatorname{aff} C$ với $|y - b| < \varepsilon$. Viết $y = x_0 + T(t)$, và đặt $\beta = (\frac{1}{k+1}, \dots, \frac{1}{k+1})$, để $b = x_0 + T(\beta)$. Khi đó $|t - \beta| \le |y - b|/c < 1/(k(k+1))$. Do đó mỗi $t_i > \frac{1}{k+1} - \frac{1}{k(k+1)} \ge 0$, và
$$1 - \sum_{i=1}^{k} t_i = \frac{1}{k+1} - \sum_{i=1}^{k} (t_i - \beta_i) > \frac{1}{k+1} - \frac{k}{k(k+1)} = 0.$$
Vậy $y = (1 - \sum_i t_i) x_0 + \sum_i t_i x_i$ là một tổ hợp lồi của các điểm của $C$, và $y \in C$ theo @prop:cvxh-combinations.
:::

Bổ đề tiếp theo là công cụ cho mọi việc về sau với phần trong tương đối. Ở đây $\overline{C}$ là bao đóng của $C$.

::: lemma lem:cvxh-segment (Bổ đề đoạn thẳng) {lean="none: Mathlib có dạng cho phần trong dưới tên Convex.openSegment_interior_closure_subset_interior"}
Cho $C$ là tập lồi, $x \in \operatorname{relint} C$ và $y \in \overline{C}$. Khi đó $(1 - t)x + ty \in \operatorname{relint} C$ với mọi $t \in [0, 1)$. Vậy đoạn thẳng từ $x$ đến $y$, bỏ đi điểm $y$, nằm trong $\operatorname{relint} C$.
:::

::: proof
Chọn $\varepsilon > 0$ với $B(x, \varepsilon) \cap \operatorname{aff} C \subseteq C$, cố định $t \in [0, 1)$, và đặt $w = (1 - t)x + ty$. Đặt $\delta = (1 - t)\varepsilon/2$. Vì $y \in \overline{C}$, có một điểm $y' \in C$ với $t|y - y'| < \delta$. Cho $z \in \operatorname{aff} C$ với $|z - w| < \delta$, và đặt
$$u = \frac{z - t y'}{1 - t}.$$
Khi đó $u$ là một tổ hợp afin của $z$ và $y'$, nên $u \in \operatorname{aff} C$. Ngoài ra $(1 - t)(u - x) = z - w + t(y - y')$, nên
$$|u - x| < \frac{\delta + \delta}{1 - t} = \varepsilon.$$
Do đó $u \in C$, và $z = (1 - t)u + ty'$ nằm trong $C$. Điều này cũng đúng với $z = w$, nên $w \in C$ và $B(w, \delta) \cap \operatorname{aff} C \subseteq C$.
:::

::: proposition prop:cvxh-closure (Bao đóng và phần trong tương đối) {lean="none: Mathlib có một số phần của nó, chẳng hạn Convex.closure"}
Cho $C \subseteq \mathbb{R}^n$ là tập lồi. Khi đó:

1. $\overline{C}$ là tập lồi;
2. $\operatorname{aff} \overline{C} = \operatorname{aff} C$, nên $\dim \overline{C} = \dim C$;
3. $\operatorname{relint} \overline{C} = \operatorname{relint} C$;
4. $\overline{\operatorname{relint} C} = \overline{C}$.
:::

::: proof

1. Cho $a, b \in \overline{C}$, $t \in [0, 1]$ và $\varepsilon > 0$. Chọn $a', b' \in C$ với $|a - a'| < \varepsilon$ và $|b - b'| < \varepsilon$. Điểm $(1 - t)a' + tb'$ nằm trong $C$, và khoảng cách từ nó đến $(1 - t)a + tb$ nhỏ hơn $\varepsilon$. Vậy $(1 - t)a + tb \in \overline{C}$.
2. Tập $\operatorname{aff} C$ là tập đóng và chứa $C$, nên nó chứa $\overline{C}$ theo @prop:top-interior-closure. Do đó $\operatorname{aff} C \subseteq \operatorname{aff} \overline{C} \subseteq \operatorname{aff} C$.
3. Nếu $B(x, \varepsilon) \cap \operatorname{aff} C \subseteq C$, thì theo phần 2, cùng hình cầu đó dùng được cho $\overline{C}$. Vậy $\operatorname{relint} C \subseteq \operatorname{relint} \overline{C}$. Ngược lại, cho $z \in \operatorname{relint} \overline{C}$ với $B(z, \varepsilon) \cap \operatorname{aff} C \subseteq \overline{C}$. Khi đó $C \ne \varnothing$, và @prop:cvxh-relative-interior cho một điểm $x \in \operatorname{relint} C$. Nếu $z = x$, ta có điều cần chứng minh. Nếu không, đặt $\eta = \varepsilon/(2|z - x|)$ và $y = z + \eta(z - x)$. Khi đó $y \in \operatorname{aff} C$ và $|y - z| = \varepsilon/2$, nên $y \in \overline{C}$. Bây giờ $z = (1 - s)x + sy$ với $s = 1/(1 + \eta) < 1$, và @lem:cvxh-segment cho $z \in \operatorname{relint} C$.
4. Vì $\operatorname{relint} C \subseteq C$, ta có $\overline{\operatorname{relint} C} \subseteq \overline{C}$. Ngược lại, cho $y \in \overline{C}$. Khi đó $C \ne \varnothing$; lấy $x \in \operatorname{relint} C$. Các điểm $(1 - t)x + ty$ với $t < 1$ nằm trong $\operatorname{relint} C$ theo @lem:cvxh-segment, và chúng dần tới $y$ khi $t \to 1$. Vậy $y \in \overline{\operatorname{relint} C}$.
:::

Phần 3 cần tính lồi. Tập $\mathbb{Q}$ các số hữu tỉ có phần trong tương đối rỗng trong $\mathbb{R}$, nhưng bao đóng của nó là $\mathbb{R}$.

::: check chk:cvxh-hulls

1. Viết $(2, 1)$ thành một tổ hợp lồi của $(4, 0)$, $(0, 4)$ và $(0, 0)$.
2. Các điểm $(0, 0)$, $(1, 1)$ và $(2, 2)$ có độc lập afin không? Tìm một hệ thức afin, và số chiều của bao lồi của chúng.
3. Cho $\Delta = \operatorname{conv}\{e_1, e_2, e_3\} \subseteq \mathbb{R}^3$. Tìm $\operatorname{int} \Delta$ và $\operatorname{relint} \Delta$.
:::
