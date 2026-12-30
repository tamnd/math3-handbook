---
title: "Lời giải"
source: content/A18-noncommutative-rings/05-primitive-rings-density/solutions.md
source_hash: "59e7ef4f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prmt-opening
1. Công thức cho $m = 1$ với $g_0 = 1$ và $g_1 = 0$ cho $a = 1 - x \partial$. Thử lại: $a(1) = 1$ và $a(x) = x - x = 0$.
2. Mọi toán tử đều là $\mathbb{Q}$-tuyến tính, nên $a(2) = 2 a(1) = 2 \neq 0$.
3. @eq:prmt-triangular cho $p_0 = 0$, $p_1 = 0$ và $p_2 = \frac12$. Vậy $a = \frac12 \partial^2$, và $a(x^2) = 1$.
:::

::: answer chk:prmt-primitive
1. Không. Vành $\mathbb{Z}/4$ giao hoán và không phải là trường, vì $2 \cdot 2 = 0$, nên @prop:prmt-basic, phần 3, loại trừ nó. Một iđêan nguyên thủy $P$ của một vành giao hoán có vành thương $R/P$ là một trường, cũng theo phần đó, nên $P$ tối đại; và một iđêan tối đại là nguyên thủy theo phần 4. Vậy các iđêan nguyên thủy của $\mathbb{Z}/12$ là $2\mathbb{Z}/12$ và $3\mathbb{Z}/12$.
2. Các ánh xạ của $\mathbb{Q}^2$ giao hoán với mọi ma trận là các phép nhân với một vô hướng, nên $D = \mathbb{Q}$. Một ánh xạ $\varphi$ giao hoán với $E_{11}$ và $E_{22}$ là ánh xạ chéo, và một ánh xạ chéo giao hoán với $E_{12}$ có các phần tử trên đường chéo bằng nhau.
3. Nếu $rV = 0$, thì $rv = 0$. Với $v = e_1$, tập $\operatorname{Ann}(e_1)$ là tập các ma trận có cột thứ nhất bằng $0$. Nó chứa $E_{12} \neq 0$, trong khi $\operatorname{Ann}(\mathbb{Q}^2) = 0$.
:::

::: answer chk:prmt-density
1. $r = \frac12 \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix}$. Khi đó $r v_1 = 0$ và $r v_2 = \frac12 (2, 0)^{\mathsf{T}} = e_1$.
2. Trường hợp $n = 1$: một $v$ khác không là độc lập trên $D$, nên với mỗi $w \in V$ có một $r$ với $rv = w$.
3. Các ánh xạ $\mathbb{H}$-tuyến tính của $\mathbb{H}$ là các phép nhân bên phải $v \mapsto vq$, nên $D = \mathbb{H}$, tác động bằng phép nhân bên phải. Các vectơ $1$ và $i$ phụ thuộc trên $D$, vì $i = 1 \cdot i$, nên không áp dụng được định lý. Thực ra $r \cdot 1 = 1$ buộc $r = 1$, và khi đó $r \cdot i = i \neq j$. Vậy không có $r$ nào như vậy.
:::

::: answer chk:prmt-structure
1. Một vành hữu hạn là Artin trái, vì nó có hữu hạn iđêan trái. Theo @prop:prmt-artinian, $R \cong M_n(D)$ với một vành chia $D$, và $D$ hữu hạn. Theo định lý nhỏ Wedderburn (A6, @thm:csa-little-wedderburn), $D$ là một trường hữu hạn $\mathbb{F}_q$.
2. $R_W$ là tập các ma trận có các phần tử ở vị trí $(3, 1)$ và $(3, 2)$ bằng $0$, vì hai cột đầu tiên phải nằm trong $W$. $\operatorname{Ann}(W)$ là tập các ma trận có hai cột đầu tiên bằng $0$. Vành thương là $M_2(\mathbb{Q})$, tức góc trên bên trái.
3. Đại số Weyl $A_1(\mathbb{Q})$ (@ex:prmt-matrix, @prop:weya-not-artinian), hoặc $\operatorname{End}_k(V)$ với một không gian có số chiều đếm được (@ex:prmt-end-countable).
:::

