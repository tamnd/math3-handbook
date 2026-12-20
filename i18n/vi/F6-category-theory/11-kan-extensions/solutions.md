---
title: Lời giải
source: content/F6-category-theory/11-kan-extensions/solutions.md
source_hash: "ac89abb2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kan-induced
1. Theo @eq:kan-counts, $|G \times_H X| = [G : H] \, |X| = 2 \cdot 2 = 4$. Ở đây $X$ là $H$ tác động lên chính nó, nên $[g, h] \mapsto g + h$ là một đẳng cấu lên $G$ tác động lên chính nó, và có $1$ quỹ đạo.
2. Quan hệ $(g h, x) \sim (g, h \cdot x)$ giữ $x$ ở lại trong $X$ hoặc trong $X'$, nên mỗi lớp nằm trong $G \times X$ hoặc trong $G \times X'$. Ánh xạ gửi lớp của $(g, x)$ tới cùng lớp đó trong $G \times_H X$ hoặc trong $G \times_H X'$ là một song ánh, và nó giao hoán với tác động của $G$.
3. Với $H = \{e\}$, điều kiện $\varphi(h g) = h \cdot \varphi(g)$ đúng với mọi ánh xạ. Vậy $\operatorname{Hom}_H(G, X)$ là tập mọi ánh xạ $G \to X$, có $2^3 = 8$ phần tử.
:::

::: answer chk:kan-definition
1. Một phép biến đổi $\alpha \colon F \Rightarrow S K$ cho $\beta = \alpha K^{-1} \colon F K^{-1} \Rightarrow S$, và $\beta K = \alpha$. Ngược lại $\beta K = \alpha$ buộc $\beta = \alpha K^{-1}$. Vậy $\beta \mapsto \beta K$ là một song ánh, đó chính là @eq:kan-left với $\eta = 1$. Mở rộng Kan phải là trường hợp đối ngẫu.
2. Có đúng một phép biến đổi từ hàm tử rỗng tới $S \circ K$. Có đúng một phép biến đổi từ hàm tử hằng $0$ tới $S$, vì mỗi thành phần $0 \to S(d)$ là duy nhất. Vậy cả hai vế của @eq:kan-left đều có một phần tử.
3. Theo đối ngẫu của @eq:kan-pointwise, $(\operatorname{Ran}_K F)(0)$ là giới hạn trên $(0 \downarrow K)$, phạm trù này có một vật, nên nó bằng $1$. Không có cấu xạ $1 \to 0$ nào trong $\mathsf{2}$, nên $(1 \downarrow K)$ rỗng, và $(\operatorname{Ran}_K F)(1)$ là vật cuối $2$. Vậy $\operatorname{Ran}_K F$ gửi $0 \to 1$ tới $1 \le 2$.
:::

::: answer chk:kan-pointwise
1. Vì $0 \le K(c)$ với mỗi $c$, các vật là $x$, $y$ và $z$, mỗi vật đi kèm cấu xạ duy nhất $0 \to K(c)$. Các cấu xạ là $3$ cấu xạ đồng nhất cùng với $x \to z$ và $y \to z$. Giới hạn là tập các bộ ba $(a, b, c)$ với $a = c$ và $b = c$, nên nó có $2$ phần tử.
2. Phạm trù $(K \downarrow d)$ rỗng, nên $(\operatorname{Lan}_K F)(d)$ là một vật đầu của $\mathcal{E}$.
3. Phạm trù $(i \downarrow \ast)$ là phạm trù rời rạc trên $2$ phần tử của $G$, nên $(\operatorname{Lan}_i X)(\ast) = G \times X$ có $6$ phần tử. Theo cách đối ngẫu, $(\operatorname{Ran}_i X)(\ast)$ là tích của $2$ bản sao của $X$, có $3^2 = 9$ phần tử.
:::

