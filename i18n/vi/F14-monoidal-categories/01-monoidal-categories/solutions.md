---
title: Lời giải
source: content/F14-monoidal-categories/01-monoidal-categories/solutions.md
source_hash: "9e478ee9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mnct-opening
1. Năm tích là $((ab)c)d$, $(a(bc))d$, $(ab)(cd)$, $a((bc)d)$ và $a(b(cd))$. Bằng một bước, bạn tới $(a(bc))d$ và $(ab)(cd)$.
2. $p_6 = 1 \cdot 14 + 1 \cdot 5 + 2 \cdot 2 + 5 \cdot 1 + 14 \cdot 1 = 42$.
3. Đường ngắn có thừa số $c^2$ và đường dài có thừa số $c^3$. Hai thừa số này bằng nhau khi $c = 0$ và khi $c = 1$. Với $c = 0$, ánh xạ $c \alpha$ không phải là một đẳng cấu, nên chỉ còn lại chính $\alpha$.
:::

::: answer chk:mnct-examples
1. Có hai tập con của $I \times I$: quan hệ rỗng $\varnothing$ và quan hệ đồng nhất $\{(\ast, \ast)\}$. Hợp thành là quan hệ đồng nhất chỉ khi cả hai quan hệ đều là quan hệ đồng nhất; nếu không, nó là $\varnothing$.
2. Phần bậc $0$ là $V_0 \otimes V_0 \oplus V_1 \otimes V_1$ với số chiều $4 + 1 = 5$. Phần bậc $1$ là $V_0 \otimes V_1 \oplus V_1 \otimes V_0$ với số chiều $2 + 2 = 4$.
3. Đồng cấu $g \mapsto \chi(g) \psi(g)$, vì $g(v \otimes w) = \chi(g) v \otimes \psi(g) w$.
:::

::: answer chk:mnct-unit
1. Khi ta giản ước $\alpha_{X, I \otimes A, B} \circ (\alpha_{X, I, A} \otimes 1_B)$ ở bên phải của cả hai vế.
2. Ánh xạ duy nhất, $\ast \mapsto 0$.
3. Cả hai phía của tam giác gửi $(v \otimes c) \otimes w$ tới $2c \, v \otimes w$. Điều kiện $\lambda'(u(c) \otimes v) = cv$ nói rằng $2 u(c) = c$, nên $u(c) = c/2$.
:::

::: answer chk:mnct-scalars
1. Ở luật đơn vị phải $s \star 1_I = s$. Tính tự nhiên của $\rho$ cho luật này với $\rho_I$, còn tích $\star$ được định nghĩa bằng $\lambda_I$.
2. Cho $a \cdot b = ab$, và cho $a \star b = 1$ nếu $a = b$ và $0$ trong trường hợp khác. Cả hai có đơn vị $1$. Ta có $(0 \star 0) \cdot (0 \star 1) = 1 \cdot 0 = 0$, nhưng $(0 \cdot 0) \star (0 \cdot 1) = 0 \star 0 = 1$.
3. Tâm của vành ma trận là tập các ma trận vô hướng, nên $\operatorname{End}(I) \cong K$ theo @prop:mnct-center.
:::

::: answer chk:mnct-functors
1. Nó không mạnh, vì $4mn \neq 2mn$ với $m, n \ge 1$. Nó là lỏng với $\varphi((v, v') \otimes (w, w')) = (v \otimes w, v' \otimes w')$ và $\varphi_0(c) = (c, c)$. Trong mỗi thành phần, @eq:mnct-lax-assoc và @eq:mnct-lax-unit là các đẳng thức của hàm tử đồng nhất.
2. Một cấu xạ $K \to V$ giữ các bậc, và $K$ có bậc $1$. Vậy một điểm là một vectơ của $V_1$, trong đó $1$ là phần tử trung hòa của $G$.
3. Một cặp gồm phần tử $u = \sum_x u_x e_x$ của $K^{(X)}$ và phần tử $v = \sum_y v_y e_y$ của $K^{(Y)}$ đi tới $u \otimes v$ rồi tới $\sum_{x, y} u_x v_y \, e_{(x, y)}$.
:::

