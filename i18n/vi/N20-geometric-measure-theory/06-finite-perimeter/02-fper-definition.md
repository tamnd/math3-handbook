---
title: "Định nghĩa"
source: content/N20-geometric-measure-theory/06-finite-perimeter/02-fper-definition.md
source_hash: "6c3acddd"
translator: agent
reviewed_by: ""
---

Trong chương này $U \subset \mathbb{R}^n$ là một tập mở, $n \ge 1$, và $V \Subset U$ có nghĩa là $V$ mở, có bao đóng compact trong $U$. Mọi tập $E$ đều đo được, và ta xét chúng sai khác một tập có độ đo không: $E$ và $E'$ là như nhau nếu $|E \Delta E'| = 0$. Ta nói rằng $E_h \to E$ trong $L^1_{\mathrm{loc}}(U)$ nếu $|(E_h \Delta E) \cap K| \to 0$ với mọi tập compact $K \subset U$. Đây là sự hội tụ của các hàm $1_{E_h}$.

## Các hàm có biến phân bị chặn

::: definition def:fper-bv (Hàm BV trên một tập mở)
Cho $u \in L^1_{\mathrm{loc}}(U)$. Với một tập mở $V \subset U$, *biến phân* của $u$ trong $V$ là
$$ |Du|(V) = \sup \Big\{ \int_V u \operatorname{div} X \, dx : X \in C_c^\infty(V; \mathbb{R}^n), \ |X| \le 1 \Big\} \in [0, \infty] . $$ {#eq:fper-variation}
Một **hàm BV trên một miền** $U$ là một hàm $u \in L^1(U)$ với $|Du|(U) < \infty$. Không gian các hàm này là $BV(U)$. Ta viết $u \in BV_{\mathrm{loc}}(U)$ nếu $|Du|(V) < \infty$ với mọi $V \Subset U$.
:::

Ký hiệu $Du$ chỉ một độ đo, và kết quả tiếp theo cho biết đó là độ đo nào.

::: proposition prop:fper-derivative (Đạo hàm là một độ đo)
Cho $u \in BV_{\mathrm{loc}}(U)$. Có đúng một độ đo Radon vectơ $Du$ trên $U$ thỏa mãn
$$ \int_U u \operatorname{div} X \, dx = - \int_U X \cdot dDu \qquad \text{với mọi } X \in C_c^1(U; \mathbb{R}^n) . $$ {#eq:fper-parts}
Biến phân toàn phần của nó trên mỗi tập mở $V \subset U$ là số trong @eq:fper-variation. Ngược lại, nếu @eq:fper-parts đúng với một độ đo Radon vectơ thay cho $Du$ và mọi $X \in C_c^\infty(U; \mathbb{R}^n)$, thì $u \in BV_{\mathrm{loc}}(U)$.
:::

::: proof
Với $X \in C_c^\infty(U; \mathbb{R}^n)$, đặt $L(X) = -\int u \operatorname{div} X$. Nếu giá của $X$ nằm trong $V \Subset U$ thì $|L(X)| \le |Du|(V) \sup |X|$. Với $X \in C_c(U; \mathbb{R}^n)$, các trường được làm trơn $X_\varepsilon$ có giá trong một tập $V$ như vậy khi $\varepsilon$ nhỏ, và chúng hội tụ đều. Vậy $L(X_\varepsilon)$ có một giới hạn $L(X)$, với cùng một cận. Theo @thm:hcov-vector-riesz, có đúng một độ đo Radon vectơ $Du$ với $L(X) = \int X \cdot dDu$. Nếu $X$ thuộc lớp $C^1$ thì $\operatorname{div} X_\varepsilon \to \operatorname{div} X$ đều, nên @eq:fper-parts đúng với $X$.

Theo @eq:hcov-variation-sup, biến phân toàn phần trên $V$ là cận trên đúng của $L(X)$ trên các $X \in C_c(V; \mathbb{R}^n)$ với $|X| \le 1$. Phép làm trơn bảo toàn điều kiện $|X| \le 1$, nên các trường thuộc lớp $C_c^\infty$ cho cùng một cận trên đúng, và ta có thể thay $X$ bằng $-X$. Với chiều ngược lại, cho @eq:fper-parts đúng với một độ đo $\mu$. Với $|X| \le 1$ và giá nằm trong $V \Subset U$, cả hai vế không quá $|\mu|(V) < \infty$.
:::

Trong @eq:fper-parts cũng có thể dùng một trường Lipschitz có giá compact. Các trường được làm trơn của nó hội tụ đều, còn divergence của chúng bị chặn và hội tụ hầu khắp nơi. Nếu $u$ có gradient yếu $\nabla u \in L^1_{\mathrm{loc}}(U; \mathbb{R}^n)$ thì @eq:fper-parts đúng với độ đo $Du = \nabla u \, dx$. Vậy ta có
$$ |Du|(V) = \int_V |\nabla u| \, dx , \qquad W^{1,1}(U) \subset BV(U) . $$ {#eq:fper-gradient}
Ví dụ tiếp theo cho thấy một hàm BV không có gradient yếu.

::: example ex:fper-cantor (Đạo hàm của hàm Cantor)
Cho $c$ là hàm Cantor trên $U = (0, 1)$ (@prop:bv-cantor-function). Nó liên tục và tăng. Theo @prop:omeas-cantor-measure, nó là hàm phân phối $c(x) = \mu_c([0, x])$ của một độ đo xác suất $\mu_c$ trên tập Cantor, không có khối lượng điểm. Với $X \in C_c^1(0, 1)$, định lý Fubini cho
$$ \int_0^1 c X' \, dx = \int \int_y^1 X'(x) \, dx \, d\mu_c(y) = - \int X \, d\mu_c . $$
Vậy $Dc = \mu_c$ và $|Dc|(0, 1) = 1$. Đạo hàm $c'$ bằng $0$ hầu khắp nơi, và $\int |c'| = 0$. Độ đo $Dc$ tập trung trên một tập có độ dài $0$. Vậy $c$ thuộc $BV(0, 1)$ nhưng không thuộc $W^{1,1}(0, 1)$.
:::

## Tập có chu vi hữu hạn

::: definition def:fper-perimeter (Chu vi)
*Chu vi* của $E$ trong tập mở $U$ là $P(E; U) = |D1_E|(U)$, và $P(E) = P(E; \mathbb{R}^n)$. Ta nói rằng $E$ là một **tập có chu vi hữu hạn** trong $U$ nếu $P(E; U) < \infty$. Tập $E$ có *chu vi hữu hạn địa phương* trong $U$ nếu $P(E; V) < \infty$ với mọi $V \Subset U$. Khi đó ta viết $P(E; B) = |D1_E|(B)$ với mỗi tập Borel $B \subset U$.
:::

Nếu $E$ có chu vi hữu hạn địa phương thì @prop:hcov-polar cho một hàm Borel $\nu_E \colon U \to \mathbb{R}^n$ với $|\nu_E| = 1$ và $D1_E = -\nu_E |D1_E|$. Ta chọn dấu này vì đạo hàm của $1_E$ hướng vào trong $E$, còn ta muốn có *pháp tuyến ngoài*. Vậy @eq:fper-parts trở thành
$$ \int_E \operatorname{div} X \, dx = \int_U X \cdot \nu_E \, d|D1_E| \qquad \text{với mọi } X \in C_c^1(U; \mathbb{R}^n) . $$ {#eq:fper-normal}
Định nghĩa này không bị các tập có độ đo không ảnh hưởng. Tập rỗng, và mọi tập có $|U \setminus E| = 0$, có chu vi $0$ trong $U$. Phần bù $U \setminus E$ có độ đo $-D1_E$, nên nó có cùng chu vi trong $U$ và có pháp tuyến ngược lại.

::: proposition prop:fper-lipschitz (Tập có biên Lipschitz)
Cho $E$ mở. Giả sử mỗi điểm của $U \cap \partial E$ là tâm của một hình cầu $B \subset U$ mà trong đó, sau một phép quay, $E \cap B = \{ y \in B : y_n > \psi(y') \}$ với một hàm Lipschitz $\psi$. Với $n = 1$, phép phản xạ $y \mapsto -y$ có thể thay cho phép quay. Khi đó $E$ có chu vi hữu hạn địa phương trong $U$. Hơn nữa $P(E; U) = \mathcal{H}^{n-1}(U \cap \partial E)$, và $\nu_E$ là pháp tuyến đơn vị ngoài của $E$ tại $\mathcal{H}^{n-1}$-hầu hết mọi điểm của $U \cap \partial E$.
:::

::: proof
Đặt $\nu = \frac{(\nabla \psi, -1)}{\sqrt{1 + |\nabla \psi|^2}}$, pháp tuyến đơn vị ngoài tại hầu hết mọi điểm của đồ thị. Cho $X \in C_c^1(U; \mathbb{R}^n)$. Giá của $X$ được phủ bởi hữu hạn hình cầu: các hình cầu như trong phát biểu, và các hình cầu không gặp $\partial E$. Nhờ một phân hoạch đơn vị trơn, $X$ là một tổng của các trường, mỗi trường có giá trong một hình cầu. Với một hình cầu không có điểm biên, ta có $\int_E \operatorname{div} X = 0$, vì $E$ chứa toàn bộ hình cầu đó hoặc không chứa gì của nó. Với các hình cầu còn lại, @lem:esb-one-chart và @eq:arco-graph cho
$$ \int_E \operatorname{div} X \, dx = \int_{\mathbb{R}^{n-1}} X \cdot (\nabla \psi, -1) \, dy' = \int_{\partial E} X \cdot \nu \, d\mathcal{H}^{n-1} . $$
Độ đo $\mu = \mathcal{H}^{n-1} \llcorner (U \cap \partial E)$ hữu hạn trên các tập compact. Vậy $D1_E = -\nu \mu$ theo @prop:fper-derivative, và biến phân toàn phần của nó là $\mu$, vì $|\nu| = 1$. Với $n = 1$, một bản đồ là một nửa đường thẳng, và $\mathcal{H}^0$ đếm số đầu mút.
:::

Chẳng hạn, một hình cầu bán kính $r$ có chu vi $n \omega_n r^{n-1}$, và nửa không gian $\{ x \cdot \nu < 0 \}$ có chu vi $\omega_{n-1} r^{n-1}$ trong hình cầu $B(0, r)$. Một đa giác là một tập Lipschitz, trừ khi một đỉnh chạm vào một cạnh khác. Hình vuông cho thấy một trường thấy được toàn bộ độ dài như thế nào.

::: example ex:fper-square (Một trường cho hình vuông)
Cho $Q = (-1, 1)^2$ và $0 < \delta < 1$. Theo @prop:fper-lipschitz, chu vi của nó là $8$, nên không trường nào với $|X| \le 1$ cho nhiều hơn $8$. Tại một đỉnh, một trường liên tục không thể bằng cả hai pháp tuyến. Cho $f$ là hàm lẻ bằng $0$ trên $[0, 1 - \delta]$, tăng tuyến tính đến $1$ tại $1$, rồi giảm tuyến tính về $0$ tại $1 + \delta$, và sau đó $f = 0$. Cho $g$ là hàm chẵn bằng $1$ trên $[0, 1 - \delta]$, giảm tuyến tính về $0$ tại $1$, và sau đó bằng $0$. Trường
$$ X(x, y) = \big( f(x) g(y), \ f(y) g(x) \big) $$
là Lipschitz và có giá compact. Đặt $s = |f(x)|$ và $t = |f(y)|$ với $|x|, |y| \le 1$. Khi đó $g(x) = 1 - s$ và $g(y) = 1 - t$. Vậy $|X| \le s(1 - t) + t(1 - s) \le 1$, và ở ngoài $Q$ cận này không khó hơn. Trên cạnh $x = 1$ ta có $X \cdot \nu = g(y)$, và $\int_{-1}^1 g = 2 - \delta$. Do đó
$$ \int_Q \operatorname{div} X \, dx = 4(2 - \delta) = 8 - 4\delta . $$
Số này tiến tới $8 = P(Q)$. @fig:fper-field vẽ trường này với $\delta = 0.3$.
:::

::: figure fig:fper-field {fig=n20-fper-field width=0.95}
(a) Trường của @ex:fper-square với $\delta = 0.3$. Nó gần như là pháp tuyến ngoài trên các cạnh và bằng $0$ tại các đỉnh. (b) Phần $X \cdot \nu$ dọc theo cạnh bên phải.
:::

Trên đường thẳng không có tập nào khác ngoài những tập ta chờ đợi.

::: proposition prop:fper-line (Trường hợp đường thẳng)
Cho $I$ là một khoảng mở. Một tập $E \subset I$ có chu vi hữu hạn địa phương trong $I$ khi và chỉ khi điều sau đúng. Sai khác một tập có độ đo không, nó là một hợp các khoảng có độ dài dương, và mỗi tập con compact của $I$ chỉ chứa hữu hạn đầu mút của các khoảng này. Với các khoảng rời nhau không có đầu mút chung, $P(E; I)$ là số đầu mút nằm trong $I$.
:::

::: proof
Một hợp như vậy có chu vi như đã nói, theo @prop:fper-lipschitz. Ngược lại, cho $E$ có chu vi hữu hạn địa phương và $a \in I$. Đặt $F(x) = D1_E((a, x])$ với $x \ge a$ và $F(x) = -D1_E((x, a])$ với $x < a$. Như trong @ex:fper-cantor, $F$ có đạo hàm $D1_E$. Vậy $1_E - F$ có đạo hàm yếu $0$, và theo @prop:esb-constant nó bằng một hằng số $k$ hầu khắp nơi. Hàm $F + k$ liên tục phải, và hầu khắp nơi nó bằng $0$ hoặc $1$. Vậy nó chỉ có các giá trị $0$ và $1$. Một điểm mà tại đó nó không liên tục là một điểm $x$ với $|D1_E(\{x\})| = 1$. Trong mỗi tập compact có hữu hạn điểm như vậy. Giữa các điểm đó, hàm là hằng số.
:::

## Tính nửa liên tục dưới

::: proposition prop:fper-semicontinuous (Tính nửa liên tục dưới)
Cho $u_h \to u$ trong $L^1_{\mathrm{loc}}(U)$. Khi đó với mọi tập mở $V \subset U$, ta có
$$ |Du|(V) \le \liminf_{h \to \infty} |Du_h|(V) . $$ {#eq:fper-lsc}
Nói riêng, $P(E; U) \le \liminf_h P(E_h; U)$ nếu $E_h \to E$ trong $L^1_{\mathrm{loc}}(U)$. Nếu thêm nữa $\sup_h |Du_h|(V) < \infty$ với mỗi $V \Subset U$, thì $Du_h \to Du$ yếu-sao theo nghĩa các độ đo trên $U$.
:::

::: proof
Cho $X \in C_c^\infty(V; \mathbb{R}^n)$ với $|X| \le 1$. Hàm $\operatorname{div} X$ bị chặn và có giá compact. Vậy ta có
$$ \int_V u \operatorname{div} X \, dx = \lim_{h \to \infty} \int_V u_h \operatorname{div} X \, dx \le \liminf_{h \to \infty} |Du_h|(V) . $$
Lấy cận trên đúng theo $X$. Với câu cuối, cho $\varphi \in C_c(U; \mathbb{R}^n)$ có giá trong $V \Subset U$, và cho $X \in C_c^\infty(V; \mathbb{R}^n)$. Theo bước thứ nhất, $\int X \cdot dDu_h \to \int X \cdot dDu$. Với mỗi độ đo trong các độ đo này, tích phân của $\varphi$ và của $X$ khác nhau không quá $\sup |\varphi - X| \cdot \sup_h |Du_h|(V)$, và ta có thể chọn $X$ sao cho $\sup |\varphi - X|$ nhỏ tùy ý.
:::

Đây là tính chất mà ta đã đòi hỏi trong @sec:fper-opening. Với các tập điểm ảnh, $P(E_h) \to 8r$ và $P(D) = 2\pi r$. Các pháp tuyến $\nu_{E_h}$ nhảy giữa bốn hướng. Trong giới hạn yếu-sao của các độ đo $D1_{E_h}$, một phần của độ dài triệt tiêu.

*Phép làm trơn.* Ta thường dùng ước lượng sau. Cho $u_\varepsilon = u * \rho_\varepsilon$ với một hàm làm trơn $\rho_\varepsilon$ có giá trong $\overline{B}(0, \varepsilon)$ và $\rho_\varepsilon(-z) = \rho_\varepsilon(z)$. Cho $\varepsilon$-lân cận $V_\varepsilon$ của $V$ nằm trong $U$. Khi đó
$$ \int_V |\nabla u_\varepsilon| \, dx \le |Du|(V_\varepsilon) . $$ {#eq:fper-mollified}
Thật vậy, với $X \in C_c^\infty(V; \mathbb{R}^n)$ thỏa mãn $|X| \le 1$, ta có $\int u_\varepsilon \operatorname{div} X = \int u \operatorname{div} (X * \rho_\varepsilon)$. Trường $X * \rho_\varepsilon$ có giá trong $V_\varepsilon$ và có độ dài không quá $1$.

::: check chk:fper-definition
1. Với $E = (0, 1) \cup (1, 2)$ trong $\mathbb{R}$, $D1_E$ là gì, và $P(E)$ bằng bao nhiêu?
2. Với $u \in C_c^1(U)$, $X$ phải hướng theo hướng nào để $\int u \operatorname{div} X$ gần bằng $\int |\nabla u|$?
3. Tìm các tập $E_h$ với $E_h \to E$ và $P(E_h) \to \infty$, trong đó $P(E) < \infty$.
:::
