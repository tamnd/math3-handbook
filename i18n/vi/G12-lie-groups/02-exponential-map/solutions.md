---
title: "Lời giải"
source: content/G12-lie-groups/02-exponential-map/solutions.md
source_hash: "93f021fd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gexp-opening
1. Phép xoay thứ nhất giữ $\mathbf{e}_1$ cố định và phép thứ hai đưa nó đến $-\mathbf{e}_3$. Theo cùng cách, $\mathbf{e}_2 \mapsto \mathbf{e}_3 \mapsto \mathbf{e}_1$ và $\mathbf{e}_3 \mapsto -\mathbf{e}_2 \mapsto -\mathbf{e}_2$. Vectơ $(1, 1, -1)$ được giữ cố định, nên nó cho trục.
2. $\cos\frac{\theta}{2} = 0$, nên $\theta = 180^\circ$. Chỉ còn lại số hạng chứa $k$, nên trục là trục $z$.
3. Phần hiệu chỉnh đầu tiên là $\frac{1}{2} \, \mathbf{a} \times \mathbf{b}$. Nó bằng không đúng khi $\mathbf{b}$ là một bội của $\mathbf{a}$. Với $\mathbf{b}$ như vậy, cả hai phép xoay có cùng trục, và các góc cộng lại.
:::

::: answer chk:gexp-abelian
1. Vectơ $v_1 = (1, 1)$ là một vectơ ngắn nhất, có độ dài $\sqrt{2}$. Hình chiếu của $(2, 0)$ lên đường thẳng trực giao với $v_1$ là $(1, -1)$, và các hình chiếu của nhóm là các bội của nó. Vậy $(1, 1)$, $(2, 0)$ là một cơ sở. Một cơ sở khác là $(1, 1)$, $(1, -1)$.
2. Đó là $\mathbb{R}^2$. Ánh xạ $(s, t) \mapsto \operatorname{diag}(e^s, e^t)$ là một đẳng cấu.
3. Có. $\exp(tY) = \exp(sX) \exp(tY) \exp(-sX) = \exp(t \operatorname{Ad}(\exp sX) Y)$ với mọi $t$ cho $\operatorname{Ad}(\exp sX) Y = Y$. Đạo hàm tại $s = 0$ là $[X, Y] = 0$.
:::