::: answer chk:mnct-equivalence
1. Không. Hàm tử không gian vectơ tự do là mạnh, còn liên hợp phải của nó, hàm tử quên tới các tập hợp, chỉ là lỏng. Ánh xạ $U(V) \times U(W) \to U(V \otimes W)$ không là song ánh với $V = W = K$, vì $(0, 0)$ và $(0, 1)$ có cùng một ảnh.
2. Theo @thm:adj-adjoint-equivalence, ta có thể chọn $\eta$ và $\varepsilon$ sao cho $G$ là một tựa nghịch đảo liên hợp. Theo @thm:mnct-equivalence, nó có một cấu trúc monoidal mạnh, và vì là một tựa nghịch đảo, nó là một tương đương phạm trù.
3. Ở đây $(f \boxtimes 1)(2i + k) = 2 f(i) + k$, nên $0, 1, 2, 3$ đi tới $2, 3, 0, 1$.
:::

::: answer chk:mnct-cocycle
1. Phương trình là $\omega(1, 1, 1) \, \omega(0, 0, 1) \, \omega(0, 1, 1) = \omega(0, 1, 0) \, \omega(1, 1, 1)$, tức là $(-1) \cdot 1 \cdot 1 = 1 \cdot (-1)$.
2. Khi đó $-1 = 1$, nên $\omega$ là hằng số $1$. Đây là $\partial \beta$ với $\beta = 1$.
3. Phương trình nói rằng $(-1)^3 = (-1)^2$. Vậy nó là một đối chu trình chỉ khi $K$ có đặc số $2$. Đây là ánh xạ $-\alpha$ của @sec:mnct-opening.
:::

## Bài tập

::: solution exr:mnct-pentagon-sets
Đường ngắn là $(((x, y), z), t) \mapsto ((x, y), (z, t)) \mapsto (x, (y, (z, t)))$. Đường dài là $(((x, y), z), t) \mapsto ((x, (y, z)), t) \mapsto (x, ((y, z), t)) \mapsto (x, (y, (z, t)))$. Với tam giác, $\alpha$ rồi $1 \times \lambda$ cho $((x, \ast), y) \mapsto (x, (\ast, y)) \mapsto (x, y)$, và $\rho \times 1$ cho $(x, y)$ ngay.
:::

::: solution exr:mnct-rho-unit
Tính tự nhiên của $\rho$ đối với cấu xạ $\rho_A \colon A \otimes I \to A$ nói rằng $\rho_A \circ \rho_{A \otimes I} = \rho_A \circ (\rho_A \otimes 1_I)$. Vì $\rho_A$ là một đẳng cấu, ta có thể giản ước nó. Đẳng thức thứ hai cũng như vậy với $\lambda_A$. Ta chỉ cần $\rho$ và $\lambda$ là các đẳng cấu tự nhiên, và không cần ngũ giác hay tam giác.
:::

::: solution exr:mnct-end-unit
Với tích của các tập hợp, có một ánh xạ $\{\ast\} \to \{\ast\}$, và với hợp rời, có một ánh xạ $\varnothing \to \varnothing$. Với các $K$-không gian, mỗi ánh xạ tuyến tính $K \to K$ là phép nhân với một phần tử của $K$. Với các không gian phân bậc, vật đơn vị là $K$ ở bậc $1$, và mọi ánh xạ này giữ bậc. Vậy các số là $1$, $1$, $q$ và $q$.
:::

::: solution exr:mnct-power-set
1. Cả hai vế của @eq:mnct-lax-assoc gửi $((S, T), U)$ tới $S \times (T \times U)$, vì ảnh của $(S \times T) \times U$ qua $\alpha$ là tập này. Với vật đơn vị, $(\ast, S) \mapsto \{\ast\} \times S$, và ảnh của nó qua $\lambda$ là $S$. Đẳng thức cho $\rho$ tương tự.
2. Trong một hàm tử mạnh, $\varphi_0$ là một song ánh từ $\{\ast\}$ tới $P(\{\ast\})$. Nhưng tập này có hai phần tử $\varnothing$ và $\{\ast\}$.
3. Nếu $S$ và $T$ khác rỗng, các hình chiếu của $S \times T$ là $S$ và $T$, nên kết quả là $(S, T)$. Nếu một trong hai tập rỗng, thì $S \times T = \varnothing$ và kết quả là $(\varnothing, \varnothing)$.
:::

