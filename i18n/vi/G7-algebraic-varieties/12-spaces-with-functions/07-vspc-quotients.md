---
title: "Thương theo các nhóm hữu hạn"
source: content/G7-algebraic-varieties/12-spaces-with-functions/07-vspc-quotients.md
source_hash: "6beb0063"
translator: agent
reviewed_by: ""
---

Không gian nào có các điểm là các cặp $\{ p, -p \}$ gồm các điểm của mặt phẳng? Một hàm trên không gian đó là một hàm $f$ trên mặt phẳng với $f(p) = f(-p)$. Khi $\operatorname{char} k \ne 2$, các đa thức có tính chất này là các đa thức không có hạng tử bậc lẻ, nên chúng lập thành vành $k[x^2, xy, y^2]$. Đây là vành của mặt nón. Vậy mặt phẳng modulo $\pm 1$ hẳn phải là mặt nón $xz = y^2$ (@fig:vspc-quotient).

::: figure fig:vspc-quotient {fig=g7-vspc-quotient width=0.95}
Ánh xạ $(s, t) \mapsto (s^2, st, t^2)$ từ mặt phẳng đến mặt nón $xz = y^2$, với các điểm thực. Một nửa mặt phẳng phủ một nửa của mặt nón, và hai nửa của bờ nửa mặt phẳng này được dán lại với nhau. Nửa kia của mặt nón đến từ các điểm có tọa độ ảo.
:::

## Vành các bất biến

Cho $X$ là một đa tạp afin và $G$ là một nhóm hữu hạn tác động lên $X$ bằng các tự đẳng cấu của đa tạp. Khi đó $G$ tác động lên $A = k[X]$ bởi $(gf)(p) = f(g^{-1}p)$. Các *bất biến* là các phần tử của đại số con $A^G = \{ f \in A : gf = f \text{ với mọi } g \in G \}$, tức là các hàm là hằng trên mỗi quỹ đạo.

::: theorem thm:vspc-quotient (Thương theo một nhóm hữu hạn) {lean="none: Mathlib has invariant rings, but not their finite generation for a finite group acting on an affine algebra, nor the quotient variety"}
Cho một nhóm hữu hạn $G$ tác động lên đa tạp afin $X$, và đặt $A = k[X]$.

1. Vành $A^G$ là một đại số afin, và $A$ là một đại số hữu hạn trên nó.
2. Gọi $Y$ là đa tạp afin với vành $A^G$, và gọi $\pi : X \to Y$ là cấu xạ của phép nhúng $A^G \subseteq A$. Khi đó $\pi$ là toàn ánh, và các thớ của nó là các quỹ đạo của $G$.
3. Một tập $V \subseteq Y$ là mở khi và chỉ khi $\pi^{-1}(V)$ là mở. Với $V$ mở, một hàm $f : V \to k$ là chính quy khi và chỉ khi $f \circ \pi$ chính quy trên $\pi^{-1}(V)$.
4. Cho $\varphi : X \to T$ là một cấu xạ vào một không gian với các hàm, và là hằng trên mỗi quỹ đạo. Có đúng một cấu xạ $\psi : Y \to T$ với $\varphi = \psi \circ \pi$.
:::

Đa tạp $Y$ cùng với ánh xạ $\pi$ là **thương theo một nhóm hữu hạn**, viết là $X/G$. Không cần điều kiện nào về đặc số.

