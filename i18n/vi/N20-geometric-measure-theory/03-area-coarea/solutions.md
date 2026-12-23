---
title: "Lời giải"
source: content/N20-geometric-measure-theory/03-area-coarea/solutions.md
source_hash: "fdba644e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:arco-opening
1. Nó là $2\pi$, diện tích của mặt trụ. Ta có $2n \sin \frac\pi n \to 2\pi$, và $n \big( 1 - \cos \frac\pi n \big) \le \frac{\pi^2}{2n} \to 0$.
2. Phần của đường cong giữa hai đỉnh dài ít nhất bằng đoạn thẳng giữa chúng.
3. Nó là $3\pi$. Mọi $y \ne 0$ trong $D$ có ba căn bậc ba trong $D$.
:::

::: answer chk:arco-jacobian
1. Ta có $J_L = 0$, vì hạng nhỏ hơn $2$. Ảnh là một đường thẳng, và $\mathcal{H}^2(L(\mathbb{R}^2)) = 0$.
2. Tích $L L^{\mathsf T}$ là số $|a|^2$, nên $J_L = |a|$. Các định thức con là $a_1$, $a_2$ và $a_3$, và cho cùng kết quả.
3. Nó được nhân với $c^p$, trong đó $p = \min(m, N)$.
:::

::: answer chk:arco-area
1. Hai điểm nằm trên $y$ có thể thuộc cùng một hình lập phương. Khi đó hình lập phương này chỉ được đếm một lần.
2. Ta có $f' = 0$ trên $(0, 1)$, nên vế trái là $0$. Số điểm là $\infty$ tại một giá trị duy nhất $y = f(0)$ và là $0$ tại mọi điểm khác. Tích phân này cũng là $0$, vì một điểm có độ đo $0$.
3. Ở đầu chứng minh, khi nó bỏ đi tập các điểm không có đạo hàm. Tập này có độ đo $0$ theo định lý Rademacher, và do đó ảnh của nó có độ đo $0$.
:::

::: answer chk:arco-surfaces
1. Độ dài là $4\pi$. Ảnh là đường tròn, với $\mathcal{H}^1 = 2\pi$. Đường cong chạy qua nó hai lần.
2. Ta có $\sqrt{1 + |c|^2} = 5$, nên $|c| = \sqrt{24} = 2\sqrt6$.
3. Không lát nào. Mọi lát này đều có diện tích $2\pi \cdot \frac12 = \pi$, theo @ex:arco-archimedes.
:::

::: answer chk:arco-eilenberg
1. Ở cận trên của $|V_i|$. Bất đẳng thức đẳng kính so sánh độ đo Lebesgue của một tập con của $\mathbb{R}^k$ với đường kính của nó.
2. Với $s = \frac32$ và $k = 1$: với hầu hết mọi $c$, giao có độ đo $\mathcal{H}^{1/2}$ hữu hạn.
3. Lát cắt trên $y$ có ít nhất một điểm với mỗi $y \in f(A)$. Vậy $|f(A)| \le \operatorname{Lip}(f)^k \, \mathcal{H}^k(A)$. Đây là @prop:haus-lipschitz, và tích phân ở vế trái còn chứa cả số bội.
:::

::: answer chk:arco-coarea
1. Định lý Fubini cho hàm chỉ thị của $A$, vì $Jf = 1$.
2. Với các hàm hằng. Nếu vế phải là $0$ với $A = \mathbb{R}^n$, thì $Df = 0$ hầu khắp nơi. Một hàm Lipschitz liên tục tuyệt đối trên mỗi đường thẳng. Trên hầu hết các đường thẳng song song với một trục, đạo hàm của nó là $0$ hầu khắp nơi. Vậy nó là hằng trên các đường thẳng này, và do tính liên tục, trên mọi đường thẳng song song với trục đó.
3. Có. Hằng số được nhân với $\varepsilon$, và $\varepsilon \to 0$.
:::

::: answer chk:arco-level-sets
1. Vế trái: $|Du| = 2|x|$, và $\int_0^1 2r \cdot 4\pi r^2 \, dr = 2\pi$. Vế phải: $\{u = t\}$ là mặt cầu bán kính $\sqrt{t}$, và $\int_0^1 4\pi t \, dt = 2\pi$.
2. Ta có $V(r) = q \, \omega_n r^n$, chừng nào $2r$ không quá khoảng cách nhỏ nhất giữa hai điểm trong số đó.
3. Tập $\{d \le 0\}$ là $F$, và nó có thể có độ đo dương. Tích phân trên $t \in (0, r)$ chỉ thấy các điểm nằm ngoài $F$.
:::

