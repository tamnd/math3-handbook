---
title: "Định lý Kronecker"
source: content/T8-diophantine-approximation/01-dirichlet/07-dgeo-kronecker.md
source_hash: "35ffcbed"
translator: agent
reviewed_by: ""
---

Bây giờ cho $\beta \in \mathbb{R}^n$ là một điểm đích. Ta có thể tìm một số nguyên $q$ sao cho mỗi $q\alpha_i$ gần $\beta_i$ theo môđun $1$ không? Một hệ thức có thể ngăn điều đó: nếu $\alpha_2 = 2\alpha_1$ thì không thể đến gần một điểm có $\beta_2 \neq 2\beta_1$ theo môđun $1$. Định lý Kronecker nói rằng các hệ thức là trở ngại duy nhất.

::: theorem thm:dgeo-kronecker (Định lý xấp xỉ Kronecker) {lean="none: Mathlib has the theorem only for one number"}
Cho $\alpha \in \mathbb{R}^n$, và cho $1, \alpha_1, \dots, \alpha_n$ độc lập tuyến tính trên $\mathbb{Q}$. Với mọi $\beta \in \mathbb{R}^n$, mọi $\varepsilon > 0$ và mọi $Q_0$, có một số nguyên $q > Q_0$ sao cho $\lVert q\alpha_i - \beta_i \rVert < \varepsilon$ với $i = 1, \dots, n$.
:::

Đây là **định lý xấp xỉ Kronecker** [@kronecker1884]. Chứng minh cần một bổ đề: nếu có $n$ vectơ ngắn độc lập của dàn, thì mỗi điểm của không gian nằm gần một điểm dàn.

::: lemma lem:dgeo-round (Làm tròn về một điểm dàn) {lean="none: Mathlib has no successive minima of a lattice"}
Cho $K$ là một vật lồi và $\Lambda$ là một dàn trong $\mathbb{R}^n$. Với mọi $z \in \mathbb{R}^n$, có $v \in \Lambda$ với $|z - v|_K \leq \frac12(\lambda_1 + \dots + \lambda_n) \leq \frac n2\lambda_n$.
:::

::: proof
Cho $v_1, \dots, v_n$ đạt các cực tiểu, và viết $z = \sum t_iv_i$ với các số thực $t_i$. Cho $k_i$ là một số nguyên gần $t_i$ nhất, và đặt $v = \sum k_iv_i$. Theo bất đẳng thức tam giác, $|z - v|_K \leq \sum|t_i - k_i|\lambda_i \leq \frac12\sum\lambda_i$.
:::

Ý tưởng của chứng minh chính như sau. Do tính độc lập, dàn đối ngẫu không có vectơ ngắn nào trong một hộp dài. Vậy cực tiểu cuối cùng của chính dàn đã cho là nhỏ. Khi đó bổ đề đặt một điểm dàn gần một điểm chọn trước của $\mathbb{R}^{n+1}$.

::: proof (của @thm:dgeo-kronecker)
Đặt $N = n + 1$, và cho $\Lambda$ và $\Lambda^*$ là các dàn của @eq:dgeo-two-lattices. Đặt $\eta = \frac\varepsilon2$. Với $T \geq 1$, cho $K_T$ là hộp $|x_0| \leq T$, $|x_i| \leq \eta$ với $i = 1, \dots, n$.

*Bước 1: $\lambda_1(K_T^*, \Lambda^*) \to \infty$ khi $T \to \infty$.* Cho $R > 0$. Vật lồi $RK_T^*$ nằm trong hộp $|y_0| \leq \frac RT$, $|y_i| \leq \frac R\eta$. Cho $(r - a \cdot \alpha, a) \neq 0$ là một điểm của $\Lambda^*$ trong hộp này. Nếu $a = 0$ thì $1 \leq |r| \leq \frac RT$, và điều này sai với $T > R$. Nếu $a \neq 0$ thì $a$ là một trong hữu hạn vectơ. Với mỗi vectơ đó, $\lVert a \cdot \alpha \rVert > 0$ do tính độc lập. Cho $\mu > 0$ là số nhỏ nhất trong các số này. Khi đó $\mu \leq \frac RT$, và điều này sai với $T > \frac R\mu$. Vậy với mọi $T$ đủ lớn, không có điểm nào như vậy.

