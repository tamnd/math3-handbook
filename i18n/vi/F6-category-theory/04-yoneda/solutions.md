---
title: Lời giải
source: content/F6-category-theory/04-yoneda/solutions.md
source_hash: "7e7d6f42"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:yon-cayley
1. $\lambda_1$ gửi $h$ đến $1 + h$, nên nó là chu trình $(0\,1\,2\,3)$.
2. Phép nhân phải $\rho_s \colon h \mapsto h s$. Nó giao hoán với mỗi $\lambda_g$, vì $g (h s) = (g h) s$. Nếu $\rho_s = \lambda_g$, thì $g = \lambda_g(1) = \rho_s(1) = s$, nhưng $\rho_s(t) = t s$ và $\lambda_s(t) = s t$ khác nhau, vì $s$ và $t$ không giao hoán.
3. $\mathord{\downarrow} 6 = \{1, 2, 3, 6\}$. Tập dưới $\{1, 2, 3\}$ không có phần tử lớn nhất, nên nó không phải là $\mathord{\downarrow} x$ với bất kỳ $x$ nào.
:::

::: answer chk:yon-representable
1. Đặt $A = \{0, 1\} \times \{0, 1\}$. Gửi $\chi \colon X \to A$ đến cặp $(\chi^{-1}(\{1\} \times \{0, 1\}), \chi^{-1}(\{0, 1\} \times \{1\}))$. Đây là một song ánh, vì một ánh xạ đến $A$ là một cặp ánh xạ đến $\{0, 1\}$, và mỗi ánh xạ này là một tập con theo @prop:yon-power-set. Nó tự nhiên vì cùng lý do như trong chứng minh đó: $(\chi \circ f)^{-1}(B) = f^{-1}(\chi^{-1}(B))$.
2. $\operatorname{Hom}(-, 0)$ có một đỉnh duy nhất $1_0$ và không có cạnh nào, vì $\operatorname{Hom}(1, 0)$ rỗng. $\operatorname{Hom}(-, 1)$ có hai đỉnh $u$ và $v$ và một cạnh duy nhất $1_1$, từ $1_1 \circ u = u$ đến $1_1 \circ v = v$.
3. Tập con $1_{\{0, 1\}}^{-1}(1) = \{1\}$ của $\{0, 1\}$, và tập mở $\{1\}$ của $S$.
:::

::: answer chk:yon-lemma
1. $\alpha^S_{\{a, b\}}(f) = \mathcal{P}(f)(S) = f^{-1}(\{1, 2\}) = \{a\}$.
2. Hai, một cho mỗi cạnh của $F$, vì $|F(1)| = 2$. Cạnh của $\operatorname{Hom}(-, 1)$ đi đến một trong hai khuyên, và cả hai đỉnh đi đến đỉnh duy nhất.
3. Hàm tử quên $U$ được biểu diễn bởi $\mathbb{Z}[x]$, theo A4, @prop:pring-universal. Vậy các phép biến đổi $U \Rightarrow U$ tương ứng với các phần tử của $U(\mathbb{Z}[x]) = \mathbb{Z}[x]$. Đa thức $p$ cho phép biến đổi $r \mapsto p(r)$ tại mỗi vành. Tập các phép biến đổi này là đếm được.
:::

::: answer chk:yon-embedding
1. $\mathsf{y}(1)(0) = \{0 \to 1\}$, $\mathsf{y}(1)(1) = \{1_1\}$ và $\mathsf{y}(1)(2) = \varnothing$. Ánh xạ ứng với $0 \le 1$ gửi $1_1$ đến $0 \to 1$, và các ánh xạ ứng với $1 \le 2$ và $0 \le 2$ là các ánh xạ rỗng.
2. $\mathsf{y}(1) = \lambda_1$ gửi $h$ đến $1 + h$, nên $0 \mapsto 1 \mapsto 2 \mapsto 0$. Nó giao hoán với mỗi phép nhân phải, vì $1 + (h + g) = (1 + h) + g$.
3. Ánh xạ $m \mapsto \lambda_m$, với $\lambda_m(h) = m h$, là một đồng cấu vị nhóm, và nó đơn ánh vì $\lambda_m(1) = m$. Ảnh của nó là một vị nhóm các ánh xạ $M \to M$. Các ánh xạ này không nhất thiết là song ánh: trong vị nhóm $(\mathbb{Z}, \cdot)$, ánh xạ $\lambda_0$ gửi mọi phần tử đến $0$.
:::

