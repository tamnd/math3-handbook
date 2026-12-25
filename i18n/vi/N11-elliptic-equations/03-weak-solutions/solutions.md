---
title: "Lời giải"
source: content/N11-elliptic-equations/03-weak-solutions/solutions.md
source_hash: "0f338877"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ewk-opening
1. Nhiệt trở là $\frac58 + \frac12 = \frac98$, nên $q = \frac89$.
2. $u = 1 - x$. Thông lượng của nó là $1$ trong lớp thứ nhất và $4$ trong lớp thứ hai. Vậy nhiệt sẽ phải tự xuất hiện từ hư không tại chỗ nối.
3. $A u'$ là hằng số, nên $u(x) = 1 - q \int_0^x \frac{dt}{A(t)}$ với $q = \big( \int_0^1 \frac{dt}{A(t)} \big)^{-1}$.
:::

::: answer chk:ewk-definition
1. $A\xi \cdot \xi = |\xi|^2$, vì phần phản đối xứng cho $0$. Vậy $a_0 = 1$. Từ $|A\xi|^2 = 10 |\xi|^2$ ta được $a_1 = \sqrt{10}$.
2. Không. Không có $a_0 > 0$ nào sao cho $|x| \ge a_0$ gần $0$.
3. Có, vì $\nabla u = 0$. Với $U$ bị chặn, chỉ hằng số $0$ thuộc $H_0^1(U)$ (@exr:esb-one), nên không có hằng số nào khác là nghiệm của bài toán Dirichlet.
4. Định lý divergence trong $U_i$ cho một tích phân trên toàn bộ $\partial U_i$. Phần trên $\partial U$ bằng $0$, vì $\varphi$ bằng $0$ ở đó.
:::

::: answer chk:ewk-dual
1. $v(0) = \int_{-1}^0 v' \, dx$, nên $F = \mathbf{1}_{(-1, 0)}$. Nghiệm là $u = \frac{1 - |x|}{2}$.
2. Với $a < 1$. Các hàm trong $H_0^1(-1, 1)$ bị chặn bởi $C \lVert v \rVert_{H^1}$, và $|x|^{-a}$ khả tích. Khi $a \ge 1$, tích phân phân kỳ với $v = 1 - |x|$.
3. Phiếm hàm $-\Delta u$ nhận giá trị $\int_U \nabla u \cdot \nabla u \, dx$ tại $u$. Dùng định nghĩa của chuẩn của nó.
:::

::: answer chk:ewk-existence
1. $\beta = \frac92$. Nhưng $\int_0^1 u' u \, dx = 0$ với $u \in H_0^1(0, 1)$, nên $a(u, u) = \lVert u' \rVert^2$, và không cần cộng thêm $\mu u$.
2. Đặt $u_R(x) = \varphi(\frac xR)$ với một hàm thử $\varphi \ne 0$. Khi đó $\lVert \Delta u_R \rVert_{H^{-1}} \le \lVert \nabla u_R \rVert = \frac1R R^{n/2} \lVert \nabla \varphi \rVert$, nhưng $\lVert u_R \rVert = R^{n/2} \lVert \varphi \rVert$. Cho $R \to \infty$.
3. Thử phương trình của $w = u_1 - u_2$ với $w$: $a_0 \lVert \nabla w \rVert^2 \le \lVert f_1 - f_2 \rVert \lVert w \rVert \le \lVert f_1 - f_2 \rVert \, \frac d\pi \lVert \nabla w \rVert$. Vậy $\lVert \nabla w \rVert \le \frac{d}{\pi a_0} \lVert f_1 - f_2 \rVert$.
:::

::: answer chk:ewk-fredholm
1. Các nghiệm của phương trình có vế phải $0$ là các bội của $\sin 2\pi x$. Chúng trực giao với $\sin m\pi x$ khi $m \ne 2$. Vậy phương trình có nghiệm với mọi $m \ne 2$.
2. Có, vì $\dim N^* = \dim N$.
3. Ở phép bao hàm compact của $H_0^1(U)$ vào $L^2(U)$.
4. Nếu $u \in N$, thì $0 = a(u, u) = \lVert u' \rVert^2$, nên $u = 0$. Dùng khẳng định thứ nhất của @thm:ewk-fredholm.
:::

