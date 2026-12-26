---
title: Rút gọn về dạng Hessenberg
source: content/C3-numerical-linear-algebra/07-qr-algorithm/02-qra-hessenberg.md
source_hash: "4111f338"
translator: agent
reviewed_by: ""
---

Một bước QR trên một ma trận đầy $n \times n$ tốn một phân tích QR và một phép nhân, cỡ $n^{3}$ flop. Với $n$ bước trở lên, thuật toán sẽ tốn cỡ $n^{4}$. Cách khắc phục là trước hết đưa ma trận về một dạng mà bước QR giữ nguyên và làm cho bước đó rẻ.

## Dạng Hessenberg

A2 đã định nghĩa một [[hessenberg-matrix|ma trận Hessenberg]] trên bởi $h_{ij} = 0$ với $i > j + 1$ (@def:nla-hessenberg), và chứng minh rằng mọi ma trận vuông thực đều đồng dạng trực giao với một ma trận như vậy (@thm:nla-hessenberg). Một ma trận Hessenberg là tam giác, trừ một đường chéo phụ. Nó có khoảng $n^{2} / 2$ phần tử có thể khác không, so với $n^{2}$ của một ma trận đầy.

Vì sao không đi hết đến một ma trận tam giác? Một phép phản xạ $P_1$ khử cột 1 bên dưới đường chéo tác động lên mọi hàng. Khi đó phép nhân với $P_1$ bên phải trộn cột 1 với các cột khác và lấp đầy nó trở lại. Một dạng tam giác sẽ cho các trị riêng sau một số hữu hạn bước, điều mà không thuật toán nào làm được với $n \ge 5$. Theo định lý Abel và Ruffini, không có công thức nào dùng một số hữu hạn phép toán số học và phép khai căn cho được nghiệm của mọi đa thức bậc 5.

Thay vào đó, phép phản xạ tác động lên các hàng $2, \dots, n$ khử cột 1 bên dưới hàng 2. Phép nhân với nó bên phải thay đổi các cột $2, \dots, n$ và không chạm tới cột 1. Các số không được giữ nguyên, và cùng ý tưởng đó dùng được cho mỗi cột tiếp theo.

## Phép rút gọn

**Rút gọn về dạng Hessenberg** áp dụng ý tưởng này lần lượt từng cột.

