---
title: "Lời giải"
source: content/F8-model-theory/05-algebraically-closed-fields/solutions.md
source_hash: "5f74fb18"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:acfm-opening
1. Ở đây $a = 0$, $b = -1$, $c = 1$ và $d = 0$. Vậy $b - d = -1$, $a - c = -1$ và $bc - ad = -1$, và $R = 1 - (-1)(-1) = 0$. Vì $a \neq c$, chứng minh cho ta $r_0 = (d - b)/(a - c) = -1$. Đúng là $f(-1) = g(-1) = 0$.
2. Lấy $f = g = x^2 - 2$. Khi đó $R = 0$, và $f$ không có nghiệm trong $\mathbb{Q}$. Đây là trường hợp thứ hai của phần 2.
3. Ngôn ngữ có các ký hiệu $+$, $-$, $\cdot$, $0$ và $1$. Hạng thức $-((1 + 1) \cdot t)$ biểu diễn $-2 t$. Vậy mỗi đa thức có hệ số nguyên đều được biểu diễn bằng một hạng thức.
:::

::: answer chk:acfm-elimination
1. Phần tử $b$ là một nghiệm của một đa thức $g \in A[x]$ khác đa thức không, nên $b$ đại số trên $A$. Bổ đề cho ta một trường $C$ chứa mỗi phần tử của $M$ đại số trên $A$.
2. Công thức $a \neq 0$. Nếu $a \neq 0$, thì $x^2 - a$ có một nghiệm, và nghiệm ấy khác $0$. Nếu $a = 0$, thì $x = 0$ là nghiệm duy nhất.
3. “Có” với $\overline{\mathbb{Q}}$: trường này đóng đại số, nên $\overline{\mathbb{Q}} \preccurlyeq \mathbb{C}$ theo phần 2 của @cor:acfm-complete. “Không” với $\mathbb{Q}$: câu $\exists x \, (x^2 + 1 = 0)$ đúng trong $\mathbb{C}$ và sai trong $\mathbb{Q}$.
:::

::: answer chk:acfm-constructible
1. Ở đây $P = \{x^2 - y\}$, $q = x$, $d = 2$ và $c = 1$. Bước 4 cho ta $\operatorname{prem}(x^2, x^2 - y) = y$, nên $F$ là $y \neq 0$. Đầu ra là $(1 = 0 \wedge \dots) \vee (1 \neq 0 \wedge y \neq 0)$, và công thức này tương đương với $y \neq 0$.
2. Lấy $p = x^2$ và $q = x$. Nghiệm duy nhất của $p$ là một nghiệm của $q$, nhưng $p$ không chia hết $q$. Đa thức $p$ chia hết $q^2$. Nếu $c \neq 0$ và mỗi nghiệm của $p$ là một nghiệm của $q$, thì mỗi nhân tử $(x - r)^k$ của $p$ có $k \leq d$, nên $p$ chia hết $q^d$.
3. Nếu $x \neq 0$, đa thức bậc hai có một nghiệm. Nếu $x = 0$, thì $y z + 1 = 0$ có nghiệm khi và chỉ khi $y \neq 0$. Vậy tập này là $\mathbb{C}^2 \setminus \{(0, 0)\}$. Tập này mở, và không đóng.
:::

::: answer chk:acfm-nullstellensatz
1. Cả hai được dùng ở cùng một bước: $K \preccurlyeq L$ theo @cor:acfm-complete. Hệ quả ấy cần hai trường đóng đại số. Trường $L$ đóng đại số vì $L$ là một bao đóng đại số của $L_0$.
2. Ta có $f \notin I$, và $f^2 = x^2 + 2 x y + y^2$. Iđêan $I$ chứa các đa thức có mọi đơn thức đều chia hết cho $x^2$ hoặc cho $y^2$, và chỉ chứa các đa thức ấy. Vậy $f^2 \in I$ khi và chỉ khi $2 = 0$ trong $K$. Mỗi đơn thức của $f^3$ chia hết cho $x^2$ hoặc $y^2$, nên $f^3 \in I$. Câu trả lời là $m = 2$ ở đặc số $2$ và $m = 3$ trong các trường hợp còn lại.
3. Cho $\mathfrak{m}$ là một iđêan tối đại. Đây là một iđêan thực sự, nên có một không điểm $(a, b)$ theo phần 1. Khi đó $\mathfrak{m}$ nằm trong iđêan gồm các đa thức bằng $0$ tại $(a, b)$. Iđêan thứ hai này là iđêan thực sự, vì không chứa $1$, nên hai iđêan bằng nhau.
:::