::: answer chk:prmt-semiprimitive
1. Như trong @chk:prmt-primitive, các iđêan nguyên thủy là $2\mathbb{Z}/12$ và $3\mathbb{Z}/12$. Giao của chúng là $J(\mathbb{Z}/12) = 6\mathbb{Z}/12$.
2. Có. Các iđêan $(t - a)$ với $a \in \mathbb{Q}$ là tối đại, nên chúng nguyên thủy. Một đa thức thuộc tất cả các iđêan này có vô hạn nghiệm, nên nó bằng $0$. Vậy $J(\mathbb{Q}[t]) = 0$.
3. Không. Trường $\mathbb{Q}$ là nửa nguyên thủy. Vành con $\mathbb{Z}_{(p)}$ của nó là một vành địa phương, và căn Jacobson của vành này là iđêan tối đại $p\mathbb{Z}_{(p)} \neq 0$.
:::

::: answer chk:prmt-commutativity
1. $E_{12} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Ở đây $E_{12}^n = 0 \neq E_{12}$ với mọi $n \geq 2$.
2. Viết $x = (u, v)$. Luôn có $u^2 = u$. Nếu $v \in \{0, 1\}$, thì $v^2 = v$ và $n(x) = 2$. Nếu $v \notin \mathbb{F}_2$, thì $v^2 \neq v$ và $v^3 = 1 \neq v$, trong khi $v^4 = v$, nên $n(x) = 4$. Vậy bốn phần tử có $n(x) = 2$ và bốn phần tử có $n(x) = 4$.
3. Phần tử $a$ là một nghiệm của $t^{n(a)} - t$, nên $F$ được sinh bởi $1, a, \dots, a^{n(a) - 1}$ và có nhiều nhất $p^{n(a)}$ phần tử. Trong $\mathbb{F}_p[t]$, các lũy thừa của $t$ độc lập.
:::

::: answer chk:prmt-amitsur
1. Đa thức $0$ triệt tiêu mọi phần tử, nên khi đó $p(a) = 0$ không nói gì về $a$. Một số hạng có $\lambda_i = 0$ không có điểm $1/\lambda_i$, nên chứng minh dùng một chỉ số $i$ mà $\lambda_i \neq 0$ và $c_i \neq 0$.
2. $R$ là vành địa phương với iđêan tối đại $(t)$, nên $J(R) = (t)$. Vì $(1 - \lambda t)(1 + \lambda t) = 1 - \lambda^2 t^2 = 1$, ta được $u_\lambda = 1 + \lambda t$. Khi đó $u_0 - 2 u_1 + u_2 = 1 - 2 - 2t + 1 + 2t = 0$.
3. Trường $\mathbb{R}$ không đóng đại số. Ở đây $\dim_{\mathbb{R}} R = 2 < \lvert \mathbb{R} \rvert$, nhưng $\operatorname{End}_{\mathbb{C}}(\mathbb{C})$ là tập các phép nhân với các số phức, tức là $\mathbb{C} \neq \mathbb{R}$.
:::

::: answer chk:prmt-examples
1. $x^2 y e_2 = x^2 e_5 = e_3$. Ta lấy từ $x y^2$: nó đưa $e_1$ tới $e_2$, rồi tới $e_5$, rồi tới $e_4$.
2. $p_{yx} = q \circ s$, nên $p_{yx}(i) = (i - 1)^2 + 1 = i^2 - 2i + 2$. Tính trực tiếp, $yx e_3 = y e_2 = e_5$, và $p_{yx}(3) = 5$.
3. Với $g(S) = S - 1$, lũy thừa thấp nhất là $S^0$ với hệ số $-1 \neq 0$, nên $S - 1$ có hạng vô hạn, theo lập luận của @ex:prmt-shift. Cho $P$ là tập các $f + (S - 1) h(S)$ với $f \in F$ và $h(S) \in k[S, S^{-1}]$. Nó là nghịch ảnh của iđêan $(t - 1)$ qua $R \to R/F \cong k[t, t^{-1}]$, nên nó là một iđêan. Nó chứa $F$, và nó khác $F$, vì $S - 1 \in P$ và $S - 1 \notin F$.
:::

