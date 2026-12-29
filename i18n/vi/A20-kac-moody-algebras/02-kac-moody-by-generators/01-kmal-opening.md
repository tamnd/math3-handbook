---
title: "Một ma trận biết những gì"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/01-kmal-opening.md
source_hash: "8c110940"
translator: agent
reviewed_by: ""
---

Một đại số Lie đơn cho một ma trận Cartan. Ta thử đi theo chiều ngược lại. Sáu phần tử sinh và vài quy tắc cho $\mathfrak{sl}_3$, và cũng các quy tắc ấy với một ma trận khác cho các móc không bao giờ dừng.

Trong $\mathfrak{sl}_3(\mathbb{C})$, ta viết $E_{ij}$ cho ma trận có $1$ tại vị trí $(i, j)$ và $0$ ở mọi chỗ khác. Đặt
$$ e_1 = E_{12}, \quad e_2 = E_{23}, \quad f_1 = E_{21}, \quad f_2 = E_{32}, \quad h_1 = E_{11} - E_{22}, \quad h_2 = E_{22} - E_{33} . $$
Với ma trận $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, sáu ma trận này thỏa
$$ [e_i, f_j] = \delta_{ij} h_i, \qquad [h_i, h_j] = 0, \qquad [h_i, e_j] = a_{ij} e_j, \qquad [h_i, f_j] = -a_{ij} f_j . $$ {#eq:kmal-rules}
Chẳng hạn $[h_1, e_2] = (E_{11} - E_{22})E_{23} - E_{23}(E_{11} - E_{22}) = -E_{23} = a_{12} e_2$. Các móc của các $e_i$ cho một phần tử mới $[e_1, e_2] = E_{13}$, rồi $[e_1, E_{13}] = [e_2, E_{13}] = 0$. Vậy các móc dừng tại chiều cao $2$, và sáu phần tử sinh cùng $E_{13}$ và $E_{31}$ sinh ra cả tám chiều của $\mathfrak{sl}_3$. Ma trận $A$ là chuyển vị của ma trận Cartan của A9, như Chương 1 giải thích.

Bây giờ ta giữ các quy tắc @eq:kmal-rules và đổi ma trận thành $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$. Giả sử một đại số Lie chứa các phần tử $e_i, f_i, h_i$ thỏa các quy tắc này, và $e_2 \neq 0$. Đặt $x_k = (\operatorname{ad} e_1)^k e_2$, một phần tử bậc $(k, 1)$: nó chứa $e_1$ đúng $k$ lần và $e_2$ đúng một lần. Đồng nhất thức Jacobi cho $[f_1, [e_1, y]] = -[h_1, y] + [e_1, [f_1, y]]$, và $[h_1, x_k] = (a_{12} + 2k) x_k$. Vì $[f_1, e_2] = 0$, quy nạp theo $k$ cho
$$ [f_1, x_k] = -k(a_{12} + k - 1)\, x_{k-1} \qquad (k \ge 1) . $$ {#eq:kmal-string}
Với $a_{12} = -2$, đẳng thức này thành $[f_1, x_1] = 2e_2$ và $[f_1, x_2] = 2x_1$. Vậy $x_1 \neq 0$ và $x_2 = [e_1, [e_1, e_2]] \neq 0$: bậc $(2, 1)$ không rỗng, trong khi ở $\mathfrak{sl}_3$ nó rỗng.

Với $k = 3$, thừa số trong @eq:kmal-string bằng $0$, và các quy tắc không nói gì về $x_3$. Ta phải quyết định những móc nào triệt tiêu. Chương này cho một phần tử bằng không khi và chỉ khi nó sinh ra một iđêan có giao với bao tuyến tính của các $h_i$ bằng $0$. Với cách chọn này $x_3 = 0$ (@sec:kmal-serre), nhưng các móc vẫn đi tiếp ở những bậc khác, như @fig:kmal-opening cho thấy. Một máy tính tìm được một phần tử khác không ở mỗi bậc $(k, k)$ và $(k, k \pm 1)$ cho tới chiều cao $12$ (@sec:kmal-examples), và Chương 5 chứng minh rằng đại số này có chiều vô hạn.

::: check chk:kmal-opening
Trong $\mathfrak{sl}_3$, hãy tính $[f_2, [e_1, e_2]]$ theo hai cách: bằng ma trận, và bằng các quy tắc @eq:kmal-rules cùng đồng nhất thức Jacobi.
:::