::: answer chk:acfm-closures
1. Theo @thm:acfm-closure, $\operatorname{dcl}(A) = \mathbb{Q}(i)$, vì một trường đặc số $0$ là trường hoàn chỉnh. Còn $\operatorname{acl}(A)$ là tập các phần tử đại số trên $\mathbb{Q}(i)$, tức là $\overline{\mathbb{Q}}$.
2. Đa thức $x^2 - t$ là $(x - s)^2$ với $s^2 = t$, và $s$ nằm trong bao đóng hoàn chỉnh của $k$. Vậy $s \in \operatorname{dcl}(k)$. Đa thức $x^2 + x + t$ có đạo hàm $1$, nên hai nghiệm của đa thức này khác nhau. Đa thức này không có nghiệm trong $k$: với $x \in k$, bậc của $x^2 + x$ theo $t$ là số chẵn hoặc không quá $0$. Một nghiệm là tách được và có bậc $2$ trên $k$, nên nghiệm ấy không phải là phần tử thuần túy không tách được, và không nằm trong $\operatorname{dcl}(k)$. Cả hai nghiệm đều nằm trong $\operatorname{acl}(k)$.
3. Cho $\varphi(x)$ định nghĩa $\{a\}$ và $\psi(x)$ định nghĩa $\{b\}$ trên $A$. Khi đó $\exists u \, \exists v \, (\varphi(u) \wedge \psi(v) \wedge x = u + v)$ định nghĩa $\{a + b\}$ trên $A$.
:::

::: answer chk:acfm-functions
1. Ở đây $e = 0$, và các mảnh định nghĩa được trên $\mathbb{Q}$ bằng các công thức không có lượng từ, theo một biến. Vậy mỗi mảnh là hữu hạn hoặc có phần bù hữu hạn, như trong chứng minh của @cor:acfm-line. Chỉ có hữu hạn mảnh, và $\mathbb{C}$ vô hạn, nên một trong các mảnh có phần bù hữu hạn. Trên mảnh ấy $f = g / h$ với $g, h \in \mathbb{Q}[x]$.
2. Cấu trúc $\mathfrak{N}$ thỏa mãn các tiên đề của $\operatorname{ACF}$, vốn nằm trong $\Sigma$. Chứng minh dùng điều này khi áp dụng @thm:acfm-closure trong $N$.
3. Lấy $X_1 = \{y = 0\}$ với $g_1 = x$ và $h_1 = 1$, và $X_2 = \{y \neq 0\}$ với $g_2 = 1$ và $h_2 = y$. Ở đây $e = 0$.
:::

::: answer chk:acfm-imaginaries
1. Ta có $G_F = (t - u_1 - 2 u_2)(t - 3 u_1 - 4 u_2) = t^2 - 4 t u_1 - 6 t u_2 + 3 u_1^2 + 10 u_1 u_2 + 8 u_2^2$. Vậy $d_F = (-4, -6, 3, 10, 8)$.
2. Phần tử $a_1 - a_2$. Lớp này là $\{(y_1, y_2) : y_1 - y_2 = a_1 - a_2\}$, nên định nghĩa được trên $a_1 - a_2$. Hai lớp có cùng hiệu thì bằng nhau, nên không có phần tử nào khác định nghĩa lớp này theo cách ấy.
3. Trong trường hợp $n = 1$: một tập con định nghĩa được của $K$ là hữu hạn hoặc có phần bù hữu hạn theo @cor:acfm-line. Chứng minh cũng dùng việc trường đóng đại số $Q$ vô hạn và bằng $\operatorname{acl}(\emptyset)$.
:::