::: answer chk:yon-universal
1. Hàm tử $S \mapsto \operatorname{Hom}(R, S) \times S \times S$, với phần tử phổ dụng $(R[x, y], (\iota, x, y))$.
2. Có: mỗi tập con $T \subseteq Y$ là $f^{-1}(\{0\})$ với đúng một ánh xạ $f \colon Y \to \{0, 1\}$, là ánh xạ có $f = 0$ trên $T$ và $f = 1$ ngoài $T$. Đẳng cấu $h$ có $h^{-1}(\{1\}) = \{0\}$, nên $h$ là ánh xạ hoán đổi $0$ và $1$.
3. Phần tử phổ dụng $(X \times Y, (p_1, p_2))$ của tiền bó $Z \mapsto \operatorname{Hom}(Z, X) \times \operatorname{Hom}(Z, Y)$ trên $\mathsf{Set}$. Một ánh xạ $Z \to X \times Y$ được xác định bởi hai tọa độ của nó.
:::

::: answer chk:yon-elements
1. Cạnh $(1, 1_1)$. Từ đỉnh $(0, u)$ có đúng một cấu xạ đến nó, là $u$, và từ $(0, v)$ có đúng một, là $v$. Từ chính nó chỉ có cấu xạ đồng nhất.
2. Với mỗi vật $(G, g)$ có đúng một đồng cấu $f \colon \mathbb{Z} \to G$ với $f(1) = g$, cụ thể là $f(n) = g^n$.
3. Với $\mathbb{Z}/4$ tác động lên chính nó, cả bốn vật đều là vật cuối. Với tác động lên $\{0, 1\}$, không vật nào: nhóm con ổn định của mỗi điểm là $\{0, 2\}$, nên mỗi $y$ là $x \cdot g$ với hai phần tử $g$.
:::

::: answer chk:yon-compute
1. Năm: ba cấu xạ đồng nhất của $(0, u)$, $(0, v)$ và $(1, 1_1)$, và các cấu xạ $u$ và $v$ đến $(1, 1_1)$.
2. Nó thử mọi ánh xạ $F(0) \to F(0)$ và mọi ánh xạ $F(1) \to F(1)$, nên có $m^m \cdot n^n$ họ.
:::

## Bài tập

::: solution exr:yon-abelian
Một đồng cấu $f \colon \mathbb{Z} \to A$ được xác định bởi $f(1)$, vì $f(n) = n f(1)$, và mỗi $a \in A$ cho đồng cấu $n \mapsto n a$. Vậy $f \mapsto f(1)$ là một song ánh $\operatorname{Hom}(\mathbb{Z}, A) \to A$. Nó tự nhiên: với $\varphi \colon A \to B$, ánh xạ $\varphi \circ f$ đi đến $\varphi(f(1))$. Vậy $(\mathbb{Z}, 1)$ là một phần tử phổ dụng. $(\mathbb{Z}, -1)$ cũng vậy: mỗi $a$ là $f(-1)$ với đúng một $f$, cụ thể là $f(n) = -n a$.
:::

::: solution exr:yon-products-of-sets
Đặt $1 = \{\ast\}$. Một ánh xạ $f \colon 1 \to X$ được xác định bởi $f(\ast)$, và $g \circ f$ đi đến $g(f(\ast))$, nên $(1, \ast)$ là một phần tử phổ dụng của hàm tử đồng nhất. Đặt $2 = \{0, 1\}$. Một ánh xạ $f \colon 2 \to X$ được xác định bởi cặp $(f(0), f(1))$, và $g \circ f$ đi đến $(g(f(0)), g(f(1))) = (g \times g)(f(0), f(1))$. Vậy $(2, (0, 1))$ là một phần tử phổ dụng của $X \mapsto X \times X$.
:::

