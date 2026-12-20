---
title: Lời giải
source: content/F6-category-theory/08-monads/solutions.md
source_hash: "df01e088"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mnd-examples
1. $\mu_X([[b], [\,], [a, b], [a]]) = [b, a, b, a]$, và $\eta_X^\ast([b, a]) = [[b], [a]]$.
2. Các tập $\{\{a\}\}$ và $\{\varnothing, \{a\}\}$.
3. $\mu_X(2, (2, x)) = (4, x) = (1, x)$, vì $4 = 1$ trong $\mathbb{Z}/3$. Còn $\eta_{T(X)}(1, x) = (0, (1, x))$, và $\mu_X$ gửi phần tử này trở lại $(1, x)$.
:::

::: answer chk:mnd-definition
1. $G F(X) = (X \times Y)^Y$, và $\eta_X(x)$ là hàm $y \mapsto (x, y)$. Đây là đơn tử trạng thái của @sec:mnd-programs với $S = Y$.
2. Ánh xạ thứ nhất đơn điệu, $x \le c(x)$ với mỗi $x$, và $c(c(x)) = c(x)$, nên nó là một đơn tử. Ánh xạ thứ hai không đơn điệu, vì $0 \le 1$ nhưng $c(0) = 2 > 1 = c(1)$. Vậy nó không là một hàm tử.
3. Một phần tử của $T(T(S))$ là một từ theo các phần tử của nhóm tự do $F(S)$ và các nghịch đảo của chúng. Ánh xạ $\mu_S$ nhân ra từ đó trong $F(S)$. Nó viết các từ rút gọn nối tiếp nhau rồi rút gọn. Một từ với số mũ $-1$ được viết với các chữ cái theo thứ tự ngược lại và được nghịch đảo.
:::

::: answer chk:mnd-algebras
1. Tích $x y = \max(x, y)$ với đơn vị $0$.
2. Không. Một tập vô hạn $A \subseteq \mathbb{N}$ không có phần tử lớn nhất và không có cận trên nhỏ nhất trong $\mathbb{N}$. Theo @prop:mnd-power-set-algebras, $a(A)$ sẽ phải là cận trên nhỏ nhất của nó.
3. Cho các $x_i$ đóng, và gọi $m$ là cận dưới lớn nhất của chúng. Khi đó $m \le x_i$ cho $c(m) \le c(x_i) = x_i$ với mỗi $i$, nên $c(m) \le m$. Cùng với $m \le c(m)$, điều này cho $c(m) = m$.
:::

::: answer chk:mnd-kleisli
1. Cấu xạ đồng nhất là $\eta_X(x) = \{x\}$, chính là quan hệ đường chéo $\{(x, x) : x \in X\}$.
2. $(g \circ_T f)(0) = g(0) \, g(0) = [0, 1, 0, 1]$, và $(f \circ_T g)(0) = f(0) \, f(1) = [0, 0, 1, 1]$.
3. $K(G)$ là tập của $G$ cùng với ánh xạ nhân ra một từ theo các phần tử của $G$ và các nghịch đảo của chúng, tính trong $G$.
:::

::: answer chk:mnd-beck
1. $T(a) = a + 1$. Nó gửi điểm mới bên trong, vốn nằm trong $T(X)$, đến $a(\ast) = x_0$, và gửi điểm mới bên ngoài đến điểm mới của $T(X)$.
2. Một bộ đối cân bằng chẻ được cho bởi bốn phương trình giữa các hợp thành, mà mọi hàm tử đều bảo toàn, và các phương trình này làm nó thành một bộ đối cân bằng mà không cần điều kiện nào khác. Một bộ đối cân bằng nói chung được cho bởi một tính chất phổ dụng, tính chất này nhắc đến mọi cấu xạ của phạm trù. Chẳng hạn, trong $\mathsf{Grp}$ bộ đối cân bằng của $0$ và $n \mapsto 2n$ trên $\mathbb{Z}$ là $\mathbb{Z} \to \mathbb{Z}/2$, nhưng trong $\mathsf{Set}$ bộ đối cân bằng của cùng các ánh xạ đó có vô hạn phần tử.
3. Không. Hàm tử không gian rời rạc là liên hợp trái của $U \colon \mathsf{Haus} \to \mathsf{Set}$, và cũng như với $\mathsf{Top}$, đơn tử là đơn tử đồng nhất và $K = U$. Hàm tử $K$ này không đầy: ánh xạ đồng nhất từ $\mathbb{R}$ với tôpô thông thường đến $\mathbb{R}$ rời rạc không liên tục.
:::

