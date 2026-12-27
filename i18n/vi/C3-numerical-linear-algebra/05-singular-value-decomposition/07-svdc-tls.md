---
title: Bình phương tối thiểu toàn phần
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/07-svdc-tls.md
source_hash: "b62b6f8b"
translator: agent
reviewed_by: ""
---

Bình phương tối thiểu dồn toàn bộ sai số vào $b$: nó thay đổi $b$ ít nhất có thể để $A x = b$ trở nên giải được. Trong nhiều phép khớp, ma trận cũng được đo. Để khớp một đường thẳng với các điểm có sai số ở cả hai tọa độ, bình phương tối thiểu đo các khoảng cách theo phương thẳng đứng, trong khi thước đo tự nhiên là khoảng cách vuông góc. Pearson đã khớp đường thẳng theo cách này năm 1901 [@pearson1901]. Golub và Van Loan đưa ra phân tích bằng SVD [@golubvanloan1980].

::: definition def:svdc-tls (Bình phương tối thiểu toàn phần)
Cho $A$ là một ma trận thực cỡ $m \times n$ với $m > n$, và $b \in \mathbb R^{m}$. **Bài toán bình phương tối thiểu toàn phần** là
$$ \min \bigl\lVert [\Delta A, \; \Delta b] \bigr\rVert_F \quad \text{với điều kiện} \quad (A + \Delta A) x = b + \Delta b . $$ {#eq:svdc-tls}
Một vectơ $x$ thỏa ràng buộc với một hiệu chỉnh nhỏ nhất là một nghiệm bình phương tối thiểu toàn phần $x_{\mathrm{TLS}}$.
:::

::: lean def:svdc-tls
:::

Viết $C = [A, \; b]$, cỡ $m \times (n + 1)$, và $\Delta C = [\Delta A, \; \Delta b]$. Ràng buộc nói rằng $(C + \Delta C) z = 0$ với $z = (x, -1)$. Vậy ta tìm ma trận gần $C$ nhất có một vectơ trong hạt nhân với phần tử cuối khác 0. Theo @thm:eckart-young, ma trận gần nhất có hạng $n$ đến từ bộ ba kỳ dị cuối cùng của $C$.

::: theorem thm:svdc-tls (Nghiệm của bình phương tối thiểu toàn phần) {lean="none: chứng minh cần định lý Eckart-Young cho ma trận [A, b] và tính xen kẽ của các giá trị kỳ dị của A và của [A, b], và Mathlib không có cả hai"}
Cho $C = [A, \; b]$ có các giá trị kỳ dị $\sigma_1(C) \ge \dots \ge \sigma_{n + 1}(C)$, và cho $v$ là một vectơ kỳ dị phải đơn vị của $C$ ứng với $\sigma_{n + 1}(C)$, có các thành phần $v_1, \dots, v_{n + 1}$. Nếu
$$ \sigma_n(A) > \sigma_{n + 1}(C) , $$ {#eq:svdc-tls-cond}
thì $v_{n + 1} \ne 0$, và bài toán @eq:svdc-tls có nghiệm duy nhất
$$ x_{\mathrm{TLS}} = -\frac{1}{v_{n + 1}} \, (v_1, \dots, v_n)^{\mathsf T} , \qquad \Delta C = -C v v^{\mathsf T} , \qquad \lVert \Delta C \rVert_F = \sigma_{n + 1}(C) . $$ {#eq:svdc-tls-x}
Nó cũng là nghiệm của $(A^{\mathsf T} A - \sigma_{n + 1}(C)^{2} I) x = A^{\mathsf T} b$.
:::

::: proof
Viết $\sigma = \sigma_{n + 1}(C)$. Cho $\Delta C$ và $x$ thỏa ràng buộc, và $z = (x, -1)$. Khi đó $\Delta C z = -C z$, nên
$$ \lVert \Delta C \rVert_F \ge \lVert \Delta C \rVert_2 \ge \frac{\lVert \Delta C z \rVert}{\lVert z \rVert} = \frac{\lVert C z \rVert}{\lVert z \rVert} \ge \sigma , $$
vì $\sigma^{2}$ là trị riêng nhỏ nhất của $C^{\mathsf T} C$. Tiếp theo, $v_{n + 1} \ne 0$: nếu $v = (w, 0)$ với $\lVert w \rVert = 1$, thì $\sigma = \lVert C v \rVert = \lVert A w \rVert \ge \sigma_n(A)$, trái với @eq:svdc-tls-cond. Vậy $x$ trong @eq:svdc-tls-x được xác định, và $z = (x, -1) = -v / v_{n + 1}$. Với $\Delta C = -C v v^{\mathsf T}$, ta có $(C + \Delta C) v = C v - C v = 0$, nên ràng buộc được thỏa, và $\lVert \Delta C \rVert_F = \lVert C v \rVert \lVert v \rVert = \sigma$. Cận đạt được.

Về tính duy nhất, một nghiệm $x'$ với $\lVert \Delta C' \rVert_F = \sigma$ có dấu bằng trong cả chuỗi, nên $z' = (x', -1)$ đạt giá trị nhỏ nhất của $\lVert C z \rVert / \lVert z \rVert$. Khi đó $z'$ là một vectơ riêng của $C^{\mathsf T} C$ ứng với $\sigma^{2}$. Trị riêng này là đơn. Thật vậy, $A^{\mathsf T} A$ là một ma trận con chính của $C^{\mathsf T} C$, và tính xen kẽ Cauchy (@cor:man-interlacing) cho $\sigma_n(C) \ge \sigma_n(A) > \sigma$. Vậy $z'$ là một bội của $v$, và $x' = x$. @exr:svdc-tls chứng minh khẳng định cuối.
:::

Nếu @eq:svdc-tls-cond không thỏa, bài toán có thể không có nghiệm hoặc có nhiều nghiệm. Hàm `TLS` trả về một lỗi trong trường hợp đó.

::: algorithm alg:svdc-tls (Bình phương tối thiểu toàn phần)
1. $C \leftarrow [A, \; b]$
2. tính $\sigma_n(A)$, $\sigma_{n + 1}(C)$ và vectơ kỳ dị phải $v$ của $C$ ứng với $\sigma_{n + 1}(C)$
3. nếu $\sigma_n(A) \le \sigma_{n + 1}(C)$: dừng, không có nghiệm duy nhất
4. trả về $x = -(v_1, \dots, v_n)^{\mathsf T} / v_{n + 1}$ và $\sigma_{n + 1}(C)$
:::

Chi phí là chi phí của hai SVD, của $A$ và của $C$, ít nhất gấp bốn lần chi phí của bình phương tối thiểu bằng QR. Khi $m$ lớn hơn $n$ nhiều, một phân tích QR của $C$ làm trước sẽ đưa cả hai về các ma trận cấp $n + 1$, vì khối đầu của nhân tử $R$ của nó chính là nhân tử tương ứng của $A$. Phương trình $(A^{\mathsf T} A - \sigma^{2} I) x = A^{\mathsf T} b$ giúp so sánh các phương pháp. Bình phương tối thiểu giải nó với $\sigma = 0$, còn Tikhonov cộng thêm $\lambda^{2} I$. Bình phương tối thiểu toàn phần trừ đi $\sigma^{2} I$, làm ma trận gần suy biến hơn. Vậy $\lVert x_{\mathrm{TLS}} \rVert \ge \lVert x_{\mathrm{LS}} \rVert$, và bài toán có điều kiện xấu hơn bình phương tối thiểu.

Với một đường thẳng $y = \eta t$ đi qua gốc tọa độ, $A = t$ và $b = y$ là các cột, và $z = (\eta, -1)$. Thương $\lVert C z \rVert^{2} / \lVert z \rVert^{2} = \sum (\eta t_i - y_i)^{2} / (1 + \eta^{2})$ là tổng bình phương các khoảng cách vuông góc tới đường thẳng. Vậy bình phương tối thiểu toàn phần là phép khớp vuông góc, và giá trị nhỏ nhất là $\sigma_2(C)^{2}$. Trong @fig:svdc-tls tổng này bằng $5.42$, so với $5.81$ của đường bình phương tối thiểu. Bình phương tối thiểu làm độ dốc thoải hơn, vì các sai số trong $t$ tác động như độ phân tán thêm trong dữ liệu. Bình phương tối thiểu toàn phần giả thiết rằng các sai số trong mọi cột là độc lập và có cùng độ lớn. Nếu không, cần điều chỉnh tỉ lệ các cột trước.

::: figure fig:svdc-tls {fig=c3-svdc-tls width=0.95}
Một đường thẳng $y = \eta t$ được khớp với 12 điểm đã quy tâm, có sai số ở cả hai tọa độ. Trái: bình phương tối thiểu, với độ dốc 0.67, cực tiểu hóa tổng bình phương các khoảng cách theo phương thẳng đứng (các đoạn xám). Phải: bình phương tối thiểu toàn phần, với độ dốc 0.82, cực tiểu hóa tổng bình phương các khoảng cách vuông góc.
:::

::: check chk:svdc-tls
1. $x_{\mathrm{TLS}}$ bằng bao nhiêu khi $b$ nằm trong không gian cột của $A$?
2. Vì sao độ dốc TLS trong @fig:svdc-tls dốc hơn độ dốc bình phương tối thiểu?
3. @alg:svdc-tls làm gì khi $A$ có một cột bằng không?
:::