::: answer chk:prmt-next
1. Phần 3, dựa trên phần 2. Nếu $\dim V_D$ vô hạn, thì mọi $M_m(D)$ đều là vành thương của một vành con của $R$, và một đồng nhất thức của $R$ đúng trong các vành con và các vành thương. Vậy mọi $M_m(D)$ sẽ thỏa đồng nhất thức đó.
2. Thứ nhất, một vành potent có $J(R) = 0$, nên nó là một tích trực tiếp con của các vành nguyên thủy trái (@prop:prmt-radical). Thứ hai, một vành potent nguyên thủy trái là một vành chia, theo @thm:prmt-structure.
:::

## Bài tập

::: solution exr:prmt-integers
Cả hai vành đều giao hoán và không phải là trường: $2$ không có nghịch đảo trong $\mathbb{Z}$, và $(1, 0)(0, 1) = 0$ trong $\mathbb{Q} \times \mathbb{Q}$. Theo @prop:prmt-basic, phần 3, không vành nào là nguyên thủy trái. Môđun $\mathbb{Z}/p$ là đơn trên $\mathbb{Z}$, với linh hóa tử $p\mathbb{Z}$. Môđun $\mathbb{Q}$ với $(a, b) \cdot c = ac$ là đơn trên $\mathbb{Q} \times \mathbb{Q}$, với linh hóa tử $0 \times \mathbb{Q}$.
:::

::: solution exr:prmt-matrix-ring
Cho $v \in D^n$ với $v_j \neq 0$, và cho $w \in D^n$. Gọi $A$ là ma trận có cột $j$ là $w v_j^{-1}$ và các cột khác bằng $0$. Khi đó $A v = w v_j^{-1} v_j = w$. Vậy $M_n(D) v = D^n$ với mọi $v \neq 0$, và $D^n$ là đơn. Nếu $A$ triệt tiêu mọi cột, thì $A e_j = 0$ là cột $j$ của $A$, nên $A = 0$, và môđun này trung thành.

Với $d \in D$, các phần tử của $A(vd)$ là $\sum_l a_{il} v_l d = (Av)_i d$. Vậy $v \mapsto vd$ là $M_n(D)$-tuyến tính. Đây là các ánh xạ của @eq:prmt-right-action.
:::

::: solution exr:prmt-weyl-square
Viết $a = \sum_i p_i \partial^i$. Khi đó $a(1) = p_0$ và $a(x) = p_0 x + p_1$. Vậy các điều kiện nói rằng $p_0 = 0$ và $p_1 = x^2$, và
$$ a = x^2 \partial + \sum_{i \geq 2} p_i \partial^i = x^2 \partial + \Bigl( \sum_{i \geq 2} p_i \partial^{i-2} \Bigr) \partial^2 . $$
Ngược lại, $\partial^2$ triệt tiêu $1$ và $x$, nên mọi $x^2 \partial + c \partial^2$ với $c \in A_1(\mathbb{Q})$ đều thỏa yêu cầu. Với $c \neq 0$, phần tử $c \partial^2$ có cấp ít nhất là $2$ trong cơ sở của @prop:weya-basis. Vậy $x^2 \partial$ là nghiệm duy nhất có cấp không quá $1$. Không nghiệm nào có cấp $0$, vì $p_1 = x^2 \neq 0$.
:::

::: solution exr:prmt-boolean
Từ $(x + x)^2 = x + x$ ta được $4x = 2x$, nên $2x = 0$ với mọi $x$, và $2 = 2 \cdot 1 = 0$. Từ $(x + y)^2 = x + y$ ta được $x + xy + yx + y = x + y$, nên $xy = -yx$. Vì $2yx = 0$, ta được $-yx = yx$, và $xy = yx$.
:::

::: solution exr:prmt-minimal-left
Các môđun con của $L$ là các iđêan trái nằm trong $L$, nên $L$ là một $R$-môđun trái đơn. Đặt $I = \operatorname{Ann}(L)$, một iđêan của $R$. Cố định $b \in L$ với $b \neq 0$. Với $a \in I$ ta có $Rb \subseteq L$, nên $aRb \subseteq aL = 0$. Vì $R$ nguyên tố, @prop:prsr-elements cho $a = 0$. Vậy $L$ trung thành.
:::

