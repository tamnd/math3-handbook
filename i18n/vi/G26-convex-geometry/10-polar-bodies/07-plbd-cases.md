---
title: "Mặt phẳng và các zonoid"
source: content/G26-convex-geometry/10-polar-bodies/07-plbd-cases.md
source_hash: "ea3c52f6"
translator: agent
reviewed_by: ""
---

Trong mục này ta chứng minh cả hai giả thuyết của Mahler trong mặt phẳng, và giả thuyết đối xứng cho các zonoid trong mọi số chiều.

## Di chuyển một đỉnh

Cho $P$ là một đa giác lồi với $0 \in \operatorname{int} P$, có các đỉnh xếp theo thứ tự ngược chiều kim đồng hồ. Ta viết $\det(x, y) = x_1 y_2 - x_2 y_1$. Cho $a$, $v$, $b$ là ba đỉnh liên tiếp, và gọi $a'$ là đỉnh đứng trước $a$, $b'$ là đỉnh đứng sau $b$. Với $t \in \mathbb{R}$, đặt $v_t = v + t(b - a)$, và gọi $P_t$ là đa giác có $v_t$ ở vị trí của $v$. Gọi $J$ là tập các $t$ thỏa mãn $\det(a - a', v_t - a) > 0$ và $\det(b - v_t, b' - b) > 0$. Các điều kiện này nói rằng $P_t$ lồi và nhận $a$ và $b$ làm đỉnh. Chúng tuyến tính theo $t$, và $\det(a - a', b - a) > 0$ và $\det(b - a, b' - b) > 0$ nếu $P$ có ít nhất $4$ đỉnh, nên $J = (t_-, t_+)$ là một khoảng mở bị chặn chứa $0$. Tại $t_-$, điểm $v_t$ nằm trên đường thẳng qua $a'$ và $a$, và tại $t_+$, nó nằm trên đường thẳng qua $b$ và $b'$. Vậy $P_{t_\pm}$ có ít hơn $P$ một đỉnh. Gọi $P'$ là đa giác $P$ bỏ đi đỉnh $v$.

@fig:plbd-vertex cho thấy các điểm này với một ngũ giác đều, cùng với đa giác cực của $P_t$ và tam giác mà chứng minh của @lem:plbd-vertex cắt bỏ.

::: figure fig:plbd-vertex {fig=g26-plbd-vertex width=0.9}
Trái: một ngũ giác đều $P$, đường thẳng gồm các điểm $v_t$, điểm $v_t$ với $t = 0.3$ và hai vị trí đầu mút $P_{t_-}$ và $P_{t_+}$ (nét đứt). Phải: đa giác cực của $P_t$ với $t = 0.3$ (tô bóng), đa giác cực của $P'$ (nét đứt) và tam giác mà đường thẳng $\langle y, v_t \rangle = 1$ cắt bỏ.
:::