::: answer chk:ewk-conditions
1. $f |B_R| + |\partial B_R| = 0$ cho $f = -\frac nR$. Các nghiệm là $u = \frac{|x|^2}{2R} + t$.
2. $u = \frac{x(1 - x)}{2} + \frac{1}{2\kappa}$. Khi $\kappa \to \infty$, nó tiến tới nghiệm của bài toán Dirichlet. Khi $\kappa \to 0$, nó tăng ra vô hạn, vì bài toán Neumann không có nghiệm với $f = 1$.
3. Tích phân của $f$ trên mỗi hình cầu phải bằng $0$.
:::

::: answer chk:ewk-energy
1. $\ell(u) = a(u, u)$, nên $J(u) = -\frac12 a(u, u) \le 0$.
2. Chứng minh cho $a_0 \lVert \nabla (u_k - u) \rVert \le \lVert (A - A_k) \nabla u \rVert = \delta_k \lVert \nabla u \rVert$.
3. Theo bất đẳng thức Cauchy-Schwarz, $1 = \big( \int_0^1 A^{1/2} A^{-1/2} \, dy \big)^2 \le \int_0^1 A \, dy \cdot \frac{1}{A_h}$. Dấu bằng chỉ xảy ra nếu $A$ là hằng số hầu khắp nơi.
:::

::: answer chk:ewk-plate
1. $|D^2 u|^2 = 8$ và $\Delta u = 0$, nên các tích phân là $8\pi$ và $0$. Hàm $u$ không thuộc $H_0^2$ của đĩa.
2. $24 u'' = 2 - 12x + 12x^2$ bằng $0$ tại $x = \frac12 \pm \frac{\sqrt3}{6}$, tức là tại $0.211$ và $0.789$.
3. Có. Khi $n = 2$, các hàm trong $H_0^2(U)$ liên tục với $\sup |v| \le C \lVert v \rVert_{H^2(U)}$ (@thm:esm-embedding). Vậy một tấm có thể chịu một tải trọng tại một điểm.
:::

::: answer chk:ewk-fem
1. Đặt $e = u - u_V$. Với hàm cơ sở $\varphi_i$ ta được $0 = \int_0^1 e' \varphi_i' \, dx = \frac{e(p_i) - e(p_{i-1})}{p_i - p_{i-1}} - \frac{e(p_{i+1}) - e(p_i)}{p_{i+1} - p_i}$. Vậy hàm nội suy tuyến tính của $e$ có cùng độ dốc trên mọi khoảng. Nó bằng $0$ ở cả hai đầu, nên nó bằng $0$.
2. $4$ trên đường chéo, $-1$ cho bốn đỉnh kề theo hướng các trục, và $0$ cho hai đỉnh kề dọc theo đường chéo của các hình vuông.
3. $D(u - u_\mathcal{T}, u_\mathcal{T}) = 0$, nên $\lVert \nabla u \rVert^2 = \lVert \nabla u_\mathcal{T} \rVert^2 + \lVert \nabla (u - u_\mathcal{T}) \rVert^2$.
:::

## Bài tập

::: solution exr:ewk-form
$a(u, v) = \int_{B_1} \big( \nabla u \cdot \nabla v + (x \cdot \nabla u) v + 2uv \big) \, dx$, và $a(u, v) = \int_{B_1} fv \, dx$ với mọi $v \in H_0^1(B_1)$. Với các hàm thử, $\int (x \cdot \nabla u) u \, dx = \frac12 \int x \cdot \nabla (u^2) \, dx = -\frac n2 \int u^2 \, dx$, và nhờ tính trù mật, điều này đúng trong $H_0^1(B_1)$. Vậy $a(u, u) = \lVert \nabla u \rVert^2 + (2 - \frac n2) \lVert u \rVert^2$. Khi $n \le 4$, giá trị này ít nhất là $\lVert \nabla u \rVert^2$. Dùng @eq:ewk-poincare.
:::

