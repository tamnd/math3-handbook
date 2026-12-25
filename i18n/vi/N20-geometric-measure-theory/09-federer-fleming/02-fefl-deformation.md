---
title: "Định lý biến dạng"
source: content/N20-geometric-measure-theory/09-federer-fleming/02-fefl-deformation.md
source_hash: "1cc9e259"
translator: agent
reviewed_by: ""
---

Một lưới các hình lập phương có hữu hạn mặt trong một hình cầu. Ta chuyển một dòng lên các mặt $m$ chiều và kiểm soát chi phí của việc chuyển đó. Mục này có chứng minh dài nhất của chương. Khi đọc lần đầu, bạn có thể dùng @thm:fefl-deformation và đọc tiếp từ @sec:fefl-isoperimetric.

## Một ánh xạ tới khung

*Lưới* cạnh $\varepsilon$ gồm các hình lập phương $\varepsilon (z + [0, 1]^n)$ với $z \in \mathbb{Z}^n$ và các mặt của chúng. *Khung $m$ chiều* là hợp của các mặt $m$ chiều. Nó chứa các điểm có ít nhất $n - m$ tọa độ thuộc $\varepsilon \mathbb{Z}$. Mỗi mặt $m$ chiều $F$ song song với $m$ trục tọa độ, và $[\![F]\!]$ có định hướng của các trục này theo thứ tự tự nhiên của chúng.

