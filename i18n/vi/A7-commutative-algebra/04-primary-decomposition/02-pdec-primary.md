---
title: "Nhắc lại iđêan nguyên sơ"
source: content/A7-commutative-algebra/04-primary-decomposition/02-pdec-primary.md
source_hash: "47b955ea"
translator: agent
reviewed_by: ""
---

Ta nhắc lại các định nghĩa của A4, @sec:noeth-primary, theo ký hiệu của quyển này. Cho $A$ là một vành. Một iđêan $\mathfrak{q} \neq A$ là nguyên sơ khi $ab \in \mathfrak{q}$ và $a \notin \mathfrak{q}$ kéo theo $b^n \in \mathfrak{q}$ với một $n \ge 1$ nào đó (A4, @def:noeth-primary). Nói cách khác, mọi ước của không của $A/\mathfrak{q}$ đều lũy linh. Khi đó căn $\mathfrak{p} = \operatorname{rad}(\mathfrak{q})$ là nguyên tố, và nó là iđêan nguyên tố nhỏ nhất chứa $\mathfrak{q}$ (A4, @prop:noeth-primary-radical). Ta nói $\mathfrak{q}$ là $\mathfrak{p}$-nguyên sơ. A4 viết $\sqrt{I}$ cho căn, còn ta tiếp tục viết $\operatorname{rad}(I)$, như trong @def:prsp-radical.

## Hai công cụ

