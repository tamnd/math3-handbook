---
title: "Đại số Hopf của các nhóm cổ điển"
source: content/A11-algebraic-groups/01-affine-group-schemes/02-agsc-examples.md
source_hash: "473c14ad"
translator: agent
reviewed_by: ""
---

Ta thêm các đối đơn vị, các ánh xạ đối cực và các nhóm symplectic và trực giao vào danh sách của F14 (@ex:tnag-groups). Phần lớn các nhóm này được cắt ra từ $\mathrm{GL}_n$ bởi các phương trình.

## Đọc đại số Hopf từ luật nhóm

Chứng minh của @thm:tnag-hopf tìm các ánh xạ của $A = \mathcal{O}(G)$ từ ba điểm: $\Delta = i_1 i_2$ trong $G(A \otimes A)$ với $i_1(f) = f \otimes 1$ và $i_2(f) = 1 \otimes f$, điểm $e = \varepsilon$, và $S = 1_A^{-1}$ trong $G(A)$. Vậy nếu $f(gh) = \sum_j a_j(g)b_j(h)$ với mọi $R$ và mọi $g, h \in G(R)$, thì $\Delta(f) = \sum_j a_j \otimes b_j$; hãy lấy $g = i_1$ và $h = i_2$. Ngoài ra $\varepsilon(f) = f(e)$. Nếu $f(g^{-1}) = s(g)$ với mọi $g$, thì $S(f) = s$; hãy lấy $g = 1_A$. Với $\mathrm{GL}_n$ ta có $x_{ij}(gh) = \sum_l x_{il}(g)x_{lj}(h)$, nên $\Delta(x_{ij}) = \sum_l x_{il} \otimes x_{lj}$.

## Lược đồ nhóm con đóng

::: definition def:agsc-closed-subgroup (Lược đồ nhóm con đóng) {lean="none: Mathlib has no closed subgroup schemes"}
Cho $G$ là một lược đồ nhóm afin, $A = \mathcal{O}(G)$ và $J$ là một iđêan của $A$. Với mỗi $R$, gọi $V(J)(R)$ là tập các $g \in G(R)$ sao cho $f(g) = 0$ với mọi $f \in J$. Nếu $V(J)(R)$ là một nhóm con của $G(R)$ với mọi $R$, thì $V(J)$ là một *lược đồ nhóm con đóng* của $G$ với iđêan $J$.
:::

::: lemma lem:agsc-closed-subgroup (Nhóm con đóng có đại số Hopf thương) {lean="none: Mathlib has no closed subgroup schemes"}
Cho $H = V(J)$ là một lược đồ nhóm con đóng của $G$. Khi đó $J$ là một iđêan Hopf, $H$ là một lược đồ nhóm afin với $\mathcal{O}(H) = A/J$, và các ánh xạ $\Delta$, $\varepsilon$ và $S$ của $A/J$ được cảm sinh bởi các ánh xạ tương ứng của $A$.
:::

::: proof
Một điểm $g \colon A \to R$ triệt tiêu trên $J$ khi và chỉ khi điểm đó phân tích qua ánh xạ thương $\pi \colon A \to A/J$. Vậy $H(R) = \operatorname{Hom}(A/J, R)$, và các song ánh này tự nhiên theo $R$. Mỗi $H(R)$ là một nhóm, và một ánh xạ $u \colon R \to R'$ cho một đồng cấu $H(R) \to H(R')$, vì điều này đúng với $G$. Vậy $H$ là một lược đồ nhóm afin. Theo phần 2 của @thm:tnag-hopf, đại số $A/J$ mang một cấu trúc đại số Hopf sao cho @eq:tnag-group-law là luật nhóm của $H$.

Các phép nhúng $H(R) \subseteq G(R)$ là các đồng cấu, và chúng gửi $g \colon A/J \to R$ đến $g \circ \pi$. Theo phần 3 của @thm:tnag-hopf, ánh xạ $\pi$ là một đồng cấu đại số Hopf. Ánh xạ này toàn ánh, nên hạt nhân $J$ của nó là một iđêan Hopf theo @prop:tnag-closed. Việc $\pi$ tương thích với $\Delta$, $\varepsilon$ và $S$ nói rằng các ánh xạ của $A/J$ được cảm sinh bởi các ánh xạ của $A$.
:::

@prop:tnag-closed cho chiều ngược lại: mỗi iđêan Hopf $J$ xác định một lược đồ nhóm con đóng $V(J)$. Vậy các lược đồ nhóm con đóng của $G$ tương ứng với các iđêan Hopf của $\mathcal{O}(G)$.

## Danh sách