::: solution exr:prmt-corner
Cho $V$ là một $R$-môđun đơn trung thành. Khi đó $eV \neq 0$, vì $e \notin \operatorname{Ann}(V) = 0$. Với $r \in R$ và $v \in V$ ta có $(ere)(ev) = e(rev) \in eV$, và $e$ tác động như ánh xạ đồng nhất trên $eV$. Vậy $eV$ là một môđun trên $eRe$, vành có phần tử đơn vị là $e$.

Cho $ev \neq 0$. Vì $V$ là đơn, $R(ev) = V$. Vậy $(eRe)(ev) = \{ e r e e v \} = e R (ev) = eV$. Do đó mọi môđun con khác không của $eV$ đều là $eV$, và $eV$ là đơn. Nếu $ere$ triệt tiêu $eV$, thì $ere \, v = ere (ev) = 0$ với mọi $v \in V$, nên $ere = 0$ do $V$ trung thành. Vậy $eV$ trung thành.
:::

::: solution exr:prmt-matrices
Cho $V$ là một $R$-môđun đơn trung thành. Các ma trận tác động lên các cột $V^n$ bởi $(Au)_i = \sum_j a_{ij} u_j$, và điều này biến $V^n$ thành một $M_n(R)$-môđun trái. Cho $u \neq 0$ với $u_j \neq 0$, và cho $w \in V^n$. Vì $R u_j = V$, có các $r_i$ với $r_i u_j = w_i$. Ma trận $A$ có cột $j$ là $(r_1, \dots, r_n)^{\mathsf{T}}$ và các cột khác bằng $0$ thỏa $Au = w$. Vậy $V^n$ là đơn. Nếu $A$ triệt tiêu $V^n$, áp dụng nó cho cột có $v$ ở vị trí $j$ và $0$ ở các vị trí khác: ta được $a_{ij} v = 0$ với mọi $v$, nên $a_{ij} = 0$.

Ngược lại, cho $M_n(R)$ là nguyên thủy trái. Khi đó $M_n(R) \neq 0$, nên $R \neq 0$ và $e = E_{11} \neq 0$. Vành $e M_n(R) e$ là tập các ma trận $r E_{11}$, và $r \mapsto r E_{11}$ là một đẳng cấu từ $R$ lên vành này. Theo @exr:prmt-corner, $R$ là nguyên thủy trái.
:::

::: solution exr:prmt-finite-rank
Ảnh của $ST$ là $S(TV)$, và ảnh của $TS$ nằm trong $TV$. Vậy cả hai có hạng không quá $\operatorname{rank} T$. Ảnh của $S + T$ nằm trong $SV + TV$. Vậy $F$ là một iđêan. Các sự kiện về số chiều mà ta dùng vẫn đúng trên $D$, như trong @sec:prmt-structure.

Cho $f : V \to D$ là một ánh xạ cộng tính với $f(ud) = f(u) d$, và cho $x \in V$. Khi đó $u \mapsto x f(u)$ thuộc $\operatorname{End}(V_D)$. Mỗi $G \in F$ là một tổng hữu hạn các ánh xạ như vậy: lấy một cơ sở $x_1, \dots, x_r$ của $GV$, và viết $Gu = \sum_i x_i f_i(u)$. Các hệ số $f_i(u)$ là duy nhất, nên mỗi $f_i$ có tính chất của $f$.

Cho $I \neq 0$ là một iđêan, $T \in I$ và $v \in V$ sao cho $w = Tv \neq 0$. Đặt $B u = v f(u)$. Khi đó $T B u = w f(u)$. Mở rộng $\{w\}$ thành một cơ sở của $V$ (A2, @thm:fld-basis-exists; chứng minh bằng bổ đề Zorn vẫn đúng trên $D$). Đặt $A w = x$ và cho $A$ triệt tiêu các vectơ khác của cơ sở. Khi đó $A T B u = x f(u)$. Vậy mọi ánh xạ $u \mapsto x f(u)$ đều thuộc $I$, và $F \subseteq I$.
:::

