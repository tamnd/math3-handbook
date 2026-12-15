---
title: Lời giải
source: content/F2-logic/05-first-order-languages/solutions.md
source_hash: "2555eef7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fol-terms
1. Dạng Ba Lan là $\cdot S + x S S 0 + y 0$. Trọng số của nó là $-1 + 0 - 1 + 1 + 0 + 0 + 1 - 1 + 1 + 1 = 1$, như với mỗi hạng thức.
2. $+ + x y z$ là hạng thức $(x + y) + z$. $+ x + y$ có trọng số $0$ và không phải là hạng thức: dấu $+$ bên trong thiếu đối số thứ hai. $S S S 0$ là hạng thức $S(S(S(0)))$. $\cdot 0$ có trọng số $0$ và không phải là hạng thức.
3. Trọng số là $k \cdot (1 - 2) + V = 1$, trong đó $V$ là số lần xuất hiện của các biến. Vậy $V = k + 1$.
:::

::: answer chk:fol-formulas
1. Dạng chính thức là $\forall x \, (R x c \to \exists y \, \neg R f y x)$. Các công thức con của nó là chính công thức đó, $(R x c \to \exists y \, \neg R f y x)$, $R x c$, $\exists y \, \neg R f y x$, $\neg R f y x$ và $R f y x$.
2. Trong $\exists x \, (x < y)$ cả hai lần xuất hiện của $x$ là ràng buộc và $y$ là tự do. Trong $\forall y \, (y < x)$ cả hai lần xuất hiện của $y$ là ràng buộc và $x$ là tự do. Vậy $\operatorname{FV} = \{x, y\}$.
3. $\forall x \, (x = x)$, $\exists y \, \forall x \, (x = y)$ và $0 < S(0)$ là các câu. $\forall x \, (x = y)$ có biến tự do $y$.
:::

::: answer chk:fol-structures
1. $f^{\mathfrak{A}}(f^{\mathfrak{A}}(0)) = f^{\mathfrak{A}}(1) = 2$. Các cặp $(1, 2)$ và $(2, 2)$ thuộc $R^{\mathfrak{A}}$, nên $b = 1$ và $b = 2$.
2. Một cấu trúc là một quan hệ trên $\{0, 1, 2\}$, nên có $2^9 = 512$ cấu trúc. Trong đó có $3! = 6$ thứ tự toàn phần chặt, mỗi thứ tự ứng với một cách sắp ba phần tử.
3. Không: miền của một cấu trúc không rỗng, và $c$ cần một phần tử. Với một phần tử $0$, các lựa chọn là $c = 0$, $f(0) = 0$, và $R = \varnothing$ hoặc $R = \{(0, 0)\}$: hai cấu trúc.
:::

::: answer chk:fol-satisfaction
1. $\exists x \, R(x, x)$ đúng, với $x = 2$. Câu thứ hai đúng: $1$ có mũi tên từ $0$, $2$ từ $1$, và $3$ từ $0$.
2. Cả hai đều đúng. Không có hai đỉnh nào có cạnh theo cả hai chiều, và $d$ không có cạnh đi vào.
3. $\exists y \, (x < y)[s]$ đúng, với $y = 2$; mệnh đề 7 thay $s(y)$, nên giá trị $0$ không bao giờ được dùng. $(x < y)[s]$ nói $1 < 0$, điều này sai; ở đây $s(y)$ được dùng.
:::

::: answer chk:fol-models
1. Lấy miền $\{0, 1\}$ và $R$ là quan hệ bằng nhau $\{(0, 0), (1, 1)\}$. Mỗi $x$ có $y = x$, nhưng không $y$ nào có $R(0, y)$ và $R(1, y)$.
2. Nó hằng đúng logic. Nếu có một $a$ không thỏa $R$, lấy $x = a$: khi đó $R(x)$ sai và phép kéo theo đúng. Nếu không phần tử nào không thỏa $R$, thì $\forall y \, R(y)$ đúng, và mỗi $x$ đều dùng được; có ít nhất một phần tử, vì miền không rỗng.
3. $\forall x \, \forall y \, \forall z \, ((x = y \vee x = z) \vee y = z)$, câu này tương đương logic với $\neg \lambda_3$.
:::