::: answer chk:mnd-ultrafilter
1. $\widehat{A}$ có một phần tử, là siêu lọc chính của $a$.
2. Ảnh của $\eta_{\mathbb{N}}$ là các siêu lọc chính. Siêu lọc chính của $n$ chứa $\{n\}$, còn một siêu lọc chứa $\mathbb{N} \setminus \{n\}$ thì không chứa $\{n\}$.
3. Các tập $(0, 1/n]$ tạo thành một cơ sở lọc, nên theo bổ đề siêu lọc chúng nằm trong một siêu lọc $\mathcal{U}$. Nếu $\mathcal{U}$ hội tụ đến $x \in (0, 1]$ thì $(x/2, 1]$ và $(0, x/2]$ đều nằm trong $\mathcal{U}$, nhưng chúng rời nhau.
:::

::: answer chk:mnd-programs
1. $T(f)(m) = m \gg\!= (\eta \circ f)$. Với $f(x) = x + 1$, nó gửi $[1, 2]$ đến $[2] \, [3] = [2, 3]$.
2. Lần tick thứ nhất trả về $3$ và đặt trạng thái thành $4$. Lần thứ hai trả về $4$ và đặt trạng thái thành $5$.
3. `safeDiv 7 2` là `some 3`, và `safeDiv 3 0` là `none`, nên `twoSteps 7 2 0 = none`.
:::

## Bài tập

::: solution exr:mnd-maybe-laws
Viết $T(X) = \{a, \ast\}$, $T(T(X)) = \{a, \ast, \ast'\}$ và $T(T(T(X))) = \{a, \ast, \ast', \ast''\}$, trong đó mỗi điểm mới được thêm ở bên ngoài. Khi đó $\eta_X(a) = a$, $\mu_X$ giữ $a$ và $\ast$ và gửi $\ast'$ đến $\ast$, ánh xạ $\eta_{T(X)}$ là phép nhúng, và $T(\eta_X)$ gửi $a \mapsto a$ và $\ast \mapsto \ast'$. Vậy $\mu_X \circ \eta_{T(X)}$ và $\mu_X \circ T(\eta_X)$ là ánh xạ đồng nhất của $\{a, \ast\}$.

Ánh xạ $\mu_{T(X)}$ giữ $a$ và $\ast$ và gửi $\ast'$ và $\ast''$ đến $\ast'$. Ánh xạ $T(\mu_X)$ giữ $a$, gửi $\ast$ và $\ast'$ đến $\ast$, và gửi $\ast''$ đến $\ast'$. Cả hai hợp thành với $\mu_X$ đều gửi $a$ đến $a$ và ba điểm mới đến $\ast$.

Với $f \colon \{a, b\} \to \{a\}$, cả $T(f) \circ \mu_{\{a, b\}}$ lẫn $\mu_{\{a\}} \circ T(T(f))$ đều gửi $a$ và $b$ đến $a$ và hai điểm mới đến $\ast$.
:::

::: solution exr:mnd-maybe-algebras
Luật đơn vị $a \circ \eta_X = 1$ nói rằng $a(x) = x$ với $x \in X$. Vậy $a$ được cho bởi $x_0 = a(\ast)$, và $X$ khác rỗng. Ngược lại, cho $a$ là ánh xạ đồng nhất trên $X$ với $a(\ast) = x_0$. Luật kết hợp đúng trên $X$. Tại điểm mới bên trong, $\mu_X$ cho $\ast$ rồi $x_0$, còn $T(a)$ cho $a(\ast) = x_0$ rồi $x_0$. Tại điểm mới bên ngoài, cả hai đường đều cho $\ast$ rồi $x_0$. Một ánh xạ $f$ là một cấu xạ $(X, a) \to (Y, b)$ khi $f \circ a = b \circ T(f)$. Trên $X$ điều này luôn đúng, và tại $\ast$ nó nói rằng $f(x_0) = y_0$.
:::

::: solution exr:mnd-ab-monad
Đơn tử gửi $S$ đến tập $\mathbb{Z}^{(S)}$ các tổng hình thức hữu hạn $\sum n_s e_s$, và gửi một ánh xạ $f$ đến $\sum n_s e_s \mapsto \sum n_s e_{f(s)}$. Đơn vị là $\eta_S(s) = e_s$. Đối đơn vị $\varepsilon_A$ gửi $\sum n_a e_a$ đến $\sum n_a a$, tính trong $A$, nên $\mu_S$ gửi một tổng hình thức $\sum n_v e_v$ của các phần tử $v$ của $\mathbb{Z}^{(S)}$ đến tổng $\sum n_v v$ trong $\mathbb{Z}^{(S)}$. Ở đây $\mu_S(2 e_u + 3 e_v) = 2(e_x - e_y) + 3 e_y = 2 e_x + e_y$.
:::

