---
title: "Cắt bằng một siêu mặt"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/04-vdim-cutting.md
source_hash: "bce11e53"
translator: agent
reviewed_by: ""
---

## Một phương trình

Cắt mặt cầu $x^2 + y^2 + z^2 = 1$ bằng một mặt phẳng, bằng một mặt bậc $2$ và bằng một mặt bậc $3$. Mỗi lần ta được các đường cong (@fig:vdim-cut). Bậc làm thay đổi hình dạng và số lượng các đường cong, nhưng không làm thay đổi số chiều.

::: figure fig:vdim-cut {fig=g7-vdim-cut width=0.95}
Mặt cầu $x^2 + y^2 + z^2 = 1$ bị cắt bởi các mặt bậc $1$, $2$ và $3$: $z = \tfrac{3}{10}$, $z^2 = \tfrac14$ và $4z^3 - 3z = \tfrac12(4x^3 - 3x)$. Trong một hình thực mặt phẳng $z = 2$ không gặp mặt cầu. Trên $\mathbb{C}$ nó cắt ra từ mặt cầu đường cong $x^2 + y^2 = -3$.
:::

::: theorem thm:vdim-hypersurface (Cắt bằng một siêu mặt) {lean="none: Mathlib has Krull's principal ideal theorem, but not its form for the components of V(f) in an irreducible variety with their dimension r - 1"}
1. Cho $X$ là một đa tạp tựa xạ ảnh bất khả quy có số chiều $r$ và $f \in \mathcal{O}_X(X)$ với $f \ne 0$. Khi đó mỗi thành phần của $V(f) = \{ p \in X : f(p) = 0 \}$ có số chiều $r - 1$. Nếu $X$ là afin thì $V(f)$ chỉ rỗng khi $f$ là một phần tử khả nghịch của $k[X]$.
2. Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh bất khả quy có số chiều $r$, và cho $F$ là một dạng có bậc ít nhất $1$ không triệt tiêu trên toàn bộ $X$. Nếu $r \ge 1$ thì $X \cap V(F)$ khác rỗng và có số chiều thuần $r - 1$. Nếu $r = 0$ thì nó rỗng.
:::

::: proof
*Phần 1.* Cho $W$ là một thành phần của $V(f)$, và chọn một tập mở afin $U$ gặp $W$. Khi đó $W \cap U$ là một thành phần của $V(f) \cap U$ theo @eq:vdim-open-chains, và nó có cùng số chiều với $W$. Vì $U$ trù mật trong $X$, hàm $f$ khác $0$ trên $U$ (@lem:mrat-continuous). Vậy cho $X = U$ là afin. Thành phần $W$ thuộc về một iđêan nguyên tố $\mathfrak{p}$ của miền nguyên $k[X]$, tối tiểu trên $(f)$. Ở đây $f$ khác $0$ và không khả nghịch. Theo định lý iđêan chính Krull độ cao của $\mathfrak{p}$ là $1$ (A7, @prop:kpit-principal-prime). Mà $\operatorname{ht} \mathfrak{p} + \dim k[X]/\mathfrak{p} = \dim k[X]$ (A7, @prop:nlst-catenary), nên $\dim W = r - 1$. Khẳng định cuối cùng là Nullstellensatz: nếu $V(f) = \emptyset$ thì $f$ không nằm trong iđêan tối đại nào.

*Phần 2, số chiều.* Cho $W$ là một thành phần của $X \cap V(F)$ và $x_j$ là một tọa độ khác $0$ trên $W$. Trên $X \setminus V(x_j)$ hàm $F/x_j^{\deg F}$ là chính quy và khác $0$, và tập không điểm của nó là $(X \cap V(F)) \setminus V(x_j)$. Theo phần 1 ta được $\dim W = r - 1$.