*Bước 2.* Theo @thm:dgeo-dual-minima, $\lambda_N(K_T, \Lambda) \leq c(N)/\lambda_1(K_T^*, \Lambda^*)$. Theo bước 1, vế phải dần tới $0$. Chọn $T > Q_0$ với $\frac N2\lambda_N(K_T, \Lambda) \leq 1$.

*Bước 3.* Áp dụng @lem:dgeo-round cho điểm $z = (2T, \beta)$. Có $q \in \mathbb{Z}$ và $p \in \mathbb{Z}^n$ với $(2T, \beta) - (q, q\alpha - p) \in K_T$. Vậy $|2T - q| \leq T$, và điều này cho $q \geq T > Q_0$. Ta cũng có $|\beta - q\alpha + p|_\infty \leq \eta < \varepsilon$.
:::

Chứng minh này cho một cận của $q$ nếu ta biết một cận dưới của $\lVert a \cdot \alpha \rVert$. Với một $\alpha$ xấp xỉ kém, cận đó là $q \leq C\varepsilon^{-n}$ (@exr:dgeo-quantitative). Nếu thiếu một cận dưới như vậy, chứng minh không cho cận nào của $q$. Hai chứng minh khác cũng được biết rộng rãi. Một chứng minh chỉ ra rằng bao đóng của tập các bội trên xuyến là một nhóm con. Chứng minh kia dùng các tổng của những số $e^{2\pi i q(a \cdot \alpha)}$, và nó chỉ ra rằng các bội rải đều.

::: example ex:dgeo-half (Một điểm đích ở giữa)
Cho $\alpha = (\sqrt2, \sqrt3)$ và $\beta = (\frac12, \frac12)$. Các số $1, \sqrt2, \sqrt3$ độc lập (@exr:dgeo-independent). Với bội $q = 88$, sai số lớn hơn trong hai sai số là $0.0795\ldots$, và với $q = 752$ nó là $0.0114\ldots$. Với $q = 8970$ nó là $0.00434\ldots$, vì $8970\sqrt2 = 12685.4956\ldots$ và $8970\sqrt3 = 15536.4957\ldots$.
:::

## Khi có các hệ thức

::: corollary cor:dgeo-kronecker-relations (Các điểm mà các bội đến gần) {lean="none: Mathlib has no Kronecker theorem for several numbers"}
Cho $\alpha, \beta \in \mathbb{R}^n$. Các khẳng định sau tương đương.

1. Với mọi $\varepsilon > 0$, có một số nguyên $q \geq 1$ sao cho $\lVert q\alpha_i - \beta_i \rVert < \varepsilon$ với mọi $i$.
2. Với mọi $a \in \mathbb{Z}^n$ có $a \cdot \alpha \in \mathbb{Z}$, ta có $a \cdot \beta \in \mathbb{Z}$.
:::

::: proof
*Từ 1 suy ra 2.* Nếu $a \cdot \alpha \in \mathbb{Z}$ và $q\alpha - p$ gần $\beta$, thì số nguyên $a \cdot (q\alpha - p)$ gần $a \cdot \beta$. Vậy $a \cdot \beta$ là một giới hạn của các số nguyên, nên nó là một số nguyên.

*Từ 2 suy ra 1.* Đặt $A_0 = \{ a \in \mathbb{Z}^n : a \cdot \alpha \in \mathbb{Z} \}$. Theo A4, @prop:snf-stacked, có một cơ sở $b_1, \dots, b_n$ của $\mathbb{Z}^n$ và các số nguyên $d_1, \dots, d_s \geq 1$ sao cho $d_1b_1, \dots, d_sb_s$ là một cơ sở của $A_0$. Ma trận $U$ với các hàng $b_1, \dots, b_n$ có định thức $\pm1$, nên nó là một song ánh từ $\mathbb{Z}^n$ lên chính nó. Ta có thể thay $\alpha$ và $\beta$ bằng $U\alpha$ và $U\beta$. Vậy ta có thể giả sử $b_i$ là vectơ đơn vị thứ $i$. Khi đó $d_i\alpha_i \in \mathbb{Z}$ và $d_i\beta_i \in \mathbb{Z}$ với $i \leq s$. Các số $1, \alpha_{s+1}, \dots, \alpha_n$ độc lập trên $\mathbb{Q}$. Lý do là một hệ thức sẽ cho một phần tử của $A_0$ nằm ngoài không gian sinh bởi $s$ vectơ đơn vị đầu tiên.