Cho $\varepsilon = 1$ và $1 \le m \le n - 1$. Trong một hình vuông với $m = 1$, ta có thể chiếu từ tâm: mỗi điểm $x$ khác tâm chuyển động dọc theo tia từ tâm tới một cạnh. Trong trường hợp tổng quát, viết mỗi tọa độ là $x_i = k_i + \frac12 + u_i$ với $k_i \in \mathbb{Z}$ và $|u_i| \le \frac12$. Gọi $\lambda(x)$ là hai lần số nhỏ thứ $(m+1)$ trong các số $|u_1|, \dots, |u_n|$. Khi đó $0 \le \lambda \le 1$. Với $\lambda(x) > 0$, đặt
$$ \psi(x)_i = k_i + \tfrac12 + \max \Big( -\tfrac12, \, \min \Big( \tfrac12, \, \frac{u_i}{\lambda(x)} \Big) \Big) . $$ {#eq:fefl-retraction}
Như vậy ta kéo giãn hình lập phương từ tâm của nó theo nhân tử $\frac{1}{\lambda}$, và cắt mỗi tọa độ tại vách. Nếu $x_i \in \mathbb{Z}$ thì có hai cách chọn $k_i$, và cả hai đều cho $\psi(x)_i = x_i$.

::: lemma lem:fefl-retraction (Ánh xạ tới khung) {lean="none: Mathlib has no currents, and we use this map only for them"}

1. Với $\lambda(x) > 0$, điểm $\psi(x)$ nằm trong khung $m$ chiều và trong mỗi mặt chứa $x$, và $|\psi(x) - x| \le \frac12 \sqrt n$. Với $x$ thuộc khung $m$ chiều, $\psi(x) = x$.
2. Hàm $\lambda$ có hằng số Lipschitz $2$. Trên tập $\{\lambda \ge r\}$ với $0 < r \le 1$, ánh xạ $\psi$ có hằng số Lipschitz $\frac{2 \sqrt n}{r}$.
3. Ta có $\int_{[0, 1]^n} \lambda(x)^{-m} \, dx \le 1 + m \binom{n}{m+1}$.
:::

::: proof
1. Không quá $m$ trong các số $|u_i|$ nhỏ hơn $\frac12 \lambda(x)$. Mọi tọa độ khác của $\psi(x)$ đều ở một vách, nên chúng nguyên. Mỗi tọa độ ở lại trong $[k_i, k_i + 1]$, về phía của nó so với điểm giữa, nên nó dời đi không quá $\frac12$. Nếu $x$ nằm trong khung $m$ chiều thì ít nhất $n - m$ trong các số $|u_i|$ bằng $\frac12$. Do đó $\lambda(x) = 1$, và không có gì dời đi.

2. Số $|u_i|$ là khoảng cách từ $x_i$ tới $\frac12 + \mathbb{Z}$, nên nó có hằng số Lipschitz $1$. Số nhỏ thứ $(m+1)$ trong $n$ số thay đổi không quá $\delta$ nếu mỗi số thay đổi không quá $\delta$. Điều này chứng minh khẳng định cho $\lambda$. Tọa độ $\psi(x)_i$ là một hàm của $x_i$ và của $\lambda(x)$ trên tập lồi $\mathbb{R} \times [r, 1]$. Hàm này liên tục và trơn từng khúc. Đạo hàm của nó theo $x_i$ không quá $\frac1r$. Đạo hàm của nó theo $\lambda$ không quá $\frac{|u_i|}{\lambda^2} \le \frac{1}{2r}$, vì đạo hàm đó bằng $0$ khi $|u_i| > \frac \lambda2$. Vậy $|\psi(x)_i - \psi(y)_i| \le \big( \frac1r + \frac{2}{2r} \big) |x - y|$.

3. Cho $0 < t \le 1$. Nếu $\lambda(x) < t$ thì $|u_i| < \frac t2$ với ít nhất $m + 1$ chỉ số $i$. Với mỗi cách chọn $m + 1$ chỉ số, tập này có độ đo $t^{m+1}$ trong hình lập phương đơn vị. Do đó $|\{ \lambda < t \}| \le \binom{n}{m+1} t^{m+1}$, và
$$ \int_{[0, 1]^n} \lambda^{-m} \, dx = \int_0^\infty \big| \{ \lambda^{-m} > s \} \big| \, ds \le 1 + \binom{n}{m+1} \int_1^\infty s^{-(m+1)/m} \, ds = 1 + m \binom{n}{m+1} . $$ {#eq:fefl-average}
:::

Các điểm có $\lambda = 0$ tạo thành khung đối ngẫu, có số chiều $n - m - 1$. Với $n = 2$ và $m = 1$, đây là tâm của các hình vuông. Ở gần chúng, $\psi$ kéo giãn không bị chặn (@fig:fefl-center). Một dòng cho trước có thể nằm gần các điểm như vậy. Nhưng phần 3 nói rằng lũy thừa bậc $m$ của độ kéo giãn khả tích. Vì vậy với phần lớn các vị trí của lưới, nó gây ít thiệt hại.

::: figure fig:fefl-center {fig=n20-fefl-center width=0.95}
Phép chiếu từ tâm của một hình vuông lên biên của nó. (a) Một đường cong ngắn đi xa tâm có ảnh ngắn. (b) Cùng đường cong đó ở gần tâm thì ảnh đi quanh một nửa biên.
:::

::: example ex:fefl-circle-grid (Một đường tròn trên lưới)
Cho $n = 2$ và $m = 1$, và lấy lưới cạnh $\varepsilon = \frac12$ có một đỉnh tại $0$. Gọi $T$ là đường tròn đơn vị tâm $0$, chạy ngược chiều kim đồng hồ. Hãy đi theo cung trong góc phần tư thứ nhất trên @fig:fefl-deformation. Trong hình vuông $[\frac12, 1] \times [0, \frac12]$, cung đi qua bên phải của tâm. Vì vậy ảnh của nó chạy lên theo cạnh phải tới $(1, \frac12)$ rồi chạy dọc theo cạnh trên. Trong hình vuông $[\frac12, 1]^2$, tâm $(\frac34, \frac34)$ cách $0$ một khoảng $1.06$, nên cung đi qua phía bên kia. Ảnh đi dọc theo cạnh dưới tới $(\frac12, \frac12)$ rồi đi lên theo cạnh trái. Một phần tư này của ảnh có các đỉnh $(1, 0), (1, \frac12), (\frac12, \frac12), (\frac12, 1), (0, 1)$.

Vậy $\psi_\# T = P$ là một tổng của $16$ cạnh với số bội $1$, và $\mathbf{M}(P) = 8$. Số này bằng $1.27$ lần $\mathbf{M}(T) = 2\pi$. Đa giác của $P$ có diện tích $3$. Ở đây $R$ là $[\![D]\!]$ trừ đi đa giác này. Khối lượng của nó là diện tích của hiệu đối xứng, $0.489$, và $S = 0$.
:::

::: figure fig:fefl-deformation {fig=n20-fefl-deformation width=0.95}
(a) Đường tròn đơn vị trên lưới cạnh $\frac12$. Các chấm là tâm của các hình vuông. (b) Ảnh $P$ trên các cạnh. Dòng $R$ nằm trong các miền giữa hai đường cong.
:::

## Định lý

::: theorem thm:fefl-deformation (Định lý biến dạng) {lean="none: Mathlib has no currents"}
Cho $1 \le m \le n - 1$. Tồn tại một hằng số $c = c(n, m)$ có tính chất sau. Cho $T$ là một dòng chuẩn tắc có số chiều $m$ trên $\mathbb{R}^n$ với giá compact, và cho $\varepsilon > 0$. Khi đó $T = P + \partial R + S$, trong đó $P = \sum_F p_F [\![F]\!]$ là một tổng hữu hạn trên các mặt $m$ chiều của lưới cạnh $\varepsilon$ với các số thực $p_F$. Ở đây $R$ và $S$ là các dòng chuẩn tắc có số chiều $m + 1$ và $m$, với
$$ \mathbf{M}(P) \le c \, \mathbf{M}(T) , \quad \mathbf{M}(\partial P) \le c \, \mathbf{M}(\partial T) , \quad \mathbf{M}(R) \le c \, \varepsilon \, \mathbf{M}(T) , \quad \mathbf{M}(S) \le c \, \varepsilon \, \mathbf{M}(\partial T) . $$ {#eq:fefl-deformation}
Giá của $P$, $R$ và $S$ nằm trong lân cận đóng bán kính $2 \sqrt n \, \varepsilon$ của $\operatorname{supp} T$. Nếu $T$ là dòng nguyên thì mọi $p_F$ là số nguyên, và $P$, $R$ và $S$ là các dòng nguyên.
:::

Đây là **định lý biến dạng**. Số $\varepsilon$ là tùy ý, và cận cho $\mathbf{M}(P)$ không phụ thuộc vào nó. Chứng minh có ba bước: ta chọn một vị trí tốt của lưới, ta đẩy $T$ bằng $\psi$, và ta làm cho số bội là hằng trên mỗi mặt. Bước cuối cần một sự kiện về các hàm.

::: lemma lem:fefl-cube (Dao động trong một hình lập phương) {lean="none: Mathlib has no functions of bounded variation of several variables"}
Cho $Q = (0, 1)^m$ và $u \in BV(Q)$. Khi đó $\int_Q \int_Q |u(x) - u(y)| \, dx \, dy \le m \, |Du|(Q)$.
:::

::: proof
Theo @thm:fper-approximation, chỉ cần chứng minh điều này cho $u$ trơn với $\int_Q |\nabla u| \, dx < \infty$. Đi từ $x$ tới $y$ trong $m$ bước, và mỗi bước đổi một tọa độ. Trong bước $i$ các tọa độ khác được cố định, và $u$ thay đổi không quá tích phân của $|\partial_i u|$ dọc theo đường thẳng. Lấy tích phân theo $x$ và $y$. Bước $i$ cho không quá $\int_Q |\partial_i u| \, dx$.
:::

::: proof {of=thm:fefl-deformation}
Phép vị tự $x \mapsto x / \varepsilon$ nhân khối lượng của một dòng $k$ chiều với $\varepsilon^{-k}$. Vì vậy ta có thể giả sử $\varepsilon = 1$.

*Bước 1: vị trí.* Vì $\lambda$ có chu kỳ $1$ theo mỗi tọa độ, $\int_{[-1/2, 1/2]^n} \lambda(x - a)^{-m} \, da$ là số trong phần 3 của @lem:fefl-retraction với mỗi $x$. Theo định lý Tonelli (@thm:fub-tonelli), trung bình theo $a$ của $\int \lambda(x - a)^{-m} \, d\lVert T \rVert$ không quá $c \, \mathbf{M}(T)$, và điều tương tự đúng với $\partial T$. Một hàm $\ge 0$ lớn hơn $3$ lần trung bình của nó trên một tập các $a$ có độ đo không quá một phần ba. Vậy có một $a$ sao cho $\ell(x) = \lambda(x - a)$ thỏa mãn
$$ \int \ell^{-m} \, d\lVert T \rVert \le c \, \mathbf{M}(T) , \qquad \int \ell^{-m} \, d\lVert \partial T \rVert \le c \, \mathbf{M}(\partial T) . $$ {#eq:fefl-good-position}
Nói riêng, cả hai độ đo của $\{\ell = 0\}$ đều bằng $0$. Cố định $a$ này và đặt $\varphi(x) = \psi(x - a)$. Ánh xạ này có giá trị trong khung $m$ chiều, và $|\varphi(x) - x| \le \frac12 \sqrt n + |a| \le \sqrt n$.

*Bước 2: phép đẩy.* Ánh xạ $\varphi$ không Lipschitz ở gần $\{\ell = 0\}$, nên ta cắt $T$ thành các lớp. Theo @eq:curr-slicing với $L = 2$, với mỗi $j \ge 0$ có một số $r_j \in [2^{-j-1}, 2^{-j}]$ thỏa mãn
$$ \mathbf{M}(\langle T, \ell, r_j \rangle) \le 2^{j+2} \, \lVert T \rVert \big( \{ \ell \le 2^{-j} \} \big) , $$ {#eq:fefl-small-slice}
sao cho $T \llcorner \{\ell \le r_j\}$ và $(\partial T) \llcorner \{\ell \le r_j\}$ là chuẩn tắc. Đặt $A_0 = \{ \ell > r_0 \}$ và $A_j = \{ r_j < \ell \le r_{j-1} \}$ với $j \ge 1$. Trên $A_j$ ta có $r_j \ge \frac14 \ell$. Do đó $\varphi$ có hằng số Lipschitz $\frac{2 \sqrt n}{r_j}$ trên bao đóng của $A_j$, và $\frac{2 \sqrt n}{r_j} \le \frac{8 \sqrt n}{\ell}$ trên $A_j$. Theo @prop:curr-lipschitz-image, ta có
$$ \sum_j \mathbf{M}( \varphi_\#(T \llcorner A_j) ) \le \sum_j c \int_{A_j} \ell^{-m} \, d\lVert T \rVert \le c \, \mathbf{M}(T) . $$ {#eq:fefl-layers}
Với $\partial T$, điều tương tự đúng với số mũ $m - 1$, và $\ell^{-(m-1)} \le \ell^{-m}$.

Đặt $T_J = T \llcorner \{ \ell > r_J \}$, tổng của $J + 1$ lớp đầu tiên. Theo định nghĩa của lát cắt, $\partial T_J = (\partial T) \llcorner \{ \ell > r_J \} - \langle T, \ell, r_J \rangle$. Đặt $h(t, x) = (1 - t) x + t \varphi(x)$. Công thức đồng luân @eq:curr-homotopy cho
$$ T_J = \varphi_\# T_J - \partial h_\#( [\![0, 1]\!] \times T_J ) - h_\#( [\![0, 1]\!] \times \partial T_J ) . $$ {#eq:fefl-push}
Ta cho $J \to \infty$. Lát cắt biến mất: theo @eq:fefl-small-slice và $2^J \le \frac{1}{r_J}$, cả ảnh của nó qua $\varphi_\#$ lẫn dòng mà nó quét ra đều có khối lượng không quá
$$ c \, r_J^{-(m-1)} \, \mathbf{M}( \langle T, \ell, r_J \rangle ) \le c \, r_J^{-m} \, \lVert T \rVert \big( \{ \ell \le 2^{-J} \} \big) \le c \int_{ \{ \ell \le 2^{-J} \} } \ell^{-m} \, d\lVert T \rVert \to 0 , $$
vì $\ell \le 2^{-J} \le 2 r_J$ trên tập này. Mọi phần khác của @eq:fefl-push hội tụ theo khối lượng. Với $\varphi_\# T_J$, đây là @eq:fefl-layers. Theo @eq:curr-affine-homotopy, dòng mà một lớp $T \llcorner A_j$ hay $(\partial T) \llcorner A_j$ quét ra có khối lượng không quá $\sqrt n$ lần cận cho ảnh của lớp đó. Vậy
$$ T = P_0 + \partial R + S_0 , \quad \mathbf{M}(P_0) + \mathbf{M}(R) \le c \, \mathbf{M}(T) , \quad \mathbf{M}(\partial P_0) + \mathbf{M}(S_0) \le c \, \mathbf{M}(\partial T) , $$ {#eq:fefl-first-form}
trong đó $P_0 = \lim \varphi_\# T_J$ có giá nằm trong khung $m$ chiều. Cận cho $\partial P_0 = \lim \varphi_\# \partial T_J$ đến từ các lớp của $\partial T$.

*Bước 3: số bội hằng.* Cho $F$ là một mặt $m$ chiều với phần trong tương đối $F^\circ$. Gọi $V$ là mặt phẳng của nó, và gọi $\pi$ là phép chiếu trực giao lên $V$. Cho $\zeta$ là một hàm trơn có giá compact chỉ cắt khung $m$ chiều trong $F^\circ$. Khi đó $P_0 \llcorner \zeta$ là chuẩn tắc, và các ánh xạ $\pi$ và $x \mapsto x$ trùng nhau trên giá của nó. Theo @prop:curr-lipschitz-image, $\pi_\#(P_0 \llcorner \zeta) = P_0 \llcorner \zeta$. Vì vậy ở gần $F^\circ$, dòng $P_0$ là một dòng trong mặt phẳng $V$. Theo @thm:curr-top-dimension, ở đó nó là $[\![F]\!] \llcorner u_F$, với $u_F \in BV(F^\circ)$ và $|Du_F| = \lVert \partial P_0 \rVert$ trên $F^\circ$. Khung $(m-1)$ chiều có độ đo $\mathcal{H}^m = 0$, nên nó không thêm gì (@thm:curr-absolute). Vậy $P_0 = \sum_F [\![F]\!] \llcorner u_F$.

Theo @lem:fefl-cube, trung bình theo $y \in F$ của $\int_F |u_F(x) - u_F(y)| \, dx$ không quá $m \, |Du_F|(F^\circ)$. Trung bình của $|u_F(y)|$ là $\int_F |u_F| \, dx$. Vậy có một điểm $y \in F$ mà tại đó cả hai số không quá $3$ lần trung bình của chúng. Ta đặt $p_F = u_F(y)$, và $p_F = 0$ nếu $u_F = 0$. Khi đó
$$ |p_F| \le 3 \int_F |u_F| \, dx , \qquad \int_F |u_F - p_F| \, dx \le 3m \, |Du_F|(F^\circ) . $$ {#eq:fefl-face-value}
Đặt $P = \sum_F p_F [\![F]\!]$ và $S = S_0 + (P_0 - P)$. Lấy tổng theo $F$ ta được $\mathbf{M}(P) \le 3 \, \mathbf{M}(P_0)$ và $\mathbf{M}(P_0 - P) \le 3m \, \mathbf{M}(\partial P_0)$. Vậy các cận cho $P$, $R$ và $S$ đúng.

*Biên của $P$.* Viết $\partial P = \sum_G q_G [\![G]\!]$ trên các mặt $(m-1)$ chiều. Gọi $B_G$ là hình cầu bán kính $\frac14$ quanh tâm của $G$, và gọi $dx^G$ là tích của các $dx^i$ ứng với các trục của $G$. Lấy $\zeta \in C_c^\infty(B_G)$ với $\int_G \zeta = 1$ và $\omega = \zeta \, dx^G$, với cùng một dạng của $\zeta$ cho mọi $G$. Hình cầu này chỉ cắt các mặt chứa $G$. Do đó
$$ |q_G| = |\partial P(\omega)| = |\partial P_0(\omega) - (P_0 - P)(d\omega)| \le c \, \lVert \partial P_0 \rVert (B_G) + c \sum_{F \supset G} |Du_F|(F^\circ) . $$
Các hình cầu rời nhau, và mỗi $F$ chứa $2m$ mặt $G$. Lấy tổng theo $G$ ta được $\mathbf{M}(\partial P) \le c \, \mathbf{M}(\partial P_0) \le c \, \mathbf{M}(\partial T)$. Vậy $P$ là chuẩn tắc, và khi đó $\partial S = \partial T - \partial P$ và $\partial R = T - P - S$ có khối lượng hữu hạn.

*Giá.* Các điểm dời đi không quá $\sqrt n$, và một mặt có đường kính không quá $\sqrt n$.

*Các dòng nguyên.* Cho $T$ là dòng nguyên. Các lớp $T \llcorner A_j$ và $(\partial T) \llcorner A_j$ là khả trường và chuẩn tắc, nên ảnh của chúng và các dòng mà chúng quét ra là khả trường (@prop:curr-rectifiable-image). Các tổng hội tụ theo khối lượng, với giá nằm trong một tập compact chung, nên $P_0$, $R$ và $S_0$ là khả trường. Khi đó các giá trị của $u_F$ là số nguyên hầu khắp nơi, và ta chọn $y$ với $u_F(y) \in \mathbb{Z}$. Vậy $P$ là một dòng nguyên, $S$ là khả trường, và $\partial S = \partial T - \partial P$ cùng $\partial R = T - P - S$ cũng là khả trường.
:::

Với $m = n$ không cần đẩy. Bước 3 với $P_0 = T$ cho $T = P + S$ với $R = 0$ và cùng các cận đó. Với $m = 0$, cho $T$ là một tổng hữu hạn các điểm với số bội thực. Dời mỗi điểm dọc theo một đoạn thẳng tới một đỉnh gần nhất. Khi đó $T = P + \partial R$ với $\mathbf{M}(P) \le \mathbf{M}(T)$ và $\mathbf{M}(R) \le \sqrt n \, \varepsilon \, \mathbf{M}(T)$.

::: pitfall pit:fefl-close
Định lý không nói rằng $P$ gần $T$ theo khối lượng. Với đường tròn của @ex:fefl-circle-grid, phép đẩy cho khối lượng $8$ trên mỗi lưới cạnh $\frac1N$, chứ không phải $2\pi$, vì các cạnh chỉ có hai hướng. Hiệu $T - P$ chỉ nhỏ theo chuẩn phẳng: $\mathbf{F}(T - P) \le c \, \varepsilon \, (\mathbf{M}(T) + \mathbf{M}(\partial T))$.
:::

::: check chk:fefl-deformation
1. Cho $n = 3$ và $m = 2$. Tính $\lambda(x)$ và $\psi(x)$ với $x = (0.6, 0.7, 0.9)$. Điểm $\psi(x)$ nằm trên mặt nào?
2. Với số chiều $m$, chứng minh dùng việc $\lambda^{-m}$ khả tích. Vì sao $\lambda^{-(m+1)}$ không khả tích trên hình lập phương đơn vị?
3. Định lý nói gì về $S$ nếu $\partial T = 0$? Định lý nói gì về $P$ nếu $\mathbf{M}(T)$ nhỏ so với $\varepsilon^m$ và $T$ là dòng nguyên?
:::
