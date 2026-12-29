---
title: "Dàn các tập dưới"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/02-brk-down-sets.md
source_hash: "c6647fa9"
translator: agent
reviewed_by: ""
---

Chương 2 đã dùng các tập dưới của một tập sắp thứ tự làm các ô của một bảng (@sec:lnx-counting). Nhắc lại rằng một tập con $D$ của một tập sắp thứ tự $P$ là một tập dưới khi từ $x \le y$ và $y \in D$ suy ra $x \in D$, và $\mathord{\downarrow} x = \{y \in P : y \le x\}$ là tập dưới chính của $x$ (@sec:lnx-forests). Mục này đặt mọi tập dưới của $P$ vào một dàn, rồi tìm các xích tối đại và các phần tử bất khả quy đối với hội của dàn đó.

::: definition def:brk-down-sets (Dàn các tập dưới) {lean="none: Mathlib has the down-sets as `LowerSet`, with the instance `LowerSet.completelyDistribLattice`; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. **Dàn các tập dưới** $J(P)$ là tập gồm mọi tập dưới của $P$, sắp theo quan hệ bao hàm.
:::

Tên $J(P)$ là tên trong [@stanley2012, Section 3.4]. Một số sách viết $J(L)$ cho tập các phần tử bất khả quy đối với hội của một dàn $L$ (@def:dml-join-irreducible). Như ở Chương 4, ở đây tập đó là $\operatorname{Irr}(L)$.

## Dàn và hạng của nó

Cho $D$ và $E$ là các tập dưới của $P$. Nếu $x \le y$ và $y \in D \cup E$, thì $y$ thuộc $D$ hoặc thuộc $E$, và $x$ cũng vậy. Nếu $y \in D \cap E$, thì $x$ thuộc cả hai tập. Vậy $D \cup E$ và $D \cap E$ cũng là các tập dưới. Chúng là cận trên nhỏ nhất và cận dưới lớn nhất của $D$ và $E$ theo thứ tự bao hàm. Vậy $J(P)$ là một dàn, với $D \vee E = D \cup E$ và $D \wedge E = D \cap E$, phần tử nhỏ nhất $\hat{0} = \varnothing$ và phần tử lớn nhất $\hat{1} = P$. Nó là một [[sublattice|dàn con]] của dàn gồm mọi tập con của $P$, một bản sao của [[boolean-lattice|dàn Boole]] $B_n$ với $n = \lvert P \rvert$. Một dàn con của một dàn phân phối là dàn phân phối (@exr:dml-sublattice). Vậy $J(P)$ là một [[distributive-lattice|dàn phân phối]].

Với tập sắp thứ tự rỗng, $J(\varnothing) = \{\varnothing\}$ có một phần tử. Với một tập sắp thứ tự có một phần tử $x$, $J(P) = \{\varnothing, \{x\}\}$ là một xích có hai phần tử.

Bây giờ cho $D \subsetneq E$ là các tập dưới, và cho $x$ là một phần tử tối tiểu của tập khác rỗng $E \setminus D$. Khi đó $D \cup \{x\}$ là một tập dưới. Thật vậy, cho $y < x$. Khi đó $y \in E$, vì $E$ là một tập dưới, và $y \notin E \setminus D$, vì $x$ là tối tiểu trong tập đó. Vậy $y \in D$. Do đó $D \subsetneq D \cup \{x\} \subseteq E$. Nếu $E$ phủ $D$, thì điều này buộc $E = D \cup \{x\}$. Vậy mỗi quan hệ phủ trong $J(P)$ thêm đúng một phần tử:
$$ D \lessdot E \quad \Longrightarrow \quad \lvert E \rvert = \lvert D \rvert + 1 . $$ {#eq:brk-cover}
Một xích tối đại của một dàn hữu hạn chứa $\hat{0}$ và $\hat{1}$, và mỗi phần tử của xích phủ phần tử đứng trước nó, vì nếu không thì có thể chèn thêm một phần tử vào xích. Vậy một xích tối đại của $J(P)$ đi từ $\varnothing$ tới $P$ theo các bước một phần tử, và nó có độ dài $\lvert P \rvert$. Theo cách nói của @def:mob-graded, $J(P)$ là [[graded-poset|phân bậc]] với hạng $\lvert P \rvert$, và hạng của một tập dưới $D$ là $\lvert D \rvert$.

::: example ex:brk-two-one (Các tập dưới của $2 + 1$)
Cho $P = 2 + 1$, với $a < b$ và $c$ không so sánh được với cả hai phần tử đó. Một tập dưới chứa $b$ thì chứa $a$. Vậy các tập dưới là
$$ \varnothing, \quad \{a\}, \quad \{c\}, \quad \{a, b\}, \quad \{a, c\}, \quad \{a, b, c\} , $$
tức là sáu trong tám tập con. @fig:brk-down-sets vẽ $J(2 + 1)$. Các hạng của nó là $0, 1, 1, 2, 2, 3$. Nó là tích của một xích có ba phần tử và một xích có hai phần tử, tức là tích của các tập dưới của xích $a < b$ và các tập dưới của $\{c\}$.
:::

::: figure fig:brk-down-sets {fig=d13-brk-down-sets width=0.7}
Bên trái: tập sắp thứ tự $2 + 1$, với $a < b$ và $c$ đứng riêng. Bên phải: dàn các tập dưới $J(2 + 1)$ của nó, với $\varnothing$ ở dưới cùng. Một đoạn thẳng đi lên từ một tập dưới $D$ tới một tập dưới $E$ khi $E$ là $D$ thêm một phần tử. Ba xích tối đại từ $\varnothing$ tới $\{a, b, c\}$ thêm các phần tử theo các thứ tự $a \, b \, c$, $a \, c \, b$ và $c \, a \, b$.
:::

## Các xích tối đại

Chú thích của @fig:brk-down-sets liệt kê ba thứ tự. Đó là ba [[linear-extension|mở rộng tuyến tính]] của $2 + 1$ từ Chương 2. Điều này đúng với mọi tập sắp thứ tự hữu hạn.

::: proposition prop:brk-maximal-chains (Các xích tối đại là các mở rộng tuyến tính) {lean="none: planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn có $n \ge 0$ phần tử. Cho mỗi xích tối đại $\varnothing = D_0 \subsetneq D_1 \subsetneq \dots \subsetneq D_n = P$ của $J(P)$ tương ứng với danh sách $x_1, \dots, x_n$, trong đó $x_i$ là phần tử của $D_i \setminus D_{i-1}$. Ánh xạ này là một song ánh từ tập các xích tối đại của $J(P)$ lên tập các mở rộng tuyến tính của $P$. Vậy $J(P)$ có đúng $e(P)$ xích tối đại.
:::

::: proof
Theo @eq:brk-cover, mỗi bước $D_{i-1} \subsetneq D_i$ thêm một phần tử $x_i$, nên danh sách $x_1, \dots, x_n$ chứa mỗi phần tử của $P$ đúng một lần. Cho $x_j < x_i$. Vì $x_i \in D_i$ và $D_i$ là một tập dưới, nên $x_j \in D_i$. Vậy $x_j$ được thêm ở một bước $j \le i$, và $j \ne i$, vì $x_j \ne x_i$. Vậy $j < i$, và danh sách là một mở rộng tuyến tính (@def:lnx-extension).

Ngược lại, cho $x_1, \dots, x_n$ là một mở rộng tuyến tính, và đặt $D_i = \{x_1, \dots, x_i\}$. Theo @prop:lnx-last, mỗi đoạn đầu $D_i$ là một tập dưới. Mỗi $D_i$ có nhiều hơn $D_{i-1}$ một phần tử, nên xích $D_0 \subsetneq \dots \subsetneq D_n$ có độ dài $n$, và nó tối đại vì $J(P)$ phân bậc với hạng $n$. Hai ánh xạ là ngược của nhau: một xích cho danh sách các phần tử được thêm vào, và danh sách cho lại xích các đoạn đầu của nó.

Với $n = 0$, xích tối đại duy nhất là $\{\varnothing\}$, và danh sách rỗng là mở rộng tuyến tính duy nhất, nên khẳng định khớp với $e(\varnothing) = 1$.
:::

## Các phần tử bất khả quy đối với hội

Trong @fig:brk-down-sets, các phần tử bất khả quy đối với hội của $J(2 + 1)$ là $\{a\}$, $\{c\}$ và $\{a, b\}$. Theo @prop:dml-irreducible-join, chúng là các phần tử phủ đúng một phần tử. Chúng là các tập dưới chính $\mathord{\downarrow} a$, $\mathord{\downarrow} c$ và $\mathord{\downarrow} b$. Tập dưới $\{a, c\}$ không bất khả quy đối với hội, vì nó bằng $\{a\} \cup \{c\}$.

::: proposition prop:brk-principal (Các tập dưới bất khả quy đối với hội là các tập dưới chính) {lean="none: Mathlib has this as `LowerSet.supIrred_iff_of_finite`; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Một tập dưới $D$ là một phần tử bất khả quy đối với hội của $J(P)$ khi và chỉ khi $D = \mathord{\downarrow} x$ với một $x \in P$ nào đó. Khi đó phần tử $x$ là duy nhất, và $x \le y$ khi và chỉ khi $\mathord{\downarrow} x \subseteq \mathord{\downarrow} y$. Vậy $x \mapsto \mathord{\downarrow} x$ là một phép đẳng cấu tập sắp thứ tự từ $P$ lên tập các phần tử bất khả quy đối với hội của $J(P)$, sắp theo quan hệ bao hàm.
:::

::: proof
Trước hết, $\mathord{\downarrow} x$ bất khả quy đối với hội. Nó không phải là $\hat{0} = \varnothing$, vì nó chứa $x$. Giả sử $\mathord{\downarrow} x = D \cup E$ với các tập dưới $D$ và $E$. Khi đó, chẳng hạn, $x \in D$. Vì $D$ là một tập dưới, nên $\mathord{\downarrow} x \subseteq D$, và $D \subseteq \mathord{\downarrow} x$. Vậy $D = \mathord{\downarrow} x$.

Ngược lại, cho $D$ là một tập dưới bất khả quy đối với hội. Khi đó $D \ne \varnothing$, vì $\hat{0}$ không bất khả quy đối với hội. Gọi $M$ là tập các phần tử tối đại của $D$. Mỗi phần tử của tập hữu hạn $D$ nằm dưới một phần tử nào đó của $M$, nên $D$ là hợp của các tập $\mathord{\downarrow} m$ với $m \in M$. Nếu $M$ có một phần tử $m$, thì $D = \mathord{\downarrow} m$. Giả sử $M$ có từ hai phần tử trở lên, và lấy $m \in M$. Khi đó $D \setminus \{m\}$ là một tập dưới, vì $m$ là tối đại trong $D$. Ta được $D = \mathord{\downarrow} m \cup (D \setminus \{m\})$. Ở đây $\mathord{\downarrow} m \ne D$, vì một phần tử tối đại khác của $D$ không nằm dưới $m$, và $D \setminus \{m\} \ne D$. Vậy $D$ không bất khả quy đối với hội, mâu thuẫn.

Nếu $x \le y$, thì $\mathord{\downarrow} x \subseteq \mathord{\downarrow} y$. Nếu $\mathord{\downarrow} x \subseteq \mathord{\downarrow} y$, thì $x \in \mathord{\downarrow} y$, nên $x \le y$. Nói riêng, $\mathord{\downarrow} x = \mathord{\downarrow} y$ cho $x = y$, nên $x$ là duy nhất. Một song ánh bảo toàn thứ tự theo cả hai chiều là một phép đẳng cấu tập sắp thứ tự.
:::

Chứng minh này cũng cho thấy @prop:dml-irreducible-join trông như thế nào trong $J(P)$: mỗi tập dưới là hợp của các tập dưới chính của các phần tử tối đại của nó. Trong $J(2 + 1)$, phần tử lớn nhất là $\mathord{\downarrow} b \cup \mathord{\downarrow} c$.

::: example ex:brk-zigzag (Tập sắp thứ tự zigzag có bốn phần tử)
Cho $Z$ là tập sắp thứ tự trên $a, b, c, d$ chỉ với các quan hệ $a < b$, $c < b$ và $c < d$. Biểu đồ Hasse của nó là một đường zigzag. Một tập dưới chứa $b$ thì chứa $a$ và $c$, và một tập dưới chứa $d$ thì chứa $c$. Vậy $J(Z)$ có tám phần tử
$$ \varnothing, \ \{a\}, \ \{c\}, \ \{a, c\}, \ \{c, d\}, \ \{a, b, c\}, \ \{a, c, d\}, \ \{a, b, c, d\} . $$
Theo @prop:brk-principal, các phần tử bất khả quy đối với hội của nó là $\mathord{\downarrow} a = \{a\}$, $\mathord{\downarrow} c = \{c\}$, $\mathord{\downarrow} b = \{a, b, c\}$ và $\mathord{\downarrow} d = \{c, d\}$. Theo @prop:brk-maximal-chains, các xích tối đại của nó tương ứng với năm mở rộng tuyến tính
$$ a \, c \, b \, d, \quad a \, c \, d \, b, \quad c \, a \, b \, d, \quad c \, a \, d \, b, \quad c \, d \, a \, b . $$
:::

Hàm `DownSets` của `examples/D13/downsets` liệt kê các tập dưới của một tập sắp thứ tự có nhiều nhất 64 phần tử. Một tập sắp thứ tự được lưu bằng một từ gồm các bit `Below[x]` cho mỗi phần tử $x$, trong đó bit $y$ được bật khi $y < x$, và một tập gồm các phần tử là một từ gồm các bit. Trước hết chương trình cố định một mở rộng tuyến tính. Sau đó, theo thứ tự này, nó quyết định với mỗi phần tử xem phần tử đó có vào tập dưới hay không. Một phần tử $x$ chỉ được vào khi mọi phần tử dưới $x$ đã ở trong tập, và các phần tử này đã được quyết định trước $x$:

```go file=examples/D13/downsets/downsets.go region=downsets
// The elements are decided in the order of a linear extension, so all elements below x are decided before x.
var walk func(i int, d uint64)
walk = func(i int, d uint64) {
    if i == len(order) {
        out = append(out, d)
        return
    }
    x := order[i]
    walk(i+1, d)
    if p.Below[x]&^d == 0 {
        walk(i+1, d|1<<uint(x))
    }
}
walk(0, 0)
```

Mỗi lần gọi `walk` với `i == len(order)` cho một tập dưới mới, và mỗi tập dưới xuất hiện đúng một lần. Các phép thử kiểm tra các số đếm của mục này, và kiểm tra @prop:brk-maximal-chains cho mọi tập sắp thứ tự có nhiều nhất 6 phần tử.

::: check chk:brk-down-sets

1. Liệt kê các tập dưới của tập sắp thứ tự $P$ với $a < c$, $b < c$ và không có quan hệ nào khác. Những tập nào trong số đó bất khả quy đối với hội trong $J(P)$?
2. Tìm hai tập dưới $D \subsetneq E$ của tập sắp thứ tự zigzag ở @ex:brk-zigzag sao cho $E \setminus D$ có hai phần tử, và một phần tử $x$ sao cho $D \cup \{x\}$ nằm hẳn giữa hai tập đó.
3. Khi $P$ là một phản xích có $3$ phần tử, $J(P)$ có bao nhiêu xích tối đại?
:::
