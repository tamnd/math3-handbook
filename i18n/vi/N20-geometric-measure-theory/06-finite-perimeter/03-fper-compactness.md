---
title: "Xấp xỉ và tính compact"
source: content/N20-geometric-measure-theory/06-finite-perimeter/03-fper-compactness.md
source_hash: "e97cea8a"
translator: agent
reviewed_by: ""
---

Ta mong rằng một dãy có các chu vi bị chặn thì có một giới hạn. Các hàm trơn có tính chất này theo định lý Rellich-Kondrachov. Để dùng định lý đó, ta thay một hàm BV bằng các hàm trơn có biến phân gần như bằng biến phân của nó.

::: theorem thm:fper-approximation (Xấp xỉ bằng các hàm trơn)
Cho $u \in L^1_{\mathrm{loc}}(U)$ với $|Du|(U) < \infty$. Có các hàm $u_h \in C^\infty(U)$ với
$$ \int_U |u_h - u| \, dx \to 0 \qquad \text{và} \qquad \int_U |\nabla u_h| \, dx \to |Du|(U) . $$ {#eq:fper-strict}
Nếu $u \in BV(U)$ thì $u_h \in W^{1,1}(U)$.
:::

Hàm $u$ không nhất thiết khả tích ở gần biên của $U$. Vậy ta làm trơn với một bán kính nhỏ dần khi đến gần đó. Các hàm cắt có gradient lớn, và chứng minh cho thấy các số hạng này triệt tiêu lẫn nhau.

::: proof
Cho $\varepsilon > 0$. Chọn các tập mở $U_1 \Subset U_2 \Subset \dots$ có hợp là $U$ và $|Du|(U \setminus \overline{U_1}) < \varepsilon$. Đặt $V_1 = U_2$ và $V_j = U_{j+1} \setminus \overline{U_{j-1}}$ với $j \ge 2$. Các tập này phủ $U$, và mỗi điểm nằm trong không quá hai tập trong số đó. Cho $\zeta_j \in C_c^\infty(V_j)$, $\zeta_j \ge 0$, là một phân hoạch đơn vị với $\sum_j \zeta_j = 1$ trên $U$.

Cho $\rho_\delta$ là một hàm làm trơn chẵn. Chọn $\delta_j > 0$ đủ nhỏ để $\rho_{\delta_j} * (u \zeta_j)$ có giá trong $V_j$ và
$$ \int_U |\rho_{\delta_j} * (u \zeta_j) - u \zeta_j| \, dx < 2^{-j} \varepsilon , \qquad \int_U |\rho_{\delta_j} * (u \nabla \zeta_j) - u \nabla \zeta_j| \, dx < 2^{-j} \varepsilon . $$ {#eq:fper-small-errors}
Đặt $v = \sum_j \rho_{\delta_j} * (u \zeta_j)$. Ở gần mỗi điểm, tổng này có hữu hạn số hạng, nên $v \in C^\infty(U)$, và $\int_U |v - u| < \varepsilon$.

*Biến phân.* Cho $X \in C_c^\infty(U; \mathbb{R}^n)$ với $|X| \le 1$, và đặt $X_j = \rho_{\delta_j} * X$ trên một lân cận của giá của $\zeta_j$. Hàm làm trơn là hàm chẵn. Vậy ta có
$$ \begin{aligned} \int_U v \operatorname{div} X \, dx &= \sum_j \int_U u \, \zeta_j \operatorname{div} X_j \, dx \\ &= \sum_j \int_U u \operatorname{div} (\zeta_j X_j) \, dx - \sum_j \int_U X \cdot \big( \rho_{\delta_j} * (u \nabla \zeta_j) \big) \, dx . \end{aligned} $$ {#eq:fper-split-variation}
Chỉ hữu hạn số hạng khác $0$, vì giá của $X$ compact. Ta có $\sum_j \nabla \zeta_j = 0$. Vậy tổng cuối không đổi nếu ta trừ $u \nabla \zeta_j$ trong mỗi số hạng, và theo @eq:fper-small-errors nó không quá $\varepsilon$. Trong tổng thứ nhất, $|\zeta_1 X_1| \le 1$, và số hạng với $j = 1$ không quá $|Du|(U)$. Các số hạng khác không quá $\sum_{j \ge 2} |Du|(V_j) \le 2 |Du|(U \setminus \overline{U_1}) < 2\varepsilon$. Gộp lại, $\int_U |\nabla v| \le |Du|(U) + 3\varepsilon$.

Với $\varepsilon = \frac1h$, điều này cho $u_h$ với $\limsup_h \int_U |\nabla u_h| \le |Du|(U)$. Giới hạn dưới ít nhất là $|Du|(U)$ theo @prop:fper-semicontinuous.
:::

Ta gọi sự hội tụ trong @eq:fper-strict là hội tụ *ngặt*. Nó yếu hơn sự hội tụ theo một chuẩn. Với hàm Cantor $c$ và các hàm trơn $u_h$, độ đo $Dc - Du_h$ có một phần trên một tập có độ đo không mà $Du_h$ không thể triệt tiêu. Vậy $|D(c - u_h)|(0, 1) \ge |Dc|(0, 1) = 1$ với mọi $h$. Các hàm trơn với $\int |\nabla u| < \infty$ không trù mật theo chuẩn $\int_U |u| + |Du|(U)$. Một nửa không gian cũng cho thấy điều đó.

::: theorem thm:fper-compactness (Tính compact)

1. Cho $u_h \in BV_{\mathrm{loc}}(U)$ với
$$ \sup_h \Big( \int_V |u_h| \, dx + |Du_h|(V) \Big) < \infty \qquad \text{với mỗi } V \Subset U . $$ {#eq:fper-bounded}
Khi đó có một dãy con và một hàm $u \in BV_{\mathrm{loc}}(U)$ sao cho dọc theo dãy con đó $u_h \to u$ trong $L^1_{\mathrm{loc}}(U)$ và $Du_h \to Du$ yếu-sao.
2. Cho các tập $E_h$ có $\sup_h P(E_h; V) < \infty$ với mỗi $V \Subset U$. Khi đó một dãy con hội tụ trong $L^1_{\mathrm{loc}}(U)$ tới một tập $E$ có chu vi hữu hạn địa phương trong $U$.
3. Cho mọi $E_h$ nằm trong một hình cầu $B(0, R)$ và $\sup_h P(E_h) < \infty$. Khi đó có một dãy con và một tập $E \subset B(0, R)$ sao cho dọc theo dãy con đó $|E_h \Delta E| \to 0$ và $P(E) \le \liminf_h P(E_h)$.
:::

::: proof
*Phần 1.* Cho $B \Subset U$ là một hình cầu. Theo @thm:fper-approximation, có các hàm $v_h \in C^\infty(B) \cap W^{1,1}(B)$ với $\int_B |v_h - u_h| < \frac1h$ và $\int_B |\nabla v_h| \le |Du_h|(B) + 1$. Vậy $(v_h)$ bị chặn trong $W^{1,1}(B)$. Một hình cầu là một miền Lipschitz, và phép nhúng của $W^{1,1}(B)$ vào $L^1(B)$ là compact theo @thm:esm-rellich-kondrachov. Do đó một dãy con của $(v_h)$ hội tụ trong $L^1(B)$, và dãy con tương ứng của $(u_h)$ cũng vậy. Một số đếm được các hình cầu $B \Subset U$ phủ $U$, và mỗi tập compact nằm trong hợp của hữu hạn hình cầu trong số đó. Một dãy đường chéo hội tụ trong $L^1_{\mathrm{loc}}(U)$ tới một hàm $u$. Theo @prop:fper-semicontinuous, $u \in BV_{\mathrm{loc}}(U)$ và $Du_h \to Du$ yếu-sao.

*Phần 2.* Các hàm $1_{E_h}$ thỏa mãn @eq:fper-bounded. Một dãy con nữa hội tụ hầu khắp nơi, nên giới hạn chỉ có các giá trị $0$ và $1$ hầu khắp nơi. Nó là $1_E$ với một tập $E$.

*Phần 3.* Dùng phần 2 với $U = \mathbb{R}^n$. Ở đây $E_h \Delta E \subset B(0, R)$, sai khác một tập có độ đo không, nên $|E_h \Delta E| \to 0$. Bất đẳng thức cuối là @prop:fper-semicontinuous.
:::

::: example ex:fper-escape (Ba cách làm mất tính compact)
*Khối lượng có thể đi ra vô cực.* Các hình cầu $E_h = B(h e_1, 1)$ đều có cùng chu vi. Chúng tiến tới $\emptyset$ trong $L^1_{\mathrm{loc}}(\mathbb{R}^n)$, nhưng $|E_h \Delta \emptyset| = \omega_n$. Vậy phần 3 cần một hình cầu chứa mọi tập.

*Chu vi có thể đi đến biên.* Cho $U$ là hình tròn đơn vị trong mặt phẳng. Với $h$ lớn, cho $E_h$ gồm $h^3$ hình tròn rời nhau bán kính $\frac{1}{4h^2}$ trong $U$, mỗi hình cách $\partial U$ một khoảng nhỏ hơn $\frac1h$. Có đủ chỗ cho chúng, vì hình vành khăn có bề rộng $\frac1h$ có diện tích khoảng $\frac{2\pi}{h}$. Với $V \Subset U$, ta có $P(E_h; V) = 0$ khi $h$ lớn, và $E_h \to \emptyset$. Nhưng $P(E_h; U) = \frac{\pi h}{2} \to \infty$. Một cận cho mỗi $V \Subset U$ yếu hơn một cận cho $U$.

*Các tập có thể dao động.* Các tập $E_h = \{ x \in (0, 1) : \sin(2\pi h x) > 0 \}$ có chu vi $2h - 1$ trong $(0, 1)$. Không dãy con nào hội tụ, vì $\int_a^b 1_{E_h} \to \frac{b - a}{2}$ với mọi $a < b$, và một giới hạn sẽ có các giá trị $\frac12$. Cận cho chu vi loại trừ điều này.
:::

::: check chk:fper-compactness
1. Bất đẳng thức nào trong chứng minh của @thm:fper-approximation cần đến việc mỗi điểm nằm trong không quá hai tập trong các tập $V_j$?
2. Cho $u_h$ xấp xỉ $1_E$ như trong @eq:fper-strict, với một nửa không gian $E$ và $U = B(0, 1)$. Giới hạn của $\int_U |\nabla u_h|$ là gì?
3. Vì sao phần 2 của @thm:fper-compactness không cần cận nào cho $\int_V |u_h|$?
:::