::: answer chk:kan-adjoints
1. Phạm trù $(4 \downarrow G)$ là $\{y : 4 \le 3 y\} = \{2\}$, và giới hạn của nó trong $Q$ là phần tử nhỏ nhất $2$ của nó. Vậy $(\operatorname{Ran}_G 1_Q)(4) = 2 = \lceil 4/3 \rceil = F(4)$.
2. Theo @thm:kan-adjoints với $F = \Delta$ và $G$ là hàm tử tích, $(A, B) \mapsto A \times B$ là $\operatorname{Lan}_{\Delta} 1_{\mathsf{Set}}$. Đơn vị $X \to X \times X$ là ánh xạ đường chéo $x \mapsto (x, x)$.
3. Theo @eq:kan-pointwise, $(\operatorname{Lan}_c \{\ast\})(d)$ là đối tích của một điểm cho mỗi cấu xạ $1 \to d$. Vậy nó là $\varnothing$ tại $0$ và một điểm tại $1$, tức là $\operatorname{Hom}(1, -)$.
:::

::: answer chk:kan-density
1. Các vật là $(0, b)$, $(1, a)$ và $(1, a')$. Vì $P(u)(a) = P(u)(a') = b$, các cấu xạ không phải đồng nhất là $u \colon (0, b) \to (1, a)$ và $u \colon (0, b) \to (1, a')$.
2. Phạm trù các phần tử có các vật $(0, v)$ và $(1, e)$, và các cấu xạ $s, t \colon (0, v) \to (1, e)$. Vậy đối giới hạn dán cả hai đầu của một đoạn vào một điểm, và kết quả là một đường tròn.
3. Một cạnh từ $x$ tới $x$ là một đường đi $\gamma \colon [0, 1] \to X$ với $\gamma(0) = \gamma(1) = x$, tức là một vòng tại $x$.
:::

::: answer chk:kan-coends
1. Nhóm $\mathbb{Z}/3$ là abel, nên mỗi lớp liên hợp có một phần tử, và tâm là toàn bộ nhóm. Đối mút và mút đều có $3$ phần tử.
2. Đối mút là $\{1_0, 1_1\}$ lấy thương theo quan hệ ứng với $u \colon 0 \to 1$, quan hệ này dùng các phần tử của $\mathcal{C}(1, 0) = \varnothing$. Vậy đối mút có $2$ phần tử. Mút là các họ $(x_0, x_1)$ với $x_c = 1_c$, và điều kiện ứng với $u$ trở thành $u = u$, nên mút có $1$ phần tử, là phép biến đổi đồng nhất.
3. Ánh xạ $[a, h] \mapsto a h$ xác định tốt, vì $(a h', h)$ và $(a, h' h)$ đều đi tới $a h' h$. Ánh xạ $a \mapsto [a, e]$ là nghịch đảo của nó, vì $[a, h] = [a h, e]$.
:::

::: answer chk:kan-compute
1. Mỗi vật $c$ của xích có một cấu xạ $c \to 2$, và $(K \downarrow 2)$ chính là xích đó, với $3$ vật và $6$ cấu xạ.
2. Bộ đối cân bằng của $(0, 1)$ và $(1, 2)$ đồng nhất $0$ với $1$ và $1$ với $2$. Vậy Lan có $1$ phần tử tại đỉnh nón.
3. Với $g \colon d \to e$ và một vật $(c, a)$ của $(e \downarrow K)$, cấu xạ $a \colon e \to K(c)$ chỉ hợp thành được với $g$ ở bên phải. Vậy $a \circ g \colon d \to K(c)$ là một vật của $(d \downarrow K)$, còn $g \circ a$ không xác định.
:::

## Bài tập

::: solution exr:kan-restriction-functor
Các thành phần của $\beta K$ là $\beta_{K(c)}$, và họ này tự nhiên vì $\beta$ tự nhiên tại các cấu xạ $K(f)$. Khi đó $(\beta' \circ \beta) K = \beta' K \circ \beta K$ và $1_S K = 1_{S K}$, tại từng thành phần. Một $G$-tập là một hàm tử $\mathsf{B}G \to \mathsf{Set}$ theo @prop:fnt-actions, và một ánh xạ đẳng biến là một phép biến đổi. Vậy phép thu hẹp là $i^\ast$ với $i \colon \mathsf{B}H \to \mathsf{B}G$, và nó là một hàm tử.
:::

::: solution exr:kan-colimit-point
Theo @prop:kan-limits, $\operatorname{Lan}_{!} F$ là đối tích, có $2 + 3 + 4 = 9$ phần tử, và đơn vị gồm ba phép nhúng. Mở rộng Kan phải là tích, có $2 \cdot 3 \cdot 4 = 24$ phần tử, và đối đơn vị gồm ba phép chiếu.
:::

::: solution exr:kan-trivial-induced
Ánh xạ $[g, x] \mapsto (g H, x)$ xác định tốt, vì $(g h, x)$ và $(g, h \cdot x) = (g, x)$ đều đi tới $(g H, x)$. Ánh xạ $(g H, x) \mapsto [g, x]$ xác định tốt, vì $[g h, x] = [g, h \cdot x] = [g, x]$, và nó là ánh xạ ngược. Cả hai đều giao hoán với tác động của $G$. Với $|X| = 3$, $G$-tập này có $3 \cdot 3 = 9$ phần tử, nằm trong $3$ quỹ đạo $G/H \times \{x\}$, mỗi quỹ đạo có $3$ phần tử.
:::

::: solution exr:kan-comma-identity
Một vật của $(1_{\mathcal{D}} \downarrow d)$ là một cặp $(c, a)$ với $a \colon c \to d$. Một cấu xạ $(c, a) \to (d, 1_d)$ là một $h$ với $1_d \circ h = a$, nên $h = a$ là cấu xạ duy nhất. Vậy $(d, 1_d)$ là vật cuối. Một đối giới hạn trên một phạm trù có vật cuối $t$ là giá trị tại $t$, nên @eq:kan-pointwise cho $(\operatorname{Lan}_{1} F)(d) = F(d)$, với $\eta$ là đồng nhất. Tương tự, $(d, 1_d)$ là vật đầu trong $(d \downarrow 1_{\mathcal{D}})$, và giới hạn là $F(d)$.
:::

::: solution exr:kan-induced-orbits
Quan hệ $(g h, x) \sim (g, h \cdot x)$ đã là một quan hệ tương đương, vì $H$ là một nhóm. Vậy $[g, x] = [e, x']$ đúng khi $g \in H$ và $x' = g \cdot x$. Mỗi lớp $[g, x] = g \cdot [e, x]$ nằm trong quỹ đạo của $[e, x]$. Các quỹ đạo của $[e, x]$ và $[e, x']$ gặp nhau đúng khi $[e, x'] = [g, x]$ với một $g$ nào đó, tức là khi $x' \in H x$. Điều này cho song ánh giữa các quỹ đạo. Ngoài ra $g \cdot [e, x] = [e, x]$ đúng khi $g \in H$ và $g \cdot x = x$, nên nhóm con ổn định là $H_x$. Theo song ánh giữa một quỹ đạo và các lớp kề của nhóm con ổn định, quỹ đạo của $[e, x]$ đẳng cấu với $G/H_x$. Vậy $|G \times_H X| = \sum [G : H_x] = [G : H] \sum [H : H_x] = [G : H] \, |X|$, với một số hạng cho mỗi $H$-quỹ đạo $H x$, vì $[H : H_x] = |H x|$.
:::

::: solution exr:kan-coinduced
Đặt $s = (1\,2)$ và $t = (1\,2\,3)$. Các lớp kề phải của $H$ là $H$, $H t$ và $H t^2$. Một ánh xạ $\varphi$ được xác định bởi các giá trị $(\varphi(e), \varphi(t), \varphi(t^2)) \in \{0, 1\}^3$, và khi đó $\varphi(s g) = 1 - \varphi(g)$. Vậy có $8$ ánh xạ. Nhóm tác động bởi $(g' \cdot \varphi)(g) = \varphi(g g')$. Hai ánh xạ hằng trên $\{e, t, t^2\}$ bất động dưới $t$, và chúng tạo thành một quỹ đạo $2$ phần tử. Còn $6$ ánh xạ khác tạo thành một quỹ đạo, trên đó $S_3$ tác động tự do.
:::

::: solution exr:kan-discrete-inclusion
Phạm trù $(K \downarrow 0)$ có một vật duy nhất $(0, 1_0)$, nên $(\operatorname{Lan}_K F)(0) = A$. Phạm trù $(K \downarrow 1)$ rời rạc, với các vật $(0, u)$ và $(1, 1_1)$, nên $(\operatorname{Lan}_K F)(1) = A \sqcup B$, và ánh xạ ứng với $u$ là phép nhúng của $A$. Theo cách đối ngẫu, $(0 \downarrow K)$ rời rạc với hai vật và $(1 \downarrow K)$ có một vật, nên $\operatorname{Ran}_K F$ là phép chiếu $A \times B \to B$. Các kích thước là $2$ và $5$ đối với Lan, và $6$ và $3$ đối với Ran.
:::

::: solution exr:kan-discrete-presheaf
Một cấu xạ của $\operatorname{el}(P)$ là một cấu xạ của $\mathcal{C}$, nên nó là một cấu xạ đồng nhất, và $\operatorname{el}(P)$ rời rạc. Một đối giới hạn trên một phạm trù rời rạc là một đối tích. Vậy @eq:kan-density trở thành $P \cong \coprod_c \coprod_{p \in P(c)} \mathsf{y}(c)$, với $|P(c)|$ bản sao của $\mathsf{y}(c)$.
:::

::: solution exr:kan-end-nat-compute
Tích có $2^2 \cdot 2 = 8$ họ $(\alpha_0, \alpha_1)$. Điều kiện ứng với $u$ là $G(u) \circ \alpha_0 = \alpha_1 \circ F(u)$, tức là $\alpha_0(x) = \alpha_1(0)$ với cả hai giá trị $x$. Vậy $\alpha_0$ là hằng với giá trị $\alpha_1(0)$, và mút có $2$ họ.
:::

::: solution exr:kan-adjoint-pointwise
Chọn các đối giới hạn của @thm:kan-pointwise cho mỗi $F$, và gọi $(\operatorname{Lan}_K F, \eta^F)$ là kết quả. Với $\tau \colon F \Rightarrow F'$, @eq:kan-left cho đúng một $\operatorname{Lan}_K \tau$ với $(\operatorname{Lan}_K \tau) K \circ \eta^F = \eta^{F'} \circ \tau$. Tính duy nhất cho $\operatorname{Lan}_K(\tau' \circ \tau) = \operatorname{Lan}_K \tau' \circ \operatorname{Lan}_K \tau$ và $\operatorname{Lan}_K 1 = 1$. Mỗi $(\operatorname{Lan}_K F, \eta^F)$ là một mũi tên phổ dụng từ $F$ tới $K^\ast$, nên @thm:adj-universal-arrows cho $\operatorname{Lan}_K \dashv K^\ast$, với đơn vị $\eta$.
:::

::: solution exr:kan-ran-pointwise
Với mỗi $d$, gọi $(R(d), \rho^d)$ là một giới hạn của $F \circ P_d$ trên $(d \downarrow K)$. Với $g \colon d \to d'$, họ $\rho^d_{(c, a \circ g)}$ theo các vật $(c, a)$ của $(d' \downarrow K)$ là một nón, và $R(g) \colon R(d) \to R(d')$ là cấu xạ duy nhất với $\rho^{d'}_{(c, a)} \circ R(g) = \rho^d_{(c, a \circ g)}$. Tính duy nhất làm cho $R$ thành một hàm tử. Đặt $\varepsilon_c = \rho^{K(c)}_{(c, 1_{K(c)})}$. Cho $S$ và $\alpha \colon S K \Rightarrow F$, các cấu xạ $\alpha_c \circ S(a) \colon S(d) \to F(c)$ tạo thành một nón, vì $F(h) \circ \alpha_c \circ S(a) = \alpha_{c'} \circ S(K(h) \circ a)$. Vậy có đúng một $\beta_d$ với $\rho^d_{(c, a)} \circ \beta_d = \alpha_c \circ S(a)$. Cả $R(g) \circ \beta_d$ và $\beta_{d'} \circ S(g)$ đều cho $\alpha_c \circ S(a \circ g)$ sau khi hợp thành với mỗi $\rho^{d'}_{(c, a)}$, nên $\beta$ tự nhiên. Tại $(c, 1_{K(c)})$ ta được $\varepsilon_c \circ \beta_{K(c)} = \alpha_c$. Ngược lại, mỗi $\beta$ với $\varepsilon \circ \beta K = \alpha$ thỏa mãn $\rho^d_{(c, a)} \circ \beta_d = \varepsilon_c \circ R(a) \circ \beta_d = \varepsilon_c \circ \beta_{K(c)} \circ S(a)$, nên nó chính là phép biến đổi ở trên.
:::

::: solution exr:kan-density-covariant
Hàm tử $F$ là một tiền bó trên $\mathcal{C}^{\mathrm{op}}$. Đối với nó, một cấu xạ $(c', p') \to (c, p)$ của phạm trù các phần tử là một cấu xạ $f \colon c \to c'$ của $\mathcal{C}$ với $F(f)(p) = p'$. Đây là một cấu xạ $(c, p) \to (c', p')$ của $\operatorname{el}(F)$ theo nghĩa của @def:yon-elements, nên phạm trù chỉ số là $\operatorname{el}(F)^{\mathrm{op}}$. Tiền bó biểu diễn được của $c$ trên $\mathcal{C}^{\mathrm{op}}$ là $\operatorname{Hom}_{\mathcal{C}}(c, -)$. Vậy áp dụng @thm:kan-density cho $\mathcal{C}^{\mathrm{op}}$ ta được $F \cong \operatorname{colim} \operatorname{Hom}(c, -)$ trên $\operatorname{el}(F)^{\mathrm{op}}$. Đối phép chiếu tại $(c, p)$ là phép biến đổi $f \mapsto F(f)(p)$ của @cor:yon-covariant.
:::

::: solution exr:kan-yoneda-unique
Với phần 2, một cấu xạ từ đối giới hạn @eq:kan-realization tới $e$ là một đối nón. Đó là một họ $\varphi_{(c, p)} \in \mathcal{E}(F(c), e) = R(e)(c)$ với $\varphi_{(c', p')} \circ F(f) = \varphi_{(c, p)}$ với mỗi $f \colon (c, p) \to (c', p')$. Điều kiện này nói rằng $R(e)(f)(\varphi_{(c', p')}) = \varphi_{(c, p)}$ khi $P(f)(p') = p$. Vậy họ $p \mapsto \varphi_{(c, p)}$ là một phép biến đổi tự nhiên $P \Rightarrow R(e)$, và mỗi phép biến đổi cho một đối nón. Song ánh này tự nhiên theo $P$ và $e$.

Bây giờ đặt $\Phi(F) = \operatorname{Lan}_{\mathsf{y}} F$, một hàm tử theo $F$ nhờ tính duy nhất trong @eq:kan-left, như trong @exr:kan-adjoint-pointwise. Nó bảo toàn đối giới hạn, vì nó là một liên hợp trái theo @thm:kan-yoneda-extension. Đặt $\Psi(L) = L \circ \mathsf{y}$. Đơn vị cho $F \cong \Psi \Phi(F)$, tự nhiên theo $F$, nhờ phần 1. Phần 3 cho $\Phi \Psi(L) \cong L$. Đẳng cấu này đến từ @eq:kan-left áp dụng cho đẳng cấu $L \circ \mathsf{y} \cong L \circ \mathsf{y}$, nên nó tự nhiên theo $L$. Các hàm tử bảo toàn đối giới hạn tạo thành một phạm trù con đầy, nên $\Phi$ và $\Psi$ là các tương đương nghịch đảo của nhau.
:::

::: solution exr:kan-prove-adjoints
Ánh xạ $\beta_Y$ đi từ $A G(Y)$ tới $S(Y)$, và nó tự nhiên theo $Y$ vì là hợp thành của các phép biến đổi tự nhiên. Tính tự nhiên của $\alpha$ tại $\eta_X$ và đẳng thức tam giác $\varepsilon_{F(X)} \circ F(\eta_X) = 1$ của @thm:adj-unit-counit cho
$$ \beta_{F(X)} \circ A(\eta_X) = S(\varepsilon_{F(X)}) \circ S F(\eta_X) \circ \alpha_X = \alpha_X . $$
Vậy $\beta F \circ A \eta = \alpha$. Ngược lại, gọi $\beta'$ là một phép biến đổi bất kỳ với $\beta' F \circ A \eta = \alpha$. Đẳng thức tam giác còn lại $G(\varepsilon_Y) \circ \eta_{G(Y)} = 1$ và tính tự nhiên của $\beta'$ tại $\varepsilon_Y$ cho
$$ \beta'_Y = \beta'_Y \circ A G(\varepsilon_Y) \circ A(\eta_{G(Y)}) = S(\varepsilon_Y) \circ \beta'_{F G(Y)} \circ A(\eta_{G(Y)}) = S(\varepsilon_Y) \circ \alpha_{G(Y)} . $$
Vậy $\beta' = \beta$.
:::

::: solution exr:kan-realization
Cho $F$ gửi $[n]$ tới đơn hình chuẩn $\Delta^n = \{t \in \mathbb{R}^{n+1} : t_i \ge 0, \sum t_i = 1\}$, và gửi một ánh xạ đơn điệu tới ánh xạ afin tương ứng trên các đỉnh. Theo @eq:kan-realization, hiện thực hóa của một tập đơn hình $X$ là đối giới hạn của các đơn hình $\Delta^n$, mỗi đơn hình ứng với một $n$-đơn hình $x$ của $X$, được dán dọc theo các mặt và các suy biến. Với $X = \mathsf{y}([n])$, phạm trù các phần tử có vật cuối $([n], 1_{[n]})$, nên đối giới hạn là $\Delta^n$. Theo phần 2 của @thm:kan-yoneda-extension, liên hợp phải gửi một không gian $T$ tới tập đơn hình có các $n$-đơn hình là $\operatorname{Hom}(\Delta^n, T)$, tức phức kỳ dị.
:::

::: solution exr:kan-nerve
Theo phần 2 của @thm:kan-yoneda-extension, $R(\mathcal{A})([n]) = \operatorname{Hom}([n], \mathcal{A})$, tức các chuỗi gồm $n$ cấu xạ hợp thành được của $\mathcal{A}$. Đây là thần kinh. Một ánh xạ giữa các thần kinh gửi vật tới vật và cấu xạ tới cấu xạ, và các $2$-đơn hình buộc nó bảo toàn hợp thành. Một $n$-đơn hình được xác định bởi $n$ cạnh của nó, nên ánh xạ đến từ đúng một hàm tử, và thần kinh là đầy đủ và trung thành. Liên hợp trái là đối giới hạn của các xích $[n]$ theo các đơn hình của $X$. Mỗi xích $[n]$ được sinh bởi các cạnh $i \to i + 1$ của nó. Vậy đối giới hạn là phạm trù sinh bởi các $1$-đơn hình, với $h = g \circ f$ cho mỗi $2$-đơn hình có các cạnh $f$, $g$ và $h$, và với mỗi $1$-đơn hình suy biến là một cấu xạ đồng nhất.
:::

::: solution exr:kan-compute
Một chương trình dựng $K$ và các ánh xạ ngẫu nhiên như trong phép thử `TestCoequalizerAsLan`, gọi `Lan` và `Ran`, và so sánh `L.Size[2]` với số đếm từ `finlim.Coequalizer`. Không có cấu xạ nào đi từ $2$ tới $0$ hay tới $1$, nên $(2 \downarrow K)$ rỗng. Giới hạn trên phạm trù rỗng là một vật cuối, nên Ran tại $2$ có một phần tử.
:::

::: solution exr:kan-lean
Phép liên hợp là `L.lanAdjunction H`:

```lean
import Mathlib.CategoryTheory.Functor.KanExtension.Adjunction
open CategoryTheory

example {C D H : Type*} [Category C] [Category D] [Category H] (L : C ⥤ D)
    [∀ F : C ⥤ H, L.HasLeftKanExtension F] :
    Nonempty (L.lan ⊣ (Functor.whiskeringLeft C D H).obj L) :=
  ⟨L.lanAdjunction H⟩
```

Phát biểu dùng `Nonempty`, vì một phép liên hợp là dữ liệu và `lanAdjunction` không tính được.

:::
