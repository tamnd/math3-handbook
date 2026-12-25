---
title: Cây có hướng về gốc và chu trình Euler
source: content/D3-graph-theory/10-graphs-and-matrices/03-gmx-best.md
source_hash: "19e0bb09"
translator: agent
reviewed_by: ""
---

Chương 9 đã dựng các dãy de Bruijn từ các chu trình Euler, và đã hứa một phép đếm. Phép đếm đến từ một định lý ma trận-cây cho đồ thị có hướng và một song ánh giữa các chu trình Euler và các cây có hướng về một gốc.

Trong mục này một đồ thị có hướng $D$ có thể có khuyên và nhiều cung cùng đuôi và cùng đầu. Các cung là các đối tượng phân biệt, kể cả khi chúng nối cùng hai đỉnh.

## Cây có hướng về gốc

::: definition def:gmx-arborescence (Cây có hướng về gốc)
Cho $r$ là một đỉnh của một đồ thị có hướng $D$. Một **cây có hướng về gốc** $r$ của $D$ là một tập $T$ các cung của $D$ không chứa chu trình có hướng. Mỗi đỉnh $v \ne r$ là đuôi của đúng một cung của $T$, và $r$ không là đuôi của cung nào. Ta viết $\tau_r(D)$ cho số các tập như vậy.
:::

::: lean def:gmx-arborescence
:::

Từ mỗi đỉnh $v \ne r$, các cung của $T$ cho một đường đi có hướng không lặp đỉnh, nên nó kết thúc tại $r$. Vậy $T$ là một cây khung của đồ thị nền, với mỗi cung hướng về $r$. Một khuyên là một chu trình có hướng, nên nó không bao giờ nằm trong $T$.

Ma trận Laplace bậc ra của $D$ là $L^{+} = D^{+} - A$. Ở đây $A$ đếm các cung từ $i$ tới $j$ với $i \ne j$, và $D^{+}$ là ma trận đường chéo của các bậc ra, cả hai đều không tính khuyên. Mỗi hàng của $L^{+}$ có tổng bằng 0, nhưng $L^{+}$ không nhất thiết đối xứng. Đặt $L^{+}_r$ là $L^{+}$ sau khi xóa hàng và cột của $r$.

::: theorem thm:gmx-directed-matrix-tree (Định lý ma trận-cây cho đồ thị có hướng) {lean="none: the matrix-tree theorem for directed graphs is not in Mathlib; the proof is long"}
Với mỗi đỉnh $r$ của một đồ thị có hướng $D$, $\tau_r(D) = \det L^{+}_r$.
:::

::: proof
Bỏ các khuyên; chúng không làm thay đổi vế nào. Đặt các cung là $e_1, \dots, e_m$. Định nghĩa hai ma trận $m \times n$. Ma trận $S$ có phần tử 1 tại đuôi của mỗi cung và 0 ở các chỗ khác. Ma trận $B$ có 1 tại đuôi và $-1$ tại đầu. Phần tử $(u, v)$ của $S^{\mathsf T}B$ là tổng của $B_{ev}$ trên các cung $e$ đi ra khỏi $u$. Với $v = u$ đây là bậc ra của $u$, và với $v \ne u$ nó bằng trừ số cung từ $u$ tới $v$. Vậy $L^{+} = S^{\mathsf T}B$.

Đặt $S_r$ và $B_r$ là $S$ và $B$ sau khi bỏ cột của $r$. Khi đó $L^{+}_r = S_r^{\mathsf T}B_r$, và @thm:gmx-cauchy-binet cho
$$ \det L^{+}_r = \sum_{F} \det S_r[F] \det B_r[F] , $$
trên các tập $F$ gồm $n - 1$ cung, với các hàng của $F$ theo cùng một thứ tự trong cả hai ma trận. Một thứ tự mới của các hàng đổi cả hai dấu cùng lúc, nên ta có thể chọn thứ tự. Mỗi hàng của $S_r[F]$ có nhiều nhất một số 1, và nó là hàng không với một cung đi ra khỏi $r$. Vậy $\det S_r[F] \ne 0$ chỉ khi mỗi đỉnh $v \ne r$ là đuôi của đúng một cung $h_v$ của $F$, và $r$ không là đuôi của cung nào. Xếp hàng của $h_v$ vào vị trí hàng của $v$. Khi đó $S_r[F] = I$.

Bây giờ $B_r[F]$ có phần tử 1 tại $(v, v)$ và $-1$ tại $(v, w)$ khi $h_v$ đi từ $v$ tới một đỉnh $w \ne r$. Nếu các cung $h_v$ chứa một chu trình có hướng, các hàng của các đỉnh trên chu trình có tổng là vectơ không, nên $\det B_r[F] = 0$. Nếu chúng không chứa chu trình nào, thì $F$ là một cây có hướng về gốc. Sắp thứ tự các đỉnh sao cho mỗi $v$ đứng sau đầu của $h_v$, chẳng hạn theo độ dài của đường đi tới $r$. Khi đó $B_r[F]$ là ma trận tam giác với 1 trên đường chéo, và định thức của nó bằng 1.
:::