::: solution exr:prmt-cube
1. Với $x = 2 = 1 + 1$ ta được $8 = 2$, nên $6 = 0$. Khi đó $e^2 = 9 = 3 + 6 = 3 = e$.
2. Phần tử $e = 3 \cdot 1$ thuộc tâm. Ánh xạ $r \mapsto (er, (1 - e)r)$ là một đồng cấu vành từ $R$ vào $eR \times (1 - e)R$, trong đó $eR$ có phần tử đơn vị $e$ và $(1 - e)R$ có phần tử đơn vị $1 - e$. Nó là đơn ánh, vì $r = er + (1 - e)r$, và nó đưa $ea + (1 - e)b$ tới $(ea, (1 - e)b)$, nên nó là toàn ánh. Trong $eR$ ta có $2e = 6 = 0$. Trong $(1 - e)R$ ta có $3(1 - e) = 3 - 9 = -6 = 0$. Cả hai nhân tử đều là ảnh của $R$, nên chúng thỏa $x^3 = x$.
3. Cho $2 = 0$. Vì $1$ giao hoán với $x$, $(x + 1)^3 = x^3 + 3x^2 + 3x + 1$. Biểu thức này bằng $x + 1$, nên $3x^2 + 3x = 0$. Vì $3 = 1$, ta được $x^2 = -x = x$. Vậy vành này là vành Boole, và nó giao hoán theo @exr:prmt-boolean.
4. Cho $3 = 0$. Nếu $t^2 = 0$, thì $t = t^3 = 0$. Cho $f^2 = f$ và $r \in R$. Với $t = fr - frf$ ta được $t^2 = frfr - frfrf - frfr + frfrf = 0$, nên $fr = frf$. Với $s = rf - frf$ ta được $s^2 = rfrf - rfrf - frfrf + frfrf = 0$, nên $rf = frf$. Vậy $fr = rf$, và mọi phần tử lũy đẳng đều thuộc tâm. Tiếp theo, $(x^2)^2 = x^3 x = x^2$, nên mọi $x^2$ đều thuộc tâm. Khi đó $(x + 1)^2 = x^2 + 2x + 1$ thuộc tâm, nên $2x$ thuộc tâm. Cuối cùng $x = 3x - 2x = -2x$ thuộc tâm.

Vậy cả hai nhân tử của bước 2 đều giao hoán, và $R$ giao hoán.
:::

::: solution exr:prmt-center
Cho $V$ là một môđun đơn trung thành và $E = \operatorname{End}_R(V)$. Với $z$ thuộc tâm $Z(R)$, ánh xạ $\lambda_z(v) = zv$ là $R$-tuyến tính, vì $r z v = z r v$. Ánh xạ $z \mapsto \lambda_z$ là một đồng cấu vành $Z(R) \to E$, và nó là đơn ánh, vì $V$ trung thành. Ảnh của nó là một vành con giao hoán của vành chia $E$ (@thm:ssm-schur), nên ảnh này không có ước của không, và $1 \neq 0$ trong đó. Vậy $Z(R)$ là một miền giao hoán.

Nếu $\dim V_D = n$ hữu hạn, thì $R \cong M_n(D)$ theo @thm:prmt-structure. Một ma trận giao hoán với mọi $E_{ij}$ là một ma trận vô hướng $cI$, và $cI$ giao hoán với mọi $dI$ chỉ khi $c \in Z(D)$. Vậy tâm là $Z(D)$. Đó là một trường: nếu $c \in Z(D)$ và $c \neq 0$, thì $c^{-1} d = c^{-1} d c c^{-1} = c^{-1} c d c^{-1} = d c^{-1}$ với mọi $d$.

Một chứng minh thứ hai cho phần đầu: một vành nguyên thủy trái là nguyên tố theo @prop:prmt-basic, và tâm của một vành nguyên tố là một miền giao hoán theo @exr:prsr-centre.
:::

::: solution exr:prmt-countable-nil
Trường $\mathbb{C}$ không đếm được, nên $\dim_{\mathbb{C}} R \leq \aleph_0 < \lvert \mathbb{C} \rvert$, và @thm:prmt-amitsur-nil áp dụng được.