::: solution exr:ewk-matrix
Các trị riêng là $3$ ứng với $(1, 1)$ và $1$ ứng với $(1, -1)$. $A$ đối xứng, nên $a_0 = 1$ và $a_1 = 3$. Elip có các bán trục $\frac{1}{\sqrt3}$ dọc theo $(1, 1)$ và $1$ dọc theo $(1, -1)$. Thông lượng lớn nhất, bằng ba lần độ dốc, nếu $\nabla u$ song song với $(1, 1)$.
:::

::: solution exr:ewk-three-layers
Các nhiệt trở là $0.2$, $5$ và $0.2$, tổng cộng $5.4$. Vậy $q = \frac{20}{5.4} = 3.70$ W/m². Nhiệt độ giảm $0.74$ trong mỗi lớp gạch. Các chỗ nối có nhiệt độ $19.26$ và $0.74$ độ. Một bức tường chỉ bằng gạch cần bề dày $5.4 \cdot 0.5 = 2.7$ m.
:::

::: solution exr:ewk-neumann-line
Điều kiện là $\frac13 + k + 1 = 0$, nên $k = -\frac43$. Khi đó $u' = \frac{4x - x^3}{3}$, bằng $1$ tại $x = 1$, và $u = \frac{2x^2}{3} - \frac{x^4}{12} + t$ với một hằng số $t$ bất kỳ.
:::

::: solution exr:ewk-classical
Với $v \in C_c^\infty(U)$, phép tích phân từng phần cho $\int_U A \nabla u \cdot \nabla v \, dx = -\int_U \operatorname{div}(A \nabla u) \, v \, dx$. Vậy $\int_U (Lu - f) \, v \, dx = 0$ với mọi $v$. Theo @prop:lcvx-function-determined, $Lu - f = 0$ hầu khắp nơi. Hàm này liên tục, nên nó bằng $0$ ở khắp nơi.
:::

::: solution exr:ewk-drift
Với $u \in C_c^\infty(U)$ ta có $\int_U (b \cdot \nabla u) \, u \, dx = \frac12 \int_U b \cdot \nabla(u^2) \, dx = -\frac12 \int_U (\operatorname{div} b) \, u^2 \, dx$. Cả hai vế liên tục trong $H^1(U)$, nên điều này đúng với $u \in H_0^1(U)$. Do đó
$$ a(u, u) \ge a_0 \lVert \nabla u \rVert^2 + \int_U \big( c - \tfrac12 \operatorname{div} b \big) u^2 \, dx \ge a_0 \lVert \nabla u \rVert^2 . $$
Cùng với @eq:ewk-poincare, dạng này cưỡng bức, và @thm:hilb-lax-milgram áp dụng được. Một dòng chảy với $\operatorname{div} b = 0$ giữ nguyên thể tích. Nó mang nhiệt tới những chỗ khác, nhưng nó không làm thay đổi tích phân của $u^2$.
:::

::: solution exr:ewk-dual
*Phần 1.* Với $U$ bị chặn, tích trong $D$ cho một chuẩn trên $H_0^1(U)$ tương đương với chuẩn của $H^1(U)$, theo @eq:ewk-poincare. Vậy $H_0^1(U)$ với $D$ là một không gian Hilbert, và $\ell$ bị chặn trên nó. Theo @thm:hilb-riesz-frechet có một $w$ sao cho $\ell(v) = D(w, v)$ với mọi $v$. Lấy $F = \nabla w$.

*Phần 2.* Phương trình $\ell(v) = D(w, v)$ nói rằng $-\Delta w = \ell$. Với mọi $F$ khác, ta có $\lVert \nabla w \rVert^2 = \ell(w) = \int_U F \cdot \nabla w \, dx \le \lVert F \rVert \, \lVert \nabla w \rVert$. Vậy $\lVert \nabla w \rVert \le \lVert F \rVert$.
:::

