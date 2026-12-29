---
title: "Ánh xạ và bảng đối chiếu"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/06-stn-maps.md
source_hash: "5b65696f"
translator: agent
reviewed_by: ""
---

Cho $h \colon A \to B$ là một đồng cấu đại số Boole. Với một siêu lọc $V$ của $B$, đặt
$$ h^*(V) = h^{-1}(V) = \{ a \in A : h(a) \in V \} . $$ {#eq:stn-dual-map}
Ánh xạ $h^*$ đi từ $S(B)$ tới $S(A)$, ngược chiều với $h$, như @fig:stn-maps vẽ.

::: figure fig:stn-maps {fig=a14-stn-maps width=0.8}
Một đồng cấu $h \colon A \to B$ và ánh xạ đối ngẫu $h^* \colon S(B) \to S(A)$ của nó. Nghịch ảnh của một tập cơ sở $\widehat{a}$ qua $h^*$ là tập cơ sở $\widehat{h(a)}$.
:::

::: theorem thm:stn-maps (Đồng cấu và ánh xạ liên tục) {lean="none: Mathlib has BoolAlg and Profinite at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch03Stone.lean"}
Cho $A$, $B$ và $C$ là các đại số Boole.

1. Với mỗi đồng cấu $h \colon A \to B$, ánh xạ $h^*$ của @eq:stn-dual-map là một ánh xạ liên tục từ $S(B)$ tới $S(A)$, và $(h^*)^{-1}(\widehat{a}) = \widehat{h(a)}$ với mỗi $a \in A$.
2. Với mỗi ánh xạ liên tục $f \colon S(B) \to S(A)$, chỉ có đúng một đồng cấu $h \colon A \to B$ thỏa mãn $h^*$ bằng ánh xạ này.
3. Với các đồng cấu $h \colon A \to B$ và $g \colon B \to C$, ta có $(g \circ h)^* = h^* \circ g^*$, và ánh xạ đồng nhất của $A$ cho ánh xạ đồng nhất của $S(A)$.
4. Ảnh của $h^*$ là tập đóng gồm các siêu lọc chứa lọc $h^{-1}(1)$. Ánh xạ $h^*$ là toàn ánh khi và chỉ khi $h$ là đơn ánh. Nó là đơn ánh khi và chỉ khi $h$ là toàn ánh, và khi đó nó là một phép đồng phôi từ $S(B)$ lên ảnh của nó.
:::

::: proof
(1) Cho $V \in S(B)$. Vì $h$ bảo toàn $1$, $\wedge$ và thứ tự, $h^{-1}(V)$ là một lọc. Nó là lọc thực sự, vì $h(0) = 0 \notin V$. Với mỗi $a$, tập $V$ chứa $h(a)$ hoặc $h(a)' = h(a')$, nên $h^{-1}(V)$ chứa $a$ hoặc $a'$. Theo @prop:stn-prime-ultrafilter, nó là một siêu lọc. Tiếp theo, $V \in (h^*)^{-1}(\widehat{a})$ khi và chỉ khi $a \in h^{-1}(V)$, tức là khi $h(a) \in V$. Vậy nghịch ảnh của mỗi tập mở cơ sở là mở.

(2) Cho $f$ liên tục. Với $a \in A$, tập $f^{-1}(\widehat{a})$ vừa mở vừa đóng. Theo @thm:stn-stone-space, chỉ có đúng một $b \in B$ thỏa mãn nó bằng $\widehat{b}$; đặt $h(a) = b$. Các ánh xạ $a \mapsto \widehat{a}$, $K \mapsto f^{-1}(K)$ và $\widehat{b} \mapsto b$ bảo toàn các phép toán, nên $h$ là một đồng cấu. Với $V \in S(B)$ và $a \in A$,
$$ a \in h^*(V) \iff V \in \widehat{h(a)} = f^{-1}(\widehat{a}) \iff a \in f(V) . $$
Vậy $h^* = f$. Nếu cũng có $k^* = f$, thì theo (1), $\widehat{k(a)} = f^{-1}(\widehat{a}) = \widehat{h(a)}$, nên $k(a) = h(a)$ theo @thm:stn-stone-space.

