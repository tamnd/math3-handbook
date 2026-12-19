---
title: Lời giải
source: content/F6-category-theory/05-limits/solutions.md
source_hash: "a84e65c8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lim-products
1. Phần tử nhỏ nhất $0$ là vật đầu, vì $0 \le x$ với mọi $x$, và do đó có đúng một cấu xạ $0 \to x$. Một vật cuối sẽ là một phần tử lớn nhất, nên không có vật cuối.
2. $\langle f, g \rangle(t) = (t^2, t + 1)$. Chẳng hạn, nó gửi $2$ đến $(4, 3)$.
3. Tích là ước chung lớn nhất, $1$, và đối tích là bội chung nhỏ nhất, $12$.
:::

::: answer chk:lim-equalizers
1. Bộ cân bằng là $\{x : x^2 = x\} = \{0, 1\}$, cùng với phép bao hàm của nó vào $\mathbb{R}$.
2. Hiệu là $n \mapsto -3n$, với ảnh $3\mathbb{Z}$. Vậy bộ đối cân bằng là $\mathbb{Z} \to \mathbb{Z}/3$.
3. Quan hệ dán $x$ với $x + 3$, cho các lớp $\{0, 3\}$, $\{1, 4\}$ và $\{2, 5\}$. Vậy có $3$ lớp.
:::

::: answer chk:lim-pullbacks
1. Đó là tập các cặp $(m, n) \in \mathbb{Z}^2$ với $m \equiv n \pmod 3$, cùng với hai phép chiếu.
2. Các thớ của $f$ trên $0, 1, 2$ có $2, 2, 2$ phần tử, và các thớ của $g$ có $2, 1, 1$ phần tử. Vậy $|X \times_Z Y| = 2 \cdot 2 + 2 \cdot 1 + 2 \cdot 1 = 8$.
3. Đối tích thớ là $\{1, 2, 3\}$, cùng với hai phép bao hàm.
:::

::: answer chk:lim-general
1. Một nón với đỉnh $T$ là một cặp $t_X \colon T \to X$ và $t_Y \colon T \to Y$ với $f \circ t_X = t_Y$, nên nó được xác định bởi $t_X$. Bộ ba $(X, 1_X, f)$ là một nón. Một nón $(T, t_X, t_Y)$ phân tích qua nó bằng $m$ khi và chỉ khi $1_X \circ m = t_X$, nên $m = t_X$ là cách phân tích duy nhất, và đẳng thức thứ hai $f \circ m = t_Y$ đúng.
2. Một họ tương thích là một cặp $(x_1, x_2)$ với $x_1 \in \mathbb{Z}/3$, $x_2 \in \mathbb{Z}/9$ và $x_1 = x_2 \bmod 3$. Nó được xác định bởi $x_2$, nên giới hạn có $9$ phần tử, và phép chiếu của nó lên $\mathbb{Z}/9$ là một song ánh. Họ của $5$ là $(5 \bmod 3^n)_n = (2, 5, 5, 5, \dots)$.
3. Một nón với đỉnh $T$ là một ánh xạ $t \colon T \to X$ với $g \cdot t(\tau) = t(\tau)$ với mọi $g$ và $\tau$. Vậy $t$ nhận giá trị trong tập $X^G$ các điểm bất động, và nón phân tích qua phép bao hàm $X^G \to X$ theo đúng một cách. Theo @prop:lim-set, đối giới hạn là thương của $X$ theo quan hệ sinh bởi $x \sim g \cdot x$, mà bản thân nó đã là một quan hệ tương đương. Các lớp của nó là các quỹ đạo.
:::

