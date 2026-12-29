---
title: "Các ứng dụng của đối ngẫu"
source: content/A14-lattices-universal-algebra/04-priestley-duality/06-prd-uses.md
source_hash: "b6d97eb8"
translator: agent
reviewed_by: ""
---

## Đại số Boole

::: proposition prop:prd-boolean (Dàn Boole) {lean="none: Mathlib has BooleanAlgebra and Order.PFilter.IsPrime at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch04Priestley.lean"}
Một dàn phân phối bị chặn $L$ là một đại số Boole khi và chỉ khi thứ tự của $X(L)$ là quan hệ bằng nhau. Khi đó $X(L)$ là không gian Stone $S(L)$, và $\operatorname{ClopUp} X(L) = \operatorname{Clop} S(L)$.
:::

::: proof
Cho $L$ là một đại số Boole, và cho $F \subseteq G$ là hai lọc nguyên tố. Giả sử $a \in G \setminus F$. Vì $a \vee a' = 1 \in F$ và $F$ là nguyên tố, nên $a' \in F \subseteq G$. Khi đó $0 = a \wedge a' \in G$, điều này sai. Vậy $F = G$.

Ngược lại, giả sử thứ tự là quan hệ bằng nhau. Khi đó mỗi tập con của $X(L)$ là một tập trên, và $\operatorname{ClopUp} X(L) = \operatorname{Clop} X(L)$. Phần bù của một tập vừa mở vừa đóng là vừa mở vừa đóng, nên dàn này là một đại số Boole. Theo @thm:prd-recover (1), $L$ đẳng cấu với dàn đó.