::: answer chk:arco-cauchy
1. Một hình tròn có các bóng có độ dài $2r$, và $\pi \cdot 2r$ là chu vi của nó. Với một đa giác lồi, chu vi bằng $\pi$ lần độ dài trung bình của các bóng.
2. Mọi vật thể như vậy. Bóng trung bình là một phần tư diện tích.
3. Chỉ để tìm hằng số $c$, tích phân của $|\nu \cdot e|$ trên mặt cầu. Một phép tính trực tiếp cũng dùng được.
:::

::: answer chk:arco-computing
1. Nó lấy các hiệu trên toàn bộ bề rộng của một ô. Các hiệu này chia cho $h$ và $k$ tiến tới các đạo hàm. Vậy tổng tiến tới tích phân với một ánh xạ lớp $C^1$.
2. Nó là $2\pi t$. Các độ dài là $2\pi\tau$, và trọng số đối xứng quanh $t$.
3. Giá trị $0$. Điều này đúng nếu tập mức rỗng, và sai nếu dải quá hẹp so với lưới.
:::

## Bài tập

::: solution exr:arco-three-jacobians
*Ma trận thứ nhất.* Ta có $L L^{\mathsf T} = 9 + 16 = 25$, nên $J_L = 5$. Các định thức con là $3$ và $4$.

*Ma trận thứ hai.* Các cột có độ dài $3$ và trực giao: $2 + 2 - 4 = 0$. Vậy $L^{\mathsf T} L = 9 I$ và $J_L = 9$. Các định thức con là $1 - 4 = -3$, $-2 - 4 = -6$ và $-4 - 2 = -6$, và $9 + 36 + 36 = 81$.

*Ma trận thứ ba.* Ma trận $L L^{\mathsf T} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ có định thức $3$, nên $J_L = \sqrt3$. Các định thức con là $1$, $1$ và $1$.
:::

::: solution exr:arco-helix
Tốc độ là $|\gamma'(t)| = \sqrt{a^2 + b^2}$, nên độ dài là $4\pi \sqrt{a^2 + b^2}$. Với $b \ne 0$, tọa độ thứ ba cho thấy $\gamma$ đơn ánh, và độ dài là $\mathcal{H}^1$ của ảnh (@prop:arco-surfaces). Với $b = 0$, ảnh là một đường tròn có $\mathcal{H}^1 = 2\pi a$, và độ dài là $4\pi a$. Vậy hai số bằng nhau khi và chỉ khi $b \ne 0$.
:::

::: solution exr:arco-cone
Hàm $u(x) = \frac{h}{r} |x|$ là Lipschitz với $|Du| = \frac hr$ khi $x \ne 0$. Theo @eq:arco-graph, diện tích là
$$ \pi r^2 \sqrt{1 + \tfrac{h^2}{r^2}} = \pi r \sqrt{r^2 + h^2} . $$
Tại đỉnh nhọn, $u$ không khả vi. Đây là một điểm, một tập có độ đo $0$, và công thức diện tích cho các ánh xạ Lipschitz bỏ qua nó.
:::

::: solution exr:arco-cylinder
Hình trụ đặc là một vật thể lồi có diện tích $2\pi r^2 + 2\pi r h$. Một phần tư của số này là bóng trung bình $\frac{\pi r (r + h)}{2}$.

*Một hướng.* Cho $e$ tạo góc $\varphi \in [0, \pi]$ với trục. Trên hai hình tròn, $|\nu \cdot e| = |\cos \varphi|$. Trên mặt bên, $\nu$ nằm ngang, và tại góc $\theta$ tính từ phần nằm ngang của $e$, ta có $|\nu \cdot e| = \sin \varphi \, |\cos \theta|$. Vậy theo @eq:arco-shadow, bóng là
$$ \tfrac12 \Big( 2 \pi r^2 |\cos \varphi| + rh \sin \varphi \int_0^{2\pi} |\cos \theta| \, d\theta \Big) = \pi r^2 |\cos \varphi| + 2rh \sin \varphi . $$
*Giá trị trung bình.* Theo @ex:arco-archimedes, độ cao $z = \cos \varphi$ phân bố đều trên $[-1, 1]$. Trung bình của $|z|$ là $\frac12$, và trung bình của $\sqrt{1 - z^2}$ là $\frac\pi4$. Điều này cho $\frac{\pi r^2}{2} + \frac{\pi rh}{2}$.
:::