(3) Điều này đúng vì $(g \circ h)^{-1}(W) = h^{-1}(g^{-1}(W))$.

(4) Nếu $h(a) = 1$ thì $a \in h^*(V)$ với mỗi $V$. Ngược lại, cho $U \in S(A)$ chứa $h^{-1}(1)$. Nếu $h(u) = 0$ với $u \in U$, thì $h(u') = 1$, nên $u' \in U$ và $0 = u \wedge u' \in U$, điều này sai. Vậy tập các $b \ge h(u)$, $u \in U$, là một lọc thực sự của $B$. Theo @thm:bool-ultrafilter-lemma, có một siêu lọc $V$ chứa nó. Khi đó $U \subseteq h^{-1}(V)$, và cả hai đều là siêu lọc, nên $h^*(V) = U$. Ảnh là giao của các tập đóng $\widehat{a}$ với $h(a) = 1$, nên nó đóng.

Cho $h$ là đơn ánh. Khi đó $h(a) = 1 = h(1)$ cho $a = 1$, nên $h^{-1}(1) = \{1\}$, và $h^*$ là toàn ánh. Ngược lại, cho $h^*$ là toàn ánh, và cho $h(a) = h(b)$. Đặt $c = (a \wedge b') \vee (a' \wedge b)$; khi đó $h(c) = 0$. Giả sử $c \ne 0$. Theo @thm:bool-ultrafilter-lemma, có một siêu lọc $U$ chứa $\mathord{\uparrow} c$. Khi đó $U = h^*(V)$ với ít nhất một $V$, và $h(c) = 0 \in V$, điều này sai. Vậy $c = 0$. Khi đó $a \wedge b' = 0$ và $a' \wedge b = 0$, nên $a \le b$ và $b \le a$. Do đó $h$ là đơn ánh.

Cho $h$ là toàn ánh, và cho $V \ne W$ trong $S(B)$. Có một $b$ thuộc $V \setminus W$. Nếu $b = h(a)$ thì $a \in h^*(V) \setminus h^*(W)$. Vậy $h^*$ là đơn ánh. Ảnh của nó compact (@thm:tcpt-image), nên nó đóng (@thm:tcpt-compact-closed). Theo @thm:tcpt-homeomorphism, $h^*$ là một phép đồng phôi lên ảnh của nó.

Ngược lại, cho $h^*$ là đơn ánh, và cho $D = h(A)$, một đại số con của $B$. Phân tích $h = \iota \circ \pi$, với $\pi \colon A \to D$ là toàn ánh và $\iota \colon D \to B$ là ánh xạ bao hàm. Theo (3), $h^* = \pi^* \circ \iota^*$, nên $\iota^*$ là đơn ánh. Nó là toàn ánh, vì $\iota$ là đơn ánh. Vậy $\iota^*$ là một song ánh liên tục từ không gian compact $S(B)$ lên không gian Hausdorff $S(D)$. Theo @thm:tcpt-homeomorphism, nó là một phép đồng phôi. Cho $b \in B$. Tập $\iota^*(\widehat{b})$ vừa mở vừa đóng, nên nó là tập cơ sở của ít nhất một $a \in D$ (@thm:stn-stone-space). Khi đó theo (1), $\widehat{b}$ là tập cơ sở của $\iota(a) = a$ trong $S(B)$. Vậy $b = a \in D$ theo @thm:stn-stone-space, và $h$ là toàn ánh.
:::

Ngược lại, một ánh xạ liên tục $f \colon X \to Y$ giữa hai không gian Boole cho đồng cấu $f^{-1} \colon \operatorname{Clop} Y \to \operatorname{Clop} X$. Ký hiệu các phép đồng phôi của @thm:stn-recover là $\varepsilon_X$ và $\varepsilon_Y$. Với $x \in X$,
$$ (f^{-1})^*(\varepsilon_X(x)) = \{ K \in \operatorname{Clop} Y : x \in f^{-1}(K) \} = \varepsilon_Y(f(x)) . $$ {#eq:stn-square}
Vậy $\varepsilon_Y \circ f = (f^{-1})^* \circ \varepsilon_X$, như @fig:stn-square vẽ. Do đó $f \mapsto f^{-1}$ là một song ánh giữa các ánh xạ liên tục $X \to Y$ và các đồng cấu $\operatorname{Clop} Y \to \operatorname{Clop} X$. Thật vậy, $f^{-1}$ xác định $f$, vì $\varepsilon_Y$ là đơn ánh. Với một đồng cấu $h$, ánh xạ $f = \varepsilon_Y^{-1} \circ h^* \circ \varepsilon_X$ liên tục. Theo hình vuông trên, $(f^{-1})^* \circ \varepsilon_X = h^* \circ \varepsilon_X$, nên $(f^{-1})^* = h^*$, và $f^{-1} = h$ theo phần (2). Một đẳng cấu $h$ có ánh xạ ngược $h^{-1}$, và theo (3), ánh xạ $(h^{-1})^*$ là ánh xạ ngược của $h^*$. Vậy các đại số đẳng cấu có các không gian Stone đồng phôi. Phép tương ứng giữa các đại số Boole và các không gian Boole, và giữa các đồng cấu và các ánh xạ liên tục theo chiều ngược lại, là **đối ngẫu Stone**.

::: figure fig:stn-square {fig=a14-stn-square width=0.55}
Một ánh xạ liên tục $f \colon X \to Y$ giữa hai không gian Boole và ánh xạ đối ngẫu của $f^{-1}$. Hai đường đi từ $X$ tới $S(\operatorname{Clop} Y)$ cho cùng một ánh xạ, nên $\varepsilon_Y \circ f = (f^{-1})^* \circ \varepsilon_X$.
:::

::: example ex:stn-finite-maps (Ánh xạ giữa các tập hữu hạn)
Cho $X$ là một tập hữu hạn. Mỗi siêu lọc $U$ của $\mathcal{P}(X)$ chứa $X$, hợp của các tập $\{x\}$. Vì $U$ nguyên tố, nó chứa một tập $\{x\}$, và khi đó $U = \mathord{\uparrow} \{x\}$. Vậy $x \mapsto \mathord{\uparrow} \{x\}$ đồng nhất $X$ với $S(\mathcal{P}(X))$, một không gian rời rạc.

Cho $f \colon Y \to X$ là một ánh xạ giữa hai tập hữu hạn, và cho $h = f^{-1} \colon \mathcal{P}(X) \to \mathcal{P}(Y)$. Với $y \in Y$,
$$ h^*(\mathord{\uparrow} \{y\}) = \{ a \subseteq X : y \in f^{-1}(a) \} = \mathord{\uparrow} \{f(y)\} . $$
Vậy $h^*$ chính là $f$. Ánh xạ $h$ là đơn ánh khi và chỉ khi $f$ là toàn ánh, và $h$ là toàn ánh khi và chỉ khi $f$ là đơn ánh, đúng như phần (4) của @thm:stn-maps dự đoán. Ví dụ, cho $X = \{1, 2\}$ và $Y = \{1, 2, 3\}$, và cho $f$ biến $1$ thành $1$, và biến $2$ và $3$ thành $2$. Khi đó $h(\{2\}) = \{2, 3\}$, và $h$ là đơn ánh.
:::

Kết quả tiếp theo thêm các mục mới vào bảng đối chiếu.

::: proposition prop:stn-dictionary (Lọc, iđêan và tích) {lean="none: Mathlib has Order.PFilter and TopologicalSpace.Clopens at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch03Stone.lean"}
Cho $A$ và $B$ là các đại số Boole, và cho $S = S(A)$.

1. Ánh xạ $F \mapsto \bigcap_{a \in F} \widehat{a}$ là một song ánh từ tập các lọc của $A$ lên tập các tập con đóng của $S$. Nó đảo ngược quan hệ bao hàm. Ánh xạ ngược của nó biến $K$ thành $\{a : K \subseteq \widehat{a}\}$.
2. Ánh xạ $I \mapsto \bigcup_{a \in I} \widehat{a}$ là một song ánh từ tập các iđêan của $A$ lên tập các tập con mở của $S$. Nó bảo toàn quan hệ bao hàm.
3. Không gian $S(A \times B)$ là hợp của hai tập vừa mở vừa đóng rời nhau, lần lượt đồng phôi với $S(A)$ và $S(B)$.
:::

::: proof
(1) Đặt $c(F) = \bigcap_{a \in F} \widehat{a}$, một tập đóng, và $\varphi(K) = \{a : K \subseteq \widehat{a}\}$, một lọc theo @eq:stn-hat-laws. Theo các định nghĩa, $K \subseteq c(\varphi(K))$. Cho $U \notin K$. Vì $K$ đóng, có một tập cơ sở $\widehat{a}$ chứa $U$ và rời nhau với $K$. Khi đó $a' \in \varphi(K)$ và $a' \notin U$, nên $U \notin c(\varphi(K))$. Do đó $c(\varphi(K)) = K$.

Theo các định nghĩa, $F \subseteq \varphi(c(F))$. Cho $a \notin F$. Nếu $f \wedge a' = 0$ với ít nhất một $f \in F$, thì $f \le a$ và $a \in F$. Vậy tập các $x \ge f \wedge a'$, $f \in F$, là một lọc thực sự. Theo @thm:bool-ultrafilter-lemma, có một siêu lọc $U$ chứa nó. Khi đó $U \in c(F)$ và $U \notin \widehat{a}$, nên $a \notin \varphi(c(F))$. Do đó $\varphi(c(F)) = F$. Cả hai ánh xạ đều đảo ngược quan hệ bao hàm.

(2) Với một iđêan $I$, tập $J = \{a' : a \in I\}$ là một lọc, và mỗi lọc đều có dạng này. Một siêu lọc $U$ không thuộc $c(J)$ khi và chỉ khi $a' \notin U$ với ít nhất một $a \in I$, tức là khi $a \in U$. Vậy $\bigcup_{a \in I} \widehat{a}$ là phần bù của $c(J)$, và (2) suy ra từ (1).

(3) Cho $p \colon A \times B \to A$ và $q \colon A \times B \to B$ là các phép chiếu, cả hai đều là toàn ánh. Theo @thm:stn-maps (4), các ánh xạ $p^*$ và $q^*$ là các phép đồng phôi lên các không gian con đóng. Đặt $e = (1, 0)$, vậy $e' = (0, 1)$. Mỗi $p^*(U) = p^{-1}(U)$ chứa $e$. Ngược lại, cho $V$ là một siêu lọc với $e \in V$, và cho $U$ là tập các $a$ với $(a, 0) \in V$. Nếu $(a, b) \in V$ thì $(a, 0) = (a, b) \wedge e \in V$. Vậy $U$ là một lọc thực sự, và $U \ni a$ hoặc $U \ni a'$, vì $(a, 0) \vee (a', 0) = e \in V$ và $V$ nguyên tố. Vậy $U$ là một siêu lọc (@prop:bool-ultrafilter-char). Khi đó $V \subseteq p^{-1}(U)$, nên $V = p^*(U)$. Do đó ảnh của $p^*$ là $\widehat{e}$, và tương tự, ảnh của $q^*$ là $\widehat{e'}$.
:::

Với một lọc $F$, tập đóng $\bigcap_{a \in F} \widehat{a}$ là tập các siêu lọc chứa $F$. Một lọc chính $\mathord{\uparrow} a$ cho tập vừa mở vừa đóng $\widehat{a}$. @fig:stn-dictionary tập hợp bảng đối chiếu. Một số mục được chứng minh sau, ở @exr:stn-atoms, @exr:stn-finite, @exr:stn-metrizable và @exr:stn-subalgebras, và ở @sec:stn-complete.

::: figure fig:stn-dictionary {fig=a14-stn-dictionary width=0.9}
Bảng đối chiếu của đối ngẫu Stone. Mỗi mục bên trái là một khái niệm cho một đại số Boole $A$. Mục bên phải là khái niệm tương ứng cho không gian Stone $S(A)$.
:::

::: check chk:stn-maps

1. Cho $h \colon \{0, 1\} \to B$ là đồng cấu duy nhất. $h^*$ là gì?
2. Tập đóng nào ứng với lọc $\{1\}$, và tập đóng nào ứng với lọc $A$?
:::