::: answer chk:acfm-lefschetz
1. Câu này đúng trong cả hai trường, vì mỗi trường đóng đại số đều thỏa mãn nó. Điều này phù hợp với định lý: câu ấy đúng trong mọi mô hình của $\operatorname{ACF}_p$ với mọi $p$.
2. Trong $\mathbb{R}$ đa thức $x^2 + 1$ không có không điểm nào, nhưng $1 \notin (x^2 + 1)$. Vậy hệ quả không còn đúng nếu ta thay giả thiết bằng “không có không điểm chung trong $K$”.
3. Số nhỏ nhất là $D = 0$. Nếu một $f_i$ nào đó là một hằng số $c$ khác $0$, lấy $g_i = 1/c$ và lấy đa thức còn lại trong $g_1, g_2$ bằng $0$. Nếu có một $f_i = 0$, thì đa thức còn lại trong hai đa thức đã cho không có không điểm, nên là một hằng số như vậy. Trong trường hợp còn lại, $f_1 = a x + b$ và $f_2 = c x + d$ có bậc $1$ và có các nghiệm khác nhau, nên $a d - b c \neq 0$. Khi đó hệ phương trình tuyến tính $\alpha a + \beta c = 0$, $\alpha b + \beta d = 1$ có nghiệm, và $\alpha f_1 + \beta f_2 = 1$.
:::

::: answer chk:acfm-ax-grothendieck
1. Ánh xạ $(u, v) \mapsto (u, v - u^2)$ là ánh xạ ngược hai phía: ánh xạ này đưa $(x, y + x^2)$ đến $(x, y)$, và ánh xạ đã cho đưa $(u, v - u^2)$ đến $(u, v)$.
2. Chứng minh dùng phần 3 của @thm:acfm-closure để có $\operatorname{dcl}(F) = F$. Vậy $g$ đưa $Y \cap F^n$ vào chính tập ấy.
3. Ánh xạ $x \mapsto x^3$ là một đồng cấu của nhóm $\mathbb{F}_q^{\times}$ có cấp $q - 1$, và là đơn ánh trên nhóm ấy khi và chỉ khi $3$ không chia hết $q - 1$. Vậy đây là một song ánh với $q = 8$ và $q = 9$, và không phải là song ánh với $q = 4$, $13$ và $16$.
:::

## Bài tập

::: solution exr:acfm-resultant-values
Ở đây $a = 0$, $b = -1$, $c = t$ và $d = 1$. Khi đó $b - d = -2$ và $(a - c)(bc - ad) = (-t)(-t) = t^2$, nên $R = 4 - t^2$. Theo phần 1 của @prop:acfm-common-root, một nghiệm chung cho ta $t^2 = 4$. Nếu $t^2 = 4$, phần 2 cho ta một nghiệm chung, hoặc $f = g$. Nhưng $f = g$ đòi hỏi $t = 0$ và $-1 = 1$, mà $2 \neq 0$ trong $K$. Với $t = 2$, ta có $g = (x + 1)^2$ và nghiệm chung là $-1$. Với $t = -2$, ta có $g = (x - 1)^2$ và nghiệm chung là $1$.
:::

::: solution exr:acfm-neither
Công thức $x = 0 \vee \neg \, y = 0$ định nghĩa $S$. Giả sử $S$ là tập không điểm của một tập $T$. Vì $(1, 0) \notin S$, có một $h \in T$ với $h(1, 0) \neq 0$. Nhưng $h(1, y)$ bằng $0$ với mỗi $y \neq 0$, nên $h(1, y)$ là đa thức không theo $y$ theo @prop:idom-roots, và $h(1, 0) = 0$.

Phần bù là $\{(x, 0) : x \neq 0\}$. Giả sử tập này là tập không điểm của $T$. Vì $(0, 0)$ không nằm trong tập này, có một $h \in T$ với $h(0, 0) \neq 0$. Nhưng $h(x, 0)$ bằng $0$ với mỗi $x \neq 0$, nên $h(x, 0)$ là đa thức không, và $h(0, 0) = 0$.
:::

::: solution exr:acfm-integers
Theo @cor:acfm-line, mỗi tập con định nghĩa được của $\mathbb{C}$ là hữu hạn hoặc có phần bù hữu hạn. Tập $\mathbb{Z}$ vô hạn, và phần bù của nó chứa tập vô hạn $\{1/2 + n : n \in \mathbb{Z}\}$.
:::

