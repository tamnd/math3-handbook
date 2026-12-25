---
title: "Các thành phần"
source: content/G7-algebraic-varieties/01-affine-varieties/04-avar-components.md
source_hash: "29084128"
translator: agent
reviewed_by: ""
---

Các phương trình $xz = 0$ và $yz = 0$ trong $\mathbb{A}^3$ đúng khi $z = 0$, và cũng đúng khi $x = y = 0$. Vậy $V(xz, yz)$ là một mặt phẳng cùng với một đường thẳng, vuông góc với mặt phẳng trong hình vẽ thực (@fig:avar-components). Hai phương trình trong không gian không nhất thiết cho một đường cong, và một đa tạp có thể có các mảnh với số chiều khác nhau.

::: figure fig:avar-components {fig=g7-avar-components width=0.62}
Đa tạp $V(xz, yz)$ trong không gian. Các thành phần bất khả quy của nó là mặt phẳng $z = 0$ và đường thẳng $x = y = 0$, cắt nhau tại gốc tọa độ.
:::

## Phân tích thành các thành phần

Mọi đa tạp $X$ là một không gian tôpô Noether (@sec:avar-topology). Vậy A7, @thm:prsp-components áp dụng được: $X$ có hữu hạn thành phần bất khả quy $X_1, \dots, X_r$, và
$$ X = X_1 \cup \dots \cup X_r . $$ {#eq:avar-components}
Chúng là các tập con đóng bất khả quy tối đại của $X$. Cùng định lý đó cho một phép thử. Nếu $X$ được viết thành một hợp hữu hạn các tập đóng bất khả quy và không tập nào nằm trong một tập khác, thì các tập này là các thành phần.

Trong từ điển của @thm:avar-dictionary, các tập bất khả quy lớn hơn ứng với các iđêan nguyên tố nhỏ hơn. Vậy các thành phần của $X$ là các tập $V(\mathfrak{p})$ với $\mathfrak{p}$ là các iđêan nguyên tố tối tiểu của $k[X]$. Một đa thức triệt tiêu trên $X$ khi và chỉ khi nó triệt tiêu trên mỗi thành phần, nên
$$ I(X) = I(X_1) \cap \dots \cap I(X_r) . $$ {#eq:avar-components-ideal}

::: example ex:avar-plane-line (Một mặt phẳng và một đường thẳng)
Cho $X = V(xz, yz)$. Một điểm của $\mathbb{A}^3$ nằm trên $X$ khi và chỉ khi $z = 0$ hoặc $x = y = 0$, nên $X = V(z) \cup V(x, y)$. Các iđêan $(z)$ và $(x, y)$ của $k[x, y, z]$ là nguyên tố, vì các vành thương là $k[x, y]$ và $k[z]$. Vậy cả hai tập là bất khả quy theo @thm:avar-dictionary, và không tập nào chứa tập kia. Chúng là hai thành phần của $X$.

Iđêan của $X$ là $(z) \cap (x, y)$ theo @eq:avar-components-ideal. Cho $f = zg$ nằm trong $(x, y)$. Iđêan này là nguyên tố và không chứa $z$, nên $g \in (x, y)$, và $f \in (xz, yz)$. Do đó $I(X) = (xz, yz)$, và hai phương trình ban đầu sinh ra toàn bộ iđêan. Trong $k[X]$ tích của hai hàm khác không $x$ và $z$ là $0$: hàm thứ nhất triệt tiêu trên đường thẳng, và hàm thứ hai triệt tiêu trên mặt phẳng.
:::

## Các siêu mặt

::: definition def:avar-hypersurface (Siêu mặt afin)
Một **siêu mặt afin** trong $\mathbb{A}^n$ là một đa tạp $V(f)$ với một đa thức $f \in k[x_1, \dots, x_n]$ khác hằng số. Với $n = 2$ nó được gọi là một đường cong phẳng afin, và với $n = 3$ là một mặt trong $\mathbb{A}^3$.
:::

::: lean def:avar-hypersurface
:::

Vành $k[x_1, \dots, x_n]$ là một miền phân tích duy nhất (A4, @cor:pring-z-ufd). Vậy $f = c\,f_1^{e_1} \cdots f_r^{e_r}$ với một hằng số $c \neq 0$, các số mũ $e_i \geq 1$, và các đa thức bất khả quy $f_i$, trong đó không có hai đa thức nào chỉ khác nhau một thừa số hằng số.

::: proposition prop:avar-hypersurface (Các thành phần của một siêu mặt) {lean="none: the components of a hypersurface from the factorization of f need the Nullstellensatz for principal ideals and unique factorization in k[x_1, ..., x_n], which Mathlib does not combine"}
Cho $f = c\,f_1^{e_1} \cdots f_r^{e_r}$ như trên.

1. Các thành phần của $V(f)$ là $V(f_1), \dots, V(f_r)$. Chúng khác nhau từng đôi một, và $I(V(f_i)) = (f_i)$.
2. $I(V(f)) = (f_1f_2 \cdots f_r)$.
3. Hai đa thức khác hằng số xác định cùng một siêu mặt khi và chỉ khi chúng có cùng các nhân tử bất khả quy, sai khác các hằng số. Nói riêng, một siêu mặt bất khả quy $V(f)$ xác định $f$ sai khác một thừa số hằng số và một số mũ.
:::

::: proof
1. Một tích bằng $0$ tại một điểm khi và chỉ khi một nhân tử bằng không tại đó, nên $V(f) = V(f_1) \cup \dots \cup V(f_r)$. Trong một miền phân tích duy nhất, một phần tử bất khả quy sinh ra một iđêan nguyên tố. Vậy $(f_i)$ là nguyên tố, do đó là iđêan căn, và @thm:avar-dictionary cho thấy $V(f_i)$ là bất khả quy với iđêan $(f_i)$. Nếu $V(f_i) \subseteq V(f_j)$ thì $(f_j) \subseteq (f_i)$, nên $f_i$ là ước của $f_j$. Vì cả hai là bất khả quy, chúng khác nhau một thừa số hằng số, và $i = j$. Vậy các $V(f_i)$ là các thành phần.
2. Theo @eq:avar-components-ideal iđêan này là $(f_1) \cap \dots \cap (f_r)$. Một đa thức chia hết cho mọi $f_i$ khi và chỉ khi nó chia hết cho tích của chúng, vì các $f_i$ là các phần tử bất khả quy khác nhau.
3. Theo phần 1 tập $V(f)$ xác định các iđêan $(f_i)$, nên nó xác định các $f_i$ sai khác các hằng số. Ngược lại, các $f_i$ xác định $V(f)$.
:::

Mệnh đề này không còn đúng trên $\mathbb{R}$: ở đó $x^2 + y^2$ là bất khả quy, và tập không điểm của nó là một điểm (@sec:avar-computing).

Ví dụ, $x^4 - y^4 = (x - y)(x + y)(x^2 + y^2)$ xác định bốn đường thẳng trong $\mathbb{A}^2$ trên $\mathbb{C}$, vì $x^2 + y^2 = (x + iy)(x - iy)$. Với đặc số $2$ ta có $x^4 - y^4 = (x - y)^4$, và chỉ có một đường thẳng.

::: check chk:avar-components
1. Tìm các thành phần của $V(x^2y^3 - x^2y^2) \subseteq \mathbb{A}^2$, và iđêan của đa tạp này.
2. Tìm các thành phần của $V(xy - x, \; y^2 - y) \subseteq \mathbb{A}^2$.
3. Cho $f$ và $g$ là các đa thức bất khả quy trong $k[x, y]$ với $g \notin (f)$. Tập $V(f) \cap V(g)$ có thể lớn đến đâu?
:::