::: solution exr:arco-revolution
Đặt $f(\theta, z) = (\rho(z) \cos \theta, \rho(z) \sin \theta, z)$ với $\theta \in [0, 2\pi)$, $z \in [a, b]$. Nó là Lipschitz ở đó, vì $\rho$ bị chặn. Các vectơ
$$ \partial_\theta f = \rho \, (-\sin \theta, \cos \theta, 0) , \qquad \partial_z f = (\rho' \cos \theta, \rho' \sin \theta, 1) $$
trực giao, nên $Jf = \rho \sqrt{1 + \rho'^2}$ hầu khắp nơi. Trên phần có $\rho(z) > 0$, ánh xạ này đơn ánh, và công thức diện tích cho tích phân đã nêu. Phần có $\rho(z) = 0$ có ảnh nằm trong trục, một tập có độ đo $\mathcal{H}^2$ bằng $0$, và nó góp $0$ vào tích phân.

Với $\rho(z) = |z|$, ta có $\rho'^2 = 1$ khi $z \ne 0$. Diện tích là $2\pi \sqrt2 \int_{-1}^1 |z| \, dz = 2\sqrt2 \, \pi$. Mặt này là một mặt nón kép, và @exr:arco-cone với $r = h = 1$ cho $\sqrt2 \, \pi$ với mỗi nửa.
:::

::: solution exr:arco-constant
*Phần 1.* Cho $f = c$ trên $E$. Số điểm của $E$ nằm trên $y$ là $0$ với $y \ne c$. Một điểm $c$ có độ đo $\mathcal{H}^m$ bằng $0$, vì $m \ge 1$. Vậy $\int_E Jf = 0$ theo @eq:arco-area, mặc dù số điểm nằm trên $c$ có thể là vô hạn. Vì $Jf \ge 0$, nó bằng $0$ hầu khắp nơi trên $E$.

*Phần 2.* Vế trái: $|u'| = 1$ trên $(-1, 0)$ và trên $(1, 2)$, và $u' = 0$ trên $(0, 1)$. Tích phân là $2$. Vế phải: với $0 < y \le 1$, có hai điểm $-y$ và $1 + y$. Với $y = 0$ có vô hạn điểm, nhưng $\{0\}$ có độ đo $0$. Vậy tích phân là $\int_0^1 2 \, dy = 2$.
:::

::: solution exr:arco-ball
*Khoảng cách từ $0$.* Ở đây $|Df| = 1$ khi $x \ne 0$. Với hình cầu đơn vị $A$, lát cắt trên $r \in (0, 1)$ là mặt cầu bán kính $r$, có độ đo $s_n r^{n-1}$ theo @prop:haus-scaling. Vậy $\omega_n = \int_0^1 s_n r^{n-1} \, dr = \frac{s_n}{n}$.

*Tọa độ thứ nhất.* Ta lại có $|Df| = 1$. Lát cắt của hình cầu đơn vị trên $t \in (-1, 1)$ là một hình cầu có số chiều $n - 1$ và bán kính $\sqrt{1 - t^2}$. Độ đo của nó là $\omega_{n-1} (1 - t^2)^{(n-1)/2}$, và công thức đối diện tích cho đẳng thức thứ hai.

*Số chiều ba.* Ta có $\omega_3 = \pi \int_{-1}^1 (1 - t^2) \, dt = \frac{4\pi}{3}$, và $s_3 = 3 \omega_3 = 4\pi$.
:::

::: solution exr:arco-riesz
Gọi $L$ là hằng số của $u$. Theo @eq:arco-graph và @eq:arco-change-injective, ta có
$$ \int_M |z|^{-s} \, d\mathcal{H}^m = \int_B \big( |x|^2 + u(x)^2 \big)^{-s/2} \sqrt{1 + |Du|^2} \, dx . $$
Vì $|u(x)| \le L|x|$, nhân tử thứ nhất nằm giữa $(1 + L^2)^{-s/2} |x|^{-s}$ và $|x|^{-s}$. Nhân tử thứ hai nằm giữa $1$ và $\sqrt{1 + L^2}$. Vậy tích phân hữu hạn khi và chỉ khi $\int_B |x|^{-s} \, dx = m \omega_m \int_0^1 r^{m-1-s} \, dr$ hữu hạn. Điều này đúng khi và chỉ khi $s < m$.

Với $m = 2$ và $u(x) = |x|$, nhân tử thứ nhất là $2^{-s/2} |x|^{-s}$ và nhân tử thứ hai là $\sqrt2$. Vậy với $0 \le s < 2$, ta có
$$ \int_M |z|^{-s} \, d\mathcal{H}^2 = 2^{(1-s)/2} \cdot 2\pi \int_0^1 r^{1-s} \, dr = \frac{2^{(3-s)/2} \, \pi}{2 - s} . $$
Với $s = 0$, số này là $\sqrt2 \, \pi$, diện tích của mặt nón.
:::

::: solution exr:arco-critical
*Phần 1.* Tập $Z$ là một tập Borel (@lem:lipf-borel), và $\int_Z |Du| = 0$. Theo @eq:arco-level-sets với $A = Z$, tích phân của $\mathcal{H}^1(Z \cap \{u = t\})$ theo $t$ là $0$. Vậy độ dài này là $0$ với hầu hết mọi $t$.

*Phần 2.* Tập $K = C \times C$ compact, vì $(a_k, b_k) \mapsto \sum_k (a_k, b_k) 3^{-k}$ liên tục trên một tích compact của các tập hữu hạn. Cho $p \ne p'$ là các điểm của $K$, và cho $k$ là chỉ số đầu tiên mà tại đó các chữ số $(a_k, b_k)$ của chúng khác nhau. Khi đó một trong các tọa độ sai khác ít nhất
$$ 3^{-k} - \sum_{j > k} 3^{-j} = \tfrac12 \, 3^{-k} . $$
Vậy $|p - p'| \ge \frac12 3^{-k}$, và các chữ số là duy nhất. Các chữ số $2a_j + b_j$ nằm trong $\{0, 1, 2, 3\}$, do đó $|v(p) - v(p')| \le \sum_{j \ge k} 3 \cdot 4^{-j} = 4 \cdot 4^{-k}$. Kết hợp lại, ta có
$$ \frac{|v(p) - v(p')|}{|p - p'|} \le 8 \big( \tfrac34 \big)^k . $$
Nếu $|p - p'| \to 0$, thì $k \to \infty$, và thương này tiến tới $0$ một cách đều. Vậy @thm:lipf-whitney với $F = K$ và $L = 0$ cho $g \in C^1(\mathbb{R}^2)$ với $g = v$ và $Dg = 0$ trên $K$. Nhân $g$ với một hàm trơn có giá compact và bằng $1$ gần $K$. Gọi tích này là $u$. Nó là Lipschitz, và $Du = 0$ trên $K$. Ngoài ra, $u(K) = v(K)$ là tập mọi số có một khai triển trong cơ số $4$, tức là đoạn $[0, 1]$.

Vậy các giá trị tới hạn có thể lấp đầy một đoạn. Phần 1 chỉ nói rằng hầu hết các đường mức gặp tập tới hạn theo độ dài $0$.
:::

::: solution exr:arco-crofton
*Một đoạn thẳng.* Cho $S$ là một đoạn thẳng có độ dài $\ell$, với vectơ đơn vị $\tau$ dọc theo nó. Phép chiếu $\pi_e$ đưa nó tới một đoạn thẳng có độ dài $\ell |\tau \cdot \tau_e|$, trong đó $\tau_e$ là một vectơ đơn vị của $e^\perp$. Nếu $\tau$ không song song với $e$, thì $\pi_e$ đơn ánh trên $S$. Vậy tích phân bên trong là độ dài của bóng. Nếu $\tau$ song song với $e$, cả hai là $0$, vì bóng là một điểm. Khi $e$ quay một vòng quanh đường tròn, $\tau_e$ cũng vậy, và ta có
$$ \int_{S^1} \mathcal{H}^1(\pi_e(S)) \, d\sigma(e) = \ell \int_0^{2\pi} |\cos \theta| \, d\theta = 4 \ell . $$

*Hợp.* Gọi các đoạn thẳng là $S_1, \dots, S_j$. Ngoài tập hữu hạn các điểm chung, số điểm của $\Gamma$ nằm trên $q$ là tổng của các số tương ứng cho các $S_i$. Tập hữu hạn này có bóng có độ đo $0$ với mỗi $e$. Cộng các đẳng thức cho các $S_i$.

*Đa giác lồi.* Nếu $\Gamma$ là biên của một đa giác lồi $K$ có điểm trong, số bên trong là $2$ với hầu hết mọi $q$ trong bóng. Vậy $2 \int_{S^1} \mathcal{H}^1(\pi_e(K)) \, d\sigma(e) = 4\ell$. Đây là @eq:arco-cauchy với $n = 2$, khi $\omega_1 = 2$. Với các tập $\Gamma$ khác, tích phân của các bóng có thể nhỏ hơn, và ta cần đến số điểm.
:::

::: solution exr:arco-pappus
*Vật thể.* Ánh xạ $F(\rho, z, \theta) = (\rho \cos \theta, \rho \sin \theta, z)$ trên $H \times \mathbb{R}$ có $JF = \rho$, như trong @ex:arco-plane-maps. Nó đơn ánh trên $A \times [0, 2\pi)$, và ảnh là vật thể đó. Vậy thể tích của vật thể là
$$ \int_0^{2\pi} \int_A \rho \, d\rho \, dz \, d\theta = 2\pi \int_A \rho = 2\pi \bar\rho_A |A| , \qquad \bar\rho_A = \frac{1}{|A|} \int_A \rho . $$
*Mặt.* Viết $\gamma = (\rho, z)$, và đặt $f(s, \theta) = (\rho(s) \cos \theta, \rho(s) \sin \theta, z(s))$ trên $[a, b] \times [0, 2\pi)$. Vectơ $\partial_s f$ có độ dài $|\gamma'|$, còn $\partial_\theta f$ trực giao với nó và có độ dài $\rho$. Ánh xạ này đơn ánh vì $\gamma$ đơn ánh và $\rho > 0$. Vậy diện tích là $2\pi \int_a^b \rho |\gamma'| \, ds = 2\pi \bar\rho_\gamma \ell$, trong đó $\bar\rho_\gamma = \frac1\ell \int_a^b \rho |\gamma'| \, ds$ là trung bình theo độ dài. Một đường cong đóng đơn ánh trên $[a, b)$ có cùng công thức, vì một đường tròn có độ đo $\mathcal{H}^2$ bằng $0$.

*Mặt xuyến.* Với một hình tròn hoặc một đường tròn bán kính $a$ có tâm cách trục một khoảng $R > a$, cả hai trung bình đều là $R$, do tính đối xứng. Thể tích là $2\pi R \cdot \pi a^2 = 2\pi^2 a^2 R$, và diện tích là $2\pi R \cdot 2\pi a = 4\pi^2 a R$, như trong @eq:arco-torus.
:::

::: solution exr:arco-graph-two
Đạo hàm của $x \mapsto (x, u(x))$ có các hàng $(1, 0)$, $(0, 1)$, $Dv$ và $Dw$. Sáu định thức con của nó gồm $1$, rồi bốn đạo hàm riêng của $v$ và $w$, sai khác dấu, và $\det Du$. Theo @eq:arco-minors, ta có
$$ \mathcal{H}^2(\text{đồ thị}) = \int_U \sqrt{1 + |Dv|^2 + |Dw|^2 + (\det Du)^2} \, dx . $$
Ánh xạ này đơn ánh, và @thm:arco-area cho phép dùng một ánh xạ lớp $C^1$ trên một tập mở.

Với $u(z) = z^2$, đạo hàm là một phép quay kèm một phép giãn với hệ số $2|z|$. Vậy $|Dv| = |Dw| = 2|z|$ và $\det Du = 4|z|^2$. Căn là $\sqrt{1 + 8|z|^2 + 16|z|^4} = 1 + 4|z|^2$. Diện tích là $\pi + 2\pi = 3\pi$. Trong trường hợp này, nó là tổng của diện tích miền xác định và diện tích của ảnh tính cả số bội.
:::

::: solution exr:arco-quartic
*Cận trên.* Đặt $q = \sqrt{t}$ và $x^2 - 1 = q \cos s$, $y = q \sin s$. Khi đó
$$ |Du|^2 = 16 x^2 (x^2 - 1)^2 + 4y^2 = 16 (1 + q \cos s) \, q^2 \cos^2 s + 4 q^2 \sin^2 s \le 16 (1 + q) \, q^2 . $$
Dấu bằng xảy ra với $s = 0$. Vậy $\delta = 8h \sqrt{t(1 + q)}$ là $2h \max |Du|$.

*Tham số hóa.* Trên phần có $x > 0$, ta có $x' = -\frac{q \sin s}{2x}$ và $y' = q \cos s$. Bốn phần của đường mức trong bốn góc phần tư có độ dài bằng nhau, và tổng độ dài là
$$ 4 \int_0^{s_1} \sqrt{ \frac{t \sin^2 s}{4(1 + q \cos s)} + t \cos^2 s } \; ds , $$
với $s_1 = \pi$ khi $t \le 1$ và $\cos s_1 = -\frac1q$ khi $t \ge 1$. Với $t > 1$, tích phân này là tích phân suy rộng tại $s_1$, nơi $x = 0$. Phép thế $s = s_1 \sin v$ khử điểm kỳ dị.

*Các con số.* Trên hình vuông $[-\frac72, \frac72]^2$ với $h = \frac1{100}$ và $\delta$ này, chương trình của chương cho (đã làm tròn)

| $t$ | $\delta$ | lưới | tích phân |
| --- | --- | --- | --- |
| $\frac14$ | $0.049$ | $4.875$ | $4.878$ |
| $1$ | $0.113$ | $10.101$ | $10.479$ |
| $2$ | $0.176$ | $10.952$ | $10.950$ |
| $4$ | $0.277$ | $13.353$ | $13.355$ |

Mức $t = 1$ kém hơn nhiều. Đường mức đi qua điểm tới hạn $0$, nơi hai vòng của nó gặp nhau. Dưới mức này, đường mức có hai phần, và trên mức này nó có một phần. Ở cả hai phía của $t = 1$, độ dài giảm đi một lượng xấp xỉ bằng một bội của $\sqrt{|t - 1|}$: tại $t = 0.99$ nó giảm đi $0.177$, và tại $t = 1.01$ nó giảm đi $0.244$. Vậy trung bình trên các mức giữa $t - \delta$ và $t + \delta$ trong @eq:arco-strip quá nhỏ, và thiếu xấp xỉ một bội của $\sqrt{\delta}$. Một lưới mịn hơn với cùng $\delta$ không giúp được gì.
:::

::: solution exr:arco-eilenberg-ball
Theo định lý Fubini, vế trái là $\omega_n$. Ở vế phải, $\operatorname{Lip}(f) = 1$ và $\mathcal{H}^n(A) = \omega_n$, nên vế phải là $\omega_{n-k} \omega_k$. Thương là
$$ \frac{\omega_n}{\omega_{n-k} \, \omega_k} = \frac{\pi}{4} \ \text{ với } (2, 1) , \qquad \frac{4\pi/3}{\pi \cdot 2} = \frac23 \ \text{ với } (3, 1) . $$
Hình cầu đơn vị của $\mathbb{R}^n$ nằm trong tích của các hình cầu đơn vị của $\mathbb{R}^k$ và $\mathbb{R}^{n-k}$. Tích này có độ đo $\omega_k \omega_{n-k}$. Điểm $(\frac{4}{5} e_1, \frac{4}{5} e_1)$ là một điểm trong của tích và nằm ngoài hình cầu đóng. Vậy hiệu có độ đo dương, và thương nhỏ hơn $1$.

Với một tập đo được bất kỳ $A$ có $0 < |A| < \infty$, vế trái là $|A|$ theo định lý Fubini, và vế phải là $\frac{\omega_{n-k} \omega_k}{\omega_n} |A|$. Vậy thương vẫn như trên.
:::

::: solution exr:arco-tube-boundary
*Phần 1.* Theo @prop:arco-tubes, $V'(r) = \mathcal{H}^{n-1}(\{d = r\})$ với hầu hết mọi $r$. Biên của $\{d \le r\}$ nằm trong $\{d = r\}$, vì $\{d < r\}$ mở. Cho $d(x) = r > 0$ và giả sử $d$ khả vi tại $x$. Gradient là một vectơ đơn vị $e$, nên $d(x + \tau e) = r + \tau + o(\tau) > r$ với $\tau > 0$ nhỏ. Do đó $x$ là một điểm biên của $\{d \le r\}$. Các điểm nằm ngoài $F$ mà tại đó $d$ không khả vi tạo thành một tập $Z$ có độ đo $0$. Theo @lem:arco-slices, $\mathcal{H}^{n-1}(Z \cap \{d = r\}) = 0$ với hầu hết mọi $r$. Với các $r$ này, hai tập có cùng độ đo.

*Phần 2.* Cho $F = \{p_1, \dots, p_q\}$ và $\lambda > 1$. Cho $x \in \{d = \lambda r\}$, cho $p_i$ là một điểm gần $x$ nhất, và đặt $x' = p_i + \frac1\lambda (x - p_i)$. Khi đó $|x' - p_i| = r$. Với mọi $j$, ta có
$$ |x' - p_j| \ge |x - p_j| - |x - x'| \ge \lambda r - (\lambda - 1) r = r . $$
Vậy $d(x') = r$, và $p_i$ là điểm gần $x'$ nhất duy nhất. Đẳng thức với $j \ne i$ đòi hỏi $|x - p_j| = \lambda r$ và $x'$ nằm trên đoạn thẳng từ $x$ đến $p_j$. Khi đó $p_j$ và $p_i$ nằm trên cùng một tia từ $x$ với cùng khoảng cách, và $p_j = p_i$.

Gọi $D_i$ là tập các điểm của $\{d = r\}$ có $p_i$ là điểm gần nhất duy nhất. Các tập này là các tập Borel rời nhau, và các phép vị tự $h_i(y) = p_i + \lambda(y - p_i)$ đưa hợp của chúng lên một tập chứa $\{d = \lambda r\}$. Vậy
$$ P(\lambda r) \le \sum_i \mathcal{H}^{n-1}(h_i(D_i)) = \lambda^{n-1} \sum_i \mathcal{H}^{n-1}(D_i) \le \lambda^{n-1} P(r) . $$
Chia cho $(\lambda r)^{n-1}$. Giá trị $P(r)$ hữu hạn, vì $\{d = r\}$ nằm trong hữu hạn mặt cầu.
:::

::: solution exr:arco-superlevel
Đặt $g = \frac{1}{|Du|}$ tại các điểm của $\{a < u \le b\}$ mà ở đó $Du$ tồn tại và khác $0$, và $g = 0$ ở mọi nơi khác. Đây là một hàm đo được $\ge 0$. Theo giả thiết, $g \, |Du| = 1$ tại hầu hết mọi điểm của $\{a < u \le b\}$. Vậy @cor:arco-coarea-change cho
$$ V(a) - V(b) = |\{a < u \le b\}| = \int_{\mathbb{R}^n} g \, |Du| \, dx = \int_a^b \Big( \int_{\{u = t\}} g \, d\mathcal{H}^{n-1} \Big) dt . $$
Vế trái hữu hạn. Vậy tích phân bên trong là một hàm khả tích của $t \in [a, b]$, và $V$ liên tục tuyệt đối trên $[a, b]$. Công thức cho $V'$ suy ra từ @thm:ldiff-ftc. Theo phần 3 của @prop:arco-level-sets, các điểm mà ở đó $Du$ bằng $0$ hoặc không tồn tại có độ đo $0$ trên hầu hết mọi tập mức. Vậy ở đó $g = \frac{1}{|Du|}$ hầu khắp nơi.

*Ví dụ.* Với $0 < t < 1$, tập $\{u > t\}$ là hình cầu bán kính $\sqrt{1 - t}$, và $V(t) = \frac{4\pi}{3} (1 - t)^{3/2}$. Vậy $-V'(t) = 2\pi \sqrt{1 - t}$. Tập mức là một mặt cầu có diện tích $4\pi (1 - t)$, và $|Du| = 2|x| = 2\sqrt{1 - t}$ trên đó. Thương cũng là số đó. Với $t \ge 1$, cả hai vế là $0$.

*Một phần phẳng.* Nếu $|\{u = t\}| = m > 0$ với một $t > 0$ nào đó, thì giới hạn từ bên trái của $V$ tại $t$ là $|\{u \ge t\}| = V(t) + m$. Vậy $V$ giảm đột ngột một lượng $m$, và nó không liên tục tuyệt đối. Theo @exr:lipf-level, $Du = 0$ hầu khắp nơi trên một tập mức như vậy.
:::

::: solution exr:arco-lean
Khẳng định thứ nhất là một định lý của Mathlib. Với khẳng định thứ hai, lấy $g = 1$. Khi đó tích phân của $|\det f'(x)|$ trên $S$ là $0$, nên định thức là $0$ tại hầu hết mọi điểm của $S$. Một ánh xạ tuyến tính đơn ánh từ $\mathbb{R}^n$ vào chính nó có định thức khác $0$. Vậy hầu như không có điểm nào thuộc $S$. Chứng minh này dùng được trong mỗi không gian định chuẩn thực hữu hạn chiều với một độ đo bất biến qua các phép tịnh tiến.

```lean
import Mathlib.MeasureTheory.Function.Jacobian

open MeasureTheory Set

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
  (μ : Measure E) [μ.IsAddHaarMeasure] {S : Set E} {f : E → E}
  {f' : E → E →L[ℝ] E}

theorem area_injective (hS : MeasurableSet S)
    (hf' : ∀ x ∈ S, HasFDerivWithinAt f (f' x) S x)
    (hf : InjOn f S) (g : E → ENNReal) :
    ∫⁻ y in f '' S, g y ∂μ =
      ∫⁻ x in S, ENNReal.ofReal |(f' x).det| * g (f x) ∂μ :=
  lintegral_image_eq_lintegral_abs_det_fderiv_mul μ hS hf' hf g

theorem null_of_null_image (hS : MeasurableSet S)
    (hf' : ∀ x ∈ S, HasFDerivWithinAt f (f' x) S x)
    (hf : InjOn f S) (hinj : ∀ x ∈ S, Function.Injective (f' x))
    (h0 : μ (f '' S) = 0) : μ S = 0 := by
  have h1 := lintegral_abs_det_fderiv_eq_addHaar_image μ hS hf' hf
  rw [h0, lintegral_eq_zero_iff'
    (aemeasurable_ofReal_abs_det_fderivWithin μ hS hf')] at h1
  have h2 := (ae_restrict_iff' hS).1 h1
  have h3 : ∀ᵐ x ∂μ, x ∉ S := by
    filter_upwards [h2] with x hx hxS
    have h4 : (f' x).det = 0 := by
      simpa [ENNReal.ofReal_eq_zero] using hx hxS
    have h5 := (LinearMap.bot_lt_ker_of_det_eq_zero h4).ne'
    exact h5 (LinearMap.ker_eq_bot.2 (hinj x hxS))
  simpa [ae_iff] using h3
```
:::

::: solution exr:arco-weyl
Đặt $T_\rho = \{ x : d(x, M) \le \rho \}$. Đặt $\Phi(p, \tau) = p + \tau N(p)$ trên $M \times (-\varepsilon, \varepsilon)$. Không gian pháp tuyến tại $p$ là $\mathbb{R} N(p)$, nên theo @thm:vbd-tubular, $\Phi$ là một vi phôi lên tập $\{ d(\cdot, M) < \varepsilon \}$.

*Ảnh.* Với $0 < r < \varepsilon$, ta có $\Phi(M \times [-r, r]) = T_r$. Điểm $\Phi(p, \tau)$ cách $M$ không quá $|\tau|$. Ngược lại, cho $d(x, M) \le r$, và cho $p \in M$ là một điểm gần $x$ nhất. Hàm $|x - \cdot|^2$ trên $M$ có một cực tiểu tại $p$, nên $x - p$ trực giao với $T_pM$. Vậy $x = \Phi(p, \tau)$ với $|\tau| = |x - p| \le r$.

*Jacobi.* Vì $|N|^2 = 1$, đạo hàm $S_p = dN_p$ đưa $T_pM$ vào chính nó. Cho $\psi$ là ánh xạ ngược của một bản đồ, xác định trên một tập mở $W \subset \mathbb{R}^2$, và đặt $F(w, \tau) = \Phi(\psi(w), \tau)$. Với $p = \psi(w)$, các cột của $DF$ là
$$ (I + \tau S_p) \, \partial_1 \psi , \qquad (I + \tau S_p) \, \partial_2 \psi , \qquad N(p) . $$
Hai cột đầu tiếp xúc với $M$ tại $p$, và cột thứ ba là một vectơ đơn vị trực giao với chúng. Vậy $JF = |\det(I + \tau S_p)| \, J\psi$. Với ánh xạ tuyến tính $S_p$ của một mặt phẳng, ta có
$$ \det(I + \tau S_p) = 1 + \tau \operatorname{tr} S_p + \tau^2 K(p) . $$
Với $|\tau| < \varepsilon$, định thức này khác $0$, vì $\Phi$ là một vi phôi. Nó bằng $1$ với $\tau = 0$ và liên tục theo $\tau$, nên nó dương.

*Thể tích.* Cắt $M$ thành hữu hạn tập Borel rời nhau $M_i$, mỗi tập nằm trong miền xác định của một bản đồ. Các tập $\Phi(M_i \times [-r, r])$ rời nhau và có hợp là $T_r$. Theo @thm:arco-area cho $F$ và @eq:arco-change-injective cho $\psi$, ta có
$$ |T_r| = \int_M \int_{-r}^{r} \big( 1 + \tau \operatorname{tr} S_p + \tau^2 K(p) \big) \, d\tau \, d\mathcal{H}^2(p) = \int_M \Big( 2r + \frac{2r^3}{3} K \Big) d\mathcal{H}^2 . $$
Mọi hàm đều liên tục, và $\mathcal{H}^2(M) < \infty$, vì $M$ compact. Đây là @eq:arco-weyl.

*Mặt cầu.* Với bán kính $a$, đặt $N(p) = \frac pa$. Khi đó $S_p = \frac1a I$ và $K = \frac{1}{a^2}$, nên $\int K = 4\pi$. Công thức cho $8\pi a^2 r + \frac{8\pi r^3}{3}$. Với $r < a$, ống là một vỏ cầu có thể tích $\frac{4\pi}{3} \big( (a + r)^3 - (a - r)^3 \big) = \frac{4\pi}{3} (6a^2 r + 2r^3)$, cùng một số.

*Mặt xuyến.* Với $r < a$ và $a + r < R$, ống được sinh ra từ một hình vành khăn trong nửa mặt phẳng, có các bán kính $a - r$ và $a + r$. Theo @exr:arco-pappus, thể tích của nó là $2\pi R \cdot 4\pi a r = 8\pi^2 a R r$. Đây là $2r$ lần diện tích $4\pi^2 aR$, không có số hạng $r^3$. Vậy $\int K = 0$ với mặt xuyến.
:::
