---
title: "Định lý"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/03-isop-inequality.md
source_hash: "98b2eb59"
translator: agent
reviewed_by: ""
---

Gromov tìm ra một chứng minh dùng một ánh xạ từ tập đến hình cầu và định lý divergence. Ánh xạ đó là ánh xạ mà Knothe dùng cho các vật thể lồi vào năm 1957 [@knothe1957]. Mục 5.1 của [@fusco2015] trình bày một biến thể với một ánh xạ khác.

Ý tưởng như sau. Cho $T$ ánh xạ $E$ vào hình cầu đơn vị sao cho mọi thể tích được nhân với cùng một số, $\det DT = \frac{\omega_n}{|E|}$. Giả sử $DT$ là ma trận tam giác với các phần tử dương trên đường chéo. Divergence là tổng của các phần tử này, còn định thức là tích của chúng. Vậy bất đẳng thức giữa trung bình cộng và trung bình nhân cho $\operatorname{div} T \ge n (\det DT)^{1/n}$. Vì $|T| \le 1$, định lý divergence cho
$$ P(E) \ge \int_{\partial^*E} T \cdot \nu_E \, d\mathcal{H}^{n-1} = \int_E \operatorname{div} T \, dx \ge n \Big( \frac{\omega_n}{|E|} \Big)^{1/n} |E| = n \omega_n^{1/n} |E|^{(n-1)/n} . $$ {#eq:isop-formal}
Bước ở giữa là một chỗ hổng: ánh xạ tam giác của một tập không nhất thiết liên tục. Ta sẽ dùng các hàm thuộc lớp $C^1$ thay cho các tập, và trở lại với các tập ở cuối.

## Ánh xạ tam giác

::: definition def:isop-knothe (Ánh xạ Knothe)
Cho $f$ là một hàm mật độ xác suất trên $\mathbb{R}^n$, và gọi $f_k(x_1, \dots, x_k)$ là tích phân của nó theo các biến $x_{k+1}, \dots, x_n$. Vậy $f_n = f$, và ta đặt $f_0 = 1$. Ở nơi $f_{k-1} > 0$, đặt
$$ S_k(x) = \frac{1}{f_{k-1}(x_1, \dots, x_{k-1})} \int_{-\infty}^{x_k} f_k(x_1, \dots, x_{k-1}, s) \, ds , \qquad S_f = (S_1, \dots, S_n) . $$ {#eq:isop-knothe}
Nếu $g$ là một hàm mật độ thứ hai thì **ánh xạ Knothe** từ $f$ đến $g$ là ánh xạ $T$ trên $\{f > 0\}$ thỏa mãn $S_g \circ T = S_f$, nếu có đúng một ánh xạ như vậy.
:::

Số $S_k$ chỉ phụ thuộc vào $x_1, \dots, x_k$. Đó là phần khối lượng nằm bên trái $x_k$ trên đường thẳng mà trên đó $x_1, \dots, x_{k-1}$ được cố định.

::: lemma lem:isop-knothe (Ánh xạ đến hình lập phương)
Cho $f \in C_c^1(\mathbb{R}^n)$ với $f \ge 0$ và $\int f = 1$, và đặt $\Omega = \{f > 0\}$. Khi đó $S_f \colon \Omega \to (0, 1)^n$ thuộc lớp $C^1$. Đạo hàm của nó là ma trận tam giác dưới với các phần tử dương trên đường chéo, và $\det DS_f = f$. Nếu $\Omega$ lồi thì $S_f$ là một song ánh lên $(0, 1)^n$ với ánh xạ ngược thuộc lớp $C^1$.
:::

::: proof
Ta có thể lấy đạo hàm dưới dấu tích phân, nên $f_k \in C_c^1(\mathbb{R}^k)$. Với $x \in \Omega$, hàm $f$ dương ở gần $x$, nên $f_k(x_1, \dots, x_k) > 0$. Do đó $S_k$ thuộc lớp $C^1$ trên $\Omega$. Hàm $s \mapsto f_k(x_1, \dots, x_{k-1}, s)$ có tích phân $f_{k-1}(x_1, \dots, x_{k-1})$ và dương ở gần $x_k$. Vậy $0 < S_k < 1$. Ta có $\partial_k S_k = \frac{f_k}{f_{k-1}} > 0$, và $\partial_j S_k = 0$ với $j > k$. Tích của các phần tử trên đường chéo là $\frac{f_n}{f_0} = f$.

Cho $\Omega$ lồi. Tập $\{f_k > 0\}$ là hình chiếu của $\Omega$ lên $k$ tọa độ đầu tiên, nên nó mở và lồi. Cố định $q \in (0, 1)^n$, và giả sử đã tìm được $x_1, \dots, x_{k-1}$ với $f_{k-1}(x_1, \dots, x_{k-1}) > 0$. Các số $s$ với $f_k(x_1, \dots, x_{k-1}, s) > 0$ tạo thành một khoảng mở, và trên đó $S_k$ tăng ngặt từ $0$ đến $1$. Vậy có đúng một $x_k$ trong khoảng này cho giá trị $q_k$. Sau $n$ bước, ta có điểm duy nhất $x \in \Omega$ với $S_f(x) = q$. Ánh xạ ngược thuộc lớp $C^1$ theo @thm:bder-inverse-function.
:::

::: example ex:isop-knothe (Từ một tam giác đến một hình vuông)
Cho $f = 2$ trên tam giác $\Omega = \{0 < y < x < 1\}$ và $f = 0$ ở những nơi khác. Khi đó $f_1(x) = 2x$ trên $(0, 1)$. Vậy $S_1 = \int_0^x 2s \, ds = x^2$ và $S_2 = \frac{1}{2x} \int_0^y 2 \, ds = \frac yx$. Ánh xạ Knothe đến mật độ đều của hình vuông đơn vị là
$$ T(x, y) = \Big( x^2, \ \frac yx \Big) , \qquad DT = \begin{pmatrix} 2x & 0 \\ -y/x^2 & 1/x \end{pmatrix} , \qquad \det DT = 2 . $$ {#eq:isop-triangle-map}
Ánh xạ ngược là $(p, q) \mapsto (\sqrt p, q \sqrt p)$. Divergence $2x + \frac1x$ ít nhất là $2\sqrt2 = 2 (\det DT)^{1/2}$, và dấu bằng chỉ xảy ra với $x = \frac{1}{\sqrt2}$. Tại đỉnh $0$, ánh xạ không có giới hạn: các điểm $(x, cx)$ với $0 < c < 1$ được đưa đến $(x^2, c)$, nên ảnh của chúng tiến tới $(0, c)$. Toàn bộ cạnh trái của hình vuông thuộc về đỉnh này, như @fig:isop-knothe cho thấy. Ánh xạ thì bị chặn, còn đạo hàm của nó thì không.
:::

::: figure fig:isop-knothe {fig=n20-isop-knothe width=0.95}
Ánh xạ Knothe của @ex:isop-knothe. (a) Các đường trong tam giác: các đoạn thẳng đứng và các tia từ đỉnh. (b) Ảnh của chúng là các đường của một lưới trong hình vuông. Mọi ô của (a) có cùng diện tích.
:::

Với các tập có bước nhảy, chính ánh xạ cũng có bước nhảy. Cho $E = ((0, 1] \times (0, 1)) \cup ((1, 2) \times (0, 2))$ với một mật độ hằng. Lát cắt trên $x$ có độ dài $1$ khi $x \le 1$ và $2$ khi $x > 1$. Vậy $S_2 = y$ ở bên trái và $S_2 = \frac y2$ ở bên phải, và $S_f$ không liên tục trên đoạn thẳng nằm giữa hai phần.

## Bất đẳng thức cho các hàm

Mệnh đề tiếp theo có một tập lồi mở $K$ thay cho hình cầu. Mục 7.8 dùng nó cho các tập khác hình cầu. Gọi $h_K(y) = \sup_{x \in K} x \cdot y$ là *hàm tựa* của $K$. Với hình cầu đơn vị, nó là $|y|$.

::: proposition prop:isop-functions (Một bất đẳng thức cho các hàm)
Cho $K \subset \mathbb{R}^n$ mở, bị chặn và lồi với $0 \in K$. Cho $u \in C_c^1(\mathbb{R}^n)$ với $u \ge 0$, và đặt $p = \frac{n}{n-1}$. Khi đó
$$ n |K|^{1/n} \, \lVert u \rVert_p \le \int_{\mathbb{R}^n} h_K(-\nabla u) \, dx . $$ {#eq:isop-functions}
:::

::: proof
Cả hai vế được nhân với $c$ nếu ta lấy $cu$ với $c > 0$, và với $u = 0$ thì khẳng định đúng. Vậy cho $\int u^p = 1$.

*Bước 1: các hàm mật độ.* Vì $p > 1$, hàm $f = u^p$ thuộc $C_c^1(\mathbb{R}^n)$, và $\int f = 1$. Đặt $\Omega = \{u > 0\}$. Cho $0 < \delta < 1$. Ta dựng một hàm mật độ $g \in C_c^1(\mathbb{R}^n)$ với $\{g > 0\} = K$ và $g \le \frac{1 + \delta}{|K|}$. Cho $K_1 \subset K_2 \subset \cdots$ là các tập compact có hợp là $K$. Cho $\zeta_j \in C_c^\infty(K)$ với $0 \le \zeta_j \le 1$ và $\zeta_j = 1$ trên $K_j$. Lấy $c_j > 0$ với $\sum_j c_j = 1$ và $\sum_j c_j \sup |\nabla \zeta_j| < \infty$. Khi đó $G = \sum_j c_j \zeta_j$ thuộc lớp $C^1$, $0 \le G \le 1$, và $G > 0$ đúng trên $K$. Ta chọn $c_1$ gần $1$ và $|K_1|$ gần $|K|$ sao cho $\int G \ge c_1 |K_1| \ge \frac{|K|}{1 + \delta}$. Đặt $g = G / \int G$.

*Bước 2: ánh xạ.* Theo @lem:isop-knothe, ánh xạ Knothe $T = S_g^{-1} \circ S_f \colon \Omega \to K$ thuộc lớp $C^1$. Đạo hàm của nó là một tích các ma trận tam giác dưới có đường chéo dương, nên nó cũng có dạng này. Từ $S_g \circ T = S_f$ ta được $g(T) \det DT = f$. Do đó
$$ \det DT \ge \frac{|K|}{1 + \delta} \, u^p , \qquad \operatorname{div} T \ge n (\det DT)^{1/n} \ge n \Big( \frac{|K|}{1 + \delta} \Big)^{1/n} u^{p/n} . $$ {#eq:isop-divergence-bound}
Ở đây @prop:lag-am-gm được dùng cho $n$ phần tử trên đường chéo.

*Bước 3: tích phân.* Cho $\varepsilon > 0$. Trường $(u - \varepsilon)^+ \, T$, được mở rộng bằng $0$, là Lipschitz. Giá của nó nằm trong tập compact $\{u \ge \varepsilon\} \subset \Omega$. Vậy tích phân của divergence của nó bằng $0$, và
$$ \int (u - \varepsilon)^+ \operatorname{div} T \, dx = \int_{\{u > \varepsilon\}} T \cdot (-\nabla u) \, dx \le \int h_K(-\nabla u) \, dx , $$
vì $T(x) \in K$ và $h_K \ge 0$. Ta thay @eq:isop-divergence-bound vào và cho $\varepsilon \to 0$. Vì $1 + \frac pn = p$, sự hội tụ đơn điệu cho
$$ n \Big( \frac{|K|}{1 + \delta} \Big)^{1/n} \int u^p \, dx \le \int h_K(-\nabla u) \, dx . $$
Cho $\delta \to 0$.
:::

::: theorem thm:isop-inequality (Bất đẳng thức đẳng chu)
Cho $E \subset \mathbb{R}^n$ đo được với $|E| < \infty$. Khi đó
$$ P(E) \ge n \omega_n^{1/n} \, |E|^{(n-1)/n} . $$ {#eq:isop-inequality}
Với một hình cầu thì có dấu bằng.
:::

::: proof
Ta có thể giả sử $P(E) < \infty$. Chứng minh của @cor:fper-smooth-sets cho các hàm $w_j \in C_c^\infty(\mathbb{R}^n)$ có giá trị trong $[0, 1]$, với $\int |w_j - 1_E| \to 0$ và $\limsup_j \int |\nabla w_j| \le P(E)$. Với $K$ là hình cầu đơn vị, @eq:isop-functions nói rằng $n \omega_n^{1/n} \lVert w_j \rVert_p \le \int |\nabla w_j|$. Với một dãy con, $w_j \to 1_E$ hầu khắp nơi. Vậy theo bổ đề Fatou, $n \omega_n^{1/n} |E|^{1/p} \le P(E)$. Với một hình cầu bán kính $r$, cả hai vế là $n \omega_n r^{n-1}$.
:::

Đây là **bất đẳng thức đẳng chu với hằng số tốt nhất**. *Tốt nhất* có nghĩa là không thể có hằng số nào lớn hơn.

## Các tập có dấu bằng

::: theorem thm:isop-equality (Chỉ có hình cầu)
Cho $E \subset \mathbb{R}^n$ đo được với $0 < |E| < \infty$ và có dấu bằng trong @eq:isop-inequality. Khi đó có một hình cầu $B$ với $|E \Delta B| = 0$.
:::

Ý tưởng là của De Giorgi: phép đối xứng hóa không thể làm cho $E$ tốt hơn, nên trường hợp dấu bằng trong @thm:isop-steiner xảy ra theo mỗi hướng. @fig:isop-equality cho thấy một tập có các lát cắt đúng theo một hướng mà vẫn chưa phải là tốt nhất.

::: figure fig:isop-equality {fig=n20-isop-equality width=0.95}
(a) Hình tròn đơn vị với các dây cung thẳng đứng và trung điểm của chúng. (b) Một tập có các dây cung với cùng những độ dài đó, nhưng các trung điểm nằm trên đường cong $y = 0.35 \sin 2x$. Hai diện tích bằng nhau, còn chu vi của tập thứ hai lớn hơn.
:::

::: proof
*Bước 1: các khoảng.* Cho $E^s$ là tập đối xứng hóa của $E$ theo một hướng nào đó. Theo @thm:isop-steiner và @eq:isop-inequality cho $E^s$, ta có $P(E^s) \le P(E) \le P(E^s)$. Vậy theo mọi hướng, hầu hết mọi lát cắt của $E$ là một khoảng, sai khác một tập có độ đo không.

*Bước 2: tính lồi.* Cho $E$ là một tập Borel, và cố định $0 < s < 1$. Ta khẳng định rằng
$$ (1 - s) x + s y \in E \qquad \text{với hầu hết mọi } (x, y) \in E \times E . $$ {#eq:isop-almost-convex}
Gọi $M$ là tập các cặp trong $E \times E$ mà điều này sai. Ta viết $y = x + \rho \theta$ trong tọa độ cực (@thm:cvar-polar) và dùng định lý Tonelli. Xét một hướng $\theta$ bất kỳ. Chỉ cần chứng tỏ rằng trên hầu hết mọi đường thẳng theo hướng này, tập các cặp $(a, b) \in \mathbb{R}^2$ thuộc $M$ là một tập có độ đo không. Cho lát cắt trên đường thẳng là một khoảng $J$, sai khác một tập có độ đo không. Khi đó hầu hết mọi cặp điểm của lát cắt thuộc $J \times J$, nên $(1 - s) a + s b \in J$. Các cặp mà điểm này thuộc tập có độ đo không $J \setminus E$ tạo thành một tập có độ đo không. Điều này chứng minh @eq:isop-almost-convex.

Bây giờ cho $x_0, y_0$ là các điểm mật độ $1$ của $E$, và $c = (1 - s) x_0 + s y_0$. Với $h, k \in B(0, r)$, đặt
$$ x = x_0 + h - s k , \qquad y = y_0 + h + (1 - s) k , \qquad \text{nên} \quad (1 - s) x + s y = c + h . $$
Ánh xạ tuyến tính $(h, k) \mapsto (x - x_0, y - y_0)$ có định thức $1$. Vậy với hầu hết mọi cặp $(h, k)$ thỏa mãn $c + h \notin E$, ta có $x \notin E$ hoặc $y \notin E$. Với $k$ cố định, các $h$ với $x \notin E$ có độ đo không quá $|B(x_0, 2r) \setminus E| = o(r^n)$, và điều tương tự đúng với $y$. Vậy
$$ |B(c, r) \setminus E| \cdot |B(0, r)| \le o(r^n) \cdot |B(0, r)| , $$
và $c$ là một điểm mật độ $1$. Do đó $E^{(1)}$ lồi, và $|E \Delta E^{(1)}| = 0$ theo @thm:ldiff-density.

Một tập lồi có độ đo dương không nằm trong siêu phẳng nào, nên nó có điểm trong. Gọi $K$ là phần trong của $E^{(1)}$. Nếu $B(q, r) \subset K$ thì với $\lambda > 1$, bao đóng của $K$ nằm trong $q + \lambda (K - q)$. Vậy $|\partial K| = 0$ và $|E \Delta K| = 0$. Tập $K$ bị chặn: cùng với $B(q, r)$ và một điểm $x$, nó chứa bao lồi của chúng, có thể tích ít nhất là $\frac{\omega_{n-1}}{n} r^{n-1} |x - q|$.

*Bước 3: một phép đối xứng theo mỗi hướng.* Lấy hướng $e_n$. Có một tập lồi mở bị chặn $D \subset \mathbb{R}^{n-1}$ và các hàm $a < b$ trên $D$ với
$$ K = \{ (z, t) : z \in D, \ a(z) < t < b(z) \} , $$ {#eq:isop-two-functions}
trong đó $a$ lồi và $b$ lõm. Chúng bị chặn. Một hàm lồi với $|a| \le m$ có độ dốc không quá $\frac{2m}{r}$ tại các điểm cách $\partial D$ hơn $r$, vì ta có thể kéo dài một dây cung thêm độ dài $r$. Vậy $a$ và $b$ là Lipschitz địa phương. Đặt $v = b - a$ trên $D$ và $v = 0$ ở những nơi khác.

Cho $D'$ là một tập lồi mở có bao đóng compact trong $D$. Ở đó $a$ và $b$ là Lipschitz, và ta có thể dùng @exr:fper-graph ở gần mỗi đồ thị trong hai đồ thị. Bây giờ cho $D'$ tăng dần đến $D$. Ta được $P(K; D \times \mathbb{R}) = \int_D \big( \sqrt{1 + |\nabla a|^2} + \sqrt{1 + |\nabla b|^2} \big) \, dz$. Theo @lem:isop-sections, $P(K; W \times \mathbb{R}) \ge |Dv|(\partial D)$ với mỗi tập mở $W \supset \partial D$. Nếu các tập $W$ này giảm dần đến $\partial D$ thì ta được $P(K; \partial D \times \mathbb{R}) \ge |Dv|(\partial D)$. Phần 2 của bổ đề cho một cận cho $K^s$. Biên $\partial D$ là một tập có độ đo không, và trên $D$ độ đo $Dv$ có mật độ $\nabla v$. Vậy
$$ P(K^s) \le \int_D \sqrt{4 + |\nabla v|^2} \, dz + |Dv|(\partial D) . $$
Vì $P(K^s) = P(K)$, ta thấy
$$ \int_D \Big( \sqrt{1 + |\nabla a|^2} + \sqrt{1 + |\nabla b|^2} - \sqrt{4 + |\nabla b - \nabla a|^2} \Big) \, dz \le 0 . $$ {#eq:isop-strict}
Hai vectơ $(1, -\nabla a)$ và $(1, \nabla b)$ có tổng $(2, \nabla b - \nabla a)$. Vậy hàm dưới dấu tích phân ít nhất là $0$ theo bất đẳng thức tam giác. Nó chỉ bằng $0$ nếu hai vectơ song song, tức là khi $-\nabla a = \nabla b$. Do đó $\nabla(a + b) = 0$ hầu khắp nơi trên $D$. Theo @prop:esb-constant, $a + b$ là một hằng số $2c$, và $K$ đối xứng qua siêu phẳng $\{t = c\}$.

*Bước 4: một hình cầu.* Với mỗi hướng $\theta$, tập $K$ đối xứng qua một siêu phẳng trực giao với $\theta$. Siêu phẳng này chứa khối tâm của $K$. Ta đặt khối tâm tại $0$. Vậy mỗi phép đối xứng qua một siêu phẳng chứa $0$ biến $K$ thành chính nó. Nếu $|x| = |y|$ và $x \ne y$ thì phép đối xứng qua siêu phẳng có pháp tuyến $x - y$ biến $x$ thành $y$ (@prop:orth-householder-target). Vậy cùng với $x$, tập $K$ chứa toàn bộ mặt cầu bán kính $|x|$, và nhờ tính lồi, nó chứa cả hình cầu giới hạn bởi mặt cầu này. Một tập mở bị chặn có tính chất này là một hình cầu mở $B(0, r)$.
:::

::: check chk:isop-inequality
1. Bất đẳng thức nào trong @eq:isop-formal là đẳng thức với một hình cầu $E$ bán kính $r$ và ánh xạ $T(x) = \frac xr$?
2. Tính $S_f$ cho mật độ đều của hình vuông đơn vị và cho hàm mật độ $f(x, y) = 4xy$ trên đó.
3. Vì sao chứng minh của @thm:isop-equality không dùng một tập có chu vi nhỏ nhất?
:::
