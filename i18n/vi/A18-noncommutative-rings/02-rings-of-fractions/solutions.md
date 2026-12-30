---
title: "Lời giải"
source: content/A18-noncommutative-rings/02-rings-of-fractions/solutions.md
source_hash: "c32b29ad"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:oreq-opening

1. $\partial^2 x = \partial (x \partial + 1) = (x \partial + 1) \partial + \partial = (x \partial + 2) \partial$.
2. $x^{-1} = (x^2 \partial)^{-1} (x \partial - 1)$, vì $(x \partial - 1) x = x^2 \partial$. Ngoài ra $\partial^{-1} = (x^2 \partial)^{-1} x^2$.
3. $a b = a \cdot b = 1 \cdot a b$, nên $a b$ là một bội chung trái khác không.
:::

::: answer chk:oreq-localization

1. Với $r \in R$ và một phần tử khả nghịch $s$, lấy $s' = 1$ và $r' = r s^{-1}$. Nếu $r s = 0$, thì $r = 0$, nên $1 \cdot r = 0$. Ánh xạ đồng nhất của $R$ thỏa ba điều kiện của @def:oreq-left-fractions: $r = 1^{-1} r$, và hạt nhân $0$ là tập các $r$ có $s r = 0$. Theo phần 3 của @thm:oreq-localization, $\varphi$ là một đẳng cấu.
2. $t r = r t$, nên $(t, r)$ là một cặp Ore ứng với $(r, t)$. Khi đó $[s, r] \cdot [t, u] = [t s, r u]$ theo @eq:oreq-product.
3. $m' = e_3 + e_5$, vì $e_j x^2 = e_{j-2}$ với $j \geq 3$.
:::

::: answer chk:oreq-modules

1. $S^{-1} M \cong \mathbb{Z}/3$. Ánh xạ $[2^n, m] \mapsto 2^{-n} m$ modulo $3$ tương thích với quan hệ, vì $2$ khả nghịch modulo $3$, và nó là toàn ánh. Nếu $2^{-n} m \equiv 0$ modulo $3$, thì $m \in \{0, 3\}$ và $2 m = 0$, nên $[2^n, m] = [2^{n+1}, 2 m] = 0$.
2. $J = Q$ có nghịch ảnh $R$. $J = 0$ có nghịch ảnh $\ker \varphi$.
3. $\varphi(2) = 2$ là một phần tử khả nghịch của $\mathbb{Z}/3$, nên $Q \varphi(I) = \mathbb{Z}/3 = Q$.
:::

::: answer chk:oreq-ore-domains

1. Với $a, b$ khác không trong một vành chia $D$, $D a \cap D b = D \neq 0$. Ánh xạ đồng nhất $D \to D$ là một vành chia các thương trái, vì $d = 1^{-1} d$. Theo tính duy nhất trong @thm:oreq-ore, nó là vành chia các thương trái duy nhất.
2. Lấy $w = x a = y b \neq 0$. Khi đó $z w = u c \neq 0$ với $z, u$ nào đó, và $z w = z x a = z y b$ thuộc $R a \cap R b \cap R c$.
3. $R a \cap R b = 0$ trong $k\langle a, b \rangle$, theo @exr:oreq-free-not-ore. Khi đó chứng minh cho một dây chuyền các iđêan trái không dừng.
:::

::: answer chk:oreq-jategaonkar

1. Hai phần tử $f, g$ của $k[x]$ thỏa $f g - g f = 0$, còn $x y - y x$ khác $0$ trong $k\langle x, y \rangle$. Vậy ánh xạ từ đại số tự do không phải là đơn ánh.
2. Bước $b c = c b$. Không có nó, $b c$ không nhất thiết thuộc $R b$, và vế trái không thuộc $R a \cap R b$.
3. Các phần tử của $R a b$ là tổ hợp của các từ tận cùng bằng $a b$, và các phần tử của $R a b^2$ là tổ hợp của các từ tận cùng bằng $a b b$. Không có từ nào tận cùng bằng cả hai.
:::

::: answer chk:oreq-weyl-division-ring

1. $x \partial^{-1} = (\partial^2)^{-1} (x \partial + 2)$, vì $\partial^2 x = (x \partial + 2) \partial$.
2. $(x^{-1} \partial - x^{-2}) x = x^{-1} (x \partial + 1) - x^{-1} = \partial$.
3. Có. $\partial^p$ thuộc tâm của $A_1(k)$ theo @prop:weya-centre. Nếu $z$ giao hoán với $s$ và $r$, thì $z s^{-1} = s^{-1} z$, nên $z$ giao hoán với $s^{-1} r$. Vậy tâm của $D_1(k)$ lớn hơn $k$.
:::

