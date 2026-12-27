---
title: "Ánh xạ phủ và phép nâng"
source: content/G5-algebraic-topology/04-covering-spaces/02-covr-lifting.md
source_hash: "07e67400"
translator: agent
reviewed_by: ""
---

Mục này đặt tên cho tính chất chung của năm ví dụ và chứng minh các định lý nâng của Mục 2.5 cho tính chất đó.

## Ánh xạ phủ

::: definition def:covr-covering (Ánh xạ phủ)
Cho $p \colon \tilde{X} \to X$ là một ánh xạ. Một tập mở $U \subseteq X$ là **được phủ đều** bởi $p$ khi $p^{-1}(U)$ là hợp của các tập mở rời nhau $V_\alpha$ và $p$ ánh xạ mỗi $V_\alpha$ đồng phôi lên $U$. Các tập $V_\alpha$ là các lá nằm trên $U$. Ánh xạ $p$ là một **ánh xạ phủ** khi mỗi điểm của $X$ có một lân cận mở được phủ đều. Khi đó $\tilde{X}$, cùng với ánh xạ $p$, là một **không gian phủ** của $X$. Với $x \in X$, tập $p^{-1}(x)$ là thớ trên $x$.
:::

::: lean def:covr-covering
:::

@fig:covr-evenly-covered cho thấy một tập được phủ đều. Một tập con mở của một tập được phủ đều cũng được phủ đều. Ta không đòi hỏi $p$ là toàn ánh, và thớ trên một điểm có thể rỗng. Một ánh xạ phủ là một phép đồng phôi địa phương: mỗi điểm $\tilde{x}$ nằm trong một lá $V$, và $p$ ánh xạ $V$ đồng phôi lên một tập mở. Vậy $p$ là một ánh xạ mở, và các thớ là các không gian con rời rạc của $\tilde{X}$.

::: figure fig:covr-evenly-covered {fig=g5-covr-evenly-covered width=0.8}
Một tập được phủ đều. Không gian đáy $X$ nằm ở dưới cùng, với một tập mở $U$. Phía trên nó, $p^{-1}(U)$ là hợp của ba tập mở rời nhau $V_1$, $V_2$ và $V_3$, và các mũi tên cho thấy $p$ ánh xạ mỗi tập đó lên $U$. Điểm $x$ của $U$ có một nghịch ảnh trong mỗi lá.
:::

::: lemma lem:covr-sheets-constant (Số lá) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ. Số điểm của thớ $p^{-1}(x)$ là hằng số địa phương theo $x$. Nếu $X$ liên thông, số đó như nhau với mọi $x \in X$, và nếu thêm nữa $\tilde{X}$ khác rỗng, thì $p$ là toàn ánh.
:::

::: proof
Cho $U$ là một tập mở được phủ đều. Mỗi lá trên $U$ giao thớ trên một điểm $x \in U$ tại đúng một điểm, và các lá rời nhau. Vậy với mọi $x \in U$, thớ có số điểm bằng số lá trên $U$. Do đó, với mỗi bản số $\kappa$, tập các điểm $x$ có thớ gồm $\kappa$ điểm là tập mở. Các tập này rời nhau và phủ $X$. Nếu $X$ liên thông, một trong số chúng là $X$ (@prop:tcon-clopen). Nếu $\tilde{X}$ khác rỗng, thì có một thớ khác rỗng, và khi đó không thớ nào rỗng.
:::

Với $X$ liên thông, số này là số lá của $p$, và $p$ là một phủ $n$ lá khi số đó là $n$. Phủ tầm thường $X \times D \to X$, $(x, d) \mapsto x$, với $D$ là một không gian rời rạc, có $|D|$ lá, và chính $X$ được phủ đều. Mỗi phép đồng phôi là một ánh xạ phủ $1$ lá.

Ánh xạ $p$ của @eq:fgrp-p, thu hẹp lên khoảng mở $(0, 3)$, là một phép đồng phôi địa phương lên $S^1$ nhưng không phải là một ánh xạ phủ. Thớ trên $p(\frac12)$ có ba điểm $\frac12$, $\frac32$ và $\frac52$, nhưng thớ trên $(1, 0)$ chỉ có hai điểm $1$ và $2$. Điều này mâu thuẫn với @lem:covr-sheets-constant.

## Phép nâng

::: definition def:covr-lift (Phép nâng của một ánh xạ)
Cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ và cho $f \colon Y \to X$ là một ánh xạ. Một **phép nâng** của $f$ là một ánh xạ $\tilde{f} \colon Y \to \tilde{X}$ với $p \circ \tilde{f} = f$.
:::

