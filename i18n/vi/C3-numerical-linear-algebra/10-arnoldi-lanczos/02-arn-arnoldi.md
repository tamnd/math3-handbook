---
title: Quá trình Arnoldi
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/02-arn-arnoldi.md
source_hash: "d1672dce"
translator: agent
reviewed_by: ""
---

Các vectơ $v, Av, A^{2} v, \dots$ quay dần về phía vectơ riêng trội, như trong phương pháp lũy thừa, nên chúng là một cơ sở kém của $\mathcal{K}_k(A, v)$. Thay vào đó, A2 đã dựng một cơ sở trực chuẩn bằng Gram-Schmidt (@prop:nla-arnoldi). Ta nhắc lại phương pháp này và gọi cơ sở của nó là $v_1, \dots, v_k$, vì $Q$ sẽ chỉ các nhân tử của các bước QR.

## Quá trình và hệ thức của nó

Cho $A$ là một ma trận thực cỡ $n \times n$ và $v \ne 0$. Mỗi bước nhân vectơ cơ sở mới nhất với $A$ và trực giao hóa tích đó với mọi vectơ trước. Với Gram-Schmidt cải biên, phiên bản của A1 trừ đi từng hình chiếu ngay lập tức, đây là **quá trình Arnoldi**.

::: algorithm alg:arn-arnoldi (Quá trình Arnoldi với Gram-Schmidt cải biên)
1. $v_1 \leftarrow v / \lVert v \rVert$
2. với $j = 1, 2, \dots, k$
3. | $w \leftarrow A v_j$
4. | với $i = 1, \dots, j$
5. | | $h_{ij} \leftarrow v_i^{\mathsf T} w$, $\ w \leftarrow w - h_{ij} v_i$
6. | $h_{j + 1, j} \leftarrow \lVert w \rVert$
7. | nếu $h_{j + 1, j} = 0$, dừng
8. | $v_{j + 1} \leftarrow w / h_{j + 1, j}$
:::

Hàm Go `Arnoldi` của `examples/C3/krylov` coi $h_{j + 1, j} \le 10^{-12} \lVert A v_j \rVert$ là bằng không. Các số $h_{ij}$ với $i \le j + 1$ lập thành một ma trận Hessenberg trên $\tilde{H}_k$ cỡ $(k + 1) \times k$, và $H_k$ là phần vuông của nó, gồm $k$ hàng đầu. Định lý sau là @prop:nla-arnoldi với $Q_k$ được đổi tên thành $V_k$, và với dạng của hệ thức dùng $\tilde{H}_k$.