Với một ma trận vuông $x$, ta ký hiệu ma trận phụ hợp là $\operatorname{adj}(x)$, tức là chuyển vị của ma trận các phần bù đại số, sao cho $x \operatorname{adj}(x) = \operatorname{adj}(x) x = \det(x) \cdot 1$. Với $n \geq 1$, đặt $J_n = \begin{bmatrix} 0 & 1_n \\ -1_n & 0 \end{bmatrix}$, như trong A9. Một công thức với một ma trận $x$ các phần tử sinh, như $S(x) = \operatorname{adj}(x)$, có nghĩa là công thức đó cho từng phần tử của ma trận.

::: proposition prop:agsc-examples (Đại số Hopf của các nhóm cổ điển) {lean="none: Mathlib has no Hopf algebra of GL_n or SL_n"}
Mỗi hàm tử sau đây là một lược đồ nhóm afin với đại số Hopf được nêu.

1. $\mathbb{G}_a(R) = R$: $\mathcal{O} = k[x]$ với $\Delta(x) = x \otimes 1 + 1 \otimes x$, $\varepsilon(x) = 0$ và $S(x) = -x$.
2. $\mathbb{G}_m(R) = R^\times$: $\mathcal{O} = k[x, x^{-1}]$ với $\Delta(x) = x \otimes x$, $\varepsilon(x) = 1$ và $S(x) = x^{-1}$.
3. $\mathrm{GL}_n(R)$: $\mathcal{O} = k[x_{ij}, t]/(t\det(x) - 1)$ với $\Delta(x_{ij}) = \sum_l x_{il} \otimes x_{lj}$, $\Delta(t) = t \otimes t$, $\varepsilon(x_{ij}) = \delta_{ij}$, $\varepsilon(t) = 1$, $S(x) = t\operatorname{adj}(x)$ và $S(t) = \det(x)$.
4. $\mu_n(R) = \{ r \in R : r^n = 1 \}$: $\mathcal{O} = k[x]/(x^n - 1)$ với $\Delta(x) = x \otimes x$, $\varepsilon(x) = 1$ và $S(x) = x^{n-1}$.
5. $\mathrm{SL}_n(R) = \{ g \in \mathrm{GL}_n(R) : \det g = 1 \}$: $\mathcal{O} = k[x_{ij}]/(\det(x) - 1)$ với $\Delta$ và $\varepsilon$ như trong mục 3 và $S(x) = \operatorname{adj}(x)$.
6. $\mathrm{Sp}_{2n}(R) = \{ g \in \mathrm{GL}_{2n}(R) : g^{\mathsf T}J_ng = J_n \}$: $\mathcal{O}$ là thương của $\mathcal{O}(\mathrm{GL}_{2n})$ theo iđêan sinh bởi các phần tử của $x^{\mathsf T}J_nx - J_n$, với $\Delta$ và $\varepsilon$ như trong mục 3 và $S(x) = -J_nx^{\mathsf T}J_n$.
7. Cho $\operatorname{char} k \neq 2$, và cho $q(v) = v^{\mathsf T}Qv$ là một dạng toàn phương không suy biến trên $k^n$ với một ma trận đối xứng $Q$. Khi đó $\mathrm{O}(q)(R) = \{ g \in \mathrm{GL}_n(R) : g^{\mathsf T}Qg = Q \}$ có đại số là thương của $\mathcal{O}(\mathrm{GL}_n)$ theo các phần tử của $x^{\mathsf T}Qx - Q$, với $\Delta$ và $\varepsilon$ như trong mục 3, và $S(x) = Q^{-1}x^{\mathsf T}Q$. Nhóm $\mathrm{SO}(q) = \mathrm{O}(q) \cap \mathrm{SL}_n$ có cùng các công thức, với $\det(x) - 1$ được thêm vào iđêan.
8. Cho $\operatorname{char} k = p > 0$. Khi đó $\alpha_p(R) = \{ r \in R : r^p = 0 \}$ có $\mathcal{O} = k[x]/(x^p)$, với $\Delta$, $\varepsilon$ và $S$ như trong mục 1.
9. Cho $\Gamma$ là một nhóm hữu hạn. Nhóm hằng có $\mathcal{O} = k^\Gamma$ với cơ sở $(e_\gamma)_{\gamma \in \Gamma}$ gồm các hàm chỉ thị. Ở đây $e_\gamma e_\delta = \delta_{\gamma\delta}e_\gamma$, $\Delta(e_\gamma) = \sum_{\alpha\beta = \gamma} e_\alpha \otimes e_\beta$, $\varepsilon(e_\gamma) = \delta_{\gamma 1}$ và $S(e_\gamma) = e_{\gamma^{-1}}$.
:::