::: solution exr:yon-empty-presheaf
$E$ không biểu diễn được. Với mỗi tập $A$, tập hom $\operatorname{Hom}(\varnothing, A)$ có một phần tử, là ánh xạ rỗng, nhưng $E(\varnothing)$ rỗng. Tiền bó $F$ được biểu diễn bởi một tập $1$ có một phần tử: $\operatorname{Hom}(X, 1)$ có đúng một phần tử với mỗi $X$, và mọi ánh xạ $\{0\} \to \{0\}$ đều là ánh xạ đồng nhất, nên các song ánh là tự nhiên. Phần tử phổ dụng là $(1, 0)$.
:::

::: solution exr:yon-down-set-representable
Theo @def:yon-universal-element, $(x, \ast)$ là một phần tử phổ dụng của $D$ khi, với mỗi $y$ có $D(y) \ne \varnothing$, có đúng một cấu xạ $y \to x$, và không có cấu xạ nào khi $D(y) = \varnothing$. Trong một tập sắp thứ tự bộ phận có nhiều nhất một cấu xạ $y \to x$, nên điều kiện nói rằng: $y \in D$ khi và chỉ khi $y \le x$. Tức là $x \in D$, $D = \mathord{\downarrow} x$, và $x$ là phần tử lớn nhất của $D$. Ngược lại, nếu $x$ là phần tử lớn nhất của tập dưới $D$, thì $D = \mathord{\downarrow} x$ và $(x, \ast)$ là phổ dụng. Theo @prop:yon-universal, $D$ biểu diễn được đúng trong trường hợp này.
:::

::: solution exr:yon-power-units
Theo @prop:yon-ring-units, $U$ được biểu diễn bởi $A = \mathbb{Z}[x, x^{-1}]$, với phần tử phổ dụng $x$. Theo @cor:yon-covariant, các phép biến đổi $U \Rightarrow U$ tương ứng với các phần tử khả nghịch của $A$, và phần tử khả nghịch $w$ cho phép biến đổi gửi $u$ đến $\varphi_u(w)$, trong đó $\varphi_u \colon A \to R$ là đồng cấu có $\varphi_u(x) = u$.

Các phần tử khả nghịch của $A$ là $\pm x^n$ với $n \in \mathbb{Z}$. Viết một phần tử khả nghịch dưới dạng $f = x^a g$ với $g \in \mathbb{Z}[x]$ và $g(0) \ne 0$, và nghịch đảo của nó dưới dạng $x^b k$ theo cùng cách. Khi đó $g k = x^{-a-b}$ trong $\mathbb{Z}[x]$, và $g(0) k(0) \ne 0$, nên $a + b = 0$ và $g k = 1$. Các phần tử khả nghịch của $\mathbb{Z}[x]$ là $\pm 1$, nên $f = \pm x^a$.

Vậy các phép biến đổi là $u \mapsto u^n$ và $u \mapsto -u^n$ với $n \in \mathbb{Z}$. Các phép biến đổi loại thứ nhất là đồng cấu nhóm tại mỗi vành, vì các vành giao hoán. Các phép biến đổi loại thứ hai thì không: tại $\mathbb{Q}$ chúng gửi $1$ đến $-1$.
:::

::: solution exr:yon-idempotents
Đặt $A = \mathbb{Z}[x]/(x^2 - x)$. Theo A4, @prop:pring-universal, một đồng cấu $\mathbb{Z}[x] \to R$ được xác định bởi ảnh $e$ của $x$, và mọi $e$ đều xuất hiện. Theo A4, @prop:rquo-universal, nó phân tích qua $A$ khi và chỉ khi nó gửi $x^2 - x$ đến $0$, tức là khi $e^2 = e$. Vậy $\varphi \mapsto \varphi(x)$ là một song ánh từ $\operatorname{Hom}(A, R)$ đến tập các phần tử lũy đẳng của $R$. Nó tự nhiên, vì $\psi \circ \varphi$ đi đến $\psi(\varphi(x))$, như trong chứng minh của @prop:yon-ring-units.

