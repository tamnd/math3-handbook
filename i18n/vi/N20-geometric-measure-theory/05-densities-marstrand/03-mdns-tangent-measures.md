---
title: "Độ đo tiếp xúc"
source: content/N20-geometric-measure-theory/05-densities-marstrand/03-mdns-tangent-measures.md
source_hash: "69397fc4"
translator: agent
reviewed_by: ""
---

Một mặt phẳng tiếp xúc là một giới hạn của các hình ảnh phóng to của một tập. Bây giờ ta lấy giới hạn này cho một độ đo. Với một độ đo Radon $\mu$ trên $\mathbb{R}^n$, một điểm $x$ và $r > 0$, đặt
$$ \mu_{x,r}(A) = \mu(x + rA) , \qquad \int \varphi \, d\mu_{x,r} = \int \varphi \Big( \frac{y - x}{r} \Big) d\mu(y) . $$ {#eq:mdns-blow-up}
Đây là ảnh của $\mu$ qua ánh xạ $\eta_{x,r}(y) = \frac{y - x}{r}$. Nó là một độ đo Radon, và là một *ảnh phóng to* của $\mu$ tại $x$. Ta cần ba quy tắc:
$$ \mu_{x,r}(\overline{B}(y, \varrho)) = \mu(\overline{B}(x + ry, r\varrho)) , \qquad (\mu_{x,r})_{y,\varrho} = \mu_{x + ry, \, r\varrho} , \qquad \operatorname{supp} \mu_{x,r} = \eta_{x,r}(\operatorname{supp} \mu) . $$ {#eq:mdns-blow-up-rules}

::: definition def:mdns-tangent-measure (Độ đo tiếp xúc)
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$ và $x \in \mathbb{R}^n$. Một độ đo Radon $\nu \ne 0$ trên $\mathbb{R}^n$ là một **độ đo tiếp xúc** của $\mu$ tại $x$ nếu có các số $r_j > 0$ với $r_j \to 0$ và $c_j > 0$ sao cho $c_j \, \mu_{x,r_j} \to \nu$ hội tụ yếu-sao. Tập tất cả các độ đo này là $\operatorname{Tan}(\mu, x)$.
:::

Các nhân tử $c_j$ là tự do. Độ đo không thì không được tính, vì các nhân tử nhỏ sẽ cho nó tại mọi điểm. Nếu $\nu \in \operatorname{Tan}(\mu, x)$ và $c > 0$, $\varrho > 0$ thì $c \, \nu \in \operatorname{Tan}(\mu, x)$ và $\nu_{0,\varrho} \in \operatorname{Tan}(\mu, x)$: hãy dùng các nhân tử $c \, c_j$, hoặc các bán kính $\varrho \, r_j$. Tại một điểm nằm ngoài giá của $\mu$, tập $\operatorname{Tan}(\mu, x)$ rỗng.

## Sự tồn tại

::: proposition prop:mdns-tangent-exists (Độ đo tiếp xúc tồn tại)
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$, cho $s \ge 0$, và cho $x$ là một điểm có $0 < \Theta_*^s(\mu, x)$ và $\Theta^{*s}(\mu, x) < \infty$.

1. Mọi dãy $r_j \to 0$ có một dãy con mà dọc theo đó $r_j^{-s} \mu_{x,r_j}$ hội tụ yếu-sao tới một độ đo tiếp xúc $\nu$. Với mọi $\varrho > 0$ ta có
$$ \omega_s \, \Theta_*^s(\mu, x) \, \varrho^s \le \nu(\overline{B}(0, \varrho)) \le \omega_s \, \Theta^{*s}(\mu, x) \, \varrho^s . $$ {#eq:mdns-tangent-mass}
2. Mọi phần tử của $\operatorname{Tan}(\mu, x)$ có dạng $c \, \nu$ với $c > 0$ và một giới hạn $\nu$ như trong phần 1.
:::

::: proof
*Phần 1.* Đặt $\mu_j = r_j^{-s} \mu_{x,r_j}$. Khi đó $\mu_j(\overline{B}(0, \varrho)) = r_j^{-s} \mu(\overline{B}(x, \varrho r_j))$. Giới hạn trên của các số này khi $j \to \infty$ không quá $\omega_s \Theta^{*s}(\mu, x) \varrho^s$, và giới hạn dưới ít nhất là $\omega_s \Theta_*^s(\mu, x) \varrho^s$. Vậy khối lượng của mỗi hình cầu bị chặn, và một dãy con có giới hạn yếu-sao $\nu$ theo @thm:hcov-weak-compactness. Theo @prop:hcov-weak-limits, các tập compact không mất khối lượng trong giới hạn, và đó là cận dưới trong @eq:mdns-tangent-mass. Với $\varrho' > \varrho$, cũng mệnh đề đó cho $\nu(B(0, \varrho')) \le \omega_s \Theta^{*s}(\mu, x) \varrho'^s$. Cho $\varrho' \to \varrho$. Mật độ dưới dương cho thấy $\nu \ne 0$.

*Phần 2.* Cho $c_j \mu_{x,r_j} \to \tau \ne 0$. Lấy một dãy con như trong phần 1, và một hàm $\varphi \in C_c(\mathbb{R}^n)$ với $\varphi \ge 0$ và $\varphi = 1$ trên $\overline{B}(0, 1)$. Khi đó $\int \varphi \, d\mu_j \to \int \varphi \, d\nu > 0$, và $c_j r_j^s \int \varphi \, d\mu_j \to \int \varphi \, d\tau$. Vậy $c_j r_j^s$ hội tụ tới một số $c$, và $\tau = c \, \nu$ với $c > 0$, vì $\tau \ne 0$.
:::

::: example ex:mdns-corner (Độ đo tiếp xúc của một điểm góc và của độ đo Cantor)
*Một điểm góc.* Cho $E$ là hợp của hai đoạn thẳng có chung đầu mút $0$ và tạo một góc trong $(0, \pi)$, và $\mu = \mathcal{H}^1 \llcorner E$. Gọi $V$ là hợp của hai tia xuất phát từ $0$ chứa chúng. Với $r$ nhỏ, các độ đo $r^{-1} \mu_{0,r}$ và $\mathcal{H}^1 \llcorner V$ trùng nhau trên mỗi hình cầu cố định. Vậy $\operatorname{Tan}(\mu, 0) = \{ c \, \mathcal{H}^1 \llcorner V : c > 0 \}$. Tại một điểm trong của một đoạn thẳng, các độ đo tiếp xúc là các bội của $\mathcal{H}^1$ trên đường thẳng chứa đoạn này.

*Độ đo Cantor tại $0$.* Độ đo $2^k \nu_{0,3^{-k}}$ gán khối lượng $1$ cho $[0, 1]$, và trên đó nó là $\nu$. Trên $[0, 3^k]$, nó là độ đo tự nhiên của $3^k C$, với khối lượng toàn phần $2^k$. Với $k \ge i$, chúng trùng nhau trên $[0, 3^i]$, nên chúng hội tụ tới một độ đo $\nu^\infty$ có giá $\bigcup_k 3^k C$. Với một dãy $r_j \to 0$, viết $r_j = 3^{-k_j} \varrho_j$ với $1 \le \varrho_j < 3$. Một dãy con của $\varrho_j$ hội tụ tới một $\varrho$ nào đó, và khi đó $2^{k_j} \nu_{0,r_j} = (2^{k_j} \nu_{0,3^{-k_j}})_{0,\varrho_j}$ hội tụ tới $(\nu^\infty)_{0,\varrho}$. Do đó $\operatorname{Tan}(\nu, 0) = \{ c \, (\nu^\infty)_{0,\varrho} : c > 0 , \, 1 \le \varrho < 3 \}$. Giá của $(\nu^\infty)_{0,\varrho}$ có các khoảng trống $(3^k/\varrho, 2 \cdot 3^k/\varrho)$, và không khoảng trống $(a, b)$ nào khác có $b = 2a$. Vậy các $\varrho$ khác nhau cho các giá khác nhau. @fig:mdns-tangent cho thấy cả hai trường hợp.
:::

::: figure fig:mdns-tangent {fig=n20-mdns-tangent width=0.95}
(a) Một đường cong có một điểm góc, nhìn qua hai chiếc kính lúp. Các giới hạn là một đường thẳng và một cặp tia. (b) Độ đo Cantor tại $0$ với $r = 1$, $\frac12$, $\frac13$. Hình thứ nhất và hình thứ ba trùng nhau trên $[0, 1]$.
:::

Với một tập $m$-khả trường $E$ có độ đo hữu hạn, @thm:rcfb-tangent và phần 2 cho $\operatorname{Tan}(\mathcal{H}^m \llcorner E, x) = \{ c \, \mathcal{H}^m \llcorner T_xE : c > 0 \}$ tại hầu hết mọi $x \in E$. Chiều ngược lại sai nếu các nhân tử là tự do, như @pit:rcfb-factor cho thấy.

## Di chuyển tâm

Tại một điểm góc, độ đo tiếp xúc $\mathcal{H}^1 \llcorner V$ có độ đo trên các đường thẳng làm độ đo tiếp xúc tại các điểm khác của nó. Chúng không phải là độ đo tiếp xúc của $\mu$ tại điểm góc. Ta sẽ thấy rằng điều này chỉ xảy ra trên một tập điểm có độ đo không. Như trong Chương 1, ta cũng viết $\mu(A)$ cho độ đo ngoài của một tập $A$ không đo được.

::: lemma lem:mdns-approach (Các điểm của một tập theo mọi hướng)
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$ và $A \subset \mathbb{R}^n$ là một tập bất kỳ.

1. Với $\mu$-hầu hết mọi $a \in A$ ta có
$$ \lim_{r \to 0} \frac{\mu(A \cap \overline{B}(a, r))}{\mu(\overline{B}(a, r))} = 1 . $$ {#eq:mdns-outer-density}
2. Cho $a \in A$ thỏa mãn @eq:mdns-outer-density, cho $c_j \mu_{a,r_j} \to \nu$ hội tụ yếu-sao với $c_j > 0$ và $r_j \to 0$, và cho $y \in \operatorname{supp} \nu$. Khi đó có các điểm $a_j \in A$ với $\frac{a_j - a}{r_j} \to y$, và $c_j \mu_{a_j,r_j} \to \nu_{y,1}$ hội tụ yếu-sao.
:::

::: proof
*Phần 1.* Chỉ cần chứng minh điều này cho các tập bị chặn $A \cap B(0, k)$. Vậy cho $A$ bị chặn. Có một tập Borel $G \supset A$ với $\mu(G) = \mu(A) < \infty$, là một giao của các tập mở. Với mọi tập Borel $B$, ta có $\mu(A \cap B) = \mu(G \cap B)$. Nếu không, vế trái nhỏ hơn, và $\mu(A) \le \mu(A \cap B) + \mu(A \setminus B) < \mu(G \cap B) + \mu(G \setminus B) = \mu(G)$. Vậy ta có thể thay $A$ bởi $G$ trong tử số của @eq:mdns-outer-density. Bây giờ @cor:hcov-lebesgue-points cho hàm $1_G$ cho giới hạn $1$ tại $\mu$-hầu hết mọi điểm của $G$.

*Phần 2.* Cho $\delta \in (0, 1)$, và giả sử với vô hạn $j$, hình cầu $B_j = B(a + r_j y, \delta r_j)$ không chứa điểm nào của $A$. Với $R = |y| + 1$, hình cầu $B_j$ nằm trong $D_j = \overline{B}(a, R r_j)$. Vậy $\mu(A \cap D_j) \le \mu(D_j) - \mu(B_j)$, và
$$ c_j \, \mu(B_j) \le c_j \, \mu(D_j) \Big( 1 - \frac{\mu(A \cap D_j)}{\mu(D_j)} \Big) . $$
Các số $c_j \mu(D_j) = c_j \mu_{a,r_j}(\overline{B}(0, R))$ bị chặn do sự hội tụ yếu-sao. Vậy vế phải tiến tới $0$ dọc theo các $j$ này. Nhưng @prop:hcov-weak-limits cho $\liminf_j c_j \mu(B_j) \ge \nu(B(y, \delta)) > 0$, vì $y \in \operatorname{supp} \nu$. Đây là một mâu thuẫn. Do đó khoảng cách từ $a + r_j y$ đến $A$ chia cho $r_j$ tiến tới $0$, và ta có thể chọn các điểm $a_j$.

Đặt $y_j = \frac{a_j - a}{r_j}$. Theo @eq:mdns-blow-up-rules ta có $\mu_{a_j,r_j} = (\mu_{a,r_j})_{y_j,1}$. Với $\varphi \in C_c(\mathbb{R}^n)$, điều này cho
$$ \int \varphi \, d(c_j \mu_{a_j,r_j}) = \int \varphi(z - y_j) \, d(c_j \mu_{a,r_j})(z) \to \int \varphi(z - y) \, d\nu(z) = \int \varphi \, d\nu_{y,1} , $$
vì $\varphi(\cdot - y_j) \to \varphi(\cdot - y)$ hội tụ đều, với các giá nằm trong một tập compact có các độ đo bị chặn.
:::

## Độ đo tiếp xúc của độ đo tiếp xúc

::: lemma lem:mdns-metric (Một mêtric cho sự hội tụ yếu-sao)
Có các hàm $\varphi_1, \varphi_2, \dots \in C_c(\mathbb{R}^n)$ sao cho
$$ d(\mu, \nu) = \sum_{k=1}^\infty 2^{-k} \min \Big( 1, \Big| \int \varphi_k \, d\mu - \int \varphi_k \, d\nu \Big| \Big) $$
là một mêtric trên tập các độ đo Radon trên $\mathbb{R}^n$, và $\nu_j \to \nu$ hội tụ yếu-sao khi và chỉ khi $d(\nu_j, \nu) \to 0$. Với mêtric này, tập đó khả li.
:::

::: proof
Cho $N \ge 1$. Không gian $C(\overline{B}(0, N))$ khả li (@cor:sw-separable), nên các hàm của nó triệt tiêu trên biên có một tập con trù mật đếm được. Mở rộng các hàm này bởi $0$. Thêm một hàm $h_N \in C_c(\mathbb{R}^n)$ với $0 \le h_N \le 1$ và $h_N = 1$ trên $\overline{B}(0, N)$. Gọi $\varphi_1, \varphi_2, \dots$ là tất cả các hàm này với mọi $N$.

Nếu $\nu_j \to \nu$ hội tụ yếu-sao thì $d(\nu_j, \nu) \to 0$ theo hội tụ bị trội cho tổng. Ngược lại, cho $\int \varphi_k \, d\nu_j \to \int \varphi_k \, d\nu$ với mỗi $k$. Các hàm $h_N$ cho thấy $\nu_j(\overline{B}(0, N))$ bị chặn bởi một số $M_N$ với mọi $j$, và với $\nu$ cũng vậy. Cho $\varphi \in C_c(\mathbb{R}^n)$ triệt tiêu ngoài $B(0, N)$. Với $\varepsilon > 0$, chọn $\varphi_k$ từ họ của $N$ với $|\varphi - \varphi_k| \le \varepsilon$. Khi đó $\limsup_j |\int \varphi \, d\nu_j - \int \varphi \, d\nu| \le 2 \varepsilon M_N$. Vậy $\nu_j \to \nu$. Cũng ước lượng đó cho $d(\mu, \nu) = 0$ cho ta $\int \varphi \, d\mu = \int \varphi \, d\nu$ với mọi $\varphi$, nên $\mu = \nu$ theo @thm:rmk-riesz.

Ánh xạ $\mu \mapsto (\int \varphi_k \, d\mu)_k$ là một phép nhúng đẳng cự vào không gian mọi dãy số thực với mêtric $\sum_k 2^{-k} \min(1, |a_k - b_k|)$. Không gian này khả li, và các tập con của nó cũng vậy.
:::

::: theorem thm:mdns-tangent-tangent (Độ đo tiếp xúc của độ đo tiếp xúc)
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$. Với $\mu$-hầu hết mọi $a$, các điều sau đúng với mọi $\nu \in \operatorname{Tan}(\mu, a)$ và mọi $y \in \operatorname{supp} \nu$:

1. ta có $\nu_{y,\varrho} \in \operatorname{Tan}(\mu, a)$ với mọi $\varrho > 0$;
2. ta có $\operatorname{Tan}(\nu, y) \subset \operatorname{Tan}(\mu, a)$.
:::

::: proof
*Bước 1, $\varrho = 1$.* Giả sử tại điểm $a$ có $\nu \in \operatorname{Tan}(\mu, a)$ và $y \in \operatorname{supp} \nu$ với $\nu_{y,1} \notin \operatorname{Tan}(\mu, a)$. Khi đó có một số $k \ge 1$ sao cho
$$ d(\nu_{y,1}, \, c \, \mu_{a,r}) \ge \tfrac1k \qquad \text{với mọi } c > 0 \text{ và } 0 < r < \tfrac1k . $$ {#eq:mdns-bad-point}
Nếu không thì với mỗi $k$ có $c_k > 0$ và $r_k < \frac1k$ cho khoảng cách nhỏ hơn $\frac1k$. Vậy $c_k \mu_{a,r_k} \to \nu_{y,1}$, và $\nu_{y,1} \ne 0$ sẽ là một độ đo tiếp xúc.

Gọi $A_k$ là tập các điểm $a$ có một cặp $(\nu, y)$ thỏa mãn @eq:mdns-bad-point. Ta chứng minh $\mu(A_k) = 0$ đối với độ đo ngoài. Vậy $A_k$ không nhất thiết đo được. Theo @lem:mdns-metric, không gian các độ đo Radon là hợp của một số đếm được các tập $\mathcal{D}_1, \mathcal{D}_2, \dots$ có đường kính nhỏ hơn $\frac{1}{2k}$. Gọi $A_{k,l}$ là tập các $a \in A_k$ có một cặp như vậy với thêm điều kiện $\nu_{y,1} \in \mathcal{D}_l$. Chỉ cần chứng minh $\mu(A_{k,l}) = 0$ với mỗi $l$.

Giả sử $\mu(A_{k,l}) > 0$. Theo @lem:mdns-approach, có một $a \in A_{k,l}$ thỏa mãn @eq:mdns-outer-density cho tập $A_{k,l}$. Lấy một cặp $(\nu, y)$ cho $a$ này, và cho $c_j \mu_{a,r_j} \to \nu$. Bổ đề cũng cho các điểm $a_j \in A_{k,l}$ với $c_j \mu_{a_j,r_j} \to \nu_{y,1}$. Điểm $a_j$ có cặp $(\nu', y')$ của riêng nó, với $\nu'_{y',1} \in \mathcal{D}_l$. Vậy khoảng cách giữa $\nu'_{y',1}$ và $\nu_{y,1}$ nhỏ hơn $\frac{1}{2k}$. Cùng với @eq:mdns-bad-point cho $a_j$, ta được
$$ d(\nu_{y,1}, \, c_j \mu_{a_j,r_j}) \ge \tfrac1k - \tfrac{1}{2k} = \tfrac{1}{2k} \qquad \text{với mọi chỉ số đủ lớn } j . $$
Điều này mâu thuẫn với sự hội tụ.

*Bước 2, mọi $\varrho$.* Theo @eq:mdns-blow-up-rules, $\nu_{y,\varrho} = (\nu_{y,1})_{0,\varrho}$, và $\operatorname{Tan}(\mu, a)$ đóng với phép $\nu \mapsto \nu_{0,\varrho}$.

*Bước 3, các giới hạn.* Cho $\nu_i \in \operatorname{Tan}(\mu, a)$ với $\nu_i \to \tau \ne 0$. Với mỗi $i$, chọn $c_i > 0$ và $r_i < \frac1i$ có $d(\nu_i, c_i \mu_{a,r_i}) < \frac1i$. Khi đó $c_i \mu_{a,r_i} \to \tau$, nên $\tau \in \operatorname{Tan}(\mu, a)$. Một phần tử của $\operatorname{Tan}(\nu, y)$ là một giới hạn như vậy của các độ đo $c_i \, \nu_{y,\varrho_i}$, và theo bước 2 chúng là các độ đo tiếp xúc của $\mu$ tại $a$.
:::

## Nếu mật độ tồn tại

::: definition def:mdns-uniform (Độ đo phân bố đều)
Một độ đo Radon $\nu \ne 0$ trên $\mathbb{R}^n$ là một **độ đo phân bố đều** nếu $\nu(\overline{B}(x, r)) = \nu(\overline{B}(y, r))$ với mọi $x, y \in \operatorname{supp} \nu$ và mọi $r > 0$. Nó là *$s$-đều* với hằng số $c > 0$ nếu $\nu(\overline{B}(x, r)) = c \, r^s$ với mọi $x \in \operatorname{supp} \nu$ và mọi $r > 0$.
:::

Độ đo Lebesgue trên $\mathbb{R}^n$ là $n$-đều với $c = \omega_n$, và $\mathcal{H}^m$ trên một mặt phẳng $m$ chiều là $m$-đều với $c = \omega_m$. Độ đo mặt của một mặt cầu là phân bố đều, nhưng không $s$-đều với $s > 0$, vì các hình cầu lớn có khối lượng không đổi.

::: proposition prop:mdns-uniform (Mật độ làm cho các độ đo tiếp xúc đều)
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$ và $s \ge 0$. Gọi $E$ là tập các điểm $x$ mà tại đó mật độ $\Theta^s(\mu, x)$ tồn tại với $0 < \Theta^s(\mu, x) < \infty$. Khi đó với $\mu$-hầu hết mọi $a \in E$, mọi độ đo tiếp xúc của $\mu$ tại $a$ là $s$-đều. Các giới hạn của $r_j^{-s} \mu_{a,r_j}$ có hằng số $c = \omega_s \Theta^s(\mu, a)$.
:::

::: proof
Với một số hữu tỉ $q > 0$ và các số nguyên $k, l \ge 1$, gọi $E_{q,k,l}$ là tập các điểm $x \in E$ có
$$ \big| \mu(\overline{B}(x, r)) - q \, \omega_s r^s \big| \le \tfrac1l \, \omega_s r^s \qquad \text{với mọi } 0 < r < \tfrac1k . $$ {#eq:mdns-cuts}
Với mỗi $x \in E$ và mỗi $l$, có $q$ và $k$ sao cho $x \in E_{q,k,l}$. Theo @lem:mdns-approach, hầu hết mọi $a \in E$ thỏa mãn @eq:mdns-outer-density cho mỗi tập chứa nó trong số đếm được các tập $E_{q,k,l}$. Cố định một $a$ như vậy và đặt $\theta = \Theta^s(\mu, a)$.

Cho $\nu$ là giới hạn yếu-sao của $r_j^{-s} \mu_{a,r_j}$, và cho $y \in \operatorname{supp} \nu$, $\varrho > 0$ và $l \ge 1$. Chọn $q$ và $k$ với $a \in E_{q,k,l}$. Khi đó $|\theta - q| \le \frac1l$. Bổ đề cho các điểm $a_j \in E_{q,k,l}$ với $r_j^{-s} \mu_{a_j,r_j} \to \nu_{y,1}$. Với $j$ lớn ta có $\varrho r_j < \frac1k$, nên @eq:mdns-cuts đúng tại $a_j$ cho bán kính $\varrho r_j$, và
$$ \big( \theta - \tfrac2l \big) \omega_s \varrho^s \le r_j^{-s} \mu(\overline{B}(a_j, \varrho r_j)) \le \big( \theta + \tfrac2l \big) \omega_s \varrho^s . $$
Số ở giữa là khối lượng của $\overline{B}(0, \varrho)$ đối với $r_j^{-s} \mu_{a_j,r_j}$. Theo @prop:hcov-weak-limits, ta có
$$ \nu(B(y, \varrho)) \le \big( \theta + \tfrac2l \big) \omega_s \varrho^s , \qquad \nu(\overline{B}(y, \varrho)) \ge \big( \theta - \tfrac2l \big) \omega_s \varrho^s . $$
Cho $l \to \infty$. Cận thứ nhất cũng đúng với mỗi $\varrho' > \varrho$, và $\varrho' \to \varrho$ cho $\nu(\overline{B}(y, \varrho)) \le \theta \omega_s \varrho^s$. Vậy $\nu$ là $s$-đều với hằng số $\omega_s \theta$. Mọi độ đo tiếp xúc khác tại $a$ là các bội của các giới hạn như vậy theo @prop:mdns-tangent-exists.
:::

::: check chk:mdns-tangent-measures
1. Tìm $\operatorname{Tan}(\mu, x)$ nếu $\mu$ là một khối lượng điểm tại $x$.
2. Phần nào của @prop:mdns-tangent-exists không còn đúng nếu mật độ dưới là $0$?
3. Vì sao chứng minh của @thm:mdns-tangent-tangent chia không gian các độ đo thành các tập nhỏ?
:::