::: theorem thm:arn-arnoldi-relation (Hệ thức Arnoldi) {lean="none: the statement is about the whole run of the Arnoldi process with its stopping test, and Mathlib has no Arnoldi process"}
Giả sử quá trình Arnoldi chạy $k$ bước mà không dừng. Khi đó $v_1, \dots, v_k$ là một cơ sở trực chuẩn của $\mathcal{K}_k(A, v)$, và với $V_k = [v_1 \cdots v_k]$,
$$ A V_k = V_{k + 1} \tilde{H}_k = V_k H_k + h_{k + 1, k} \, v_{k + 1} e_k^{\mathsf T} , \qquad H_k = V_k^{\mathsf T} A V_k . $$ {#eq:arn-arnoldi}
:::

::: proof
Trước hết ta chứng minh rằng Gram-Schmidt cải biên tính $h_{ij} = v_i^{\mathsf T} A v_j$, tức là các số của Gram-Schmidt cổ điển. Khi dòng 5 tính $h_{ij}$, vectơ là $w = A v_j - \sum_{l < i} h_{lj} v_l$. Nếu $v_1, \dots, v_j$ trực chuẩn thì $v_i^{\mathsf T} v_l = 0$ với $l < i$, nên $v_i^{\mathsf T} w = v_i^{\mathsf T} A v_j$.

Ta chứng minh bằng quy nạp theo $j$ rằng $v_1, \dots, v_j$ là một cơ sở trực chuẩn của $\mathcal{K}_j(A, v)$. Với $j = 1$ điều này đúng. Giả sử nó đúng với $j$. Sau dòng 5,
$$ w = A v_j - \sum_{l = 1}^{j} h_{lj} v_l , \qquad v_i^{\mathsf T} w = h_{ij} - h_{ij} = 0 \quad (i \le j) . $$
Vậy $v_{j + 1} = w / h_{j + 1, j}$ là một vectơ đơn vị trực giao với $v_1, \dots, v_j$. Mỗi $v_l$ nằm trong $\mathcal{K}_j$, nên $A v_j \in A \mathcal{K}_j \subseteq \mathcal{K}_{j + 1}$, và $v_{j + 1} \in \mathcal{K}_{j + 1}$. Không gian $\mathcal{K}_{j + 1}$ có số chiều nhiều nhất $j + 1$ và chứa $j + 1$ vectơ trực chuẩn, nên chúng là một cơ sở.

Định nghĩa của $v_{j + 1}$ cho $A v_j = \sum_{i = 1}^{j + 1} h_{ij} v_i$. Đây là cột $j$ của $V_{k + 1} \tilde{H}_k$, và điều đó chứng minh đẳng thức thứ nhất. Đẳng thức thứ hai tách riêng hàng cuối của $\tilde{H}_k$. Nhân bên trái nó với $V_k^{\mathsf T}$ và dùng $V_k^{\mathsf T} V_k = I$ và $V_k^{\mathsf T} v_{k + 1} = 0$ để được $H_k = V_k^{\mathsf T} A V_k$.
:::

@fig:arn-arnoldi-shape cho thấy các hình dạng trong @eq:arn-arnoldi. Ma trận lớn $A$ chỉ xuất hiện trong tích với ma trận cao và hẹp $V_k$. Ma trận Hessenberg nhỏ $H_k$ là ma trận, trong cơ sở $v_1, \dots, v_k$, của toán tử $A$ thu hẹp trên $\mathcal{K}_k$ rồi theo sau bởi phép chiếu trực giao lên $\mathcal{K}_k$.

::: figure fig:arn-arnoldi-shape {fig=c3-arn-arnoldi-shape width=0.85}
Các hình dạng trong hệ thức Arnoldi $A V_k = V_{k + 1} \tilde{H}_k$ với $k = 4$. Ma trận $A$ cỡ $n \times n$ nhân với ma trận $V_k$ cỡ $n \times k$ bằng ma trận $V_{k + 1}$ cỡ $n \times (k + 1)$ nhân với ma trận Hessenberg trên $\tilde{H}_k$ cỡ $(k + 1) \times k$. Các phần tử tô đậm của $\tilde{H}_4$ khác không, và hàng cuối của nó có một phần tử duy nhất $h_{5, 4}$.
:::

Trong số học chính xác, Gram-Schmidt cổ điển và cải biên cho cùng các $h_{ij}$, như phép chứng minh cho thấy. Trong dấu phẩy động, Gram-Schmidt cải biên giữ cơ sở gần trực giao hơn, nhưng nó vẫn mất tính trực giao khi các cột của ma trận Krylov gần phụ thuộc. Một dạng dùng các phép phản xạ Householder tốn khoảng gấp đôi và giữ $V_k$ trực giao đến độ chính xác làm việc. Thay vào đó, nhiều chương trình chạy Gram-Schmidt hai lần trong mỗi bước (@sec:arn-finite).

## Sự đổ vỡ

Quá trình dừng ở dòng 7 khi $h_{j + 1, j} = 0$. Đây là một sự kiện may mắn.

::: proposition prop:arn-breakdown (Đổ vỡ nghĩa là có một không gian con bất biến) {lean="none: the statement is about the run of the Arnoldi process and the minimal polynomial of a vector, and Mathlib has no Arnoldi process"}
Giả sử quá trình Arnoldi chạy $j - 1$ bước mà không dừng. Khi đó $h_{j + 1, j} = 0$ khi và chỉ khi $\mathcal{K}_j(A, v)$ bất biến dưới $A$. Điều này xảy ra đúng khi $j$ là bậc của đa thức tối tiểu của $v$, tức là đa thức monic $p$ có bậc nhỏ nhất với $p(A) v = 0$. Trong trường hợp này $A V_j = V_j H_j$, mọi trị riêng của $H_j$ là một trị riêng của $A$, và $V_j s$ là một vectơ riêng của $A$ với mọi vectơ riêng $s$ của $H_j$.
:::

Phép chứng minh là @exr:arn-breakdown.

## Chi phí

Bước $j$ tốn một phép nhân với $A$, $j$ tích trong và $j$ phép cập nhật $w - h_{ij} v_i$, mỗi cái $2n$ flop, cùng $3n$ flop nữa cho chuẩn và phép chia tỉ lệ. Vậy $k$ bước tốn $k$ phép nhân và
$$ \sum_{j = 1}^{k} (4 n j + 3 n) = 2 n k (k + 1) + 3 n k \approx 2 n k^{2} $$
flop. Bộ nhớ là $k + 1$ vectơ của $V_{k + 1}$ và ma trận nhỏ $\tilde{H}_k$. Chi phí của phép trực giao hóa tăng như $k^{2}$, và nó sớm vượt chi phí của các phép nhân. @exr:arn-arnoldi-cost tính các con số với $n = 10^{6}$. Sự tăng này là lý do của các lần khởi động lại ở @sec:arn-restart, và của hệ thức truy hồi ngắn ở @sec:arn-lanczos khi $A$ đối xứng.

::: check chk:arn-arnoldi
1. Chạy một bước Arnoldi với $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $v = e_1$. $h_{11}$, $h_{21}$ và $v_2$ bằng bao nhiêu?
2. Vì sao phần tử $h_{ij}$ bằng không khi $i > j + 1$?
3. 50 bước Arnoldi cần bao nhiêu bộ nhớ với $n = 10^{6}$, tính theo megabyte?
:::
