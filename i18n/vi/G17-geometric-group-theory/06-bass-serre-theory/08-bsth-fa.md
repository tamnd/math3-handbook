---
title: "Các nhóm cố định một đỉnh của mỗi cây"
source: content/G17-geometric-group-theory/06-bass-serre-theory/08-bsth-fa.md
source_hash: "63494df7"
translator: agent
reviewed_by: ""
---

Một số nhóm vô hạn cố định một đỉnh của mỗi cây, như các nhóm hữu hạn. Chúng không thể tách.

::: definition def:bsth-fa (Tính chất FA)
Một nhóm $G$ có **tính chất FA** nếu với mỗi tác động không đảo cạnh của $G$ lên một cây, có một đỉnh được $G$ cố định.
:::

::: theorem thm:bsth-fa (Ý nghĩa của tính chất FA) {lean="none: Mathlib has no actions on trees"}
Một nhóm đếm được $G$ có tính chất FA khi và chỉ khi ba điều kiện sau đúng.

1. Nhóm $G$ hữu hạn sinh.
2. Không có đồng cấu toàn ánh nào từ $G$ đến $\mathbb{Z}$.
3. Nhóm $G$ không phải là một tích hỗn hợp $A *_C B$ với $C \neq A$ và $C \neq B$.

Nếu $G$ không đếm được, thì điều kiện 1 thay đổi: nhóm $G$ không phải là hợp của một dãy tăng ngặt các nhóm con [@serre1980].
:::

::: proof
*Từ tính chất FA suy ra các điều kiện.* Một đồng cấu toàn ánh đến $\mathbb{Z}$ cho $G$ tác động lên đường thẳng bằng các phép tịnh tiến, không có đỉnh cố định. Nếu $G = A *_C B$ cố định một đỉnh của cây của nó, thì $G$ là một liên hợp của $A$ hoặc của $B$. Vậy ta có, chẳng hạn, $G = A$, và $C = A \cap B = B$.

Giả sử $G$ không hữu hạn sinh. Vì $G$ đếm được, nó là hợp của các nhóm $G_0 \subsetneq G_1 \subsetneq G_2 \subsetneq \cdots$. Lấy các đỉnh của $T$ là các lớp kề $gG_n$ với mọi $n \geq 0$, với một cạnh từ $gG_n$ đến $gG_{n+1}$. Nếu $g^{-1}h \in G_k$, thì $gG_k = hG_k$, nên $T$ liên thông. Có đúng một cạnh bắt đầu tại mỗi đỉnh. Vậy một đường đi khép kín có độ dài dương đến một đỉnh có $n$ nhỏ nhất rồi rời đỉnh đó qua chính cạnh vừa đi. Các cạnh của nó không đôi một khác nhau, và $T$ là một cây. Nếu $G$ cố định đỉnh $gG_n$, thì $G = G_n$, và điều này sai.

*Từ các điều kiện suy ra tính chất FA.* Cho $G$ tác động không đảo cạnh lên $T$. Theo @thm:bsth-structure, nhóm $G$ là nhóm cơ bản của một đồ thị các nhóm trên $Y = G \backslash T$. Các nhóm đỉnh là các nhóm con ổn định của các đỉnh của một cây con $T_0 \subseteq T$ như trong @lem:bsth-lift, có ảnh là một cây tối đại của $Y$. Nếu ta đưa mọi nhóm đỉnh đến $1$, thì ta được nhóm tự do trên các cạnh nằm ngoài cây tối đại này. Theo điều kiện 2, không có cạnh nào như vậy. Vậy các nhóm con ổn định của các đỉnh của $T_0$ sinh ra $G$, và hữu hạn nhóm trong số đó là đủ. Gọi $T_1 \subseteq T_0$ là một cây con hữu hạn chứa các đỉnh của chúng. Nếu $g$ cố định một đỉnh của $T_1$, thì $T_1$ và $gT_1$ gặp nhau. Vậy hợp của mọi $gT_1$ là một cây con được $G$ bảo toàn, với hữu hạn quỹ đạo các cạnh.

