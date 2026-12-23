---
title: "Mật độ"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/07-hcov-densities.md
source_hash: "fe6ae202"
translator: agent
reviewed_by: ""
---

Khối lượng của một hình cầu nhỏ lớn đến đâu so với $r^s$, và điều này nói gì về $\mathcal{H}^s$?

## Định nghĩa

::: definition def:hcov-density (Mật độ của một độ đo)
Cho $\mu$ là một độ đo Radon trên một tập mở $\Omega \subset \mathbb{R}^n$, cho $s \ge 0$ và $x \in \Omega$. *Mật độ trên* và *mật độ dưới* $s$ chiều của $\mu$ tại $x$ là
$$ \Theta^{*s}(\mu, x) = \limsup_{r \to 0} \frac{\mu(\overline{B}(x, r))}{\omega_s r^s} , \qquad \Theta_*^s(\mu, x) = \liminf_{r \to 0} \frac{\mu(\overline{B}(x, r))}{\omega_s r^s} . $$ {#eq:hcov-density}
Nếu chúng bằng nhau thì giá trị chung $\Theta^s(\mu, x)$ là **mật độ của độ đo** tại $x$.
:::

Các hình cầu mở cho cùng các số này, như trong @sec:hcov-differentiation, và cả hai mật độ đều là hàm Borel của $x$. Với một tập Borel $E \subset \mathbb{R}^n$, độ đo $\mathcal{H}^s \llcorner E$ được định nghĩa bởi $(\mathcal{H}^s \llcorner E)(B) = \mathcal{H}^s(E \cap B)$. Nó là một độ đo Radon nếu $\mathcal{H}^s(E \cap K) < \infty$ với mọi tập compact $K$. Điều tương tự đúng với một tập $E$ đo được đối với $\mathcal{H}^s$ thỏa mãn điều kiện hữu hạn này, vì khi đó $E$ chỉ khác một tập Borel ở một tập có độ đo không.

::: example ex:hcov-segment-density (Một đoạn thẳng và một điểm góc)
Cho $E \subset \mathbb{R}^2$ là một đoạn thẳng và $\mu = \mathcal{H}^1 \llcorner E$. Ở đây $\omega_1 r = 2r$. Tại một điểm trong, một hình cầu nhỏ cắt ra một mảnh có độ dài $2r$, nên mật độ là $1$. Tại một đầu mút, mảnh đó có độ dài $r$, và mật độ là $\frac12$. Bên ngoài $E$, mật độ là $0$.

Bây giờ hãy nối một đoạn thẳng thứ hai vào một đầu mút. Điểm chung là một điểm góc của đường cong mới, hai mảnh có độ dài $r$ gặp nhau ở đó, và mật độ lại là $1$ với mọi độ lớn của góc. @fig:hcov-density cho thấy các thương với mọi $r$.
:::

::: figure fig:hcov-density {fig=n20-hcov-density width=0.95}
(a) Đường cong $E$ gồm một đoạn thẳng có độ dài $2$ và một đoạn thẳng có độ dài $1$. Các điểm được đánh dấu là đầu mút $a$, điểm trong $b$ và điểm góc $c$. (b) Thương $\mathcal{H}^1(E \cap \overline{B}(x, r)) / (2r)$ theo $r$ với $x = a, b, c$. Khi $r$ tiến tới $0$, các giá trị là $\frac12$, $1$ và $1$.
:::

## So sánh với độ đo Hausdorff

::: theorem thm:hcov-density-comparison (So sánh bằng mật độ)
Cho $\mu$ là một độ đo Radon trên $\Omega$, cho $A \subset \Omega$ là một tập Borel, $s \ge 0$ và $0 < t < \infty$.

1. Nếu $\Theta^{*s}(\mu, x) \ge t$ với mọi $x \in A$ thì $\mu(A) \ge t \, \mathcal{S}^s(A) \ge t \, \mathcal{H}^s(A)$.
2. Nếu $\Theta^{*s}(\mu, x) \le t$ với mọi $x \in A$ thì $\mu(A) \le 2^s t \, \mathcal{H}^s(A)$.
:::

::: proof
*Phần 1.* Cho $\mu(A) < \infty$, $0 < t' < t$ và $\delta, \varepsilon > 0$. Lấy một tập mở $U$ có $A \subset U \subset \Omega$ và $\mu(U) \le \mu(A) + \varepsilon$. Mỗi $x \in A$ là tâm của các hình cầu nhỏ tùy ý có $\mu(\overline{B}(x, r)) \ge t' \omega_s r^s$. Theo @thm:hcov-fill-radon, một số đếm được các hình cầu rời nhau $\overline{B}(x_j, r_j) \subset U$ thuộc loại này với $2r_j \le \delta$ phủ $A$, sai khác một tập $Z$ có $\mu(Z) = 0$. Vậy
$$ \mathcal{S}^s_\delta(A \setminus Z) \le \sum_j \omega_s r_j^s \le \frac{1}{t'} \sum_j \mu(\overline{B}(x_j, r_j)) \le \frac{\mu(A) + \varepsilon}{t'} . $$
Với tập $Z$, lấy một tập mở $V$ có $Z \subset V \subset \Omega$ và $\mu(V) \le \varepsilon$. Mỗi $x \in Z$ là tâm của một hình cầu *mở* $B(x, r) \subset V$ có $10r \le \delta$ và $\mu(B(x, r)) \ge t' \omega_s r^s$. Theo phần 2 của @thm:ldiff-vitali-lemma, trong số đó có một số đếm được các hình cầu rời nhau $B(z_i, \rho_i)$ sao cho các hình cầu $B(z_i, 5\rho_i)$ phủ $Z$. Do đó $\mathcal{S}^s_\delta(Z) \le \sum_i \omega_s (5\rho_i)^s \le \frac{5^s}{t'} \, \mu(V) \le \frac{5^s \varepsilon}{t'}$. Cho $\varepsilon \to 0$, rồi $\delta \to 0$, rồi $t' \to t$. Ta được $t \, \mathcal{S}^s(A) \le \mu(A)$, và @prop:hcov-spherical cho phần còn lại.

*Phần 2.* Cho $\mathcal{H}^s(A) < \infty$, $t' > t$ và $\varepsilon > 0$. Với $k \ge 1$, gọi $A_k$ là tập các $x \in A$ có khoảng cách đến $\mathbb{R}^n \setminus \Omega$ lớn hơn $\frac1k$, và có $\mu(\overline{B}(x, r)) \le t' \omega_s r^s$ với mọi $0 < r \le \frac1k$. Các $A_k$ là tập Borel, chúng tăng theo $k$, và hợp của chúng là $A$. Hãy phủ $A_k$ bằng các tập $U_j$ có đường kính $d_j \le \frac1k$ với $\frac{\omega_s}{2^s} \sum_j d_j^s \le \mathcal{H}^s(A) + \varepsilon$. Ta có thể giả sử mỗi $U_j$ chứa một điểm $x_j \in A_k$. Nếu $d_j > 0$ thì $U_j \subset \overline{B}(x_j, d_j)$, nên
$$ \mu(A_k \cap U_j) \le t' \omega_s d_j^s = 2^s t' \cdot \frac{\omega_s}{2^s} d_j^s . $$ {#eq:hcov-two-to-s}
Nếu $d_j = 0$ thì $\mu(\{ x_j \}) \le t' \omega_s r^s$ với mọi $r$ nhỏ, và điều này lại cho @eq:hcov-two-to-s, kể cả với $s = 0$. Lấy tổng theo $j$: $\mu(A_k) \le 2^s t' (\mathcal{H}^s(A) + \varepsilon)$. Cho $\varepsilon \to 0$, $k \to \infty$ và $t' \to t$.
:::

Như trong @prop:hcov-spherical, nhân tử $2^s$ đến từ các hình cầu bán kính $d$ quanh các tập có đường kính $d$. @exr:hcov-cantor-densities tính cả hai cận cho tập Cantor.

::: pitfall pit:hcov-density-zero (Mật độ 0 không cho độ đo 0)
Cho $\mu$ là độ đo Lebesgue trên đường thẳng và $s = \frac12$. Khi đó $\Theta^{*s}(\mu, x) = 0$ với mọi $x$, nhưng $\mu$ khác $0$. Phần 2 cho phép mọi $t > 0$, và nó chỉ nói rằng $\mu(A) \le 2^s t \cdot \infty$ với một tập $A$ có $\mu(A) > 0$. Nếu $A$ là một hợp đếm được các tập có độ đo $\mathcal{H}^s$ hữu hạn thì $\Theta^{*s}(\mu, x) = 0$ trên $A$ quả thật cho $\mu(A) = 0$.
:::

::: corollary cor:hcov-density-bounds (Mật độ của một tập)
Cho $E \subset \mathbb{R}^n$ là một tập Borel có $\mathcal{H}^s(E \cap K) < \infty$ với mọi tập compact $K$. Khi đó
$$ 2^{-s} \le \Theta^{*s}(\mathcal{H}^s \llcorner E, x) \le 1 \quad \text{với } \mathcal{H}^s\text{-hầu hết mọi } x \in E , $$ {#eq:hcov-density-bounds}
và $\Theta^s(\mathcal{H}^s \llcorner E, x) = 0$ với $\mathcal{H}^s$-hầu hết mọi $x \in \mathbb{R}^n \setminus E$.
:::

::: proof
Cho $\mu = \mathcal{H}^s \llcorner E$ và $t > 0$. Với $A = \{ x \notin E : \Theta^{*s}(\mu, x) \ge t \}$, phần 1 cho $t \, \mathcal{H}^s(A) \le \mu(A) = 0$. Lấy $t = \frac1k$ với mọi $k$. Đó là phát biểu cuối cùng.

Cho $t > 1$, và cho $A$ là một phần bị chặn của $\{ x \in E : \Theta^{*s}(\mu, x) \ge t \}$, được cắt ra bởi một hình cầu. Khi đó $t \, \mathcal{H}^s(A) \le \mu(A) = \mathcal{H}^s(A) < \infty$, nên $\mathcal{H}^s(A) = 0$. Cho $0 < t < 2^{-s}$, và cho $A$ là một phần bị chặn của $\{ x \in E : \Theta^{*s}(\mu, x) \le t \}$. Phần 2 cho $\mathcal{H}^s(A) = \mu(A) \le 2^s t \, \mathcal{H}^s(A)$ với $2^s t < 1$, nên $\mathcal{H}^s(A) = 0$. Một số đếm được các $t$ và một số đếm được các hình cầu là đủ.
:::

Chương 4 chứng minh rằng mật độ bằng $1$ hầu khắp nơi trên một tập khả trường.

## Mật độ của dung tích

Hệ quả trên cần độ đo hữu hạn địa phương và một tập Borel. Với dung tích, ta không cần cả hai điều đó. Chương 11 ước lượng kích thước của một tập kỳ dị theo cách này.

::: proposition prop:hcov-content-density (Mật độ của dung tích)
Cho $s > 0$ và cho $A \subset \mathbb{R}^n$ là một tập bất kỳ. Khi đó với $\mathcal{H}^s$-hầu hết mọi $x \in A$, ta có
$$ \limsup_{r \to 0} \frac{\mathcal{H}^s_\infty(A \cap \overline{B}(x, r))}{\omega_s r^s} \ge 2^{-s} . $$ {#eq:hcov-content-density}
:::

::: proof
Cho $0 < t < 2^{-s}$ và $k \ge 1$. Gọi $E$ là tập các $x \in A$ có $|x| < k$ và $\mathcal{H}^s_\infty(A \cap \overline{B}(x, r)) \le t \, \omega_s r^s$ với mọi $0 < r \le \frac1k$. Mỗi điểm của $A$ mà tại đó @eq:hcov-content-density không đúng nằm trong một tập như vậy với $t = 2^{-s} (1 - \frac1m)$ cho $k$ nào đó và $m \ge 2$ nào đó. Vậy chỉ cần chứng minh $\mathcal{H}^s(E) = 0$.

Cho $0 < \delta \le \frac1k$ và $\varepsilon > 0$. Số $\mathcal{H}^s_\delta(E)$ hữu hạn, vì $E$ bị chặn và hữu hạn hình lập phương nhỏ phủ nó. Hãy phủ $E$ bằng các tập khác rỗng $U_j \subset E$ có đường kính $d_j \le \delta$ và $\omega_s 2^{-s} \sum_j d_j^s \le \mathcal{H}^s_\delta(E) + \varepsilon$. Ta khẳng định rằng
$$ \mathcal{H}^s_\delta(U_j) \le 2^s t \cdot \omega_s 2^{-s} d_j^s . $$ {#eq:hcov-recover}
Với $d_j = 0$, cả hai vế đều là $0$, vì $s > 0$. Với $d_j > 0$, lấy $x_j \in U_j$. Khi đó $U_j \subset A \cap \overline{B}(x_j, d_j)$, nên $\mathcal{H}^s_\infty(U_j) \le t \, \omega_s d_j^s$. Trong một phép phủ của $U_j$, ta có thể thay mỗi tập bằng phần của nó trong $U_j$, và phần này có đường kính không quá $d_j \le \delta$. Vậy $\mathcal{H}^s_\delta(U_j) = \mathcal{H}^s_\infty(U_j)$, và khẳng định được chứng minh.

Lấy tổng @eq:hcov-recover theo $j$. Khi đó $\mathcal{H}^s_\delta(E) \le 2^s t \, (\mathcal{H}^s_\delta(E) + \varepsilon)$, và với $\varepsilon \to 0$ cũng có $\mathcal{H}^s_\delta(E) \le 2^s t \, \mathcal{H}^s_\delta(E)$. Nhân tử $2^s t$ nhỏ hơn $1$ và số đó hữu hạn, nên $\mathcal{H}^s_\delta(E) = 0$. Điều này đúng với mọi $\delta$ nhỏ.
:::

::: check chk:hcov-densities
1. Tìm $\Theta^1(\mathcal{H}^1 \llcorner E, 0)$ nếu $E$ gồm $m$ đoạn thẳng bắt đầu tại $0$ và không có điểm chung nào khác. Vì sao điều này không mâu thuẫn với @eq:hcov-density-bounds?
2. Cho $\mu$ là độ đo Lebesgue trên $\mathbb{R}^n$. Tìm $\Theta^s(\mu, x)$ với $s < n$, $s = n$ và $s > n$.
3. Với $s = 0$, @thm:hcov-density-comparison nói gì?
:::
