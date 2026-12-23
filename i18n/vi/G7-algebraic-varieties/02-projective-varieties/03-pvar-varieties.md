---
title: "Các đa tạp xạ ảnh"
source: content/G7-algebraic-varieties/02-projective-varieties/03-pvar-varieties.md
source_hash: "aab06d06"
translator: agent
reviewed_by: ""
---

## Các dạng và các iđêan thuần nhất

Cho $S = k[x_0, \dots, x_n]$. Một *dạng bậc $d$* là một đa thức mà mọi đơn thức có bậc $d$, và ta xem $0$ là một dạng có mọi bậc. Các dạng bậc $d$ là một không gian vectơ $S_d$. Một cơ sở của $S_d$ là tập các đơn thức bậc $d$, nên
$$ \dim S_d = \binom{n + d}{n} . $$ {#eq:pvar-dim-forms}
Mỗi đa thức $f$ là một tổng $f_0 + f_1 + \dots + f_d$ với $f_i \in S_i$ theo đúng một cách, và các $f_i$ là *các phần thuần nhất* của nó. Một dạng bậc $d$ thỏa mãn
$$ F(\lambda a) = \lambda^d F(a) . $$ {#eq:pvar-scaling}
Vậy một dạng không có giá trị tại một điểm $[a]$ của $\mathbb{P}^n$, nhưng việc nói rằng nó bằng $0$ tại đó là có nghĩa.

Một iđêan $J$ của $S$ được gọi là *thuần nhất* nếu nó chứa các phần thuần nhất của mỗi phần tử của nó. Iđêan $(x - 1)$ không thuần nhất, vì nó không chứa $1$. @exr:pvar-homogeneous-ideal chứng minh rằng một iđêan là thuần nhất khi và chỉ khi nó được sinh bởi các dạng. Với tiêu chuẩn này, ta thấy rằng các tổng và các tích của các iđêan thuần nhất là thuần nhất, vì các phần tử sinh của iđêan mới lại là các dạng. Một giao của các iđêan thuần nhất là thuần nhất theo định nghĩa. Với căn ta cần một lập luận.

::: lemma lem:pvar-radical (Căn là thuần nhất)
Nếu $J$ là một iđêan thuần nhất của $S$ thì $\operatorname{rad}(J)$ là thuần nhất.
:::

::: proof
Cho $f \in \operatorname{rad}(J)$ khác không, với $f^m \in J$, và cho $f_d$ là phần thuần nhất có bậc cao nhất của nó. Phần bậc $dm$ của $f^m$ là $f_d^m$, nên $f_d^m \in J$ và $f_d \in \operatorname{rad}(J)$. Khi đó $f - f_d$ nằm trong $\operatorname{rad}(J)$ và có ít phần khác không hơn. Lặp lại cho đến khi không còn gì.
:::

::: lean lem:pvar-radical
:::

## Các tập không điểm

::: definition def:pvar-variety (Đa tạp xạ ảnh)
Với một tập $T$ các dạng trong $S$, cho
$$ V(T) = \{ p \in \mathbb{P}^n : F(p) = 0 \text{ với mọi } F \in T \} . $$
Với một iđêan thuần nhất $J$, cho $V(J)$ là tập không điểm của mọi dạng trong $J$. Một **đa tạp xạ ảnh** trong $\mathbb{P}^n$ là một tập có dạng $V(T)$. Một **siêu mặt xạ ảnh** là một tập $V(F)$ với một dạng $F$ có bậc ít nhất $1$, khác $0$. Với một tập $X \subseteq \mathbb{P}^n$ cho
$$ I(X) = \{ f \in S : f(a) = 0 \text{ với mọi } a \ne 0 \text{ trong } k^{n + 1} \text{ với } [a] \in X \} . $$
:::

::: lean def:pvar-variety
:::

Nếu $J$ là iđêan sinh bởi $T$ thì $V(T) = V(J)$, như trong A4. Theo định lý cơ sở (A4, @cor:noeth-polynomials) chỉ cần hữu hạn dạng là đủ. Với $n = 2$ và một dạng bậc $1$, $2$ hoặc $3$, siêu mặt $V(F)$ là một đường thẳng, một *đường conic* hoặc một *đường cong bậc ba*. Một siêu mặt $V(Q)$ bậc $2$ là một *mặt bậc hai*. Một đa tạp có thể khả quy, như trong @def:avar-irreducible, và ta viết “bất khả quy” khi ta cần điều đó.

Tập $I(X)$ là một iđêan, và nó là thuần nhất. Điều này dùng việc $k$ là vô hạn: @exr:pvar-ideal-homogeneous cho chứng minh và một ví dụ trên $\mathbb{F}_2$ mà ở đó điều này sai. Vậy $I(X)$ được sinh bởi các dạng triệt tiêu trên $X$.

::: example ex:pvar-point-ideal (Iđêan của một điểm)
Cho $p = [2 : 4 : 1]$ trong $\mathbb{P}^2$. Các dạng tuyến tính $x - 2z$ và $y - 4z$ triệt tiêu tại $p$, và chúng không có không điểm chung nào khác, vì $x = 2z$ và $y = 4z$ cho $[2z : 4z : z]$. Một dạng $F$ bậc $d$ bằng $cz^d$ modulo hai dạng này, và $F(p) = c$. Vậy $I(p) = (x - 2z, \, y - 4z)$.
:::

## Nón afin

Một iđêan thuần nhất có hai tập không điểm, một trong $\mathbb{P}^n$ và một trong $\mathbb{A}^{n + 1}$. Với tập thứ hai ta viết $V_{\mathrm{aff}}(J)$. Nó là một hợp của các đường thẳng đi qua $0$, như trong @fig:pvar-cone.

::: definition def:pvar-cone (Nón afin)
Cho $X$ là một đa tạp xạ ảnh trong $\mathbb{P}^n$. Ta gọi là **nón afin trên một đa tạp xạ ảnh** $X$ tập
$$ C(X) = \{ 0 \} \cup \{ a \in \mathbb{A}^{n + 1} : a \ne 0 \text{ và } [a] \in X \} . $$
:::

::: lean def:pvar-cone
:::

::: figure fig:pvar-cone {fig=g7-pvar-cone width=0.72}
Đường cong $y^2 = x^3 - x$ trong mặt phẳng $z = 1$ và các đường thẳng nối các điểm của nó với $0$. Cùng với đường thẳng $x = z = 0$, là điểm ở vô cực của đường cong, chúng tạo thành nón afin $y^2z = x^3 - xz^2$. Hình vẽ dừng ở độ cao $z = 1$ và cho thấy một nửa của các đường thẳng.
:::

Các nón biến một câu hỏi về $\mathbb{P}^n$ thành một câu hỏi về $\mathbb{A}^{n + 1}$, mà @thm:avar-dictionary có thể trả lời.

::: proposition prop:pvar-cone (Iđêan và nón) {lean="none: the cone of V(J) and the ideal of a cone need the homogeneous parts of the elements of a homogeneous ideal, which Mathlib does not connect with zero sets in k^(n + 1)"}
1. Nếu $J \ne S$ là một iđêan thuần nhất thì $V_{\mathrm{aff}}(J) = C(V(J))$.
2. Nếu $X$ là một đa tạp xạ ảnh khác rỗng thì $I(X)$ là iđêan của đa tạp afin $C(X)$.
:::

::: proof
1. Một hằng số khác không trong $J$ cho $J = S$. Vậy mọi phần tử của $J$ có hạng tử tự do $0$, vì $J$ là thuần nhất, và $0 \in V_{\mathrm{aff}}(J)$. Với $a \ne 0$, mọi phần tử của $J$ triệt tiêu tại $a$ khi và chỉ khi mọi dạng trong $J$ triệt tiêu tại đó, nghĩa là $[a] \in V(J)$.
2. Cho $J$ là iđêan của một tập các dạng xác định $X$. Vì $X \ne \emptyset$, $J \ne S$, và theo phần 1 $C(X)$ là một đa tạp afin. Các đa thức trong $I(X)$ là các đa thức triệt tiêu trên $C(X)$ bỏ đi $0$. Ta phải thấy rằng chúng cũng triệt tiêu tại $0$. Cho $f \in I(X)$. Vì $I(X)$ là thuần nhất, nó chứa hạng tử tự do của $f$. Một hằng số triệt tiêu tại một điểm của $X$ thì bằng $0$, và $X$ có một điểm. Vậy $f(0) = 0$.
:::

## Tôpô

::: definition def:pvar-topology (Tôpô Zariski trên không gian xạ ảnh)
Các tập đóng của $\mathbb{P}^n$ là các đa tạp xạ ảnh. Một đa tạp xạ ảnh mang tôpô của một tập con của $\mathbb{P}^n$.
:::

::: lean def:pvar-topology
:::

Các tập này thỏa mãn các quy tắc cho các tập đóng. Ta có $V(1) = \emptyset$ và $V(0) = \mathbb{P}^n$. Một không điểm chung của các dạng trong $J_1$ và trong $J_2$ là một không điểm của $J_1 + J_2$, và điều này đúng với mọi họ iđêan. Và $V(J_1) \cup V(J_2) = V(J_1J_2)$, với chứng minh của A4, @prop:noeth-variety-operations. Một dãy giảm các tập đóng cho một dãy tăng các iđêan $I(X)$, và $X = V(I(X))$, vì $X = V(T)$ với $T \subseteq I(X)$. Vậy dãy đó dừng. Do đó $\mathbb{P}^n$ là một không gian Noether, và mỗi đa tạp xạ ảnh là hợp của hữu hạn thành phần bất khả quy (A7, @thm:prsp-components). Theo @exr:pvar-irreducible-cone, một $X$ khác rỗng là bất khả quy khi và chỉ khi $C(X)$ là bất khả quy, và khi và chỉ khi $I(X)$ là một iđêan nguyên tố.

Mỗi mảnh $U_i$ bây giờ có hai tôpô: tôpô của một tập con của $\mathbb{P}^n$, và tôpô của $\mathbb{A}^n$ qua $\varphi_i$. Chúng là một.

::: proposition prop:pvar-pieces (Các mảnh là các không gian afin) {lean="none: Mathlib has no proof that the standard affine pieces of P^n are open in the Zariski topology and homeomorphic to k^n"}
Mảnh afin chuẩn $U_i$ là mở trong $\mathbb{P}^n$, và $\varphi_i : U_i \to \mathbb{A}^n$ là một đồng phôi đối với các tôpô Zariski.
:::

::: proof
Phần bù của $U_i$ là $V(x_i)$, nên $U_i$ là mở. Để ký hiệu được gọn ta cho $i = 0$, và viết $u = (u_1, \dots, u_n)$ cho các tọa độ của $\mathbb{A}^n$. Với một dạng $F$ bậc $d$ đặt $f(u) = F(1, u_1, \dots, u_n)$. Theo @eq:pvar-scaling, $F(a) = a_0^d f(a_1/a_0, \dots, a_n/a_0)$ khi $a_0 \ne 0$. Vậy với $p \in U_0$ ta có $F(p) = 0$ khi và chỉ khi $f(\varphi_0(p)) = 0$. Một tập đóng của $U_0$ là $V(T) \cap U_0$ với một tập $T$ các dạng, và $\varphi_0$ đưa nó đến các không điểm chung của các đa thức $F(1, u)$ với $F \in T$. Tập này đóng trong $\mathbb{A}^n$.

Ngược lại cho $Y \subseteq \mathbb{A}^n$ là tập không điểm của các đa thức $f$ theo $u_1, \dots, u_n$. Nếu $f \ne 0$ có bậc $d$ thì $F = x_0^d f(x_1/x_0, \dots, x_n/x_0)$ là một dạng bậc $d$ với $F(1, u) = f(u)$. Theo phần thứ nhất $\varphi_0^{-1}(Y)$ là tập không điểm chung của các dạng $F$ này trong $U_0$, nên nó đóng trong $U_0$.
:::

Vậy một tập con $X$ của $\mathbb{P}^n$ là đóng khi và chỉ khi mỗi $X \cap U_i$ là đóng trong $U_i \cong \mathbb{A}^n$, vì các $U_i$ là một phủ mở. Để nghiên cứu $X$ gần một điểm ta chọn một mảnh chứa điểm đó và làm việc với một đa tạp afin.

::: check chk:pvar-varieties
1. Trong các iđêan $(x + y^2, \, y^2)$ và $(x + y^2)$ của $k[x, y]$, iđêan nào là thuần nhất?
2. Mô tả nón afin trên một tập ba điểm trong $\mathbb{P}^1$.
3. Số chiều của không gian các dạng bậc $3$ theo ba biến là bao nhiêu?
:::
