---
title: Định lý ma trận và cây
source: content/D1-discrete-mathematics/11-trees/07-matrix-tree-theorem.md
source_hash: "ad15eac9"
translator: agent
reviewed_by: ""
---

Công thức Cayley đếm các cây khung của đồ thị đầy đủ. Với các đồ thị khác, một danh sách mọi cây khung chẳng mấy chốc trở nên quá dài: đồ thị hình lập phương $Q_3$ có 384 cây khung. Năm 1847 Kirchhoff đã tìm ra một cách đếm bằng định thức [@kirchhoff1847]. Ông nghiên cứu dòng điện trong các mạng dây dẫn, và các cây khung xuất hiện trong lời giải các phương trình của ông. Mục tiếp theo phát biểu định lý của ông bằng các ma trận của A1.

## Cây và định thức {#sec:tree-matrix-tree-link link=A1}

Mục này dùng định thức từ A1. Cho $G$ là một đồ thị có các đỉnh $1, \dots, n$. [[graph-laplacian|Ma trận Laplace]] của nó là $L = D - A$, trong đó $A$ là [[adjacency-matrix]] và $D$ là ma trận đường chéo của các bậc. Vậy $L_{vv} = \deg v$, $L_{uv} = -1$ khi $u$ và $v$ kề nhau, và $L_{uv} = 0$ trong các trường hợp còn lại. Tổng mỗi hàng của $L$ bằng 0, nên $\det L = 0$. Số cây nằm trong một [[determinant|định thức]] nhỏ hơn.

::: theorem thm:tree-matrix-tree (Định lý ma trận và cây) {lean="none: the matrix-tree theorem is not in Mathlib; Mathlib has the Laplacian `SimpleGraph.lapMatrix`, but not the Cauchy-Binet formula"}
Cho $G$ là một đồ thị có các đỉnh $1, \dots, n$ và ma trận Laplace $L$. Cho $L_v$ là ma trận còn lại khi xóa hàng và cột của đỉnh $v$ khỏi $L$. Khi đó $\tau(G) = \det L_v$ với mỗi đỉnh $v$.
:::

Vậy mỗi [[minor|định thức con]] cấp $n - 1$ trên đường chéo của $L$ có cùng một giá trị, và giá trị này là số cây khung. Nếu $G$ không liên thông thì giá trị đó bằng 0. Ở đây ta không chứng minh định lý. Hai chứng minh ngắn dùng công thức Cauchy-Binet cho $L = B^{\mathsf T} B$, với ma trận liên thuộc $B$ của A1, hoặc dùng quy nạp theo số cạnh. Phần ghi chú của chương này đưa ra các nguồn tham khảo.

Với đồ thị đầy đủ $K_4$, mỗi đỉnh có bậc 3. Xóa hàng và cột của đỉnh 4:
$$ \det L_4 = \det \begin{bmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 3 \end{bmatrix} = 16 = 4^{4-2} , $$
đúng như công thức Cayley nói. Với $K_4$ bỏ đi cạnh $34$, lấy $v = 1$. Các đỉnh 2, 3, 4 có các bậc 3, 2, 2, và
$$ \det L_1 = \det \begin{bmatrix} 3 & -1 & -1 \\ -1 & 2 & 0 \\ -1 & 0 & 2 \end{bmatrix} = 12 - 2 - 2 = 8 , $$
là số đếm của @ex:tree-count-small. Với chu trình $C_4$, ma trận rút gọn có 2 trên đường chéo và $-1$ ngay cạnh đường chéo, và định thức của nó là $4 = \tau(C_4)$.

Định thức của một ma trận cấp $n - 1$ cần khoảng $n^3$ bước khi tính bằng phép khử. Vậy định lý cho $\tau(G)$ của một đồ thị có một nghìn đỉnh trong thời gian ngắn, trong khi bản thân số cây khung có thể có hàng nghìn chữ số.

::: check chk:tree-matrix-tree
1. Viết ma trận Laplace của đường đi $(1, 2, 3)$ và tìm $\det L_2$.
2. $\det L_v$ bằng bao nhiêu với hình sao $K_{1,3}$, với mỗi $v$?
3. Cho $G$ là đồ thị gồm hai tam giác có chung một đỉnh. Hãy dùng @chk:tree-spanning để đoán trước $\det L_v$.
:::