::: solution exr:ewk-disc
Cả hai hàm đều điều hòa. Trên đường tròn, tính liên tục cho $\gamma = 1 + \beta$. Các đạo hàm theo bán kính là $\gamma \cos \theta$ ở trong và $(1 - \beta) \cos \theta$ ở ngoài, nên $k\gamma = 1 - \beta$. Do đó
$$ \gamma = \frac{2}{1 + k} , \qquad \beta = \frac{1 - k}{1 + k} . $$
Theo @prop:ewk-transmission, $u$ là một nghiệm yếu trong mỗi hình cầu $B_R$ với $R > 1$. Thông lượng trong đĩa bằng $k\gamma = \frac{2k}{1 + k}$ lần thông lượng ở xa. Khi $k \to \infty$, thừa số này tiến tới $2$. Khi đó đĩa có nhiệt độ không đổi $0$, và các đường thông lượng vuông góc với biên của đĩa.
:::

::: solution exr:ewk-compact-solution
Đặt $w_k = u_k - u$. Các dãy hội tụ yếu bị chặn, nên $\lVert w_k \rVert_{H^1(U)} \le C \lVert f_k - f \rVert \le C'$ theo khẳng định cuối cùng của @thm:ewk-fredholm. Mỗi dãy con có một dãy con nữa hội tụ yếu trong $H_0^1(U)$ và hội tụ theo chuẩn của $L^2(U)$ tới một $w$ nào đó. Với $v \in H_0^1(U)$ ta có $a(w_k, v) = \int_U (f_k - f) v \, dx \to 0$, nên $a(w, v) = 0$ và $w = 0$. Do đó $w_k \to 0$ trong $L^2(U)$ với toàn bộ dãy. Theo @lem:ewk-energy
$$ \frac{a_0}{2} \lVert \nabla w_k \rVert^2 \le \int_U (f_k - f) \, w_k \, dx + \beta \lVert w_k \rVert^2 \to 0 . $$
:::

::: solution exr:ewk-mixed
*Phần 1.* Nếu không có $C$ như vậy, có các $v_j \in V$ với $\lVert v_j \rVert = 1$ và $\lVert \nabla v_j \rVert \to 0$. Theo @thm:esm-rellich-kondrachov, một dãy con hội tụ trong $L^2(U)$. Vì $\nabla v_j \to 0$, dãy con này hội tụ trong $H^1(U)$ tới một hàm $v$ với $\nabla v = 0$ và $\lVert v \rVert = 1$. $U$ liên thông, nên $v$ là một hằng số $t \ne 0$. Toán tử vết liên tục, nên $t = Tv = 0$ hầu khắp nơi trên $\Gamma_0$. Điều này vô lý.

*Phần 2.* $V$ là một không gian con đóng của $H^1(U)$, vì $T$ liên tục. Dạng này cưỡng bức trên $V$ theo phần 1, và vế phải là một phiếm hàm bị chặn theo @thm:esb-trace. Dùng @thm:hilb-lax-milgram. Một nghiệm trơn thỏa mãn $u = 0$ trên $\Gamma_0$ và $A \nabla u \cdot \nu = h$ trên phần còn lại của $\partial U$.
:::

::: solution exr:ewk-robin
*Phần 1.* Chỉ cần chứng tỏ rằng $\lVert u \rVert^2 \le C \big( \lVert \nabla u \rVert^2 + \int_{\partial U} \kappa u^2 \, dS \big)$ với $u \in H^1(U)$. Nếu không, có các $v_j$ với $\lVert v_j \rVert = 1$ mà biểu thức trong ngoặc tiến tới $0$. Như trong @exr:ewk-mixed, một dãy con hội tụ trong $H^1(U)$ tới một hằng số $t \ne 0$. Khi đó $t^2 \int_{\partial U} \kappa \, dS = 0$, nên $\kappa = 0$ hầu khắp nơi. Điều này vô lý.