::: answer chk:gexp-derivative
1. Đó là $Y$, vì $[X(t), X'(t)] = [X_0 + tY, Y] = 0$.
2. Từ $[H, E] = 2E$ và $[H, F] = -2F$, các trị riêng là $0$, $2$ và $-2$. Ma trận $\pi(E - F)$ có các trị riêng $\pm i\pi$, nên $\operatorname{ad} \pi(E - F)$ có các hiệu $0$ và $\pm 2\pi i$ làm trị riêng. Vậy $\exp$ không phải là một vi phôi địa phương ở đó.
3. Theo @eq:gexp-su2, ảnh là một điểm đúng khi $\sin\frac{\theta}{2} = 0$, tức là với $\theta = 2\pi k$ có $k = 1, 2, \dots$
:::

::: answer chk:gexp-bch
1. $X * Y = tE + tF + \frac{t^2}{2} H + \cdots$, vì $[E, F] = H$.
2. Với các vectơ vuông góc, $\mathbf{a} \times (\mathbf{a} \times \mathbf{b}) = -|\mathbf{a}|^2 \, \mathbf{b}$. Khi đó móc của $Y$ với $[X, [X, Y]]$ là một bội của $\mathbf{b} \times \mathbf{b} = \mathbf{0}$.
3. Với $|X| + |Y| < \frac{1}{3} \ln 2 = 0.231$.
:::

::: answer chk:gexp-coordinates
1. Với $x = y = 1$ và $z = -\frac{1}{2}$, vế phải là $\exp(X + Y)$. Vậy $\exp(X + Y) = \exp X \exp Y \exp(-\frac{1}{2} Z)$, với các tọa độ $(1, 1, -\frac{1}{2})$.
2. Phép xoay góc $90^\circ$ quanh trục $y$ đưa $\mathbf{e}_3$ đến $\mathbf{e}_1$. Vậy $\exp(x\hat{\mathbf{e}}_1) \exp(\frac{\pi}{2} \hat{\mathbf{e}}_2) \exp(z\hat{\mathbf{e}}_3) = \exp((x + z)\hat{\mathbf{e}}_1) \exp(\frac{\pi}{2} \hat{\mathbf{e}}_2)$. Mọi bộ ba $(x, 90^\circ, -x)$ ứng với phép xoay này. Các tọa độ phải là duy nhất ở gần điểm đó.
:::

::: answer chk:gexp-continuous
1. Đó là $t \mapsto e^{ct}$ với $c \in \mathbb{R}$, theo Bước 2 với $H = \mathbb{R}_{>0}$.
2. Nó được dùng để tìm $t_0$ với $\gamma(t) \in V$ khi $|t| \le t_0$, và để đi từ tập trù mật các số $t_0 k/2^m$ đến mọi $t$.
3. Có, theo @thm:gexp-continuous-smooth. Đó là $(s, t) \mapsto e^{i(as + bt)}$ với $a, b \in \mathbb{R}$.
:::

::: answer chk:gexp-small
1. Có, nhóm gồm ba căn bậc ba của $1$, với các góc $0^\circ$ và $\pm 120^\circ$.
2. Khoảng $(-1, 1)$ không chứa nhóm con nào ngoài $\{0\}$, nên $\mathbb{Q}$ là một nhóm không có nhóm con nhỏ. Nó không compact địa phương: mỗi lân cận của $0$ chứa một dãy hội tụ trong $\mathbb{R}$ đến một số vô tỉ ở gần $0$. Vậy @thm:gexp-gleason-yamabe không nói gì về $\mathbb{Q}$.
3. $G' = \mathbb{Z}_p$ và $K = p^m \mathbb{Z}_p$. Thương là một nhóm hữu hạn có $p^m$ phần tử.
:::

::: answer chk:gexp-computing
1. $T_{1, 1} = [Z_1, X + Y] = 0$ và $T_{1, 0} = 0$, nên $T_{2, 2} = [Z_1, T_{1, 1}] + [Z_2, T_{1, 0}] = 0$. Vậy $3Z_3 = \frac{1}{2} [X - Y, Z_2] = \frac{1}{4} [X - Y, [X, Y]]$. Đó là $Z_3$ của @eq:gexp-low.
2. Đó là $A + B$, theo @lem:gexp-commuting.
3. Sai số của phương pháp thứ nhất khoảng $57.1^\circ/n$, nên cần $n = 115$ bước. Sai số của phương pháp thứ hai khoảng $17.3^\circ/n^2$, nên $6$ bước là đủ.
:::

## Bài tập

::: solution exr:gexp-axb
Cho $M$ là ma trận đó. Khi đó $M^2 = xM$, nên $M^k = x^{k - 1} M$ với $k \ge 1$. Cho $E(x) = \frac{e^x - 1}{x}$ với $E(0) = 1$. Khi đó
$$ e^M = I + \sum_{k \ge 1} \frac{x^{k - 1}}{k!} M = I + E(x) M = \begin{pmatrix} e^x & y E(x) \\ 0 & 1 \end{pmatrix} . $$
Vậy $\exp(x, y) = (e^x, y E(x))$, như trong @eq:gexp-axb. Hàm $E$ trơn và dương. Vậy $\exp$ có nghịch đảo trơn $(a, b) \mapsto (\ln a, b/E(\ln a))$, và nó là một vi phôi lên $G$.

Tích của $(a, b)$ và $(a', b')$ là $(aa', ab' + b)$. Vậy
$$ (x, y) * (x', y') = \Big( x + x' , \; \frac{e^x E(x') \, y' + E(x) \, y}{E(x + x')} \Big) . $$
Ở đây $\exp$ là đơn ánh, nên điều này đúng với mọi cặp, và không chỉ với các cặp nhỏ.
:::

::: solution exr:gexp-right-angles
Trong @eq:gexp-quaternion, đổi chỗ các thừa số. Tích $\frac{1}{2} (1 + j)(1 + i) = \frac{1}{2} (1 + i + j + ji)$ có $ji = -k$. Vậy $\cos\frac{\theta}{2} = \frac{1}{2}$, và trục là $(1, 1, -1)$. Vectơ quay là $\frac{2\pi}{3\sqrt{3}} (1, 1, -1) = (1.2092, 1.2092, -1.2092)$.

Phép quay đưa kết quả này đến kết quả kia được cho bởi quaternion
$$ \tfrac{1}{4} (1 + i + j + k)(1 - i - j + k) = \tfrac{1}{2} (1 + i - j + k) , $$
vì $1 - i - j + k$ là liên hợp của $1 + i + j - k$. Phần thực của nó là $\frac{1}{2}$, nên góc là $120^\circ$. Thứ tự của hai phép xoay góc $90^\circ$ tạo ra một khác biệt lớn bằng chính tích đó.
:::

::: solution exr:gexp-degree-two
Đến bậc $2$,
$$ u = e^X e^Y - 1 = (X + Y) + \big( \tfrac{1}{2} X^2 + XY + \tfrac{1}{2} Y^2 \big) + \cdots , \qquad \log(1 + u) = u - \tfrac{1}{2} u^2 + \cdots . $$
Phần bậc $2$ của $u^2$ là $(X + Y)^2 = X^2 + XY + YX + Y^2$. Vậy phần bậc $2$ của lôgarit là
$$ \tfrac{1}{2} X^2 + XY + \tfrac{1}{2} Y^2 - \tfrac{1}{2} (X^2 + XY + YX + Y^2) = \tfrac{1}{2} (XY - YX) . $$
:::