::: answer chk:fol-substitution
1. Chữ $y$ tự do là chữ nằm trong $R(x, y)$, nên kết quả là $\forall x \, R(x, f(x)) \wedge \exists y \, R(y, x)$. Hạng thức $f(x)$ không thế được: chữ $y$ tự do nằm trong phạm vi của $\forall x$, và $x$ là một biến của $f(x)$. Kết quả nói một điều khác với điều ta muốn.
2. Không. Chữ $x$ tự do trong $R(z, x)$ nằm trong phạm vi của $\exists z$, và $z$ là một biến của $f(z)$.
3. Lấy $\varphi = R(x)$ và $t = c$. Công thức $\exists x \, R(x) \to R(c)$ sai trong cấu trúc $\{0, 1\}$ với $R = \{1\}$ và $c = 0$.
:::

::: answer chk:fol-isomorphism
1. Chỉ có ánh xạ đồng nhất. Một đẳng cấu giữ công thức “$x$ là phần tử nhỏ nhất” và giá trị của nó tại mỗi phần tử, nên nó ánh xạ $0$ tới $0$. Khi đó nó ánh xạ $\{1, 2\}$ lên chính nó và giữ thứ tự, nên nó giữ nguyên $1$ và $2$.
2. $\forall x \, \exists y \, (x < y)$ đúng trong $(\mathbb{N}, <)$ và sai trong thứ tự trên bốn phần tử. $\exists x \, \forall y \, \neg (x < y)$, “có một phần tử lớn nhất”, thì ngược lại.
3. Đổi tên chữ $x$ thứ hai thành $y$: $\exists x \, R(x) \to \exists y \, S(y)$. Kéo $\exists x$ ra trước cho $\forall x \, \exists y \, (R(x) \to S(y))$. Kéo $\exists y$ ra trước cho $\exists y \, \forall x \, (R(x) \to S(y))$.
:::

## Bài tập

::: solution exr:fol-terms-formulas
1. Một hạng thức: $S(x) + y \cdot 0$.
2. Không phải cả hai. Trọng số của nó là $0 - 1 + 1 = 0$, nên nó không phải là hạng thức, và nó không có ký hiệu quan hệ nào.
3. Một công thức: $S(0) < x + y$.
4. Không phải cả hai: $=$ cần hai hạng thức, và chỉ có $x$ theo sau nó.
5. Một công thức: $\exists x \, (x < y \to \forall y \, (x = y))$.
6. Không phải cả hai: $0$ là một ký hiệu hằng, và một lượng từ cần một biến.
7. Một công thức: $\neg (x \cdot x = S(0))$.
:::

::: solution exr:fol-free-variables
1. $\{y\}$: chữ $y$ trong $R(x, y)$ là tự do, và chữ $y$ kia bị ràng buộc bởi $\exists y$.
2. $\{x\}$: chữ $x$ trong $R(x, c)$ nằm ngoài phạm vi của $\exists x$.
3. $\varnothing$, nên nó là một câu.
4. $\{x, z\}$: $x$ tự do trong phần đầu, và $z$ tự do trong phần sau.

Công thức của phần 2 là một ví dụ: $x$ tự do trong $R(x, c)$ và ràng buộc trong $\exists x \, R(x, x)$.
:::

::: solution exr:fol-evaluate-four
1. Đúng: $f(c) = 1$, và $f(f(f(f(0)))) = f(f(f(1))) = f(f(2)) = f(3) = 1$.
2. Đúng, với $y = f(x)$: các cặp $(0, 1)$, $(1, 2)$, $(2, 3)$ và $(3, 1)$ thuộc $R^{\mathfrak{A}}$.
3. Sai: $(0, 1)$ và $(1, 2)$ thuộc $R^{\mathfrak{A}}$, còn $(0, 2)$ thì không.
4. Sai: không cặp $(b, 0)$ nào thuộc $R^{\mathfrak{A}}$.
5. Sai tại $x = d$, $y = a$, $z = b$: các cạnh $(d, a)$ và $(a, b)$ có mặt, còn $(b, d)$ thì không.
6. Sai: các cạnh là $(a, b)$, $(b, c)$, $(c, a)$ và $(d, a)$, và không cạnh nào có cạnh ngược của nó.
7. Đúng: mỗi đỉnh có một cạnh đi ra.
:::