::: solution exr:mnct-topological-group
1. Cho $H$ là một phép đồng luân của các vòng lặp từ $f$ tới $f'$ và $H'$ là một phép đồng luân từ $g$ tới $g'$. Tích của $G$ liên tục và $ee = e$. Vậy $(t, s) \mapsto H(t, s) H'(t, s)$ là một phép đồng luân của các vòng lặp từ $t \mapsto f(t) g(t)$ tới $t \mapsto f'(t) g'(t)$. Vòng lặp hằng $c_e$ thỏa mãn $f(t) e = f(t) = e f(t)$, nên $[c_e]$ là một đơn vị của $\star$. Với tích của các vòng lặp, nó là đơn vị của nhóm $\pi_1(G, e)$.
2. Các vòng lặp $t \mapsto f(t) g(t)$ và $t \mapsto f'(t) g'(t)$, đi vòng này rồi vòng kia, là vòng lặp
$$ t \mapsto \begin{cases} f(2t) \, g(2t) & \text{nếu } t \le 1/2 , \\ f'(2t - 1) \, g'(2t - 1) & \text{nếu } t \ge 1/2 . \end{cases} $$
Đây cũng là tích từng điểm của $f * f'$ và $g * g'$. Vậy @eq:mnct-two-products đúng, và định lý nói rằng hai tích bằng nhau và giao hoán.
3. Chỉ cần tích liên tục và $e$ là một đơn vị hai phía. Luật kết hợp và các nghịch đảo không cần đến.
:::

::: solution exr:mnct-invariants
Một cấu xạ $f \colon V \to W$ gửi $V^G$ vào $W^G$, vì $g f(v) = f(gv) = f(v)$. Vậy ta có một hàm tử. Với $v \in V^G$ và $w \in W^G$, ta có $g(v \otimes w) = v \otimes w$, nên phép bao hàm $V^G \otimes W^G \to V \otimes W$ có ảnh nằm trong $(V \otimes W)^G$. Đây là $\varphi_{V, W}$. Nó là đơn ánh, vì một cơ sở của $V^G$ và một cơ sở của $W^G$ mở rộng được thành các cơ sở của $V$ và $W$. Ánh xạ $\varphi_0 \colon K \to K^G = K$ là phép đồng nhất. Mọi ánh xạ là thu hẹp của các ánh xạ của không gian vectơ, nên @eq:mnct-lax-assoc và @eq:mnct-lax-unit đúng.

Với số chiều $1$, không gian $V^G$ là $V$ nếu $\chi = 1$, và là $0$ trong trường hợp khác. Vậy $V^G \otimes W^G$ có số chiều $1$ khi và chỉ khi $\chi = \psi = 1$, và $(V \otimes W)^G$ có số chiều $1$ khi và chỉ khi $\chi \psi = 1$. Ánh xạ $\varphi_{V, W}$ là một đẳng cấu trừ trường hợp $\chi \psi = 1$ với $\chi \neq 1$.
:::

::: solution exr:mnct-graded-characters
Cho $\theta$ là một phép biến đổi tự nhiên từ hàm tử đồng nhất tới chính nó. Trên $K_a$, nó là một vô hướng $\chi(a) \in K$. Với một vectơ $v \in V_a$, lấy cấu xạ $K_a \to V$, $1 \mapsto v$. Theo tính tự nhiên, $\theta_V(v) = \chi(a) v$. Ngược lại, với mỗi ánh xạ $\chi \colon G \to K$, công thức này định nghĩa một phép biến đổi tự nhiên. Đẳng thức thứ nhất của @eq:mnct-transformation nói rằng $\theta_{V \otimes W} = \theta_V \otimes \theta_W$. Trên $K_a \otimes K_b$, đây là $\chi(ab) = \chi(a) \chi(b)$, và điều này là đủ cho mọi $V$ và $W$. Đẳng thức thứ hai nói rằng $\chi(1) = 1$. Vậy $\chi(a) \chi(a^{-1}) = 1$, và $\chi$ là một đồng cấu tới $K^\times$.