*Phần 2.* Đặt $a(u, v) = \int_U A \nabla u \cdot \nabla v \, dx$. Theo phần 1 với hằng số $1$ thay cho $\kappa$, có một $\gamma > 0$ sao cho
$$ a(v, v) + \int_{\partial U} v^2 \, dS \ge \gamma \lVert v \rVert_{H^1(U)}^2 , \qquad v \in H^1(U) . $$
Với $\kappa \ge 1$, hàm thử $u_\kappa$ cho $\gamma \lVert u_\kappa \rVert_{H^1(U)}^2 \le \lVert f \rVert \lVert u_\kappa \rVert$. Vậy các $u_\kappa$ bị chặn trong $H^1(U)$, và $\kappa \int_{\partial U} u_\kappa^2 \, dS \le C$. Lấy một dãy $\kappa \to \infty$ bất kỳ. Một dãy con của $u_\kappa$ hội tụ yếu tới một $u$ nào đó, và các vết hội tụ yếu tới $Tu$. Nhưng các vết tiến tới $0$, nên $u \in H_0^1(U)$. Với $v \in H_0^1(U)$ ta có $a(u_\kappa, v) = \int_U fv \, dx$, và khi lấy giới hạn, $a(u, v) = \int_U fv \, dx$. Vậy $u$ là nghiệm của bài toán Dirichlet. Đặt $w = u_\kappa - u$. Cùng với $a(u_\kappa, u) = a(u, u) = \int_U fu \, dx$, ta được
$$ a(w, w) + \kappa \int_{\partial U} u_\kappa^2 \, dS = \int_U f u_\kappa \, dx - a(u, u_\kappa) \to \int_U fu \, dx - a(u, u) = 0 . $$
Cả hai số hạng ở vế trái đều không âm, và $Tw = Tu_\kappa$. Vậy $\gamma \lVert w \rVert_{H^1(U)}^2 \to 0$. Giới hạn là như nhau với mọi dãy.
:::

::: solution exr:ewk-weak-coefficients
*Phần 1.* Chứng minh của @eq:ewk-average dùng được cho mọi hàm tuần hoàn bị chặn thay cho $B$. Với $\sin 2\pi y$ có trung bình $0$, nó cho $A_k \rightharpoonup 1$. Bây giờ dùng @prop:ewk-harmonic-mean với $\varepsilon = \frac1k$ và $A(y) = 1 + \frac12 \sin 2\pi y$. Ở đây
$$ \frac{1}{A_h} = \int_0^1 \frac{dy}{1 + \frac12 \sin 2\pi y} = \frac{1}{\sqrt{1 - \frac14}} = \frac{2}{\sqrt3} . $$

*Phần 2.* Giả sử $u_k' \to u'$ trong $L^2(0, 1)$. Với mỗi hàm liên tục $g$
$$ \int_0^1 A_k u_k' g \, dx = \int_0^1 A_k (u_k' - u') g \, dx + \int_0^1 A_k u' g \, dx \to \int_0^1 u' g \, dx . $$
Nhưng $A_k u_k' \to \frac{\sqrt3}{2} u'$ đều. Vậy $u' = \frac{\sqrt3}{2} u'$, do đó $u' = 0$, $u = 0$ và $f = 0$.
:::

::: solution exr:ewk-critical-potential
*Phần 1.* Đặt $2^* = \frac{2n}{n - 2}$. Khi đó $\frac2n + \frac{1}{2^*} + \frac{1}{2^*} = 1$. Áp dụng bất đẳng thức Hölder, và áp dụng @thm:esm-sobolev cho các thác triển bằng $0$, ta được $\int_U |cuv| \, dx \le \lVert c \rVert_{L^{n/2}} \lVert u \rVert_{L^{2^*}} \lVert v \rVert_{L^{2^*}} \le K^2 \lVert c \rVert_{L^{n/2}} \lVert \nabla u \rVert \lVert \nabla v \rVert$.