::: solution exr:gexp-heisenberg
Một tích của ba ma trận $3 \times 3$ tam giác trên chặt bằng $0$. Vậy $e^M = I + M + \frac{1}{2} M^2$, và
$$ e^X e^Y = I + X + Y + \tfrac{1}{2} X^2 + XY + \tfrac{1}{2} Y^2 . $$
Cho $W = X + Y + \frac{1}{2} [X, Y]$. Khi đó $W^2 = (X + Y)^2$, vì mọi tích khác có ít nhất ba thừa số. Vậy
$$ e^W = I + X + Y + \tfrac{1}{2} (XY - YX) + \tfrac{1}{2} (X^2 + XY + YX + Y^2) = e^X e^Y . $$
Cho $g = I + u$ nằm trong $\mathrm{Heis}$, nên $u$ là tam giác trên chặt. Nếu $e^M = g$ thì $u = M + \frac{1}{2} M^2$ và $u^2 = M^2$, nên $M = u - \frac{1}{2} u^2$. Đảo lại, $M$ này có $M^2 = u^2$ và $e^M = I + u$. Vậy mỗi $g$ có đúng một lôgarit.
:::

::: solution exr:gexp-unitary
Nếu $X^* = -X$ thì $(e^X)^* = e^{-X}$, nên $e^X \in U(n)$. Nếu thêm $\operatorname{tr} X = 0$ thì $\det e^X = e^{\operatorname{tr} X} = 1$.

Cho $U \in U(n)$. Nó chuẩn tắc, nên $U = VDV^{-1}$ với $V$ unita và $D$ đường chéo (@thm:spec-complex). Các phần tử của $D$ có giá trị tuyệt đối $1$, nên $D = \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_n})$. Đặt $X = V \operatorname{diag}(i\theta_1, \dots, i\theta_n) V^{-1}$. Khi đó $X^* = -X$ và $e^X = U$.

Cho $\det U = 1$. Khi đó $\theta_1 + \dots + \theta_n = 2\pi m$ với $m \in \mathbb{Z}$. Thay $\theta_1$ bằng $\theta_1 - 2\pi m$. Điều này không đổi $D$, và bây giờ $\operatorname{tr} X = 0$.
:::

::: solution exr:gexp-sl2
Theo @prop:lgp-sl2-not-onto, $\operatorname{tr} e^X \ge -2$, với đẳng thức chỉ cho $-I$. Vậy ảnh nằm trong tập đã cho. Ta chứng minh rằng mỗi phần tử $g$ của tập là một hàm mũ.

- Nếu $\operatorname{tr} g > 2$ thì $g$ có hai trị riêng thực $\lambda$ và $1/\lambda$ với $\lambda > 1$. Vậy $g = P \operatorname{diag}(\lambda, 1/\lambda) P^{-1}$, và đó là $\exp\big( P \operatorname{diag}(\ln\lambda, -\ln\lambda) P^{-1} \big)$.
- Nếu $\operatorname{tr} g = 2$, cho $N = g - I$. Theo định lý Cayley-Hamilton, $N^2 = 0$. Ngoài ra $\operatorname{tr} N = 0$, và $e^N = I + N = g$.
- Nếu $-2 < \operatorname{tr} g < 2$, viết $\operatorname{tr} g = 2\cos\omega$ với $0 < \omega < \pi$. Định lý Cayley-Hamilton cho $g^2 - 2\cos\omega \, g + I = 0$, nên $(g - \cos\omega \, I)^2 = -\sin^2\omega \, I$. Cho $X = \frac{\omega}{\sin\omega} (g - \cos\omega \, I)$. Khi đó $\operatorname{tr} X = 0$ và $X^2 = -\omega^2 I$. Vậy $e^X = \cos\omega \, I + \frac{\sin\omega}{\omega} X = g$.
- $-I = \exp(\pi(E - F))$, phép xoay góc $180^\circ$.
:::

::: solution exr:gexp-so3-dexp
Cho $A = \hat{\mathbf{a}}$. Xem như một ánh xạ của $\mathbb{R}^3$, $\operatorname{ad} \hat{\mathbf{a}}$ là $\mathbf{y} \mapsto \mathbf{a} \times \mathbf{y}$, tức là $A$. Ta có $A^3 = -\theta^2 A$. Vậy các lũy thừa lẻ là $A^{2m + 1} = (-\theta^2)^m A$, và các lũy thừa chẵn là $A^{2m + 2} = (-\theta^2)^m A^2$ với $m \ge 0$. Thay chúng vào @eq:gexp-beta:
$$ \beta(A) = I - \sum_{m \ge 0} \frac{(-1)^m \theta^{2m}}{(2m + 2)!} A + \sum_{m \ge 0} \frac{(-1)^m \theta^{2m}}{(2m + 3)!} A^2 . $$
Hai tổng là $\frac{1 - \cos\theta}{\theta^2}$ và $\frac{\theta - \sin\theta}{\theta^3}$.