::: theorem thm:qra-hessenberg-reduction (Rút gọn về dạng Hessenberg) {lean="none: the statement is about a sequence of Householder reflections and counts flops and rounding errors, and the book has no model of the cost or of floating point in Lean"}
Cho $A$ là một ma trận thực $n \times n$. Với $k = 1, \dots, n - 2$, gọi $P_k$ là phép phản xạ Householder theo các tọa độ $k + 1, \dots, n$ khử các phần tử $k + 2, \dots, n$ của cột $k$ của $P_{k - 1} \cdots P_1 A P_1 \cdots P_{k - 1}$. Khi đó
$$ H = Q^{\mathsf T} A Q , \qquad Q = P_1 P_2 \cdots P_{n - 2} , $$ {#eq:qra-hessenberg}
là ma trận Hessenberg trên. Phép rút gọn tốn $10 n^{3} / 3 + O(n^{2})$ flop, và việc lập $Q$ tốn thêm $4 n^{3} / 3$. Nếu $A$ đối xứng thì $H$ là ma trận ba đường chéo đối xứng và phép rút gọn tốn $4 n^{3} / 3 + O(n^{2})$ flop. Trong số học dấu phẩy động, $\hat H$ tính được thỏa mãn $\hat H = Q_0^{\mathsf T} (A + E) Q_0$ với một $Q_0$ trực giao chính xác và $\lVert E \rVert_F \le c n^{2} u \lVert A \rVert_F$, với một hằng số $c$ vừa phải.
:::

::: proof
Sau $k - 1$ bước, các cột $1, \dots, k - 1$ đã ở dạng Hessenberg. Phép phản xạ $P_k$ là ánh xạ đồng nhất trên các tọa độ $1, \dots, k$. Bên trái, nó thay đổi các hàng $k + 1, \dots, n$, nơi các cột $1, \dots, k - 1$ đã bằng không, và nó khử cột $k$ bên dưới hàng $k + 1$. Bên phải, nó thay đổi các cột $k + 1, \dots, n$ và không thay đổi các cột $1, \dots, k$. Vậy các số không của $k$ cột đầu được giữ lại, và sau $n - 2$ bước ma trận là Hessenberg. Mỗi bước là một phép đồng dạng trực giao, và điều đó cho @eq:qra-hessenberg.

Gọi $m = n - k$ là độ dài của phép phản xạ. Áp dụng $I - \beta v v^{\mathsf T}$ cho một ma trận có $m$ hàng và $r$ cột tốn $4 m r$ flop: $2 m r$ cho $v^{\mathsf T} B$ và $2 m r$ cho phép cập nhật. Bước $k$ áp dụng nó bên trái cho khoảng $m$ cột và bên phải cho cả $n$ hàng. Chi phí là khoảng $4 m^{2} + 4 n m$, và
$$ \sum_{m = 1}^{n - 1} (4 m^{2} + 4 n m) = \frac{4 n^{3}}{3} + 2 n^{3} + O(n^{2}) = \frac{10 n^{3}}{3} + O(n^{2}) . $$
Tích lũy $Q = P_1 \cdots P_{n - 2}$ theo chiều ngược, từ $P_{n - 2}$ đến $P_1$. Khi $P_k$ được áp dụng, tích của các phép phản xạ sau nó là ánh xạ đồng nhất bên ngoài khối cuối của nó. Vậy $P_k$ chỉ thay đổi khối cấp $m$ đó, với chi phí $4 m^{2}$, và tổng là $4 n^{3} / 3$. Tích lũy theo chiều xuôi sẽ thay đổi $n$ hàng ở mỗi bước và tốn $2 n^{3}$.

Nếu $A$ đối xứng thì $H = Q^{\mathsf T} A Q$ cũng vậy, và một ma trận Hessenberg đối xứng là ma trận ba đường chéo. Khi đó phép đồng dạng có dạng $P A P = A - v w^{\mathsf T} - w v^{\mathsf T}$ với $p = \beta A v$ và $w = p - (\beta p^{\mathsf T} v / 2) v$. Tích $A v$ tốn $2 m^{2}$ flop và việc cập nhật một tam giác tốn $2 m^{2}$, nên tổng là $\sum 4 m^{2} = 4 n^{3} / 3 + O(n^{2})$.

Về sai số, mỗi phép nhân trong $2 (n - 2)$ phép nhân với một phép phản xạ tính được là phép nhân chính xác với một phép phản xạ trực giao gần đó của một ma trận bị nhiễu bởi $\tilde\gamma_{cn}$ lần chuẩn Frobenius của nó. Đây là phép phân tích theo cột đứng sau @thm:qrl-householder-stable. Các nhân tử trực giao không làm đổi chuẩn Frobenius, nên các nhiễu cộng lại thành $2 (n - 2) \tilde\gamma_{cn} \lVert A \rVert_F$ [@higham2002, Section 19.3].
:::

Cận sai số ngược này là điều thuật toán QR cần. Mỗi bước sau lại là một phép đồng dạng trực giao với cùng loại cận. Vậy các trị riêng tính được là các trị riêng chính xác của $A + E$ với $\lVert E \rVert$ là một bội vừa phải của $u \lVert A \rVert$. Chúng dịch đi bao xa là câu hỏi của Chương 6.

@fig:qra-hessenberg-steps cho thấy bốn phép phản xạ với $n = 6$. Sau $P_k$, vùng màu nhấn là các hàng $k + 1, \dots, n$ từ bên trái và các cột $k + 1, \dots, n$ từ bên phải. Đó là một dải dọc theo cạnh dưới và cạnh phải, và nó thu hẹp lại ở mỗi bước.

::: figure fig:qra-hessenberg-steps {fig=c3-qra-hessenberg-steps width=1.0}
Phép rút gọn một ma trận $6 \times 6$. Mỗi ô hình là một phép đồng dạng bởi một phép phản xạ $P_k$. Các ô trắng bằng không; các ô màu nhấn đánh dấu các hàng và cột mà phép phản xạ cuối cùng đã thay đổi. Sau $P_4$ ma trận là Hessenberg trên.
:::

Hàm `Hessenberg` trong `examples/C3/hqr/` làm theo chứng minh.

::: algorithm alg:qra-hessenberg (Rút gọn về dạng Hessenberg)
1. với $k = 1, \dots, n - 2$:
2. $\quad$ tìm $v_k$ có phần tử đầu bằng 1 và $\beta_k$ sao cho $(I - \beta_k v_k v_k^{\mathsf T}) A(k + 1 : n, k)$ là một bội của $e_1$
3. $\quad A(k + 1 : n, k : n) \leftarrow (I - \beta_k v_k v_k^{\mathsf T}) A(k + 1 : n, k : n)$
4. $\quad A(1 : n, k + 1 : n) \leftarrow A(1 : n, k + 1 : n) (I - \beta_k v_k v_k^{\mathsf T})$
5. $Q \leftarrow I$
6. với $k = n - 2, \dots, 1$:
7. $\quad Q(k + 1 : n, k + 1 : n) \leftarrow (I - \beta_k v_k v_k^{\mathsf T}) Q(k + 1 : n, k + 1 : n)$
8. trả về $H = A$ và $Q$
:::

Các phép thử kiểm tra rằng $Q^{\mathsf T} A Q = H$ tới $10^{-14}$, rằng $Q$ trực giao, và rằng các phần tử bên dưới đường chéo phụ bằng không chính xác. Với $n = 1000$, phép rút gọn tốn khoảng $3.3 \cdot 10^{9}$ flop. Toàn bộ thuật toán tốn khoảng $10 n^{3}$ flop (@sec:qra-francis), nên phép rút gọn chiếm một phần ba khối lượng công việc.

::: check chk:qra-hessenberg
1. Vì sao $P_1$ tác động lên các hàng $2, \dots, n$ mà không lên các hàng $1, \dots, n$?
2. Phép rút gọn một ma trận đối xứng cấp 1000 tốn bao nhiêu flop?
3. Chứng minh rằng một ma trận Hessenberg trên đối xứng là ma trận ba đường chéo.
:::