::: solution exr:acfm-all-but-two
1. Cho $\sigma$ là $\neg \, 1 + 1 = 0$. Trong mỗi trường đặc số $p \neq 2$ ta có $1 + 1 \neq 0$, và ở đặc số $2$ ta có $1 + 1 = 0$. Câu này đúng trong $\mathbb{C}$.
2. Giả sử $\operatorname{ACF}_0 \models \sigma$. Theo @thm:acfm-lefschetz, $\operatorname{ACF}_p \models \sigma$ với mỗi $p > N$, nên tập này có phần bù hữu hạn. Nếu không, thì $\operatorname{ACF}_0 \models \neg \sigma$, vì $\operatorname{ACF}_0$ đầy đủ. Khi đó $\operatorname{ACF}_p \models \neg \sigma$ với mỗi $p > N$. Lý thuyết $\operatorname{ACF}_p$ có mô hình $\overline{\mathbb{F}_p}$, nên $\operatorname{ACF}_p \not\models \sigma$ với $p > N$, và tập này hữu hạn.
:::

::: solution exr:acfm-two-curves
Nếu $x y = 1$, thì $x \neq 0$ và $y = 1/x$. Khi đó $x^2 + y^2 = 1$ nói rằng $x^2 + x^{-2} = 1$, tức là $x^4 - x^2 + 1 = 0$. Ngược lại, một nghiệm $x$ của $x^4 - x^2 + 1$ khác $0$, và $y = 1/x$ là một nghiệm của hệ. Vậy công thức tương đương với $x^4 - x^2 + 1 = 0$. Lập luận này đúng trong mỗi trường. Trong $\mathbb{R}$ không có $x$ nào thỏa mãn công thức, vì $x^4 - x^2 + 1 = (x^2 - 1/2)^2 + 3/4 > 0$.
:::

::: solution exr:acfm-real-squares
Công thức $\exists y \, (y \cdot y = x)$ định nghĩa tập $[0, \infty)$ các bình phương, và phần bù $(-\infty, 0)$ vô hạn. Một công thức nguyên tử theo $x$ có tham số trong $\mathbb{R}$ tương đương với $f(x) = 0$ với $f \in \mathbb{R}[x]$. Công thức ấy định nghĩa một tập hữu hạn nếu $f \neq 0$, và định nghĩa $\mathbb{R}$ nếu $f = 0$. Vậy một công thức không có lượng từ định nghĩa một tập hữu hạn hoặc có phần bù hữu hạn. Nếu lý thuyết này có tính chất khử lượng từ, thì $\exists y \, (y \cdot y = x)$ tương đương với một công thức không có lượng từ, và đó là điều không thể.
:::

