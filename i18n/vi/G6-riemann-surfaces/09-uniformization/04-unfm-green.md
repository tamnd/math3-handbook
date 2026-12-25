---
title: "Hàm Green"
source: content/G6-riemann-surfaces/09-uniformization/04-unfm-green.md
source_hash: "8a299b3f"
translator: agent
reviewed_by: ""
---

Mục này xác định thế vị của một điện tích điểm tồn tại trên những mặt nào. Câu trả lời phụ thuộc vào dáng điệu của mặt tại vô cùng, và không phụ thuộc vào vị trí của điện tích. Khi không có thế vị như vậy, các hàm chỉnh hình bị chặn là hằng.

## Hàm Green và đĩa

Cho $X$ là một mặt Riemann, $p \in X$, và $z$ là một bản đồ với $z(p) = 0$. Một hàm điều hòa $h$ trên $X \setminus \{ p \}$ có một *cực lôgarit* tại $p$ nếu $h + \log |z|$ thác triển được thành một hàm điều hòa gần $p$. Với một bản đồ khác $z'$ có $z'(p) = 0$, thương $z'/z$ chỉnh hình và khác $0$ gần $p$, nên $\log |z'| - \log |z|$ điều hòa ở đó. Tính chất này không phụ thuộc vào bản đồ.

::: definition def:unfm-green (Hàm Green)
**Hàm Green của một mặt Riemann** $X$ với cực điểm $p$ là hàm điều hòa dương nhỏ nhất $G_p$ trên $X \setminus \{ p \}$ có cực lôgarit tại $p$. Tức là $G_p > 0$, và $G_p \leq h$ với mỗi hàm điều hòa dương $h$ trên $X \setminus \{ p \}$ có cực lôgarit tại $p$.
:::

::: lean def:unfm-green
:::

Có nhiều nhất một hàm như vậy, và có thể không có hàm nào. Theo định nghĩa, một ánh xạ song chỉnh hình $F \colon X \to Y$ biến hàm Green này thành hàm Green kia, $G_{F(p)} \circ F = G_p$.