::: answer chk:oreq-free-embeds

1. $(s t)(s t) = s \sigma(s) t^2 = s^3 t^2$ và $t (s t) = \sigma(s) t^2 = s^2 t^2$.
2. $(s t) \, t \, (s t)$: trước hết $(s t) t = s t^2$, rồi $(s t^2)(s t) = s \sigma^2(s) t^3 = s^5 t^3$.
3. Vành mới là vành đa thức $K[t]$. Nó là một miền giao hoán, nên $a b \in R a \cap R b$ khác $0$. Nó là Ore trái và phải.
:::

::: answer chk:oreq-malcev

1. $a x = 12 = b y$. Từ $c x = 24 = 3 d$ ta được $d = 8$, và từ $a u = 4 = 4 v$ ta được $v = 1$. Khi đó $c u = 8 = d v$.
2. Theo @thm:oreq-ore, một miền Ore trái là một vành con của vành chia các thương trái của nó. Vậy lập luận với các phần tử của nhóm áp dụng được.
:::

## Bài tập

::: solution exr:oreq-x-d2
Bằng quy nạp, $\partial^n x = x \partial^n + n \partial^{n-1}$: thật vậy, $\partial^{n+1} x = \partial x \partial^n + n \partial^n = x \partial^{n+1} + (n + 1) \partial^n$. Vậy $\partial^3 x = (x \partial + 3) \partial^2$, và $u = \partial^3$, $v = x \partial + 3$ thỏa yêu cầu. Với $r = x$ và $s = \partial^2$ trong @eq:oreq-move, ta có $s' = \partial^3$ và $r' = x \partial + 3$, nên $x \partial^{-2} = (\partial^3)^{-1} (x \partial + 3)$.
:::

::: solution exr:oreq-central
Với $r \in R$ và $s \in S$, ta có $s r = r s$, nên $s' = s$ và $r' = r$ cho điều kiện Ore. Nếu $r s = 0$, thì $s r = r s = 0$, nên $s' = s$ thỏa yêu cầu.
:::

::: solution exr:oreq-matrices
Các ma trận $n I$ thuộc tâm và $S$ là một tập nhân, nên theo @exr:oreq-central, $S$ là một tập mẫu số trái. Cho $\iota : M_2(\mathbb{Z}) \to M_2(\mathbb{Q})$ là ánh xạ nhúng. Khi đó $\iota(n I)$ có nghịch đảo $\frac1n I$. Với $A \in M_2(\mathbb{Q})$, cho $n$ là một mẫu số chung của các phần tử của nó. Khi đó $n A \in M_2(\mathbb{Z})$ và $A = (n I)^{-1} (n A)$. Hạt nhân của $\iota$ là $0$, và $n I \cdot r = 0$ kéo theo $r = 0$. Vậy $\iota$ là một vành các thương trái, và phần 3 của @thm:oreq-localization cho $S^{-1} R \cong M_2(\mathbb{Q})$.
:::

::: solution exr:oreq-free-not-ore
Các từ lập thành một cơ sở. Nếu $f = \sum c_w w$, thì $f a = \sum c_w\, w a$ là một tổ hợp của các từ tận cùng bằng $a$. Tương tự, các phần tử của $R b$ là tổ hợp của các từ tận cùng bằng $b$. Không có từ nào tận cùng bằng cả hai chữ cái, nên một phần tử của $R a \cap R b$ có mọi hệ số bằng $0$. Về bên phải, $a R$ và $b R$ gồm các tổ hợp của các từ bắt đầu bằng $a$ và bằng $b$.
:::

::: solution exr:oreq-same-fraction
$\varphi(t) \varphi(s) = \varphi(t s)$, và $\varphi(s)$ và $\varphi(t s)$ là các phần tử khả nghịch. Vậy $\varphi(t) = \varphi(t s) \varphi(s)^{-1}$ khả nghịch. Khi đó $\varphi(t s)^{-1} \varphi(t r) = \varphi(s)^{-1} \varphi(t)^{-1} \varphi(t) \varphi(r) = \varphi(s)^{-1} \varphi(r)$, và theo @eq:oreq-class, điều này nói rằng $[t s, t r] = [s, r]$. Quan hệ cũng cho điều này trực tiếp: các phần tử chứng $1$ và $t$ cho $1 \cdot t s = t \cdot s \in S$ và $1 \cdot t r = t \cdot r$.
:::