*Phần 2.* Đặt $c_k = c$ tại những điểm mà $|c| > k$, và $c_k = 0$ ở những điểm khác. Theo định lý hội tụ bị trội, $\lVert c_k \rVert_{L^{n/2}} \to 0$. Vậy
$$ \int_U |c| u^2 \, dx \le \int_U |c_k| u^2 \, dx + k \lVert u \rVert^2 \le K^2 \lVert c_k \rVert_{L^{n/2}} \lVert \nabla u \rVert^2 + k \lVert u \rVert^2 . $$
Chọn $k$ sao cho $K^2 \lVert c_k \rVert_{L^{n/2}} \le \varepsilon$, và $C_\varepsilon = k$. Với $\varepsilon = \frac{a_0}{2}$ ta được @eq:ewk-energy với $\beta = C_\varepsilon$. Chứng minh của @thm:ewk-fredholm chỉ dùng ước lượng này và tính bị chặn của dạng song tuyến tính, nên nó vẫn đúng.

*Phần 3.* $|x|^{-s} \in L^{n/2}(B_1)$ khi và chỉ khi $\frac{sn}{2} < n$, tức là $s < 2$.
:::

::: solution exr:ewk-poisson-ratio
*Phần 1.* $V$ là một không gian con đóng của $H^2(U)$, và dạng này bị chặn. Với $u \in V$ và $v \in C_c^\infty(U)$ ta có $\int_U \nabla u \cdot \nabla v \, dx = -\int_U v \, \Delta u \, dx$, và nhờ tính trù mật, điều này đúng với $v = u$. Vậy $\lVert \nabla u \rVert^2 \le \lVert u \rVert \lVert \Delta u \rVert \le \frac d\pi \lVert \nabla u \rVert \lVert \Delta u \rVert$. Cùng với $|\Delta u| \le \sqrt2 \, |D^2 u|$ và @eq:ewk-poincare, điều này chặn $\lVert u \rVert_{H^2(U)}$ bởi $C \lVert D^2 u \rVert$. Giá trị của dạng tại $(u, u)$ ít nhất là $(1 - \sigma) \lVert D^2 u \rVert^2$. Vậy nó cưỡng bức, và @thm:hilb-lax-milgram áp dụng được.

*Phần 2.* Cho $v \in V$ trơn trên $\bar U$. Tích phân từng phần hai lần. Trên đường tròn $v = 0$, nên $\nabla v = v_r \nu$ ở đó, và
$$ \int_U \big( \sigma \Delta u \Delta v + (1 - \sigma) D^2 u : D^2 v \big) \, dx = \int_U v \, \Delta^2 u \, dx + \int_{\partial U} \big( \sigma \Delta u + (1 - \sigma) u_{rr} \big) v_r \, dS . $$
Các hàm thử cho $\Delta^2 u = 1$. Khi đó tích phân trên đường tròn bằng $0$ với mọi $v$. Với $\Delta u = u_{rr} + u_r$ tại $r = 1$, điều kiện là $u_{rr} + \sigma u_r = 0$. Các nghiệm xuyên tâm của $\Delta^2 u = 1$ trơn tại $0$ là $\frac{r^4}{64} + \gamma r^2 + \delta$. Điều kiện là $\frac{12}{64} + 2\gamma + \sigma (\frac{4}{64} + 2\gamma) = 0$, nên $\gamma = -\frac{3 + \sigma}{32 (1 + \sigma)}$. Với $u(1) = 0$
$$ u = \frac{1}{64} \Big( r^4 - \frac{2(3 + \sigma)}{1 + \sigma} \, r^2 + \frac{5 + \sigma}{1 + \sigma} \Big) . $$
Vậy đây là nghiệm, vì theo giả thiết nghiệm trơn.

*Phần 3.* Tấm bị ngàm có $u = \frac{(1 - r^2)^2}{64}$ với giá trị $\frac{1}{64}$ tại tâm. Khi $\sigma = 0.3$, tấm được tựa có giá trị $\frac{5.3}{1.3} \cdot \frac{1}{64}$ tại đó, tức là gấp $4.08$ lần.
:::

::: solution exr:ewk-lax-milgram
*Phần 1.* Dạng song tuyến tính là $\int_U uv \, dx + h \, a(u, v)$. Theo @lem:ewk-energy, giá trị của nó tại $(u, u)$ ít nhất là $(1 - h\beta) \lVert u \rVert^2 + \frac{h a_0}{2} \lVert \nabla u \rVert^2$, nên nó cưỡng bức trên $H_0^1(U)$. Nghiệm $u$ thỏa mãn $(1 - h\beta) \lVert u \rVert^2 \le \int_U f u \, dx \le \lVert f \rVert \lVert u \rVert$.

