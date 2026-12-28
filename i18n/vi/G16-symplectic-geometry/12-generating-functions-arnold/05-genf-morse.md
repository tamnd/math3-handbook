---
title: "Trường hợp không suy biến"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/05-genf-morse.md
source_hash: "04d63004"
translator: agent
reviewed_by: ""
---

Nếu mọi điểm bất động co rút được đều không suy biến, thì có ít nhất $4^n$ điểm như vậy. Chứng minh đếm xem đối đồng điều của $X^b$ có thể thay đổi nhiều đến đâu khi $b$ đi qua giá trị của một điểm tới hạn không suy biến.

## Bổ đề Morse

Cho $f$ là một hàm trơn ở gần một điểm tới hạn $p$. Trong một bản đồ, cho $A$ là ma trận các đạo hàm cấp hai của $f$ tại $p$. Điểm này là *không suy biến* nếu $A$ khả nghịch, và số $\lambda$ các bình phương âm của $A$ là *chỉ số* của nó. Cả hai không phụ thuộc vào bản đồ, vì tại một điểm tới hạn $A$ thay đổi như ma trận của một dạng toàn phương.

::: lemma lem:genf-morse-lemma (Bổ đề Morse) {lean="none: Mathlib has no Morse lemma"}
Cho $p$ là một điểm tới hạn không suy biến có chỉ số $\lambda$. Khi đó có một bản đồ $v = (v^-, v^+)$ quanh $p$ với $v(p) = 0$, $v^- \in \mathbb{R}^\lambda$ và
$$ f = f(p) - |v^-|^2 + |v^+|^2 . $$ {#eq:genf-morse-form}
:::

::: proof
Ta dùng phương pháp đường của Moser, như với định lý Darboux trong Chương 2. Lấy một bản đồ $z$ với $p = 0$, cho $f(p) = 0$, và đặt $f_0(z) = \frac12\langle Az, z \rangle$ và $f_t = (1 - t)f_0 + tf$. Ta tìm một trường $X_t$ với $X_t(0) = 0$ có dòng $\psi_t$ thỏa mãn $f_t \circ \psi_t = f_0$. Đạo hàm theo $t$ phải bằng $0$, nên ta cần
$$ f - f_0 + \langle \nabla f_t, X_t \rangle = 0 . $$ {#eq:genf-moser}
Theo công thức Taylor dọc theo đoạn thẳng từ $0$ đến $z$,
$$ \begin{aligned} f(z) - f_0(z) &= \langle R(z)z, z \rangle , & R(z) &= \int_0^1(1 - r)\bigl( D^2f(rz) - A \bigr)\,dr , \\ \nabla f_t(z) &= B_t(z)z , & B_t(z) &= \int_0^1D^2f_t(rz)\,dr . \end{aligned} $$
Các ma trận $R$ và $B_t$ là đối xứng, và $B_t(0) = A$ khả nghịch. Vậy $B_t(z)$ khả nghịch với mọi $t \in [0, 1]$ nếu $z$ ở gần $0$. Trường $X_t(z) = -B_t(z)^{-1}R(z)z$ là nghiệm của @eq:genf-moser, vì $\langle B_tz, X_t \rangle = \langle z, B_tX_t \rangle$. Nó bằng $0$ tại $0$, nên dòng của nó tồn tại ở gần $0$ cho đến thời điểm $1$. Khi đó $f \circ \psi_1 = f_0$, và một phép đổi biến tuyến tính đưa $f_0$ về dạng @eq:genf-morse-form.
:::

Trong bản đồ này, điểm $p$ là điểm tới hạn duy nhất. Vậy các điểm tới hạn không suy biến là cô lập.

## Đi qua một mức tới hạn

::: proposition prop:genf-morse-inequality (Các bất đẳng thức Morse) {lean="none: Mathlib has no singular cohomology of pairs"}
Cho $E$ là một hàm sinh toàn phương ở vô cực trên $T^m \times \mathbb{R}^k$, và cho $r$ là chỉ số của dạng toàn phương của nó.

1. Cho $a < b$ không phải là các giá trị tới hạn, và giả sử mọi điểm tới hạn có giá trị trong $(a, b)$ đều không suy biến. Khi đó $\dim H^q(X^b, X^a)$ nhiều nhất là bằng số các điểm tới hạn có chỉ số $q$ với giá trị trong $(a, b)$.
2. Nếu mọi điểm tới hạn của $E$ đều không suy biến, thì với mỗi $q$ có ít nhất $\binom mq$ điểm trong số đó có chỉ số $r + q$. Vậy $E$ có ít nhất $2^m$ điểm tới hạn.
:::

::: proof
*Một mức.* Các điểm tới hạn đang xét là cô lập và lập thành một tập compact, nên số của chúng là hữu hạn. Trước hết giả sử chúng có cùng giá trị $\gamma$. Gọi chúng là $p_1, \dots, p_l$ và các chỉ số của chúng là $\lambda_1, \dots, \lambda_l$. Lấy các bản đồ rời nhau như trong @lem:genf-morse-lemma. Trong bản đồ của $p_i$ cho $P_i$ là hộp $|v^-| < \rho$, $|v^+| < \rho$, với một $\rho$ nhỏ. Cho $P$ là hợp của các hộp. Theo phần 3 của @lem:genf-flow có $\varepsilon < \rho^2$ và $T$ với $\varphi_T(X^{\gamma + \varepsilon}) \subseteq X^{\gamma - \varepsilon} \cup P$. Ta lấy $\varepsilon$ nhỏ đến mức $a < \gamma - \varepsilon$ và $\gamma + \varepsilon < b$. Cho $Y = X^{\gamma + \varepsilon}$, $B = X^{\gamma - \varepsilon}$ và $W = (P \cap Y) \cup B$. Cho $i \colon (W, B) \to (Y, B)$ là phép bao hàm và $h \colon (Y, B) \to (W, B)$ là ánh xạ $\varphi_T$. Khi đó $i \circ h$ đồng luân với ánh xạ đồng nhất của $(Y, B)$ qua các ánh xạ $\varphi_t$. Vậy $h^* \circ i^* = \mathrm{id}$, và $i^*$ là đơn ánh. Do đó $\dim H^q(Y, B) \le \dim H^q(W, B)$.

*Các quai.* Tập $W \setminus P$ đóng trong $W$ và nằm trong tập mở $B$. Vậy theo phép cắt bỏ $H^*(W, B) \cong H^*(P \cap Y, P \cap B)$, và đây là tổng trực tiếp trên các hộp. Trong hộp $P_i$, hàm $|v^+|^2 - |v^-|^2$ nhỏ hơn $\varepsilon$ trên tập thứ nhất và nhỏ hơn $-\varepsilon$ trên tập thứ hai. Phép đồng luân $v^+ \mapsto (1 - t)v^+$ đưa mỗi tập vào chính nó. Nó kết thúc ở cặp gồm hình cầu $|v^-| < \rho$ và lớp vỏ $\sqrt\varepsilon < |v^-| < \rho$ trong $\mathbb{R}^\lambda$, với $\lambda = \lambda_i$. Nếu $\lambda = 0$, đây là một điểm và tập rỗng. Nếu $\lambda \ge 1$, hãy giãn hình cầu theo hướng bán kính thành $\mathbb{R}^\lambda$. Khi đó cặp này là cặp trong chứng minh của @lem:genf-classes với một điểm thay cho $T^m$. Trong cả hai trường hợp đối đồng điều là $\mathbb{F}_2$ ở bậc $\lambda$ và là $0$ ở mọi bậc khác. Vậy $\dim H^q(W, B)$ là số các $i$ với $\lambda_i = q$.

*Nhiều mức.* Dãy khớp @eq:genf-triple cho $\dim H^q(Y, A) \le \dim H^q(Y, B) + \dim H^q(B, A)$ với mỗi bộ ba. Giữa hai mức không có giá trị tới hạn nào ở giữa, nhóm bằng $0$ theo @lem:genf-flow. Vậy ta cắt $[a, b]$ thành các đoạn tại các mức không tới hạn sao cho mỗi đoạn chứa nhiều nhất một giá trị tới hạn, rồi cộng lại. Điều này chứng minh phần 1.

*Phần 2.* Mọi điểm tới hạn đều không suy biến, nên có hữu hạn điểm. Lấy $a < -C$ và $b > C$ sao cho mọi giá trị tới hạn nằm trong $(a, b)$. Theo @lem:genf-classes ánh xạ $\alpha \mapsto \alpha w$ là đơn ánh từ $H^q(T^m)$ tới $H^{r + q}(X^b, X^a)$. Theo @thm:cup-kunneth số chiều của $H^q(T^m)$ là $\binom mq$. Bây giờ phần 1 cho khẳng định thứ nhất, và $\sum_q\binom mq = 2^m$.
:::

@fig:genf-morse cho thấy bước này với một điểm yên ngựa trong mặt phẳng. Tập $W$ là $B$ cùng với một cây cầu. Với một chỉ số $\lambda$, cây cầu là một hình cầu có số chiều $\lambda$, được làm dày lên một chút, và nó được gắn vào dọc theo biên của nó.

::: figure fig:genf-morse {fig=g16-genf-morse width=0.95}
Các tập của chứng minh với một điểm yên ngựa $f = v_+^2 - v_-^2$, với $\varepsilon = .3$ và một hộp có $\rho = 1$. (a) Tập $B = \{ f < -\varepsilon \}$, màu đậm, có hai phần, ở bên trái và ở bên phải. Tập $Y = \{ f < \varepsilon \}$, màu nhạt, nối chúng lại. Hình vuông nét đứt là hộp $P$. (b) Tập $W$ gồm $B$ và phần của $Y$ nằm trong hộp. Các mũi tên cho thấy dòng của $-\nabla f$, dòng này dời $Y$ vào trong $W$.
:::

## Ma trận Hesse của tác dụng rời rạc

Để dùng mệnh đề, ta phải biết khi nào một điểm tới hạn của $\mathcal{A}$ là không suy biến.

::: lemma lem:genf-hessian (Hạt nhân của ma trận Hesse) {lean="none: planned for the Lean file of this chapter"}
Cho $\Phi_j$, $V_j$ và $\Phi = \Phi_{N - 1} \circ \dots \circ \Phi_0$ như trong @def:genf-discrete-action, và cho $(z_0, \dots, z_{N - 1})$ là một điểm tới hạn của $\mathcal{A}$. Cho $S$ là ma trận các đạo hàm cấp hai của $\mathcal{A}$ tại đó. Khi đó
$$ \ker S \to \ker\bigl( d\Phi(z_0) - 1 \bigr) , \qquad (\delta z_0, \dots, \delta z_{N - 1}) \mapsto \delta z_0 $$
là một đẳng cấu. Vậy điểm tới hạn này không suy biến khi và chỉ khi điểm bất động $z_0$ của $\Phi$ không suy biến.
:::

::: proof
Một danh sách $(\delta z_j)$ thuộc $\ker S$ khi và chỉ khi các đạo hàm theo hướng của nó của các biểu thức trong @eq:genf-gradient bằng không. Ta đặt $\delta z_N = \delta z_0$, và viết $V = V_j$ với các đạo hàm lấy tại $(x_{j + 1}, y_j)$. Các điều kiện là
$$ (1 - \partial_x\partial_yV)\,\delta x_{j + 1} = \delta x_j + \partial_y^2V\,\delta y_j , \qquad \delta y_{j + 1} = \delta y_j - \partial_x^2V\,\delta x_{j + 1} - \partial_y\partial_xV\,\delta y_j $$ {#eq:genf-linear-step}
với mỗi $j$. Ma trận $1 - \partial_x\partial_yV$ khả nghịch, vì ánh xạ $(x', y) \mapsto (x' - \partial_yV(x', y), y)$ là nghịch đảo của vi phôi $G_j(x, y) = (x', y)$. Vậy với mỗi $\delta z_j$ có đúng một nghiệm $\delta z_{j + 1}$. Nếu ta lấy đạo hàm của @eq:genf-step tại $z_j$ theo hướng $\delta z_j$, ta thấy rằng nghiệm này là $d\Phi_j(z_j)\,\delta z_j$.

Vậy $\ker S$ gồm các danh sách với $\delta z_{j + 1} = d\Phi_j(z_j)\,\delta z_j$ với mọi $j$ và $\delta z_N = \delta z_0$. Một danh sách như vậy được xác định bởi $\delta z_0$. Theo quy tắc dây chuyền, một vectơ $\delta z_0$ cho một danh sách đóng khi và chỉ khi $d\Phi(z_0)\,\delta z_0 = \delta z_0$.
:::

::: theorem thm:genf-nondegenerate-torus (Các ánh xạ không suy biến của xuyến) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $\varphi \in \operatorname{Ham}(T^{2n})$ sao cho mọi điểm bất động co rút được của nó đều không suy biến. Khi đó có ít nhất $4^n$ điểm như vậy.
:::

::: proof
Như trong chứng minh của @thm:genf-arnold-torus, các điểm bất động co rút được là các điểm tới hạn của $\mathcal{A}$ trên $T^{2n} \times \mathbb{R}^{2n(N - 1)}$. Theo @lem:genf-hessian tất cả đều không suy biến. Theo @prop:genf-morse-inequality với $m = 2n$ có ít nhất $2^{2n} = 4^n$ điểm.
:::

Chứng minh cho nhiều hơn thế. Ít nhất $\binom{2n}{q}$ điểm tới hạn có chỉ số $n(N - 1) + q$. Trong @ex:genf-two-steps các chỉ số là $1$, $2$, $2$ và $3$, và các cận với $q = 0, 1, 2$ là $1$, $2$ và $1$. Vậy ở đó các cận là chính xác.

::: check chk:genf-morse
1. Tìm các chỉ số của các điểm tới hạn của $\cos 2\pi x + \cos 2\pi y$ trên $T^2$, và so sánh chúng với các cận của @prop:genf-morse-inequality với $k = 0$.
2. Trong @fig:genf-morse, cặp trong hộp $P$ là gì sau phép đồng luân $v^+ \mapsto (1 - t)v^+$? Tính đối đồng điều của nó.
3. Vì sao @thm:genf-nondegenerate-torus không áp dụng cho ánh xạ đồng nhất của $T^{2n}$?
:::