*Phần 2, khác rỗng.* Nón $C(X) \subseteq \mathbb{A}^{n + 1}$ bất khả quy, và số chiều của nó là $r + 1$ (@lem:vdim-cone). Đa thức $F$ là một hàm trên $C(X)$ triệt tiêu tại gốc tọa độ, nhưng không triệt tiêu ở mọi nơi. Cho $W$ là một thành phần của tập không điểm của nó chứa gốc tọa độ. Theo phần 1 số chiều của nó là $r$. Nếu $r \ge 1$ thì $W$ có một điểm khác gốc tọa độ, và điểm này cho một điểm của $X \cap V(F)$. Nếu $r = 0$ thì $X$ là một điểm, và $F$ khác $0$ ở đó.
:::

Chứng minh của phần 1 cần đến việc mọi xích tối đại gồm các iđêan nguyên tố trong $k[X]$ có cùng độ dài. Định lý iđêan chính nói rằng $W$ *lớn* nhất có thể bên dưới $X$. Chỉ có độ dài bằng nhau của các xích mới biến điều này thành con số $\dim W$.

::: corollary cor:vdim-many-equations (Nhiều phương trình) {lean="none: Mathlib has the height bound of Krull, but not its form for the components of V(f_1, ..., f_m) in an irreducible variety"}
Cho $X$ bất khả quy có số chiều $r$.

1. Nếu $X$ là tựa xạ ảnh và $f_1, \dots, f_m \in \mathcal{O}_X(X)$ thì mọi thành phần của $V(f_1, \dots, f_m) \subseteq X$ có số chiều ít nhất là $r - m$.
2. Nếu $X \subseteq \mathbb{P}^n$ là xạ ảnh và $F_1, \dots, F_m$ là các dạng có bậc ít nhất $1$ thì mọi thành phần của $X \cap V(F_1, \dots, F_m)$ có số chiều ít nhất là $r - m$. Nếu $m \le r$ thì tập này khác rỗng.
:::

::: proof
Quy nạp theo $m$, không có gì phải chứng minh với $m = 0$. Cho $W$ là một thành phần của tập không điểm chung của $m$ phương trình. Nó nằm trong một thành phần $W'$ của tập không điểm của $m - 1$ phương trình đầu, và $\dim W' \ge r - m + 1$. Khi đó $W$ là một thành phần của tập không điểm của phương trình cuối trên $W'$. Vậy $W = W'$, hoặc $\dim W = \dim W' - 1$ theo @thm:vdim-hypersurface. Đây là cận trong cả hai phần. Nếu $X$ là xạ ảnh và $m \le r$ thì có một $W'$ theo quy nạp, và $\dim W' \ge 1$. Vậy dạng cuối cùng có một không điểm trên $W'$.
:::

Với $X = \mathbb{P}^n$ điều này nói rằng $n$ dạng có bậc dương theo $n + 1$ biến luôn có một không điểm chung khác $0$. Chẳng hạn hai đường cong $V(F)$ và $V(G)$ trong $\mathbb{P}^2$ luôn gặp nhau. Nó cũng cho một cận dưới cho số các phương trình: một đường cong trong $\mathbb{P}^3$ hoặc trong $\mathbb{A}^3$ cần ít nhất hai phương trình.

## Hai đa tạp con

Trong đại số tuyến tính hai không gian con có số chiều $r$ và $s$ trong $k^n$ gặp nhau theo số chiều ít nhất là $r + s - n$. Với các đa tạp, cận này vẫn đúng. Một mẹo thay cặp $X$, $Y$ bằng một đa tạp: giao $X \cap Y$ cũng là giao của $X \times Y$ với đường chéo. @fig:vdim-diagonal cho thấy điều này với các tập hữu hạn trên một đường thẳng.

::: figure fig:vdim-diagonal {fig=g7-vdim-diagonal width=0.55}
Hai tập con hữu hạn của một đường thẳng, được vẽ như các tập con $X$ và $Y$ của hai trục. Các điểm của $X \times Y$ trên đường chéo thuộc về các điểm của $X \cap Y$.
:::