::: solution exr:fol-evaluate-z5
1. Đúng trong cả hai, với $y = -x$.
2. Đúng trong $\mathbb{Z}_5$: $1 \cdot 1 = 2 \cdot 3 = 4 \cdot 4 = 1$. Sai trong $\mathbb{Z}_6$ tại $x = 2$, vì $2y$ chẵn theo môđun $6$.
3. Đúng trong $\mathbb{Z}_5$, vì $5$ là số nguyên tố (F1, Chương 9). Sai trong $\mathbb{Z}_6$: $2 \cdot 3 = 0$.
4. Đúng trong cả hai, với $x = 2$: $2 \cdot 2 = 4$.
5. Đúng trong $\mathbb{Z}_5$. Sai trong $\mathbb{Z}_6$ tại $x = 1$.
6. Sai trong cả hai. Các số chính phương là $0, 1, 4$ theo môđun $5$ và $0, 1, 3, 4$ theo môđun $6$, nên $x = 2$ không có căn bậc hai.
:::

::: solution exr:fol-count-structures
1. $2 \cdot 2^2 \cdot 2^4 = 128$: hai lựa chọn cho $c$, bốn hàm cho $f$, mười sáu quan hệ cho $R$.
2. Có $n$ lựa chọn cho hằng và $n^{n^2}$ hàm $A^2 \to A$, nên có $n \cdot n^{n^2}$ cấu trúc; với $n = 2$ số này là $2 \cdot 2^4 = 32$.
3. Các mô hình là các quan hệ đối xứng. Một quan hệ đối xứng được xác định bởi ba cặp $(a, a)$ và ba tập $\{a, b\}$ với $a \neq b$ của nó, nên có $2^6 = 64$ mô hình.
:::

::: solution exr:fol-write-sentences
1. $\exists x \, \exists y \, \exists z \, (((\neg (x = y) \wedge \neg (x = z)) \wedge \neg (y = z)) \wedge \forall w \, ((w = x \vee w = y) \vee w = z))$.
2. Hội của $\forall x \, \neg (x < x)$, $\forall x \, \forall y \, \forall z \, ((x < y \wedge y < z) \to x < z)$, $\forall x \, \forall y \, ((x < y \vee x = y) \vee y < x)$, $\exists x \, \forall y \, (x = y \vee x < y)$ và $\forall x \, \exists y \, (x < y)$.
3. $\forall x \, \exists y \, (y \cdot y = x)$; và $\forall x \, (\neg (x = 0) \to \exists y \, \exists z \, (((\neg (y = z) \wedge y \cdot y = x) \wedge z \cdot z = x) \wedge \forall w \, (w \cdot w = x \to (w = y \vee w = z))))$. Cả hai đều sai trong $\mathbb{Z}_5$, vì ở đó $2$ không có căn bậc hai.
4. $\exists x \, \exists y \, (E(x, y) \wedge \forall z \, (E(x, z) \to z = y))$.
5. $\forall x \, \exists y \, (f(y) = x) \wedge \forall x \, \forall y \, (f(x) = f(y) \to x = y)$.
:::

::: solution exr:fol-coincidence-terms
1. Nếu $t$ là một biến $x$, thì $x \in \operatorname{var}(t)$, nên $s_1(x) = s_2(x)$. Nếu $t$ là một ký hiệu hằng, cả hai giá trị đều là $c^{\mathfrak{A}}$. Nếu $t = f(t_1, \dots, t_n)$, thì $s_1$ và $s_2$ trùng nhau trên mỗi $\operatorname{var}(t_i) \subseteq \operatorname{var}(t)$, nên giá trị của các $t_i$ trùng nhau theo giả thiết quy nạp, và giá trị của $t$ cũng vậy, theo mệnh đề 3 của @prop:fol-term-value.
2. Trong $(\mathbb{N}, <)$ lấy $\varphi = x < y$, với $s_1(y) = s_2(y) = 3$, $s_1(x) = 0$ và $s_2(x) = 5$, và hai phép gán bằng nhau ở các chỗ khác.
3. Định nghĩa nói rằng $\sigma$ đúng khi mỗi phép gán thỏa mãn nó. Theo @thm:fol-coincidence, hoặc mọi phép gán thỏa mãn $\sigma$ hoặc không phép gán nào thỏa mãn, nên “sai” có nghĩa là “không phép gán nào thỏa mãn $\sigma$”, và $\mathfrak{A} \models \neg \sigma$ đúng chính xác khi $\sigma$ không đúng.
:::