Trong mọi cây con như vậy, chọn $T'$ có số quỹ đạo các cạnh nhỏ nhất. Nếu không có cạnh nào, thì $T'$ là một đỉnh, và $G$ cố định nó. Nếu có, chọn một cạnh $e$ của $T'$, và co mọi cạnh nằm ngoài quỹ đạo $Ge$. Theo điều kiện 2, đồ thị thương mới không phải là một khuyên, nên $G = A *_C B$, trong đó $A$ và $B$ là các nhóm con ổn định của hai đầu mút của $e$ trong cây mới. Theo điều kiện 3, ta có $G = B$ hoặc $G = A$. Vậy $G$ bảo toàn một trong các thành phần liên thông đã được co lại. Đó là một cây con với ít quỹ đạo các cạnh hơn, và điều này mâu thuẫn với cách chọn $T'$.
:::

Chẳng hạn, một nhóm hữu hạn sinh mà mỗi phần tử có cấp hữu hạn thì có tính chất FA. Thật vậy, trong một tích hỗn hợp như ở điều kiện 3, một tích $ab$ với $a \in A \setminus C$ và $b \in B \setminus C$ có cấp vô hạn. Chương 3 có một nhóm vô hạn thuộc loại này. Theo @thm:bsth-stallings, một nhóm đếm được có tính chất FA có không quá một đầu.

## Một phần tử và nhiều phần tử

Để chứng minh tính chất FA cho một nhóm, ta nghiên cứu các đỉnh cố định của các phần tử sinh của nó. Nếu một nhóm cố định hai đỉnh, thì nó cố định đường đi rút gọn giữa chúng. Vậy các đỉnh cố định, nếu có, tạo thành một cây con.

::: lemma lem:bsth-axis (Trục) {lean="none: Mathlib has no actions on trees"}
Cho $g$ tác động lên một cây $T$, không đảo cạnh nào và không có đỉnh cố định. Khi đó có đúng một đường thẳng trong $T$ được $g$ bảo toàn, gọi là *trục* của $g$, và $g$ di chuyển các điểm của nó bởi một phép tịnh tiến độ dài $\ell \geq 1$.
:::

::: proof
Chọn một đỉnh $v$ sao cho $\ell = d(v, gv)$ nhỏ nhất có thể. Ta khẳng định rằng các đường đi $[v, gv]$ và $[gv, g^2v]$ cùng nhau tạo thành một đường đi rút gọn. Gọi $x$ là đỉnh đứng trước $gv$ trên đường đi thứ nhất, và $x'$ là đỉnh đứng sau $v$. Đường đi thứ hai bắt đầu bằng cạnh từ $gv$ đến $gx'$. Nếu đường đi quay lại tại $gv$, thì $gx' = x$. Với $\ell = 1$, điều này có nghĩa là $g$ đảo một cạnh. Với $\ell \geq 2$, nó có nghĩa là $d(x', gx') = d(x', x) = \ell - 2$, và điều này mâu thuẫn với cách chọn $v$. Vậy các đường đi $g^k[v, gv]$ với $k \in \mathbb{Z}$ tạo thành một đường không quay lại. Theo @lem:bsth-local, nó là một đường thẳng trong $T$. Với một đỉnh $p$ có khoảng cách $r$ đến đường thẳng này, đường đi từ $p$ đến $gp$ đi đến đường thẳng, dọc theo nó rồi đến $gp$. Vậy $d(p, gp) = 2r + \ell$. Trên một đường thẳng thứ hai được $g$ bảo toàn, $g$ cũng là một phép tịnh tiến, nên $r$ không đổi. Nhưng khoảng cách từ hai đỉnh kề nhau đến trục là khác nhau nếu một trong hai đỉnh không nằm trên trục. Vậy $r = 0$, và hai đường thẳng trùng nhau.
:::

