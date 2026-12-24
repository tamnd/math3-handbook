---
title: "Dòng"
source: content/N20-geometric-measure-theory/08-currents/03-curr-currents.md
source_hash: "ca87e958"
translator: agent
reviewed_by: ""
---

Mục này cố định các dấu và định nghĩa biên và khối lượng.

## Dạng và dấu

Một dạng bậc $m$ trên $U$ là $\omega = \sum_I \omega_I \, dx^I$ với các hệ số trơn. Không gian $\mathcal{D}^m(U)$ gồm các $m$-dạng có giá compact trong $U$. Ta nói rằng $\omega_j \to \omega$ trong $\mathcal{D}^m(U)$ nếu mọi giá nằm trong một tập con compact của $U$ và mọi đạo hàm của các hệ số hội tụ đều. Ta viết $\sup \lVert \omega \rVert$ cho giá trị lớn nhất của đối khối lượng $\lVert \omega(x) \rVert$.

Các dấu là các dấu của G4: $d(\alpha \wedge \beta) = d\alpha \wedge \beta + (-1)^k \alpha \wedge d\beta$ với một $k$-dạng $\alpha$, và biên có pháp tuyến ngoài đứng trước (@def:stk-boundary-orientation). Trong mặt phẳng, biên của một hình tròn chạy ngược chiều kim đồng hồ.