::: solution exr:mnd-two-point
Theo @prop:mnd-closure-operator, một đơn tử là một ánh xạ đơn điệu $c$ với $x \le c(x)$ và $c(c(x)) = c(x)$. Khi đó $c(1) = 1$, và $c(0)$ là $0$ hoặc $1$. Cả hai lựa chọn đều đơn điệu và lũy đẳng. Lựa chọn thứ nhất là ánh xạ đồng nhất. Lựa chọn thứ hai có $c(0) = c(1) = 1$, và đại số duy nhất của nó là $1$, vì $c(0) \not\le 0$.
:::

::: solution exr:mnd-kleisli-partial
Với một hàm bộ phận $f \colon X \to Y$, ánh xạ $L(f) = \varepsilon_{F(Y)} \circ F(f)$ là ánh xạ $X + 1 \to Y + 1$ trùng với $f$ ở những chỗ $f$ xác định và gửi các điểm còn lại cùng $\ast$ đến $\ast$. Hàm bộ phận $f$ là thu hẹp của $L(f)$ lên $X$, nên $L$ trung thành. Một ánh xạ giữa các tập có điểm gốc $g \colon X + 1 \to Y + 1$ gửi $\ast$ đến $\ast$, nên nó là $L$ của hàm bộ phận xác định tại các $x$ có $g(x) \ne \ast$. Vậy $L$ đầy. Một tập có điểm gốc $(Y, y_0)$ đẳng cấu với $L(Y \setminus \{y_0\})$, qua ánh xạ là đồng nhất trên $Y \setminus \{y_0\}$ và gửi $y_0$ đến $\ast$. Vậy $L$ là [[essentially-surjective-functor|toàn ánh cốt yếu]], và là một tương đương theo @thm:eqv-criterion. Cố định một lần cho tất cả điểm mới $\ast$ của mỗi $X + 1$, với $\ast \ne 0$. Khi đó $L$ không là một đẳng cấu: điểm gốc của $L(X)$ luôn là $\ast$, nên tập có điểm gốc $(\mathbb{N}, 0)$ không có dạng $L(X)$.
:::

::: solution exr:mnd-power-set-algebras
Luật đơn vị đúng, vì $\sup \{x\} = x$. Với luật kết hợp, cho $\mathcal{A}$ là một tập các tập con. Một phần tử $u$ là một cận trên của $\bigcup \mathcal{A}$ đúng khi nó là một cận trên của mỗi $A \in \mathcal{A}$, tức là khi $u \ge \sup A$ với mỗi $A \in \mathcal{A}$. Vậy $\sup \bigcup \mathcal{A} = \sup \{\sup A : A \in \mathcal{A}\}$. Hai cách dựng là ngược nhau, vì trong một dàn đầy đủ $\sup \{x, y\} = y$ đúng khi $x \le y$.

Một ánh xạ $f$ giữa hai đại số như vậy là một cấu xạ khi $f(\sup A) = \sup f(A)$ với mỗi $A$, nghĩa là $f$ bảo toàn mọi cận trên nhỏ nhất. Một ánh xạ như vậy là đơn điệu: từ $x \le y$ ta được $f(y) = f(\sup \{x, y\}) = \sup \{f(x), f(y)\} \ge f(x)$.
:::

::: solution exr:mnd-action-algebras
Luật đơn vị nói rằng $a(e, x) = x$. Luật kết hợp tại $(g, (h, x))$ nói rằng $a(g h, x) = a(g, a(h, x))$, vì $\mu$ cho $(g h, x)$ và $T(a)$ cho $(g, a(h, x))$. Đây là các tiên đề của một tác động. Một cấu xạ thỏa mãn $f(a(g, x)) = b(g, f(x))$, tức là $f(g x) = g f(x)$.

Đặt $F(X) = G \times X$ với tác động $g (h, x) = (g h, x)$. Một ánh xạ giữa các $G$-tập $\varphi \colon G \times X \to Y$ thỏa mãn $\varphi(g, x) = g \varphi(e, x)$, nên nó được xác định bởi ánh xạ $x \mapsto \varphi(e, x)$, và mỗi ánh xạ $X \to Y$ đều xuất hiện. Vậy $F$ là liên hợp trái của hàm tử quên, với đơn vị $\eta_X(x) = (e, x)$. Đối đơn vị là ánh xạ tác động $G \times Y \to Y$, nên $\mu_X(g, (h, x)) = (g h, x)$.