::: answer chk:lim-construction
1. Tích thứ nhất là $X \times Y$, một nhân tử cho mỗi vật. Tích thứ hai có một nhân tử cho mỗi cấu xạ: $1_X$, $1_Y$, $f$ và $g$, nên nó là $X \times Y \times Y \times Y$. Khi đó $s(x, y) = (x, y, y, y)$ và $t(x, y) = (x, y, f(x), g(x))$. Chúng bằng nhau khi $y = f(x) = g(x)$. Vậy bộ cân bằng là tập các cặp $(x, f(x))$ với $f(x) = g(x)$, một bản sao của bộ cân bằng của $f$ và $g$.
2. Cận dưới lớn nhất là phần trong của $(0, 1) \cap (2, 3) = \varnothing$, tức là tập rỗng. Cận trên nhỏ nhất là hợp $(0, 1) \cup (2, 3)$, là một tập mở.
3. Một đồng cấu $\mathbb{Q} \to K$ là đơn ánh, nên $K$ chứa một bản sao của $\mathbb{Q}$, và $n \cdot 1 \ne 0$ với $n \ne 0$. Vậy $K$ có đặc số $0$. Ngược lại, nếu $K$ có đặc số $0$, mỗi $n \cdot 1$ với $n \ne 0$ khả nghịch, và $m/n \mapsto (m \cdot 1)(n \cdot 1)^{-1}$ là một đồng cấu xác định tốt.
:::

::: answer chk:lim-preservation
1. Không. Các phép nhúng là $n \mapsto (n, 0)$ và $n \mapsto (0, n)$. Ánh xạ từ hợp rời $\mathbb{Z} \sqcup \mathbb{Z}$ đến $\mathbb{Z} \oplus \mathbb{Z}$ bỏ sót $(1, 1)$, và nó gửi cả hai số không đến $(0, 0)$. Một đối tích của các tập sẽ làm cho ánh xạ này là một song ánh.
2. Mọi ánh xạ từ một không gian một điểm đều liên tục, nên $h \mapsto h(\ast)$ là một song ánh từ $\operatorname{Hom}(\{\ast\}, X)$ đến tập $X$. Với một ánh xạ liên tục $f \colon X \to Y$, ánh xạ $f \circ h$ đi đến $f(h(\ast))$, nên các song ánh tạo thành một đẳng cấu tự nhiên.
3. Tích là $X \times Y$, với $2$ phần tử và $G$ tác động trên tọa độ thứ nhất. Nó có $1$ quỹ đạo. Đối tích là hợp rời, với $3$ phần tử và $2$ quỹ đạo.
:::

::: answer chk:lim-filtered
1. Tập sắp thứ tự bộ phận thứ nhất là lọc: nó có phần tử lớn nhất $c$, một vật cuối. Tập thứ hai thì không, vì $a$ và $b$ không có cận trên.
2. Các cặp $(n, x)$ và $(n + 1, 2x)$ có quan hệ qua cấu xạ $n \to n + 1$ và cấu xạ đồng nhất của $n + 1$. Ánh xạ $[(n, x)] \mapsto x / 2^n$ xác định tốt, vì $2x / 2^{n+1} = x / 2^n$. Các ánh xạ của xích là đơn ánh, nên theo @prop:lim-filtered-set, $(n, x)$ và $(m, y)$ với $n \le m$ có cùng lớp khi và chỉ khi $2^{m - n} x = y$, tức là khi $x / 2^n = y / 2^m$. Vậy ánh xạ là đơn ánh. Nó là toàn ánh, vì $a / 2^n$ là ảnh của $(n, a)$.
3. Lớp của $3 \in \mathbb{Z}/8$ là $3/8$ trong $\mathbb{Z}[1/2] / \mathbb{Z}$. Cấp của nó là $8$.
:::

## Bài tập

::: solution exr:lim-grp-terminal
Mọi nhóm có đúng một đồng cấu đến nhóm tầm thường, và nhóm tầm thường có đúng một đồng cấu $e \mapsto e$ đến mọi nhóm. Vậy nó vừa là vật cuối vừa là vật đầu.

Trong $\mathsf{Ring}$, vành $\mathbb{Z}$ là vật đầu: một đồng cấu phải gửi $1$ đến $1$, nên nó là $n \mapsto n \cdot 1$. Vành không $\{0\}$, với $1 = 0$, là vật cuối. Chúng không đẳng cấu, vì $\mathbb{Z}$ có nhiều hơn một phần tử.
:::