Đồng cấu $\mathbb{Z}[x] \to \mathbb{Z} \times \mathbb{Z}$, $p \mapsto (p(0), p(1))$, là toàn ánh, vì $a + (b - a) x$ đi đến $(a, b)$. Hạt nhân của nó là iđêan $(x^2 - x)$: chia $p$ cho đa thức monic $x^2 - x$ để được $p = (x^2 - x) q + c + d x$. Khi đó $p(0) = c$ và $p(1) = c + d$, nên cả hai triệt tiêu khi và chỉ khi $c = d = 0$. Định lý đẳng cấu thứ nhất cho $A \cong \mathbb{Z} \times \mathbb{Z}$.
:::

::: solution exr:yon-equivalence-relations
1. Nếu $\sim$ là một quan hệ tương đương trên $X$, thì $f(y) \sim f(y')$ có tính phản xạ, đối xứng và bắc cầu theo $y$ và $y'$, nên $Q(f)(\sim)$ là một quan hệ tương đương trên $Y$. Với ánh xạ đồng nhất, $Q(1_X)(\sim) = {\sim}$. Với $g \colon Z \to Y$, cả $Q(f \circ g)(\sim)$ và $Q(g)(Q(f)(\sim))$ đều liên hệ $z$ với $z'$ khi và chỉ khi $f(g(z)) \sim f(g(z'))$.
2. Giả sử $Q \cong \operatorname{Hom}(-, A)$. Một tập có một phần tử có một quan hệ tương đương, và $\operatorname{Hom}(\{0\}, A)$ có $|A|$ phần tử, nên $|A| = 1$. Khi đó $\operatorname{Hom}(\{0, 1\}, A)$ có một phần tử, nhưng $\{0, 1\}$ có hai quan hệ tương đương. Đây là một mâu thuẫn.
:::

::: solution exr:yon-down-set-meets
1. Với mỗi $z$, mệnh đề $z \le x \wedge y$ tương đương với $z \le x$ và $z \le y$, theo định nghĩa của cận dưới lớn nhất. Vậy $z \in \mathord{\downarrow} (x \wedge y)$ khi và chỉ khi $z \in \mathord{\downarrow} x \cap \mathord{\downarrow} y$.
2. $\mathord{\downarrow} 4 \cup \mathord{\downarrow} 6 = \{1, 2, 4\} \cup \{1, 2, 3, 6\} = \{1, 2, 3, 4, 6\}$, và $\mathord{\downarrow} 12$ gồm cả sáu ước. Cận trên nhỏ nhất của $4$ và $6$ là $12$, và hợp không chứa $12$.
:::

::: solution exr:yon-closed-sets
Gửi một ánh xạ liên tục $\chi \colon X \to S$ đến $\chi^{-1}(0)$. Đây là phần bù của $\chi^{-1}(1)$, một tập mở, nên nó là tập đóng. Một tập đóng $Z$ là $\chi^{-1}(0)$ với đúng một ánh xạ liên tục $\chi$, là ánh xạ $\chi_U$ của @prop:yon-sierpinski với $U = X \setminus Z$. Các song ánh là tự nhiên, vì $(\chi \circ f)^{-1}(0) = f^{-1}(\chi^{-1}(0))$. Phần tử phổ dụng là $(S, \{0\})$, điểm đóng.

Các ánh xạ $U \mapsto X \setminus U$ là các song ánh từ các tập mở đến các tập đóng, và chúng tạo thành một đẳng cấu tự nhiên, vì $f^{-1}(X \setminus U) = Y \setminus f^{-1}(U)$ với $f \colon Y \to X$.
:::

::: solution exr:yon-covariant-power-set
Ảnh của ảnh là ảnh theo hợp thành, $g(f(S)) = (g \circ f)(S)$, và $1_X(S) = S$, nên $\mathcal{P}_\ast$ là một hàm tử. Giả sử $\mathcal{P}_\ast \cong \operatorname{Hom}(A, -)$. Tập $\mathcal{P}_\ast(\varnothing) = \{\varnothing\}$ có một phần tử, nên $\operatorname{Hom}(A, \varnothing)$ có một phần tử, và khi đó $A = \varnothing$. Nhưng $\operatorname{Hom}(\varnothing, \{0\})$ có một phần tử, còn $\mathcal{P}_\ast(\{0\})$ có hai. Đây là một mâu thuẫn.
:::