::: solution exr:oreq-units
Nếu $s r = 0$ với $s \in S$, thì $s \neq 0$, nên $r = 0$. Theo @prop:oreq-common-denominator, $\varphi$ là đơn ánh, nên $s^{-1} r = 0$ chỉ khi $r = 0$. Cho $r, u \neq 0$ và $s, t \in S$. Theo @eq:oreq-product, $s^{-1} r \cdot t^{-1} u = (t' s)^{-1} r' u$ với $t' r = r' t$. Ở đây $t' \neq 0$, nên $t' r \neq 0$, nên $r' \neq 0$ và $r' u \neq 0$. Vậy $Q$ là một miền.

Nếu $u r = w \in S$, thì $\varphi(w)^{-1} \varphi(u)$ là một nghịch đảo trái của $\varphi(r)$. Trong một miền, một nghịch đảo trái là một nghịch đảo: $y x = 1$ cho $(x y - 1) x = 0$, nên $x y = 1$. Vậy $\varphi(r)$ và $s^{-1} r$ khả nghịch. Ngược lại, nếu $s^{-1} r$ khả nghịch, thì $\varphi(r)$ cũng khả nghịch. Viết nghịch đảo của nó dưới dạng $w^{-1} u$. Khi đó $\varphi(u r) = \varphi(w)$, nên $u r = w \in S$.
:::

::: solution exr:oreq-plid
Cho $a, b \neq 0$ với $R a \cap R b = 0$, và viết $R a + R b = R d$, với $a = u d$, $b = v d$ và $d = p a + q b$. Nếu $x u = y v$, thì $x a = y b \in R a \cap R b = 0$, nên $x = 0$. Do đó $R u \cap R v = 0$. Từ $d = (p u + q v) d$ ta được $1 = p u + q v$. Đặt $e = p u$ và $f = q v$. Khi đó $e f = e - e^2$ thuộc $R v \cap R u = 0$, nên $e^2 = e$ và $e \in \{0, 1\}$. Nếu $e = 0$, thì $1 = f \in R v$, nên $u \in R u \cap R v$, và $u \neq 0$ vì $a = u d \neq 0$, mâu thuẫn. Nếu $e = 1$, thì $1 = e \in R u$, nên $v \in R u \cap R v$, và $v \neq 0$ vì $b = v d \neq 0$, cũng mâu thuẫn.
:::

::: solution exr:oreq-left-not-right
Các chứng minh về tính kết hợp và về tính chất miền trong @sec:oreq-free-embeds chỉ dùng việc $\sigma$ là một đồng cấu vành đơn ánh. Phép chia của @prop:oreq-one-sided cũng vậy: nếu $f$ có số hạng cao nhất $a t^m$ và $g$ có số hạng cao nhất $b t^n$ với $m \geq n$, thì $f - a \sigma^{m-n}(b)^{-1} t^{m-n} g$ có bậc nhỏ hơn $m$. Vậy mọi iđêan trái đều là iđêan chính, và theo @prop:oreq-noetherian-domain, $R$ là một miền Ore trái.

Bây giờ $t \sum f_i t^i = \sum \sigma(f_i) t^{i+1}$ và $b t \sum g_i t^i = \sum b \sigma(g_i) t^{i+1}$. Nếu chúng bằng nhau, thì $\sigma(f_i) = b \sigma(g_i)$ với mọi $i$. Nếu có $g_i \neq 0$, thì $b = \sigma(f_i g_i^{-1}) \in \sigma(K)$, điều này sai. Vậy mọi $g_i = 0$, và giao bằng $0$. Vì $t, b t \neq 0$, $R$ không phải là Ore phải.
:::

::: solution exr:oreq-opposite
Viết $r * s = s r$ cho phép nhân của $R^{\mathrm{op}}$. Đẳng thức $s' r = r' s$ được viết lại thành $r * s' = s * r'$, đó là điều kiện Ore phải trong $R^{\mathrm{op}}$. Mệnh đề “$r s = 0$ kéo theo $s' r = 0$” được viết lại thành “$s * r = 0$ kéo theo $r * s' = 0$”, đó là tính thuận nghịch phải trong $R^{\mathrm{op}}$. Với một miền, $R a = \{ a * x : x \in R \}$, nên $R a \cap R b$ trong $R$ chính là $a * R \cap b * R$ trong $R^{\mathrm{op}}$.
:::

::: solution exr:oreq-intermediate
$T$ là một miền, vì nó nằm trong một vành chia. Mọi phần tử của $D$ có dạng $s^{-1} r$ với $r, s \in R \subseteq T$ và $s \neq 0$. Vậy ánh xạ nhúng $T \to D$ là một vành chia các thương trái của $T$. Theo @thm:oreq-ore, $T$ là một miền Ore trái, và $D$ là vành chia các thương trái của nó.
:::

::: solution exr:oreq-directed-union
Các phần tử khác không $a, b \in R$ nằm trong $R_i$ và $R_j$ nào đó, nên cả hai nằm trong một $R_l$ nào đó. Khi đó $a b \neq 0$, vì $R_l$ là một miền. Ngoài ra $R_l a \cap R_l b \neq 0$, và nó nằm trong $R a \cap R b$.
:::

::: solution exr:oreq-noetherian-reversible
Cho $r s = 0$ với $s \in S$. Các iđêan trái $A_n = \{ x : x s^n = 0 \}$ lập thành một dây chuyền $A_1 \subseteq A_2 \subseteq \cdots$, nên $A_N = A_{N+1}$ với một $N$ nào đó. Điều kiện Ore áp dụng cho $r$ và $s^N$ cho $s' r = r' s^N$ với $s' \in S$. Khi đó $r' s^{N+1} = s' r s = 0$, nên $r' \in A_{N+1} = A_N$. Do đó $s' r = r' s^N = 0$.
:::

::: solution exr:oreq-compute
Phép thử `TestHundredMultiples` đưa mỗi đơn thức trong $10$ đơn thức của $B_3$ vào $a$ với xác suất $\frac25$, với một hệ số thuộc $\{-2, -1, 1, 2\}$, và làm như vậy với $b$. Với bộ sinh số ngẫu nhiên của nó, $m$ nhỏ nhất là $3$ với $4$ cặp, $4$ với $5$ cặp, $5$ với $12$ cặp và $6$ với $79$ cặp. Các lựa chọn ngẫu nhiên khác cho các con số khác. Cận $6$ luôn đúng: các cặp trong $B_6 \times B_6$ cho $2 \cdot 28 = 56$ ẩn, và $p a - q b$ thuộc $B_9$, không gian có số chiều $55$. Một nghiệm khác không có $p, q \neq 0$, vì $A_1(\mathbb{Q})$ là một miền.
:::

::: solution exr:oreq-finite-dim
Cho $a \neq 0$. Ánh xạ $x \mapsto x a$ là $k$-tuyến tính và đơn ánh, vì $R$ là một miền. $R$ có số chiều hữu hạn, nên ánh xạ này là toàn ánh, và $x a = 1$ với một $x$ nào đó. Tương tự, $a y = 1$ với một $y$ nào đó. Khi đó $x = x a y = y$, nên $a$ khả nghịch.
:::

::: solution exr:oreq-countable
Theo @thm:talg-universal, có một đồng cấu đại số $\varphi$ từ $k\langle x_1, x_2, \dots \rangle$ với $\varphi(x_i) = a b^i$. Nó biến từ $x_{i_1} \cdots x_{i_m}$ thành từ $a b^{i_1} a b^{i_2} \cdots a b^{i_m}$. Từ này cho lại $m$, là số chữ cái $a$, và mỗi $i_j$, là số chữ cái $b$ đứng sau chữ $a$ thứ $j$. Vậy $\varphi$ biến các từ khác nhau thành các từ khác nhau, và nó là đơn ánh. Nếu $c, d$ trong một miền sinh ra một đại số tự do, thì các phần tử $c d^i$ sinh ra một đại số tự do trên vô hạn đếm được chữ cái.
:::

::: solution exr:oreq-lean
```lean
example {R : Type*} [CommRing R] [IsDomain R] :
    OreLocalization.OreSet (nonZeroDivisors R) where
  ore_right_cancel r₁ r₂ s h := ⟨s, by rw [mul_comm (s : R) r₁, mul_comm (s : R) r₂, h]⟩
  oreNum r _ := r
  oreDenom _ s := s
  ore_eq r s := by rw [mul_comm]
```

Với $r = r_1 - r_2$, thành phần `ore_right_cancel` chính là tính thuận nghịch trái. Chứng minh không dùng `IsDomain`. Mathlib chứng minh điều tương tự cho mọi vị nhóm giao hoán, trong instance `OreLocalization.oreSetComm`.
:::