::: lemma lem:bsth-bridge (Hai phần tử có đỉnh cố định) {lean="none: Mathlib has no actions on trees"}
Giả sử mỗi phần tử $a$ và $b$ cố định ít nhất một đỉnh của $T$, nhưng không có đỉnh nào được cả hai cố định. Gọi $k$ là khoảng cách giữa hai cây con mà chúng cố định. Khi đó $ab$ có một trục, với $\ell = 2k$.
:::

::: proof
Gọi $[p, q]$ là đường đi ngắn nhất giữa hai cây con, tức là *cầu nối* trong @fig:bsth-fixed, trong đó $a$ cố định $p$ và $b$ cố định $q$. Các đường đi $[q, p]$ và $a[p, q]$ tạo thành một đường đi từ $q$ đến $aq = abq$. Nó không quay lại tại $p$, vì $a$ di chuyển cạnh đầu tiên của $[p, q]$. Đoạn tiếp theo là $ab[q, p]$. Đường đi cũng không quay lại tại $aq$, vì $b$ di chuyển cạnh đầu tiên của $[q, p]$. Vậy các ảnh của đường đi từ $q$ đến $abq$ qua các lũy thừa của $ab$ tạo thành một đường thẳng, và $ab$ tịnh tiến nó một khoảng $2k$.
:::

::: figure fig:bsth-fixed {fig=g17-bsth-fixed width=0.9}
Các cây con mà $a$ và $b$ cố định (đậm), và cầu nối $[p, q]$ giữa chúng, ở đây với $k = 2$. Đường nét đứt là một phần của trục của $ab$.
:::

::: lemma lem:bsth-helly (Các cây con đôi một gặp nhau) {lean="none: no statement in Mathlib"}
Cho $T_1, \dots, T_n$ là các cây con của một cây sao cho hai cây con bất kỳ có một đỉnh chung. Khi đó tất cả chúng có một đỉnh chung.
:::

::: proof
Cho $n = 3$, và cho $x \in T_1 \cap T_2$, $y \in T_2 \cap T_3$ và $z \in T_1 \cap T_3$. Gọi $m$ là đỉnh chung cuối cùng của các đường đi $[x, y]$ và $[x, z]$. Khi đó $[y, m]$ và $[m, z]$ tạo thành một đường đi rút gọn, nên $m \in [y, z]$. Ba đường đi nối các đỉnh đã chọn lần lượt nằm trong $T_2$, $T_1$ và $T_3$, nên $m$ nằm trong cả ba cây con. Với $n > 3$, các cây con $T_i \cap T_n$ với $i < n$ đôi một gặp nhau theo trường hợp ba cây con. Theo giả thiết quy nạp, chúng có một đỉnh chung.
:::

Bây giờ giả sử $G$ được sinh bởi $a_1, \dots, a_n$, và mọi $a_i$ và mọi $a_ia_j$ có cấp hữu hạn. Theo @prop:bsth-finite, chúng cố định những đỉnh nào đó, và theo @lem:bsth-bridge, hai $a_i$ bất kỳ cố định một đỉnh chung. Theo @lem:bsth-helly, có một đỉnh được $G$ cố định. Vậy $G$ có tính chất FA. Một ví dụ là nhóm $\langle a, b \mid a^3, b^3, (ab)^3 \rangle$ gồm các phép quay và các phép tịnh tiến của mặt phẳng. Các phép tịnh tiến của nó tạo thành một nhóm con $\mathbb{Z}^2$ có chỉ số hữu hạn, và nhóm con này không có tính chất FA.

## Nhóm SL(3, Z)