*Phần 2.* Dùng phần 1 $m$ lần với $h = \frac tm$. Cận này tiến tới $e^{\beta t} \lVert u_0 \rVert$.

*Phần 3.* Ở đây $\beta = 0$. Từ $(1 + hL) w_k = (1 + h\lambda_k) w_k$ ta được $(1 + hL)^{-1} w_k = \frac{w_k}{1 + h\lambda_k}$. Toán tử này bị chặn, nên $u_m = \sum_k (1 + \frac{t\lambda_k}{m})^{-m} (u_0, w_k) \, w_k$. Theo đẳng thức Parseval, chỉ cần chứng tỏ rằng với $r = \frac{t\lambda_k}{m} > 0$
$$ 0 \le (1 + r)^{-m} - e^{-rm} \le \frac4m . $$
Đặt $q = \frac{1}{1 + r}$ và $p = e^{-r}$. Khi đó $p \le q$ và $q - p \le q - (1 - r) = \frac{r^2}{1 + r}$. Vậy $q^m - p^m \le m (q - p) q^{m-1} \le m r^2 (1 + r)^{-m}$. Khi $m \ge 2$ ta có $(1 + r)^m \ge \frac{m(m - 1)}{2} r^2$, và cận là $\frac{2}{m - 1} \le \frac4m$. Khi $m = 1$, hiệu này không vượt quá $1$.
:::

::: solution exr:ewk-garding
*Phần 1.* Với $\hat u(\xi) = \int u(x) e^{-2\pi i x \cdot \xi} \, dx$, định lý Plancherel cho $\int \partial^\alpha u \, \partial^\gamma u \, dx = (2\pi)^{2m} \int \xi^{\alpha + \gamma} |\hat u|^2 \, d\xi$ khi $|\alpha| = |\gamma| = m$. Vậy $a(u, u) \ge (2\pi)^{2m} a_0 \int |\xi|^{2m} |\hat u|^2 \, d\xi$. Mặt khác $|\xi|^{2m} = \sum_{|\alpha| = m} \frac{m!}{\alpha!} \xi^{2\alpha} \ge \sum_{|\alpha| = m} \xi^{2\alpha}$, và điều này cho $a_0 |u|_m^2$.

*Phần 2.* Gọi $K$ là số các đa chỉ số có cấp $m$. Các hệ số liên tục đều. Vậy có một $r$ sao cho $|a_{\alpha\gamma}(x) - a_{\alpha\gamma}(y)| \le \frac{a_0}{2K}$ khi $|x - y| \le 2r$. Cho $y$ là một điểm thuộc giá của $u$, và thay các hệ số bằng giá trị của chúng tại $y$. Khi đó $a(u, u)$ thay đổi một lượng không vượt quá $\frac{a_0}{2K} \big( \sum_\alpha \lVert \partial^\alpha u \rVert \big)^2 \le \frac{a_0}{2} |u|_m^2$. Dùng phần 1.

*Phần 3.* Theo định lý Plancherel, $\lVert u \rVert_{H^{m-1}}^2 = \int P |\hat u|^2 \, d\xi$ và $|u|_m^2 = \int Q |\hat u|^2 \, d\xi$, trong đó $P$ là một đa thức bậc $2m - 2$ và $Q(\xi) \ge \sum_i \xi_i^{2m} \ge n^{1 - m} |\xi|^{2m}$. Vậy $\frac PQ \to 0$ khi $|\xi| \to \infty$, và $P \le \varepsilon Q + C_\varepsilon$.

