---
title: "Tính khả trường từ các lát cắt"
source: content/N20-geometric-measure-theory/09-federer-fleming/05-fefl-rectifiable-slices.md
source_hash: "093b4529"
translator: agent
reviewed_by: ""
---

Theo @prop:fefl-slices-whole, các lát cắt của một dòng khả trường là tổng hữu hạn các điểm với số bội nguyên. Mục này chứng minh điều ngược lại. Nó biến một phát biểu về các tập có số chiều $m$ thành một phát biểu về các điểm.

::: theorem thm:fefl-rectifiable-slices (Tính khả trường từ các lát cắt) {lean="none: Mathlib has no currents and no rectifiable sets"}
Cho $T$ là một dòng chuẩn tắc có số chiều $m \ge 1$ trên $\mathbb{R}^n$ với giá compact. Giả sử với mỗi phép chiếu tọa độ $\pi$ lên $m$ tọa độ và hầu hết mọi $y \in \mathbb{R}^m$, lát cắt $T_y$ là một tổng hữu hạn các điểm với số bội nguyên. Khi đó $T$ là khả trường.
:::

Một phép chiếu là không đủ. Luồng qua một hình vuông trong @ex:curr-spread có các lát cắt bằng $0$ theo tọa độ $x_2$, nhưng các lát cắt của nó theo $x_1$ trải ra trên các đoạn thẳng. Lát cắt bằng $0$ được coi là một tổng rỗng. Với $m = n$, định lý nói rằng $[\![\mathbb{R}^n]\!] \llcorner u$ là khả trường nếu $u$ có giá trị nguyên hầu khắp nơi.

Chứng minh có bốn bước. Các điểm của các lát cắt nằm trên một số đếm được các đồ thị Lipschitz. Do đó độ đo $\lVert T \rVert$ tập trung trên một tập khả trường. Sau đó, một phép phóng to cho hướng của $\vec{T}$, và các lát cắt cho số bội.

## Các điểm nằm trên các đồ thị

::: lemma lem:fefl-graphs (Các điểm của các lát cắt nằm trên các đồ thị) {lean="none: Mathlib has no currents"}
Cho $T$ và $\pi$ như trong định lý. Có một số đếm được các ánh xạ Lipschitz $g_i \colon \mathbb{R}^m \to \mathbb{R}^n$ sao cho với hầu hết mọi $y$, mọi điểm của tổng $T_y$ nằm trong $\bigcup_i g_i(\mathbb{R}^m)$.
:::

::: proof
Gọi $N$ là tập có độ đo không trong phần 3 của @thm:fefl-slices-bv, cùng với các $y$ mà $T_y$ không phải là một tổng hữu hạn các điểm với số bội nguyên. Lấy các số nguyên $\lambda \ge 1$, $q \ge 1$ và $z \ne 0$, và đặt $\rho = \frac1q$. Gọi $X(\lambda, \rho, z)$ là tập các điểm $x \in \mathbb{R}^n$ mà $y = \pi(x)$ thỏa mãn các điều sau:

- ta có $y \notin N$ và $M\nu(y) \le \lambda$;
- độ đo $T_y$ có số bội $z$ tại $x$, và mọi điểm khác của $T_y$ cách $x$ ít nhất một khoảng $\rho$.

Theo @lem:fefl-maximal, $M\nu(y) < \infty$ với hầu hết mọi $y$. Vậy với hầu hết mọi $y$, mọi điểm của $T_y$ nằm trong hợp của một số đếm được các tập này.

