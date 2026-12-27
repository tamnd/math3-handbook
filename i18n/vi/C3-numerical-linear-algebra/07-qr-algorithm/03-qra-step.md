---
title: Bước QR trên một ma trận Hessenberg
source: content/C3-numerical-linear-algebra/07-qr-algorithm/03-qra-step.md
source_hash: "275a188b"
translator: agent
reviewed_by: ""
---

A2 đã thực hiện một bước QR trên một ma trận Hessenberg trên $H$ bằng các phép quay phẳng (@thm:nla-qr-step). Với [[givens-rotation|phép quay]] $G_k$ theo các tọa độ $k$ và $k + 1$,
$$ R = G_{n - 1}^{\mathsf T} \cdots G_1^{\mathsf T} (H - s I) , \qquad Q = G_1 \cdots G_{n - 1} , \qquad H' = R Q + s I = Q^{\mathsf T} H Q . $$ {#eq:qra-step}
Phép quay $G_k^{\mathsf T}$ khử phần tử $(k + 1, k)$ dựa vào phần tử $(k, k)$ của ma trận hiện tại. Mục này đếm chi phí, và chứng minh định lý cho phép chạy bước QR mà không cần lập $H - sI$.

## Chi phí

::: proposition prop:qra-step-cost (Chi phí của một bước QR) {lean="none: một phép đếm flop, và cuốn sách không có mô hình chi phí của thuật toán trong Lean"}
Cho $H$ là ma trận Hessenberg trên cấp $n$. Bước @eq:qra-step tốn $6 n^{2} + O(n)$ flop, và việc cập nhật một ma trận $Z \leftarrow Z Q$ có $n$ hàng tốn thêm $6 n^{2}$. Ma trận $H'$ là Hessenberg trên. Nếu $H$ là ma trận ba đường chéo đối xứng thì $H'$ cũng vậy, và bước này tốn $O(n)$ flop.
:::

::: proof
Một phép quay thay đổi hai hàng hoặc hai cột với 6 flop cho mỗi cặp phần tử. Phép quay $G_k^{\mathsf T}$ tác động lên các hàng $k$ và $k + 1$, vốn bằng không trước cột $k$, nên nó tốn $6 (n - k + 1)$ flop. Sau đó $G_k$ tác động lên các cột $k$ và $k + 1$ của tích hiện tại. Ở đó chỉ các hàng $1, \dots, k + 1$ khác không, nên nó tốn $6 (k + 1)$ flop. Tổng theo $k$ là $3 n^{2} + 3 n^{2} + O(n)$.

Tích $R G_1 \cdots G_k$ có mẫu tam giác của $R$ cộng thêm các phần tử $(j + 1, j)$ với $j \le k$. Phép quay $G_k$ tổ hợp các cột $k$ và $k + 1$, và phần tử khác không mới duy nhất nó có thể tạo ra nằm ở $(k + 1, k)$. Vậy $H'$ là Hessenberg. Nếu $H$ đối xứng thì $H' = Q^{\mathsf T} H Q$ cũng vậy, và một ma trận Hessenberg đối xứng là ma trận ba đường chéo. Khi đó mỗi phép quay chạm tới một số bị chặn các phần tử, nên bước này tốn $O(n)$.
:::

Một bước tốn khoảng $n^{2}$ nhân với một hằng số nhỏ, so với $10 n^{3} / 3$ cho phép rút gọn. Với vài bước cho mỗi trị riêng, tổng chi phí các bước là cỡ $n^{3}$. @fig:qra-step-givens cho thấy các phép quay với $n = 6$.

::: figure fig:qra-step-givens {fig=c3-qra-step-givens width=1.0}
Một bước QR trên một ma trận Hessenberg $6 \times 6$. Các phép quay $G_1^{\mathsf T}, \dots, G_5^{\mathsf T}$ từ bên trái biến $H$ thành ma trận tam giác $R$. Các phép quay $G_1, G_2, \dots$ từ bên phải mỗi phép đưa trở lại một phần tử dưới đường chéo, và $H'$ lại là Hessenberg. Các ô màu nhấn đánh dấu các hàng hoặc cột mà phép quay cuối cùng đã thay đổi.
:::

## Ma trận Hessenberg không rút gọn

::: definition def:qra-unreduced (Ma trận Hessenberg không rút gọn)
Một ma trận Hessenberg trên $H$ là một **ma trận Hessenberg không rút gọn** nếu $h_{j + 1, j} \ne 0$ với $j = 1, \dots, n - 1$.
:::

::: lean def:qra-unreduced
:::

Ma trận Hessenberg không rút gọn là trường hợp quan trọng. Nếu $h_{k + 1, k} = 0$ thì $H$ là tam giác trên theo khối, và các trị riêng của nó là các trị riêng của hai khối đường chéo. Bài toán tách ra, và ta xử lý các khối riêng rẽ.

Một $H$ không rút gọn không có trị riêng nào với hai vectơ riêng độc lập. Thật vậy, $n - 1$ cột đầu của $H - \lambda I$ có các phần tử khác không $h_{21}, \dots, h_{n, n - 1}$ trên một đường chéo nằm dưới một tam giác, nên chúng độc lập. Do đó hạng của $H - \lambda I$ ít nhất là $n - 1$.