Trên trục $\mathbb{R}\mathbf{a}$, ánh xạ $\beta(A)$ là ánh xạ đồng nhất. Trên mặt phẳng trực giao với $\mathbf{a}$, $A$ tác động như phép nhân với $i\theta$ nếu ta xem mặt phẳng là $\mathbb{C}$. Vậy $\beta(A)$ tác động ở đó như phép nhân với $\beta(i\theta) = \frac{1 - e^{-i\theta}}{i\theta}$. Số này bằng $0$ đúng với $\theta = 2\pi k$ có $k = 1, 2, \dots$ Với mọi $\theta > 0$ khác, nghịch đảo tồn tại, và trong mặt phẳng nó là phép nhân với
$$ \frac{i\theta}{1 - e^{-i\theta}} = \frac{\theta}{2} \cot\frac{\theta}{2} + \frac{i\theta}{2} . $$
Ánh xạ $I + \frac{1}{2} A + cA^2$ là ánh xạ đồng nhất trên trục, và trong mặt phẳng nó là $1 + \frac{i\theta}{2} - c\theta^2$. Vậy
$$ \beta(A)^{-1} = I + \tfrac{1}{2} \hat{\mathbf{a}} + \frac{1}{\theta^2} \Big( 1 - \frac{\theta}{2} \cot\frac{\theta}{2} \Big) \hat{\mathbf{a}}^2 . $$
:::

::: solution exr:gexp-su2-singular
Các trị riêng của $\operatorname{ad} X$ là $0$, $i\theta$ và $-i\theta$, nên
$$ \det \beta(\operatorname{ad} X) = \beta(0) \beta(i\theta) \beta(-i\theta) = \frac{(1 - e^{-i\theta})(1 - e^{i\theta})}{\theta^2} = \frac{2 - 2\cos\theta}{\theta^2} = \Big( \frac{2}{\theta} \sin\frac{\theta}{2} \Big)^2 . $$
Tại $X = 0$, định thức là $1$. Vậy các điểm mà $\exp$ không phải là một vi phôi địa phương là các điểm có $\theta = 2\pi k$ và $k = 1, 2, \dots$

Tại một điểm như vậy, $\beta(\operatorname{ad} X)$ là ánh xạ đồng nhất trên $\mathbb{R}X$, và nó bằng $0$ trên mặt phẳng trực giao với $\mathbf{a}$. Vậy hạt nhân của $d\exp_X$ là mặt phẳng này, tức là mặt phẳng tiếp xúc của mặt cầu. Ảnh là đường thẳng sinh bởi $d(L_g) X$ với $g = \exp X = (-1)^k I$.

Ở gần $X$, ánh xạ không phải là đơn ánh: mỗi lân cận của $X$ chứa vô hạn điểm của mặt cầu, và tất cả chúng đi đến $g$.
:::

::: solution exr:gexp-closed-rn
Cho $V = \{ v \in \mathbb{R}^n : \mathbb{R}v \subseteq H \}$. Với $v, w \in V$, ta có $t(v + w) = tv + tw \in H$, nên $V$ là một không gian vectơ. Cho $v_1, \dots, v_p$ là một cơ sở của $V$, và cho $H' = H \cap V^\perp$. Viết $h \in H$ thành $v + w$ với $v \in V$ và $w \in V^\perp$. Khi đó $w = h - v \in H$, nên $H = V \oplus H'$.

*$H'$ rời rạc.* Nếu không, có $h_m \in H'$ với $h_m \ne 0$ và $h_m \to 0$. Chuyển qua một dãy con với $h_m/|h_m| \to u$, nên $|u| = 1$ và $u \in V^\perp$. Cho $t \in \mathbb{R}$, và cho $k_m$ là số nguyên lớn nhất với $k_m |h_m| \le t$. Khi đó $k_m |h_m| \to t$, nên $k_m h_m \to tu$. Tập $H'$ đóng, nên $tu \in H'$. Vì điều này đúng với mọi $t$, $u \in V$. Nhưng $V \cap V^\perp = \{0\}$, mâu thuẫn.

Theo @lem:gexp-discrete, $H' = \mathbb{Z} v_{p + 1} + \dots + \mathbb{Z} v_{p + q}$ với các vectơ độc lập của $V^\perp$. Cùng với $v_1, \dots, v_p$, chúng độc lập.
:::

::: solution exr:gexp-degree-four
Cho $B = [X, Y]$. Ta có $T_{1, 0} = 0$ và $T_{1, 1} = [Z_1, X + Y] = 0$. Với $n = 1$, điều này cho $2Z_2 = \frac{1}{2} [X - Y, X + Y] = B$. Với $n = 2$ cũng có $T_{2, 2} = 0$, nên
$$ 3Z_3 = \tfrac{1}{2} [X - Y, \tfrac{1}{2} B] , \qquad Z_3 = \tfrac{1}{12} [X - Y, B] = \tfrac{1}{12} \big( [X, [X, Y]] + [Y, [Y, X]] \big) . $$
Với $n = 3$, ta cần $T_{2, 3} = [Z_1, T_{1, 2}] + [Z_2, T_{1, 1}] + [Z_3, T_{1, 0}] = [X + Y, T_{1, 2}]$. Ở đây $T_{1, 2} = [Z_1, 0] + [Z_2, X + Y] = -\frac{1}{2} [X + Y, B]$. Với $b_2 = \frac{1}{12}$,
$$ 4Z_4 = \tfrac{1}{24} [X - Y, [X - Y, B]] - \tfrac{1}{24} [X + Y, [X + Y, B]] = -\tfrac{1}{12} \big( [X, [Y, B]] + [Y, [X, B]] \big) . $$
Theo đồng nhất thức Jacobi, $[X, [Y, B]] - [Y, [X, B]] = [[X, Y], B] = [B, B] = 0$. Vậy $4Z_4 = -\frac{1}{6} [Y, [X, B]]$, và $Z_4 = -\frac{1}{24} [Y, [X, [X, Y]]]$.
:::