::: theorem thm:vdim-intersection (Số chiều của một giao) {lean="none: Mathlib has no reduction to the diagonal for varieties and no dimension of a product, so the dimension of an intersection has no statement there"}
Cho $X$ và $Y$ là các tập con đóng bất khả quy của $\mathbb{A}^n$, hoặc của $\mathbb{P}^n$, với $\dim X = r$ và $\dim Y = s$.

1. Mọi thành phần của $X \cap Y$ có số chiều ít nhất là $r + s - n$.
2. Trong $\mathbb{P}^n$, nếu $r + s \ge n$ thì $X \cap Y$ khác rỗng.
:::

::: proof
*Phần 1 trong $\mathbb{A}^n$.* Ánh xạ $p \mapsto (p, p)$ là một đẳng cấu từ $X \cap Y$ đến tập con của $X \times Y \subseteq \mathbb{A}^{2n}$ với $n$ phương trình $x_1 - y_1 = 0, \dots, x_n - y_n = 0$. Theo @prop:vdim-product đa tạp $X \times Y$ bất khả quy có số chiều $r + s$. Vậy khẳng định này là @cor:vdim-many-equations.

*Phần 1 trong $\mathbb{P}^n$.* Một thành phần $W$ của $X \cap Y$ gặp một $U_j \cong \mathbb{A}^n$ nào đó. Ở đó $W \cap U_j$ là một thành phần của giao của $X \cap U_j$ và $Y \cap U_j$. Hai tập này bất khả quy và đóng trong $U_j$, có các số chiều $r$ và $s$.

*Phần 2.* Các nón $C(X)$ và $C(Y)$ trong $\mathbb{A}^{n + 1}$ bất khả quy có các số chiều $r + 1$ và $s + 1$, và cả hai chứa gốc tọa độ. Theo phần 1 một thành phần của $C(X) \cap C(Y)$ chứa gốc tọa độ có số chiều ít nhất là $(r + 1) + (s + 1) - (n + 1) \ge 1$. Vậy nó chứa một điểm khác, và điểm này cho một điểm của $X \cap Y$.
:::

::: pitfall pit:vdim-ambient (Không gian bao quanh có ý nghĩa)
Phần 2 không đúng trong $\mathbb{A}^n$: hãy nghĩ đến các đường thẳng song song. Nó cũng không đúng nếu ta thay $\mathbb{P}^2$ bằng mặt $\mathbb{P}^1 \times \mathbb{P}^1$, ở đó các đường thẳng $\{ p \} \times \mathbb{P}^1$ và $\{ q \} \times \mathbb{P}^1$ rời nhau với $p \ne q$. Vậy $\mathbb{P}^1 \times \mathbb{P}^1$ không đẳng cấu với $\mathbb{P}^2$. Ngay cả phần 1 cũng có thể sai trong một đa tạp có một điểm xấu (@exr:vdim-two-surfaces).
:::

Cận này không phải lúc nào cũng là một đẳng thức. Hai mặt phẳng $z = 0$ và $w = 0$ trong $\mathbb{P}^3$ gặp nhau theo một đường thẳng, đúng như cận nói. Nếu $Y = X$ thì số chiều của $X \cap Y$ là $r$, và cận chỉ cho $2r - n$.

::: check chk:vdim-cutting
1. Cho $X = V(xy) \subseteq \mathbb{A}^2$ và $f = x$. Số chiều của $V(f) \subseteq X$ là gì? Giả thiết nào của @thm:vdim-hypersurface không đúng?
2. Cho $X$ là bất khả quy, xạ ảnh và có số chiều $2$, và cho $F$ và $G$ là các dạng có bậc dương. $X \cap V(F, G)$ có thể rỗng không? Nó có thể là một đường cong không?
3. Hai mặt bất khả quy trong $\mathbb{P}^4$ có một điểm chung. Đó có thể là điểm chung duy nhất của chúng không? Hai mặt bất khả quy trong $\mathbb{P}^3$ có thể chỉ có một điểm chung không?
:::