::: lean def:covr-lift
:::

::: proposition prop:covr-unique-lift (Tính duy nhất của phép nâng)
Cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ, cho $Y$ là một không gian liên thông, và cho $\tilde{f}_1, \tilde{f}_2 \colon Y \to \tilde{X}$ là hai phép nâng của cùng một ánh xạ $f \colon Y \to X$. Nếu $\tilde{f}_1$ và $\tilde{f}_2$ trùng nhau tại một điểm, thì $\tilde{f}_1 = \tilde{f}_2$.
:::

::: proof
Cho $A$ là tập các điểm $y \in Y$ với $\tilde{f}_1(y) = \tilde{f}_2(y)$. Cho $y \in Y$, cho $U$ là một lân cận được phủ đều của $f(y)$, và cho $V_1$ và $V_2$ là các lá trên $U$ chứa $\tilde{f}_1(y)$ và $\tilde{f}_2(y)$. Tập $N = \tilde{f}_1^{-1}(V_1) \cap \tilde{f}_2^{-1}(V_2)$ là một lân cận mở của $y$.

Nếu $y \in A$, thì $V_1 = V_2$. Với $z \in N$, các điểm $\tilde{f}_1(z)$ và $\tilde{f}_2(z)$ nằm trong $V_1$ và có cùng ảnh $f(z)$, và $p$ đơn ánh trên $V_1$, nên chúng bằng nhau. Như thế $N \subseteq A$. Nếu $y \notin A$, thì $V_1 \ne V_2$, vì $p$ đơn ánh trên một lá và hai điểm có cùng ảnh. Các lá rời nhau, nên $\tilde{f}_1(z) \ne \tilde{f}_2(z)$ với mọi $z \in N$. Như thế $N$ không giao $A$. Vậy $A$ vừa mở vừa đóng. Nó khác rỗng, và $Y$ liên thông, nên $A = Y$.
:::

::: lean prop:covr-unique-lift
:::

Định lý chính của mục này là dạng tổng quát của @prop:fgrp-homotopy-lifting, với cùng một chứng minh.

::: theorem thm:covr-homotopy-lifting (Nâng đồng luân)
Cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ, cho $F \colon Y \times I \to X$ là một ánh xạ, và cho $\tilde{f} \colon Y \to \tilde{X}$ là một phép nâng của $y \mapsto F(y, 0)$. Có đúng một phép nâng $\tilde{F} \colon Y \times I \to \tilde{X}$ của $F$ với $\tilde{F}(y, 0) = \tilde{f}(y)$ với mọi $y \in Y$.
:::

::: proof
*Các phép nâng gần một điểm.* Cố định $y_0 \in Y$. Mỗi điểm $(y_0, t)$ có một lân cận mở $N_t \times J_t$, với $J_t$ là một khoảng mở của $I$, mà $F$ ánh xạ vào một tập được phủ đều. Các tập $J_t$ phủ khoảng compact $I$, nên hữu hạn tập trong số đó phủ nó, chẳng hạn với $t$ thuộc một tập hữu hạn $S$. Cho $N$ là giao của các tập $N_t$ với $t \in S$. Theo @thm:cpt-lebesgue-number có các điểm $0 = t_0 < t_1 < \dots < t_m = 1$ sao cho mỗi $[t_{i-1}, t_i]$ nằm trong một trong các khoảng $J_t$, $t \in S$. Khi đó $F$ ánh xạ $N \times [t_{i-1}, t_i]$ vào một tập được phủ đều $U_i$.

