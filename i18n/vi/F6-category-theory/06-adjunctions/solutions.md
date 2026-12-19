---
title: Lời giải
source: content/F6-category-theory/06-adjunctions/solutions.md
source_hash: "f42dcaca"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:adj-free
1. Một đồng cấu từ nhóm tự do trên $3$ chữ cái đến $\mathbb{Z}/2$ là một ánh xạ từ $3$ chữ cái đến $\mathbb{Z}/2$, nên có $2^3 = 8$ đồng cấu. Một đồng cấu $\mathbb{Z}^3 \to \mathbb{Z}/2$ được xác định bởi ảnh của $3$ vectơ cơ sở, nên cũng có $8$ đồng cấu.
2. $\bar\varphi(a b a^{-1}) = (1\,2)(1\,2\,3)(1\,2)$. Từ phải sang trái, $1 \mapsto 2 \mapsto 3 \mapsto 3$, $2 \mapsto 1 \mapsto 2 \mapsto 1$ và $3 \mapsto 3 \mapsto 1 \mapsto 2$. Vậy giá trị là $(1\,3\,2)$.
3. $F(u)$ gửi phần tử sinh $c$ đến chữ cái $b$, và do đó gửi $c^n$ đến $b^n$. Ánh xạ $\varphi(\bar\varphi \circ F(u))$ là thu hẹp của $\bar\varphi \circ F(u)$ trên chữ cái $c$, nên nó gửi $c$ đến $\bar\varphi(b) = (1\,2\,3)$.
:::

::: answer chk:adj-definition
1. $\varepsilon_A$ là đồng cấu gửi $\sum_a n_a e_a$ đến tổng $\sum_a n_a a$ trong $A$. Với $A = \mathbb{Z}/7$, $\varepsilon_A(3 e_1 - 2 e_5) = 3 \cdot 1 - 2 \cdot 5 = -7 \equiv 0$.
2. $F(\eta_S)(s)$ là từ một chữ cái mà chữ cái của nó là từ một chữ cái $s$ của $F(S)$. Đối đơn vị $\varepsilon_{F(S)}$ nhân các chữ cái của một từ trong $F(S)$, nên nó gửi từ này đến $s$. Do đó $\varepsilon_{F(S)} \circ F(\eta_S)$ cố định mỗi phần tử sinh, và nó là ánh xạ đồng nhất.
3. $F(f)$ gửi mỗi chữ cái $s$ đến chữ cái $f(s)$ của $F(U(G))$, và $\varepsilon_G$ gửi chữ cái này đến phần tử $f(s)$ của $G$. Vậy $\varepsilon_G \circ F(f)$ là một đồng cấu trùng với $f$ trên các chữ cái. Theo @thm:pres-universal, nó là $\bar f$.
:::

::: answer chk:adj-gallery
1. Nhóm con hoán tử của $Q_8$ là $\{\pm 1\}$, nên $Q_8^{\mathrm{ab}} = Q_8/\{\pm 1\} \cong (\mathbb{Z}/2)^2$. Một đồng cấu $(\mathbb{Z}/2)^2 \to \mathbb{Z}/4$ gửi hai phần tử sinh đến các phần tử có cấp không quá $2$, tức là $0$ và $2$. Vậy có $2 \cdot 2 = 4$ đồng cấu.
2. $f_\ast(\{1\}) = \{a\}$, $f^\ast(\{a\}) = \{1, 2\}$, $\forall_f(\{1, 3\}) = \{b\}$, vì thớ $\{1, 2\}$ của $a$ không nằm trong $\{1, 3\}$, và $\forall_f(\{1, 2\}) = \{a\}$.
3. Đơn vị gửi $\ast$ đến ánh xạ $y \mapsto (\ast, y)$ từ $Y$ đến $X \times Y$. Có $3^{2 \cdot 2} = 81$ ánh xạ $X \times Y \to Z$, và $(3^2)^2 = 81$ ánh xạ $X \to Z^Y$.
:::