::: solution exr:gexp-symmetric
Với $s$ nhỏ, cho $S(s) = \log\big( \exp(\frac{s}{2} X) \exp(sY) \exp(\frac{s}{2} X) \big)$. Hệ số của $s^n$ là phần bậc $n$. Nghịch đảo của tích là $\exp(-\frac{s}{2} X) \exp(-sY) \exp(-\frac{s}{2} X)$. Vậy $\exp S(-s) = \exp(-S(s))$. Vì $\exp$ là đơn ánh ở gần $0$, $S(-s) = -S(s)$. Vậy mọi lũy thừa chẵn của $s$ có hệ số $0$.

Cho $B = [X, Y]$. Theo @eq:gexp-low, $W = (\frac{1}{2} X) * Y$ có các phần
$$ W_1 = \tfrac{1}{2} X + Y , \qquad W_2 = \tfrac{1}{4} B , \qquad W_3 = \tfrac{1}{48} [X, B] - \tfrac{1}{24} [Y, B] . $$
Cho $V = \frac{1}{2} X$. Phần bậc $3$ của $W * V$ là
$$ W_3 + \tfrac{1}{2} [W_2, V] + \tfrac{1}{12} \big( [W_1, [W_1, V]] + [V, [V, W_1]] \big) . $$
Số hạng thứ hai là $-\frac{1}{16} [X, B]$. Vì $[W_1, V] = -\frac{1}{2} B$, số hạng thứ ba là $\frac{1}{12} [-\frac{1}{2} W_1 + \frac{1}{2} V, B] = -\frac{1}{24} [Y, B]$. Tổng là
$$ -\tfrac{1}{24} [X, [X, Y]] - \tfrac{1}{12} [Y, [X, Y]] . $$
:::

::: solution exr:gexp-unipotent
Đại số Lie $\mathfrak{n}$ gồm các ma trận tam giác trên chặt, và một tích của $n$ ma trận trong chúng bằng $0$. Vậy với $M \in \mathfrak{n}$ và $u = g - I$ có $g \in N$,
$$ \exp M = \sum_{k = 0}^{n - 1} \frac{M^k}{k!} , \qquad \log g = \sum_{k = 1}^{n - 1} \frac{(-1)^{k - 1}}{k} u^k . $$
Cả hai là các ánh xạ đa thức, từ $\mathfrak{n}$ đến $N$ và từ $N$ đến $\mathfrak{n}$. Các chuỗi lũy thừa hình thức của $e^z - 1$ và $\log(1 + w)$ là nghịch đảo của nhau. Vậy $\log \exp M = M$ và $\exp \log g = g$, vì mọi số hạng từ lũy thừa $n$ trở đi bằng $0$. Các ánh xạ đa thức trơn, nên $\exp$ là một vi phôi.

Cho $\mathfrak{h}$ là một đại số con và $X, Y \in \mathfrak{h}$. Đại số $\mathfrak{n}$ lũy linh, nên $\exp X \exp Y = \exp(X * Y)$ theo @prop:gexp-nilpotent. Ở đây $X * Y$ là một tổng hữu hạn các móc của $X$ và $Y$, nên nó nằm trong $\mathfrak{h}$. Ngoài ra $(\exp X)^{-1} = \exp(-X)$. Vậy $\exp \mathfrak{h}$ là một nhóm con. Không gian con $\mathfrak{h}$ đóng trong $\mathfrak{n}$, và $\exp$ là một phép đồng phôi, nên $\exp \mathfrak{h}$ đóng trong $N$.
:::

::: solution exr:gexp-borel
*Trường hợp $G = \mathbb{R}$.* Cho $V$ là một lân cận của $e$ trong $H$. Do tính liên tục của $(g, h) \mapsto gh^{-1}$, có một lân cận mở $V_0$ của $e$ với $V_0 V_0^{-1} \subseteq V$. Tôpô của $H$ có một cơ sở đếm được, nên một họ đếm được các tịnh tiến $V_0 h$ phủ $H$, chẳng hạn $V_0 h_1, V_0 h_2, \dots$ Các tập $B_m = F^{-1}(V_0 h_m)$ là các tập Borel và phủ $\mathbb{R}$. Vậy một trong chúng có độ đo Lebesgue dương. Với $s, t \in B_m$,
$$ F(s - t) = F(s) F(t)^{-1} \in V_0 h_m h_m^{-1} V_0^{-1} \subseteq V . $$
Theo @exr:omeas-steinhaus, các hiệu $s - t$ chứa một khoảng quanh $0$. Vậy $F$ liên tục tại $0$. Vì $F(t_0 + t) = F(t_0) F(t)$, nó liên tục ở mọi nơi.