::: proof
*Mục 1 đến 3.* F14 chỉ ra rằng các hàm tử này là các lược đồ nhóm afin với các đại số được nêu (@ex:tnag-groups), với $t = 1/\det(x)$ cho $\mathrm{GL}_n$. Ta đọc các ánh xạ từ luật nhóm theo quy tắc ở trên. Với $\mathbb{G}_a$, $x(g + h) = x(g) + x(h)$, $x(0) = 0$ và $x(-g) = -x(g)$. Với $\mathbb{G}_m$, $x(gh) = x(g)x(h)$, $x(1) = 1$ và $x(g^{-1}) = x^{-1}(g)$. Với $\mathrm{GL}_n$, ma trận đơn vị cho $\varepsilon(x_{ij}) = \delta_{ij}$, và $\det(gh) = \det(g)\det(h)$ cho $\Delta(t) = t \otimes t$. Theo quy tắc Cramer $g^{-1} = \det(g)^{-1}\operatorname{adj}(g)$, nên $S(x) = t\operatorname{adj}(x)$ và $S(t) = \det(x)$.

*Mục 4 đến 8.* Mỗi hàm tử là $V(J)$ với một iđêan $J$ của $\mathcal{O}(\mathbb{G}_m)$, $\mathcal{O}(\mathbb{G}_a)$ hoặc $\mathcal{O}(\mathrm{GL}_m)$ ($m = n$ hoặc $m = 2n$). Các iđêan đó là $(x^n - 1)$ trong $k[x, x^{-1}]$, ở đó $x^{-1} = x^{n-1}$ trong thương; $(\det(x) - 1)$, ở đó $t = 1$ trong thương; $(x^p)$ trong $k[x]$; và các iđêan đã nêu cho $\mathrm{Sp}_{2n}$, $\mathrm{O}(q)$ và $\mathrm{SO}(q)$. Theo @lem:agsc-closed-subgroup, chỉ cần kiểm tra rằng mỗi $V(J)(R)$ là một nhóm con; khi đó các công thức cho $\Delta$, $\varepsilon$ và $S$ chuyển xuống thương.

Các tập $\mu_n(R)$ và $\mathrm{SL}_n(R)$ đóng với phép nhân, vì $(rs)^n = r^ns^n$ và $\det(gh) = \det(g)\det(h)$. Chúng chứa $1$, và chúng chứa các nghịch đảo, vì $r^{-1} = r^{n-1}$ và $\det(g^{-1}) = \det(g)^{-1} = 1$. Tập $\alpha_p(R)$ đóng với phép cộng, chứa $0$ và các phần tử đối, vì $(r + s)^p = r^p + s^p$ và $(-r)^p = \pm r^p$. Cho $B$ là $J_n$ hoặc $Q$, và cho $g^{\mathsf T}Bg = B$ và $h^{\mathsf T}Bh = B$. Khi đó $(gh)^{\mathsf T}B(gh) = h^{\mathsf T}Bh = B$. Ngoài ra $g^{-1} = B^{-1}g^{\mathsf T}B$, và nhân $g^{\mathsf T}Bg = B$ với $(g^{-1})^{\mathsf T}$ ở bên trái và với $g^{-1}$ ở bên phải cho $(g^{-1})^{\mathsf T}Bg^{-1} = B$. Vậy các tập này là các nhóm con, và $S(x) = B^{-1}x^{\mathsf T}B$, với $J_n^{-1} = -J_n$. Một giao của các nhóm con là một nhóm con, và điều này cho trường hợp $\mathrm{SO}(q)$.

*Mục 9.* Đại số nhóm $k[\Gamma]$ là một đại số Hopf đối giao hoán hữu hạn chiều với $\Delta(\gamma) = \gamma \otimes \gamma$, $\varepsilon(\gamma) = 1$ và $S(\gamma) = \gamma^{-1}$ (@prop:hpfm-monoid-algebra). Theo @thm:hpfm-dual, đối ngẫu $k^\Gamma$ của nó, với cơ sở đối ngẫu $e_\gamma$, là một đại số Hopf giao hoán. Phép nhân của đối ngẫu này là chuyển vị của $\Delta$, $(e_\gamma e_\delta)(\beta) = e_\gamma(\beta)e_\delta(\beta)$, tức là tích của các hàm. Phép đối nhân của đối ngẫu là chuyển vị của phép nhân, $\Delta(e_\gamma)(\alpha \otimes \beta) = e_\gamma(\alpha\beta)$, như trong mục 9. Đơn vị của đối ngẫu là hàm $1$, đối đơn vị là $f \mapsto f(1)$, và $S(e_\gamma) = e_\gamma \circ S = e_{\gamma^{-1}}$. Theo phần 1 của @thm:tnag-hopf, $k^\Gamma$ là đại số của một lược đồ nhóm, nhóm hằng của F14.
:::