::: solution exr:acfm-one-variable
Vành $K[x]$ là một miền iđêan chính, nên $(g_1, \dots, g_m) = (g)$ với $g$ là một ước chung lớn nhất của các $g_i$. Mỗi không điểm chung của các $g_i$ là một không điểm của $g = \sum_i h_i g_i$, và mỗi không điểm của $g$ là một không điểm của mỗi $g_i$, vì $g$ chia hết $g_i$. Nếu $g = 0$, thì $f$ bằng $0$ trên trường vô hạn $K$, nên $f = 0$. Nếu $g$ là một hằng số khác $0$, thì $(g) = K[x]$. Trong cả hai trường hợp, $e = 1$ dùng được. Trong trường hợp còn lại, $g = c \, (x - a_1)^{e_1} \cdots (x - a_s)^{e_s}$ với các $a_j$ khác nhau, vì $K$ đóng đại số. Vì $f(a_j) = 0$, mỗi $x - a_j$ chia hết $f$. Đặt $e = \max_j e_j$. Khi đó $(x - a_1)^e \cdots (x - a_s)^e$ chia hết $f^e$, nên $g$ chia hết $f^e$. Với $f = (x - a_1) \cdots (x - a_s)$, lũy thừa $f^{e'}$ nằm trong $(g)$ chỉ khi $e' \geq e_j$ với mọi $j$. Vậy $e$ nhỏ nhất dùng được cho mọi $f$ là số bội lớn nhất $\max_j e_j$ của một nghiệm của $g$.
:::

::: solution exr:acfm-prime-points
Vành $R = k[x] / P$ là một miền nguyên, vì $P$ là iđêan nguyên tố. Gọi $F$ là trường các thương của vành này và $L$ là một bao đóng đại số của $F$ (@thm:aclo-existence). Ánh xạ $k \to R$ là đơn ánh, vì hạt nhân của nó là một iđêan của $k$ không chứa $1$. Vậy $k \subseteq R \subseteq F \subseteq L$. Đặt $a = (x_1 + P, \dots, x_n + P)$. Phép tính giá trị tại $a$ là đồng cấu vành $k[x] \to R$ đưa $x_i$ đến $x_i + P$, nên $f(a) = f + P$. Vậy $f(a) = 0$ khi và chỉ khi $f \in P$.
:::

::: solution exr:acfm-no-root-function
Giả sử $s$ định nghĩa được trên một tập hữu hạn, và gọi $k$ là trường mà tập ấy sinh ra. Theo @thm:acfm-functions với $e = 0$, có hữu hạn mảnh định nghĩa được bằng các công thức không có lượng từ phủ $\mathbb{C}$. Mỗi mảnh là hữu hạn hoặc có phần bù hữu hạn, nên một mảnh $X$ có phần bù hữu hạn. Trên mảnh ấy $s = g / h$ với $h \neq 0$. Khi đó $g(a)^2 = a \, h(a)^2$ với mỗi $a \in X$, nên hai đa thức $g^2$ và $x h^2$ bằng nhau, theo @prop:idom-roots. Ở đây $h$ không phải là đa thức không, nên $g$ cũng không phải là đa thức không. Bậc $2 \deg g$ là số chẵn, còn bậc $1 + 2 \deg h$ là số lẻ. Đây là một mâu thuẫn.
:::

::: solution exr:acfm-automorphisms
Như trong lời giải trước, có một tập $U$ có phần bù hữu hạn và có $g, h \in \mathbb{C}[x]$ sao cho $h \neq 0$ trên $U$ và $\sigma = g / h$ trên $U$. Ta giản ước một ước chung lớn nhất của $g$ và $h$, nên $g$ và $h$ không có nghiệm chung.

*Đa thức $h$ là một hằng số.* Với mọi $a$ trừ hữu hạn phần tử, cả $a$ và $a + 1$ đều nằm trong $U$, và $\sigma(a + 1) = \sigma(a) + 1$. Vậy
$$ g(x + 1) \, h(x) = (g(x) + h(x)) \, h(x + 1) $$
tại vô hạn điểm, và do đó đây là một đẳng thức giữa các đa thức. Cho $b$ là một nghiệm của $h$. Tại $x = b$ vế trái bằng $0$, nên $g(b) h(b + 1) = 0$. Vì $g(b) \neq 0$, phần tử $b + 1$ là một nghiệm của $h$. Khi đó $b, b + 1, b + 2, \dots$ là vô hạn nghiệm, và đó là điều không thể.

*Ta có $\sigma(a) = a$ trên $U$.* Theo bước trên, $\sigma = r$ trên $U$ với một đa thức $r$, và $r(x + 1) = r(x) + 1$ như trước. Khi đó $q = r - x$ có $q(n) = q(0)$ với mọi số nguyên $n \geq 0$, nên $q$ là một hằng số $d$. Với mọi $a$ trừ hữu hạn phần tử, cả $a$ và $a^2$ đều nằm trong $U$. Khi đó $\sigma(a^2) = \sigma(a)^2$ cho ta $a^2 + d = a^2 + 2 a d + d^2$. Coi như một đồng nhất thức đa thức theo $a$, đẳng thức này cho ta $2 d = 0$, nên $d = 0$.

*Mọi $a$.* Với mỗi $a$ có một số nguyên $n$ sao cho $a + n \in U$. Khi đó $\sigma(a) = \sigma(a + n) - n = a$.
:::

::: solution exr:acfm-lines
Với $v = (a, b)$, đặt $\ell_v = b x - a y$. Tập không điểm của $\ell_v$ trong $K^2$ là đường thẳng $K v$. Với một bộ $w = (v_1, \dots, v_n)$ cho $n$ đường thẳng khác nhau, đặt $H_w = \ell_{v_1} \cdots \ell_{v_n}$. Các hệ số của $H_w$ ở $x^n, x^{n - 1} y, \dots, y^n$ lập thành một bộ khác không trong $K^{n + 1}$. Gọi $d_w$ là bộ này chia cho thành phần khác $0$ đầu tiên của nó. Với lớp còn lại, lấy mã là $0 \in K^{n + 1}$.

Nếu $v'$ là $c v$ với $c \neq 0$, thì $\ell_{v'} = c \, \ell_v$. Vậy các bộ cho cùng một tập đường thẳng thì cho các tích tỉ lệ với nhau, và cho cùng một $d_w$. Ngược lại, tập không điểm của $H_w$ là hợp của các đường thẳng của $w$. Nếu $d_w = d_{w'}$, thì hai tích có cùng tập không điểm. Một đường thẳng qua $0$ nằm trong hợp của hữu hạn đường thẳng như vậy là một trong các đường thẳng ấy, vì hai đường thẳng khác nhau chỉ gặp nhau tại $0$. Vậy $w$ và $w'$ cho cùng một tập đường thẳng.

Gọi $\psi(w, z)$ là phát biểu rằng một trong hai điều sau đúng. Hoặc $w$ cho $n$ đường thẳng khác nhau, thành phần khác $0$ đầu tiên của $z$ là $1$, và các hệ số của $H_w$ là $c z$ với một $c \neq 0$ nào đó. Hoặc $w$ không cho $n$ đường thẳng khác nhau và $z = 0$. Đây là một công thức, và $\psi(K, d_w)$ là lớp của $w$. Nếu $\psi(K, z)$ là lớp của $w$, thì $z = d_w$: khi có $n$ đường thẳng khác nhau, $z$ là một bội của $d_w$ có thành phần khác $0$ đầu tiên là $1$, và với lớp còn lại thì $z = 0$. Theo @lem:mstr-codes, $d_w$ là một mã.
:::

::: solution exr:acfm-rational-cube
Nếu $x < y$, thì $y^3 - x^3 = (y - x)(x^2 + x y + y^2)$, và $x^2 + x y + y^2 = (x + y/2)^2 + 3 y^2 / 4 > 0$ trừ khi $x = y = 0$. Vậy ánh xạ này là đơn ánh. Giả sử $(p/q)^3 = 2$ với $p$ và $q$ nguyên tố cùng nhau. Khi đó $p^3 = 2 q^3$, nên $p$ chẵn, $8$ chia hết $2 q^3$, và $q$ chẵn. Vậy $2$ không có nghịch ảnh.

Chứng minh chỉ ra rằng $\operatorname{ACF}_0 \models \tau$, rồi dùng giả thiết $K$ là một mô hình của $\operatorname{ACF}_0$. Trường $\mathbb{Q}$ không phải là một mô hình như vậy, và $\tau$ sai trong $\mathbb{Q}$.
:::

::: solution exr:acfm-real-line
Một ánh xạ hằng không là đơn ánh, nên $f$ không phải là hằng số. Giả sử $\deg f$ chẵn, và giả sử hệ số cao nhất dương. Khi đó có $M > 0$ sao cho $f(M) > f(0)$ và $f(-M) > f(0)$. Đặt $v = \min(f(M), f(-M))$. Theo định lý giá trị trung gian, $f$ nhận giá trị $v$ trên $[-M, 0)$ và trên $(0, M]$, mâu thuẫn với tính đơn ánh. Trường hợp hệ số cao nhất âm được xử lý như vậy với $-f$. Vậy $\deg f$ lẻ. Khi đó $f(x)$ tiến tới $+\infty$ ở một đầu và tiến tới $-\infty$ ở đầu kia. Với mỗi $c$ có $x_1, x_2$ sao cho $f(x_1) < c < f(x_2)$, và theo định lý giá trị trung gian, có một $x$ sao cho $f(x) = c$. Với $\mathbb{Q}$, khẳng định này sai, theo @exr:acfm-rational-cube.
:::

::: solution exr:acfm-five
Hàm `IsBijection` của gói `acf` tính bảng các giá trị của một đa thức trên $\mathbb{F}_p$.

```go file=examples/F8/acf/acfm_example_test.go region=five
for p := int64(2); p < 50; p++ {
    if big.NewInt(p).ProbablyPrime(0) && acf.IsBijection([]int64{0, 1, 0, 0, 0, 1}, p) {
        fmt.Println(p)
    }
}
```

Chương trình in ra $3$ và $5$. Trên $\overline{\mathbb{F}_p}$ ta có $x^5 + x = x (x^4 + 1)$. Đa thức $x^4 + 1$ có một nghiệm $r$ trong trường đóng đại số này, và $r \neq 0$. Khi đó $r^5 + r = 0 = 0^5 + 0$, nên ánh xạ này không là đơn ánh.
:::

::: solution exr:acfm-onto-only
Mỗi $c$ có một căn bậc hai trong một trường đóng đại số, và $1 \neq -1$ khi đặc số khác $2$. Vậy $x \mapsto x^2$ là toàn ánh và không là đơn ánh, trong $\mathbb{C}$ và trong $\overline{\mathbb{F}_p}$ với $p$ lẻ. Câu “toàn ánh kéo theo đơn ánh” đã sai ngay trong $\overline{\mathbb{F}_p}$, nên chứng minh phải thất bại ở đó.

Chứng minh thất bại ở trường hữu hạn $F$. Từ “$g$ là toàn ánh lên $Y$” ta không kết luận được rằng $g$ đưa $Y \cap F^n$ lên toàn bộ $Y \cap F^n$, vì một nghịch ảnh của một điểm của $F^n$ không nhất thiết nằm trong $F^n$. Ví dụ, $-1 \in \mathbb{F}_3$ có các nghịch ảnh $\pm i \in \mathbb{F}_9 \setminus \mathbb{F}_3$.
:::

::: solution exr:acfm-degree-one
1. Nếu mọi $f_i$ đều bằng $0$, thì mỗi điểm là một không điểm chung. Nếu không, gọi $u$ là một ước chung lớn nhất của các $f_i$ trong $K[x]$. Một nghiệm của $u$ trong $\overline{K}$ là một không điểm chung, nên $u$ là một hằng số, và $1 = \sum_i h_i f_i$ với các $h_i$ nào đó. Giả sử $f_1$ có bậc lớn nhất trong các $f_i$, và gọi bậc ấy là $d_1$. Nếu $d_1 = 0$, lấy $g_1 = 1/f_1$. Bây giờ cho $d_1 \geq 1$. Với $i \geq 2$, ta chia: $h_i = q_i f_1 + g_i$ với $\deg g_i < d_1$. Khi đó $1 = g_1 f_1 + \sum_{i \geq 2} g_i f_i$ với $g_1 = h_1 + \sum_{i \geq 2} q_i f_i$. Vế phải của $g_1 f_1 = 1 - \sum_{i \geq 2} g_i f_i$ có bậc không quá $2 d_1 - 1$, nên $\deg g_1 \leq d_1 - 1 \leq d - 1$.
2. Cho $d \geq 2$, và giả sử $g_1 x^d + g_2 (x - 1) = 1$ với $\deg g_2 \leq d - 2$. Khi đó $x^d$ chia hết $g_2 (x - 1) - 1$, một đa thức có bậc không quá $d - 1$. Vậy $g_2 (x - 1) = 1$, và đó là điều không thể. Với $d = 1$, cận $0$ là cận nhỏ nhất có thể.
:::

::: solution exr:acfm-fixed-point
Cho $g_1, \dots, g_N$ là các phần tử của $G$, và cho $\delta$ là một cận trên của bậc của các ánh xạ $u \mapsto g_i u$. Một ánh xạ đa thức bậc không quá $\delta$ được cho bởi hữu hạn hệ số. Gọi $\sigma$ là câu sau: với mọi hệ số của $N$ ánh xạ như vậy $\phi_1, \dots, \phi_N$, nếu $\phi_i \circ \phi_j = \phi_k$ tại mỗi điểm với mọi $i, j, k$ thỏa mãn $g_i g_j = g_k$, và $\phi_i$ là ánh xạ đồng nhất khi $g_i = 1$, thì có một điểm được mọi $\phi_i$ giữ cố định. Ta chỉ ra rằng $\operatorname{ACF}_\ell \models \sigma$ với mỗi $\ell \neq p$, trong đó $\ell$ là số nguyên tố hoặc $0$.

Cho $\ell \neq p$ là số nguyên tố, và lấy các hệ số trong $\overline{\mathbb{F}_\ell}$ thỏa mãn giả thiết. Theo @prop:aclo-fpbar, chúng nằm trong một trường hữu hạn $\mathbb{F}_{q_0}$. Đặt $q = q_0^{p - 1}$. Khi đó $\mathbb{F}_{q_0} \subseteq \mathbb{F}_q$, và $q \equiv 1 \pmod p$ theo định lý Fermat nhỏ, vì $p$ không chia hết $q_0$. Các ánh xạ này đưa $\mathbb{F}_q^n$ vào chính nó, nên $G$ tác động lên tập hữu hạn này. Một quỹ đạo có $|G| / |G_u|$ điểm, tức là một lũy thừa của $p$. Vậy số các điểm bất động là $\equiv q^n \equiv 1 \pmod p$, và có một điểm bất động. Vậy $\overline{\mathbb{F}_\ell} \models \sigma$, và $\operatorname{ACF}_\ell \models \sigma$ theo @cor:acfm-complete. Vì điều này đúng với vô hạn số nguyên tố, $\operatorname{ACF}_0 \models \sigma$ theo @thm:acfm-lefschetz.
:::

::: solution exr:acfm-inverse-p
1. Ta theo chứng minh của @thm:acfm-inverse. Ánh xạ ngược $g$ tồn tại theo @thm:acfm-ax-grothendieck. Với mỗi $j$, @thm:acfm-functions cho ta $e_j$ và các mảnh sao cho $g_j^{p^{e_j}} = P_i / Q_i$. Các bước như trước cho ta $x_j^{p^{e_j}} Q(f(x)) = P(f(x))$ như hai đa thức, và ta có thể giả sử $P$ và $Q$ không có nhân tử nguyên tố chung. Nếu $Q(y) = 0$, thì $P(y) = 0$, và định lý không điểm chỉ ra rằng $Q$ là một hằng số. Vậy $g_j^{p^{e_j}}$ là đa thức $P / Q$. Đặt $e = \max_j e_j$. Khi đó $g_j^{p^e} = (P/Q)^{p^{e - e_j}}$ là một đa thức với mỗi $j$.
2. Nếu $y^p + x = y'^p + x$, thì $(y - y')^p = 0$, nên $f$ là đơn ánh. Ánh xạ ngược của $f$ là $g(u, v) = (u, (v - u)^{1/p})$, và $g_2^p = v - u$, nên $e = 1$. Trường hợp $e = 0$ là không thể. Nếu $g_2$ là một đa thức $P(u, v)$, thì $P(0, v)^p = v$ với mọi $v$, và do đó đây là một đẳng thức giữa các đa thức. Bậc của vế trái là một bội của $p$.
:::

