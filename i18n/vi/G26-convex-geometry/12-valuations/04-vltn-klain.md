---
title: "Bước của Klain"
source: content/G26-convex-geometry/12-valuations/04-vltn-klain.md
source_hash: "2578c348"
translator: agent
reviewed_by: ""
---

Mục này chứng minh công cụ chính cho @sec:vltn-volume. Một hàm định giá đơn bằng $0$ trên hình lập phương đơn vị thì bằng $0$ trên mỗi vật thể đối xứng tâm. Chứng minh chỉ dùng các phép tịnh tiến. Chứng minh đi từ các hình lập phương đến các hình hộp, rồi đến các tổng với đoạn thẳng, đến các zonoid, và cuối cùng đến các vật thể trơn, là các hiệu của các zonoid.

::: theorem thm:vltn-klain (Bước của Klain) {lean="none: Mathlib không có hàm định giá trên các vật thể lồi"}
Cho $\mu$ là một hàm định giá liên tục, đơn và bất biến qua phép tịnh tiến trên $\mathcal{K}^n$ với $\mu([0,1]^n) = 0$. Khi đó $\mu(K) = 0$ với mỗi $K \in \mathcal{K}^n$ đối xứng tâm.
:::

::: proof
Ta quy nạp theo $n$. Với $n = 1$, đặt $f(a) = \mu([0, a])$ với $a \ge 0$. Vì $[0, a + b] = [0, a] \cup [a, a + b]$ và một điểm có giá trị $0$, ta có $f(a + b) = f(a) + f(b)$. Vì $f$ liên tục, $f(a) = a f(1) = 0$. Mỗi vật thể trong $\mathbb{R}$ là một đoạn thẳng, nên $\mu = 0$. Cho $n \ge 2$, và giả thiết rằng định lý đúng trong số chiều $n - 1$.

Bước 1: các hình hộp. Với $v_1, \dots, v_n \in \mathbb{R}^n$, đặt $\varphi(v_1, \dots, v_n) = \mu([0, v_1] + \dots + [0, v_n])$. Giá trị này bằng $0$ nếu các $v_i$ phụ thuộc tuyến tính, và nó không đổi khi ta hoán vị các $v_i$. Với $s, t \ge 0$, hình hộp với $(s + t)v_1$ là hợp của hình hộp với $sv_1$ và một ảnh tịnh tiến của hình hộp với $tv_1$, và hai hình hộp này gặp nhau theo một mặt tối đa. Vì vậy $t \mapsto \varphi(tv_1, v_2, \dots)$ cộng tính và liên tục trên $[0, \infty)$, do đó bằng $t\varphi(v_1, v_2, \dots)$. Vì $[0, -v_1] = [0, v_1] - v_1$, ta được $\varphi(tv_1, \dots) = |t| \varphi(v_1, \dots)$ với mọi $t$.

Tiếp theo, cho $0 \le r \le 1$, đặt $Q = \sum_{i \ge 3} [0, v_i]$, và cho các $v_i$ độc lập tuyến tính. Tam giác $C = \operatorname{conv}\{0, v_1, v_1 + rv_2\}$ và tứ giác $A = \operatorname{conv}\{0, v_1 + rv_2, v_1 + v_2, v_2\}$ ghép thành hình bình hành có các cạnh $v_1, v_2$. Các vật thể $A$ và $B = C + v_2$ ghép thành hình bình hành có các cạnh $v_1 + rv_2, v_2$. Một siêu phẳng đi qua $0$, $v_1 + rv_2$ và $Q$ tách $A + Q$ khỏi $C + Q$, và cũng tách $A + Q$ khỏi $B + Q$ theo cùng cách đó. Theo @prop:vltn-simple-additive,
$$ \varphi(v_1 + rv_2, v_2, \dots) = \mu(A + Q) + \mu(C + Q + v_2) = \varphi(v_1, v_2, \dots) . $$
Dùng lặp lại, ta mở rộng đẳng thức này cho mọi $r$ thực. Bằng phép khử Gauss, các phép trượt này biến mỗi ma trận khả nghịch thành một ma trận chéo có cùng định thức; nếu một phần tử trụ bằng không, trước hết ta làm cho nó khác không bằng cách cộng thêm một cột khác. Vậy $\varphi(v_1, \dots, v_n) = |\det(v_1, \dots, v_n)| \, \mu([0,1]^n) = 0$.