*Trường hợp tổng quát.* Cho $E_1, \dots, E_n$ là một cơ sở của $\mathfrak{g}$. Ánh xạ $t \mapsto F(\exp tE_i)$ đo được Borel, vì là hợp của một ánh xạ liên tục và một ánh xạ đo được Borel. Nó là một đồng cấu, nên nó liên tục theo trường hợp thứ nhất. Theo Bước 2 của chứng minh của @thm:gexp-continuous-smooth, nó là $\exp(tY_i)$. Bước 3 của chứng minh đó chỉ dùng điều này, và nó cho thấy rằng $F$ trơn.
:::

::: solution exr:gexp-sl2c
*Không phải là toàn ánh.* Cho $g = -(I + E)$ với $E = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Vết của nó là $-2$. Giả sử rằng $g = e^X$ với $\operatorname{tr} X = 0$. Theo định lý Cayley-Hamilton, $X^2 = \mu^2 I$ với một $\mu \in \mathbb{C}$ nào đó. Nếu $\mu = 0$ thì $e^X = I + X$ có vết $2$. Vậy $\mu \ne 0$, và chuỗi cho $e^X = \cosh\mu \, I + \frac{\sinh\mu}{\mu} X$. Vết cho $\cosh\mu = -1$. Khi đó $\sinh^2\mu = \cosh^2\mu - 1 = 0$, nên $e^X = -I \ne g$.

*Toàn ánh sau khi lấy thương.* Cho $g \in SL(2, \mathbb{C})$. Nếu $g$ chéo hóa được thì $g = P \operatorname{diag}(z, 1/z) P^{-1}$. Chọn $\mu$ với $e^\mu = z$. Khi đó $g = \exp\big( P \operatorname{diag}(\mu, -\mu) P^{-1} \big)$. Nếu $g$ không chéo hóa được thì hai trị riêng của nó bằng nhau, nên cả hai là $1$ hoặc cả hai là $-1$. Khi đó $g = \pm(I + N)$ với $N^2 = 0$ và $\operatorname{tr} N = 0$. Ở đây $I + N = e^N$, nên lớp của $g$ là lớp của $e^N$.
:::

::: solution exr:gexp-goldberg
*Hàm sinh.* Với một số $t$, cho
$$ \Gamma(z) = \frac{e^z - 1}{1 + t(e^z - 1)} = \sum_{s \ge 1} \gamma_s(t) z^s . $$
Hệ số thứ nhất là $1$. Một phép tính trực tiếp cho $\frac{\partial\Gamma}{\partial t} = -\Gamma^2$ và
$$ \frac{\partial\Gamma}{\partial z} = \frac{e^z}{(1 + t(e^z - 1))^2} = (1 - t\Gamma)\big( 1 + (1 - t)\Gamma \big) = 1 + (1 - 2t)\Gamma - t(1 - t)\Gamma^2 = 1 + \frac{\partial}{\partial t} \big( t(1 - t)\Gamma \big) . $$
Các hệ số của $z^{s - 1}$ với $s \ge 2$ cho $s\gamma_s = \frac{d}{dt} \big( t(1 - t)\gamma_{s - 1} \big)$. Vậy đó là các $\gamma_s$ của bài tập.

*Nghịch đảo của $1 + tu$.* Cho $u = e^x e^y - 1$, $p = \Gamma(x)$ và $q = \Gamma(y)$. Khi đó $(1 - tp)^{-1} = 1 + t(e^x - 1)$ và $(1 - tp)^{-1} p = e^x - 1$, và điều tương tự đúng với $q$ và $y$. Vậy
$$ (1 - tp)^{-1} \big( 1 - t(t - 1) pq \big) (1 - tq)^{-1} = (1 - t + te^x)(1 - t + te^y) - t(t - 1)(e^x - 1)(e^y - 1) . $$
Vế phải là $1 - t + te^x e^y = 1 + tu$. Ta lấy nghịch đảo và được
$$ \frac{u}{1 + tu} = \frac{1}{t} \big( 1 - (1 + tu)^{-1} \big) = \frac{1}{t} \Big( 1 - (1 - tq) \sum_{k \ge 0} t^k (t - 1)^k (pq)^k (1 - tp) \Big) . $$

*Các hệ số.* Tích $(pq)^k$ với $k \ge 1$ có hệ số $-t^{k - 1}(t - 1)^k = a_{2k}$. Các tích $(pq)^k p$ và $q(pq)^k$ đều có $t^k(t - 1)^k = a_{2k + 1}$. Tích $(qp)^k$ với $k \ge 1$ có $-t^k(t - 1)^{k - 1}$. Bây giờ thay $p = \sum \gamma_s x^s$ và $q = \sum \gamma_s y^s$ vào. Một từ $w$ bắt đầu bằng $x$ và có $m$ khối chỉ đến từ tích $pqp\cdots$ có $m$ thừa số. Hệ số của nó ở đó là $\gamma_{s_1} \cdots \gamma_{s_m}$. Lấy tích phân theo $t$.