Trong một đại số Boole, các lọc nguyên tố là các siêu lọc (@prop:stn-prime-ultrafilter). Phần bù của $\widehat{a}$ là $\widehat{a'}$, nên tiền cơ sở của $X(L)$ gồm các tập cơ sở của $S(L)$. Vậy hai không gian này bằng nhau.
:::

Vậy đối ngẫu Priestley chứa đối ngẫu Stone. Một không gian Boole với quan hệ bằng nhau làm thứ tự là một không gian Priestley: với $x \ne y$, có một tập vừa mở vừa đóng nằm trong $X \setminus \{y\}$ và chứa $x$. Mỗi ánh xạ đều bảo toàn thứ tự bằng nhau. Một đồng cấu bị chặn $h$ giữa các đại số Boole bảo toàn phần bù, vì $h(a) \wedge h(a') = 0$ và $h(a) \vee h(a') = 1$, và phần bù trong một dàn phân phối là duy nhất. Vậy @thm:prd-recover và @thm:prd-maps trở thành @thm:stn-stone-space, @thm:stn-recover và @thm:stn-maps.

## Dàn tự do

Cho $S$ là một tập. Một *dàn phân phối bị chặn tự do* trên $S$ là một dàn phân phối bị chặn $F$ cùng với một ánh xạ $g \colon S \to F$ có tính chất sau. Với mỗi dàn phân phối bị chặn $D$ và mỗi ánh xạ $d \colon S \to D$, chỉ có đúng một đồng cấu bị chặn $h \colon F \to D$ với $h \circ g = d$. Khác với @def:mdi-free-distributive, định nghĩa này giữ nguyên phần tử nhỏ nhất và phần tử lớn nhất.

::: proposition prop:prd-free (Dàn phân phối bị chặn tự do) {lean="none: Mathlib at commit fc4f59e577f has no free distributive lattice; the tie waits for Math3/A14/Ch04Priestley.lean"}
Cho $S$ là một tập, và cho $e(s)$ là tập trên vừa mở vừa đóng của @eq:prd-cube-e. Khi đó $\operatorname{ClopUp} 2^S$ cùng với ánh xạ $e$ là một dàn phân phối bị chặn tự do trên $S$. Không gian đối ngẫu của nó là $2^S$ với thứ tự của @ex:prd-cube.
:::

::: proof
Cho $D$ là một dàn phân phối bị chặn và $d \colon S \to D$ là một ánh xạ. Định nghĩa $f \colon X(D) \to 2^S$ bởi $f(G)(s) = 1$ khi và chỉ khi $d(s) \in G$. Khi đó $f^{-1}(e(s)) = \widehat{d(s)}$, và các phần bù tương ứng với nhau. Vậy $f$ liên tục theo @prop:tmap-subbasis-test, và nó bảo toàn thứ tự. Gọi $\varepsilon$ là ánh xạ của @thm:prd-recover (2) với $X = 2^S$. Theo @thm:prd-maps (2), ánh xạ liên tục $\varepsilon \circ f$, vốn bảo toàn thứ tự, bằng $h^*$ với một đồng cấu bị chặn $h \colon \operatorname{ClopUp} 2^S \to D$, và chỉ có đúng một đồng cấu như thế.

Theo @thm:prd-maps (1) và $\varepsilon(U) = \widehat{U}$, với mỗi $U \in \operatorname{ClopUp} 2^S$,
$$ \widehat{h(U)} = (h^*)^{-1}(\widehat{U}) = f^{-1}(\varepsilon^{-1}(\widehat{U})) = f^{-1}(U) . $$
Với $U = e(s)$, điều này cho $\widehat{h(e(s))} = \widehat{d(s)}$, nên $h(e(s)) = d(s)$ theo @thm:prd-recover (1).

Cho $k$ là một đồng cấu bị chặn với $k(e(s)) = d(s)$ với mọi $s$. Cho $G \in X(D)$, và viết $k^*(G) = \varepsilon(x)$. Khi đó $x(s) = 1$ khi và chỉ khi $e(s) \in \varepsilon(x) = k^{-1}(G)$, tức là khi và chỉ khi $d(s) \in G$. Vậy $x = f(G)$ và $k^* = \varepsilon \circ f = h^*$. Theo @thm:prd-maps (2), $k = h$. Không gian đối ngẫu là $2^S$ theo @thm:prd-recover (2).
:::

@exr:prd-generators cho thấy mỗi phần tử của $\operatorname{ClopUp} 2^S$ là một hội hữu hạn của các giao hữu hạn của các phần tử sinh $e(s)$.

::: example ex:prd-free-two (Hai phần tử sinh)
Cho $S = \{s, t\}$, và viết một điểm $x$ của $2^S$ thành cặp $x(s) x(t)$. Trong thứ tự của $2^S$, $00$ ở dưới cùng, $11$ ở trên cùng, còn $10$ và $01$ ở giữa. Các tập trên của nó là $\varnothing$, $\{11\}$, $\{10, 11\}$, $\{01, 11\}$, $\{10, 01, 11\}$ và $2^S$. Ở đây $e(s) = \{10, 11\}$ và $e(t) = \{01, 11\}$. Vậy dàn phân phối bị chặn tự do trên hai phần tử sinh có sáu phần tử:
$$ 0 < s \wedge t < s , t < s \vee t < 1 . $$
Đó là $\operatorname{FD}(2)$ của @sec:mdi-free-distributive với một phần tử $0$ mới và một phần tử $1$ mới.
:::

Phép thử của gói dựng các dàn tự do trên hai và ba phần tử sinh dưới dạng các dàn của các ánh xạ đơn điệu. Nó tìm được $6$ và $20$ phần tử, và kiểm tra rằng các không gian đối ngẫu của chúng là các khối lập phương $2^2$ và $2^3$. @fig:prd-free vẽ $2^3$.

::: figure fig:prd-free {fig=a14-prd-free width=0.6}
Khối lập phương $2^3$, không gian đối ngẫu của dàn phân phối bị chặn tự do trên ba phần tử sinh $r$, $s$, $t$. Mỗi điểm được viết thành bộ ba các giá trị của nó tại $r$, $s$, $t$. Tập trên được đánh dấu là $e(r) \cap e(s)$, tập này đại diện cho $r \wedge s$.
:::

## Lọc

::: proposition prop:prd-filters (Lọc và tập trên đóng) {lean="none: Mathlib has Order.PFilter at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch04Priestley.lean"}
Cho $L$ là một dàn phân phối bị chặn. Ánh xạ $F \mapsto \bigcap_{a \in F} \widehat{a}$ là một song ánh từ tập các lọc của $L$ lên tập các tập trên đóng của $X(L)$. Nó đảo ngược quan hệ bao hàm. Ánh xạ ngược của nó biến $Z$ thành $\{a \in L : Z \subseteq \widehat{a}\}$.
:::

::: proof
Gọi hai ánh xạ này là $\Phi$ và $\Psi$. Cả hai đều đảo ngược quan hệ bao hàm. Mỗi $\Phi(F)$ là một giao của các tập trên vừa mở vừa đóng, nên nó là một tập trên đóng. Nếu $a \le b$, thì $\widehat{a} \subseteq \widehat{b}$. Cùng với @thm:prd-dual-space (2), điều này cho thấy $\Psi(Z)$ là một lọc.

Cho $Z$ là một tập trên đóng. Theo @thm:prd-recover (1), các tập $\widehat{a}$ là tất cả các tập trên vừa mở vừa đóng. Vậy $\Phi(\Psi(Z))$ là giao của các tập trên vừa mở vừa đóng chứa $Z$, và giao này là $Z$ theo @cor:prd-clopen-basis.

Cho $F$ là một lọc. Nếu $a \in F$, thì mỗi lọc nguyên tố chứa $F$ đều chứa $a$, nên $F \subseteq \Psi(\Phi(F))$. Cho $b \notin F$. Lọc $F$ và iđêan $\mathord{\downarrow} b$ rời nhau, vì $F$ là một tập trên. Theo @thm:mdi-prime-ideal và @lem:mdi-prime-complement, có một lọc nguyên tố $G$ chứa $F$ và không chứa $b$. Khi đó $G \in \Phi(F)$ và $G \notin \widehat{b}$, nên $b \notin \Psi(\Phi(F))$.
:::

Một lọc nguyên tố $F$ ứng với tập trên đóng $\mathord{\uparrow} F$ của điểm $F$. Lọc $L$ ứng với $\varnothing$. @exr:prd-ideals cho các iđêan tương ứng với các tập trên mở. Trong @ex:prd-omega-dual, iđêan gồm các số ứng với tập trên mở $N$, tập này không đóng.

::: check chk:prd-uses

1. Tìm các tập trên đóng của $X(\mathbf{3})$ và các lọc của $\mathbf{3}$ mà chúng cho.
2. Dàn phân phối bị chặn tự do trên một phần tử sinh có bao nhiêu phần tử?
:::