*Phần 4.* Phủ $\bar U$ bằng hữu hạn hình cầu bán kính $r$. Lấy một phân hoạch đơn vị rồi chia cho căn bậc hai của tổng các bình phương của nó gần $\bar U$, ta được các $\eta_j$. Theo quy tắc Leibniz, $\eta_j \partial^\alpha u = \partial^\alpha (\eta_j u) - R_{j\alpha}$ với $\lVert R_{j\alpha} \rVert \le C \lVert u \rVert_{H^{m-1}}$. Đặt $S = \sum_j |\eta_j u|_m^2$. Với mỗi $\delta > 0$, điều này cho
$$ |u|_m^2 = \sum_{j, \alpha} \lVert \eta_j \partial^\alpha u \rVert^2 \le (1 + \delta) S + C_\delta \lVert u \rVert_{H^{m-1}}^2 . $$
Tương tự, dùng phần 2 cho mỗi $\eta_j u$,
$$ a(u, u) = \sum_{j, \alpha, \gamma} \int_U a_{\alpha\gamma} \, \eta_j \partial^\alpha u \; \eta_j \partial^\gamma u \, dx \ge \sum_j a(\eta_j u, \eta_j u) - \delta S - C_\delta \lVert u \rVert_{H^{m-1}}^2 \ge \Big( \frac{a_0}{2} - \delta \Big) S - C_\delta \lVert u \rVert_{H^{m-1}}^2 . $$
Với $\delta$ nhỏ, suy ra $a(u, u) \ge \frac{3 a_0}{8} |u|_m^2 - C \lVert u \rVert_{H^{m-1}}^2$. Bây giờ phần 3 với một $\varepsilon$ nhỏ cho khẳng định với các hàm thử. Cả hai vế liên tục trong $H^m(U)$.
:::

::: solution exr:ewk-fem-order
Hàm `Corner` trong gói `examples/N11/fem` tạo ra lưới của miền hình chữ L. Các thương của các số gia $\frac{E_{2m} - E_m}{E_{4m} - E_{2m}}$ là:

| $m$ | hình vuông | miền hình chữ L |
| --- | --- | --- |
| $4$ | $3.61$ | $3.39$ |
| $8$ | $3.87$ | $3.35$ |
| $16$ | $3.96$ | $3.21$ |

Ta có $\lVert \nabla u \rVert^2 - E_m = \lVert \nabla (u - u_\mathcal{T}) \rVert^2$. Nếu số này gần $\gamma h^2$, thương gần $4$. Trong hình vuông, thương tiến tới $4$. Trong miền hình chữ L, thương giảm. Điều này gợi ý rằng sai số lớn hơn cấp $h$, và $u$ không thuộc $H^2$: gần đỉnh lõm, $u$ có dáng điệu như $r^{2/3}$, như Chương 4 cho thấy. Một phần như vậy có sai số mà bình phương của nó có cấp $h^{4/3}$, nên cuối cùng thương tiến tới $2^{4/3} = 2.52$. Trên các lưới này, phần trơn vẫn chiếm ưu thế.
:::

::: solution exr:ewk-lean-energy
Mệnh đề thứ nhất là một bình phương chia cho một số dương. Mệnh đề thứ hai dùng mệnh đề thứ nhất với $s = G$, $t = Bm$ và $\varepsilon = a_0$.

```lean
import Mathlib

theorem weighted_mean {s t ε : ℝ} (hε : 0 < ε) :
    s * t ≤ ε / 2 * s ^ 2 + 1 / (2 * ε) * t ^ 2 := by
  have h : ε / 2 * s ^ 2 + 1 / (2 * ε) * t ^ 2 - s * t
      = (ε * s - t) ^ 2 / (2 * ε) := by
    field_simp
    ring
  have : 0 ≤ (ε * s - t) ^ 2 / (2 * ε) := by positivity
  linarith

theorem energy_estimate {a₀ B G m a : ℝ} (h₀ : 0 < a₀)
    (ha : a₀ * G ^ 2 - B * G * m ≤ a) :
    a₀ / 2 * G ^ 2 ≤ a + B ^ 2 / (2 * a₀) * m ^ 2 := by
  have h := weighted_mean (s := G) (t := B * m) h₀
  have e : 1 / (2 * a₀) * (B * m) ^ 2 = B ^ 2 / (2 * a₀) * m ^ 2 := by ring
  nlinarith [h, e, ha]
```
:::