Một tác động của $\mathbb{Z}/2$ trên $\{0, 1, 2\}$ được cho bởi ảnh của $1$, một hoán vị $p$ với $p^2 = 1$. Có $4$ tác động như vậy: ánh xạ đồng nhất và ba phép chuyển vị.
:::

::: solution exr:mnd-ab-monadic
Nhóm abel tự do $\mathbb{Z}^{(S)}$ là liên hợp trái của $U$ (@ex:adj-free-three). Cho $f, g \colon A \to B$ là các đồng cấu nhóm abel, và cho $e \colon B \to C$, $s$ và $t$ là một bộ đối cân bằng chẻ của $U(f)$ và $U(g)$. Như trong chứng minh của @prop:mnd-grp-monadic, $c + c' = e(s(c) + s(c'))$ thỏa mãn $e(b) + e(b') = e(b + b')$, và nó làm $C$ thành một nhóm và $e$ thành một đồng cấu. Nhóm này abel, vì $e(b) + e(b') = e(b + b') = e(b' + b) = e(b') + e(b)$ và $e$ toàn ánh. Phân tích của một đồng cấu $h$ với $h \circ f = h \circ g$ là $h \circ s$, một đồng cấu theo cùng phép tính đó. Nếu $U(q)$ là một bộ đối cân bằng với một đồng cấu $q$, thì song ánh $\varphi$ với $\varphi \circ q = e$ là một đồng cấu. Vậy $U$ tạo các bộ đối cân bằng của các cặp $U$-chẻ, và $U$ có tính đơn tử theo @thm:mnd-beck.
:::

::: solution exr:mnd-comonad-product
Với các luật đối đơn vị, $\varepsilon_{T(X)}(\delta_X(x, a)) = \varepsilon_{T(X)}((x, a), a) = (x, a)$, và $T(\varepsilon_X)((x, a), a) = (\varepsilon_X(x, a), a) = (x, a)$. Với luật đối kết hợp, cả $T(\delta_X) \circ \delta_X$ lẫn $\delta_{T(X)} \circ \delta_X$ đều gửi $(x, a)$ đến $(((x, a), a), a)$.

Viết $c(x) = (c_1(x), \varphi(x))$. Luật đối đơn vị nói rằng $c_1(x) = x$, nên $c(x) = (x, \varphi(x))$ với một ánh xạ $\varphi \colon X \to A$. Khi đó luật đối kết hợp đúng với mỗi $\varphi$, vì cả hai vế đều gửi $x$ đến $((x, \varphi(x)), \varphi(x))$.

Cho $\Sigma \colon \mathsf{Set}/A \to \mathsf{Set}$ gửi một ánh xạ $p \colon Y \to A$ đến $Y$, và cho $R(X)$ là phép chiếu $X \times A \to A$. Một ánh xạ trên $A$ từ $p$ đến $R(X)$ là một cặp $(u, p)$ với $u \colon Y \to X$, nên $\mathsf{Set}(\Sigma(p), X) \cong (\mathsf{Set}/A)(p, R(X))$ và $\Sigma \dashv R$. Đối đơn tử $\Sigma R$ gửi $X$ đến $X \times A$, với phép chiếu làm đối đơn vị.
:::