Với một đồ thị vô hướng, thay mỗi cạnh bởi hai cung ngược chiều. Khi đó $L^{+} = L$, và một cây có hướng về gốc $r$ là một cây khung với các cạnh hướng về $r$. Vậy @thm:gmx-matrix-tree là một trường hợp riêng. @fig:gmx-arborescence cho một ví dụ.

::: figure fig:gmx-arborescence {fig=d3-gmx-arborescence width=0.8}
Bên trái: một đồ thị có hướng trên $r, 1, 2, 3$ và ma trận $L^{+}_r$ của nó, với các hàng và cột $1, 2, 3$. Định thức bằng $2 \cdot 3 = 6$. Bên phải: sáu cây có hướng về gốc $r$. Mỗi đỉnh $v \ne r$ có hai cung đi ra, cho tám cách chọn; hai cách chọn dùng cả $1 \to 2$ lẫn $2 \to 1$ chứa một chu trình.
:::

## Định lý BEST

Cho $D$ là một đồ thị có hướng có đồ thị nền liên thông, với $\deg^{+}(v) = \deg^{-}(v)$ tại mỗi đỉnh, như trong @thm:dig-euler-directed. Ở đây một khuyên được tính trong cả hai bậc. Ta đếm các chu trình Euler của $D$ như các dãy cung vòng quanh. Vậy hai chu trình là một nếu chu trình này là một phép xoay vòng của chu trình kia. Đặt $\operatorname{ec}(D)$ là số các chu trình đó. **Định lý BEST** được đặt theo tên N. G. de Bruijn, T. van Aardenne-Ehrenfest, C. A. B. Smith và W. T. Tutte [@vanaardenne1951; @smith1941].