::: solution exr:acfm-lean
Nếu $f - c$ có bậc $0$, thì đa thức này là một hằng số, và $f(0) = f(1)$. Điều này mâu thuẫn với tính đơn ánh, vì $0 \neq 1$. Vậy $f - c$ có một nghiệm $x$, và $f(x) = c$.

```lean
import Mathlib.FieldTheory.IsAlgClosed.Basic

theorem surjective_of_injective_eval {K : Type*} [Field K] [IsAlgClosed K]
    (f : Polynomial K) (hf : Function.Injective fun x => f.eval x) :
    Function.Surjective fun x => f.eval x := by
  intro c
  have hdeg : (f - Polynomial.C c).degree ≠ 0 := by
    intro h0
    have h := Polynomial.eq_C_of_degree_eq_zero h0
    have h01 : f.eval 0 = f.eval 1 := by
      have e0 := congrArg (Polynomial.eval (0 : K)) h
      have e1 := congrArg (Polynomial.eval (1 : K)) h
      simp only [Polynomial.eval_sub, Polynomial.eval_C] at e0 e1
      linear_combination e0 - e1
    exact zero_ne_one (hf h01)
  obtain ⟨x, hx⟩ := IsAlgClosed.exists_root (f - Polynomial.C c) hdeg
  refine ⟨x, ?_⟩
  simpa [Polynomial.IsRoot, sub_eq_zero] using hx
```

Bước `h` viết $f - c$ thành đa thức hằng cho bởi hệ số bậc $0$ của đa thức này. Hai dòng `e0` và `e1` tính giá trị của đẳng thức này tại $0$ và tại $1$, và `linear_combination` trừ hai kết quả cho nhau. Hai dòng cuối lấy nghiệm ấy và biến $f(x) - c = 0$ thành $f(x) = c$. Lean chấp nhận chứng minh này với phiên bản Mathlib của ta.
:::