::: solution exr:yon-covariant-direct
Đặt $\theta(\alpha) = \alpha_X(1_X)$. Với $x \in G(X)$, đặt $\alpha^x_Y(f) = G(f)(x)$ với $f \colon X \to Y$. Phép này tự nhiên: với $g \colon Y \to Z$, $\alpha^x_Z(g \circ f) = G(g \circ f)(x) = G(g)(G(f)(x)) = G(g)(\alpha^x_Y(f))$. Khi đó $\theta(\alpha^x) = G(1_X)(x) = x$. Ngược lại, cho $\alpha$ tự nhiên, và $f \colon X \to Y$. Hình vuông tự nhiên của $f$, áp dụng cho $1_X$, cho $\alpha_Y(f \circ 1_X) = G(f)(\alpha_X(1_X))$, nên $\alpha = \alpha^{\theta(\alpha)}$. Vậy $\theta$ và $x \mapsto \alpha^x$ là các song ánh nghịch đảo của nhau.
:::

::: solution exr:yon-truth-values
1. Gọi $D$ là tập các $x$ có $F(x) \ne \varnothing$. Nếu $y \le x$ và $F(x) \ne \varnothing$, thì $F$ cho một ánh xạ $F(x) \to F(y)$, nên $F(y) \ne \varnothing$. Vậy $D$ là một tập dưới. Tiền bó của $D$, với $\{\ast\}$ trên $D$, đẳng cấu với $F$, vì các ánh xạ giữa các tập có một phần tử là song ánh và mọi hình vuông của chúng đều giao hoán.
2. Một phép biến đổi cần một ánh xạ $F(x) \to G(x)$ tại mỗi $x$. Ánh xạ như vậy tồn tại khi và chỉ khi $F(x) = \varnothing$ hoặc $G(x) \ne \varnothing$, và nó duy nhất, vì $G(x)$ có nhiều nhất một phần tử. Vì cùng lý do, mọi hình vuông đều giao hoán. Vậy có một phép biến đổi khi $D_F \subseteq D_G$, và không có phép nào trong trường hợp ngược lại.
3. Mỗi $\mathsf{y}(x)$ có nhiều nhất một phần tử trong mỗi tập, và tập dưới của nó là $\mathord{\downarrow} x$. Theo @thm:yon-embedding, có một song ánh giữa $\operatorname{Hom}(x, x')$ và các phép biến đổi $\mathsf{y}(x) \Rightarrow \mathsf{y}(x')$. Theo phần 2, một vế khác rỗng khi và chỉ khi $x \le x'$, và vế kia khi và chỉ khi $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$.
:::

::: solution exr:yon-frac-direct
Gọi $j \colon R \to \operatorname{Frac} R$ là $a \mapsto a/1$. Tính chất của $K$, áp dụng cho $j$, cho $\Phi \colon K \to \operatorname{Frac} R$ với $\Phi \circ \iota = j$. A4, @thm:idom-universal, áp dụng cho $\iota$, cho $\Psi \colon \operatorname{Frac} R \to K$ với $\Psi \circ j = \iota$. Khi đó $\Phi \circ \Psi \circ j = j$. Ánh xạ đồng nhất của $\operatorname{Frac} R$ cũng thỏa mãn điều này, nên tính duy nhất trong A4, @thm:idom-universal, cho $\Phi \circ \Psi = 1$. Tương tự, $\Psi \circ \Phi \circ \iota = \iota$, và tính duy nhất trong tính chất của $K$ cho $\Psi \circ \Phi = 1$. Vậy $\Phi$ là một đẳng cấu gửi $\iota(a)$ đến $a/1$. Mọi đẳng cấu như vậy đều thỏa mãn $\Phi \circ \iota = j$, nên nó duy nhất.