::: theorem thm:gmx-best (Định lý BEST) {lean="none: the BEST theorem is not in Mathlib, and it needs Euler circuits of directed graphs"}
Cho $D$ là một đồ thị có hướng như trên. Khi đó với mỗi đỉnh $r$,
$$ \operatorname{ec}(D) = \tau_r(D) \prod_{v} \big(\deg^{+}(v) - 1\big)! . $$ {#eq:gmx-best}
:::

::: proof
Cố định một cung $e_0$ đi ra khỏi $r$. Mỗi chu trình Euler có đúng một phép xoay vòng bắt đầu bằng $e_0$, nên ta đếm các chu trình Euler $W$ bắt đầu bằng $e_0$ và kết thúc tại $r$. Với mỗi $v \ne r$, đặt $\ell_v$ là cung cuối cùng đi ra khỏi $v$ trong $W$.

Các cung $\ell_v$ tạo thành một cây có hướng về gốc $r$, ta gọi là $T$. Giả sử $\ell_v$ đi từ $v$ tới $w$, với $w \ne r$. Sau $\ell_v$ chu trình ở tại $w$, và vì nó kết thúc tại $r$ nên về sau nó lại rời khỏi $w$. Vậy lần rời cuối cùng khỏi $w$ đến sau lần rời cuối cùng khỏi $v$. Cùng lập luận đó chỉ ra rằng $\ell_v$ không phải là một khuyên. Dọc theo các cung của $T$, thời điểm của các lần rời cuối cùng tăng dần, nên $T$ không có chu trình có hướng.

Bây giờ ghi lại, với mỗi đỉnh, thứ tự mà $W$ dùng các cung đi ra còn lại của nó. Tại $r$ đó là $\deg^{+}(r) - 1$ cung khác $e_0$, và tại $v \ne r$ đó là các cung khác $\ell_v$. Điều này cho $\prod_v (\deg^{+}(v) - 1)!$ cách chọn. Ta chứng tỏ rằng $T$ và các thứ tự xác định $W$, và mọi $T$ cùng mọi cách chọn thứ tự đều đến từ một $W$ nào đó.

Cho $T$ và các thứ tự, bắt đầu bằng $e_0$, và tại mỗi đỉnh rời đi theo cung chưa dùng kế tiếp trong thứ tự của nó, với $\ell_v$ sau mọi cung khác. Đây là hành trình duy nhất có các dữ liệu này, nên $W$ được xác định. Khi hành trình đi vào một đỉnh $v \ne r$, nó đã dùng nhiều cung đi vào $v$ hơn số cung đi ra khỏi $v$, nên còn một cung đi ra khỏi $v$ chưa dùng. Vậy hành trình dừng tại $r$, với mọi cung đi ra khỏi $r$ đã được dùng. Giả sử một cung đi ra khỏi một đỉnh $u$ nào đó chưa được dùng. Khi đó $u \ne r$, và cung $\ell_u$, cung đến sau cùng, chưa được dùng. Đầu $w$ của nó có một cung đi vào chưa dùng. Nếu $w \ne r$, hành trình đã đi vào và rời khỏi $w$ cùng số lần, nên $w$ cũng có một cung đi ra chưa dùng, và $\ell_w$ chưa được dùng. Đi theo $T$ như vậy tới $r$. Khi đó $r$ có một cung đi vào chưa dùng, mặc dù hành trình đã đi vào $r$ đúng bằng số lần nó rời đi, tức $\deg^{+}(r) = \deg^{-}(r)$ lần. Đây là một mâu thuẫn. Vậy hành trình là một chu trình Euler, các lần rời cuối cùng của nó là các cung của $T$, và các thứ tự của nó là các thứ tự đã cho.
:::

@fig:gmx-best chạy ngược chứng minh trên một đồ thị nhỏ.

::: figure fig:gmx-best {fig=d3-gmx-best width=0.75}
Đồ thị có hướng đầy đủ trên $1, 2, 3$, với cả hai cung giữa mỗi hai đỉnh. Bên trái: cây có hướng về gốc $T = \{2 \to 1, 3 \to 1\}$ có màu và cung đầu tiên $e_0 = 1 \to 2$. Bên phải: chu trình Euler $1, 2, 3, 2, 1, 3, 1$ mà nó cho, với các cung được đánh số theo thứ tự. Ở đây $\tau_1 = 3$ và mọi bậc ra bằng 2, nên $\operatorname{ec} = 3$.
:::

## Đếm các dãy de Bruijn

Một chu trình Euler của đồ thị de Bruijn $B(k, n)$ trong @def:dig-de-bruijn-graph cho một dãy de Bruijn, và mỗi dãy đến từ đúng một chu trình. Vậy số dãy de Bruijn, sai khác một phép xoay vòng, là $\operatorname{ec}(B(k, n))$.

::: proposition prop:gmx-de-bruijn-count (Số dãy de Bruijn) {lean="none: rests on the BEST theorem"}
Với $k \ge 2$ và $n \ge 2$ có đúng $(k!)^{k^{n-1}}/k^n$ dãy de Bruijn ứng với $k$ và $n$, sai khác một phép xoay vòng.
:::

::: proof
Đặt $N = k^{n-1}$ là số đỉnh và $A$ là ma trận kề của $B(k, n)$, với các khuyên được tính trên đường chéo. Từ mỗi từ tới mỗi từ có đúng một hành trình độ dài $n - 1$: nó thêm lần lượt từng chữ của từ thứ hai. Vậy $A^{n-1} = J$. Mỗi hàng của $A$ có tổng bằng $k$, nên $AJ = kJ$. Khi đó $A^{n-1}(A - kI) = AJ - kJ = 0$, và mỗi trị riêng của $A$ bằng 0 hoặc $k$. Vết của $A$ là số khuyên, bằng $k$. Vậy $k$ là một trị riêng một lần, 0 là trị riêng $N - 1$ lần, và $\det(xI - A) = x^{N-1}(x - k)$.

Mọi bậc ra đều bằng $k$, nên $L^{+} = kI - A$ và $\det(xI - L^{+}) = x(x - k)^{N-1}$. Theo @prop:eig-charpoly-coefficients hệ số của $x$ bằng $(-1)^{N-1}$ nhân với tổng các định thức con chính cỡ $N - 1$, chính là các số $\det L^{+}_r = \tau_r$. Vậy $\sum_r \tau_r = k^{N-1}$. Theo @thm:gmx-best, $\tau_r$ bằng $\operatorname{ec}$ chia cho một tích không phụ thuộc vào $r$, nên mọi $\tau_r$ bằng nhau, và $\tau_r = k^{N-1}/N = k^{N-n}$. Khi đó
$$ \operatorname{ec}(B(k, n)) = k^{N-n} \big((k-1)!\big)^{N} = \frac{(k!)^{N}}{k^n} . $$
:::

Với $k = 2$ số này là $2^{2^{n-1} - n}$, phép đếm của de Bruijn trong Chương 9. Với $k = 2$ và $n = 3$ nó cho 2, và với $k = 3$ và $n = 2$ nó cho 24. Hàm `EulerCircuits` trong `examples/D3/spectral` tính vế phải của @eq:gmx-best. Các phép thử so sánh nó với một phép tìm kiếm trên mọi chu trình, và với công thức cho bảy cặp $(k, n)$.

::: check chk:gmx-best
1. Tìm $\tau_r$ cho chu trình có hướng trên $n$ đỉnh, và kiểm tra @eq:gmx-best cho nó.
2. Hai khuyên tại một đỉnh tạo thành một đồ thị có hướng. Đếm các chu trình Euler của nó bằng @eq:gmx-best.
3. Một đồ thị có hướng có hai cung từ 1 tới 2 và hai cung từ 2 tới 1. Tìm $\tau_1$ và $\operatorname{ec}$, và liệt kê các chu trình.
:::