Một dịch chuyển chính xác tách ma trận trong một bước. Cho $H$ không rút gọn và $\lambda$ là một trị riêng. Trong @eq:qra-step với $s = \lambda$, phép quay $G_k^{\mathsf T}$ làm $r_{kk}$ bằng độ dài của một vectơ có phần tử thứ hai là $h_{k + 1, k}$. Vậy $r_{kk} \ne 0$ với $k < n$, và vì $R$ suy biến nên $r_{nn} = 0$. Hàng cuối của $R Q$ bằng không, và hàng cuối của $H'$ là $\lambda e_n^{\mathsf T}$. Một dịch chuyển tốt là một trị riêng gần đúng, và nó gần như tách ma trận.

## Định lý Q ẩn

::: theorem thm:qra-implicit-q (Định lý Q ẩn) {lean="none: chứng minh dựng từng cột của Q từ một dãy Krylov, và Mathlib không có ma trận Krylov, cũng không có tính duy nhất của phân tích QR"}
Cho $Q$ và $V$ trực giao, và cho $H = Q^{\mathsf T} A Q$ và $G = V^{\mathsf T} A V$ là Hessenberg trên. Cho $H$ không rút gọn và $Q e_1 = V e_1$. Khi đó $V = Q D$ với một ma trận chéo $D$ có các phần tử $\pm 1$, và $G = D H D$. Nói riêng, $\lvert g_{j + 1, j} \rvert = \lvert h_{j + 1, j} \rvert$ với mọi $j$.
:::

::: proof
Đặt $q_1 = Q e_1$ và gọi $K = [q_1, A q_1, \dots, A^{n - 1} q_1]$ là ma trận Krylov. Từ $A Q = Q H$ ta được $A^{j} q_1 = Q H^{j} e_1$, nên $K = Q K_H$ với $K_H = [e_1, H e_1, \dots, H^{n - 1} e_1]$. Vì $H$ là Hessenberg, $H^{j} e_1$ bằng không bên dưới hàng $j + 1$. Phần tử thứ $j + 1$ của nó là $h_{21} h_{32} \cdots h_{j + 1, j}$. Vậy $K_H$ là tam giác trên, và nó khả nghịch vì $H$ không rút gọn.

Tương tự, $K = V K_G$ với một $K_G$ tam giác trên, vì $V e_1 = q_1$. Vì $K$ khả nghịch nên $K_G$ cũng vậy. Bây giờ $K = Q K_H = V K_G$ là hai phân tích QR của cùng một ma trận khả nghịch. Phân tích này duy nhất sai khác dấu, nên $V = Q D$ với $D$ chéo và $D^{2} = I$. Khi đó $G = V^{\mathsf T} A V = D Q^{\mathsf T} A Q D = D H D$, và $g_{ij} = d_i d_j h_{ij}$.
:::

**Định lý Q ẩn** nói rằng cột đầu của $Q$ xác định toàn bộ bước QR. Mọi phép đồng dạng trực giao đưa $H$ trở về dạng Hessenberg, và có cột đầu là $Q e_1$, đều cho $H'$ sai khác dấu.

Bước @eq:qra-step có $Q e_1 = G_1 e_1$, vì $G_2, \dots, G_{n - 1}$ không chạm tới tọa độ đầu. Phép quay $G_1$ được xác định bởi cột đầu của $H - s I$, là $(h_{11} - s, h_{21}, 0, \dots, 0)^{\mathsf T}$. Bước ẩn diễn ra như sau.

1. Tìm $G_1$ từ $h_{11} - s$ và $h_{21}$, và lập $G_1^{\mathsf T} H G_1$. Phép quay bên phải đặt một phần tử khác không, chỗ phình, tại $(3, 1)$.
2. Với $k = 2, \dots, n - 1$, tìm $G_k$ khử chỗ phình tại $(k + 1, k - 1)$ dựa vào $(k, k - 1)$, và lập $G_k^{\mathsf T} (\cdot) G_k$. Chỗ phình dời tới $(k + 2, k)$.
3. Sau $G_{n - 1}$, chỗ phình rơi ra khỏi cuối ma trận, và ma trận là Hessenberg.

Dịch chuyển chỉ đi vào qua $G_1$. Ma trận $H - s I$ không bao giờ được lập, nên một dịch chuyển lớn không làm mất độ chính xác ở các phần tử nhỏ của $H$. Định lý Q ẩn cho $H'$ sai khác dấu miễn là $H'$ không rút gọn. Nếu không, ma trận đã tách ra, và đó là điều ta muốn. @sec:qra-francis dùng cùng ý tưởng với hai dịch chuyển.

::: check chk:qra-step
1. Một bước QR trên một ma trận Hessenberg cấp 1000 tốn bao nhiêu flop, khi có và không có cập nhật $Z$?
2. Chứng minh rằng ma trận có các hàng $(1, 2)$ và $(0, 3)$ là rút gọn, và đọc ra các trị riêng của nó.
3. Trong bước ẩn trên một ma trận $4 \times 4$, chỗ phình nằm ở đâu sau $G_1$ và sau $G_2$?
:::