::: proposition prop:unfm-green-disc (Hàm Green của đĩa) {lean="none: Mathlib không có hàm Green của một miền hay của một mặt Riemann"}
Cho $a \in \mathbb{D}$. Hàm Green của $\mathbb{D}$ với cực điểm $a$ là
$$ G_a(z) = - \log \left| \frac{z - a}{1 - \bar{a} z} \right| . $$ {#eq:unfm-green-disc}
:::

::: proof
Ánh xạ $\varphi(z) = \frac{z - a}{1 - \bar{a} z}$ là một tự đẳng cấu của $\mathbb{D}$ với $\varphi(a) = 0$ (@thm:conf-disc-automorphisms). Vậy $G_a$ dương và điều hòa bên ngoài $a$, với một cực lôgarit tại $a$. Cho $h$ là một hàm khác như vậy và $\varepsilon > 0$. Hàm $G_a - (1 + \varepsilon) h$ dần tới $- \infty$ tại $a$. Vì $G_a(z) \to 0$ khi $|z| \to 1$ và $h > 0$ nên $\limsup$ của nó tại mỗi điểm của đường tròn đơn vị không lớn hơn $0$. Theo nguyên lý so sánh trên $\mathbb{D} \setminus \{ a \} \subset \mathbb{C}$, ta có $G_a \leq (1 + \varepsilon) h$. Cho $\varepsilon \to 0$.
:::

@fig:unfm-green-disc vẽ các đường mức với đĩa và với một hình vành khăn. Trên hình vành khăn không có công thức đơn giản, nhưng định lý của mục này chứng tỏ rằng hàm đó tồn tại.

::: figure fig:unfm-green-disc {fig=g6-unfm-green-disc width=0.95}
Các đường mức của hàm Green, với các giá trị $0.1$, $0.25$, $0.5$, $1$ và $2$. (a) Đĩa đơn vị với cực điểm $0$. Các đường cong là các đường tròn. (b) Hình vành khăn $\frac{1}{4} < |z| < 1$ với cực điểm $0.6$. Mỗi đường cong này đi vòng quanh cực điểm chứ không vòng quanh lỗ.
:::

## Các hàm cắt nhỏ

Để biết $G_p$ có tồn tại hay không, ta thử tắt một hàm với chi phí thấp. Với một hàm thực trơn $\chi$ có giá compact, $\| d\chi \|^2 = \int_X d\chi \wedge \star d\chi$ là tích phân Dirichlet của nó (@def:sdf-inner-product). Ta nói rằng $X$ *có các hàm cắt nhỏ* nếu với mỗi tập compact $K \subset X$ và mỗi $\varepsilon > 0$ có một hàm trơn $\chi \colon X \to [0, 1]$ có giá compact, $\chi = 1$ trên $K$ và $\| d\chi \| < \varepsilon$. Một mặt compact có các hàm cắt nhỏ, vì được phép lấy $\chi = 1$.

Cố định một hàm trơn tăng $\beta \colon \mathbb{R} \to [0, 1]$ với $\beta(t) = 0$ khi $t \leq \frac{1}{8}$ và $\beta(t) = 1$ khi $t \geq \frac{1}{2}$ (@lem:pou-step), và cho $c$ là giá trị cực đại của $\beta'$.

::: proposition prop:unfm-compact-no-green (Các mặt compact bỏ đi hữu hạn điểm) {lean="none: chứng minh cần các hàm cắt có năng lượng Dirichlet nhỏ quanh mỗi điểm bị bỏ đi, và Mathlib không có năng lượng Dirichlet trên một mặt"}
Cho $Y$ là một mặt Riemann compact và $E \subset Y$ là một tập hữu hạn, có thể rỗng. Khi đó $Y \setminus E$ có các hàm cắt nhỏ.
:::

::: proof
Chọn các bản đồ $z_e$ có tâm tại các điểm $e \in E$, với ảnh chứa đĩa đơn vị đóng, sao cho các tập $\{ |z_e| \leq 1 \}$ rời nhau. Với $0 < \delta < 1$, đặt
$$ \chi_\delta = 1 - \beta \Big( \frac{\log |z_e|}{\log \delta} \Big) \ \text{ khi } 0 < |z_e| \leq 1 , \qquad \chi_\delta = 1 \ \text{ ở những chỗ khác} . $$ {#eq:unfm-log-cutoff}
Hàm này bằng $1$ khi $|z_e| \geq \delta^{1/8}$ và bằng $0$ khi $|z_e| \leq \delta^{1/2}$. Vậy nó trơn, giá của nó compact, và nó bằng $1$ trên một tập con compact cho trước của $Y \setminus E$ nếu $\delta$ nhỏ. Dùng tọa độ cực,
$$ \| d\chi_\delta \|^2 \leq \sum_{e \in E} \int_{\delta}^{1} \frac{c^2}{(\log \delta)^2} \cdot \frac{1}{\rho^2} \, 2 \pi \rho \, d\rho = \frac{2 \pi c^2 \, |E|}{|\log \delta|} , $$
và đại lượng này dần tới $0$ khi $\delta \to 0$.
:::

Vậy $\mathbb{P}^1$, $\mathbb{C}$, $\mathbb{C} \setminus \{ 0, 1 \}$ và mỗi xuyến đều có các hàm cắt nhỏ.

::: lemma lem:unfm-liouville (Các hàm bị chặn là hằng) {lean="none: chứng minh lấy tích phân từng phần với các hàm cắt trên mặt, và Mathlib không có tích phân từng phần trên đa tạp"}
Giả sử $X$ có các hàm cắt nhỏ. Cho $S$ là một hàm thực trơn bị chặn trên $X$ với $\Delta S \geq 0$ trong mỗi bản đồ. Khi đó $S$ là hằng. Nói riêng, mỗi hàm chỉnh hình bị chặn trên $X$ là hằng.
:::

::: proof
Trong một bản đồ, $d \star dS = \Delta S \, dx \wedge dy$. Cho $|S| \leq M$, và cho $\chi$ là một hàm trơn có giá compact và giá trị trong $[0, 1]$. Dạng $\chi^2 (S + M) \star dS$ có giá compact, nên theo định lý Stokes (@thm:stk-stokes)
$$ 0 = \int_X \chi^2 \, dS \wedge \star dS + \int_X 2 \chi (S + M) \, d\chi \wedge \star dS + \int_X \chi^2 (S + M) \, d \star dS . $$
Tích phân cuối không âm. Vậy theo bất đẳng thức Cauchy-Schwarz
$$ \| \chi \, dS \|^2 \leq 4 M \, \| d\chi \| \, \| \chi \, dS \| , \qquad \text{tức là} \quad \| \chi \, dS \| \leq 4 M \| d\chi \| . $$
Cho $K$ là một tập compact. Với $\chi = 1$ trên $K$ và $\| d\chi \| < \varepsilon$, ta được $\int_K dS \wedge \star dS \leq (4 M \varepsilon)^2$ với mỗi $\varepsilon > 0$. Vậy $dS = 0$ trên mỗi $K$. Với một hàm chỉnh hình, hãy áp dụng điều này cho phần thực và phần ảo của nó, là các hàm điều hòa.
:::

## Định lý

::: theorem thm:unfm-green (Sự tồn tại của hàm Green) {lean="none: chứng minh dùng phương pháp Perron, thế vị của các đĩa và bổ đề rằng các hàm điều hòa bị chặn là hằng, mà Mathlib không có"}
Cho $X$ là một mặt Riemann và $p \in X$. Khi đó $X$ có một hàm Green với cực điểm $p$ khi và chỉ khi $X$ không có các hàm cắt nhỏ. Vậy nếu hàm Green tồn tại với một cực điểm thì nó tồn tại với mỗi cực điểm. Cho $\mathcal{F}_p$ là tập mọi hàm điều hòa dưới $v \geq 0$ trên $X \setminus \{ p \}$ bằng $0$ bên ngoài một tập con compact của $X$ và sao cho $v + \log |z|$ bị chặn trên gần $p$. Đó là một họ Perron, và nếu $G_p$ tồn tại thì nó là bao trên của $\mathcal{F}_p$.
:::

Điều kiện thứ hai đối với $v$ giữ họ này cách xa biên, và điều kiện thứ ba giới hạn điện tích tại $p$.

::: proof
*Các hàm cắt nhỏ loại trừ hàm Green.* Giả sử $X$ có các hàm cắt nhỏ, và cho $h$ là một hàm điều hòa dương trên $X \setminus \{ p \}$ có cực lôgarit tại $p$. Khi đó $S = e^{- 2h}$, với $S(p) = 0$, là một hàm trơn trên $X$, vì gần $p$ nó bằng $|z|^2 e^{-2k}$ với một hàm điều hòa $k$. Ngoài ra $0 \leq S \leq 1$. Từ $dS = - 2 e^{-2h} \, dh$ và $d \star dh = 0$ ta được
$$ d \star dS = 4 e^{- 2h} \, dh \wedge \star dh $$
bên ngoài $p$. Vậy $\Delta S \geq 0$, và do tính liên tục, điều này cũng đúng tại $p$. Theo @lem:unfm-liouville, $S = S(p) = 0$, điều này không thể xảy ra.

*Bối cảnh cho chiều ngược lại.* Giả sử $X$ không có các hàm cắt nhỏ. Khi đó $X$ không compact. Giả sử ảnh của bản đồ $z$ chứa $\{ |z| \leq R \}$. Cố định $r < r' < R$, đặt $D = \{ |z| \leq r \}$, và lấy một dãy vét cạn $(\Omega_n)$ và $\omega = \lim \omega_{\Omega_n}$ như trong @eq:unfm-omega.

*Khẳng định: $\omega < 1$ trên $X \setminus D$.* Tập $X \setminus D$ liên thông, như trong chứng minh của @lem:unfm-potential. Vậy theo @prop:unfm-maximum, khẳng định đúng trừ khi $\omega = 1$ tại mọi điểm. Giả sử $\omega = 1$. Ta xây dựng các hàm cắt nhỏ. Chọn $r < r_1 < r_2 < R$, một tập compact $K$, và $0 < \varepsilon < \frac{1}{2}$. Sự hội tụ là đều trên các tập con compact của $X \setminus \operatorname{int} D$. Vậy có một $\Omega = \Omega_n$ chứa $K$ sao cho $w = \omega_\Omega$ thỏa mãn $w \geq 1 - \varepsilon$ trên $K \setminus D$ và khi $r \leq |z| \leq r_2$. Đặt
$$ \chi = 1 \text{ trên } D , \qquad \chi = \beta(w) \text{ trên } \Omega \setminus D , \qquad \chi = 0 \text{ trên } X \setminus \Omega . $$
Khi đó $\chi = 1$ trên $K$ và khi $|z| \leq r_2$, và $\chi = 0$ gần $\partial \Omega$, nơi $w$ dần tới $0$. Vậy $\chi$ trơn và có giá compact.

Cho $\varphi \colon X \to [0, 1]$ là một hàm trơn, bằng $0$ khi $|z| \leq r_1$ và bằng $1$ bên ngoài $\{ |z| < r_2 \}$, và đặt $\mathrm{B}(t) = \int_0^t \beta'(s)^2 \, ds$. Khi đó $\mathrm{B}(t) = 0$ khi $t \leq \frac{1}{8}$, và $\mathrm{B}(t) = \mathrm{B}(1) \leq c^2$ khi $t \geq \frac{1}{2}$. Tại những điểm của $\Omega \setminus D$ mà $\varphi \neq 1$, ta có $\beta'(w) = 0$. Dạng $\varphi \, \mathrm{B}(w) \star dw$ có giá compact trong $\Omega \setminus D$, và $d \star dw = 0$. Theo định lý Stokes,
$$ \| d\chi \|^2 = \int \varphi \, \beta'(w)^2 \, dw \wedge \star dw = - \int \mathrm{B}(w) \, d\varphi \wedge \star dw = - \mathrm{B}(1) \int d\varphi \wedge \star dw , $$
vì $w \geq \frac{1}{2}$ trên giá của $d\varphi$. Bây giờ $d\varphi \wedge \star dw = d(w - 1) \wedge \star d\varphi$, và lại theo định lý Stokes,
$$ \| d\chi \|^2 = \mathrm{B}(1) \int (w - 1) \, d \star d\varphi \leq c^2 \varepsilon \int_{r_1 \leq |z| \leq r_2} |\Delta \varphi| \, dx \, dy . $$ {#eq:unfm-cutoff-energy}
Cách chọn $\varphi$ chỉ phụ thuộc vào $r_1$ và $r_2$, chứ không phụ thuộc vào $K$ và $\varepsilon$. Vậy $\| d\chi \|$ nhỏ tùy ý, và $X$ có các hàm cắt nhỏ, mâu thuẫn.

*Một cận cho họ.* Cho $q$ là giá trị cực đại của $\omega$ trên đường tròn $|z| = r'$. Theo khẳng định, $q < 1$. Cho $v \in \mathcal{F}_p$, cho $M$ là giá trị cực đại của nó trên đường tròn $|z| = r$, và cho $\Omega = \Omega_n$ chứa một tập compact mà bên ngoài tập đó $v = 0$. Theo nguyên lý so sánh trên $\Omega \setminus D$, ở đó $v \leq M \omega_\Omega \leq M \omega$. Vậy $v \leq M q$ khi $|z| = r'$. Với mỗi $\eta > 0$, hàm $v + \log |z| + \eta \log(|z|/r')$ điều hòa dưới khi $0 < |z| < r'$. Hàm này dần tới $- \infty$ tại $p$, và không lớn hơn $M q + \log r'$ khi $|z| = r'$. Theo nguyên lý so sánh, cho $\eta \to 0$, ta được
$$ v + \log |z| \leq M q + \log r' \qquad (0 < |z| \leq r') . $$ {#eq:unfm-green-bound}
Tại một điểm có $|z| = r$ và $v = M$, bất đẳng thức này cho $M + \log r \leq M q + \log r'$, nên
$$ M \leq M_0 = \frac{\log(r'/r)}{1 - q} . $$

*Bao trên.* Tập $\mathcal{F}_p$ là một họ Perron trên tập liên thông $X \setminus \{ p \}$. Theo cận vừa có, bao trên $G$ của nó hữu hạn trên $|z| = r$, nên nó điều hòa theo @thm:unfm-perron. Hàm $\max(0, \log(R/|z|))$, được kéo dài bởi $0$, thuộc $\mathcal{F}_p$. Cùng với @eq:unfm-green-bound, ta được $\log R \leq G + \log |z| \leq M_0 q + \log r'$ gần $p$. Vậy $k = G + \log |z|$ bị chặn và điều hòa khi $0 < |z| < r$. Cho $k_1$ là hàm điều hòa trên $|z| < r$ có cùng giá trị trên đường tròn. Với $\eta > 0$, nguyên lý so sánh cho $|k - k_1| \leq - \eta \log(|z|/r)$, nên $k = k_1$, và $G$ có cực lôgarit tại $p$. Ta có $G \geq 0$, và $G$ không phải là hằng, nên $G > 0$ theo @prop:unfm-maximum.

*Hàm nhỏ nhất.* Cho $h$ là một hàm điều hòa dương trên $X \setminus \{ p \}$ có cực lôgarit tại $p$, cho $v \in \mathcal{F}_p$ và $\eta > 0$. Hàm $v - (1 + \eta) h$ dần tới $- \infty$ tại $p$, và nó âm bên ngoài một tập compact. Theo nguyên lý so sánh trên $\Omega_n \setminus \{ p \}$ với $n$ lớn, hàm này không lớn hơn $0$. Cho $\eta \to 0$, ta được $v \leq h$. Vậy $G \leq h$, và $G = G_p$.
:::

Theo @prop:unfm-compact-no-green, một mặt compact không có hàm Green, và $\mathbb{C}$ và $\mathbb{C} \setminus \{ 0, 1 \}$ cũng không có. Nhiều sách gọi $X$ là hyperbolic khi nó có hàm Green, và là parabolic khi nó không compact và không có hàm Green. Ở đây chúng tôi không dùng các từ này theo nghĩa đó. Trong tập sách này, *hyperbolic* nghĩa là $X$ được phủ bởi đĩa, và Mục 9.6 chứng tỏ rằng $\mathbb{C} \setminus \{ 0, 1 \}$ là hyperbolic theo nghĩa này.

::: check chk:unfm-green
1. Tìm hàm Green của $H$ với cực điểm $i$.
2. Từ @eq:unfm-green-disc, chứng minh rằng $G_a(b) = G_b(a)$.
3. Cho $X \subset \mathbb{C}$ là một miền bị chặn. Chứng minh rằng $X$ có hàm Green mà không cần tính nó.
:::