Với $\mathbb{Z}/2$, ta cần $\chi(1)^2 = 1$, nên $\chi(1) = \pm 1$. Đây là hai phép biến đổi, và chỉ là một phép nếu $K$ có đặc số $2$.
:::

::: solution exr:mnct-one-object
1. Nếu có một cấu trúc monoidal, thì vật đơn vị là $\ast$ và $\operatorname{End}(\ast) = M$ giao hoán theo @cor:mnct-scalars. Ngược lại, cho $M$ giao hoán, và cho $m \otimes n = mn$. Luật hoán đổi nói rằng $(m' m)(n' n) = (m' n')(m n)$, và điều này đúng. Với $\alpha = \lambda = \rho = 1$, mọi tiên đề đều đúng.
2. Cho $a$ là phần tử $\alpha$. Khi đó $1 \otimes a = a = a \otimes 1$, nên ngũ giác nói rằng $a^3 = a^2$. Vì $a$ khả nghịch, $a = 1$. Tam giác nói rằng $\lambda = \rho$. Với một phần tử khả nghịch $u$, các ánh xạ $\lambda = \rho = u$ là tự nhiên, vì $M$ giao hoán, và tam giác đúng.
:::

::: solution exr:mnct-equivalence-compose
Cho $F$ và $F'$ là các tương đương monoidal với các tựa nghịch đảo $G$ và $G'$. Theo @prop:mnct-compose, $F' \circ F$ là monoidal mạnh. Nó là một tương đương với tựa nghịch đảo $G \circ G'$, vì $G G' F' F \cong G F \cong 1$ và $F' F G G' \cong F' G' \cong 1$. Hàm tử đồng nhất là một tương đương monoidal, nên quan hệ này có tính phản xạ. Nó đối xứng theo @thm:mnct-equivalence và bắc cầu theo phần thứ nhất.
:::

::: solution exr:mnct-identity-endomorphisms
1. Theo @prop:mnct-center, chúng là các phần tử của tâm. Tâm là $\mathbb{Z}$ khi vành là $\mathbb{Z}$, và là tập các ma trận vô hướng, một bản sao của $K$, khi vành là $M_n(K)$. Một phần tử $\sum_g x_g g$ của $K[S_3]$ thuộc tâm khi và chỉ khi $x_g$ không đổi trên các lớp liên hợp. Nhóm $S_3$ có $3$ lớp, nên tâm có số chiều $3$.
2. Cho $\theta$ là tự nhiên. Một tự đồng cấu của $\mathbb{Z}/n$ là phép nhân với một $c_n \in \mathbb{Z}/n$ nào đó. Tính tự nhiên đối với ánh xạ thương $\mathbb{Z}/n \to \mathbb{Z}/m$ cho điều kiện về $c_n$ và $c_m$. Nếu $x \in A$ có cấp $n$, đồng cấu $\mathbb{Z}/n \to A$, $1 \mapsto x$, cho $\theta_A(x) = c_n x$. Vậy $\theta$ được xác định bởi họ này. Ngược lại, cho trước một họ, và đặt $\theta_A(x) = c_n x$ với một $n$ bất kỳ có $nx = 0$. Theo điều kiện, giá trị này không phụ thuộc vào $n$. Với $x, y \in A$ và $n = \lvert A \rvert$, ta được $\theta_A(x + y) = \theta_A(x) + \theta_A(y)$, và $\theta$ giao hoán với các đồng cấu.

Với $n = 2^k m$ trong đó $m$ lẻ, cho $c_n$ là lớp có $c_n \equiv 0 \pmod{2^k}$ và $c_n \equiv 1 \pmod m$. Các lớp này thỏa mãn điều kiện. Nếu một số nguyên $c$ cho họ này, nó sẽ chia hết cho mọi lũy thừa của $2$, nên $c = 0$. Nhưng $c \equiv 1 \pmod 3$. Phép biến đổi này là phép chiếu của một nhóm abel hữu hạn lên phần cấp lẻ của nó.
:::