::: solution exr:mnd-from-adjunction
Đặt $\delta_Y = F(\eta_{G(Y)})$. Tính tự nhiên của $\eta$ tại $G(h)$ cho $\eta_{G(Y')} \circ G(h) = G F G(h) \circ \eta_{G(Y)}$, và áp dụng $F$ cho thấy $\delta$ tự nhiên. Luật đối đơn vị thứ nhất $\varepsilon_{F G(Y)} \circ F(\eta_{G(Y)}) = 1$ là đẳng thức tam giác thứ nhất tại $X = G(Y)$. Luật thứ hai là $F G(\varepsilon_Y) \circ F(\eta_{G(Y)}) = F(G(\varepsilon_Y) \circ \eta_{G(Y)}) = 1$, theo đẳng thức tam giác thứ hai. Với luật đối kết hợp, tính tự nhiên của $\eta$ tại cấu xạ $\eta_{G(Y)}$ cho $G F(\eta_{G(Y)}) \circ \eta_{G(Y)} = \eta_{G F G(Y)} \circ \eta_{G(Y)}$. Áp dụng $F$ cho $F G(\delta_Y) \circ \delta_Y = \delta_{F G(Y)} \circ \delta_Y$.

Với phép liên hợp vị nhóm tự do, $F G(M) = U(M)^\ast$ là vị nhóm tự do trên các phần tử của $M$. Đối đơn vị $\varepsilon_M$ nhân ra một từ, và $\delta_M = F(\eta_{U(M)})$ thay mỗi chữ cái $(m)$ bằng từ có độ dài một $((m))$. Vậy $\delta_M((m_1)(m_2)) = ((m_1))((m_2))$, một từ có độ dài $2$ mà các chữ cái là các từ có độ dài $1$.
:::

::: solution exr:mnd-list-monoids
Luật đơn vị đúng, vì tích của một phần tử là chính phần tử đó. Cho $L = [w_1, \dots, w_k]$ là một danh sách các danh sách. Khi đó $a(\mu_M(L))$ là tích của phép nối các $w_i$. Theo luật kết hợp tổng quát, suy ra từ luật kết hợp bằng quy nạp, tích này bằng tích của các tích $a(w_i)$, trong đó một danh sách rỗng đóng góp đơn vị. Đó là $a(T(a)(L))$. Vậy $(M, a)$ là một đại số.

Xuất phát từ một vị nhóm, đại số cho lại $a([\,]) = e$ và $a([x, y]) = x y$, cùng vị nhóm đó. Xuất phát từ một đại số, vị nhóm cho ánh xạ lấy tích, và ánh xạ này là $a$ theo chứng minh của @thm:mnd-list-monoids. Với sự tương ứng giữa các cấu xạ trong chứng minh đó, hàm tử $\mathsf{Mon} \to \mathsf{Set}^T$ gửi $M$ đến $(M, a)$ và $h$ đến $h$ là một đẳng cấu phạm trù. Đó là hàm tử so sánh, vì $K(M) = (U(M), U(\varepsilon_M))$ và $U(\varepsilon_M)$ nhân ra một danh sách.
:::

::: solution exr:mnd-initial-terminal
Cho $\varphi(h) = G(h) \circ \eta_X$ là song ánh $\mathcal{D}(F(X), Y) \to \mathcal{C}(X, G(Y))$ của phép liên hợp, với nghịch đảo $f \mapsto \varepsilon_Y \circ F(f)$. Vậy $L$ là $\varphi^{-1}$ trên mỗi tập hom. Nó gửi cấu xạ đồng nhất đến cấu xạ đồng nhất, vì $L(\eta_X) = \varepsilon_{F(X)} \circ F(\eta_X) = 1$. Với $f \colon X \to T(Y)$ và $g \colon Y \to T(Z)$, tính tự nhiên của $\varepsilon$ tại $\varepsilon_{F(Z)}$ và tại $F(g)$ cho
$$ L(g \circ_T f) = \varepsilon_{F(Z)} \circ F G(\varepsilon_{F(Z)}) \circ F G F(g) \circ F(f) = \varepsilon_{F(Z)} \circ F(g) \circ \varepsilon_{F(Y)} \circ F(f) = L(g) \circ L(f) . $$
Tiếp theo, $G(L(f)) = G(\varepsilon_{F(Y)}) \circ G F(f) = \mu_Y \circ T(f) = G_T(f)$, và $L(F_T(f)) = \varepsilon_{F(Y)} \circ F(\eta_Y) \circ F(f) = F(f)$ theo một đẳng thức tam giác.

Cho $L'$ là một hàm tử khác như vậy. Khi đó $L'(X) = L'(F_T(X)) = F(X)$. Với $f \colon X \to T(Y)$, cấu xạ $L'(f) \colon F(X) \to F(Y)$ có $\varphi(L'(f)) = G_T(f) \circ \eta_X = \mu_Y \circ \eta_{T(Y)} \circ f = f$, theo tính tự nhiên của $\eta$. Vì $\varphi$ là một song ánh, $L'(f) = \varphi^{-1}(f) = L(f)$.

Vì $L$ là $\varphi^{-1}$ trên các tập hom, nó đầy đủ và trung thành. Ảnh của nó nằm trong phạm trù con đầy của $\mathcal{D}$ trên các vật $F(X)$, và nó đạt tới mỗi vật đó. Vậy $L$ là một tương đương lên phạm trù con này, theo @thm:eqv-criterion.
:::

::: solution exr:mnd-beck
Cho $G = U^T$, với $f, g \colon (A, \alpha) \to (B, b)$ và bộ đối cân bằng chẻ $e$, $s$, $t$ trong $\mathcal{C}$. Đặt $c = e \circ b \circ T(s)$. Dùng $s \circ e = g \circ t$, phương trình $b \circ T(g) = g \circ \alpha$, rồi $e \circ g = e \circ f$, phương trình $f \circ \alpha = b \circ T(f)$ và $f \circ t = 1$:
$$ c \circ T(e) = e \circ b \circ T(g) \circ T(t) = e \circ g \circ \alpha \circ T(t) = e \circ f \circ \alpha \circ T(t) = e \circ b \circ T(f \circ t) = e \circ b . $$
Luật đơn vị là $c \circ \eta_C = e \circ b \circ \eta_B \circ s = e \circ s = 1$. Với luật kết hợp, $T(T(e))$ là một toàn cấu chẻ, và cả $c \circ \mu_C$ lẫn $c \circ T(c)$ đều cho $e \circ b \circ T(b)$ sau khi hợp với nó, theo phương trình $c \circ T(e) = e \circ b$ và các luật của $(B, b)$. Vậy $(C, c)$ là một đại số và $e$ là một đồng cấu đại số. Vì $T(e)$ là một toàn cấu, $c$ là cấu trúc duy nhất như vậy.

Cho $h \colon (B, b) \to (Z, z)$ là một đồng cấu đại số với $h \circ f = h \circ g$. Trong $\mathcal{C}$, $h = k \circ e$ với $k = h \circ s$. Khi đó $k \circ c \circ T(e) = h \circ b = z \circ T(h) = z \circ T(k) \circ T(e)$, và giản ước $T(e)$ cho thấy $k$ là một đồng cấu đại số. Vậy $e$ là một bộ đối cân bằng trong $\mathcal{C}^T$. Nếu một đồng cấu đại số $q \colon (B, b) \to (Y, y)$ có $U^T(q)$ là một bộ đối cân bằng, gọi $\varphi \colon Y \to C$ là đẳng cấu với $\varphi \circ q = e$. Khi đó $q$ là một toàn cấu chẻ, và cùng phép giản ước đó cho thấy $\varphi$ là một đồng cấu đại số. Vậy $q$ là một bộ đối cân bằng trong $\mathcal{C}^T$. Do đó $U^T$ tạo các bộ đối cân bằng của các cặp $U^T$-chẻ.

Với một hàm tử đơn tử $G = U^T \circ K$, một cặp $G$-chẻ $f, g$ trong $\mathcal{D}$ cho cặp $U^T$-chẻ $K(f), K(g)$. Bộ đối cân bằng được tạo của nó $q \colon K(B) \to (C, c)$ đẳng cấu với $K(q')$ với một cấu xạ $q' \colon B \to Y$, vì $K$ đầy và [[essentially-surjective-functor|toàn ánh cốt yếu]]. Khi đó $q'$ là một bộ đối cân bằng, vì một tương đương phản ánh các bộ đối cân bằng, và $G(q')$ đẳng cấu với $e$. Tương tự, $G$ phản ánh các bộ đối cân bằng này, vì $U^T$ và $K$ đều phản ánh chúng.
:::

::: solution exr:mnd-chaus
Các tập $\widehat{A}$ phủ $\beta X$ và $\widehat{A} \cap \widehat{B} = \widehat{A \cap B}$, nên chúng tạo thành một cơ sở. Với $\mathcal{U} \ne \mathcal{V}$ có $A \in \mathcal{U}$ với $X \setminus A \in \mathcal{V}$, và $\widehat{A}$ và $\widehat{X \setminus A}$ là các lân cận rời nhau. Vậy $\beta X$ là Hausdorff. Giả sử các tập cơ sở $\widehat{A_i}$ phủ $\beta X$ mà không có phủ con hữu hạn. Khi đó mỗi giao hữu hạn của các tập $X \setminus A_i$ đều khác rỗng, nên các tập này tạo thành một cơ sở lọc, và cơ sở lọc này nằm trong một siêu lọc $\mathcal{U}$ theo @thm:club-ultrafilter-exists. Siêu lọc $\mathcal{U}$ này không nằm trong $\widehat{A_i}$ nào, mâu thuẫn. Vậy $\beta X$ compact.

Cho $f \colon X \to K$ với $K$ là Hausdorff compact, và đặt $\bar f(\mathcal{U}) = \lim f(\mathcal{U})$. Khi đó $\bar f(\eta_X(x)) = f(x)$. Về tính liên tục, cho $V$ mở với $\bar f(\mathcal{U}) \in V$. Vì $K$ chính quy, có một tập mở $W$ với $\bar f(\mathcal{U}) \in W$ và $\overline{W} \subseteq V$. Khi đó $A = f^{-1}(W) \in \mathcal{U}$. Với mỗi $\mathcal{U}' \in \widehat{A}$, tập đóng $\overline{W}$ nằm trong $f(\mathcal{U}')$, nên $\lim f(\mathcal{U}') \in \overline{W} \subseteq V$. Vậy $\widehat{A} \subseteq \bar f^{-1}(V)$. Mỗi tập cơ sở khác rỗng $\widehat{A}$ chứa một siêu lọc chính, nên $\eta_X(X)$ trù mật, và hai ánh xạ liên tục vào một không gian Hausdorff trùng nhau trên nó thì bằng nhau. Vậy $\eta_X$ là một mũi tên phổ dụng, và $X \mapsto \beta X$ là liên hợp trái của hàm tử quên (@thm:adj-universal-arrows).

Đơn tử gửi $X$ đến tập $\beta X$, với đơn vị $\eta_X$. Đối đơn vị tại $K$ mở rộng ánh xạ đồng nhất, nên nó là $\mathcal{U} \mapsto \lim \mathcal{U}$, và $\mu_X(\mathfrak{U})$ là giới hạn của $\mathfrak{U}$ trong $\beta X$. Đặt $\mathcal{V} = \{A : \widehat{A} \in \mathfrak{U}\}$. Các lân cận cơ sở của $\mathcal{V}$ là các $\widehat{A}$ với $A \in \mathcal{V}$, và chúng nằm trong $\mathfrak{U}$. Vậy $\mathfrak{U}$ hội tụ đến $\mathcal{V}$, và $\mu_X$ là phép nhân của đơn tử siêu lọc. Trên một tập hữu hạn $X$, không gian $\beta X$ là $X$ với tôpô rời rạc, nên đơn tử là đơn tử đồng nhất, sai khác song ánh $\eta_X$.
:::

::: solution exr:mnd-manes
Các tập $\varnothing$ và $X$ đóng, và mọi giao của các tập đóng là đóng. Nếu $A \cup B \in \mathcal{U}$ thì $A \in \mathcal{U}$ hoặc $B \in \mathcal{U}$, nên $a(\mathcal{U}) \in A \cup B$ khi $A$ và $B$ đóng. Vậy các tập đóng tạo thành một tôpô.

Đặt $c(A) = \{a(\mathcal{U}) : A \in \mathcal{U}\}$. Nó chứa $A$, nhờ các siêu lọc chính, và mỗi tập đóng chứa $A$ đều chứa $c(A)$. Ta chứng minh $c(A)$ đóng. Cho $c(A) \in \mathcal{U}$. Với $B \in \mathcal{U}$, tập $B \cap c(A)$ khác rỗng, nên tập $S_B = \widehat{A} \cap a^{-1}(B)$ của $\beta X$ khác rỗng. Họ các tập $S_B$ đóng với phép giao hữu hạn, nên chúng nằm trong một siêu lọc $\mathfrak{U}$ trên $\beta X$. Khi đó $\beta a(\mathfrak{U}) \supseteq \mathcal{U}$, nên $\beta a(\mathfrak{U}) = \mathcal{U}$, và $A \in \mu_X(\mathfrak{U})$ vì $\widehat{A} \in \mathfrak{U}$. Theo luật kết hợp, $a(\mathcal{U}) = a(\mu_X(\mathfrak{U})) \in c(A)$. Vậy $c(A)$ là bao đóng của $A$.

Nếu $a(\mathcal{U}) = x$ và $O$ là một tập mở chứa $x$, thì $X \setminus O$ đóng và không chứa $a(\mathcal{U})$, nên $X \setminus O \notin \mathcal{U}$ và $O \in \mathcal{U}$. Vậy $\mathcal{U}$ hội tụ đến $a(\mathcal{U})$. Ngược lại, cho $\mathcal{U}$ hội tụ đến $x$. Khi đó $x \in c(B)$ với mỗi $B \in \mathcal{U}$, nên các tập $\widehat{B} \cap a^{-1}(\{x\})$ với $B \in \mathcal{U}$ khác rỗng, và chúng nằm trong một siêu lọc $\mathfrak{U}$. Khi đó $\beta a(\mathfrak{U}) = \eta_X(x)$ và $\mu_X(\mathfrak{U}) = \mathcal{U}$, nên $a(\mathcal{U}) = a(\eta_X(x)) = x$ theo luật kết hợp. Vậy mỗi siêu lọc hội tụ, và hội tụ đến đúng điểm $a(\mathcal{U})$. Không gian compact theo @thm:fil-compact-ultrafilters. Một bộ lọc có hai giới hạn nằm trong một siêu lọc có hai giới hạn, nên không gian là Hausdorff theo @thm:fil-closure-filters.

Trong một không gian Hausdorff compact, $x \in \overline{A}$ đúng khi có một siêu lọc chứa $A$ hội tụ đến $x$, theo @thm:fil-closure-filters và @lem:fil-ultra-cluster. Vậy các tập đóng được xác định bởi $\lim$, và tôpô là duy nhất. Cuối cùng, cho $f \colon (X, a) \to (Y, b)$ là một đồng cấu đại số và $B \subseteq Y$ đóng. Nếu $f^{-1}(B) \in \mathcal{U}$ thì $B \in \beta f(\mathcal{U})$, nên $f(a(\mathcal{U})) = b(\beta f(\mathcal{U})) \in B$. Vậy $f^{-1}(B)$ đóng, và $f$ liên tục.
:::

::: solution exr:mnd-moggi
Viết $i_x(y) = (x, y)$, nên $t(x, w) = T(i_x)(w)$. Với $g \colon Y \to Y'$, $(1 \times g) \circ i_x = i_x \circ g$, nên $T(1 \times g)(t(x, w)) = t(x, T(g)(w))$. Với $h \colon X \to X'$, $(h \times 1) \circ i_x = i_{h(x)}$, nên $T(h \times 1)(t(x, w)) = t(h(x), w)$. Theo tính tự nhiên của $\eta$, $t(x, \eta_Y(y)) = \eta(i_x(y)) = \eta(x, y)$. Theo tính tự nhiên của $\mu$, $t(x, \mu_Y(W)) = \mu(T(T(i_x))(W))$. Vế còn lại của tiên đề, $\mu \circ T(t) \circ t_{X, T(Y)}$ tại $(x, W)$, là $\mu(T(t(x, -))(W)) = \mu(T(T(i_x))(W))$.

Cho $t'$ tự nhiên theo $X$, với $t'_{1, Y}(\ast, w) = T(i_\ast)(w)$. Với $x \in X$, cho $p_x \colon \{\ast\} \to X$ chọn $x$. Tính tự nhiên tại $p_x$ cho $t'(x, w) = T(p_x \times 1)(T(i_\ast)(w)) = T(i_x)(w)$.

Với $m \colon X \to T(Y)$ và $f \colon X \times Y \to T(Z)$, chương trình `do let y ← m x; f x y` có nghĩa là ánh xạ
$$ x \mapsto \mu_Z\bigl(T(f)(t(x, m(x)))\bigr) . $$
Độ mạnh (strength) mang ngữ cảnh $x$ vào phép tính $m(x)$, để $f$ có thể dùng cả $x$ lẫn $y$. Với đơn tử danh sách, đó là phép nối các danh sách $f(x, y)$ theo các phần tử $y$ của $m(x)$.
:::

::: solution exr:mnd-compute
`Algebras(Power{}, 3)` trả về $6$ ánh xạ. Theo @prop:mnd-power-set-algebras, một đại số trên $\{0, 1, 2\}$ là một dàn đầy đủ với $a = \sup$. Một dàn trên $3$ phần tử có phần tử nhỏ nhất $\sup \varnothing$ và phần tử lớn nhất $\sup X$, và phần tử thứ ba nằm giữa chúng, nên nó là một xích. Các xích trên $3$ phần tử có tên là $3! = 6$ thứ tự. Đơn tử maybe có $3$ đại số, mỗi đại số ứng với một cách chọn điểm gốc. Đơn tử $\mathbb{Z}/3 \times -$ có $3$ đại số, mỗi đại số ứng với một đồng cấu $\mathbb{Z}/3 \to S_3$: đồng cấu tầm thường và hai đồng cấu gửi $1$ đến một chu trình độ dài $3$.
:::

::: solution exr:mnd-lean
Mathlib dựng `adj.toMonad` với hàm tử `F ⋙ G`, đơn vị `adj.unit` và phép nhân là `G` áp dụng vào đối đơn vị tại `F.obj X`. Vậy cả hai mệnh đề đều đúng theo định nghĩa:

```lean
import Mathlib.CategoryTheory.Monad.Adjunction
open CategoryTheory

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (X : C) : adj.toMonad.obj X = G.obj (F.obj X) :=
  rfl

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (X : C) :
    adj.toMonad.μ.app X = G.map (adj.counit.app (F.obj X)) :=
  rfl
```
:::