Ta định nghĩa $\tilde{F}$ trên $N \times [0, t_i]$ lần lượt với $i = 0, 1, \dots, m$, và ở mỗi bước ta thu nhỏ $N$. Với $i = 0$ ta đặt $\tilde{F}(y, 0) = \tilde{f}(y)$. Cho $i \ge 1$, và cho $\tilde{F}$ là một phép nâng của $F$ trên $N \times [0, t_{i-1}]$. Cho $V_i$ là lá trên $U_i$ chứa $\tilde{F}(y_0, t_{i-1})$. Ánh xạ $y \mapsto \tilde{F}(y, t_{i-1})$ liên tục trên $N$, nên ta có thể thay $N$ bằng lân cận mở nhỏ hơn của $y_0$ mà trên đó ánh xạ này lấy giá trị trong $V_i$. Trên $N \times [t_{i-1}, t_i]$ ta đặt
$$ \tilde{F}(y, t) = (p|_{V_i})^{-1} (F(y, t)) . $$ {#eq:covr-sheet-inverse}
Tại $t = t_{i-1}$ cả hai định nghĩa đều cho điểm duy nhất của $V_i$ nằm trên $F(y, t_{i-1})$, nên chúng trùng nhau. Hai mảnh đóng trong $N \times [0, t_i]$, nên $\tilde{F}$ liên tục ở đó, theo @thm:tmap-pasting. Sau $m$ bước ta có một lân cận mở $N_{y_0}$ của $y_0$ và một phép nâng $\tilde{F}_{y_0}$ của $F$ trên $N_{y_0} \times I$ với $\tilde{F}_{y_0}(y, 0) = \tilde{f}(y)$.

*Tính duy nhất trên các đoạn.* Với mỗi $y$, đường $t \mapsto F(y, t)$ trong $X$ có nhiều nhất một phép nâng bắt đầu tại $\tilde{f}(y)$, theo @prop:covr-unique-lift, vì $I$ liên thông. Vậy hai phép nâng của $F$ trùng nhau trên $Y \times \{0\}$ thì trùng nhau trên mỗi đoạn $\{y\} \times I$. Điều này chứng minh rằng $\tilde{F}$ là duy nhất.

*Dán.* Theo tính duy nhất trên các đoạn, các phép nâng $\tilde{F}_{y_0}$ và $\tilde{F}_{y_1}$ trùng nhau trên $(N_{y_0} \cap N_{y_1}) \times I$. Vậy chúng xác định một hàm $\tilde{F}$ duy nhất trên $Y \times I$. Hàm đó liên tục, vì nó liên tục trên mỗi tập mở $N_{y_0} \times I$, và các tập này phủ $Y \times I$.
:::

::: lean thm:covr-homotopy-lifting
:::

Định lý nói rằng mỗi ánh xạ phủ có **tính chất nâng đồng luân**. Trường hợp $Y$ là một điểm cho phép nâng các đường, và trường hợp $Y = I$ cho phép nâng các đồng luân của các đường.

::: corollary cor:covr-path-lifting (Nâng đường)
Cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ, cho $f$ là một đường trong $X$, và cho $\tilde{x} \in p^{-1}(f(0))$. Có đúng một phép nâng $\tilde{f}$ của $f$ với $\tilde{f}(0) = \tilde{x}$.
:::

::: proof
Áp dụng @thm:covr-homotopy-lifting với $Y$ là một điểm và $F(y, t) = f(t)$.
:::

::: lean cor:covr-path-lifting
:::

Đây là **tính chất nâng đường** của các ánh xạ phủ.

::: corollary cor:covr-path-homotopy (Phép nâng của các đường đồng luân)
Cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ, và cho $f$ và $g$ là các đường trong $X$ với $f \simeq g$ rel $\partial I$. Cho $\tilde{f}$ và $\tilde{g}$ là các phép nâng của chúng từ cùng một điểm $\tilde{x}$. Khi đó $\tilde{f}(1) = \tilde{g}(1)$, và $\tilde{f} \simeq \tilde{g}$ rel $\partial I$.
:::

::: proof
Cho $F \colon I \times I \to X$ là một đồng luân rel $\partial I$ từ $f$ tới $g$, với $F(s, 0) = f(s)$ và $F(s, 1) = g(s)$. Theo @thm:covr-homotopy-lifting với $Y = I$, nó có một phép nâng $\tilde{F}$ với $\tilde{F}(s, 0) = \tilde{f}(s)$. Đường $t \mapsto \tilde{F}(0, t)$ nâng đường hằng tại $f(0)$ và bắt đầu tại $\tilde{x}$. Đường hằng tại $\tilde{x}$ là một phép nâng như vậy, nên theo @prop:covr-unique-lift, $\tilde{F}(0, t) = \tilde{x}$ với mọi $t$. Tương tự, $\tilde{F}(1, t) = \tilde{f}(1)$ với mọi $t$. Đường $s \mapsto \tilde{F}(s, 1)$ nâng $g$ và bắt đầu tại $\tilde{x}$, nên nó là $\tilde{g}$. Như thế $\tilde{g}(1) = \tilde{F}(1, 1) = \tilde{f}(1)$, và $\tilde{F}$ là một đồng luân rel $\partial I$ từ $\tilde{f}$ tới $\tilde{g}$.
:::

::: lean cor:covr-path-homotopy
:::

## Tác động lên một thớ

Từ đây trở đi ta cố định một điểm gốc $x_0 \in X$ và một điểm $\tilde{x}_0$ của thớ $p^{-1}(x_0)$. Cho $\tilde{x} \in p^{-1}(x_0)$ và cho $f$ là một vòng tại $x_0$. Ta đặt
$$ \tilde{x} \cdot [f] = \tilde{f}(1) , \quad \text{where } \tilde{f} \text{ is the lift of } f \text{ with } \tilde{f}(0) = \tilde{x} . $$ {#eq:covr-fiber-action}
Điểm $\tilde{f}(1)$ nằm trên $f(1) = x_0$. Nó chỉ phụ thuộc vào lớp $[f]$, theo @cor:covr-path-homotopy. Phép nâng của một tích $f \cdot g$ từ $\tilde{x}$ là phép nâng của $f$ từ $\tilde{x}$ nối tiếp bởi phép nâng của $g$ từ $\tilde{x} \cdot [f]$. Vậy $\tilde{x} \cdot ([f] [g]) = (\tilde{x} \cdot [f]) \cdot [g]$, và vòng hằng tác động như ánh xạ đồng nhất. Đây là một tác động phải của $\pi_1(X, x_0)$ lên thớ, vì trong $f \cdot g$ vòng $f$ chạy trước. Với đường thẳng trên đường tròn, $\tilde{x} \cdot [f] = \tilde{x} + \deg f$.

::: proposition prop:covr-injective (Ánh xạ cảm sinh là đơn ánh)
Cho $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ là một ánh xạ phủ. Khi đó $p_* \colon \pi_1(\tilde{X}, \tilde{x}_0) \to \pi_1(X, x_0)$ là đơn ánh. Ảnh $H$ của nó gồm các lớp $[f]$ của các vòng $f$ tại $x_0$ mà phép nâng từ $\tilde{x}_0$ là một vòng, nên $H$ là nhóm con ổn định của $\tilde{x}_0$ đối với tác động @eq:covr-fiber-action.
:::

::: proof
Cho $\tilde{f}$ là một vòng tại $\tilde{x}_0$ với $p_* [\tilde{f}] = 1$. Khi đó $p \circ \tilde{f}$ đồng luân rel $\partial I$ với vòng hằng $c$ tại $x_0$. Phép nâng của $p \circ \tilde{f}$ từ $\tilde{x}_0$ là $\tilde{f}$, và phép nâng của $c$ từ $\tilde{x}_0$ là vòng hằng. Theo @cor:covr-path-homotopy chúng đồng luân rel $\partial I$, nên $[\tilde{f}] = 1$.

Nếu phép nâng $\tilde{f}$ của $f$ từ $\tilde{x}_0$ là một vòng, thì $[f] = p_* [\tilde{f}]$ nằm trong $H$. Ngược lại, cho $[f] = p_* [\tilde{g}]$ với một vòng $\tilde{g}$ tại $\tilde{x}_0$. Phép nâng của $p \circ \tilde{g}$ từ $\tilde{x}_0$ là $\tilde{g}$, một vòng. Vì $f \simeq p \circ \tilde{g}$ rel $\partial I$, phép nâng của $f$ từ $\tilde{x}_0$ kết thúc tại cùng điểm $\tilde{x}_0$, theo @cor:covr-path-homotopy.
:::

::: lean prop:covr-injective
:::

::: proposition prop:covr-sheets (Số lá) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ là một ánh xạ phủ với $\tilde{X}$ và $X$ liên thông đường, và cho $H = p_* \pi_1(\tilde{X}, \tilde{x}_0)$. Ánh xạ $H [f] \mapsto \tilde{x}_0 \cdot [f]$ là một song ánh từ tập các lớp kề phải của $H$ trong $\pi_1(X, x_0)$ lên thớ $p^{-1}(x_0)$. Vậy số lá của $p$ là chỉ số $[\pi_1(X, x_0) : H]$.
:::

::: proof
Với các vòng $f$ và $g$ tại $x_0$, các quy tắc của một tác động phải cho $\tilde{x}_0 \cdot [f] = \tilde{x}_0 \cdot [g]$ đúng khi $\tilde{x}_0 \cdot [f] [g]^{-1} = \tilde{x}_0$. Theo @prop:covr-injective, điều này đúng khi và chỉ khi $[f] [g]^{-1} \in H$, tức là khi $H [f] = H [g]$. Vậy ánh xạ được định nghĩa tốt và là đơn ánh. Cho $\tilde{x} \in p^{-1}(x_0)$. Vì $\tilde{X}$ liên thông đường, có một đường $\tilde{f}$ từ $\tilde{x}_0$ tới $\tilde{x}$. Khi đó $f = p \circ \tilde{f}$ là một vòng tại $x_0$, phép nâng của nó từ $\tilde{x}_0$ là $\tilde{f}$, và do đó $\tilde{x}_0 \cdot [f] = \tilde{x}$. Như thế ánh xạ là toàn ánh. Ánh xạ $g H \mapsto H g^{-1}$ là một song ánh từ các lớp kề trái lên các lớp kề phải, nên số lượng của chúng là chỉ số của @def:cos-index.
:::

Đây là định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer) cho tác động phải lên thớ, một tác động bắc cầu.

::: example ex:covr-sheets-examples (Lá và nhóm con)
Với ánh xạ lũy thừa $p_n(z) = z^n$ của @ex:covr-power, $p_n \circ \omega_1 = \omega_n$, nên $(p_n)_*$ ánh xạ phần tử sinh $[\omega_1]$ của $\pi_1(S^1) \cong \mathbb{Z}$ thành $[\omega_n] = n$ (@thm:fgrp-circle). Như thế $H = n \mathbb{Z}$, có chỉ số $n$, và $p_n$ có $n$ lá. Với đường thẳng trên đường tròn, $\mathbb{R}$ co rút được, nên $H = 0$, và thớ $\mathbb{Z}$ song ánh với $\pi_1(S^1)$. Song ánh này là bậc của @def:fgrp-loop-degree.

Với cây trên hình số tám, $\Gamma$ là cây tối đại của chính nó, nên $\pi_1(\Gamma)$ tầm thường theo @thm:svk-graph-free, và $H$ cũng vậy. Tác động gửi đỉnh $1$ tới đỉnh $1 \cdot [w] = w$, nên @prop:covr-sheets cho song ánh giữa $F_2$ và các đỉnh.
:::

Nhóm con $H$ phụ thuộc vào cách chọn $\tilde{x}_0$ trong thớ, nhưng chỉ sai khác một phép liên hợp.

::: lemma lem:covr-conjugate (Đổi điểm của thớ) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ, cho $\tilde{x}_0, \tilde{x}_1 \in p^{-1}(x_0)$, và cho $\tilde{x}_1 = \tilde{x}_0 \cdot [g]$. Khi đó
$$ p_* \pi_1(\tilde{X}, \tilde{x}_1) = [g]^{-1} \, p_* \pi_1(\tilde{X}, \tilde{x}_0) \, [g] . $$ {#eq:covr-conjugate}
Nếu $\tilde{X}$ liên thông đường, các nhóm con $p_* \pi_1(\tilde{X}, \tilde{x})$ với các điểm $\tilde{x}$ của thớ tạo thành trọn một lớp liên hợp các nhóm con của $\pi_1(X, x_0)$.
:::

::: proof
Cho $\tilde{g}$ là phép nâng của $g$ từ $\tilde{x}_0$, một đường tới $\tilde{x}_1$. Theo @thm:fgrp-basepoint, mỗi lớp vòng tại $\tilde{x}_1$ là $\beta_{\tilde{g}} [\tilde{f}] = [\bar{\tilde{g}} \cdot \tilde{f} \cdot \tilde{g}]$ với một vòng $\tilde{f}$ tại $\tilde{x}_0$. Ảnh của nó qua $p_*$ là $[g]^{-1} \, p_* [\tilde{f}] \, [g]$. Điều này chứng minh @eq:covr-conjugate. Nếu $\tilde{X}$ liên thông đường, mỗi $[g]$ đều xuất hiện: $\tilde{x}_0 \cdot [g]$ là một điểm nào đó của thớ, và theo chứng minh của @prop:covr-sheets mỗi điểm của thớ đều có dạng này.
:::

::: check chk:covr-lifting
1. Cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ và cho $A \subseteq X$ là một không gian con. Thu hẹp $p^{-1}(A) \to A$ có phải là một ánh xạ phủ không?
2. Với ánh xạ $z \mapsto z^3$, hãy tính $1 \cdot [\omega_1]$, $1 \cdot [\omega_2]$ và $1 \cdot [\omega_3]$, với tác động @eq:covr-fiber-action.
3. Hãy dùng @prop:covr-sheets để chứng tỏ rằng một ánh xạ phủ $p \colon \tilde{X} \to X$ giữa các không gian liên thông đường với $X$ đơn liên có một lá.
:::