::: solution exr:lim-poset-product
Các phép chiếu là đơn điệu. Cho $f \colon T \to P$ và $g \colon T \to Q$ đơn điệu. Ánh xạ $t \mapsto (f(t), g(t))$ đơn điệu, vì $t \le t'$ cho $f(t) \le f(t')$ và $g(t) \le g(t')$. Nó là ánh xạ duy nhất có hai phép chiếu là $f$ và $g$, như trong $\mathsf{Set}$. Tích của hai thứ tự toàn phần, mỗi thứ tự có hai phần tử, không là thứ tự toàn phần: $(0, 1)$ và $(1, 0)$ không so sánh được.
:::

::: solution exr:lim-z-equalizer
Bộ cân bằng là $\{n : 4n = 10n\} = \{n : 6n = 0\} = \{0\}$. Bộ đối cân bằng trong $\mathsf{Ab}$ là $\mathbb{Z} / \operatorname{im}(f - g) = \mathbb{Z} / 6\mathbb{Z}$, cùng với ánh xạ thương.

Mỗi đồng cấu $\mathbb{Z} \to \mathbb{Z}$ là $n \mapsto a n$, với $a$ là ảnh của $1$. Với $n \mapsto a n$ và $n \mapsto b n$, bộ cân bằng là $\{n : (a - b) n = 0\}$. Nó là $\mathbb{Z}$ khi $a = b$, và là $\{0\}$ trong trường hợp còn lại.
:::

::: solution exr:lim-sets-two-three
Một đối tích là $X \sqcup Y = (X \times \{1\}) \cup (Y \times \{2\})$, với $5$ phần tử. Một tích là $X \times Y$, với $6$ cặp. Có $4^5 = 1024$ ánh xạ $X \sqcup Y \to Z$, và $4^2 \cdot 4^3 = 1024$ cặp ánh xạ. Hai số bằng nhau, vì tính chất phổ dụng của đối tích cho một song ánh $\operatorname{Hom}(X \sqcup Y, Z) \to \operatorname{Hom}(X, Z) \times \operatorname{Hom}(Y, Z)$, $h \mapsto (h \circ \iota_1, h \circ \iota_2)$.
:::

::: solution exr:lim-mono-kernel-pair
Hình vuông giao hoán, vì $f \circ 1_X = f \circ 1_X$. Nó là một tích thớ khi, với mọi $a, b \colon T \to X$ với $f \circ a = f \circ b$, có đúng một $m \colon T \to X$ với $1_X \circ m = a$ và $1_X \circ m = b$. Một $m$ như vậy tồn tại khi và chỉ khi $a = b$, và khi đó nó là $m = a$. Vậy hình vuông là một tích thớ khi và chỉ khi $f \circ a = f \circ b$ kéo theo $a = b$, tức là khi $f$ là một đơn cấu.

Trong $\mathsf{Set}$, tích thớ của $f$ dọc theo chính nó là $\{(x, x') : f(x) = f(x')\}$. Nó chứa đường chéo, và khi $f$ không đơn ánh nó còn chứa các cặp với $x \ne x'$.
:::

::: solution exr:lim-cring-coproduct
Phác thảo. Phép nhân của $A \otimes_{\mathbb{Z}} B$ xác định tốt nhờ tính chất phổ dụng của tích tensor, áp dụng hai lần, và nó làm cho $A \otimes_{\mathbb{Z}} B$ thành một vành giao hoán với đơn vị $1 \otimes 1$. Hai ánh xạ là các đồng cấu vành. Cho $\varphi \colon A \to R$ và $\psi \colon B \to R$ là các đồng cấu vành vào một vành giao hoán. Ánh xạ $(a, b) \mapsto \varphi(a) \psi(b)$ cộng tính theo từng biến, nên nó cho một ánh xạ cộng tính $h$ với $h(a \otimes b) = \varphi(a) \psi(b)$. Nó tôn trọng tích của các phần tử $a \otimes b$ vì $R$ giao hoán, và do đó tôn trọng tích của mọi phần tử, theo tính cộng tính. Nó thỏa mãn $h(a \otimes 1) = \varphi(a)$ và $h(1 \otimes b) = \psi(b)$. Nó duy nhất, vì các phần tử $a \otimes b = (a \otimes 1)(1 \otimes b)$ sinh ra $A \otimes_{\mathbb{Z}} B$ như một nhóm.

Đối tích của $\mathbb{Z}[x]$ và $\mathbb{Z}[y]$ là $\mathbb{Z}[x, y]$: một đồng cấu $\mathbb{Z}[x, y] \to R$ là một cặp phần tử của $R$, và do đó là một cặp đồng cấu từ $\mathbb{Z}[x]$ và $\mathbb{Z}[y]$. Đối tích của $\mathbb{Z}/2$ và $\mathbb{Z}/3$ là vành không. Một vành nhận các đồng cấu từ cả hai có $2 = 0$ và $3 = 0$, nên $1 = 3 - 2 = 0$, và nó là vành không.
:::

::: solution exr:lim-divisibility-lattice
Một cận dưới lớn nhất trong thứ tự này là một ước chung lớn nhất. Cho $S \subseteq \mathbb{N}$ khác rỗng. Nhóm con của $\mathbb{Z}$ sinh bởi $S$ là $d \mathbb{Z}$ với một $d \ge 0$ duy nhất. Khi đó $d$ chia hết mọi phần tử của $S$, và $d$ là một tổng các bội của các phần tử của $S$. Vậy mọi ước chung của $S$ chia hết $d$, và $d$ là cận dưới lớn nhất. Tập rỗng có cận dưới lớn nhất là $0$, phần tử lớn nhất, vì mọi $n$ chia hết $0$. Theo @prop:lim-complete-lattice, tập sắp thứ tự bộ phận này là một dàn đầy đủ.

Tích của mọi số nguyên tố là ước chung lớn nhất của chúng, $1$. Đối tích của chúng là cận trên nhỏ nhất của chúng. Số duy nhất mà mọi số nguyên tố chia hết là $0$, nên đối tích là $0$. Tích của họ rỗng là vật cuối $0$, và đối tích của nó là vật đầu $1$.
:::

::: solution exr:lim-grp-coproduct
Theo @ex:lim-coproducts, $\mathbb{Z} \ast \mathbb{Z}$ là nhóm tự do trên $a = \iota_1(1)$ và $b = \iota_2(1)$. Ánh xạ gửi hai số không của $\mathbb{Z} \sqcup \mathbb{Z}$ đến phần tử đơn vị $e$, nên nó không đơn ánh. Ảnh của nó là tập các lũy thừa của $a$ và của $b$. Từ rút gọn $a b$ không thuộc loại nào trong hai loại đó, nên ánh xạ không toàn ánh. Một đối tích trong $\mathsf{Set}$ sẽ làm cho ánh xạ này là một song ánh, nên $(U(\mathbb{Z} \ast \mathbb{Z}), U(\iota_1), U(\iota_2))$ không phải là một đối tích.
:::

::: solution exr:lim-wedge-pushout
Hợp rời $X \sqcup Y$ cùng với các phép bao hàm $\iota_X$, $\iota_Y$ là một đối tích trong $\mathsf{Top}$, theo @thm:lim-top. Cho $q \colon X \sqcup Y \to X \vee Y$ là ánh xạ thương dán $x_0$ với $y_0$, và cho $j_X = q \circ \iota_X$ và $j_Y = q \circ \iota_Y$. Chúng bằng nhau trên điểm, vì $q(x_0) = q(y_0)$. Cho $a \colon X \to T$ và $b \colon Y \to T$ liên tục với $a(x_0) = b(y_0)$. Ánh xạ $[a, b] \colon X \sqcup Y \to T$ liên tục, và nó hằng trên các lớp của $q$. Theo G1, @thm:spq-quotient-universal, nó phân tích thành $m \circ q$ với đúng một $m$ liên tục. Khi đó $m \circ j_X = a$ và $m \circ j_Y = b$. Một $m'$ khác như vậy thỏa mãn $m' \circ q = [a, b]$, nên $m' = m$, vì $q$ là toàn ánh.
:::

::: solution exr:lim-colimits-construction
Cho $\sigma, \tau \colon \coprod_{u \colon i \to j} D(i) \to \coprod_i D(i)$ được cho trên hạng tử của $u$ bởi $\sigma \circ \iota_u = \iota_i$ và $\tau \circ \iota_u = \iota_j \circ D(u)$. Cho $c \colon \coprod_i D(i) \to S$ là một bộ đối cân bằng của $\sigma$ và $\tau$, và cho $s_i = c \circ \iota_i$. Với $u \colon i \to j$,
$$ s_j \circ D(u) = c \circ \tau \circ \iota_u = c \circ \sigma \circ \iota_u = s_i , $$
nên $(S, s)$ là một đối nón. Cho $(T, t)$ là một đối nón, và cho $h \colon \coprod_i D(i) \to T$ là cấu xạ với $h \circ \iota_i = t_i$. Khi đó $h \circ \sigma \circ \iota_u = t_i = t_j \circ D(u) = h \circ \tau \circ \iota_u$ với mỗi $u$, nên $h \circ \sigma = h \circ \tau$. Có đúng một $m \colon S \to T$ với $m \circ c = h$, và khi đó $m \circ s_i = t_i$. Nếu cũng có $m' \circ s_i = t_i$ với mọi $i$, thì $m' \circ c = h$ theo tính chất của đối tích, và $m' = m$ vì $c$ là một toàn cấu.

Trong $\mathsf{Set}$, đối tích là tập các cặp $(i, x)$, và bộ đối cân bằng dán $\sigma(u, x) = (i, x)$ với $\tau(u, x) = (j, D(u)(x))$. Đây là quan hệ của @prop:lim-set.
:::

::: solution exr:lim-hom-colimits
Biểu đồ $i \mapsto \operatorname{Hom}(D(i), X)$ có hình dạng $J^{\mathrm{op}}$: một cấu xạ $u \colon i \to j$ cho ánh xạ $h \mapsto h \circ D(u)$ từ $\operatorname{Hom}(D(j), X)$ đến $\operatorname{Hom}(D(i), X)$. Theo @prop:lim-set, giới hạn của nó là tập các họ $(h_i)$ với $h_j \circ D(u) = h_i$ với mỗi $u$. Một họ như vậy là một đối nón trên $D$ với đỉnh $X$. Theo tính chất của đối giới hạn, nó bằng $(h \circ s_i)_i$ với đúng một $h \colon S \to X$. Vậy ánh xạ là một song ánh. Như trong chứng minh của @thm:lim-hom-preserves, song ánh này là một đẳng cấu của các nón, nên $\operatorname{Hom}(S, X)$ cùng với các ánh xạ $h \mapsto h \circ s_i$ là một giới hạn. Một đối giới hạn trong $\mathcal{C}$ là một giới hạn trong $\mathcal{C}^{\mathrm{op}}$, nên $\operatorname{Hom}(-, X)$ gửi đối giới hạn thành giới hạn.

Với một bộ đối cân bằng $q \colon B \to Q$ của $f, g \colon A \to B$ trong $\mathsf{Grp}$, các đồng cấu $Q \to X$ tương ứng, qua $h \mapsto h \circ q$, với các đồng cấu $k \colon B \to X$ thỏa $k \circ f = k \circ g$.
:::

::: solution exr:lim-pushout-pasting
*Phát biểu.* Trong biểu đồ của @prop:lim-pasting, với cả hai hình vuông giao hoán, giả sử hình vuông bên trái là một đối tích thớ. Khi đó hình vuông bên phải là một đối tích thớ khi và chỉ khi hình chữ nhật bên ngoài là một đối tích thớ.

*Chứng minh.* Trong $\mathcal{C}^{\mathrm{op}}$ các mũi tên đổi chiều, và biểu đồ trở thành hai hình vuông cạnh nhau với $F$ ở góc của nguồn. Hình vuông bên trái của $\mathcal{C}$ trở thành hình vuông bên phải của $\mathcal{C}^{\mathrm{op}}$, và các đối tích thớ trong $\mathcal{C}$ là các tích thớ trong $\mathcal{C}^{\mathrm{op}}$. Vậy phát biểu là @prop:lim-pasting trong $\mathcal{C}^{\mathrm{op}}$, và nó đúng theo @thm:cat-duality.

*Dán.* Cho $P = B \sqcup_A C$ là đối tích thớ của $A \to B$ và $A \to C$, và $Q = P \sqcup_C E$ là đối tích thớ của $C \to P$ và $C \to E$. Hai hình vuông tạo thành một biểu đồ như trên, với hình vuông bên trái là một đối tích thớ. Hình vuông bên phải là một đối tích thớ, nên hình chữ nhật bên ngoài cũng vậy. Vậy $Q$ là một đối tích thớ của $A \to B$ và hợp thành $A \to C \to E$, tức là $Q \cong B \sqcup_A E$.
:::

::: solution exr:lim-filtered-groups
1. Cho $(k, u, v)$ và $(k', u', v')$ là hai cách chọn. Theo @lem:lim-finite-cocone, biểu đồ hữu hạn gồm $i$, $j$, $k$, $k'$ và bốn cấu xạ có một đối nón, với $a \colon k \to m$ và $a' \colon k' \to m$, $a \circ u = a' \circ u'$ và $a \circ v = a' \circ v'$. Khi đó $D(a)$ gửi $D(u)(x) D(v)(y)$ đến $D(a u)(x) D(a v)(y)$, và $D(a')$ gửi $D(u')(x) D(v')(y)$ đến cùng phần tử đó. Vậy hai lớp bằng nhau. Một đại diện khác $(i', x')$ của $[i, x]$ có $D(w)(x) = D(w')(x')$ với $w \colon i \to l$ và $w' \colon i' \to l$ nào đó, và tích có thể được tính tại một vật đứng sau $l$ và $j$ với các hợp thành qua $w$ và $w'$. Vậy luật hợp thành xác định tốt. Ba phần tử bất kỳ có các đại diện trong cùng một $D(k)$, theo điều kiện 2, và ở đó luật hợp thành là luật của nhóm $D(k)$. Vậy nó kết hợp, với phần tử đơn vị $[i, e]$ và nghịch đảo $[i, x^{-1}]$.
2. Mỗi $s_i$ là một đồng cấu: lấy $k = i$ và $u = v = 1_i$. Cho $t_i \colon D(i) \to H$ là một đối nón gồm các đồng cấu, và $h([i, x]) = t_i(x)$ là ánh xạ giữa các tập. Khi đó
$$ h([i, x] \cdot [j, y]) = t_k(D(u)(x)) \, t_k(D(v)(y)) = t_i(x) \, t_j(y) , $$
nên $h$ là một đồng cấu. Nó duy nhất, vì nó duy nhất như một ánh xạ giữa các tập. Về việc tạo giới hạn, một cấu trúc nhóm trên một đối giới hạn khác của các tập được chuyển từ $S$ sang như trong chứng minh của @prop:lim-grp-creates. Một đối nón $(T, t)$ gồm các nhóm mà là một đối giới hạn của các tập thì đẳng cấu như một tập với $S$ qua $m$ với $m \circ s_i = t_i$, và phép tính ở trên chỉ ra rằng $m$ là một đồng cấu. Vậy $(T, t)$ là một đối giới hạn trong $\mathsf{Grp}$, và hàm tử phản ánh các đối giới hạn lọc.
3. Hai phần tử của hợp của một xích các nhóm abel nằm trong cùng một nhóm của xích, nơi chúng giao hoán. Xích $\mathbb{Z}/2 \subseteq \mathbb{Z}/4 \subseteq \mathbb{Z}/8 \subseteq \cdots$ các nhóm hữu hạn, với các ánh xạ $x \mapsto 2x$, có đối giới hạn là nhóm Prüfer vô hạn.
:::

::: solution exr:lim-fields-square
Một đồng cấu $\mathbb{F}_4 \to \mathbb{F}_4$ cố định $\mathbb{F}_2$ và gửi một nghiệm $\omega$ của $x^2 + x + 1$ đến một nghiệm, $\omega$ hoặc $\omega^2$. Vậy có $2$ đồng cấu, ánh xạ đồng nhất và $x \mapsto x^2$.

Cho $(P, p_1, p_2)$ là một tích của $\mathbb{F}_4$ với chính nó. Khi đó $p_1 \colon P \to \mathbb{F}_4$ là đơn ánh, nên $P$ đẳng cấu với một trường con của $\mathbb{F}_4$: với $\mathbb{F}_2$ hoặc với $\mathbb{F}_4$. Theo tính chất của tích, các đồng cấu $\mathbb{F}_4 \to P$ tương ứng với các cặp đồng cấu $\mathbb{F}_4 \to \mathbb{F}_4$, và có $4$ cặp như vậy. Nhưng không có đồng cấu nào $\mathbb{F}_4 \to \mathbb{F}_2$, và chỉ có $2$ đồng cấu $\mathbb{F}_4 \to \mathbb{F}_4$. Đây là một mâu thuẫn.

Chứng minh của @prop:lim-fields so sánh các đặc số. Ở đây cả hai nhân tử đều có đặc số $2$, nên một trường có đặc số $2$ có thể có cấu xạ đến cả hai, và ta phải đếm các cấu xạ thay vào đó.
:::

::: solution exr:lim-kan
1. Với $f \colon T \to T'$, cho $\Delta f$ có thành phần $f$ tại mỗi $i$. Các hình vuông tự nhiên của nó có dạng $1_{T'} \circ f = f \circ 1_T$. Các luật hàm tử đúng theo từng thành phần. Một phép biến đổi tự nhiên $\Delta T \Rightarrow D$ là một họ $t_i \colon T \to D(i)$ với $D(u) \circ t_i = t_j \circ 1_T$, tức là một nón, như trong @sec:lim-general.
2. Với $\alpha \colon D \Rightarrow D'$, các cấu xạ $\alpha_i \circ p_i$ tạo thành một nón trên $D'$, vì $D'(u) \circ \alpha_i \circ p_i = \alpha_j \circ D(u) \circ p_i = \alpha_j \circ p_j$. Cho $\lim \alpha$ là cách phân tích duy nhất của nó qua $\lim D'$. Các luật hàm tử suy ra từ tính duy nhất của các cách phân tích. Song ánh gửi $h \colon T \to \lim D$ đến nón $(p_i \circ h)_i$. Với $g \colon T' \to T$, nó gửi $h \circ g$ đến $(p_i \circ h \circ g)_i$, và với $\alpha$, nó gửi $\lim \alpha \circ h$ đến $(\alpha_i \circ p_i \circ h)_i$. Đây là các tác động của $g$ và $\alpha$ lên các nón, nên song ánh là tự nhiên.
3. Với phạm trù rời rạc có hai vật, hàm tử gửi một cặp tập $(A, B)$ đến $A \times B$, và một cặp ánh xạ $(f, g)$ đến $f \times g$. Với cặp song song, nó gửi $f, g \colon X \to Y$ đến bộ cân bằng $\{x : f(x) = g(x)\}$, và một cấu xạ $(\alpha_0, \alpha_1)$ đến thu hẹp của $\alpha_0$ trên các bộ cân bằng.
:::

::: solution exr:lim-compactly-generated
Phác thảo.

1. Cho $(S, s)$ là một đối giới hạn trong $\mathsf{Top}$ của các không gian sinh compact $D(i)$, và cho $A \subseteq S$ có $u^{-1}(A)$ đóng với mỗi $u \colon K \to S$. Với $v \colon K \to D(i)$, tập $v^{-1}(s_i^{-1}(A)) = (s_i \circ v)^{-1}(A)$ đóng. Vì $D(i)$ sinh compact, $s_i^{-1}(A)$ đóng, và $A$ đóng trong tôpô cuối. Vậy $S$ sinh compact, và nó là một đối giới hạn trong phạm trù con đầy $\mathsf{CG}$.
2. Các tập đóng của $kX$ đóng với hợp hữu hạn và với mọi giao, vì các nghịch ảnh cũng vậy, nên $kX$ là một không gian. Một tập đóng của $X$ đóng trong $kX$, nên ánh xạ đồng nhất $kX \to X$ liên tục. Một ánh xạ $u \colon K \to X$ liên tục vào $kX$ theo định nghĩa. Vậy các ánh xạ từ các không gian Hausdorff compact đến $X$ và đến $kX$ là như nhau, và $kX$ sinh compact. Với một $T$ sinh compact và một ánh xạ liên tục $f \colon T \to X$, cho $A$ đóng trong $kX$. Với mỗi $u \colon K \to T$, ánh xạ $f \circ u$ đi từ $K$ đến $X$, nên $u^{-1}(f^{-1}(A))$ đóng, và $f^{-1}(A)$ đóng trong $T$.
3. Cho $(L, p)$ là một giới hạn trong $\mathsf{Top}$. Các ánh xạ $p_i$ từ $kL$ liên tục, nên chúng tạo thành một nón trong $\mathsf{CG}$. Một nón từ một $T$ sinh compact phân tích qua $L$ bằng một $m$ liên tục duy nhất, và ánh xạ này liên tục vào $kL$ theo phần 2. Nó duy nhất, vì nó duy nhất trong $\mathsf{Top}$.
:::

::: solution exr:lim-coeq-compute
1. Quan hệ dán $0 \sim 1$, $1 \sim 2$, $2 \sim 0$, $3 \sim 5$ và $4 \sim 6$. Các lớp là $\{0, 1, 2\}$, $\{3, 5\}$, $\{4, 6\}$ và $\{7\}$, nên có $4$ lớp. `Coequalizer` trả về các số hiệu lớp $(0, 0, 0, 1, 2, 1, 2, 3)$.
2. Viết $b$ cho điểm của $B$ và $c_0, c_1, c_2$ cho các điểm của $C$. Phần tử $0$ của $A$ dán $b$ với $c_0$, và $1$ dán $b$ với $c_2$. Vậy các lớp là $\{b, c_0, c_2\}$ và $\{c_1\}$, và `Pushout` tìm được $2$ lớp.
3. Mỗi cặp làm giảm số lớp nhiều nhất một, nên $5$ cặp để lại ít nhất $8 - 5 = 3$ lớp. Để có đúng $3$ lớp, mỗi cặp phải nối hai lớp khác nhau. Bảng $g = (1, 2, 5, 6, 7)$ thỏa mãn: nó cho các lớp $\{0, 1, 2, 5\}$, $\{3, 6\}$ và $\{4, 7\}$.
:::

::: solution exr:lim-lean-terminal
Các cấu xạ là các cấu xạ đến các vật cuối, và cả hai hợp thành đều là cấu xạ vào một vật cuối, nên `hom_ext` chứng minh rằng chúng bằng các cấu xạ đồng nhất:

```lean
import Mathlib.CategoryTheory.Limits.Shapes.IsTerminal
open CategoryTheory Limits

example {C : Type*} [Category C] {T T' : C} (hT : IsTerminal T) (hT' : IsTerminal T') : T ≅ T' where
  hom := hT'.from T
  inv := hT.from T'
  hom_inv_id := hT.hom_ext _ _
  inv_hom_id := hT'.hom_ext _ _

example {C : Type*} [Category C] {T T' : C} (hT : IsTerminal T) (hT' : IsTerminal T') : T ≅ T' :=
  hT.uniqueUpToIso hT'
```

Trường `hom_inv_id` đòi hỏi `hom ≫ inv = 𝟙 T`, hai cấu xạ $T \to T$ vào vật cuối $T$, đó chính là lập luận của @prop:lim-terminal-unique.
:::