Có hai sự kiện về iđêan nguyên sơ được dùng đi dùng lại. Sự kiện thứ nhất dùng *thương iđêan*
$$ (I : x) = \{ a \in A : ax \in I \} $$ {#eq:pdec-colon}
của một iđêan $I$ cho một phần tử $x$. Đó là một iđêan chứa $I$, và $(I : x) = A$ đúng khi $x \in I$. Trong $A/I$, nó là linh hóa tử của lớp của $x$, kéo ngược về $A$.

::: lemma lem:pdec-colon-primary (Thương của một iđêan nguyên sơ)
Cho $\mathfrak{q}$ là $\mathfrak{p}$-nguyên sơ và $x \in A$.

1. Nếu $x \in \mathfrak{q}$ thì $(\mathfrak{q} : x) = A$.
2. Nếu $x \notin \mathfrak{q}$ thì $(\mathfrak{q} : x)$ là $\mathfrak{p}$-nguyên sơ.
3. Nếu $x \notin \mathfrak{p}$ thì $(\mathfrak{q} : x) = \mathfrak{q}$.
:::

::: proof
Phần 1 đúng theo định nghĩa. Với phần 2, cho $x \notin \mathfrak{q}$. Nếu $a \in (\mathfrak{q} : x)$ thì $ax \in \mathfrak{q}$ với $x \notin \mathfrak{q}$, nên $a^n \in \mathfrak{q}$ với một $n$ nào đó, và $a \in \mathfrak{p}$. Vậy $\mathfrak{q} \subseteq (\mathfrak{q} : x) \subseteq \mathfrak{p}$, và lấy căn cho ta $\operatorname{rad}(\mathfrak{q} : x) = \mathfrak{p}$. Bây giờ cho $ab \in (\mathfrak{q} : x)$ với $b \notin \mathfrak{p}$. Khi đó $(ax) b \in \mathfrak{q}$, và không lũy thừa nào của $b$ nằm trong $\mathfrak{q}$. Vậy $ax \in \mathfrak{q}$ và $a \in (\mathfrak{q} : x)$. Điều này chứng tỏ $(\mathfrak{q} : x)$ là nguyên sơ. Với phần 3, cho $ax \in \mathfrak{q}$. Không lũy thừa nào của $x$ nằm trong $\mathfrak{q}$, nên $a \in \mathfrak{q}$.
:::

::: lean lem:pdec-colon-primary
:::

::: lemma lem:pdec-intersection (Các iđêan nguyên sơ có cùng một căn)
Nếu $\mathfrak{q}_1, \dots, \mathfrak{q}_r$ là $\mathfrak{p}$-nguyên sơ thì $\mathfrak{q} = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ cũng vậy.
:::

::: proof
Căn của một giao hữu hạn là giao của các căn, nên $\operatorname{rad}(\mathfrak{q}) = \mathfrak{p}$. Cho $ab \in \mathfrak{q}$ với $a \notin \mathfrak{q}$. Khi đó $a \notin \mathfrak{q}_j$ với một $j$ nào đó, nên $b^n \in \mathfrak{q}_j$ với một $n$ nào đó, và $b \in \mathfrak{p} = \operatorname{rad}(\mathfrak{q})$.
:::

::: lean lem:pdec-intersection
:::

Ở đây các căn đóng vai trò quan trọng. Các iđêan $(x)$ và $(y)$ của $k[x, y]$ là nguyên tố, nhưng $(x) \cap (y) = (xy)$ không nguyên sơ.

## Căn tối đại

Chương 3 đã ghi nhận rằng iđêan $(x^2, xy, y^3)$ bị kẹp giữa $(x, y)^3$ và $(x, y)$ (@ex:nart-staircase). Một iđêan như vậy luôn là nguyên sơ.

::: proposition prop:pdec-maximal-radical (Căn tối đại cho một iđêan nguyên sơ)
Cho $\mathfrak{q}$ là một iđêan của $A$ có căn $\mathfrak{m}$ là một iđêan tối đại. Khi đó $\mathfrak{q}$ là $\mathfrak{m}$-nguyên sơ. Nói riêng, mọi lũy thừa $\mathfrak{m}^n$ của một iđêan tối đại đều là $\mathfrak{m}$-nguyên sơ.
:::

::: proof
Các iđêan nguyên tố của $A/\mathfrak{q}$ tương ứng với các iđêan nguyên tố của $A$ chứa $\mathfrak{q}$. Mỗi iđêan như vậy chứa $\operatorname{rad}(\mathfrak{q}) = \mathfrak{m}$, nên bằng $\mathfrak{m}$. Do đó $A/\mathfrak{q}$ có đúng một iđêan nguyên tố $\mathfrak{m}/\mathfrak{q}$, và đó là căn lũy linh của nó theo @cor:prsp-radical-primes. Một phần tử nằm ngoài $\mathfrak{m}/\mathfrak{q}$ không nằm trong iđêan tối đại nào, nên nó khả nghịch. Một ước của không thì không khả nghịch, nên nó nằm trong $\mathfrak{m}/\mathfrak{q}$ và lũy linh. Ngoài ra $\mathfrak{q} \neq A$, vì $\operatorname{rad}(\mathfrak{q}) \neq A$. Với khẳng định cuối, $\operatorname{rad}(\mathfrak{m}^n) = \mathfrak{m}$, vì một iđêan nguyên tố chứa $\mathfrak{m}^n$ đúng khi nó chứa $\mathfrak{m}$.
:::

::: lean prop:pdec-maximal-radical
:::

@exr:pdec-maximal-radical yêu cầu bạn viết chi tiết. Vậy $(x^2, xy, y^3)$, $(x^2, y)$ và $(x, y)^n$ là $(x, y)$-nguyên sơ, và $(p^n, x)$ là $(p, x)$-nguyên sơ trong $\mathbb{Z}[x]$ với một số nguyên tố $p$.

Căn phải là tối đại, chứ không chỉ nguyên tố. Trong $k[x, y]$, iđêan $(x^2, xy)$ có căn nguyên tố $(x)$, nhưng nó không nguyên sơ. Thật vậy, $x \cdot y \in (x^2, xy)$, trong khi $x \notin (x^2, xy)$ và không lũy thừa nào của $y$ nằm trong $(x)$.

## Lũy thừa của iđêan nguyên tố

A4, @pit:noeth-prime-power đã tìm ra một iđêan nguyên tố có bình phương không nguyên sơ. Đây là bức tranh đầy đủ, trên nón $xy = z^2$ (@fig:pdec-cone).

::: proposition prop:pdec-power-not-primary (Một bình phương không nguyên sơ)
Cho $A = k[x, y, z]/(xy - z^2)$, và viết $x, y, z$ cho các lớp của các biến. Cho $\mathfrak{p} = (x, z)$ và $\mathfrak{m} = (x, y, z)$.

1. Iđêan $\mathfrak{p}$ là nguyên tố, và $\mathfrak{m}$ là tối đại.
2. Iđêan $\mathfrak{p}^2$ không nguyên sơ.
3. Ta có $\mathfrak{p}^2 = (x) \cap \mathfrak{m}^2$, trong đó $(x)$ là $\mathfrak{p}$-nguyên sơ và $\mathfrak{m}^2$ là $\mathfrak{m}$-nguyên sơ.
:::

::: proof
Quan hệ $xy - z^2$ thuần nhất bậc $2$, nên $A$ là vành phân bậc, với $x, y, z$ là một cơ sở của phần bậc $1$. Phần 1 đúng vì $A/\mathfrak{p} \cong k[y]$ và $A/\mathfrak{m} \cong k$. Với phần 2, ta có $xy = z^2 \in \mathfrak{p}^2$. Nhưng $x \notin \mathfrak{p}^2$, vì mọi phần tử của $\mathfrak{p}^2$ có các hạng tử bậc ít nhất $2$, và không lũy thừa nào của $y$ nằm trong $\operatorname{rad}(\mathfrak{p}^2) = \mathfrak{p}$.

Với phần 3, ta có $\mathfrak{p}^2 = (x^2, xz, z^2) = (x^2, xz, xy) = x \mathfrak{m}$, vì $z^2 = xy$. Thương $A/(x) \cong k[y, z]/(z^2)$ có căn lũy linh $(z)$. Một phần tử nằm ngoài $(z)$ có dạng $f + zg$ với $f, g \in k[y]$ và $f \neq 0$. Nếu $(f + zg)(u + zv) = 0$ với $u, v \in k[y]$ thì $fu = 0$ và $fv + gu = 0$, nên $u = v = 0$. Vậy mọi ước của không đều nằm trong $(z)$, và $(x)$ là nguyên sơ, với căn $(x, z) = \mathfrak{p}$. Iđêan $\mathfrak{m}^2$ là $\mathfrak{m}$-nguyên sơ theo @prop:pdec-maximal-radical. Bây giờ $x \mathfrak{m}$ nằm trong cả hai. Ngược lại, cho $xg \in \mathfrak{m}^2$ và viết $g = c + h$ với $c \in k$ và $h \in \mathfrak{m}$. Khi đó $xh \in \mathfrak{m}^2$, nên $cx \in \mathfrak{m}^2$, và $c = 0$ do phân bậc. Vậy $xg = xh \in x \mathfrak{m}$.
:::

::: lean prop:pdec-power-not-primary
:::

@exr:pdec-power-not-primary bổ sung các bước. Như trong @sec:pdec-opening, $\mathfrak{p}$ là một đường thẳng, ở đây là $x = z = 0$ trên nón, và $\mathfrak{p}^2$ là đường thẳng kép với một điểm nhúng tại đỉnh.

::: figure fig:pdec-cone {fig=a7-pdec-cone width=0.6}
Nón thực $xy = z^2$ với đường thẳng $x = z = 0$ nằm trên nó, tập không điểm của $\mathfrak{p} = (x, z)$. Bình phương $\mathfrak{p}^2$ là đường thẳng kép, với một điểm nhúng tại đỉnh, nơi nón kỳ dị.
:::

## Lũy thừa ký hiệu

Phần tốt của $\mathfrak{p}^2$ ở trên là $(x)$. Nó có một cái tên.

::: definition def:pdec-symbolic-power (Lũy thừa ký hiệu)
Cho $\mathfrak{p}$ là một iđêan nguyên tố của $A$ và $n \ge 1$. **Lũy thừa ký hiệu** thứ $n$ của $\mathfrak{p}$ là
$$ \mathfrak{p}^{(n)} = \{ a \in A : sa \in \mathfrak{p}^n \text{ với một } s \notin \mathfrak{p} \} . $$
:::

::: lean def:pdec-symbolic-power
:::

Cho $\iota : A \to A_{\mathfrak{p}}$ là ánh xạ vào vành địa phương. Khi đó $\mathfrak{p}^{(n)} = \iota^{-1}(\mathfrak{p}^n A_{\mathfrak{p}})$. Thật vậy, nếu $sa \in \mathfrak{p}^n$ thì $a/1 = sa/s$ nằm trong $\mathfrak{p}^n A_{\mathfrak{p}}$. Nếu $a/1 = b/s$ với $b \in \mathfrak{p}^n$ thì $tsa = tb \in \mathfrak{p}^n$ với một $t \notin \mathfrak{p}$ nào đó. Vậy $\mathfrak{p}^{(n)}$ chứa $\mathfrak{p}^n$, và nó nằm trong $\mathfrak{p}$.

::: proposition prop:pdec-symbolic (Lũy thừa ký hiệu là nguyên sơ)
Iđêan $\mathfrak{p}^{(n)}$ là $\mathfrak{p}$-nguyên sơ, và nó là iđêan $\mathfrak{p}$-nguyên sơ nhỏ nhất chứa $\mathfrak{p}^n$. Vậy $\mathfrak{p}^{(n)} = \mathfrak{p}^n$ đúng khi $\mathfrak{p}^n$ là nguyên sơ.
:::

::: proof
Theo @prop:lclz-operations, phần 4, căn của $\mathfrak{p}^n A_{\mathfrak{p}}$ là $\mathfrak{p} A_{\mathfrak{p}}$, iđêan tối đại của @prop:lclz-local. Vậy $\mathfrak{p}^n A_{\mathfrak{p}}$ là nguyên sơ theo @prop:pdec-maximal-radical. Phép co của một iđêan nguyên sơ dọc theo một đồng cấu vành là nguyên sơ, với căn là phép co của căn. Thật vậy, với $\varphi : A \to B$ và $\mathfrak{Q}$ nguyên sơ trong $B$, vành $A/\varphi^{-1}(\mathfrak{Q})$ là một vành con khác không của $B/\mathfrak{Q}$, nên các ước của không của nó đều lũy linh. Và $a^n \in \varphi^{-1}(\mathfrak{Q})$ đúng khi $\varphi(a)^n \in \mathfrak{Q}$. Phép co của $\mathfrak{p} A_{\mathfrak{p}}$ là $\mathfrak{p}$ theo @thm:lclz-prime-correspondence, nên $\mathfrak{p}^{(n)}$ là $\mathfrak{p}$-nguyên sơ. Cho $\mathfrak{q} \supseteq \mathfrak{p}^n$ là $\mathfrak{p}$-nguyên sơ, và $a \in \mathfrak{p}^{(n)}$. Khi đó $sa \in \mathfrak{q}$ với một $s \notin \mathfrak{p}$ nào đó. Không lũy thừa nào của $s$ nằm trong $\mathfrak{q}$, nên $a \in \mathfrak{q}$.
:::

::: lean prop:pdec-symbolic
:::

Trên nón, ta có $y \notin \mathfrak{p}$ và $yx = z^2 \in \mathfrak{p}^2$, nên $x \in \mathfrak{p}^{(2)}$. Vì $(x)$ là $\mathfrak{p}$-nguyên sơ và chứa $\mathfrak{p}^2$, mệnh đề cho $\mathfrak{p}^{(2)} \subseteq (x)$. Vậy $\mathfrak{p}^{(2)} = (x)$, iđêan này chứa thực sự $\mathfrak{p}^2$ (@exr:pdec-symbolic-square). Trong một vành đa thức trên $k$, các lũy thừa của một iđêan nguyên tố sinh bởi các biến là nguyên sơ. Do đó các lũy thừa ký hiệu của iđêan đó trùng với các lũy thừa thông thường (@exr:pdec-variables).

::: check chk:pdec-primary
1. Iđêan $(x^3, y^2)$ có nguyên sơ trong $k[x, y]$ không? Căn của nó là gì?
2. Tìm $((x^2, y) : x)$ và $((x^2, y) : y + 1)$ trong $k[x, y]$.
3. Iđêan $(4, 2x)$ có nguyên sơ trong $\mathbb{Z}[x]$ không?
:::