Trong chứng minh của @thm:yon-unique, các hợp thành $\Phi \circ \Psi$ và $\Psi \circ \Phi$ ẩn trong $\gamma = (\alpha^b)^{-1} \circ \alpha^a$ và nghịch đảo của nó, và các bước về tính duy nhất là tính đơn ánh của $\alpha^b_A$ và @cor:yon-iso.
:::

::: solution exr:yon-abelian-elements
1. Các vật là các cặp $(A, a)$ gồm một nhóm abel và một phần tử. Một cấu xạ $(A, a) \to (B, b)$ là một đồng cấu $f$ với $f(a) = b$, và phép hợp thành là phép hợp thành các đồng cấu.
2. Theo @thm:yon-elements, các vật đầu là các phần tử phổ dụng. $(A, a)$ là một phần tử phổ dụng khi và chỉ khi mỗi $(B, b)$ có đúng một $f$ với $f(a) = b$. Áp dụng cho $(\mathbb{Z}, 1)$, điều này cho một đẳng cấu $A \to \mathbb{Z}$ gửi $a$ đến $1$, theo @thm:yon-unique và @exr:yon-abelian. Vậy các vật đầu là các cặp gồm một nhóm cyclic vô hạn và một phần tử sinh, trong đó có $(\mathbb{Z}, 1)$ và $(\mathbb{Z}, -1)$. Giữa hai vật như vậy có đúng một đẳng cấu, là đồng cấu gửi phần tử sinh này đến phần tử sinh kia.
3. Gọi $(T, t)$ là một vật cuối. Có đúng một cấu xạ từ $(0, 0)$, nên $t = 0$. Các cấu xạ $(\mathbb{Z}, 0) \to (T, 0)$ là mọi đồng cấu $\mathbb{Z} \to T$, có $|T|$ đồng cấu như vậy, nên $|T| = 1$. Ngược lại, một nhóm có một phần tử $t$ nhận đúng một cấu xạ từ mỗi vật. Vậy các vật cuối là các nhóm tầm thường cùng với phần tử duy nhất của chúng.
:::

::: solution exr:yon-ext
1. Ánh xạ $q$ là toàn ánh và hạt nhân của nó là $i(\mathbb{Z}/p)$, có $p$ phần tử, nên $|E| = p \cdot p$. Theo A3, @thm:fab-structure, $E$ là $\mathbb{Z}/p^2$ hoặc $\mathbb{Z}/p \times \mathbb{Z}/p$.
2. Cho $E = \mathbb{Z}/p \times \mathbb{Z}/p$. Đặt $e_1 = i(1)$, và chọn $e_2$ với $q(e_2) = 1$. Khi đó $e_1$ và $e_2$ là một cơ sở của $E$ trên $\mathbb{F}_p$, và ánh xạ tuyến tính gửi chúng đến $(1, 0)$ và $(0, 1)$ là một phép tương đương với mở rộng có $i(x) = (x, 0)$ và $q(x, y) = y$. Vậy các mở rộng này tạo thành một lớp.

Cho $E = \mathbb{Z}/p^2$. Các phần tử cấp $p$ là các bội $c p$ với $c \not\equiv 0$, nên $i(1) = a p$ với $a \in (\mathbb{Z}/p)^{\times}$. Ánh xạ $q$ là $q(1) = b$ với $b \ne 0$ trong $\mathbb{Z}/p$, và hạt nhân của nó là $p \mathbb{Z}/p^2$, đúng như cần. Một đẳng cấu $E \to E$ là $x \mapsto u x$ với một phần tử khả nghịch $u$ của $\mathbb{Z}/p^2$. Nó là một phép tương đương từ $(a, b)$ đến $(a', b')$ khi và chỉ khi $a' = u a$ và $b = u b'$ modulo $p$. Vậy tích $a b$ trong $(\mathbb{Z}/p)^{\times}$ không thay đổi, và hai cặp có cùng tích thì tương đương, với $u \equiv a'/a$. Điều này cho $p - 1$ lớp. Các mở rộng với các nhóm $E$ khác nhau không tương đương. Vậy có $1 + (p - 1) = p$ lớp.
:::