::: proof
1. Mỗi $a \in A$ là một không điểm của đa thức $\prod_{g \in G} (T - ga)$. Đa thức này có hệ số cao nhất $1$, và các hệ số của nó là các bất biến. Cho $A = k[a_1, \dots, a_n]$, và gọi $B \subseteq A^G$ là $k$-đại số sinh bởi các hệ số của các đa thức của $a_1, \dots, a_n$. Khi đó $A = B[a_1, \dots, a_n]$ là một $B$-môđun hữu hạn sinh theo @prop:intx-tower. Vành $B$ là Noether, nên $B$-môđun con $A^G$ của $A$ cũng hữu hạn sinh. Các phần tử sinh của môđun này cùng với các phần tử sinh của đại số $B$ sinh ra $k$-đại số $A^G$. Các phần tử sinh của $A$ trên $B$ cũng sinh ra $A$ trên $A^G$.
2. Gọi $\mathfrak{n}$ là iđêan tối đại của $q \in Y$. Theo @thm:intx-lying-over có một iđêan nguyên tố của $A$ nằm trên $\mathfrak{n}$, và một iđêan tối đại chứa nó cũng nằm trên $\mathfrak{n}$. Iđêan này ứng với một điểm $p$ với $\pi(p) = q$. Một bất biến là hằng trên các quỹ đạo, nên $\pi$ là hằng trên các quỹ đạo. Cho $p$ và $p'$ có các quỹ đạo khác nhau. Đây là các tập hữu hạn rời nhau, nên theo định lý phần dư Trung Hoa (@thm:rcrt-crt) có $f \in A$ với giá trị $1$ trên $Gp$ và giá trị $0$ trên $Gp'$. Hàm $F = \prod_{g \in G} gf$ là một bất biến với $F(p) = 1$ và $F(p') = 0$. Vậy $\pi(p) \ne \pi(p')$.
3. Cấu xạ $\pi$ là liên tục. Cho $\pi^{-1}(V)$ là mở. Vì $\pi$ là hữu hạn, nó gửi các tập đóng thành các tập đóng (@prop:vdim-finite). Ảnh của $X \setminus \pi^{-1}(V)$ là $Y \setminus V$, vì $\pi$ là toàn ánh. Vậy $V$ là mở. Bây giờ cho $f \circ \pi$ chính quy trên $\pi^{-1}(V)$. Ta có thể thử $f$ trên các tập mở chính $D(h) \subseteq V$ với $h \in A^G$. Ở đó $f \circ \pi = a/h^m$ với $a \in A$. Hàm $f \circ \pi$ là hằng trên các quỹ đạo, nên $ga/h^m = a/h^m$ trong $A_h$ với mọi $g \in G$. Do đó có $r \ge 0$ với $h^r(ga - a) = 0$ với mọi $g$. Vậy $a' = h^ra$ là một bất biến, và $f = a'/h^{m + r}$ chính quy trên $D(h)$. Chiều kia là rõ ràng, vì $\pi$ là một cấu xạ.
4. Vì các thớ của $\pi$ là các quỹ đạo, có đúng một ánh xạ $\psi$. Với $W \subseteq T$ mở, tập $\pi^{-1}(\psi^{-1}(W)) = \varphi^{-1}(W)$ là mở, nên $\psi^{-1}(W)$ là mở theo phần 3. Với $f \in \mathcal{O}_T(W)$, hàm $f \circ \psi \circ \pi = f \circ \varphi$ là chính quy, nên $f \circ \psi$ là chính quy theo phần 3.
:::

Vậy $X/G$ là tập các quỹ đạo với tôpô thương, và các hàm chính quy của nó là các hàm chính quy trên $X$ có giá trị không đổi trên mỗi quỹ đạo. Nếu $X$ là chuẩn tắc thì $X/G$ là chuẩn tắc. Thật vậy, cho $f \in k(X/G)$ nguyên trên $A^G$. Xem như một phần tử của $k(X)$, nó nguyên trên $A$, nên $f \in A$, và $f$ là bất biến khi xem như một hàm.

## Các tác động chéo

Cho $n \ge 1$ với $\operatorname{char} k \nmid n$, và cho $\omega \in k$ là một căn nguyên thủy bậc $n$ của $1$. Gọi $G$ là nhóm cyclic cấp $n$ tác động lên $\mathbb{A}^2$ bởi $(x, y) \mapsto (\omega x, \omega^{-1}y)$. Một đơn thức $x^ay^b$ được nhân với một lũy thừa của $\omega$ với số mũ $\pm(a - b)$. Vậy một đa thức là bất biến khi và chỉ khi mỗi đơn thức của nó có $a \equiv b \pmod n$. Các đơn thức này là các tích của $x^n$, $y^n$ và $xy$. Với $u = x^n$, $v = y^n$ và $w = xy$, vành các bất biến là $k[u, v, w]$ với $uv = w^n$, nên $\mathbb{A}^2/G$ là mặt