Cho $x, x' \in X(\lambda, \rho, z)$ với $|x - x'| < \frac \rho2$, và đặt $y = \pi(x)$ và $y' = \pi(x')$. Thử các lát cắt với $\varphi(w) = \max \big( 0, \frac \rho2 - |w - x| \big)$. Hàm này có hằng số Lipschitz $1$ và có giá trị trong $[0, 1]$. Trong $T_y$ chỉ điểm $x$ được tính, nên $T_y(\varphi) = z \frac \rho2$. Các điểm của $T_{y'}$ khác $x'$ cách $x'$ ít nhất một khoảng $\rho$, nên chúng nằm ngoài giá của $\varphi$. Do đó $T_{y'}(\varphi) = z \big( \frac \rho2 - |x - x'| \big)$. Bây giờ @eq:fefl-slices-lipschitz cho
$$ |x - x'| \le |z| \, |x - x'| = |T_y(\varphi) - T_{y'}(\varphi)| \le 2 c \lambda \, |\pi(x) - \pi(x')| . $$ {#eq:fefl-graph}
Cắt $X(\lambda, \rho, z)$ thành một số đếm được các phần có đường kính nhỏ hơn $\frac \rho2$. Trên mỗi phần, $\pi$ là đơn ánh, và ánh xạ ngược của nó là Lipschitz trên một tập con của $\mathbb{R}^m$. Theo @thm:lipf-kirszbraun, nó mở rộng được thành một ánh xạ Lipschitz $g_i$ trên $\mathbb{R}^m$.
:::

Chứng minh không hỏi các tập $X(\lambda, \rho, z)$ có đo được hay không. Các ảnh $g_i(\mathbb{R}^m)$ là hợp đếm được của các tập compact, và ở dưới ta chỉ dùng các ảnh này.

## Dòng trên các đồ thị

::: proof {of=thm:fefl-rectifiable-slices}
*Bước 1: tập.* Với một đa chỉ số $I$, gọi $W_I = \bigcup_i g_i(\mathbb{R}^m)$ là tập của @lem:fefl-graphs cho phép chiếu lên các tọa độ trong $I$. Cho $A$ là một tập Borel không cắt $W_I$. Khi đó $T_y(A) = 0$ với hầu hết mọi $y$, và @eq:fefl-slice-measure cho $T_I(A) = 0$. Gọi $W$ là hợp của mọi $W_I$. Ở ngoài $W$, mọi độ đo $T_I = \langle dx^I, \vec{T} \rangle \, \lVert T \rVert$ bằng $0$. Vì $\vec{T} \ne 0$ hầu khắp nơi, $\lVert T \rVert(\mathbb{R}^n \setminus W) = 0$.

Tập $W$ là hợp đếm được của các tập có độ đo $\mathcal{H}^m$ hữu hạn. Theo @thm:curr-absolute, $\lVert T \rVert$ bằng $0$ trên các tập có $\mathcal{H}^m = 0$. Vì vậy định lý Radon-Nikodym (@thm:radn-radon-nikodym) cho một hàm Borel $\theta \ge 0$ với $\lVert T \rVert = \theta \, \mathcal{H}^m \llcorner W$. Gọi $E$ là phần của $W$ có $0 < \theta < \infty$. Tập này là $m$-khả trường, và $\lVert T \rVert = \theta \, \mathcal{H}^m \llcorner E$. Các tập $E_k = \{ x \in E : \theta(x) > \frac1k \}$ có độ đo hữu hạn, và hợp của chúng là $E$.

*Bước 2: hướng.* Cố định $k$. Ta khẳng định rằng $\vec{T}(x)$ là một định hướng của mặt phẳng tiếp xúc xấp xỉ $V = T_xE_k$ tại $\mathcal{H}^m$-hầu hết mọi $x \in E_k$. Tại hầu hết mọi $x$ như vậy, mặt phẳng $V$ tồn tại (@thm:rcfb-tangent), và ba sự kiện nữa đúng:

- điểm $x$ là một điểm Lebesgue của $\theta \, \vec{T}$ đối với độ đo $\mathcal{H}^m \llcorner E_k$ (@cor:hcov-lebesgue-points);
- mật độ $m$ chiều của độ đo $\lVert T \rVert \llcorner (\mathbb{R}^n \setminus E_k)$ tại $x$ là $0$, theo phần 1 của @thm:hcov-density-comparison, vì độ đo này của $E_k$ bằng $0$;
- mật độ trên $m$ chiều của $\lVert \partial T \rVert$ tại $x$ là hữu hạn. Theo cùng định lý đó, tập mà tại đó nó ít nhất là $t$ có độ đo không quá $\frac1t \mathbf{M}(\partial T)$.

Cho $v \perp V$ là một vectơ đơn vị với đối vectơ đối ngẫu $v^\flat$, và cho $\alpha$ là một $(m-1)$-đối vectơ hằng. Lấy $\zeta \in C_c^\infty(B(0, 1))$ với $\int_V \zeta \, d\mathcal{H}^m = 1$. Với $r > 0$, đặt $w = \frac{z - x}{r}$ và $f_r(z) = r \, \zeta(w) \, \langle v, w \rangle$. Khi đó $df_r = \zeta(w) \, v^\flat + \langle v, w \rangle \, d\zeta(w)$. Theo sự kiện thứ ba, ta có
$$ r^{-m} \, |T(df_r \wedge \alpha)| = r^{-m} \, |\partial T(f_r \alpha)| \le c \, r \cdot r^{-m} \, \lVert \partial T \rVert( B(x, r) ) \to 0 \qquad (r \to 0) . $$
Theo hai sự kiện đầu và @eq:rcfb-tangent, vế trái có giới hạn là $\theta(x)$ nhân với giá trị tuyệt đối của
$$ \int_V \big\langle \big( \zeta \, v^\flat + \langle v, w \rangle \, d\zeta \big) \wedge \alpha , \, \vec{T}(x) \big\rangle \, d\mathcal{H}^m(w) = \langle v^\flat \wedge \alpha, \, \vec{T}(x) \rangle , $$ {#eq:fefl-direction}
vì $\langle v, w \rangle = 0$ trên $V$. Do đó số này bằng $0$ với mọi $v \perp V$ và mọi $\alpha$. Lấy một cơ sở trực chuẩn $e_1, \dots, e_n$ với $e_1, \dots, e_m \in V$. Khi đó hệ số của $\vec{T}(x)$ tại $e_K$ bằng $0$ nếu $K$ chứa một chỉ số lớn hơn $m$. Vậy $\vec{T}(x)$ là một bội của $e_1 \wedge \dots \wedge e_m$, và $\lVert \vec{T}(x) \rVert = 1$ buộc nhân tử đó là $\pm 1$.

Theo @cor:rcfb-locality, các mặt phẳng này trùng nhau với các $k$ khác nhau. Vậy $\tau = \vec{T}$ là một định hướng của $E$.

*Bước 3: số bội.* Cố định $k$ và $I$, với phép chiếu $\pi$. Như trong chứng minh của @prop:fefl-slices-whole, công thức đối diện tích trên $E_k$ cho ta điều sau với mỗi tập Borel $A \subset E_k$ và mỗi tập Borel $C \subset \mathbb{R}^m$:
$$ \int_C T_y(A) \, dy = T_I(A \cap \pi^{-1}(C)) = \int_C \, \sum_{x \in A, \, \pi(x) = y} \operatorname{sgn} \langle dx^I, \tau(x) \rangle \, \theta(x) \, dy . $$
Dùng điều này cho một số đếm được các tập $A = E_k \cap Q$, trong đó $Q$ là một hợp hữu hạn các hình cầu có tâm và bán kính hữu tỉ. Với hầu hết mọi $y$, hai độ đo $T_y \llcorner E_k$ và $\sum \pm \theta(x) [\![x]\!]$ trùng nhau trên mọi tập này, nên chúng bằng nhau. Vậy $\theta(x)$ là một số nguyên với mỗi $x \in E_k \cap \pi^{-1}(y)$ có $\langle dx^I, \tau(x) \rangle \ne 0$.

Gọi $Z \subset E_k$ là tập mà tại đó $\theta$ không nguyên. Theo công thức đối diện tích, $\int_Z |\langle dx^I, \tau \rangle| \, d\mathcal{H}^m$ là tích phân theo $y$ của số điểm của $Z$ trên $y$. Các điểm có $\langle dx^I, \tau \rangle = 0$ chỉ xuất hiện trên một tập có độ đo không các $y$, theo cùng công thức đó. Do đó tích phân bằng $0$. Điều này đúng với mỗi $I$, và $\sum_I \langle dx^I, \tau \rangle^2 = |\tau|^2 = 1$. Vậy $\mathcal{H}^m(Z) = 0$. Vì thế $\theta$ có giá trị trong $\{1, 2, 3, \dots\}$ hầu khắp nơi trên $E$, và $T$ là dòng khả trường được cho bởi $E$, $\theta$ và $\tau$.
:::

Bước 2 không dùng các số nguyên. Nó cho thấy rằng một dòng chuẩn tắc sống trên một tập khả trường luôn tiếp xúc với tập này. Các số nguyên cần đến ở hai chỗ: các điểm của một lát cắt không thể quá nhiều, và trong @eq:fefl-graph một số bội không thể gần $0$.

::: check chk:fefl-rectifiable-slices
1. Cho $T$ là trung bình của các dòng $[\![(0, y), (1, y)]\!]$ trên $0 \le y \le 1$. Bước nào của chứng minh không dùng được?
2. Cho $T = \frac12 [\![S]\!]$ với đường tròn đơn vị $S$. Những kết luận nào của ba bước vẫn đúng?
3. Trong chứng minh của @lem:fefl-graphs, vì sao ta cố định số bội $z$ trước khi so sánh hai điểm?
:::
