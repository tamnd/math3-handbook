---
title: "Tính chất phổ dụng"
source: content/A9-lie-algebras/10-enveloping-pbw/02-pbw-universal.md
source_hash: "1386bb9c"
translator: agent
reviewed_by: ""
---

## Định nghĩa

::: definition def:pbw-enveloping (Đại số bao phổ dụng)
Cho $L$ là một đại số Lie trên $k$, và cho $J$ là iđêan hai phía của $T(L)$ sinh bởi các phần tử $x \otimes y - y \otimes x - [x, y]$ với $x, y \in L$. Khi đó **đại số bao phổ dụng** của $L$ là đại số
$$ U(L) = T(L)/J . $$
Ánh xạ $\iota \colon L \to U(L)$ đưa $x$ đến lớp của $x$.
:::

::: lean def:pbw-enveloping
:::

Ánh xạ $\iota$ là tuyến tính, và theo cách chọn $J$
$$ \iota([x, y]) = \iota(x)\iota(y) - \iota(y)\iota(x) . $$ {#eq:pbw-iota}
Vậy $\iota$ là một đồng cấu từ $L$ đến đại số Lie $U(L)$ với hoán tử làm móc. Các phần tử $\iota(x)$ sinh ra đại số $U(L)$, vì $L$ sinh ra $T(L)$. Ta chưa biết rằng $\iota$ là đơn ánh.

::: theorem thm:pbw-universal (Tính chất phổ dụng của $U(L)$)
Cho $A$ là một đại số, và cho $f \colon L \to A$ là một ánh xạ tuyến tính với $f([x, y]) = f(x)f(y) - f(y)f(x)$ với mọi $x, y \in L$. Có đúng một đồng cấu đại số $F \colon U(L) \to A$ với $F \circ \iota = f$.
:::

::: proof
Theo @thm:talg-universal có một đồng cấu đại số $\tilde f \colon T(L) \to A$ trùng với $f$ trên $L$. Nó đưa $x \otimes y - y \otimes x - [x, y]$ đến $f(x)f(y) - f(y)f(x) - f([x, y]) = 0$. Hạt nhân của $\tilde f$ là một iđêan hai phía, nên nó chứa $J$. Vậy $\tilde f$ cho một đồng cấu $F \colon U(L) \to A$ với $F(\iota(x)) = f(x)$. Nó là đồng cấu duy nhất, vì các phần tử $\iota(x)$ sinh ra $U(L)$.
:::

::: lean thm:pbw-universal
:::

@fig:pbw-universal cho thấy tam giác của định lý. Như với mọi tính chất phổ dụng, cặp $(U(L), \iota)$ được xác định sai khác một đẳng cấu duy nhất.

::: figure fig:pbw-universal {fig=a9-pbw-universal width=0.8}
Tính chất phổ dụng. Mũi tên liền $f$ là một đồng cấu đại số Lie vào một đại số kết hợp $A$. Mũi tên đứt $F$ là đồng cấu đại số duy nhất làm cho tam giác giao hoán.
:::

Một đồng cấu đại số Lie $\varphi \colon L \to M$ cho một đồng cấu đại số $U(\varphi) \colon U(L) \to U(M)$: áp dụng định lý cho $\iota_M \circ \varphi$. Theo tính duy nhất, $U(\psi \circ \varphi) = U(\psi) \circ U(\varphi)$.

::: example ex:pbw-counit (Các vô hướng nằm trong $U(L)$)
Lấy $A = k$ và $f = 0$. Định lý cho một đồng cấu $\varepsilon \colon U(L) \to k$ với $\varepsilon(1) = 1$ và $\varepsilon(\iota(x)) = 0$. Vậy $1 \neq 0$ trong $U(L)$, và $k$ nằm trong $U(L)$ như là các bội của $1$. Mỗi phần tử của $U(L)$ là một vô hướng cộng với một tổ hợp của các tích gồm ít nhất một $\iota(x)$. Vậy hạt nhân của $\varepsilon$ là iđêan sinh bởi $\iota(L)$.
:::

## Môđun

::: proposition prop:pbw-modules (Các môđun trên $L$ và trên $U(L)$)
Cho $V$ là một không gian vectơ.

1. Với mỗi cấu trúc $L$-môđun trên $V$ có đúng một cấu trúc $U(L)$-môđun trái trên $V$ với $\iota(x)v = xv$ với mọi $x \in L$, $v \in V$. Mọi cấu trúc $U(L)$-môđun trái trên $V$ mà trong đó các vô hướng của $k$ tác động như chúng tác động trên $V$ đều có được theo cách này.
2. Các môđun con của $V$ trên $L$ và trên $U(L)$ là cùng các không gian con. Một ánh xạ tuyến tính giữa hai môđun là một đồng cấu trên $L$ khi và chỉ khi nó là một đồng cấu trên $U(L)$.
:::

::: proof
1. Một cấu trúc $U(L)$-môđun trái trên không gian vectơ $V$ (@def:lmod-left-module) là một đồng cấu đại số $U(L) \to \operatorname{End}(V)$. Một cấu trúc $L$-môđun là một ánh xạ tuyến tính $\rho \colon L \to \operatorname{End}(V)$ với quy tắc @eq:pbw-rule. Theo @thm:pbw-universal với $A = \operatorname{End}(V)$, phép hợp với $\iota$ là một song ánh từ loại thứ nhất đến loại thứ hai.
2. Các phần tử $\iota(x)$ sinh ra $U(L)$. Vậy một không gian con $W$ với $xW \subseteq W$ với mọi $x \in L$ thỏa mãn $uW \subseteq W$ với mọi $u \in U(L)$. Tương tự, một ánh xạ tuyến tính $T$ với $T(xv) = xT(v)$ với mọi $x \in L$ thỏa mãn $T(uv) = uT(v)$ với mọi $u \in U(L)$. Các chiều ngược lại có được khi lấy $u = \iota(x)$.
:::

::: lean prop:pbw-modules
:::

Vậy lý thuyết môđun trên $L$ là một phần của lý thuyết môđun trên vành. Nói riêng, chính $U(L)$ là một môđun của $L$, trên đó $x$ tác động bằng phép nhân trái với $\iota(x)$. Với $v$ trong một môđun $V$, ánh xạ $u \mapsto uv$ là một đồng cấu $U(L) \to V$. Nếu $V$ bất khả quy và $v \neq 0$, thì nó là toàn ánh. Vậy mọi môđun bất khả quy của $L$ là một thương $U(L)/I$ theo một iđêan trái $I$. Chương 11 bắt đầu từ nhận xét này.

## Tích và phép đổi dấu

Tích $L \times M$ của hai đại số Lie có móc $[(x, y), (x', y')] = ([x, x'], [y, y'])$. Tích tensor của hai đại số $A \otimes B$ có tích $(a \otimes b)(a' \otimes b') = aa' \otimes bb'$ (@thm:tnsm-algebra).

::: proposition prop:pbw-products (Tích và phản tự đẳng cấu) {lean="none: needs the antiautomorphism of the enveloping algebra, which Mathlib does not have"}
1. Có một đẳng cấu đại số $U(L \times M) \cong U(L) \otimes U(M)$ với $\iota(x, y) \mapsto \iota(x) \otimes 1 + 1 \otimes \iota(y)$.
2. Có đúng một song ánh tuyến tính $S \colon U(L) \to U(L)$ với $S(1) = 1$, $S(\iota(x)) = -\iota(x)$ và $S(uv) = S(v)S(u)$. Nó thỏa mãn $S \circ S = \mathrm{id}$.
:::

::: proof
1. Đặt $f(x, y) = \iota(x) \otimes 1 + 1 \otimes \iota(y)$. Các phần tử $a \otimes 1$ và $1 \otimes b$ giao hoán, nên
$$ [f(x, y), f(x', y')] = [\iota(x), \iota(x')] \otimes 1 + 1 \otimes [\iota(y), \iota(y')] = f([x, x'], [y, y']) . $$
Vậy $f$ cho một đồng cấu $F \colon U(L \times M) \to U(L) \otimes U(M)$. Theo chiều kia, các phép nhúng của $L$ và $M$ vào $L \times M$ cho các đồng cấu $\alpha \colon U(L) \to U(L \times M)$ và $\beta \colon U(M) \to U(L \times M)$. Vì $[(x, 0), (0, y)] = 0$, các phần tử $\alpha(\iota(x))$ và $\beta(\iota(y))$ giao hoán. Vậy các ảnh của $\alpha$ và $\beta$ giao hoán với nhau, và $G(u \otimes v) = \alpha(u)\beta(v)$ là một đồng cấu đại số. Các ánh xạ hợp $G \circ F$ và $F \circ G$ giữ cố định các phần tử sinh $\iota(x, y)$, $\iota(x) \otimes 1$ và $1 \otimes \iota(y)$. Vậy chúng là các ánh xạ đồng nhất.
2. Cho $U(L)^{\mathrm{op}}$ là cùng không gian vectơ ấy với tích $u * v = vu$. Ánh xạ $s(x) = -\iota(x)$ thỏa mãn
$$ s(x) * s(y) - s(y) * s(x) = \iota(y)\iota(x) - \iota(x)\iota(y) = -\iota([x, y]) = s([x, y]) . $$
Theo @thm:pbw-universal nó mở rộng thành đúng một đồng cấu $S \colon U(L) \to U(L)^{\mathrm{op}}$. Điều này nói rằng $S(uv) = S(v)S(u)$. Ánh xạ $S \circ S$ là một đồng cấu $U(L) \to U(L)$ giữ cố định mỗi $\iota(x)$, nên nó là ánh xạ đồng nhất.
:::

Một song ánh tuyến tính đảo ngược các tích, như $S$, là một phản tự đẳng cấu. Chẳng hạn $S(\iota(x)\iota(y)\iota(z)) = -\iota(z)\iota(y)\iota(x)$. Cả hai phần giải thích các cách dựng của @prop:lalg-new-modules. Trên đối ngẫu $V^*$ của một môđun, $u \in U(L)$ tác động bằng $(u\varphi)(v) = \varphi(S(u)v)$. Tích tensor $V \otimes W$ là một môđun trên $U(L) \otimes U(L)$, và đồng cấu $L \to L \times L$, $x \mapsto (x, x)$, làm cho nó thành một môđun trên $L$ (@exr:pbw-products).

::: check chk:pbw-universal
1. Cho $L$ là một đại số Lie và $F \colon U(L) \to k$ là một đồng cấu đại số. Chứng tỏ rằng $F \circ \iota$ bằng $0$ trên $[L, L]$.
2. Cho $e, h, f$ là cơ sở của $\mathfrak{sl}_2$. Tính $S(ef)$ và $S(ef + fe + \tfrac12 h^2)$ trong $U(\mathfrak{sl}_2)$ trên $\mathbb{C}$, trong đó $e$ thay cho $\iota(e)$.
3. Cho $V$ là một môđun mà $L$ tác động lên nó bằng $0$. Phần tử $u \in U(L)$ tác động như thế nào?
:::