$$ uv = w^n \quad \text{trong } \mathbb{A}^3 . $$ {#eq:vspc-an}

Với $n = 2$ đây là mặt nón. Với $n = 3$, chứng minh rằng không có phương trình nào khác là @exr:vspc-cyclic-three.

Cho một nhóm abel hữu hạn tác động tuyến tính lên $\mathbb{A}^n$, và cho $\operatorname{char} k$ không chia hết cấp của nó. Trong các tọa độ thích hợp nó tác động bằng các ma trận chéo, và ta tìm các bất biến bằng cách đếm số mũ. Viết nhóm này là $\mathbb{Z}/n_1 \times \dots \times \mathbb{Z}/n_r$, và cho phần tử sinh của nhân tử thứ $i$ nhân $x_j$ với $\omega_i^{w_{ij}}$, trong đó $\omega_i$ là một căn nguyên thủy bậc $n_i$ của $1$. Đơn thức $x^a$ là bất biến khi $\sum_j w_{ij}a_j \equiv 0 \pmod{n_i}$ với mọi $i$.

::: proposition prop:vspc-noether-bound (Bậc của các phần tử sinh) {lean="none: Mathlib has no bound by the group order on the degrees of generators of invariant rings, so Noether's bound has no statement there"}
Với một tác động như thế của một nhóm cấp $N$, vành các bất biến được sinh bởi các đơn thức bất biến có bậc nhiều nhất là $N$.
:::

::: proof
Các bất biến là các tổ hợp tuyến tính của các đơn thức bất biến. Cho $x^a$ là một đơn thức bất biến có bậc $d > N$. Viết nó thành một tích của $d$ biến, và gọi $m_e$ là tích của $e$ biến đầu tiên. *Trọng số* của một đơn thức là vectơ gồm các số $\sum_j w_{ij}a_j \bmod n_i$. Có tất cả $N$ trọng số có thể xảy ra, nên hai trong các đơn thức $m_1, \dots, m_{N + 1}$ có cùng trọng số, chẳng hạn $m_e$ và $m_{e'}$ với $e < e'$. Khi đó $m_{e'}/m_e$ là một đơn thức bất biến có bậc ít nhất là $1$ và nhiều nhất là $N$, và nó chia hết $x^a$. Thương là bất biến và có bậc nhỏ hơn. Quy nạp theo $d$ cho khẳng định.
:::

::: algorithm alg:vspc-invariants (Các phần tử sinh của các bất biến của một nhóm chéo)
Đầu vào là danh sách các số $n_i$ và ma trận của các số $w_{ij}$. Liệt kê các đơn thức bất biến có bậc $1, 2, \dots, N$. Giữ lại một đơn thức nếu không có đơn thức nào đã được giữ trước đó chia hết nó.
:::

```go file=examples/G7/gluing/gluing.go region=invariants
order := 1
for _, m := range n {
    order *= m
}
var kept [][]int
for d := 1; d <= order; d++ {
    for _, a := range monomials(len(w[0]), d) {
        old := func(b []int) bool { return divides(b, a) }
        if invariant(a, n, w) && !slices.ContainsFunc(kept, old) {
            kept = append(kept, a)
        }
    }
}
return kept
```

Nếu một đơn thức được giữ $m$ chia hết một đơn thức bất biến $m'$ thì $m'/m$ là bất biến, nên $m'$ không cần thiết. Với nhóm ở trên và $n = 5$, chương trình trả về các số mũ $(1, 1)$, $(5, 0)$ và $(0, 5)$. Với $n = 1$ nó trả về $(1, 0)$ và $(0, 1)$.

Trong đặc số $2$ ma trận $-1$ là ma trận đơn vị, và thương của mặt phẳng theo $\pm 1$ là chính mặt phẳng đó. Mặt nón không phải là thương này, nhưng nó vẫn là một mặt chuẩn tắc theo @ex:vspc-cone-normal.

::: check chk:vspc-quotients
1. Cho $G = \{ \pm 1 \}$ tác động lên $\mathbb{A}^1$ bởi $t \mapsto -t$, với $\operatorname{char} k \ne 2$. Đa tạp $\mathbb{A}^1/G$ là gì?
2. Những đơn thức nào theo $x, y$ sinh ra các bất biến của $(x, y) \mapsto (\omega x, \omega y)$ với một căn bậc ba nguyên thủy của đơn vị $\omega$?
3. Nhóm gồm mọi $c \in k$, $c \ne 0$, tác động lên $\mathbb{A}^2$ bởi $(cx, cy)$. Các bất biến là gì? Chúng có tách được các quỹ đạo không?
:::