Ở đây ta đặt tên cho năm nhóm trong số này. Hàm tử $\mathbb{G}_a$ của mục 1 là **nhóm cộng tính**, và $\mathbb{G}_m$ của mục 2 là **nhóm nhân tính**. Hàm tử $\mathrm{GL}_n$ của mục 3 là **lược đồ nhóm tuyến tính tổng quát**, và $\mu_n$ của mục 4 là **nhóm các căn bậc $n$ của đơn vị**. Mục 8 là **lược đồ nhóm $\alpha_p$**.

Mục 7 cần $\operatorname{char} k \neq 2$. Trong đặc số $2$, một ma trận đối xứng $Q$ cho $v^{\mathsf T}Qv = \sum_i Q_{ii}v_i^2$, nên một dạng như $v_1v_2$ không có ma trận $Q$, và $\{g : g^{\mathsf T}Qg = Q\}$ là nhóm của dạng song tuyến tính của $Q$, không phải nhóm của $q$.

::: example ex:agsc-sl2-hopf (Đại số Hopf của $\mathrm{SL}_2$)
Viết các phần tử sinh của $\mathcal{O}(\mathrm{SL}_2) = k[a, b, c, d]/(ad - bc - 1)$ thành một ma trận với các hàng $(a, b)$ và $(c, d)$. Tích các ma trận cho
$$ \begin{aligned} \Delta(a) &= a \otimes a + b \otimes c , & \Delta(b) &= a \otimes b + b \otimes d , \\ \Delta(c) &= c \otimes a + d \otimes c , & \Delta(d) &= c \otimes b + d \otimes d . \end{aligned} $$
Đối đơn vị gửi $a, d$ đến $1$ và gửi $b, c$ đến $0$. Ma trận phụ hợp cho $S(a) = d$, $S(b) = -b$, $S(c) = -c$ và $S(d) = a$. Trên $a$, luật của ánh xạ đối cực là $S(a)a + S(b)c = da - bc = 1 = \varepsilon(a)$, và trên $b$ luật đó là $S(a)b + S(b)d = 0 = \varepsilon(b)$.
:::

@fig:agsc-hopf chỉ ra ba ánh xạ cho $\mathbb{G}_m$, ở đó mỗi ánh xạ là một công thức duy nhất.

::: figure fig:agsc-hopf {fig=a11-agsc-hopf width=0.95}
Ba ánh xạ của $\mathcal{O}(\mathbb{G}_m) = k[x, x^{-1}]$. Từ trên xuống: $\Delta(x) = x \otimes x$ mã hóa phép nhân $(s, t) \mapsto st$, $\varepsilon(x) = 1$ mã hóa phần tử trung hòa $1$, và $S(x) = x^{-1}$ mã hóa phép lấy nghịch đảo $t \mapsto t^{-1}$.
:::

## Kiểm tra các tiên đề bằng máy

Gói `examples/A11/hopf` lưu một đại số Hopf bằng các phần tử sinh, các hệ thức và ảnh của các phần tử sinh. `Check` dùng một cơ sở Gröbner để kiểm tra rằng các ánh xạ tương thích với các hệ thức và rằng các tiên đề đúng trên các phần tử sinh, và điều này là đủ theo @lem:hpfm-generators. Các phép kiểm thử kiểm tra các trường hợp nhỏ của mỗi mục của @prop:agsc-examples trên $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$, ở mọi chỗ mà các giả thiết của mục đó đúng. Các trường hợp là $\mathrm{GL}_1$, $\mathrm{GL}_2$, $\mathrm{SL}_2$, $\mathrm{SL}_3$, $\mathrm{Sp}_2$, $\mathrm{Sp}_4$, $\mu_n$ với $n = 2, 3, 4, 6$, ba nhóm trực giao, $\alpha_p$, và các nhóm hằng $\mathbb{Z}/p$ và $S_3$.

::: check chk:agsc-examples
1. Viết $\Delta$, $\varepsilon$ và $S$ của $\mathcal{O}(\mathrm{GL}_1) = k[x, t]/(xt - 1)$, và so sánh với $\mathbb{G}_m$.
2. Tìm $S(x)$ cho $\mathrm{O}(q)$ với $q(v) = 2v_1v_2$, tức là $Q = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.
3. Với $\Gamma = \mathbb{Z}/2 = \{1, \gamma\}$, hãy viết $\Delta(e_\gamma)$ trong $k^\Gamma$.
:::
