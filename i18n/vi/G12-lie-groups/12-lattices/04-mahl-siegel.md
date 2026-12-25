---
title: "Tập Siegel"
source: content/G12-lie-groups/12-lattices/04-mahl-siegel.md
source_hash: "0f79b6b4"
translator: agent
reviewed_by: ""
---

Với $n = 2$, ta biết một tập gặp hầu mọi quỹ đạo một lần, sai khác dấu. Với $n$ lớn hơn, một tập như vậy rất phức tạp. Để có thể tích hữu hạn, ta cần ít hơn: một tập có độ đo hữu hạn gặp mọi quỹ đạo ít nhất một lần. Theo @lem:mahl-count, như vậy là đủ.

::: definition def:mahl-siegel-set (Tập Siegel)
[[siegel-set|**Tập Siegel**]] của $SL(n, \mathbb{R})$ là tập $\mathfrak{S}$ gồm các tích $g = kan$ với $k \in K$, $a \in A$, $n \in N$ và
$$ \frac{a_i}{a_{i + 1}} \le \frac{2}{\sqrt3} \quad (1 \le i < n) , \qquad |n_{ij}| \le \frac12 \quad (i < j) . $$ {#eq:mahl-siegel-set}
:::

::: lean def:mahl-siegel-set
:::

Các điều kiện này độc lập với nhau. Điều đó làm cho việc lấy tích phân trên $\mathfrak{S}$ trở nên dễ dàng. Xét theo cơ sở $v_1, \dots, v_n$ gồm các cột của $g$, số $a_i$ là khoảng cách từ $v_i$ đến không gian sinh bởi $v_1, \dots, v_{i - 1}$. Điều kiện thứ nhất nói rằng các khoảng cách này không giảm quá nhanh.

::: theorem thm:mahl-siegel (Rút gọn cơ sở) {lean="none: Siegel sets are not in Mathlib"}
$SL(n, \mathbb{R}) = \mathfrak{S} \cdot SL(n, \mathbb{Z})$. Nói cách khác, mọi dàn có đối thể tích $1$ trong $\mathbb{R}^n$ có một cơ sở định hướng dương với @eq:mahl-siegel-set.
:::

::: proof
Cho $\Lambda$ là một dàn có đối thể tích bất kỳ trong một không gian Euclid $E$ có số chiều $n$. Ta chứng minh bằng quy nạp theo $n$ rằng $\Lambda$ có một cơ sở thỏa mãn @eq:mahl-siegel-set, có vectơ thứ nhất là một vectơ khác không ngắn nhất. Ở đây $a_i$, $n_{ij}$ là các số trong @eq:mahl-gram. Với $n = 1$, không có gì phải chứng minh.

Cho $n \ge 2$, và cho $v_1$ là một vectơ khác không ngắn nhất, với $a_1 = |v_1|$. Cho $p$ là phép chiếu trực giao của $E$ lên $E' = v_1^\perp$. Cho $w \in \Lambda$ với $p(w) \ne 0$. Ta cộng một bội của $v_1$ vào $w$ sao cho $w = xv_1 + p(w)$ với $|x| \le \frac12$. Vì $|w| \ge |v_1|$,
$$ |p(w)|^2 = |w|^2 - x^2|v_1|^2 \ge \tfrac34|v_1|^2 . $$ {#eq:mahl-projection}
Vậy các phần tử khác không của $\Lambda' = p(\Lambda)$ có độ dài ít nhất là $\frac{\sqrt3}{2}a_1$. Do đó $\Lambda'$ rời rạc, và nó sinh ra $E'$, nên nó là một dàn trong $E'$ theo @lem:gexp-discrete. Theo quy nạp, nó có một cơ sở $v_2', \dots, v_n'$ thỏa mãn @eq:mahl-siegel-set, và $a_2 = |v_2'| \ge \frac{\sqrt3}{2}a_1$.

Chọn $v_j \in \Lambda$ với $p(v_j) = v_j'$ khi $j \ge 2$. Các phần tử của $\Lambda$ trong hạt nhân của $p$ là các bội nguyên của $v_1$, vì $v_1$ là một vectơ ngắn nhất. Vậy $v_1, \dots, v_n$ là một cơ sở của $\Lambda$. Ta vẫn có thể cộng các bội của $v_1$ vào $v_j$, và ta làm điều này sao cho $|n_{1j}| \le \frac12$. Các số khác $a_i$, $n_{ij}$ với $i \ge 2$ là các số của cơ sở $v_2', \dots, v_n'$. Điều này kết thúc phép quy nạp.

Nếu cơ sở có hướng sai, thay $v_n$ bằng $-v_n$. Khi đó chỉ $k_n$ và dấu của các $n_{in}$ thay đổi. Với đối thể tích $1$, ma trận $g$ có các cột này nằm trong $SL(n, \mathbb{R})$ và trong $\mathfrak{S}$.
:::

::: corollary cor:mahl-hermite (Cận Hermite) {lean="none: chứng minh cần phép rút gọn về một tập Siegel, mà thư viện này chưa phát biểu"}
Mọi dàn có đối thể tích $1$ trong $\mathbb{R}^n$ có một vectơ khác không với độ dài nhiều nhất là $(4/3)^{(n - 1)/4}$.
:::

::: proof
Lấy cơ sở của chứng minh vừa rồi. Từ $a_i \ge (\frac{\sqrt3}{2})^{i - 1}a_1$ và $\prod a_i = 1$, ta được $1 \ge a_1^n(\frac{\sqrt3}{2})^{n(n - 1)/2}$. Vậy $a_1 \le (\frac{2}{\sqrt3})^{(n - 1)/2}$.
:::

Hermite dùng cận này cho các dạng toàn phương [@hermite1851], theo ngôn ngữ của Mục 12.7. Người ta biết các cận tốt hơn với mọi $n \ge 3$, nhưng ở đây cận này là đủ.

::: theorem thm:mahl-finite-volume ($SL(n, \mathbb{Z})$ là một dàn) {lean="none: not in Mathlib"}
Với $n \ge 2$, nhóm $SL(n, \mathbb{Z})$ là một dàn trong $SL(n, \mathbb{R})$. Với độ đo @eq:mahl-kan, trong đó $K$ có khối lượng $1$ và $da = \prod dt_i/t_i$, đối thể tích của nó nhiều nhất là
$$ \mu_G(\mathfrak{S}) = \prod_{i = 1}^{n - 1} \frac{1}{i(n - i)} \Big( \frac{2}{\sqrt3} \Big)^{i(n - i)} . $$ {#eq:mahl-siegel-volume}
:::

::: proof
Trong các tọa độ của @lem:mahl-kan, tích phân trên $\mathfrak{S}$ là một tích. Tích phân trên $K$ là $1$, và mỗi $n_{ij}$ cho $1$. Số $t_i$ cho $\int_0^{2/\sqrt3} t^{i(n - i)} \, dt/t$, và tích phân này hữu hạn vì $i(n - i) > 0$. Theo @thm:mahl-siegel, tập $\mathfrak{S}$ gặp mọi lớp kề. Vậy @lem:mahl-count cho $\operatorname{covol}(\Gamma) \le \mu_G(\mathfrak{S}) < \infty$.
:::

Các số mũ $i(n - i)$ đến từ $\rho(a)$. Vì $t_1 \cdots t_{n - 1} = a_1/a_n$, một $a_1$ nhỏ bên cạnh một $a_n$ lớn làm cho ít nhất một $t_i$ nhỏ, và ở đó độ đo Haar của $SL(n, \mathbb{R})$ có ít khối lượng. Đây là lý do tại sao thể tích hữu hạn dù $X_n$ không compact.

::: example ex:mahl-siegel-overlap (Phần chồng lên nhau với $n = 2$)
Với $n = 2$, các điều kiện nói rằng $|x| \le \frac12$ và $y \ge \frac{\sqrt3}{2}$. Dải này chứa $\mathcal{F}$ (@fig:mahl-siegel), và diện tích của nó là $\frac{2}{\sqrt3} \approx 1.1547$. Diện tích của $\mathcal{F}$ là $\frac\pi3 \approx 1.0472$. Các điểm của dải với $|\tau| < 1$ có một bản sao thứ hai trong $\mathcal{F}$, bởi $\tau \mapsto -1/\tau$. Vậy dải này đếm hai lần một phần $(1.1547 - 1.0472)/1.0472 \approx 10.3\%$ của mọi dàn.

Với $n = 3$, cận @eq:mahl-siegel-volume là $(\frac12 \cdot \frac43)^2 = \frac49$.
:::

::: figure fig:mahl-siegel {fig=g12-mahl-siegel width=0.8}
Trái: tập Siegel với $n = 2$ là một dải có $\mathcal{F}$ ở bên trong. Các phần nhạt bên dưới cung tròn được đếm hai lần. Phải: các ảnh của những phần này dưới $\tau \mapsto -1/\tau$ nằm trong $\mathcal{F}$.
:::

::: check chk:mahl-siegel
1. Chứng minh rằng cơ sở $(1, 0)$, $(\frac12, \frac{\sqrt3}{2})$ thỏa mãn các điều kiện Siegel, và đẳng thức xảy ra hai lần.
2. Tại sao chứng minh lấy một vectơ ngắn nhất làm $v_1$? Nó dùng điều gì?
3. Tính cận @eq:mahl-siegel-volume với $n = 4$.
:::