*Về $s$ tọa độ đầu tiên.* Đặt $\alpha' = (\alpha_1, \dots, \alpha_s)$ và $\Gamma = \mathbb{Z}^s + \mathbb{Z}\alpha'$. Dàn này nằm trong dàn $M$ gồm mọi $x \in \mathbb{R}^s$ có $d_ix_i \in \mathbb{Z}$ với mọi $i$. Một $a \in \mathbb{Z}^s$ có $a \cdot \alpha' \in \mathbb{Z}$ khi và chỉ khi $d_i$ là ước của $a_i$ với mọi $i$. Vậy $\Gamma^* = M^*$. Theo @eq:dgeo-dual-lattice, $\Gamma$ và $M$ có cùng đối thể tích, nên $\Gamma = M$. Do đó $(\beta_1, \dots, \beta_s) \in \Gamma$, và có một số nguyên $q_0$ sao cho $q_0\alpha_i - \beta_i \in \mathbb{Z}$ với mọi $i \leq s$.

*Các tọa độ còn lại.* Đặt $D = d_1 \cdots d_s$. Các số $1, D\alpha_{s+1}, \dots, D\alpha_n$ độc lập. Theo @thm:dgeo-kronecker, có một số nguyên $k$, lớn tùy ý, sao cho $\lVert kD\alpha_i - (\beta_i - q_0\alpha_i) \rVert < \varepsilon$ với mọi $i > s$. Đặt $q = q_0 + kD \geq 1$. Với $i \leq s$, ta vẫn có $q\alpha_i - \beta_i \in \mathbb{Z}$, vì $D\alpha_i \in \mathbb{Z}$.
:::

Các bội của $(\sqrt2, 1 - \sqrt2)$ trong @fig:dgeo-kronecker ở lại trên một đường thẳng.

::: figure fig:dgeo-kronecker {fig=t8-dgeo-kronecker width=0.98}
Các bội từ thứ nhất đến thứ $100$ (chấm lớn) và đến thứ $700$ (chấm nhỏ) của một điểm theo môđun $1$. Bên trái: $(\sqrt2, \sqrt3)$, không có hệ thức nào. Bên phải: $(\sqrt2, 1 - \sqrt2)$. Ở đó tổng các tọa độ là một số nguyên.
:::

## Các chữ số đầu của lũy thừa

Số $2^k$ bắt đầu bằng các chữ số $2026$ khi và chỉ khi $\log_{10}2.026 \leq x < \log_{10}2.027$, với $x$ là phần của $k\log_{10}2$ sau dấu thập phân. Số $\log_{10}2$ là số vô tỉ. Vậy theo định lý với $n = 1$, có vô hạn $k$ như vậy. Lũy thừa đầu tiên là $2^{589} = 20261306\ldots$. Với các chữ số $2027$, lũy thừa đầu tiên là $2^{6997} = 20271209\ldots$.

::: pitfall pit:dgeo-digits (Hai lũy thừa không độc lập)
Các số $\log_{10}2$ và $\log_{10}5$ đều vô tỉ, nhưng tổng của chúng là $1$. Nếu $2^k$ bắt đầu bằng $2026$ thì $5^k$ bắt đầu bằng $493$, vì $\frac{10}{2.027} = 4.933\ldots$ và $\frac{10}{2.026} = 4.935\ldots$. Với $2^k$ và $3^k$ thì không có hệ thức nào (@exr:dgeo-digits).
:::

::: check chk:dgeo-kronecker
1. Với những $\beta \in \mathbb{R}$ nào, các bội của $\alpha = \frac34$ đến gần $\beta$ theo môđun $1$?
2. Cho $\alpha = (\sqrt2, 2\sqrt2)$. Các bội đến gần những điểm $\beta$ nào?
3. Ở chỗ nào chứng minh của định lý dùng tính độc lập của $1, \alpha_1, \dots, \alpha_n$, chứ không chỉ của $\alpha_1, \dots, \alpha_n$?
:::
