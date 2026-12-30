---
title: Điều khiển bị chặn
source: content/C24-control-theory/02-controllability/07-ctrb-bounded.md
source_hash: "968f9037"
translator: agent
reviewed_by: ""
---

Xét $x' = x + u$ với $|u| \le 1$. Nếu $x(t) \ge 1$, thì $x' \ge 1 - 1 = 0$, nên $x$ không bao giờ giảm xuống dưới $1$ nữa. Cặp này điều khiển được, nhưng các trạng thái $x$ với $|x| \ge 1$ không thể được đưa về $0$. Chương 1 đã xét trường hợp vô hướng này. Với mỗi cặp, mục này tìm xem khi nào các điều khiển bị chặn đưa được mọi trạng thái về trạng thái đứng yên.

## Các tập điểm xuất phát

Trong mục này $U = [-1, 1]^m$, nên một điều khiển chấp nhận được trên $[0, T]$ là một hàm đo được $u$ với $|u_i(t)| \le 1$ với hầu hết mọi $t$ và mọi $i$. Với $T > 0$, cho $\mathcal{N}_T$ là tập các trạng thái $x^0$ mà một điều khiển chấp nhận được đưa về $0$ trong thời gian $T$, và cho $\mathcal{N} = \bigcup_{T > 0} \mathcal{N}_T$. Hệ có **tính điều khiển được về không** với các điều khiển này nếu $\mathcal{N} = \mathbb{R}^n$. Theo @eq:ctrb-solution, $x(T) = 0$ có nghĩa là $x^0 = -\int_0^T e^{-As} B u(s) \, ds$. Vì $u \mapsto -u$ biến tập các điều khiển chấp nhận được lên chính nó,
$$ \mathcal{N}_T = \Big\{ \int_0^T e^{-As} B u(s) \, ds : u \text{ chấp nhận được trên } [0, T] \Big\} . $$ {#eq:ctrb-null-set}

::: lemma lem:ctrb-null-sets (Các tính chất của các tập điểm xuất phát) {lean="none: chưa có kế hoạch gắn với Lean"}
1. Mỗi $\mathcal{N}_T$ là lồi và đối xứng qua $0$, và $\mathcal{N}_T \subseteq \mathcal{N}_{T'}$ với $T \le T'$. Vậy $\mathcal{N}$ là lồi.
2. Nếu $(A, B)$ điều khiển được, thì mỗi $\mathcal{N}_T$ chứa một hình cầu tâm $0$, và $\mathcal{N}$ là mở.
:::

::: proof
Phần 1. Các tổ hợp lồi và các hàm đối của những điều khiển chấp nhận được đều chấp nhận được, và @eq:ctrb-null-set tuyến tính theo $u$. Một điều khiển đưa $x^0$ về $0$ tại thời điểm $T$, rồi tiếp theo là $u = 0$, giữ trạng thái tại $0$ cho tới $T'$. Hợp của một họ tăng các [[convex-set|tập lồi]] là lồi.

Phần 2. Cặp $(-A, B)$ điều khiển được, vì các cột của $\mathcal{C}(-A, B)$ là các cột của $\mathcal{C}(A, B)$, sai khác một dấu. Vậy $G_T = \int_0^T e^{-As} B B^{\mathsf T} e^{-A^{\mathsf T} s} \, ds$ khả nghịch theo @thm:ctrb-kalman. Với $x \in \mathbb{R}^n$, điều khiển $u(s) = B^{\mathsf T} e^{-A^{\mathsf T} s} G_T^{-1} x$ cho $\int_0^T e^{-As} B u \, ds = x$, và $|u_i(s)| \le |u(s)| \le \lVert B \rVert e^{\lVert A \rVert T} \lVert G_T^{-1} \rVert \, |x|$. Số này nhiều nhất là $1$ khi $|x| \le \rho_T$ với một $\rho_T > 0$ nào đó, và khi đó $x \in \mathcal{N}_T$.

Cho $x^0 \in \mathcal{N}_T$ với điều khiển tương ứng $u$, và cho $y$ là một điểm xuất phát khác. Với cùng $u$, hiệu của hai nghiệm là nghiệm của $z' = Az$, nên nghiệm xuất phát từ $y$ kết thúc tại $e^{AT}(y - x^0)$. Nếu $|e^{AT}(y - x^0)| \le \rho_1$, thì một điều khiển thứ hai đưa điểm này về $0$ trong thời gian $1$. Vậy $y \in \mathcal{N}_{T + 1}$ với mọi $y$ gần $x^0$, và $\mathcal{N}$ là mở.
:::

## Các hàm khả tích trên một nửa đường thẳng

::: lemma lem:ctrb-integrable (Các tổng mũ khả tích) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $f(s) = \sum_{j=1}^J p_j(s) e^{\mu_j s}$ trên $[0, \infty)$, với các $\mu_j \in \mathbb{C}$ phân biệt, $\operatorname{Re} \mu_j \ge 0$, và các đa thức phức $p_j$. Nếu $\int_0^\infty |f(s)| \, ds < \infty$, thì mọi $p_j$ đều bằng $0$, nên $f = 0$.
:::

::: proof
Giả sử có một $p_j \ne 0$, và bỏ đi các số hạng với $p_j = 0$. Cho $\sigma \ge 0$ là giá trị lớn nhất của $\operatorname{Re} \mu_j$, và $d$ là bậc lớn nhất của $p_j$ trong các $j$ với $\operatorname{Re} \mu_j = \sigma$. Cho $I$ là tập các $j$ với $\operatorname{Re} \mu_j = \sigma$ và $\deg p_j = d$, viết $\mu_j = \sigma + i \omega_j$, và cho $c_j \ne 0$ là hệ số cao nhất của $p_j$. Khi đó
$$ f(s) = s^d e^{\sigma s} \big( q(s) + r(s) \big) , \qquad q(s) = \sum_{j \in I} c_j e^{i \omega_j s} , $$
trong đó $r(s) \to 0$ khi $s \to \infty$, vì mỗi số hạng khác chia cho $s^d e^{\sigma s}$ có một lũy thừa thấp hơn của $s$ hoặc một thừa số $e^{(\operatorname{Re} \mu_j - \sigma) s}$ với số mũ âm. Với $s \ge 1$ ta có $s^d e^{\sigma s} \ge 1$, nên $|f| \ge |q| - |r|$.

Các $\omega_j$ với $j \in I$ là phân biệt. Đặt $C = \sum_{j \in I} |c_j|^2 > 0$ và $Q = \sum_{j \in I} |c_j| \ge |q|$. Khai triển $|q|^2$ và lấy tích phân các số hạng với $j \ne k$:
$$ \int_a^{a + L} |q|^2 \, ds = LC + \sum_{j \ne k} c_j \bar c_k \frac{e^{i (\omega_j - \omega_k)(a + L)} - e^{i (\omega_j - \omega_k) a}}{i (\omega_j - \omega_k)} \ge LC - K , $$
với $K = \sum_{j \ne k} 2 |c_j| |c_k| / |\omega_j - \omega_k|$, với mọi $a$ và $L$. Cố định $L$ với $LC \ge 2K$. Khi đó $\int_a^{a+L} |q| \ge Q^{-1} \int_a^{a+L} |q|^2 \ge LC/(2Q)$. Chọn $a_0 \ge 1$ với $|r| \le C/(4Q)$ trên $[a_0, \infty)$. Với mọi $a \ge a_0$,
$$ \int_a^{a + L} |f| \, ds \ge \frac{LC}{2Q} - \frac{LC}{4Q} = \frac{LC}{4Q} . $$
Khi đó các khoảng $[a_0 + kL, a_0 + (k+1)L]$ với $k = 0, 1, 2, \dots$ cho $\int_0^\infty |f| = \infty$, mâu thuẫn.
:::

Theo @thm:jor-existence, $e^{-As} = P e^{-Js} P^{-1}$ với một ma trận Jordan $J$, và mỗi phần tử của $e^{-Js}$ bằng $0$ hoặc bằng $(-s)^k e^{-\lambda s} / k!$ với một trị riêng $\lambda$ của $A$ và một $k \ge 0$ nào đó. Vậy mỗi phần tử của $w^{\mathsf T} e^{-As} B$ có dạng như trong bổ đề với $\mu = -\lambda$. Cho phép các khối Jordan cỡ bất kỳ và các cặp trị riêng phức.

## Định lý

Kế hoạch chứng minh. Tập $\mathcal{N}$ là lồi và mở. Nếu nó không chứa một điểm nào đó, thì một siêu phẳng tách điểm đó khỏi $\mathcal{N}$, và điều khiển bang-bang theo hướng của vectơ pháp tuyến $w$ chỉ ra rằng $w^{\mathsf T} e^{-As} B$ khả tích trên $[0, \infty)$. Khi không có trị riêng nào trong nửa mặt phẳng phải, @lem:ctrb-integrable làm cho hàm này bằng $0$, và điều này mâu thuẫn với tính điều khiển được. Về chiều ngược lại, một vectơ riêng trái của một trị riêng không ổn định cho một tọa độ tăng lên.

::: theorem thm:ctrb-bounded (Tính điều khiển được về không với điều khiển bị chặn) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $U = [-1, 1]^m$. Mỗi trạng thái có thể được đưa về $0$ trong thời gian hữu hạn khi và chỉ khi $(A, B)$ điều khiển được và mỗi trị riêng $\lambda$ của $A$ có $\operatorname{Re} \lambda \le 0$.
:::

::: proof
Điều kiện đủ. Theo @lem:ctrb-null-sets, $\mathcal{N}$ là lồi, mở và khác rỗng. Giả sử $\hat x \notin \mathcal{N}$. Theo @prop:cvxs-disjoint-separation, áp dụng cho $\mathcal{N}$ và $\{\hat x\}$, có $w \ne 0$ với $w^{\mathsf T} x \le w^{\mathsf T} \hat x =: \beta$ với mọi $x \in \mathcal{N}$. Đặt $h(s) = w^{\mathsf T} e^{-As} B$, một hàng với các phần tử $h_i$, và cho $u_i(s)$ là dấu của $h_i(s)$, một hàm đo được. Theo @eq:ctrb-null-set, với mọi $T > 0$,
$$ \int_0^T \sum_i |h_i(s)| \, ds = w^{\mathsf T} \int_0^T e^{-As} B u(s) \, ds \le \beta . $$
Vậy mỗi $h_i$ khả tích trên $[0, \infty)$. Các số mũ $\mu = -\lambda$ có $\operatorname{Re} \mu \ge 0$, nên $h = 0$ theo @lem:ctrb-integrable. Các đạo hàm tại $s = 0$ cho $w^{\mathsf T} A^k B = 0$ với mọi $k$, nên $w$ trực giao với $\operatorname{im} \mathcal{C}(A, B) = \mathbb{R}^n$, và $w = 0$. Mâu thuẫn này chỉ ra rằng $\mathcal{N} = \mathbb{R}^n$.

Tính điều khiển được là điều kiện cần. Các điều khiển chấp nhận được với giá trị trong $U$ cũng chấp nhận được với $U = \mathbb{R}^m$. Sau @prop:ctrb-discrete, ta đã thấy rằng với $U = \mathbb{R}^m$, mỗi trạng thái có thể được đưa về $0$ chỉ khi $(A, B)$ điều khiển được.

Điều kiện về trị riêng là điều kiện cần. Cho $\lambda = \alpha + i \omega$ là một trị riêng với $\alpha > 0$, và cho $q \ne 0$ là một vectơ hàng phức với $qA = \lambda q$. Với một nghiệm $x$, đặt $z(t) = q x(t)$. Khi đó $z' = \lambda z + q B u$, nên
$$ z(t) = e^{\lambda t} \Big( z(0) + \int_0^t e^{-\lambda s} q B u(s) \, ds \Big) , \qquad \Big| \int_0^t e^{-\lambda s} q B u(s) \, ds \Big| \le \gamma \int_0^\infty e^{-\alpha s} \, ds = \frac{\gamma}{\alpha} , $$
với $\gamma = \sum_i |q b_i|$, trong đó $b_i$ là các cột của $B$. Do đó $|z(t)| \ge e^{\alpha t} (|z(0)| - \gamma / \alpha)$. Vì $q \ne 0$, có một $x^0$ thực với $q x^0 \ne 0$, và một bội của nó có $|q x^0| > \gamma / \alpha$. Từ điểm xuất phát này, $z(t) \ne 0$ với mọi $t \ge 0$, nên $x(t) \ne 0$.
:::

Thời gian phụ thuộc vào điểm xuất phát, và không có một thời gian chung nào dùng được cho mọi điểm xuất phát: mỗi $\mathcal{N}_T$ bị chặn, vì các điểm $x$ của nó có $|x| \le \sqrt m \int_0^T \lVert e^{-As} B \rVert \, ds$. Định lý này nói về việc đưa về $0$, không nói về việc tới được mọi trạng thái. Với $x' = -x + u$ và $|u| \le 1$, mọi trạng thái đều đi về $0$, nhưng từ $0$ nghiệm thỏa $|x(t)| \le \int_0^t e^{-(t-s)} \, ds < 1$. Vậy từ $0$ không tới được trạng thái nào với $|x| \ge 1$.

::: example ex:ctrb-oscillator (Bộ dao động với lực bị chặn)
Xét $x_1' = x_2$, $x_2' = -x_1 + u$ với $|u| \le 1$. Các trị riêng là $\pm i$ và cặp này điều khiển được, nên $\mathcal{N} = \mathbb{R}^2$. Ở đây $e^{-As} b = (-\sin s, \cos s)^{\mathsf T}$, và với một vectơ đơn vị $w$, có một $\varphi$ với $w^{\mathsf T} e^{-As} b = \cos(s + \varphi)$. Như trong chứng minh, giá trị lớn nhất của $w^{\mathsf T} x$ trên $\mathcal{N}_T$ là
$$ h_T(w) = \int_0^T |\cos(s + \varphi)| \, ds , $$
và điều khiển $u = \operatorname{sign} \cos(s + \varphi)$ đạt giá trị này. Trên một đoạn có độ dài $\pi$, tích phân của $|\cos|$ bằng $2$ với mọi $\varphi$, nên $h_{k\pi}(w) = 2k$ với mọi vectơ đơn vị $w$. Theo @thm:cvxs-separation, bao đóng của tập lồi $\mathcal{N}_{k\pi}$ là tập các $x$ với $w^{\mathsf T} x \le h_{k\pi}(w)$ với mọi vectơ đơn vị $w$, tức là hình tròn bán kính $2k$. Với $T = \pi/2$, giá trị này phụ thuộc vào $\varphi$: nó bằng $1$ với $\varphi = 0$ và bằng $2 - \sqrt 2 \approx 0.586$ với $\varphi = \pi/4$. Vậy $\mathcal{N}_{\pi/2}$ không tròn. @fig:ctrb-bounded cho thấy các tập lớn dần.
:::

::: figure fig:ctrb-bounded {fig=c24-ctrb-bounded width=0.55}
Bộ dao động $x'' + x = u$ với $|u| \le 1$: biên của các tập $\mathcal{N}_T$ gồm những điểm xuất phát tới trạng thái đứng yên tại thời điểm $T$, với $T = \pi/2$, $\pi$, $3\pi/2$ và $2\pi$. Bao đóng của các tập ứng với $\pi$ và $2\pi$ là các hình tròn bán kính $2$ và $4$.
:::

::: check chk:ctrb-bounded
1. Với $x' = x + u$ và $|u| \le 1$, tính $\mathcal{N}_T$ và $\mathcal{N}$ từ @eq:ctrb-null-set.
2. Mọi trạng thái của bộ tích phân kép có đi về $0$ được với $|u| \le 1$ không? Dùng @thm:ctrb-bounded.
3. Với $x' = \operatorname{diag}(1, -1) x + (1, 1)^{\mathsf T} u$ và $|u| \le 1$, hãy mô tả $\mathcal{N}$.
:::