::: solution exr:fol-countermodel
1. Miền $\{0, 1\}$, $R = \{0\}$, $S = \{1\}$.
2. Cùng cấu trúc đó.
3. Miền $\{0, 1\}$, $R = \{(0, 1), (1, 0)\}$.
4. $(\mathbb{N}, <)$: mỗi $n$ có $n + 1$, thứ tự có tính bắc cầu, và không có $n < n$.

Giờ cho $\mathfrak{A}$ hữu hạn và thỏa mãn giả thiết. Chọn $a_0 \in A$, rồi chọn $a_{k + 1}$ với $(a_k, a_{k + 1}) \in R^{\mathfrak{A}}$ cho mỗi $k$. Theo tính bắc cầu, $(a_i, a_j) \in R^{\mathfrak{A}}$ với mọi $i < j$. Vì $A$ hữu hạn, $a_i = a_j$ với một cặp $i < j$ nào đó, và khi đó $(a_i, a_i) \in R^{\mathfrak{A}}$.
:::

::: solution exr:fol-z-q-addition
1. $\forall x \, \exists y \, (y + y = x)$. Câu này đúng trong $\mathbb{Q}$ với $y = x/2$, và sai trong $\mathbb{Z}$ tại $x = 1$. Theo @thm:fol-isomorphism-invariance các cấu trúc không đẳng cấu.
2. $\forall x \, ((((x + x) + x) + x) + x = 0)$.
3. Ánh xạ $n \mapsto 2n$ là một song ánh từ $\mathbb{Z}$ tới $2\mathbb{Z}$, nó ánh xạ $0$ tới $0$, và $2(m + n) = 2m + 2n$. Vậy nó là một đẳng cấu, và @thm:fol-isomorphism-invariance cho khẳng định.
:::

::: solution exr:fol-valid-or-not
1. Hằng đúng logic: một nhân chứng $a$ cho $R(x) \wedge S(x)$ là một nhân chứng cho cả $\exists x \, R(x)$ lẫn $\exists x \, S(x)$.
2. Hằng đúng logic: một nhân chứng $a$ cho $R$ thỏa $R(a) \to S(a)$, nên thỏa $S(a)$.
3. Không hằng đúng logic. Miền $\{0, 1\}$, $R = \{0\}$, $S = \varnothing$. Khi đó $\forall x \, R(x)$ sai, nên giả thiết đúng, còn $R(0) \to S(0)$ sai.
4. Hằng đúng logic. Giả sử có một $b$ thỏa $\forall x \, (R(x, b) \leftrightarrow \neg R(x, x))$. Lấy $x = b$: khi đó $R(b, b) \leftrightarrow \neg R(b, b)$, điều mà không giá trị chân lý nào thỏa. Đây là lập luận của @thm:russell, với $R(x, y)$ thay cho “$x \in y$”.
5. Hằng đúng logic: nếu mỗi phần tử bằng $c^{\mathfrak{A}}$, thì miền là $\{c^{\mathfrak{A}}\}$, và hai phần tử bất kỳ bằng nhau.
6. Không hằng đúng logic: nó sai trong mỗi cấu trúc có một phần tử.
:::

::: solution exr:fol-count-models
Chương trình cho $1, 3, 19, 219$ thứ tự bộ phận và $1, 2, 5, 15$ quan hệ tương đương với $n = 1, 2, 3, 4$. Theo F1, Chương 6, một quan hệ tương đương trên một tập cũng chính là một phân hoạch của tập đó thành các lớp của nó (@def:partition). Vậy danh sách thứ hai đếm các phân hoạch của một tập $n$ phần tử. Với $n = 3$ chúng là: một lớp, ba cách tách riêng một phần tử, và ba lớp; $1 + 3 + 1 = 5$.

Với $n = 4$ chương trình kiểm tra $2^{16} = 65\,536$ quan hệ, mỗi quan hệ với nhiều nhất $n^3 = 64$ trường hợp cho tiên đề bắc cầu; việc này mất chưa đến một giây. Với $n = 5$ có $2^{25}$ quan hệ, nhiều gấp $512$ lần, và mỗi phép kiểm tra tốn khoảng gấp đôi. Bỏ qua sớm các quan hệ không thỏa một tiên đề, chẳng hạn tính phản xạ, sẽ thu hẹp việc tìm kiếm.
:::