*Các từ bắt đầu bằng $y$.* Với $m$ lẻ, không có gì thay đổi. Với $m = 2k$, thừa số $a_{2k}$ được thay bằng $-t^k(t - 1)^{k - 1}$. Ở đây phép thế $t \mapsto 1 - t$ có ích. Từ $\frac{e^z - 1}{1 + (1 - t)(e^z - 1)} = -\frac{e^{-z} - 1}{1 + t(e^{-z} - 1)}$, ta được $\gamma_s(1 - t) = (-1)^{s - 1} \gamma_s(t)$. Cho $n$ là số chữ cái. Phép thế nhân tích của các $\gamma_{s_i}$ với $(-1)^{n - m}$, tức là $(-1)^n$ với $m = 2k$, và nó biến $-t^k(t - 1)^{k - 1}$ thành $-a_{2k}$. Vậy hệ số bằng $(-1)^{n - 1}$ nhân với hệ số của từ có $x$ và $y$ đổi chỗ cho nhau.

*Các ví dụ.* Ta có $\gamma_2 = \frac{1}{2} - t$. Vậy
$$ c_{xy} = \int_0^1 (1 - t) \, dt = \tfrac{1}{2} , \qquad c_{xxy} = \int_0^1 (1 - t)(\tfrac{1}{2} - t) \, dt = \tfrac{1}{12} , $$
$$ c_{xyx} = \int_0^1 t(t - 1) \, dt = -\tfrac{1}{6} , \qquad c_{xyxy} = -\int_0^1 t(t - 1)^2 \, dt = -\tfrac{1}{12} . $$
:::

::: solution exr:gexp-zassenhaus
*Lân cận.* Chọn một chuẩn trên $\mathfrak{g}$. Cho $c(X, Y)$ là lôgarit của hoán tử $\exp X \exp Y \exp(-X) \exp(-Y)$. Nó xác định và trơn với $|X|, |Y| \le \varepsilon_0$, với một $\varepsilon_0 > 0$ nào đó. Vì $c(X, 0) = c(0, Y) = 0$,
$$ c(X, Y) = \int_0^1 \!\! \int_0^1 \frac{\partial^2}{\partial s \, \partial t} \, c(sX, tY) \, ds \, dt , \qquad |c(X, Y)| \le K |X| |Y| $$
với một hằng số $K$. Chọn $\varepsilon \le \varepsilon_0$ với $K\varepsilon \le \frac{1}{2}$ và nhỏ đến mức $\exp$ là một phép đồng phôi từ quả cầu đóng bán kính $\varepsilon$ lên ảnh của nó, và ánh xạ quả cầu mở $B_\varepsilon$ lên một tập mở. Cho $U = \exp B_\varepsilon$, và viết $|g| = |X|$ với $g = \exp X \in U$. Khi đó với $g, h \in U$, hoán tử $[g, h]$ nằm trong $U$, và $|[g, h]| \le \frac{1}{2} |h|$.

*Hữu hạn phần tử.* Cho $\Gamma$ rời rạc và được sinh bởi các phần tử của $U$, và cho $S = \Gamma \cap U$. Nếu $S$ vô hạn thì các phần tử của nó sẽ tích tụ tại một điểm của tập compact $\exp \overline{B_\varepsilon}$. Khi đó sẽ có $g \ne h$ trong $S$ với $g^{-1} h$ gần $e$ tùy ý, trái với tính rời rạc. Vậy $S$ hữu hạn. Hoán tử của hai phần tử của $S$ nằm trong $S$.

*Các hoán tử dài.* Cho $S_1 = S$ và $S_{i + 1} = \{ [g, h] : g \in S, h \in S_i \}$. Từ $S_2 \subseteq S_1$, ta được $S_{i + 1} \subseteq S_i$ theo quy nạp. Các phần tử của $S_{i + 1}$ có độ dài nhiều nhất là $2^{-i} \varepsilon$. Vì $S$ hữu hạn, có một $c$ với $S_{c + 1} = \{e\}$.

*Một dãy tâm.* Cho $\Gamma_i$ là nhóm con sinh bởi $S_i$. Vậy $\Gamma_1 = \Gamma$, $\Gamma_{i + 1} \subseteq \Gamma_i$ và $\Gamma_{c + 1} = \{e\}$. Ta khẳng định rằng $\Gamma_i$ chuẩn tắc và $[\Gamma, \Gamma_i] \subseteq \Gamma_{i + 1}$ với $i \le c$. Đi xuống từ $i = c$, và giả sử rằng $\Gamma_{i + 1}$ chuẩn tắc trong $\Gamma$. Trong $\Gamma/\Gamma_{i + 1}$, các ảnh của $S_i$ giao hoán với các ảnh của $S$, vì $[g, h] \in S_{i + 1}$ với $g \in S$ và $h \in S_i$. Tập $S$ sinh ra $\Gamma$, nên ảnh của $\Gamma_i$ nằm trong tâm của $\Gamma/\Gamma_{i + 1}$. Đó là khẳng định cho $i$. Vậy $\Gamma_1 \supseteq \Gamma_2 \supseteq \dots \supseteq \Gamma_{c + 1} = \{e\}$ là một dãy tâm, và $\Gamma$ lũy linh (@def:solv-nilpotent).
:::