Vành $\mathbb{C}[t]_{(t)}$ các phân thức $f/g$ với $g(0) \neq 0$ là một vành địa phương, với iđêan tối đại $t \mathbb{C}[t]_{(t)}$. Vậy iđêan này là căn Jacobson của nó, và iđêan này chứa $t$, một phần tử không lũy linh. Giả thiết $\dim < \lvert k \rvert$ không đúng. Với $c \neq 0$, phân thức $1/(t - c)$ thuộc vành. Các phân thức này độc lập: nếu $\sum_i a_i / (t - c_i) = 0$ với các $c_i$ đôi một khác nhau, nhân với $\prod_j (t - c_j)$ và đặt $t = c_i$. Điều này cho $a_i \prod_{j \neq i} (c_i - c_j) = 0$, nên $a_i = 0$. Vậy số chiều ít nhất là $\lvert \mathbb{C} \setminus \{0\} \rvert = \lvert \mathbb{C} \rvert$.
:::

::: solution exr:prmt-compute
`Prescribe` cho các toán tử sau, và `TestComputeExercise` kiểm tra chúng.

1. $a = 1 + \partial$, vì $(1 + \partial)(x^j) = x^j + j x^{j-1}$. Cấp $0$ không đủ: $a = g_0 = 1$ cho $a(x) = x$.
2. $a = \partial^2$, vì $\partial^2 x^j = j(j-1) x^{j-2}$. Cấp không quá $1$ không đủ: $a(1) = 0$ và $a(x) = 0$ cho $a = 0$.
3. $a = 1 + \frac{1}{24} \partial^4$, vì $\partial^4$ triệt tiêu $x^j$ với $j < 4$ và đưa $x^4$ tới $24$.

Trong mỗi trường hợp, @eq:prmt-triangular có một nghiệm duy nhất có cấp không quá $4$. Một toán tử có cấp không quá $4$ được xác định bởi các giá trị của nó trên $1, \dots, x^4$ (@sec:prmt-opening). Vậy mỗi đáp án là toán tử duy nhất có cấp không vượt quá cấp của nó và có các giá trị này.
:::

::: solution exr:prmt-square-central
Đặt $c(x) = x^2 - x$. Khi đó $c(x + y) - c(x) - c(y) = xy + yx$, nên $xy + yx$ thuộc tâm với mọi $x$ và $y$. Vậy $x$ giao hoán với $xy + yx$:
$$ x^2 y + xyx = x(xy + yx) = (xy + yx)x = xyx + y x^2 . $$
Vậy $x^2 y = y x^2$, và $x^2$ thuộc tâm. Khi đó $x = x^2 - c(x)$ thuộc tâm, và $R$ giao hoán.
:::

::: solution exr:prmt-two-modules
Đặt $x = (v_1, \dots, v_n)$ và $y = (u_1, \dots, u_m)$, nên $z = (x, y)$, và đặt $N = Rz$. Theo @thm:prmt-density, $Rx = V_1^n$ và $Ry = V_2^m$. Vậy các phép chiếu từ $N$ tới $V_1^n$ và tới $V_2^m$ là toàn ánh.

Gọi $K_1$ là tập các $a \in V_1^n$ với $(a, 0) \in N$, và $K_2$ là tập các $b \in V_2^m$ với $(0, b) \in N$. Với $a \in V_1^n$, chọn $b$ với $(a, b) \in N$, và đặt $\psi(a) = b + K_2$. Nếu cũng có $(a, b') \in N$, thì $(0, b - b') \in N$, nên $\psi$ được định nghĩa đúng đắn. Nó là $R$-tuyến tính và là toàn ánh lên $V_2^m / K_2$, và hạt nhân của nó là $K_1$. Vậy $Q = V_1^n / K_1 \cong V_2^m / K_2$.

Giả sử $Q \neq 0$. Môđun $Q$ được sinh bởi ảnh của $(v_1, 0, \dots, 0), \dots, (0, \dots, 0, v_n)$, vì $R v_i = V_1$. Theo bổ đề Zorn, như trong chứng minh của @prop:prmt-basic, phần 1, $Q$ có một môđun con tối đại $Q_0$, và $S = Q / Q_0$ là đơn. Ánh xạ $V_1^n \to S$ là toàn ánh, nên hạn chế của nó lên một bản sao nào đó của $V_1$ khác không. Theo @thm:ssm-schur, hạn chế này là một đẳng cấu, nên $S \cong V_1$. Tương tự, ánh xạ $V_2^m \to V_2^m / K_2 \cong Q \to S$ cho $S \cong V_2$. Điều này mâu thuẫn với $V_1 \not\cong V_2$. Vậy $Q = 0$, và $K_1 = V_1^n$. Tương tự, $K_2 = V_2^m$. Vậy $N$ chứa $V_1^n \oplus 0$ và $0 \oplus V_2^m$, và $N = M$. Một $r$ với $rz = (w_1, \dots, w_n, y_1, \dots, y_m)$ thỏa yêu cầu.
:::