Với $i \neq j$, gọi $e_{ij} \in SL(3, \mathbb{Z})$ là ma trận có $1$ trên đường chéo và tại vị trí $(i, j)$, và có $0$ ở các vị trí khác. Các phép biến đổi hàng với các số nguyên đưa mỗi ma trận của $SL(3, \mathbb{Z})$ về $I$, trước hết ở cột thứ nhất bằng thuật toán Euclid, rồi ở các cột khác. Vậy sáu ma trận này sinh ra nhóm. Ta viết chúng trên một hình lục giác theo thứ tự $e_{12}$, $e_{13}$, $e_{23}$, $e_{21}$, $e_{31}$, $e_{32}$. Hai ma trận kề nhau giao hoán với nhau, và mỗi ma trận là hoán tử của hai ma trận kề với nó theo một thứ tự thích hợp (@fig:bsth-sl3). Chẳng hạn, $[e_{12}, e_{23}] = e_{13}$, $[e_{23}, e_{31}] = e_{21}$ và $[e_{31}, e_{12}] = e_{32}$.

::: figure fig:bsth-sl3 {fig=g17-bsth-sl3 width=0.7}
Sáu ma trận sơ cấp. Các đoạn thẳng nối các ma trận giao hoán với nhau. Ba chấm đặc sinh ra nhóm.
:::

::: theorem thm:bsth-sl3 (Nhóm SL(3, Z) có tính chất FA) {lean="none: Mathlib has no actions on trees"}
Nhóm $SL(3, \mathbb{Z})$ có tính chất FA.
:::

::: proof
Cho $SL(3, \mathbb{Z})$ tác động không đảo cạnh lên một cây.

*Mỗi $e_{ij}$ cố định một đỉnh.* Cho $c = [x, y]$ là một trong sáu ma trận, trong đó $x$ và $y$ là hai ma trận kề với nó. Khi đó $c$ giao hoán với $x$ và $y$. Giả sử $c$ có một trục $L$. Khi đó $xL$ là trục của $xcx^{-1} = c$, nên $xL = L$. Nếu $x$ đảo hướng của $L$, thì $xcx^{-1}$ sẽ di chuyển $L$ theo hướng của $c^{-1}$. Vậy $x$ di chuyển $L$ bởi một phép tịnh tiến, và $y$ cũng vậy. Các phép tịnh tiến của một đường thẳng giao hoán với nhau, nên $c = [x, y]$ cố định mọi điểm của $L$, mâu thuẫn.

*Hai trong ba ma trận.* Cho $x, y$ là hai trong các ma trận $e_{12}, e_{23}, e_{31}$, và gọi $c$ là ma trận nằm giữa chúng. Gọi $T_c$ là cây con mà $c$ cố định. Vì $x$ giao hoán với $c$, nó bảo toàn $T_c$. Nó cũng cố định một đỉnh $p$ nào đó của $T$, nên nó cố định đỉnh của $T_c$ gần $p$ nhất. Gọi $T_{c,x} \subseteq T_c$ là cây con gồm các đỉnh mà $x$ cố định. Trên $T_c$, các phần tử $x$ và $y$ giao hoán với nhau, vì $c$ tác động ở đó như $1$. Vậy $y$ bảo toàn $T_{c,x}$, và như trước, nó cố định một đỉnh của cây con này.

*Cả ba ma trận.* Theo @lem:bsth-helly, có một đỉnh được cả $e_{12}$, $e_{23}$ và $e_{31}$ cố định. Chúng sinh ra nhóm, vì các hoán tử của chúng là ba ma trận còn lại.
:::

Vậy $SL(3, \mathbb{Z})$ không tách trên bất kỳ nhóm con nào, nhưng $SL(2, \mathbb{Z})$ tách trên $\{ \pm I \}$.

::: check chk:bsth-fa
1. Điều kiện nào trong ba điều kiện của @thm:bsth-fa không đúng với $\mathbb{Q}$, với $\mathbb{Z}^2$ và với $SL(2, \mathbb{Z})$?
2. Với $D_\infty$ tác động lên một đường thẳng, tìm $a$ và $b$ như trong @lem:bsth-bridge. Số $\ell$ bằng bao nhiêu?
3. Tìm ba đồ thị con liên thông của một đường tròn đôi một gặp nhau mà không có đỉnh chung của cả ba.
:::