::: solution exr:yon-enriched
1. Đặt $M = F(\ast)$ và $m \cdot a = F(a)(m)$. Một tiền bó đảo ngược các hợp thành, nên $(m \cdot a) \cdot b = F(b)(F(a)(m)) = F(a b)(m) = m \cdot (a b)$, và $m \cdot 1 = m$. Mỗi $F(a)$ tuyến tính, và $F$ tuyến tính theo $a$, nên tác động là song tuyến tính. Đây là một $A$-môđun phải. Trong $\operatorname{Hom}(-, \ast)$, ánh xạ ứng với $a$ gửi $h$ đến $h \circ a = h a$, tức là phép nhân phải.
2. Tổng và bội vô hướng của các đồng cấu môđun là các đồng cấu môđun, nên chúng tạo thành một không gian vectơ, và $\varphi \mapsto \varphi(1)$ tuyến tính. Một đồng cấu môđun có $\varphi(a) = \varphi(1 \cdot a) = \varphi(1) \cdot a$, nên nó được xác định bởi $\varphi(1)$. Mỗi $m$ cho đồng cấu $a \mapsto m \cdot a$, đồng cấu này tương thích với tác động vì $m \cdot (a b) = (m \cdot a) \cdot b$. Vậy ánh xạ là một song ánh tuyến tính.
3. Với $M = A$, đồng cấu ứng với $a$ là $\lambda_a \colon h \mapsto a h$. Khi đó $\lambda_a \circ \lambda_b = \lambda_{a b}$ và $\lambda_1 = 1$, nên $a \mapsto \lambda_a$ là một đẳng cấu đại số lên các đồng cấu $A \to A$ của $A$-môđun phải.
:::

::: solution exr:yon-graph-compute
1. Theo @thm:yon-lemma, có $|F(0)| = 2$ và $|F(1)| = 3$, và `Nats` tìm được $2$ và $3$.
2. Gọi các cạnh là $e_0 \colon 0 \to 1$, $e_1 \colon 1 \to 0$ và $e_2 \colon 1 \to 1$. Một ánh xạ đồ thị gửi mỗi cạnh đến một cạnh nối ảnh của hai đầu mút của nó. Nếu nó cố định cả hai đỉnh, nó gửi mỗi cạnh đến cạnh duy nhất có cùng các đầu mút, nên nó là ánh xạ đồng nhất. Nếu nó gửi cả hai đỉnh đến $1$, nó gửi mỗi cạnh đến khuyên $e_2$, và đây là một ánh xạ. Nếu nó gửi cả hai đỉnh đến $0$, khuyên $e_2$ không có ảnh, vì không có khuyên nào tại $0$. Nếu nó hoán đổi hai đỉnh, $e_2$ cũng không có ảnh. Vậy có $2$ ánh xạ.
3. Các vật là $2$ đỉnh và $3$ cạnh. Các cấu xạ là $5$ cấu xạ đồng nhất và, với mỗi cạnh, cấu xạ $u$ từ đỉnh đầu của nó và $v$ từ đỉnh cuối của nó, nên có $5 + 6 = 11$ cấu xạ. Không vật nào là vật cuối, như trong @ex:yon-elements. Bỏ các cạnh $e_1$ và $e_2$: đồ thị trở thành $\operatorname{Hom}(-, 1)$, và cạnh $e_0$ là vật cuối.
:::

::: solution exr:yon-lean-iso
Phép nhúng Yoneda là đầy đủ và trung thành, nên `preimageIso` của `Yoneda.fullyFaithful` cho đẳng cấu:

```lean
import Mathlib.CategoryTheory.Yoneda
open CategoryTheory

example {C : Type*} [Category C] (X Y : C) (e : yoneda.obj X ≅ yoneda.obj Y) : X ≅ Y :=
  Yoneda.fullyFaithful.preimageIso e
```

Cấu xạ $X \to Y$ của nó là `e.hom.app (op X) (𝟙 X)`. Đây là cấu xạ $h$ trong chứng minh của @cor:yon-iso, giá trị tại $1_X$ của phép biến đổi `e.hom`, theo @cor:yon-hom.
:::