::: answer chk:adj-reflective
1. Nhóm con xoắn là $\mathbb{Z}/4 \oplus \mathbb{Q}/\mathbb{Z}$, vì mọi phần tử của $\mathbb{Q}/\mathbb{Z}$ có cấp hữu hạn. Vậy phản xạ là $\mathbb{Z}^2$.
2. Mỗi tập mở khác rỗng của $X$ chứa $1$, nên hai tập mở khác rỗng luôn giao nhau. Nếu một ánh xạ liên tục $f$ từ $X$ đến một không gian Hausdorff nhận hai giá trị, thì các tập mở rời nhau quanh hai giá trị đó sẽ kéo lùi thành các tập mở khác rỗng rời nhau. Vậy $f$ là hằng. Do đó phản xạ Hausdorff là một điểm, và có $3$ ánh xạ liên tục đến một không gian rời rạc có $3$ điểm.
3. Đơn vị $S \to U(D(S))$ là ánh xạ đồng nhất, một đẳng cấu, nên $D$ đầy đủ và trung thành theo @thm:adj-reflective. Đối đơn vị $D(U(X)) \to X$ chỉ là đẳng cấu khi $X$ rời rạc, nên $U$ không đầy đủ và trung thành. Quả thật, ánh xạ đồng nhất từ một không gian tôpô thô $2$ điểm đến một không gian rời rạc $2$ điểm không liên tục.
:::

::: answer chk:adj-preserves
1. $S \sqcup T$ là một đối tích của $S$ và $T$ trong $\mathsf{Set}$. Liên hợp trái $\mathbb{Z}[-]$ bảo toàn đối tích, nên $\mathbb{Z}[S \sqcup T]$ là một đối tích của $\mathbb{Z}[S]$ và $\mathbb{Z}[T]$ trong $\mathsf{CRing}$. Đối tích là duy nhất sai khác một đẳng cấu, nên $\mathbb{Z}[S \sqcup T] \cong \mathbb{Z}[S] \otimes \mathbb{Z}[T]$.
2. Không. Một liên hợp trái bảo toàn đối tích. Đối tích của $\mathbb{Z}$ và $\mathbb{Z}$ trong $\mathsf{Ab}$ là $\mathbb{Z} \oplus \mathbb{Z}$, là nhóm abel, nhưng đối tích của chúng trong $\mathsf{Grp}$ là nhóm tự do $\mathbb{Z} \ast \mathbb{Z}$, không phải nhóm abel. Vậy $I$ không bảo toàn đối tích này, và nó không phải là một liên hợp trái.
3. $U$ có một liên hợp trái $D$, nên nó bảo toàn mọi giới hạn. Nó có một liên hợp phải $I$, nên nó bảo toàn mọi đối giới hạn.
:::

::: answer chk:adj-galois
1. $3n \le k$ khi và chỉ khi $n \le k/3$, tức là $n \le \lfloor k/3 \rfloor$. Vậy liên hợp trên là $k \mapsto \lfloor k/3 \rfloor$. Tương tự, $k \le 3n$ khi và chỉ khi $\lceil k/3 \rceil \le n$, nên $m$ có liên hợp dưới $k \mapsto \lceil k/3 \rceil$.
2. Xích là một dàn đầy đủ. Theo đối ngẫu của @prop:adj-galois-meets, một ánh xạ đơn điệu có liên hợp trên khi và chỉ khi nó bảo toàn mọi cận trên nhỏ nhất. Một ánh xạ đơn điệu trên một xích bảo toàn các cận trên nhỏ nhất của hai phần tử, và cận trên nhỏ nhất của tập rỗng là $0$, nên điều kiện là $f(0) = 0$. Các ánh xạ đó là $f(0) = 0 \le f(1) \le f(2)$, và có $6$ ánh xạ như vậy.
3. Các tập con đóng của $\{1, 2, 3\}$ là $\varnothing$, $\{1, 2\}$, $\{3\}$ và $\{1, 2, 3\}$. Các tập con đóng của $\{a, b, c\}$ là $\varnothing$, $\{a\}$, $\{b\}$ và $\{a, b\}$. Khi đó $f_\ast(\{1\} \cap \{2\}) = \varnothing$, nhưng $f_\ast(\{1\}) \cap f_\ast(\{2\}) = \{a\}$.
:::

