---
title: "Matroid đối ngẫu"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/02-mdm-dual.md
source_hash: "01eeb926"
translator: agent
reviewed_by: ""
---

@sec:mdm-opening đã thấy rằng phần bù của các cơ sở của một matroid chu trình là các cơ sở của một matroid chu trình khác. Mục này chứng minh điều đó cho mọi matroid. Sau đó mục này tìm các mạch của matroid mới và giải thích chúng trong đồ thị và trong đồ thị phẳng đã vẽ. Với tư cách khái niệm, matroid đối ngẫu có nơi định nghĩa ở Chương 8 của C7. Ở đây ta xây dựng nó từ các luật của hạng của Chương 8.

## Matroid đối ngẫu

::: theorem thm:mdm-dual (Matroid đối ngẫu) {lean="none: Mathlib has `Matroid.dual`, `Matroid.dual_isBase_iff` and `Matroid.dual_dual`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$ với hàm hạng $r$. Với $A \subseteq E$, đặt
$$ r^{*}(A) = \lvert A \rvert - r(E) + r(E \setminus A) . $$ {#eq:mdm-dual-rank}

1. Ánh xạ $r^{*}$ tuân theo (R1), (R2) và (R3) của @thm:mtd-rank. Vậy nó là hàm hạng của một matroid $M^{*}$ trên $E$, gọi là *đối ngẫu* của $M$.
2. Một tập $A \subseteq E$ độc lập trong $M^{*}$ khi và chỉ khi $E \setminus A$ chứa một cơ sở của $M$. Các cơ sở của $M^{*}$ là các tập $E \setminus B$, với $B$ chạy qua các cơ sở của $M$.
3. $r(M^{*}) = \lvert E \rvert - r(M)$, và $(M^{*})^{*} = M$.
:::

::: proof
Phần 1. (R1): áp dụng (R3) cho các tập $A$ và $E \setminus A$. Hợp của chúng là $E$ và giao của chúng là rỗng, nên $r(E) \le r(A) + r(E \setminus A)$. Do đó $r^{*}(A) \ge \lvert A \rvert - r(A) \ge 0$. Ngoài ra $r(E \setminus A) \le r(E)$ theo (R2), nên $r^{*}(A) \le \lvert A \rvert$.

(R2): cho $e \notin A$. Khi đó ta có
$$ r^{*}(A \cup \{e\}) - r^{*}(A) = 1 + r(E \setminus (A \cup \{e\})) - r(E \setminus A) \ge 0 , $$
vì $r(E \setminus A) \le r(E \setminus (A \cup \{e\})) + 1$ theo @eq:mtd-unit. Nếu $A \subseteq B$, ta lần lượt thêm từng phần tử của $B \setminus A$, và $r^{*}$ không giảm ở bước nào.

(R3): cho $A, B \subseteq E$. Các phần bù thỏa mãn $E \setminus (A \cup B) = (E \setminus A) \cap (E \setminus B)$ và $E \setminus (A \cap B) = (E \setminus A) \cup (E \setminus B)$. Vậy khi áp dụng (R3) của $r$ cho $E \setminus A$ và $E \setminus B$, ta được
$$ r(E \setminus (A \cup B)) + r(E \setminus (A \cap B)) \le r(E \setminus A) + r(E \setminus B) . $$
Cộng đẳng thức $\lvert A \cup B \rvert + \lvert A \cap B \rvert = \lvert A \rvert + \lvert B \rvert$ vào bất đẳng thức này, vế với vế, rồi trừ $2 r(E)$ ở cả hai vế. Kết quả là (R3) cho $r^{*}$. Bây giờ phần 2 của @thm:mtd-rank cho ta matroid $M^{*}$.

Phần 2. Theo phần 2 của @thm:mtd-rank, $A$ độc lập trong $M^{*}$ khi và chỉ khi $r^{*}(A) = \lvert A \rvert$, tức là khi $r(E \setminus A) = r(E)$. Một cơ sở của tập $E \setminus A$ là một tập độc lập. Khi kích thước của nó là $r(E)$, nó là một cơ sở của $M$ theo phần 1 của @prop:mtd-bases. Ngược lại, nếu $E \setminus A$ chứa một cơ sở của $M$, thì $r(E \setminus A) = r(E)$. Điều này chứng minh khẳng định thứ nhất. Với khẳng định thứ hai, cho $A$ độc lập trong $M^{*}$ và cho $B \subseteq E \setminus A$ là một cơ sở của $M$. Khi đó $A \subseteq E \setminus B$, và $E \setminus B$ độc lập trong $M^{*}$. Vậy các tập độc lập tối đại của $M^{*}$ nằm trong số các tập $E \setminus B$. Mỗi tập như vậy đều tối đại: chúng đều có kích thước $\lvert E \rvert - r(M)$, và mỗi tập độc lập của $M^{*}$ nằm trong một tập trong số đó.

Phần 3. Khẳng định thứ nhất suy ra từ phần 2. Với khẳng định thứ hai, dùng @eq:mdm-dual-rank hai lần, với $r^{*}(E) = \lvert E \rvert - r(E)$, ta có
$$ \begin{aligned} (r^{*})^{*}(A) &= \lvert A \rvert - r^{*}(E) + r^{*}(E \setminus A) \\ &= \lvert A \rvert - \lvert E \rvert + r(E) + \lvert E \setminus A \rvert - r(E) + r(A) = r(A) . \end{aligned} $$
Một matroid được xác định bởi hàm hạng của nó, nên $(M^{*})^{*} = M$.
:::

Chứng minh chỉ dùng các luật của hạng, nên nó cho đối ngẫu của mọi matroid, kể cả khi không có hình vẽ nào. Sau đây là các trường hợp cực biên.

- Nếu $E = \emptyset$, cơ sở duy nhất là $\emptyset$, và $M^{*} = M$.
- Các cơ sở của matroid đều $U_{k,n}$ của @def:mtd-uniform là các tập có kích thước $k$. Phần bù của chúng là các tập có kích thước $n - k$, nên $U_{k,n}^{*} = U_{n-k,n}$. Nói riêng, $U_{2,4}^{*} = U_{2,4}$.
- Trong $U_{0,n}$, mỗi phần tử là một phần tử khuyên, và cơ sở duy nhất là $\emptyset$. Đối ngẫu của nó là $U_{n,n}$, trong đó chính $E$ là cơ sở duy nhất.

Với matroid $M(G)$ của @sec:mdm-opening, các cơ sở của $M(G)^{*}$ là tám phần bù của các cây khung, chẳng hạn $\{b, d\}$. @sec:mdm-opening đã xem chúng như các cây khung của $G^{*}$.

::: definition def:mdm-cocircuit (Đối mạch và phần tử đối khuyên) {lean="none: Mathlib has `Matroid.IsCocircuit` and `Matroid.IsColoop`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$. Một **đối mạch** của $M$ là một mạch của $M^{*}$. Một **phần tử đối khuyên** của $M$ là một phần tử khuyên của $M^{*}$.
:::

Theo phần 2 của @thm:mdm-dual, $e$ là một phần tử đối khuyên khi $E \setminus \{e\}$ không chứa cơ sở nào của $M$, tức là khi $e$ nằm trong mọi cơ sở của $M$. Một phần tử khuyên không nằm trong cơ sở nào. Mỗi matroid có một cơ sở, nên không có phần tử nào vừa là phần tử khuyên vừa là phần tử đối khuyên. Theo phần 3, các phần tử đối khuyên của $M^{*}$ là các phần tử khuyên của $M$.

## Đối mạch và siêu phẳng

::: proposition prop:mdm-cocircuits (Đối mạch) {lean="none: Mathlib has `Matroid.isCocircuit_iff_minimal_compl_nonspanning`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$ và cho $D \subseteq E$. Ba điều kiện sau tương đương.

1. $D$ là một đối mạch của $M$.
2. $D$ có phần tử chung với mọi cơ sở của $M$, và không có tập con thực sự nào của $D$ có phần tử chung với mọi cơ sở của $M$.
3. $E \setminus D$ là một siêu phẳng của $M$.
:::

::: proof
Một tập $X$ có phần tử chung với mọi cơ sở của $M$ khi và chỉ khi $E \setminus X$ không chứa cơ sở nào, tức là khi $r(E \setminus X) < r(E)$. Theo phần 2 của @thm:mdm-dual, đó là các tập phụ thuộc trong $M^{*}$. Các đối mạch là các tập phụ thuộc tối tiểu của $M^{*}$, nên 1 và 2 tương đương.

Bây giờ ta chỉ ra rằng 2 và 3 tương đương. Nếu $X \subseteq Y$ và $X$ có phần tử chung với mọi cơ sở, thì $Y$ cũng có phần tử chung với mọi cơ sở. Vậy điều kiện 2 nói rằng $r(E \setminus D) < r(E)$ và $r((E \setminus D) \cup \{e\}) = r(E)$ với mỗi $e \in D$. Giả sử 2 đúng và đặt $H = E \setminus D$. Tập $D$ khác rỗng, vì $\emptyset$ không có phần tử chung với cơ sở nào. Theo @eq:mtd-unit, $r(H \cup \{e\}) \le r(H) + 1$ với $e \in D$, nên $r(H) = r(E) - 1$. Không có phần tử nào ngoài $H$ giữ nguyên hạng của $H$, nên $\operatorname{cl}(H) = H$ theo @def:mtd-closure. Vậy $H$ là một siêu phẳng. Ngược lại, cho $H = E \setminus D$ là một siêu phẳng. Khi đó $r(H) = r(E) - 1 < r(E)$. Với $e \in D$ ta có $e \notin \operatorname{cl}(H)$, nên $r(H \cup \{e\}) = r(H) + 1 = r(E)$. Đây là điều kiện 2.
:::

Lấy lại đồ thị $G$ của @sec:mdm-opening, với $a = 12$, $b = 13$, $c = 23$, $d = 24$, $e = 34$. Các siêu phẳng của nó là các phẳng hạng 2: $cde$, $abc$, $be$, $ad$, $bd$ và $ae$. Vậy $M(G)$ có sáu đối mạch
$$ ab, \quad de, \quad acd, \quad bce, \quad ace, \quad bcd . $$
Mỗi đối mạch là tập các cạnh đi ra khỏi một tập đỉnh: $ab$ đi ra khỏi $\{1\}$, $de$ đi ra khỏi $\{4\}$, $acd$ đi ra khỏi $\{2\}$, $bce$ đi ra khỏi $\{3\}$, $ace$ đi ra khỏi $\{1, 3\}$ và $bcd$ đi ra khỏi $\{1, 2\}$. Mỗi đối mạch cũng là tập cạnh của một chu trình của $G^{*}$ trong @fig:mdm-trees. Hai mệnh đề tiếp theo giải thích cả hai sự kiện này.

## Lát cắt tối tiểu trong đồ thị

Trong chương này, một đồ thị có thể có khuyên và cạnh song song, và không nhất thiết liên thông. Như trong @eq:mtd-graph-rank, với một tập cạnh $A$, ta gọi $c(A)$ là số thành phần của đồ thị $(V, A)$.

::: definition def:mdm-bond (Lát cắt tối tiểu) {lean="none: Mathlib has no bonds of graphs; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $G$ là một đồ thị có tập cạnh $E$. Một **lát cắt tối tiểu** của $G$ là một tập $D \subseteq E$ với $c(E \setminus D) > c(E)$ sao cho không có tập con thực sự nào của $D$ có tính chất này.
:::

Vậy một lát cắt tối tiểu là một tập cạnh tối tiểu mà việc bỏ nó đi làm tăng số thành phần. Một cạnh $e$ tạo thành một lát cắt tối tiểu $\{e\}$ khi và chỉ khi nó là một [[bridge|cầu]]. Một khuyên không nằm trong lát cắt tối tiểu nào, vì bỏ một khuyên không bao giờ làm thay đổi các thành phần. Trong một đồ thị liên thông, một lát cắt tối tiểu là một [[graph-cut|lát cắt]], tức là tập các cạnh giữa một tập đỉnh $S$ và $V \setminus S$, như trong ví dụ trên.

::: proposition prop:mdm-bonds (Lát cắt tối tiểu là đối mạch) {lean="none: Mathlib has no bonds of graphs; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Cho $G$ là một đồ thị có tập cạnh $E$. Các lát cắt tối tiểu của $G$ là các đối mạch của $M(G)$. Với mỗi lát cắt tối tiểu $D$, ta có $c(E \setminus D) = c(E) + 1$.
:::

::: proof
Gọi $n$ là số đỉnh. Theo @eq:mtd-graph-rank, $r(A) = n - c(A)$. Vậy $c(E \setminus D) > c(E)$ khi và chỉ khi $r(E \setminus D) < r(E)$, tức là khi $D$ có phần tử chung với mọi cơ sở của $M(G)$. Các tập tối tiểu như vậy là các lát cắt tối tiểu theo @def:mdm-bond và là các đối mạch theo @prop:mdm-cocircuits. Với một lát cắt tối tiểu $D$, tập $E \setminus D$ là một siêu phẳng, nên $r(E \setminus D) = r(E) - 1$ và $c(E \setminus D) = c(E) + 1$.
:::

Các phần tử đối khuyên của $M(G)$ là các cầu của $G$: chúng nằm trong mọi rừng khung. Trong ví dụ trên, $ace$ là một lát cắt tối tiểu. Bỏ nó đi thì còn lại các cạnh $b$ và $d$, và hai thành phần $\{1, 3\}$ và $\{2, 4\}$.

::: pitfall pit:mdm-two-duals
Cuốn sách này có một khái niệm đối ngẫu cho các tập sắp thứ tự và một khái niệm đối ngẫu cho các matroid, và chúng không khớp nhau. Với một tập sắp thứ tự $P$, tập sắp thứ tự đối ngẫu $P^{*}$ của @exr:lnx-dual có thứ tự bị đảo ngược, và Chương 6 viết $L^{*}$ cho dàn đối ngẫu. Với một matroid $M$, ký hiệu $M^{*}$ chỉ matroid đối ngẫu. Dàn các phẳng $L(M^{*})$ của @def:glt-lattice-of-flats nói chung không phải là dàn đối ngẫu $L(M)^{*}$. Với $U_{2,3}$, dàn các phẳng có năm phần tử: $\emptyset$, ba tập có một phần tử và $E$. Matroid đối ngẫu $U_{1,3}$ chỉ có hai phẳng $\emptyset$ và $E$. Với một đồ thị, $G^{*}$ là đồ thị đối ngẫu, và nó cần một hình vẽ.
:::

## Đồ thị phẳng đã vẽ

D3 định nghĩa đồ thị đối ngẫu $G^{*}$ của một đồ thị phẳng đã vẽ liên thông $G$ (@def:kur-dual). D3 vẽ các đồ thị không có khuyên và không có cạnh song song, nhưng cách dựng chỉ dùng hình vẽ. Vậy ta cũng dùng nó cho các đa đồ thị phẳng đã vẽ. Một khuyên được vẽ thành một cung gấp khúc khép kín đi qua đỉnh của nó. Với mỗi mặt của $G$ có một đỉnh của $G^{*}$ ở trong mặt đó. Với mỗi cạnh $e$ có một cạnh $e^{*}$; cung của $e^{*}$ cắt cung của $e$ một lần và không gặp phần nào khác của $G$. Các cung của $G^{*}$ chỉ gặp nhau tại các đầu mút chung. Ta cần ba sự kiện về hình vẽ.

- Công thức Euler $n - m + f = 2$ đúng với mọi đa đồ thị phẳng đã vẽ liên thông có $n$ đỉnh, $m$ cạnh và $f$ mặt. Thật vậy, đặt hai đỉnh mới trên cung của mỗi cạnh. Kết quả là một đồ thị phẳng đã vẽ không có khuyên và không có cạnh song song, với $n + 2m$ đỉnh, $3m$ cạnh và cùng các mặt như trước. Bây giờ áp dụng @thm:euler-formula cho đồ thị đó.
- Đồ thị $G^{*}$ liên thông. Chứng minh trong @prop:kur-dual-faces chỉ dùng hình vẽ.
- Cho $C$ là một chu trình của một đa đồ thị phẳng đã vẽ, và cho một cung cắt một cạnh của $C$ một lần và không gặp điểm nào khác của $C$. Khi đó hai đầu mút của cung nằm ở hai phía khác nhau của $C$. Thật vậy, $C$ được vẽ thành một đa giác khép kín, và theo nhận xét sau @thm:col-jordan, hai phía của một cạnh của $C$ nằm trong hai miền khác nhau. Mỗi đầu mút của cung được nối với một phía của cạnh bị cắt bởi một đoạn của cung không gặp $C$.

::: proposition prop:mdm-plane-dual (Đối ngẫu của một đồ thị phẳng đã vẽ) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
Cho $G$ là một đa đồ thị phẳng đã vẽ liên thông có tập cạnh $E$, và cho $G^{*}$ là đồ thị đối ngẫu của nó. Khi đó ánh xạ $e \mapsto e^{*}$ là một phép đẳng cấu từ $M(G)^{*}$ lên $M(G^{*})$. Tức là, một tập $S \subseteq E$ là một cơ sở của $M(G)^{*}$ khi và chỉ khi $\{ e^{*} : e \in S \}$ là một cơ sở của $M(G^{*})$.
:::

::: proof
Cho $G$ có $n$ đỉnh, $m$ cạnh và $f$ mặt. Ta viết $S^{*} = \{ e^{*} : e \in S \}$. Cả $G$ và $G^{*}$ đều liên thông, nên các cơ sở của các matroid chu trình của chúng là các cây khung của chúng. Theo công thức Euler, $m - (n - 1) = f - 1$.

Cho $T$ là một cây khung của $G$. Ta chỉ ra rằng $(E \setminus T)^{*}$ không chứa chu trình nào của $G^{*}$. Giả sử nó chứa một chu trình $C^{*}$, với $C \subseteq E \setminus T$. Chu trình $C^{*}$ là một đa giác khép kín. Nó chỉ gặp $G$ tại những chỗ mà một cạnh $e^{*}$ của $C^{*}$ cắt cạnh tương ứng $e \in C$. Vậy không có đỉnh nào của $G$ nằm trên $C^{*}$, và không có cung nào của một cạnh của $T$ gặp $C^{*}$. Cây $T$ nối mọi đỉnh của $G$ bằng các cung không gặp $C^{*}$, nên theo @thm:col-jordan mọi đỉnh của $G$ nằm ở cùng một phía của $C^{*}$. Bây giờ lấy $e \in C$. Cung của nó cắt cạnh $e^{*}$ của $C^{*}$ một lần và không gặp điểm nào khác của $C^{*}$. Theo sự kiện thứ ba, các đầu mút của $e$ nằm ở hai phía khác nhau của $C^{*}$. Nếu $e$ là một khuyên, đầu mút duy nhất của nó sẽ nằm ở cả hai phía. Trong cả hai trường hợp ta có một mâu thuẫn. Vậy $(E \setminus T)^{*}$ là một rừng trong $G^{*}$ có $m - n + 1 = f - 1$ cạnh. Đồ thị $G^{*}$ liên thông và có $f$ đỉnh, nên rừng này có một thành phần theo @prop:tree-forest-edges. Vậy nó là một cây khung của $G^{*}$.

Ngược lại, cho $S^{*}$ là một cây khung của $G^{*}$. Ta chỉ ra rằng $E \setminus S$ không chứa chu trình nào của $G$. Giả sử $C \subseteq E \setminus S$ là một chu trình. Các cung của $S^{*}$ không gặp $C$, vì cung của $s^{*}$ chỉ gặp $G$ trên cung của $s$, và các đỉnh của $G^{*}$ nằm trong các mặt của $G$. Vậy mọi đỉnh của $G^{*}$ nằm ở cùng một phía của $C$. Nhưng với $e \in C$, cung của $e^{*}$ cắt $e$ một lần và không gặp điểm nào khác của $C$, nên các đầu mút của nó nằm ở hai phía khác nhau của $C$. Đây là một mâu thuẫn. Vậy $E \setminus S$ là một rừng có $m - f + 1 = n - 1$ cạnh, tức là một cây khung của $G$.

Phần thứ nhất gửi mỗi cơ sở $T$ của $M(G)$ tới cơ sở $(E \setminus T)^{*}$ của $M(G^{*})$. Phần thứ hai chỉ ra rằng mỗi cơ sở của $M(G^{*})$ đều có dạng này. Theo phần 2 của @thm:mdm-dual, các cơ sở của $M(G)^{*}$ là các tập $E \setminus T$, nên khẳng định được chứng minh.
:::

Vậy $M(G^{*})$ chỉ phụ thuộc vào $M(G)$, không phụ thuộc vào hình vẽ. Hai hình vẽ của cùng một đồ thị có thể cho hai đồ thị đối ngẫu không đẳng cấu, và @exr:mdm-two-drawings cho thấy một trường hợp như vậy. Các matroid chu trình của chúng thì đẳng cấu. Cùng với @prop:mdm-bonds, ta được sự kiện thứ hai của ví dụ trên: các chu trình của $G^{*}$ là các tập $D^{*}$, với $D$ chạy qua các lát cắt tối tiểu của $G$.

::: check chk:mdm-dual

1. Tìm các phần tử đối khuyên của matroid của một cây có $n$ đỉnh, và tìm matroid đối ngẫu của nó.
2. Dùng @eq:mdm-dual-rank để tính $r^{*}(\{c\})$ và $r^{*}(\{a, b\})$ cho đồ thị $G$ ở trên.
3. Vì sao matroid đối ngẫu của matroid chu trình của một đồ thị có khuyên lại có một phần tử đối khuyên? Cạnh nào của $G^{*}$ ứng với một khuyên của một đồ thị phẳng đã vẽ $G$?
:::