::: solution exr:gexp-radius
*Ước lượng.* Hệ thức truy hồi @eq:gexp-recursion cho $Z_n(1)$ với $n \le 60$. Số nhỏ nhất trong các số $|Z_n(1)|^{-1/n}$ là $3.316$ với $10 \le n \le 20$, là $3.488$ với $20 \le n \le 40$, và là $3.573$ với $40 \le n \le 60$. Chúng tăng chậm, nên bán kính hội tụ lớn hơn $3.57$ một chút.

*Giá trị chính xác.* Theo @eq:gexp-quaternion, tích có góc $2\arccos c$ với $c = \cos^2\frac{\theta}{2} = \frac{1}{2} (1 + \cos\theta)$. Ba số hạng cuối là $\frac{1}{2} \sin\theta$, $\frac{1}{2} \sin\theta$ và $\frac{1}{2} (1 - \cos\theta)$, và độ dài của vectơ này là $\sqrt{1 - c^2}$. Vậy vectơ quay là
$$ h(c) \, \big( \tfrac{1}{2} \sin\theta, \; \tfrac{1}{2} \sin\theta, \; \tfrac{1}{2} (1 - \cos\theta) \big) , \qquad h(c) = \frac{2\arccos c}{\sqrt{1 - c^2}} . $$
Với $c = \cos w$, ta có $h = 2w/\sin w$, một hàm chẵn theo $w$ và giải tích với $|\operatorname{Re} w| < \pi$. Vậy $h$ là một hàm giải tích của $c$ trên $\mathbb{C}$ bỏ đi tia $(-\infty, -1]$, và $|h| \to \infty$ khi $c \to -1$.

Số $c$ nằm trên tia đúng khi $\cos\theta \le -3$. Với $\theta$ phức, điều này có nghĩa là $\theta = (2k + 1)\pi \pm i\tau$ với $\cosh\tau \ge 3$. Các điểm như vậy gần $0$ nhất là $\pm\pi \pm i \operatorname{arcosh} 3$. Vậy vectơ quay giải tích trong đĩa quanh $0$ đến bán kính
$$ \rho = \sqrt{\pi^2 + (\operatorname{arcosh} 3)^2} = 3.6023 , $$
và chuỗi lũy thừa của nó hội tụ ở đó. Với $\theta$ nhỏ, nó là chuỗi $\sum Z_n(\theta)$. Tại $\theta = \pi + i \operatorname{arcosh} 3$, ta có $c = -1$ và $\frac{1}{2} (1 - \cos\theta) = 2$, nên tọa độ thứ ba không bị chặn ở gần điểm này. Vậy bán kính đúng bằng $\rho$, tức là $206.4^\circ$. Nó lớn hơn nhiều so với cận $\frac{1}{2} \ln 2$ của @thm:gexp-dynkin, tức là $19.9^\circ$.

*Các phép xoay góc $0.3$ và $0.4$.* Thay các góc bằng $0.3s$ và $0.4s$. Khi đó $c(s) = \cos(0.15s) \cos(0.2s)$, và với $|s| \le 1$ ta có $|c(s) - 1| \le \cosh 0.15 \cosh 0.2 - 1 < 0.04$. Điều này cũng đúng với $0.05$ trên một đĩa lớn hơn một chút. Vậy $c(s)$ ở xa tia, vectơ quay giải tích ở đó, và chuỗi hội tụ tại $s = 1$.
:::

::: solution exr:gexp-lean
Với các ma trận giao hoán, định lý nhị thức đúng, nên
$$ \sum_{m \ge 0} \frac{(A + B)^m}{m!} = \sum_{m \ge 0} \sum_{k = 0}^{m} \frac{A^k}{k!} \frac{B^{m - k}}{(m - k)!} = e^A e^B . $$
Chuỗi kép hội tụ tuyệt đối, nên thứ tự các số hạng của nó là tùy ý. Trong Mathlib, đó là một định lý.

```lean
import Mathlib.Analysis.Normed.Algebra.MatrixExponential

open Matrix NormedSpace

theorem exp_add_of_commuting {n : Type*} [Fintype n] [DecidableEq n]
    (A B : Matrix n n ℂ) (h : A * B = B * A) :
    exp (A + B) = exp A * exp B :=
  Matrix.exp_add_of_commute A B h
```

Giả thiết `h` là một hạng tử có kiểu `Commute A B`. Tệp đã được kiểm tra với Mathlib.
:::