::: answer chk:adj-equivalence
1. $\mathcal{C}_1$ gồm các hợp của các thớ $\varnothing$, $\{1, 2\}$, $\{3\}$ và $\{1, 2, 3\}$. $\mathcal{D}_1$ gồm các tập con của ảnh $\varnothing$, $\{a\}$, $\{b\}$ và $\{a, b\}$.
2. Đơn vị là ánh xạ đồng nhất của $S$, nên $\mathcal{C}_1$ là toàn bộ $\mathsf{Set}$. Đối đơn vị $D(U(X)) \to X$ là một đẳng cấu khi và chỉ khi $X$ rời rạc. Vậy $\mathcal{D}_1$ là phạm trù các không gian rời rạc, và $\mathsf{Set}$ tương đương với nó.
3. Nếu $X = \{1, 2\}$, thì $X$ thuộc $\mathsf{FinOrd}$ và $\beta_X = 1$ là bắt buộc. Trong trường hợp còn lại, có $2! = 2$ song ánh $X \to \{1, 2\}$, và mỗi cách chọn cho một tương đương liên hợp. Quả thật, $R(\beta_X) = \beta_{R(X)} \circ \beta_X \circ \beta_X^{-1} = 1$, vì $R(X)$ thuộc $\mathsf{FinOrd}$, và $\beta_{I(A)} = 1$ với $A$ thuộc $\mathsf{FinOrd}$. Với ánh xạ đồng nhất làm đối đơn vị, đây là hai đẳng thức tam giác.
:::

## Bài tập

::: solution exr:adj-free-abelian-counit
Đơn vị gửi $a$ đến $e_a$ và $b$ đến $e_b$. Đối đơn vị gửi $\sum_x n_x e_x$ đến $\sum_x n_x x$ trong $\mathbb{Z}/3$, trong đó $x$ chạy qua $0, 1, 2$. Vậy $\varepsilon_A(2 e_1 + e_2) = 2 + 2 = 4 \equiv 1$. Nó là toàn ánh, vì $\varepsilon_A(e_x) = x$. Nó không là đơn ánh, vì $\varepsilon_A(e_0) = 0$ trong khi $e_0 \ne 0$.
:::

::: solution exr:adj-coproduct-count
Có $3^3 = 27$ ánh xạ $X \sqcup Y \to Z$, và $3^2 \cdot 3^1 = 27$ cặp. Có $(2 \cdot 1)^3 = 8$ ánh xạ $Z \to X \times Y$, và $2^3 \cdot 1^3 = 8$ cặp. Đẳng thức thứ nhất là phép liên hợp $\sqcup \dashv \Delta$, và đẳng thức thứ hai là $\Delta \dashv \times$.
:::

::: solution exr:adj-floor
Với một số nguyên $k$, $k \le \lfloor r + n \rfloor$ đúng khi và chỉ khi $k \le r + n$, tức là $k - n \le r$, tức là $k - n \le \lfloor r \rfloor$, tức là $k \le \lfloor r \rfloor + n$. Hai số nguyên có cùng tập các số nguyên nhỏ hơn hoặc bằng chúng thì bằng nhau. Với đẳng thức thứ hai, $k \le \lfloor \lfloor r \rfloor / m \rfloor$ đúng khi và chỉ khi $k \le \lfloor r \rfloor / m$, tức là $km \le \lfloor r \rfloor$. Vì $km$ là một số nguyên, điều này đúng khi và chỉ khi $km \le r$, tức là $k \le r/m$, tức là $k \le \lfloor r/m \rfloor$.
:::