::: solution exr:prmt-end-quotient
1. Gọi $V_j$ là không gian con sinh bởi $e_1, \dots, e_j$. Một không gian con $U$ của $V$ có một cơ sở đếm được: mở rộng một cơ sở của $U \cap V_j$ thành một cơ sở của $U \cap V_{j+1}$ với $j = 1, 2, \dots$, rồi lấy hợp. Cho $T$ có hạng vô hạn, và cho $w_1, w_2, \dots$ là một cơ sở của $TV$. Chọn $u_i$ với $T u_i = w_i$, và đặt $B e_i = u_i$. Mở rộng các $w_i$ thành một cơ sở của $V$ (A2, @thm:fld-basis-exists), rồi đặt $A w_i = e_i$ và cho $A$ triệt tiêu các vectơ khác của cơ sở. Khi đó $A T B e_i = A w_i = e_i$, nên $A T B = 1$. Vậy một iđêan chứa một ánh xạ có hạng vô hạn là $R$. Một iđêan khác không nằm trong $F$ là $F$, theo @exr:prmt-finite-rank. Vậy các iđêan là $0$, $F$ và $R$, và chúng khác nhau, vì $F$ chứa các ánh xạ hạng một và không chứa ánh xạ đồng nhất.
2. Các iđêan của $R/F$ là ảnh của các iđêan của $R$ chứa $F$, nên chúng là $0$ và $R/F$, và $R/F \neq 0$. Vậy $R/F$ là vành đơn, và nó nguyên thủy trái theo @prop:prmt-basic, phần 1.
3. Với $j \geq 1$, gọi $N_j$ là tập các $2^{j-1}(2l - 1)$ với $l \geq 1$. Các tập này vô hạn, và chúng phân hoạch tập các số nguyên dương. Gọi $E_j$ là ánh xạ giữ nguyên $e_i$ với $i \in N_{j+1} \cup N_{j+2} \cup \dots$ và triệt tiêu các $e_i$ khác, với $E_0 = 1$. Khi đó $E_{j+1} E_j = E_{j+1}$, nên các iđêan trái $L_j = (R E_j + F)/F$ của $R/F$ thỏa $L_{j+1} \subseteq L_j$. Giả sử $E_j = S E_{j+1} + G$ với $S \in R$ và $G \in F$. Với $i \in N_{j+1}$ ta có $E_{j+1} e_i = 0$ và $E_j e_i = e_i$, nên $G e_i = e_i$ với vô hạn chỉ số $i$, và $G$ có hạng vô hạn. Điều này sai, nên $L_{j+1} \neq L_j$. Dây chuyền $L_0 \supsetneq L_1 \supsetneq \cdots$ không dừng, và $R/F$ không Artin trái.

Theo @prop:prmt-artinian, một vành đơn không Artin trái thì không phải là một vành ma trận trên một vành chia. Vậy $R/F$ là một vành nguyên thủy trái mà mọi môđun đơn trung thành của nó đều có số chiều vô hạn trên vành chia của chúng.
:::

::: solution exr:prmt-lean
```lean
example {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] [IsSemisimpleModule R M]
    (f : Module.End (Module.End R M) M) (m₁ m₂ : M) :
    ∃ r : R, f m₁ = r • m₁ ∧ f m₂ = r • m₂ := by
  classical
  obtain ⟨r, hr⟩ := jacobson_density f {m₁, m₂}
  exact ⟨r, hr m₁ (by simp), hr m₂ (by simp)⟩
```

Tập $\{m_1, m_2\}$ là một `Finset M`, và kiểu này cần tính quyết định được của phép so sánh bằng trên $M$; dòng `classical` cho điều đó. Hai đích `m₁ ∈ {m₁, m₂}` và `m₂ ∈ {m₁, m₂}` được `simp` đóng lại.
:::