Bước 2: các hình trụ. Cho $v \ne 0$, $H = v^\perp$, và $\psi_v(C) = \mu(C + [0, v])$ với các vật thể lồi $C \subseteq H$. Mỗi điểm của $\mathbb{R}^n$ viết được duy nhất dưới dạng $x + sv$ với $x \in H$ và $s \in \mathbb{R}$. Vì vậy $(C \cup C') + [0, v]$ và $(C \cap C') + [0, v]$ là hợp và giao của $C + [0, v]$ và $C' + [0, v]$, và $\psi_v$ là một hàm định giá trên các vật thể nằm trong $H$. Theo @prop:cbod-operations, hàm này liên tục; nó cũng bất biến qua phép tịnh tiến và là hàm định giá đơn. Một hình lập phương đơn vị của $H$ cộng với $[0, v]$ là một hình hộp, nên Bước 1 cho $\psi_v = 0$ trên các hình lập phương như vậy. Áp dụng giả thiết quy nạp sau một phép đẳng cự từ $H$ lên $\mathbb{R}^{n-1}$, ta được $\psi_v(C) = 0$ với mỗi $C \subseteq H$ đối xứng tâm.

Bước 3: một tổng với một đoạn thẳng. Cho $P$ là một đa diện lồi có điểm trong, cho $v \ne 0$, và gọi $\pi$ là phép chiếu vuông góc lên $H = v^\perp$. Ta chứng minh
$$ \mu(P + [0, v]) = \mu(P) + \psi_v(\pi(P)) . $$ {#eq:vltn-segment}
Ta gọi một mặt tối đa $F$ của $P$ là mặt tối đa phía trên nếu pháp tuyến ngoài $u_F$ của nó thỏa mãn $\langle u_F, v \rangle > 0$. Lấy $z \in (P + [0, v]) \setminus P$, và gọi $s^*$ là số $s \in [0, 1]$ nhỏ nhất sao cho $y = z - sv \in P$. Khi đó $y \in \partial P$ và $y + \varepsilon v \notin P$ với $\varepsilon > 0$ nhỏ. Vì vậy, theo @thm:pltp-facets, có một mặt tối đa phía trên $F$ chứa $y$, và $z \in F + [0, v]$. Do đó $P + [0, v]$ là hợp của $P$ và các lăng trụ $F + [0, v]$ trên các mặt tối đa phía trên. Trên mỗi đường thẳng $x + \mathbb{R}v$ gặp $P$, điểm cao nhất của $P$ là duy nhất. Một điểm của $\operatorname{relint} F + (0, 1)v$ nằm ngoài $P$, và điểm cao nhất bên dưới nó nằm trong $\operatorname{relint} F$. Theo @prop:pltp-faces, không có hai vật thể nào trong số này có chung một điểm trong. Vì cùng lý do đó, các tập $\pi(F)$ trên các mặt tối đa phía trên phủ $\pi(P)$, và không có hai tập nào trong số chúng có chung một điểm trong tương đối trong $H$. Theo @prop:vltn-simple-additive, $\mu(P + [0, v]) = \mu(P) + \sum_F \mu(F + [0, v])$.

Bây giờ ta lại cắt mỗi lăng trụ, như trong @fig:vltn-segment. Đặt $e = v/|v|$ và $\tau(x) = \langle x, e \rangle$. Cắt $F$ bởi các siêu phẳng $\tau = \text{hằng số}$ thành các mảnh $F'$ sao cho trên mỗi mảnh, $\tau$ thay đổi không quá $|v|$, và gọi $m$ là giá trị nhỏ nhất của $\tau$ trên $F'$. Cắt $F' + [0, v]$ bởi siêu phẳng $\tau = m + |v|$, và dời phần trên đi $-v$. Phía trên một điểm $\pi(x)$, $x \in F'$, lăng trụ có đoạn các độ cao $[\tau(x), \tau(x) + |v|]$. Phần dưới giữ đoạn $[\tau(x), m + |v|]$, và phần được dời có đoạn $[m, \tau(x)]$. Vậy hai phần ghép thành lăng trụ đứng $\pi(F') + me + [0, v]$ và chỉ gặp nhau trên $F'$. Theo @prop:vltn-simple-additive và tính bất biến qua phép tịnh tiến, $\mu(F' + [0, v]) = \psi_v(\pi(F'))$. Vì $\pi$ là đơn ánh trên $F$, các lăng trụ trên các mảnh khác nhau không có điểm trong chung nào. Các tập $\pi(F')$ phủ $\pi(P)$ và không có điểm trong tương đối chung, nên @prop:vltn-simple-additive trong $H$ cho @eq:vltn-segment.

Nếu $P$ đối xứng tâm, thì $\pi(P)$ cũng vậy, và Bước 2 cho $\mu(P + [0, v]) = \mu(P)$. Chỉ có tổng trên các lăng trụ bằng không, chứ không phải từng lăng trụ; ví dụ sau chứng minh này cho thấy điều đó.

Bước 4: các zonoid. Cho $K$ đối xứng tâm với tâm $c$, và $\varepsilon > 0$. Theo @thm:cbod-polytopes, có một đa diện lồi $Q$ với $d_H(K, Q) \le \varepsilon$. Khi đó $P = \frac{1}{2}(Q - Q) + c + \varepsilon[-1, 1]^n$ là một đa diện lồi đối xứng tâm có điểm trong (@cor:pltp-operations), và $d_H(K, P) \le (1 + \sqrt{n})\varepsilon$. Theo Bước 3 và @prop:cbod-operations, $\mu(K + [0, v]) = \mu(K)$ với mọi $K$ đối xứng tâm. Vì $K + [0, v]$ lại đối xứng tâm, quy nạp theo số đoạn thẳng cho $\mu(K + Z) = \mu(K)$ với mỗi zonotope $Z$ (@def:pltp-zonotope). Zonoid là một vật thể lồi bằng giới hạn của một dãy các zonotope theo mêtric Hausdorff, như @sec:mnkp-cosine nhắc lại. Vì vậy, theo tính liên tục, $\mu(K + Z) = \mu(K)$ với mỗi zonoid $Z$. Với $K = \{0\}$, ta được $\mu(Z) = 0$, vì $\mu$ là hàm định giá đơn.

Bước 5: các vật thể trơn. Cho $K$ đối xứng tâm, và sau một phép tịnh tiến, cho $K = -K$. Theo @thm:cbod-smooth-approximation, có một vật thể $L$ thuộc lớp $C^\infty_+$ gần $K$. Theo @prop:cbod-metric, vật thể $\frac{1}{2}(L - L)$ đối xứng, thuộc lớp $C^\infty_+$, và gần $K$ ít nhất bằng $L$. Theo tính liên tục, chỉ cần chứng minh $\mu(K) = 0$ khi $K = -K$ thuộc lớp $C^\infty_+$. Theo tính compact, có $c > 0$ sao cho $\langle D^2 h_K(u) w, w \rangle \ge 2c|w|^2$ với $u$ đơn vị và $w \perp u$.

Lấy một hàm trơn $\chi$ chỉ phụ thuộc vào $|x|$, với $\chi = 1$ trên $\{\frac{1}{2} \le |x| \le 2\}$ và $\chi = 0$ gần $0$ và bên ngoài $\{|x| < 3\}$. Khi đó $g = \chi h_K$ là hàm trơn và chẵn. Đặt $L_m(z) = c_m (1 - |z|^2/36)^m$ với $|z| \le 6$ và $L_m(z) = 0$ trong trường hợp còn lại, với $c_m$ chọn sao cho $\int L_m = 1$. Với $|x| \le 3$ và $|y| \le 3$, ta có $|x - y| \le 6$. Vì vậy trên $\{|x| \le 3\}$, tích chập $g * L_m$ bằng đa thức chẵn $p_m(x) = c_m \int g(y)(1 - |x - y|^2/36)^m \, dy$. Lấy đạo hàm dưới dấu tích phân và tích phân từng phần, ta được $D^\alpha p_m = (D^\alpha g) * L_m$ trên tập đó. Với $0 < \delta < 6$,
$$ \int_{|z| > \delta} L_m \le \frac{\int_{\delta < |z| \le 6} (1 - \delta^2/36)^m \, dz}{\int_{|z| \le \delta/2} (1 - \delta^2/144)^m \, dz} \le \Big(\frac{12}{\delta}\Big)^n \Big(\frac{1 - \delta^2/36}{1 - \delta^2/144}\Big)^m \to 0 . $$
Vì mỗi $D^\alpha g$ liên tục đều, $D^\alpha p_m \to D^\alpha g$ đều trên $\{|x| \le 3\}$ với $|\alpha| \le 2$.

Đặt $F_m(x) = |x| \, p_m(x/|x|)$. Theo quy tắc đạo hàm của hàm hợp, $F_m \to h_K$ cùng với các đạo hàm cấp không quá $2$, đều trên mặt cầu. Vì vậy với $m$ lớn, $\langle D^2 F_m(u) w, w \rangle \ge c|w|^2$ với $w \perp u$. Vì $D^2 F_m(u) u = 0$, ma trận $D^2 F_m(u)$ nửa xác định dương, và chứng minh của @prop:cbod-differences cho thấy $F_m$ là hàm dưới tuyến tính. Vậy $F_m = h_{K_m}$ với một vật thể $K_m = -K_m$, và theo @prop:cbod-metric, $K_m \to K$.

Theo @prop:mnkp-even-polynomials, có một hàm chẵn liên tục $f$ trên $S^{n-1}$ sao cho $p_m(u) = \int f(v) |\langle u, v \rangle| \, d\sigma(v)$ trên mặt cầu. Tách $f = f^+ - f^-$ thành phần dương và phần âm. Theo @thm:mnkp-zonoid, các biến đổi cosin của các độ đo chẵn $f^\pm \sigma$ là các hàm tựa của các zonoid $Z_\pm$. Hai vế của $h_{K_m} + h_{Z_-} = h_{Z_+}$ là các hàm thuần nhất dương và bằng nhau trên mặt cầu, nên $K_m + Z_- = Z_+$. Bước 4 cho $\mu(K_m) = \mu(K_m + Z_-) = \mu(Z_+) = 0$. Vì $\mu$ liên tục, $\mu(K) = 0$.
:::

::: figure fig:vltn-segment {fig=g26-vltn-segment width=0.9}
Một đa giác $P$ cộng với một đoạn thẳng $[0, v]$. (a) $P$ và các lăng trụ trên các cạnh phía trên. (b) Một lăng trụ, được cắt ở độ cao $m + |v|$; phần trên của nó dời xuống một đoạn $v$, và hai phần ghép thành một lăng trụ đứng trên bóng $\pi(F)$.
:::

Định lý cần tính đối xứng tâm, và Bước 3 cần cả tổng. Với $n = 3$, đặt $\mu(K) = \int u_1^3 \, dS_K(u)$. Theo [@ludwig2023, Theorem 4.6], mà ta không chứng minh, $\mu$ là một hàm định giá liên tục, đơn và bất biến qua phép tịnh tiến, vì $u \mapsto u_1^3$ là hàm lẻ. Tích phân của các hàm lẻ theo độ đo chẵn $S_K$ của một vật thể đối xứng bằng $0$, nên $\mu([0,1]^3) = 0$. Gọi $C$ là một tam giác trong mặt phẳng $x_3 = 0$ có các cạnh dài $1$ và có các pháp tuyến ngoài ở các góc $0$, $2\pi/3$ và $4\pi/3$. Lăng trụ $C + [0, e_3]$ có ba mặt bên diện tích $1$, nên $\mu(C + [0, e_3]) = 1 - \frac{1}{8} - \frac{1}{8} = \frac{3}{4}$. Vậy $\psi_{e_3}(C) = 3/4$. Trong Bước 3, số hạng của một mặt tối đa $F$ riêng lẻ là $\psi_v(\pi(F))$, và nó không nhất thiết bằng không khi $\pi(F)$ không đối xứng.

::: check chk:vltn-klain

1. Cho $v_1 = (2, 0)$ và $v_2 = (1, 3)$. Bước 1 cho giá trị nào của $\varphi(v_1, v_2)$ theo $\mu([0,1]^2)$?
2. Cho $P = [0,1]^2$ và $v = (1, 1)$. Những cạnh nào của $P$ là cạnh phía trên, và $\pi(P)$ là gì?
3. Vì sao Bước 4 cần $K$ đối xứng tâm?
:::