::: solution exr:adj-dihedral
Hoán tử $r s r^{-1} s^{-1} = r^2$ nằm trong nhóm con hoán tử, nên nhóm con này chứa $\{1, r^2\}$. Thương $D_4/\{1, r^2\}$ có cấp $4$, và mọi phần tử của nó có cấp không quá $2$, nên nó là nhóm abel và đẳng cấu với $(\mathbb{Z}/2)^2$. Vậy nhóm con hoán tử là $\{1, r^2\}$, và $D_4^{\mathrm{ab}} \cong (\mathbb{Z}/2)^2$. Theo @prop:adj-abelianization, các đồng cấu $D_4 \to \mathbb{C}^{\times}$ là các đồng cấu $(\mathbb{Z}/2)^2 \to \mathbb{C}^{\times}$. Mỗi phần tử sinh đi đến $1$ hoặc $-1$, nên có $4$ đồng cấu.
:::

::: solution exr:adj-group-ring
Một đồng cấu vành $h$ gửi phần tử khả nghịch $e_g$, với nghịch đảo $e_{g^{-1}}$, đến một phần tử khả nghịch, và $h(e_g e_{g'}) = h(e_{g g'})$, nên $g \mapsto h(e_g)$ là một đồng cấu nhóm $G \to R^{\times}$. Ngược lại, cho $k \colon G \to R^{\times}$ là một đồng cấu. Ánh xạ cộng tính $h(\sum_g a_g e_g) = \sum_g a_g k(g)$ xác định tốt vì $\mathbb{Z}[G]$ là nhóm abel tự do trên các $e_g$. Nó có tính nhân trên cơ sở, vì $h(e_g e_{g'}) = k(g g') = k(g) k(g')$, nên theo tính song tuyến tính, nó là một đồng cấu vành, với $h(e_1) = 1$. Nó là đồng cấu vành duy nhất với $h(e_g) = k(g)$, vì các $e_g$ sinh ra $\mathbb{Z}[G]$. Với một đồng cấu nhóm $u \colon G' \to G$ và một đồng cấu vành $v \colon R \to R'$, cả hai vế của @eq:adj-natural gửi $g'$ đến $v(h(e_{u(g')}))$, nên song ánh là tự nhiên. Đơn vị $G \to \mathbb{Z}[G]^{\times}$ là $g \mapsto e_g$. Đối đơn vị $\mathbb{Z}[R^{\times}] \to R$ gửi $\sum a_u e_u$ đến $\sum a_u u$.
:::

::: solution exr:adj-pi0
1. Cho $x \in X$, và cho $U$ là một lân cận mở liên thông đường của $x$. Mỗi điểm của $U$ được nối với $x$ bởi một đường đi, nên $U$ nằm trong thành phần liên thông đường của $x$. Do đó các thành phần liên thông đường là mở. Một ánh xạ liên tục $f$ đến một không gian rời rạc là hằng trên mỗi thành phần liên thông đường, vì ảnh của một đường đi là liên thông, và một tập con liên thông của một không gian rời rạc là một điểm. Ngược lại, nếu $f$ là hằng trên mỗi thành phần liên thông đường, thì $f^{-1}(V)$ là một hợp của các thành phần liên thông đường, nên là tập mở.
2. Theo phần 1, các ánh xạ liên tục $X \to D(S)$ là các ánh xạ $\pi_0(X) \to S$, hợp thành với ánh xạ $q \colon X \to \pi_0(X)$ gửi mỗi điểm đến thành phần liên thông đường của nó. Một ánh xạ liên tục $u \colon X' \to X$ gửi các thành phần liên thông đường vào các thành phần liên thông đường, nên $\pi_0$ là một hàm tử. Cả hai vế của @eq:adj-natural hợp thành với $q$ và với các ánh xạ giữa các tập theo cùng thứ tự, nên song ánh là tự nhiên.
3. Một đường đi trong $\mathbb{Q}$ là một tập con liên thông, và các tập con liên thông của $\mathbb{Q}$ là các điểm. Vậy mỗi thành phần liên thông đường là một điểm, và $\pi_0(\mathbb{Q}) = \mathbb{Q}$. Ánh xạ bằng $1$ tại $0$ và bằng $0$ ở mọi nơi khác là hằng trên mỗi thành phần liên thông đường, nhưng nó không liên tục, vì $\{0\}$ không mở trong $\mathbb{Q}$.
:::

::: solution exr:adj-fractions
Mọi đồng cấu giữa các trường đều là đơn ánh, nên $\mathsf{Field}$ là một phạm trù con đầy của $\mathsf{Dom}_1$. Cho $R$ là một miền nguyên và $K$ là một trường. Theo @thm:idom-universal, mỗi đơn ánh $\varphi \colon R \to K$ bằng $\Phi \circ \iota$ với đúng một đồng cấu trường $\Phi \colon \operatorname{Frac} R \to K$, trong đó $\iota(a) = a/1$. Vậy $(\operatorname{Frac} R, \iota)$ là một mũi tên phổ dụng từ $R$ đến phép bao hàm, và @thm:adj-universal-arrows cho liên hợp trái $\operatorname{Frac}$ với đơn vị $\iota$. Vậy $\mathsf{Field}$ là phản xạ trong $\mathsf{Dom}_1$. Phép bao hàm $\mathbb{Z} \to \mathbb{Z}[i]$ đi đến phép bao hàm $\mathbb{Q} \to \mathbb{Q}(i)$, $a/b \mapsto a/b$.
:::

::: solution exr:adj-ring-forgetful
Một liên hợp trái gửi một vật đầu đến một vật đầu. Vành đầu là $\mathbb{Z}$, có tập nền vô hạn, và nhóm abel đầu là $\{0\}$, có tập nền một điểm. Tập đầu là tập rỗng, nên không hàm tử quên nào trong hai hàm tử đó là liên hợp trái. Phép bao hàm $\mathsf{Ab} \to \mathsf{Grp}$ có liên hợp trái $(-)^{\mathrm{ab}}$ theo @prop:adj-abelianization, nên nó bảo toàn giới hạn theo @thm:adj-preserves-limits. Kiểm tra trực tiếp: một tích của các nhóm abel là nhóm abel, và nó là tích trong $\mathsf{Grp}$. Bộ cân bằng của hai đồng cấu là nhóm con $\{x : f(x) = g(x)\}$ trong cả hai phạm trù.
:::

::: solution exr:adj-mono
Cho $m \colon Y \to Y'$ là một đơn cấu, và cho $a, b \colon X \to G(Y)$ với $G(m) \circ a = G(m) \circ b$. Theo @eq:adj-natural-inverse với $u = 1$, $\varphi^{-1}(G(m) \circ a) = m \circ \varphi^{-1}(a)$, và tương tự cho $b$. Vậy $m \circ \varphi^{-1}(a) = m \circ \varphi^{-1}(b)$, do đó $\varphi^{-1}(a) = \varphi^{-1}(b)$ và $a = b$. Hàm tử quên $\mathsf{Grp} \to \mathsf{Set}$ là một liên hợp phải, nên nó gửi mỗi đơn cấu của $\mathsf{Grp}$ đến một đơn cấu của $\mathsf{Set}$, tức là một ánh xạ đơn ánh. Abel hóa là một liên hợp trái, và nó gửi phép bao hàm đơn ánh $A_3 \to S_3$ đến ánh xạ không $\mathbb{Z}/3 \to \mathbb{Z}/2$, không phải là một đơn cấu.
:::

::: solution exr:adj-two-origins
Trong đường thẳng có hai gốc, dãy các điểm $1/n$ hội tụ về cả hai gốc $0_1$ và $0_2$. Giới hạn trong một không gian Hausdorff là duy nhất, nên mỗi ánh xạ liên tục đến một không gian Hausdorff gửi $0_1$ và $0_2$ đến cùng một điểm. Thương đồng nhất $0_1$ với $0_2$ là $\mathbb{R}$, một không gian Hausdorff. Vậy phản xạ là $\mathbb{R}$, cùng với ánh xạ gửi cả hai gốc đến $0$. Trong tôpô đối hữu hạn trên $\mathbb{R}$, hai tập mở khác rỗng luôn giao nhau. Nếu một ánh xạ liên tục $f$ vào một không gian Hausdorff nhận hai giá trị, thì các tập mở rời nhau quanh hai giá trị đó sẽ kéo lùi thành các tập mở khác rỗng rời nhau. Vậy $f$ là hằng, và phản xạ là một điểm.
:::

::: solution exr:adj-representable
Nếu $F \dashv G$, thì $\mathcal{C}(X, G(-)) \cong \mathcal{D}(F(X), -)$ theo phép liên hợp, nên hàm tử được biểu diễn bởi $F(X)$. Ngược lại, cho $\mathcal{C}(X, G(-))$ được biểu diễn bởi $A$, với một đẳng cấu tự nhiên $\alpha \colon \mathcal{D}(A, -) \Rightarrow \mathcal{C}(X, G(-))$. Theo @cor:yon-covariant, $\alpha$ được cho bởi phần tử $\eta = \alpha_A(1_A) \colon X \to G(A)$, với $\alpha_Y(h) = G(h) \circ \eta$. Vì $\alpha_Y$ là một song ánh, mỗi $f \colon X \to G(Y)$ bằng $G(h) \circ \eta$ với đúng một $h$. Vậy $(A, \eta)$ là một mũi tên phổ dụng, và đây chính là phát biểu rằng $\eta$ là một phần tử phổ dụng của hàm tử. Nếu mỗi $X$ có một mũi tên như vậy, @thm:adj-universal-arrows cho liên hợp trái.
:::

::: solution exr:adj-polarity
1. Cả hai điều kiện đều nói rằng $(a, b) \in R$ với mọi $a \in A$ và $b \in B$.
2. Hai ánh xạ đảo ngược quan hệ bao hàm, nên chúng tạo thành một liên thông Galois giữa $\mathcal{P}(X)$ và $\mathcal{P}(Y)^{\mathrm{op}}$. Theo @prop:adj-galois-closure, $A \mapsto A''$ là một toán tử bao đóng, các tập đóng là các tập $B'$, và hai ánh xạ là các song ánh ngược nhau giữa các tập đóng của $X$ và của $Y$, đảo ngược thứ tự. Một giao của các tập $B_i'$ là $(\bigcup B_i)'$, nên các tập đóng đóng với phép giao. Do đó chúng tạo thành một dàn đầy đủ, với phép giao là cận dưới lớn nhất và bao đóng của hợp là cận trên nhỏ nhất.
3. Với $A = \{2, 3\}$, $A' = \{6, 12\}$, các bội chung, và $A'' = \{1, 2, 3, 6\}$, các ước chung của $6$ và $12$. Với $A = \{4\}$, $A' = \{4, 12\}$ và $A'' = \{1, 2, 4\}$. Tổng quát, $B'$ là tập các ước của ước chung lớn nhất của $B$, hoặc là toàn bộ $X$ khi $B = \varnothing$. Vậy các tập đóng là sáu tập các ước của $d$, với $d$ thuộc $\{1, 2, 3, 4, 6, 12\}$.
:::

::: solution exr:adj-faithful
Theo chứng minh của @thm:adj-reflective, $G(b) = \varphi(b \circ \varepsilon_Y)$ với $b \colon Y \to Y'$. Vì $\varphi$ là một song ánh, $G(b) = G(b')$ khi và chỉ khi $b \circ \varepsilon_Y = b' \circ \varepsilon_Y$. Vậy $G$ trung thành khi và chỉ khi $b \circ \varepsilon_Y = b' \circ \varepsilon_Y$ kéo theo $b = b'$ với mọi $Y'$, tức là khi mỗi $\varepsilon_Y$ là một toàn cấu. Một cách đối ngẫu, $F$ trung thành khi và chỉ khi mỗi $\eta_X$ là một đơn cấu. Với $D \dashv U$, đối đơn vị $D(U(X)) \to X$ là ánh xạ đồng nhất trên các điểm, là toàn ánh, nên nó là một toàn cấu trong $\mathsf{Top}$. Và $U$ trung thành, đúng như phát biểu dự đoán.
:::

::: solution exr:adj-reflective-limits
1. Cho $p_i \colon L \to D(i)$ là nón giới hạn. Mỗi $D(i)$ thuộc $\mathcal{A}$, nên $p_i$ phân tích thành $q_i \circ \eta_L$ với $q_i \colon R(L) \to D(i)$. Theo tính duy nhất, các $q_i$ tạo thành một nón, nên có $s \colon R(L) \to L$ với $p_i \circ s = q_i$. Khi đó $p_i \circ s \circ \eta_L = p_i$, nên $s \circ \eta_L = 1_L$. Ngoài ra $\eta_L \circ s \circ \eta_L = \eta_L$, và cả $\eta_L \circ s$ lẫn $1_{R(L)}$ đều phân tích $\eta_L$ qua $\eta_L$, nên chúng bằng nhau theo tính duy nhất. Do đó $\eta_L$ là một đẳng cấu, và $R(L)$ cùng với nón $q_i$ là một giới hạn của $D$ trong $\mathcal{A}$, vì $\mathcal{A}$ là đầy.
2. Cho $s_i \colon D(i) \to S$ là đối nón đối giới hạn. Các ánh xạ $\eta_S \circ s_i \colon D(i) \to R(S)$ tạo thành một đối nón trong $\mathcal{A}$, vì $\mathcal{A}$ là đầy. Với một vật $A$ của $\mathcal{A}$, các đối nón từ $D$ đến $A$ là các đối nón từ $I \circ D$ đến $I(A)$. Chúng tương ứng với các cấu xạ $S \to I(A)$, và theo tính chất phổ dụng của $\eta_S$, với các cấu xạ $R(S) \to A$. Vậy mỗi đối nón đến $A$ phân tích qua các ánh xạ $\eta_S \circ s_i$ theo đúng một cách, và $R(S)$ là một đối giới hạn của $D$.
3. $\mathsf{Top}$ là đầy đủ và đối đầy đủ (@thm:lim-top), và $\mathsf{CHaus}$ là phản xạ theo @prop:adj-stone-cech, nên phần 1 và phần 2 cho thấy $\mathsf{CHaus}$ là đầy đủ và đối đầy đủ. Đối tích của hai không gian Hausdorff compact là hợp rời của chúng, là một không gian Hausdorff compact, nên phản xạ không làm thay đổi nó. Đối tích của đếm được các điểm là $\beta \mathbb{N}$, phản xạ của không gian rời rạc $\mathbb{N}$.
:::

::: solution exr:adj-kan
1. Một đồng cấu $A \otimes B \to C$ là một ánh xạ song tuyến tính $A \times B \to C$, và một ánh xạ song tuyến tính $\beta$ là một đồng cấu $a \mapsto \beta(a, -)$ từ $A$ đến $\operatorname{Hom}(B, C)$. Việc hợp thành với $u \colon A' \to A$ và $k \colon C \to C'$ tác động theo cùng một cách lên cả hai vế, nên song ánh là tự nhiên.
2. Theo @thm:adj-preserves-limits, liên hợp trái $- \otimes B$ bảo toàn đối giới hạn, chẳng hạn tổng trực tiếp và đối hạt nhân, vốn là các bộ đối cân bằng. Liên hợp phải $\operatorname{Hom}(B, -)$ bảo toàn giới hạn, chẳng hạn tích và hạt nhân.
3. $\mathbb{Z}/m$ là đối hạt nhân của $m \colon \mathbb{Z} \to \mathbb{Z}$. Tensor với $\mathbb{Z}/n$ và dùng $\mathbb{Z} \otimes \mathbb{Z}/n \cong \mathbb{Z}/n$, ta được $\mathbb{Z}/m \otimes \mathbb{Z}/n$ là đối hạt nhân của phép nhân với $m$ trên $\mathbb{Z}/n$. Ảnh của nó là nhóm con sinh bởi $\gcd(m, n)$, nên đối hạt nhân là $\mathbb{Z}/\gcd(m, n)$.
:::

::: solution exr:adj-lawvere
1. $\exists_p(A) \subseteq B$ nói rằng $(x, y) \in A$ kéo theo $y \in B$, tức là $A \subseteq p^{-1}(B)$. Và $p^{-1}(B) \subseteq A$ nói rằng $y \in B$ kéo theo $(x, y) \in A$ với mọi $x$, tức là $B \subseteq \forall_p(A)$. Đây là $f_\ast$ và $\forall_f$ của @sec:adj-gallery với $f = p$.
2. Một liên hợp trái bảo toàn cận trên nhỏ nhất và một liên hợp phải bảo toàn cận dưới lớn nhất (@thm:adj-preserves-limits). Với $A = \{0\} \times Y$ và $B = \{1\} \times Y$, $\forall_p(A) = \forall_p(B) = \varnothing$ nhưng $\forall_p(A \cup B) = Y$.
3. Cả hai vế đều là tập các $y' \in Y'$ sao cho $(x, g(y')) \in A$ với một $x \in X$ nào đó.
:::

::: solution exr:adj-galois-compute
1. Các thớ của $f$ là $\{0, 1\}$, $\{2\}$ và $\{3\}$. Vậy $f_\ast(\{0, 3\}) = \{0, 2\}$, mặt nạ $5$, và $\forall_f(\{0, 1, 2\}) = \{0, 1\}$, mặt nạ $3$, vì thớ $\{3\}$ của $2$ không nằm trong $\{0, 1, 2\}$. Chương trình tìm được cùng các giá trị đó.
2. Các tập con đóng của $\{0, 1, 2, 3\}$ là $8$ hợp của các thớ. Vì $f$ là toàn ánh, cả $8$ tập con của $\{0, 1, 2\}$ đều đóng. Cả hai danh sách đều có độ dài $8$.
3. Ánh xạ hằng đến phần tử lớn nhất bảo toàn mọi cận dưới lớn nhất, nên nó có liên hợp dưới: $x \le G(y)$ đúng với mọi $y$, và $y$ nhỏ nhất là $\varnothing$. Vậy `LeftAdjoint` trả về ánh xạ hằng $\varnothing$.
:::

::: solution exr:adj-lean-triangle
Mệnh đề thứ nhất là trường `right_triangle_components`, và mệnh đề thứ hai suy ra từ `homEquiv_unit`, bổ đề viết lại chuyển vị thành `adj.unit.app _ ≫ G.map _`:

```lean
import Mathlib.CategoryTheory.Adjunction.Basic
open CategoryTheory

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (Y : D) :
    adj.unit.app (G.obj Y) ≫ G.map (adj.counit.app Y) = 𝟙 (G.obj Y) :=
  adj.right_triangle_components Y

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (Y : D) :
    adj.homEquiv (G.obj Y) Y (adj.counit.app Y) = 𝟙 (G.obj Y) := by
  rw [Adjunction.homEquiv_unit, adj.right_triangle_components]
```

Chứng minh thứ hai là phép tính $\varphi(\varepsilon_Y) = G(\varepsilon_Y) \circ \eta_{G(Y)} = 1_{G(Y)}$ của @thm:adj-unit-counit.
:::