Ở bậc cao nhất, cách viết sau đây của các dấu này rất tiện. Với một trường vectơ $X$, đặt $\omega_X = \sum_i (-1)^{i-1} X_i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n$. Khi đó ta có
$$ d\omega_X = \operatorname{div} X \, dx^1 \wedge \dots \wedge dx^n , \qquad \lVert \omega_X \rVert = |X| , \qquad \langle \omega_X, \tau \rangle = X \cdot \nu $$ {#eq:curr-field-form}
nếu $\nu$ là một vectơ đơn vị và $\tau$ là $(n-1)$-vectơ đơn vị với $\nu \wedge \tau = e_1 \wedge \dots \wedge e_n$. Phương trình thứ hai đúng vì đối khối lượng của một $(n-1)$-đối vectơ là chuẩn Euclid của nó. Với phương trình thứ ba, $\omega_X(v_2, \dots, v_n) = \det(X, v_2, \dots, v_n)$. Mọi $(n-1)$-dạng là $\omega_X$ với một $X$.

::: definition def:curr-current (Dòng)
Một **dòng** có số chiều $m$ trên $U$ là một phiếm hàm tuyến tính $T \colon \mathcal{D}^m(U) \to \mathbb{R}$ sao cho $T(\omega_j) \to T(\omega)$ mỗi khi $\omega_j \to \omega$ trong $\mathcal{D}^m(U)$. Không gian các dòng này là $\mathcal{D}_m(U)$.

*Biên* của $T$ là dòng $\partial T \in \mathcal{D}_{m-1}(U)$ với $\partial T(\omega) = T(d\omega)$. Khi $m = 0$, ta đặt $\partial T = 0$. *Giá* $\operatorname{supp} T$ là phần bù trong $U$ của tập mở lớn nhất $V$ mà $T(\omega) = 0$ với mọi $\omega$ có giá trong $V$. Ta viết $T_j \to T$ nếu $T_j(\omega) \to T(\omega)$ với mỗi $\omega \in \mathcal{D}^m(U)$.
:::

Khi $m = 0$, một dòng là một phân bố: cận trong @def:lcvx-distribution tương đương với điều kiện của ta về các dãy. Khi $m > 0$, nó là một bộ gồm $\binom{n}{m}$ phân bố, mỗi phân bố ứng với một $dx^I$. Tập mở lớn nhất $V$ tồn tại nhờ phân hoạch đơn vị. Vì $dd = 0$, ta có $\partial \partial T = 0$. Nếu $T$ có giá compact, thì $T(\omega)$ xác định với mọi dạng trơn $\omega$ trên $U$: nhân $\omega$ với một hàm cắt bằng $1$ ở gần $\operatorname{supp} T$.

Các ví dụ đầu tiên là các mặt có định hướng. Cho $M \subset U$ là một đa tạp con có định hướng, có số chiều $m$ và có biên, và là một tập con đóng của $U$. Khi đó $[\![M]\!](\omega) = \int_M \omega$ là một dòng, và định lý Stokes (@thm:stk-stokes) nói rằng
$$ \partial [\![M]\!] = [\![\partial M]\!] . $$ {#eq:curr-stokes}
Cùng công thức đó đúng cho các đơn hình và các hình lập phương với các mặt có định hướng của chúng (làm tròn các cạnh rồi qua giới hạn). Với một điểm, $[\![p]\!](f) = f(p)$. Một đoạn thẳng $[\![p, q]\!]$ từ $p$ đến $q$ có biên $[\![q]\!] - [\![p]\!]$. Một tập đo được $E \subset U$ cho $[\![E]\!](g \, dx^1 \wedge \dots \wedge dx^n) = \int_E g \, dx$. Với một hàm $u$ trong $L^1_{\mathrm{loc}}(U)$, ta định nghĩa $[\![U]\!] \llcorner u$ bởi $\int_U g u \, dx$, và @eq:curr-field-form cho
$$ \partial \big( [\![U]\!] \llcorner u \big)(\omega_X) = \int_U u \operatorname{div} X \, dx . $$ {#eq:curr-top-boundary}
Nếu $E$ có biên trơn với pháp tuyến ngoài $\nu_E$, thì số này là $\int_{\partial E} X \cdot \nu_E \, d\mathcal{H}^{n-1}$ khi $u = \mathbf{1}_E$. Vậy $\partial [\![E]\!]$ là phép lấy tích phân trên $\partial E$ với $\tau$ của @eq:curr-field-form ứng với $\nu = \nu_E$. Với một khoảng, $\partial [\![a, b]\!] = [\![b]\!] - [\![a]\!]$.

::: example ex:curr-triangles (Ba tam giác có một cạnh chung)
Với các điểm $p, q, r$, cho $[\![p, q, r]\!]$ là tam giác có định hướng $(q - p) \wedge (r - p)$. Khi đó
$$ \partial [\![p, q, r]\!] = [\![q, r]\!] - [\![p, r]\!] + [\![p, q]\!] . $$
Cho $r_1, r_2, r_3$ là ba điểm trong $\mathbb{R}^3$ ở quanh đường thẳng qua $p$ và $q$, và cộng ba tam giác $[\![p, q, r_i]\!]$. Cạnh $[\![p, q]\!]$ xuất hiện ba lần. Nó có số bội $3$ trong biên, như trong @fig:curr-boundary (b). Nếu hai tam giác gặp nhau dọc theo cạnh này với dấu ngược nhau, như trong (a), thì cạnh này biến mất khỏi biên.
:::

::: figure fig:curr-boundary {fig=n20-curr-boundary width=0.95}
(a) Hai tam giác $[\![p, q, r_1]\!]$ và $-[\![p, q, r_2]\!]$. Hai thứ tự trên cạnh chung triệt tiêu nhau, và biên là đường cong bao quanh cả hai. (b) Ba tam giác $[\![p, q, r_i]\!]$ có cùng thứ tự trên cạnh chung. Biên chứa cạnh này ba lần.
:::

## Khối lượng

::: definition def:curr-mass (Khối lượng)
**Khối lượng của dòng** $T \in \mathcal{D}_m(U)$ là
$$ \mathbf{M}(T) = \sup \{ T(\omega) : \omega \in \mathcal{D}^m(U), \ \sup \lVert \omega \rVert \le 1 \} . $$ {#eq:curr-mass}
Với một tập mở $V \subset U$, cho $\mathbf{M}_V(T)$ là cận trên đúng tương tự trên các dạng có giá trong $V$. Dòng này có *khối lượng hữu hạn địa phương* nếu $\mathbf{M}_V(T) < \infty$ với mỗi tập mở $V$ có bao đóng compact trong $U$.
:::

Khi qua giới hạn, khối lượng chỉ có thể giảm: nếu $T_j \to T$, thì
$$ \mathbf{M}_V(T) \le \liminf_{j \to \infty} \mathbf{M}_V(T_j) , $$ {#eq:curr-lsc}
vì $T(\omega) = \lim_j T_j(\omega) \le \liminf_j \mathbf{M}_V(T_j)$ với mỗi $\omega$ trong cận trên đúng.

::: proposition prop:curr-finite-mass (Các dòng có khối lượng hữu hạn là các độ đo) {lean="none: Mathlib has no currents and no comass"}
Cho $T \in \mathcal{D}_m(U)$ có khối lượng hữu hạn địa phương. Khi đó có một độ đo Radon $\lVert T \rVert$ trên $U$ và một ánh xạ Borel $\vec{T} \colon U \to \Lambda_m \mathbb{R}^n$ có chuẩn khối lượng $\lVert \vec{T}(x) \rVert = 1$ với $\lVert T \rVert$-hầu hết mọi $x$, sao cho
$$ T(\omega) = \int_U \langle \omega, \vec{T} \rangle \, d\lVert T \rVert \qquad \text{với } \omega \in \mathcal{D}^m(U) . $$ {#eq:curr-representation}
Độ đo này là duy nhất, ánh xạ này là duy nhất hầu khắp nơi, và $\lVert T \rVert(V) = \mathbf{M}_V(T)$ với mỗi tập mở $V \subset U$.
:::

::: proof
*Sự tồn tại.* Cho $V$ mở và có bao đóng compact trong $U$. Với $\omega$ có giá trong $V$, ta có $|T(\omega)| \le \mathbf{M}_V(T) \sup \lVert \omega \rVert$. Bằng phép làm trơn, mọi $m$-dạng liên tục có giá compact trong $V$ là giới hạn đều của các $\omega$ như vậy, với các giá nằm trong một tập con compact của $V$. Vậy $T$ mở rộng được lên mọi $m$-dạng liên tục có giá compact trong $U$, với cùng các cận. Theo @thm:hcov-vector-riesz và @prop:hcov-polar, có một độ đo Radon $\mu$ và một ánh xạ Borel $\sigma$ có chuẩn Euclid $|\sigma| = 1$ sao cho $T(\omega) = \int \langle \omega, \sigma \rangle \, d\mu$. Chuẩn khối lượng $\lVert \sigma \rVert$ nằm giữa $1$ và một hằng số. Đặt $\lVert T \rVert = \lVert \sigma \rVert \mu$ và $\vec{T} = \sigma / \lVert \sigma \rVert$.

*Tính duy nhất.* Độ đo vectơ $\vec{T} \, \lVert T \rVert$ là duy nhất theo @thm:hcov-vector-riesz. Mật độ $\sigma$ của nó đối với biến phân toàn phần $\mu$ của nó là duy nhất hầu khắp nơi, và $\lVert T \rVert$ cùng $\vec{T}$ suy ra từ $\mu$ và $\sigma$ như ở trên.

*Khối lượng.* Vì $\langle \omega, \vec{T} \rangle \le \lVert \omega \rVert$, ta có $\mathbf{M}_V(T) \le \lVert T \rVert(V)$. Với bất đẳng thức còn lại, cho $\varepsilon > 0$ và $c < \lVert T \rVert(V)$. Cho $\varphi_1, \varphi_2, \dots$ trù mật trong tập các $m$-đối vectơ có đối khối lượng không quá $1$. Với hầu hết mọi $x$, cận trên đúng của $\langle \varphi_i, \vec{T}(x) \rangle$ theo $i$ là $\lVert \vec{T}(x) \rVert = 1$. Cho $A_i \subset V$ là tập Borel gồm các $x$ mà $i$ là chỉ số đầu tiên với $\langle \varphi_i, \vec{T}(x) \rangle > 1 - \varepsilon$. Các tập này rời nhau và phủ hầu hết $V$. Vậy có $N$ và các tập compact $K_i \subset A_i$, với $i \le N$, sao cho $\lVert T \rVert(K_1 \cup \dots \cup K_N) > c$. Cho $K$ là hợp của chúng. Các tập $K_i$ có các lân cận mở rời nhau $V_i \subset V$ với bao đóng compact và $\lVert T \rVert \big( \bigcup_i V_i \setminus K \big) < \varepsilon$. Chọn các hàm trơn $0 \le \chi_i \le 1$ có giá compact trong $V_i$ và $\chi_i = 1$ trên $K_i$. Dạng $\omega = \sum_i \chi_i \varphi_i$ có đối khối lượng không quá $1$ tại mỗi điểm, và
$$ \mathbf{M}_V(T) \ge T(\omega) \ge (1 - \varepsilon) \lVert T \rVert(K) - \lVert T \rVert \Big( \bigcup_i V_i \setminus K \Big) > (1 - \varepsilon) c - \varepsilon . $$
Cho $\varepsilon \to 0$ và $c \to \lVert T \rVert(V)$.
:::

Mỗi cặp như vậy gồm một độ đo và một trường cho một dòng, theo @eq:curr-representation. Với một mặt có định hướng $M$, đặt $\tau(x) = u_1 \wedge \dots \wedge u_m$ với một cơ sở trực chuẩn dương của $T_xM$. Khi đó $[\![M]\!](\omega) = \int_M \langle \omega, \tau \rangle \, d\mathcal{H}^m$, và $\tau$ là đơn với $\lVert \tau \rVert = 1$. Vậy $\lVert [\![M]\!] \rVert = \mathcal{H}^m \llcorner M$, và khối lượng là diện tích. Tương tự, $\lVert [\![U]\!] \llcorner u \rVert$ là $|u|$ nhân với độ đo Lebesgue.

## Thu hẹp

Biểu diễn @eq:curr-representation có nghĩa cho các dạng có hệ số Borel bị chặn. Với một hàm Borel bị chặn $h$, đặt
$$ (T \llcorner h)(\omega) = \int_U h \, \langle \omega, \vec{T} \rangle \, d\lVert T \rVert , \qquad T \llcorner A = T \llcorner \mathbf{1}_A . $$
Với một dạng trơn $\alpha$ có bậc $k \le m$, đặt $(T \llcorner \alpha)(\omega) = T(\alpha \wedge \omega)$. Dòng này có số chiều $m - k$, và nó được định nghĩa cho mọi dòng. Với một hàm trơn $h$, ta có $h \, d\omega = d(h \omega) - dh \wedge \omega$, nên
$$ \partial(T \llcorner h) = (\partial T) \llcorner h - T \llcorner dh . $$ {#eq:curr-product-rule}
Theo phần 4 của @prop:curr-comass-rules, $\mathbf{M}(T \llcorner dh) \le \sup |dh| \, \mathbf{M}(T)$.

::: check chk:curr-currents
1. Với một hàm trơn $h$, $\partial [\![0, 1]\!] \llcorner h$ là dòng nào trên $\mathbb{R}$? Kiểm tra @eq:curr-product-rule cho $T = [\![0, 1]\!]$.
2. Cho $T(\omega) = \omega_1(0)$ với $\omega = \omega_1 \, dx + \omega_2 \, dy$ trên $\mathbb{R}^2$. Tìm $\mathbf{M}(T)$, $\lVert T \rVert$ và $\partial T$. Dòng $\partial T$ có khối lượng hữu hạn không?
3. Vì sao chứng minh của khẳng định cuối trong @prop:curr-finite-mass không lấy một dạng với $\langle \omega, \vec{T} \rangle = 1$?
:::