::: lemma lem:plbd-vertex (Di chuyển một đỉnh) {lean="none: Mathlib không có tập cực của một đa giác"}
Cho $P$ có ít nhất $4$ đỉnh, và giả sử $0$ không nằm trong tam giác mở có các đỉnh $a$, $v$, $b$. Khi đó $\operatorname{vol}(P_t) = \operatorname{vol}(P)$ với $t \in [t_-, t_+]$, và $t \mapsto \operatorname{vol}(P_t^\circ)$ lõm trên $[t_-, t_+]$. Nếu $\det(a, b) > 0$, thì với $\Delta$ là diện tích của tam giác $a v b$,
$$ \operatorname{vol}(P_t^\circ) = \operatorname{vol}(P'^\circ) - \frac{2 \Delta^2}{\det(a, b) \, \det(v_t, b) \, \det(a, v_t)} , $$ {#eq:plbd-vertex}
và hai thừa số $\det(v_t, b)$ và $\det(a, v_t)$ là các hàm tuyến tính dương của $t$.
:::

::: proof
Tam giác $a v_t b$ có đáy $[a, b]$ và có chiều cao không đổi, nên diện tích của nó bằng $\Delta$ với mọi $t$. Đa giác $P_t$ gồm $P'$ và tam giác này, nên diện tích của nó không thay đổi.

Cho $\det(a, b) > 0$. Khi đó $0$ nằm ở phía trong của cạnh $[a, b]$ của $P'$, nên $0 \in \operatorname{int} P'$ và $0 \in \operatorname{int} P_t$. Vì $0$ nằm bên trái các cạnh $[a, v_t]$ và $[v_t, b]$, các số $\det(a, v_t) = \det(a, v) + t \det(a, b)$ và $\det(v_t, b) = \det(v, b) - t \det(a, b)$ đều dương. Theo @thm:pltp-polar, $P_t^\circ = P'^\circ \cap \{ y : \langle y, v_t \rangle \le 1 \}$, và đỉnh của $P'^\circ$ ứng với cạnh $[a, b]$ bị cắt bỏ. Phần bị cắt bỏ là tam giác giới hạn bởi các đường thẳng $\langle y, a \rangle = 1$, $\langle y, b \rangle = 1$ và $\langle y, v_t \rangle = 1$. Mỗi đỉnh của nó là nghiệm của hai trong ba phương trình này, và quy tắc Cramer cho diện tích của nó là $D^2/(2 |\det(a, b) \det(b, v_t) \det(v_t, a)|)$, trong đó $D = \det(a, b) + \det(b, v_t) + \det(v_t, a)$ bằng $\pm 2\Delta$. Đây là @eq:plbd-vertex. Hàm $1/(l_1 l_2) = \exp(-\log l_1 - \log l_2)$ lồi khi $l_1$, $l_2$ là các hàm tuyến tính dương, nên $\operatorname{vol}(P_t^\circ)$ lõm trên $J$.

Cho $\det(a, b) = 0$. Khi đó $0$ nằm trên đoạn thẳng mở $(a, b)$, vì $0 \in \operatorname{int} P$. Đặt $z_s = -s w$, trong đó $w$ là pháp tuyến đơn vị của $[a, b]$ hướng về phía $v$, và $s > 0$ nhỏ. Khi đó $\det(a - z_s, b - z_s) > 0$, và trường hợp thứ nhất cho biết $t \mapsto \Phi_{P_t}(z_s)$ lõm trên $J$. Khi $s \to 0$, các hàm này dần tới $\operatorname{vol}(P_t^\circ)$ do tính liên tục của $\Phi_{P_t}$ (@thm:plbd-santalo-point), và một giới hạn của các hàm lõm là hàm lõm.

Tại các đầu mút của $J$, $P_t$ dần tới $P_{t_\pm}$, và $\operatorname{vol}(P_t^\circ) = \frac12 \int h_{P_t}^{-2} \, d\gamma$ liên tục trên $[t_-, t_+]$ theo @prop:plbd-radial và @thm:mct-dominated. Vậy nó cũng lõm trên đoạn này.
:::

## Mặt phẳng

::: theorem thm:plbd-plane (Các giả thuyết của Mahler trong mặt phẳng) {lean="none: Mathlib không có tích thể tích"}
Cho $K \subseteq \mathbb{R}^2$ là một vật thể lồi có điểm trong. Khi đó $\mathcal{P}(K) \ge 27/4$. Nếu $K = -K$, thì $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge 8$.
:::

Đây là kế hoạch của chứng minh.

- Với một đa giác có ít nhất $4$ đỉnh, ta cố định điểm Santaló $z$ của nó và di chuyển một đỉnh như trong @lem:plbd-vertex, đến đầu mút mà ở đó diện tích của đa giác cực không lớn hơn.
- Điều này không làm tăng $\mathcal{P}$ và bỏ đi một đỉnh. Ta lặp lại cho đến khi còn lại một tam giác.
- Với một đa giác đối xứng, ta di chuyển $v$ và $-v$ cùng nhau, cho đến khi còn lại một hình bình hành.
- Một vật thể là giới hạn của các đa giác chứa nó, và khi qua giới hạn chỉ cần một bất đẳng thức.

::: proof
Cho $P$ là một đa giác có $m \ge 4$ đỉnh, và tịnh tiến nó để $s(P) = 0$. Cho $v$ và $w$ là hai đỉnh không kề nhau. Các đỉnh kề với $w$ khác $v$, nên tam giác tại $w$ nằm trong nửa mặt phẳng đóng ở phía bên kia của đường thẳng qua hai đỉnh $a$, $b$ kề với $v$. Vậy các tam giác mở tại $v$ và tại $w$ không giao nhau, và một trong hai tam giác, chẳng hạn tam giác tại $v$, không chứa $0$. Theo @lem:plbd-vertex, tại một đầu mút $t_\pm$ của $J$ ta có $\operatorname{vol}(P_t^\circ) \le \operatorname{vol}(P^\circ)$. Đa giác $Q = P_{t_\pm}$ có $m - 1$ đỉnh, có cùng diện tích, và $0 \in \operatorname{int} Q$. Vậy
$$ \mathcal{P}(Q) = \operatorname{vol}(Q) M(Q) \le \operatorname{vol}(Q) \operatorname{vol}(Q^\circ) \le \operatorname{vol}(P) \operatorname{vol}(P^\circ) = \mathcal{P}(P) . $$
Sau $m - 3$ bước, còn lại một tam giác $T$. Nó là ảnh afin của tam giác đều $P_3$ trong @eq:plbd-polygons. Phép quay góc $2\pi/3$ giữ nguyên $P_3$, nên nó giữ cố định $s(P_3)$ theo phần 5 của @thm:plbd-santalo-point, và $s(P_3) = 0$. Cũng theo phần 5 đó, $\mathcal{P}$ không thay đổi qua các ánh xạ afin khả nghịch. Vậy $\mathcal{P}(P) \ge \mathcal{P}(T) = \mathcal{P}(P_3) = 27/4$ theo @eq:plbd-polygons.

Cho $P = -P$ có $m \ge 6$ đỉnh. Khi đó $0 = s(P)$, và $a$, $v$, $b$, $-a$, $-v$, $-b$ đôi một khác nhau. Gọi $R$ là đa giác $P$ bỏ đi $v$ và $-v$. Nó đối xứng và có điểm trong, nên $0 \in \operatorname{int} R$, và $[a, b]$ là một cạnh của $R$, nên $\det(a, b) > 0$. Di chuyển $v$ đến $v_t$ và $-v$ đến $-v_t$. Chứng minh của @lem:plbd-vertex cho thấy $\operatorname{vol}(P_t^\circ)$ bằng $\operatorname{vol}(R^\circ)$ trừ đi hai bản sao của tam giác trong @eq:plbd-vertex, nên nó là hàm lõm. Tại một đầu mút của $J$, ta được một đa giác đối xứng có $m - 2$ đỉnh và có tích không lớn hơn. Cuối cùng còn lại một hình bình hành, là ảnh của một hình vuông qua một ánh xạ tuyến tính, với tích $4 \cdot 2 = 8$.

Cho $K$ là một vật thể, và tịnh tiến nó để $s(K) = 0$. Cho $\varepsilon > 0$. Theo phần 2 của @thm:cbod-polytopes, có một đa giác $P$ thỏa mãn $P \subseteq K \subseteq (1 + \varepsilon) P$. Nếu $K = -K$, ta thay $P$ bằng $\operatorname{conv}(P \cup -P)$, và đa giác này cũng có các tính chất đó. Đặt $Q = (1 + \varepsilon) P$. Khi đó $Q^\circ \subseteq K^\circ$ theo @prop:plbd-polar-rules, và
$$ \mathcal{P}(Q) \le \operatorname{vol}(Q) \operatorname{vol}(Q^\circ) \le (1 + \varepsilon)^2 \operatorname{vol}(K) \operatorname{vol}(K^\circ) = (1 + \varepsilon)^2 \mathcal{P}(K) . $$
Vì $\mathcal{P}(Q) \ge 27/4$, và $\ge 8$ trong trường hợp đối xứng, các khẳng định suy ra khi $\varepsilon \to 0$.
:::

## Zonoid

Một vật thể lồi là một **zonoid** nếu nó là giới hạn trong $\mathcal{K}^n$ của một dãy các zonotope (@def:pltp-zonotope). Mỗi zonoid $Z$ đều đối xứng tâm: nếu $Z_j = 2c_j - Z_j$ dần tới $Z$, thì $h_{Z_j}(u) - h_{-Z_j}(u) = 2 \langle c_j, u \rangle$ dần tới $h_Z(u) - h_{-Z}(u)$, nên $c_j \to c$ và $Z = 2c - Z$. Chứng minh của Gordon, Meyer và Reisner [@gordonmeyerreisner1988] cần một ước lượng cho một mômen.

::: lemma lem:plbd-moment (Một ước lượng mômen) {lean="none: Mathlib không có bất đẳng thức như vậy"}
Cho $n \ge 2$ và $a > 0$. Cho $f : [0, \infty) \to [0, \infty)$ bằng $0$ trên $(a, \infty)$, với $f(0) > 0$ và với $f^{1/(n-1)}$ lõm và liên tục trên $[0, a]$. Khi đó
$$ \int_0^\infty t f(t) \, dt \le \frac{n}{n + 1} \cdot \frac{\big( \int_0^\infty f(t) \, dt \big)^2}{f(0)} . $$
:::

Với $n = 2$ và $f = 1$ trên $[0, 1]$, vế trái bằng $\frac12$ và vế phải bằng $\frac23$.

::: proof
Đặt $c = f(0)/(n \int f)$ và $g(t) = f(0) (1 - ct)^{n-1}$ với $0 \le t \le 1/c$, và $g = 0$ ngoài đoạn này. Khi đó $\int g = f(0)/(cn) = \int f$. Đặt $\varphi = f^{1/(n-1)}$ và $\psi(t) = f(0)^{1/(n-1)} (1 - ct)$. Hàm $\varphi - \psi$ lõm trên $[0, a]$ và bằng $0$ tại $0$. Nếu nó âm tại $t_0$, thì nó âm trên $(t_0, a]$, vì $(\varphi - \psi)(t_0) \ge (t_0/t)(\varphi - \psi)(t)$. Vậy có một $t^*$ sao cho $f \ge g$ trên $[0, t^*]$ và $f \le g$ trên $(t^*, \infty)$. Khi đó $(t - t^*)(f - g) \le 0$ ở mọi nơi, và
$$ \int_0^\infty t f \le \int_0^\infty t g + t^* \Big( \int f - \int g \Big) = \frac{f(0)}{c^2} \int_0^1 s (1 - s)^{n-1} \, ds = \frac{f(0)}{c^2 \, n(n + 1)} = \frac{n}{n + 1} \cdot \frac{(\int f)^2}{f(0)} . $$
:::

::: theorem thm:plbd-zonoids (Cận Mahler cho các zonoid) {lean="none: Mathlib không có zonoid"}
Cho $Z \subseteq \mathbb{R}^n$ là một zonoid có tâm $0$ và có điểm trong. Khi đó $\operatorname{vol}(Z) \operatorname{vol}(Z^\circ) \ge 4^n/n!$.
:::

Đây là kế hoạch của chứng minh.

- Với một zonotope $Z = \sum [-a_i, a_i]$, tích phân của $h_Z = \sum |\langle a_i, \cdot \rangle|$ trên $Z^\circ$ là một bội cố định của $\operatorname{vol}(Z^\circ)$.
- @lem:plbd-moment chặn mỗi số hạng theo thể tích của thiết diện $Z^\circ \cap a_i^\perp$, là vật thể cực của một hình chiếu của $Z$.
- Quy nạp theo $n$ và công thức thể tích của một zonotope kết thúc chứng minh.
- Qua giới hạn ta được khẳng định cho các zonoid.

::: proof
Cho $Z = [-a_1, a_1] + \dots + [-a_k, a_k]$ là một zonotope có điểm trong với mọi $a_i \ne 0$. Ta dùng quy nạp theo $n$. Với $n = 1$, tích bằng $4$. Cho $n \ge 2$, $u_i = a_i/|a_i|$ và $L = Z^\circ$. Theo phần 1 của @prop:plbd-radial, $h_Z = \| \cdot \|_L$. Tọa độ cực, dùng như trong chứng minh của @prop:plbd-hanner, cho $\int_L \| y \|_L \, dy = n \operatorname{vol}(L) \int_0^1 s^n \, ds$, nên theo @prop:pltp-zonotope,
$$ \frac{n}{n + 1} \operatorname{vol}(L) = \int_L h_Z(y) \, dy = \sum_{i=1}^k |a_i| \int_L |\langle u_i, y \rangle| \, dy . $$
Cố định $i$, và gọi $f(t)$ là thể tích $(n - 1)$ chiều của $\{ y \in L : \langle y, u_i \rangle = t \}$. Vì $L = -L$, $\int_L |\langle u_i, y \rangle| \, dy = 2 \int_0^\infty t f(t) \, dt$ và $\int_0^\infty f = \frac12 \operatorname{vol}(L)$. Theo @thm:brmk-sections, $f$ thỏa mãn các điều kiện của @lem:plbd-moment, và $f(0) = \operatorname{vol}_{n-1}(L \cap u_i^\perp)$. Theo phần 1 của @prop:plbd-sections, $L \cap u_i^\perp$ là vật thể cực trong $u_i^\perp$ của $Z | u_i^\perp$, một zonotope trong $u_i^\perp$ có điểm trong. Theo @lem:plbd-moment và giả thiết quy nạp,
$$ \int_L |\langle u_i, y \rangle| \, dy \le \frac{n}{2(n + 1)} \cdot \frac{\operatorname{vol}(L)^2}{\operatorname{vol}_{n-1}(L \cap u_i^\perp)} \le \frac{n}{2(n + 1)} \operatorname{vol}(L)^2 \, \frac{(n - 1)!}{4^{n-1}} \operatorname{vol}_{n-1}(Z | u_i^\perp) . $$
Tiếp theo, $Z$ là một ảnh tịnh tiến của $\sum [0, 2a_i]$. Với $n$ chỉ số trong đó có $i$, $|\det(2a_i, 2a_{j_2}, \dots)|$ bằng $2|a_i|$ nhân với định thức $(n - 1)$ chiều của các hình chiếu của các vectơ còn lại lên $u_i^\perp$. Vậy @thm:mixv-zonotope trong $\mathbb{R}^n$ và trong mỗi $u_i^\perp$ cho $\sum_i 2|a_i| \operatorname{vol}_{n-1}(Z | u_i^\perp) = n \operatorname{vol}(Z)$, vì mỗi tập $n$ chỉ số được đếm $n$ lần. Lấy tổng theo $i$,
$$ \frac{n}{n + 1} \operatorname{vol}(L) \le \frac{n}{2(n + 1)} \operatorname{vol}(L)^2 \frac{(n - 1)!}{4^{n-1}} \cdot \frac{n}{2} \operatorname{vol}(Z) , \qquad \text{nên} \qquad \operatorname{vol}(Z) \operatorname{vol}(L) \ge \frac{4^n}{n!} . $$

Cho $Z$ là một zonoid có tâm $0$ và $rB \subseteq Z$, và cho các zonotope $Z_j$ dần tới $Z$. Như ở trên, các tâm của chúng dần tới $0$, nên ta có thể lấy $Z_j = -Z_j$. Đặt $\delta_j = d_H(Z_j, Z)$. Khi đó, theo @eq:cbod-metric, $h_{Z_j} \ge h_Z - \delta_j \ge (1 - \delta_j/r) h_Z$ trên các vectơ đơn vị, nên $Z_j \supseteq (1 - \delta_j/r) Z$ và $Z_j^\circ \subseteq (1 - \delta_j/r)^{-1} Z^\circ$. Theo @prop:cbod-volume,
$$ \frac{4^n}{n!} \le \operatorname{vol}(Z_j) \operatorname{vol}(Z_j^\circ) \le \operatorname{vol}(Z_j) (1 - \delta_j/r)^{-n} \operatorname{vol}(Z^\circ) \to \operatorname{vol}(Z) \operatorname{vol}(Z^\circ) . $$
:::

Với hình lục giác $Z = [-a_1, a_1] + [-a_2, a_2] + [-a_3, a_3]$ có $a_1 = (\frac12, 0)$, $a_2 = (0, \frac12)$ và $a_3 = (\frac12, \frac12)$, công thức thể tích trong chứng minh cho $\operatorname{vol}(Z) = \frac12 \cdot 2 + \frac12 \cdot 2 + \frac{\sqrt2}{2} \cdot \sqrt2 = 3$. Đa giác cực của nó cũng có diện tích $3$, và tích $9$ nằm giữa $8$ và $\pi^2$. Giới hạn giữ được bất đẳng thức, nhưng không giữ được các trường hợp dấu bằng xảy ra.

::: check chk:plbd-cases

1. Tính cả hai vế của @eq:plbd-vertex tại $t = 0$ cho lục giác đều có các đỉnh $(\cos(k\pi/3), \sin(k\pi/3))$ và $v = (1, 0)$.
2. Vì sao trong @lem:plbd-vertex tam giác mở $a v b$ không được chứa $0$?
3. Với những hàm $f$ nào thì @lem:plbd-moment là một đẳng thức?
:::