::: solution exr:mnct-normalize
1. Ta thay @eq:mnct-coboundary vào vế trái $\partial \beta(b, c, d) \, \partial \beta(a, bc, d) \, \partial \beta(a, b, c)$ của @eq:mnct-cocycle. Các thừa số $\beta(bc, d)$, $\beta(b, c)$ và $\beta(a, bc)$ triệt tiêu, và kết quả là
$$ \frac{\beta(c, d) \, \beta(b, cd) \, \beta(a, bcd)}{\beta(abc, d) \, \beta(ab, c) \, \beta(a, b)} . $$
Trong vế phải $\partial \beta(a, b, cd) \, \partial \beta(ab, c, d)$, thừa số $\beta(ab, cd)$ triệt tiêu, và kết quả cũng như vậy.
2. Với $a = b = c = d = 1$, phương trình @eq:mnct-cocycle nói rằng $\omega(1, 1, 1)^3 = \omega(1, 1, 1)^2$.
3. Ta có $\partial \beta(a, 1, b) = \beta(1, b)/\beta(a, 1)$. Cho $\beta(a, 1) = \omega(a, 1, 1)$ và $\beta(1, b) = \omega(1, 1, b)^{-1}$, và $\beta(a, b) = 1$ nếu $a \neq 1$ và $b \neq 1$. Với $a = b = 1$, hai quy tắc cho cùng một giá trị theo phần 2. Từ phương trình ứng với $(a, 1, 1, b)$, ta được $\omega(a, 1, b) = \omega(a, 1, 1) \, \omega(1, 1, b)$. Vậy $\omega(a, 1, b) \, \partial \beta(a, 1, b) = 1$. Theo phần 1, $\omega \cdot \partial \beta$ là một đối chu trình, và nó là chuẩn hóa.
:::

::: solution exr:mnct-z3
1. Vì $\zeta^n = 1$, ta có thể thay $a$ bằng bất kỳ số nào trong cùng lớp modulo $n$. Vậy vế trái của @eq:mnct-cocycle chia cho vế phải là $\zeta^x$ với
$$ x = b \kappa(c, d) + a \kappa([b + c], d) + a \kappa(b, c) - a \kappa(b, [c + d]) - (a + b) \kappa(c, d) . $$
Các số hạng có thừa số $b$ ở đầu triệt tiêu. Phần còn lại là $a$ nhân với
$$ \kappa([b + c], d) + \kappa(b, c) - \kappa(b, [c + d]) - \kappa(c, d) . $$
Biểu thức này bằng $0$, vì $\kappa([b + c], d) + \kappa(b, c)$ và $\kappa(b, [c + d]) + \kappa(c, d)$ đều bằng $(b + c + d - [b + c + d])/n$. Đối chu trình là chuẩn hóa, vì $\kappa(0, c) = 0$.
2. Theo @eq:mnct-coboundary,
$$ N(\partial \beta) = \prod_{j} \frac{\beta(j, 1) \, \beta(1, j + 1)}{\beta(1 + j, 1) \, \beta(1, j)} = 1 , $$
vì $j + 1$ chạy qua $\mathbb{Z}/n$ khi $j$ chạy qua nó. Trong $N(\omega_\zeta)$, chỉ thừa số với $j = n - 1$ có thể khác $1$, và nó là $\zeta^{\kappa(n - 1, 1)} = \zeta$.
3. Theo @prop:mnct-coboundary, hàm tử này tồn tại khi và chỉ khi $\omega_\xi/\omega_\zeta$ là một đối bờ. Thương này là $\omega_{\xi/\zeta}$. Nếu nó là một đối bờ, thì $1 = N(\omega_{\xi/\zeta}) = \xi/\zeta$ theo phần 2.
:::

::: solution exr:mnct-cyclic-classes
Phương trình @eq:mnct-cocycle cho $(a, b, j, 1)$ là $\omega(b, j, 1) \, \omega(a, b + j, 1) \, \omega(a, b, j) = \omega(a, b, j + 1) \, \omega(a + b, j, 1)$. Ta nhân trên mọi $j \in \mathbb{Z}/n$. Tích của các $\omega(a, b, j)$ và tích của các $\omega(a, b, j + 1)$ triệt tiêu, và ta được $F(b) F(a) = F(a + b)$. Vậy $F$ là một đồng cấu, và $N(\omega) = F(1)$ thỏa mãn $N(\omega)^n = 1$. Ánh xạ $N$ có tính nhân, và nó bằng $1$ trên các đối bờ theo @exr:mnct-z3. Vậy nó được xác định trên các lớp. Theo cùng bài tập đó, nó nhận tất cả $n$ căn của đơn vị làm giá trị.