::: solution exr:fol-simultaneous-substitution
1. Với các hạng thức, $x_i[\bar t / \bar x] = t_i$, một biến không nằm trong các $x_i$ và một ký hiệu hằng thì giữ nguyên, và $f(u_1, \dots, u_k)[\bar t / \bar x] = f(u_1[\bar t / \bar x], \dots, u_k[\bar t / \bar x])$. Với các công thức, thế trong các hạng thức của một công thức nguyên tử, đi qua các phép nối, và đặt $(Q y \, \psi)[\bar t / \bar x] = Q y \, \psi[\bar t' / \bar x']$, trong đó $\bar t' / \bar x'$ là danh sách đã bỏ cặp $t_i / x_i$ khi $x_i = y$.
2. $R(x, y)[y/x, x/y]$ thay $x$ bởi $y$ và $y$ bởi $x$ cùng một lúc, cho $R(y, x)$. Làm lần lượt từng biến, $R(x, y)[y/x] = R(y, y)$, rồi $R(y, y)[x/y] = R(x, x)$.
3. Gọi $\bar t$ là thế được cho $\bar x$ trong $\varphi$ khi, với mỗi $i$, không lần xuất hiện tự do nào của $x_i$ trong $\varphi$ nằm trong phạm vi của một lượng từ trên một biến của $t_i$. Chứng minh là chứng minh của @thm:fol-substitution. Với các hạng thức, $(u[\bar t / \bar x])^{\mathfrak{A}}[s] = u^{\mathfrak{A}}[s']$ bằng quy nạp theo $u$. Trong trường hợp lượng từ $Q y \, \psi$, bỏ các cặp có $x_i = y$ hoặc $x_i \notin \operatorname{FV}(Q y \, \psi)$; theo @thm:fol-coincidence việc này không đổi vế nào. Với mỗi cặp còn lại, $y \notin \operatorname{var}(t_i)$, nên $t_i$ có cùng giá trị dưới $s(y \mid a)$ và dưới $s$, và $y \neq x_i$, nên $(s(y \mid a))' = s'(y \mid a)$. Khi đó giả thiết quy nạp cho $\psi$ dưới $s(y \mid a)$ cho khẳng định với mỗi $a$.
:::

::: solution exr:fol-homomorphism-positive
1. Trước hết, $h(t^{\mathfrak{A}}[s]) = t^{\mathfrak{B}}[h \circ s]$ như trong chứng minh của @thm:fol-isomorphism-invariance. Với $R(t_1, \dots, t_n)$ dùng một chiều của mệnh đề 3. Với $t_1 = t_2$: nếu các giá trị trong $\mathfrak{A}$ bằng nhau, thì ảnh của chúng qua $h$ cũng bằng nhau. Với $\wedge$ và $\vee$ dùng giả thiết quy nạp. Với $\exists x \, \psi$: một nhân chứng $a$ trong $\mathfrak{A}$ cho nhân chứng $h(a)$ trong $\mathfrak{B}$, vì $h \circ (s(x \mid a)) = (h \circ s)(x \mid h(a))$. Với $\forall x \, \psi$: mỗi $b \in B$ là $h(a)$ với một $a$ nào đó, và $\psi$ đúng trong $\mathfrak{A}$ dưới $s(x \mid a)$, nên đúng trong $\mathfrak{B}$ dưới $(h \circ s)(x \mid b)$.
2. Cho $A = B = \{0, 1\}$, $R^{\mathfrak{A}} = \varnothing$, $R^{\mathfrak{B}} = \{(0, 0)\}$, và $h$ là ánh xạ đồng nhất. Khi đó $\forall x \, \neg R(x, x)$ đúng trong $\mathfrak{A}$ và sai trong $\mathfrak{B}$.
3. Tính toàn ánh chỉ được dùng trong trường hợp $\forall$. Tính đơn ánh không được dùng: trường hợp $=$ chỉ cần các phần tử bằng nhau có ảnh bằng nhau.
:::

::: solution exr:fol-prenex-forms
1. Đổi tên thành $(\forall x \, R(x) \wedge \exists y \, S(y)) \to \exists z \, (R(z) \wedge S(z))$. Giả thiết tương đương với $\forall x \, \exists y \, (R(x) \wedge S(y))$. Phần 3 của @lem:fol-prenex-rules chuyển các lượng từ của nó ra ngoài và đổi chúng, và phần 4 chuyển $\exists z$ ra ngoài: $\exists x \, \forall y \, \exists z \, ((R(x) \wedge S(y)) \to (R(z) \wedge S(z)))$.
2. $\neg \forall x \, \exists y \, (R(x) \to S(x, y))$, rồi $\exists x \, \forall y \, \neg (R(x) \to S(x, y))$.
3. Viết nó thành $(\exists x \, R(x) \to \exists y \, S(y)) \wedge (\exists y \, S(y) \to \exists x \, R(x))$, và đổi tên phần thứ hai thành $\exists u \, S(u) \to \exists w \, R(w)$. Các phần trở thành $\forall x \, \exists y \, (R(x) \to S(y))$ và $\forall u \, \exists w \, (S(u) \to R(w))$, và hội của chúng là $\forall x \, \exists y \, \forall u \, \exists w \, ((R(x) \to S(y)) \wedge (S(u) \to R(w)))$, với bốn lượng từ. Hai lượng từ của công thức ban đầu đã thành bốn, vì $\leftrightarrow$ dùng mỗi phần hai lần.
4. Miền $\{0, 1\}$, $R = \{0\}$, $S = \{1\}$: $\forall x \, (R(x) \vee S(x))$ đúng còn $\forall x \, R(x) \vee \forall x \, S(x)$ sai. Chứng minh của @thm:fol-prenex đổi tên các biến ràng buộc của hai phần cho khác nhau trước, và được $\forall x \, R(x) \vee \forall y \, S(y)$, tương đương với $\forall x \, \forall y \, (R(x) \vee S(y))$.
:::

::: solution exr:fol-relations-three
1. Nếu $\pi(E) = E$ và $(a, b) \in E$, thì $(\pi(a), \pi(b)) \in E$, và cứ thế dọc theo quỹ đạo của $(a, b)$. Vậy $E$ là một hợp của các quỹ đạo, và mỗi hợp của các quỹ đạo đều thỏa. Với $k$ quỹ đạo có $2^k$ quan hệ như vậy. Ánh xạ đồng nhất có $9$ quỹ đạo trên $9$ cặp: $512$ quan hệ. Một phép chuyển vị, chẳng hạn của $0$ và $1$, có các quỹ đạo $\{(0, 0), (1, 1)\}$, $\{(0, 1), (1, 0)\}$, $\{(0, 2), (1, 2)\}$, $\{(2, 0), (2, 1)\}$ và $\{(2, 2)\}$: $2^5 = 32$. Một chu trình độ dài $3$ có ba quỹ đạo cỡ $3$: $2^3 = 8$.
2. $(512 + 3 \cdot 32 + 2 \cdot 8)/6 = 624/6 = 104$.
3. Trên $\{0, 1\}$: ánh xạ đồng nhất giữ nguyên $16$ quan hệ, và phép chuyển vị giữ nguyên $2^2 = 4$ quan hệ, nên có $(16 + 4)/2 = 10$ lớp. Phân theo các khuyên, các lớp như sau. Không có khuyên: không có cạnh, có một cạnh, hoặc có cả hai cạnh giữa $0$ và $1$ (3 lớp). Có hai khuyên: cũng vậy (3 lớp). Có một khuyên: không có cạnh, có cả hai cạnh, có một cạnh đi ra từ phần tử có khuyên, hoặc có một cạnh đi vào nó (4 lớp).
:::

::: solution exr:fol-universal-substructure
1. Cho $\sigma = \forall x_1 \cdots \forall x_n \, \theta$ đúng trong $\mathfrak{B}$, và cho $s$ là một phép gán cho $\mathfrak{A}$. Khi đó $s$ là một phép gán cho $\mathfrak{B}$, nên $\mathfrak{B} \models \theta[s]$, và $\mathfrak{A} \models \theta[s]$ theo @prop:fol-substructure-qf. Vì $s$ tùy ý, $\mathfrak{A} \models \sigma$.
2. Các nhân chứng $a_1, \dots, a_n \in A$ cho $\theta$ trong $\mathfrak{A}$ là các phần tử của $B$, và $\theta$ đúng với chúng trong $\mathfrak{B}$ theo @prop:fol-substructure-qf.
3. Ba tiên đề của một thứ tự toàn phần chặt đều phổ dụng. Một tập con khác rỗng cùng với thứ tự được cắt xuống nó là một cấu trúc con, theo @def:fol-substructure, nên phần 1 áp dụng được.
4. Giả sử $\delta$ tương đương với một câu phổ dụng $\sigma$. Khi đó $(\mathbb{Q}, <) \models \sigma$, nên $(\mathbb{Z}, <) \models \sigma$ theo phần 1, nên $(\mathbb{Z}, <) \models \delta$. Điều này sai.
:::

::: solution exr:fol-tarski-sequences
1. Ánh xạ ngược gửi một dãy $(a_0, a_1, \dots)$ tới phép gán $v_i \mapsto a_i$.
2. Một dãy $\bar a$ thỏa mãn $\forall v_i \, \varphi$ khi mỗi dãy $\bar b$ với $b_j = a_j$ cho mọi $j \neq i$ đều thỏa mãn $\varphi$; và nó thỏa mãn $\exists v_i \, \varphi$ khi có một $\bar b$ như vậy thỏa mãn. Qua song ánh của phần 1, các $\bar b$ này là các phép gán $s(v_i \mid b)$, nên các mệnh đề chính là các mệnh đề 6 và 7.
3. Đây là @thm:fol-coincidence, được chuyển qua song ánh của phần 1.
4. Mệnh đề cho $\forall x \, \varphi$ cần biết, với mỗi phần tử $a$, liệu $\varphi$ có đúng khi $x$ mang nghĩa $a$ hay không. Nếu $\varphi$ có $x$ tự do, nó không phải là câu và không có giá trị chân lý riêng. Vậy một phép đệ quy phải định nghĩa một thứ gì đó cho mọi công thức, và sự thỏa mãn chính là thứ đó; chân lý khi đó là trường hợp riêng cho các câu.
:::

::: solution exr:fol-many-sorted
1. Áp dụng phép dịch ở mỗi bước của một phép đệ quy theo công thức; các công thức nguyên tử giữ nguyên.
2. Cho $A^* = \bigcup_i A_i$ và $S_i^{\mathfrak{A}^*} = A_i$. Diễn giải mỗi ký hiệu quan hệ và ký hiệu hằng như trong $\mathfrak{A}$. Với một ký hiệu hàm $f$ có các đối số thuộc các loại $i_1, \dots, i_n$ và giá trị thuộc loại $j$, cho $f^{\mathfrak{A}^*}(\bar b) = f^{\mathfrak{A}}(\bar b)$ khi $b_k \in A_{i_k}$ với mỗi $k$, và bằng một phần tử cố định của $A_j$ trong các trường hợp khác. Lựa chọn này không ảnh hưởng đến các công thức đã dịch.
3. Chứng minh, bằng quy nạp theo $\varphi$, rằng $\mathfrak{A} \models \varphi[s]$ khi và chỉ khi $\mathfrak{A}^* \models \varphi^*[s]$ với mỗi phép gán $s$ ánh xạ các biến loại $i$ vào $A_i$. Trường hợp nguyên tử đúng vì các hạng thức có cùng giá trị. Trong trường hợp lượng từ, $\forall x \, (S_i(x) \to \psi^*)$ đúng trong $\mathfrak{A}^*$ chính xác khi $\psi^*$ đúng với mỗi giá trị của $x$ trong $A_i$, và mỗi phép gán như vậy lại thuộc đúng loại.
4. Với mỗi loại $i$: $\exists x \, S_i(x)$. Với hai loại $i \neq j$: $\forall x \, \neg (S_i(x) \wedge S_j(x))$. Với hữu hạn loại: $\forall x \, (S_1(x) \vee \dots \vee S_m(x))$. Với mỗi ký hiệu hằng $c$ loại $i$: $S_i(c)$. Với mỗi $f$ như trong phần 2: $\forall x_1 \cdots \forall x_n \, ((S_{i_1}(x_1) \wedge \dots \wedge S_{i_n}(x_n)) \to S_j(f(x_1, \dots, x_n)))$. Một mô hình của các câu này, cắt xuống các tập $S_i$, là một cấu trúc nhiều loại $\mathfrak{A}$, và mô hình đó trùng với $\mathfrak{A}^*$ sai khác các giá trị của $f$ bên ngoài các loại của nó.
:::