Còn phải chứng minh rằng $\omega$ là một đối bờ nếu $N(\omega) = 1$. Theo @exr:mnct-normalize, ta có thể lấy $\omega$ là chuẩn hóa. Các đối bờ không làm thay đổi $N$. Vì $F(1) = 1$, ta có $F(a) = 1$ với mọi $a$. Với $0 \le b < n$, cho $\beta(a, b) = \prod_{j = 0}^{b - 1} \omega(a, j, 1)$. Khi đó $\beta(a, b + 1) = \omega(a, b, 1) \, \beta(a, b)$ với mọi $b \in \mathbb{Z}/n$; với $b = n - 1$, điều này dùng $F(a) = 1$. Ngoài ra $\beta(a, 1) = \omega(a, 0, 1) = 1$. Vậy $\partial \beta(a, b, 1) = \beta(a, b + 1)/\beta(a, b) = \omega(a, b, 1)$. Đối chu trình $\omega' = \omega/\partial \beta$ có $\omega'(a, b, 1) = 1$ với mọi $a$ và $b$. Phương trình cho $(a, b, c, 1)$ bây giờ nói rằng $\omega'(a, b, c) = \omega'(a, b, c + 1)$. Vậy $\omega'(a, b, c) = \omega'(a, b, 1) = 1$, và $\omega = \partial \beta$.
:::

::: solution exr:mnct-compute-z4
1. `Pentagon(Cyclic(4), Carry(4, k), 4)` trả về true với mỗi $k$, và `Invariant(4, Carry(4, k), 4)` là $k$. Theo @exr:mnct-z3, bốn đối chu trình thuộc bốn lớp khác nhau.
2. Có đúng $11$ phương trình không còn đúng. Mỗi thừa số trong năm thừa số của @eq:mnct-cocycle là $\omega(1, 1, 1)$ với $4$ bộ bốn, và điều này cho $20$ trường hợp. Với $(0, 1, 1, 1)$, $(1, 0, 1, 1)$, $(1, 1, 0, 1)$ và $(1, 1, 1, 0)$, giá trị đã đổi nằm ở cả hai vế và triệt tiêu. Điều này bớt đi $8$ trường hợp. Với $(1, 1, 1, 1)$, nó xuất hiện hai lần ở vế trái, và vế này được nhân với $i^2 = -1$. Trong $10$ bộ bốn còn lại, nó xuất hiện một lần.
:::

::: solution exr:mnct-lean-units
Chứng minh này đi theo phần cuối của chứng minh của @thm:mnct-kelly. Bước `h1` là $\lambda_{I \otimes I} = 1_I \otimes \lambda_I$, và `h2` là $\lambda_I \otimes 1_I = \rho_I \otimes 1_I$. Bổ đề `leftUnitor_tensor_hom` là @eq:mnct-kelly-left, và `whiskerRight_iff` là phép giản ước vật đơn vị.

```lean
import Mathlib.CategoryTheory.Monoidal.Category
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] :
    (λ_ (𝟙_ C)).hom = (ρ_ (𝟙_ C)).hom := by
  have h1 : (λ_ (𝟙_ C ⊗ 𝟙_ C)).hom = 𝟙_ C ◁ (λ_ (𝟙_ C)).hom :=
    ((cancel_mono _).1 (leftUnitor_naturality (λ_ (𝟙_ C)).hom)).symm
  have h2 : (λ_ (𝟙_ C)).hom ▷ 𝟙_ C = (ρ_ (𝟙_ C)).hom ▷ 𝟙_ C := by
    rw [← MonoidalCategory.triangle, ← h1, leftUnitor_tensor_hom, Iso.hom_inv_id_assoc]
  exact (whiskerRight_iff _ _).1 h2
```
:::
