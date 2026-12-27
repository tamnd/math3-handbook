---
title: "Các phương pháp cho bởi một ma trận"
source: content/N23-special-functions-asymptotics-approximation/03-summability/02-smby-matrix.md
source_hash: "2021fa2b"
translator: agent
reviewed_by: ""
---

## Quy tắc và ma trận

Trung bình Cesàro $\sigma_n$ là một tổ hợp của $s_0, \dots, s_n$ với các hệ số $\frac{1}{n + 1}$. Bây giờ ta cho phép mọi bảng hệ số. Một phương pháp tác động lên *dãy* $(s_n)$. Ta nói rằng phương pháp lấy được tổng của *chuỗi* $\sum a_n$ nếu nó lấy được tổng của dãy các tổng riêng $s_n = a_0 + \dots + a_n$. Ta luôn viết $a_n$ với một chỉ số cho các số hạng của một chuỗi, và $a_{nk}$ với hai chỉ số cho các phần tử của một ma trận.

::: definition def:smby-method (Phương pháp khả tổng) {lean="none: Mathlib không có phương pháp khả tổng nào cho chuỗi phân kỳ"}
Một **phương pháp khả tổng** là một quy tắc $M$ gán một số $s = M\text{-}\lim s_n$ cho mỗi dãy của một tập nào đó gồm các dãy số phức, gọi là *miền xác định* của $M$. Một dãy trong miền xác định là *khả tổng* theo $M$ với tổng $s$. Một **phương pháp khả tổng chính quy** là một phương pháp có miền xác định chứa mọi dãy hội tụ, sao cho $M\text{-}\lim s_n = \lim s_n$ với mỗi dãy hội tụ đó.

Cho $A = (a_{nk})_{n, k \ge 0}$ là một ma trận vô hạn các số phức. Phương pháp của $A$ lấy được tổng của $(s_k)$ với tổng $s$ nếu chuỗi
$$ t_n = \sum_{k=0}^{\infty} a_{nk} s_k $$ {#eq:smby-transform}
hội tụ với mỗi $n \ge 0$, và $t_n \to s$ khi $n \to \infty$. Ta gọi $A$ là *chính quy* nếu phương pháp của $A$ là chính quy.
:::

Một phương pháp loại này là tuyến tính, vì tổng và giới hạn đều tuyến tính. Ma trận của các trung bình Cesàro có $a_{nk} = \frac{1}{n + 1}$ với $k \le n$ và $a_{nk} = 0$ với $k > n$. Một ma trận như vậy, với các số không ở phía trên đường chéo, là ma trận *tam giác*, và khi đó @eq:smby-transform là một tổng hữu hạn.

::: theorem thm:smby-silverman-toeplitz (Định lý Silverman-Toeplitz) {lean="none: Mathlib có định lý Banach-Steinhaus, nhưng không có phương pháp khả tổng nào"}
Ma trận phức $A = (a_{nk})$ là chính quy khi và chỉ khi ba điều kiện sau đúng.

1. Có một số $C$ sao cho $\sum_{k=0}^{\infty} |a_{nk}| \le C$ với mọi $n \ge 0$.
2. Với mỗi $k$, ta có $a_{nk} \to 0$ khi $n \to \infty$.
3. Ta có $\sum_{k=0}^{\infty} a_{nk} \to 1$ khi $n \to \infty$.
:::

::: proof
*Các điều kiện là đủ.* Giả sử $s_k \to s$, và gọi $H$ là một cận của $|s_k - s|$. Chuỗi $\sum_k a_{nk} s_k$ hội tụ tuyệt đối theo điều kiện 1, vì $(s_k)$ bị chặn. Ta viết
$$ t_n - s = \sum_{k=0}^{\infty} a_{nk} (s_k - s) + s \Big( \sum_{k=0}^{\infty} a_{nk} - 1 \Big) . $$ {#eq:smby-split}
Phần cuối tiến tới 0 theo điều kiện 3. Đối với phần đầu, cho $\varepsilon > 0$, và chọn $K$ sao cho $|s_k - s| \le \varepsilon$ với $k \ge K$. Khi đó
$$ \Big| \sum_{k=0}^{\infty} a_{nk} (s_k - s) \Big| \le H \sum_{k < K} |a_{nk}| + \varepsilon \sum_{k \ge K} |a_{nk}| \le H \sum_{k < K} |a_{nk}| + C \varepsilon . $$
Tổng theo $k < K$ có một số cố định các số hạng, và mỗi số hạng tiến tới 0 theo điều kiện 2. Vậy vế trái không vượt quá $2 C \varepsilon + \varepsilon$ với $n$ đủ lớn. Do đó $t_n \to s$.

*Các điều kiện 2 và 3 là cần.* Giả sử $A$ chính quy. Dãy có số $1$ ở vị trí $k$ và số $0$ ở mọi vị trí khác tiến tới 0, và biến đổi của dãy này là $t_n = a_{nk}$. Đây là điều kiện 2. Dãy có $s_k = 1$ với mọi $k$ cho $t_n = \sum_k a_{nk}$, và tổng này phải tồn tại và tiến tới 1. Đây là điều kiện 3.

*Điều kiện 1 là cần.* Cho $c$ là không gian của tất cả các dãy số phức hội tụ, với chuẩn $\lVert x \rVert = \sup_k |x_k|$. Đây là một không gian Banach, vì giới hạn đều của các dãy hội tụ là một dãy hội tụ. Ta dùng [[banach-steinhaus-theorem|định lý Banach-Steinhaus]] (@thm:omap-banach-steinhaus) hai lần.

Trước hết ta cố định $n$. Với $K \ge 0$, đặt $T_{n,K} x = \sum_{k \le K} a_{nk} x_k$ với $x \in c$. Phiếm hàm này có chuẩn $\sum_{k \le K} |a_{nk}|$. Chuẩn không vượt quá số này theo bất đẳng thức tam giác. Đối với chiều ngược lại, lấy $x_k = \overline{a_{nk}} / |a_{nk}|$ nếu $k \le K$ và $a_{nk} \ne 0$, và $x_k = 0$ với mọi $k$ khác. Dãy này kết thúc bằng các số không, nên thuộc $c$. Chuẩn của dãy không vượt quá 1, và $T_{n,K} x = \sum_{k \le K} |a_{nk}|$. Vì $A$ là chính quy, $T_{n,K} x$ hội tụ với mỗi $x \in c$ khi $K \to \infty$. Theo định lý Banach-Steinhaus, các chuẩn này bị chặn theo $K$, nên $\sum_k |a_{nk}| < \infty$.

Bây giờ đặt $T_n x = \sum_{k=0}^{\infty} a_{nk} x_k$, giới hạn của các số $T_{n,K} x$. Khi đó $|T_n x| \le \lVert x \rVert \sum_k |a_{nk}|$, và các dãy thử ở trên cho thấy $\lVert T_n \rVert \ge \sum_{k \le K} |a_{nk}|$ với mỗi $K$. Vậy $\lVert T_n \rVert = \sum_k |a_{nk}|$. Vì $A$ là chính quy, $T_n x = t_n$ hội tụ với mỗi $x \in c$ khi $n \to \infty$. Định lý Banach-Steinhaus cho $\sup_{n \ge 0} \lVert T_n \rVert < \infty$, và đây là điều kiện 1 cho mọi hàng, kể cả các hàng đầu tiên.
:::

Kết quả này là **định lý Silverman-Toeplitz**. Nửa đầu là sơ cấp, và ta dùng nó nhiều lần. Nửa này có một biến thể cho các dãy hội tụ về 0 mà ta cũng cần đến: nếu các điều kiện 1 và 2 đúng và $s_k \to 0$ thì $t_n \to 0$. Chứng minh vẫn như trên với $s = 0$ trong @eq:smby-split, và không dùng điều kiện 3.

::: example ex:smby-three-matrices (Tổng hàng của ba ma trận)
@fig:smby-matrix cho thấy các hàng đầu tiên của ba ma trận tam giác. Ta gọi tổng các giá trị tuyệt đối của các phần tử trong một hàng là tổng tuyệt đối của hàng đó.

(a) Ma trận của các trung bình Cesàro. Các tổng tuyệt đối của hàng bằng 1, các tổng hàng bằng 1, và các phần tử trong cột $k$ là $\frac{1}{n + 1} \to 0$. Ma trận này chính quy.

(b) Ma trận với $a_{nk} = 2^{-n} \binom nk$. Các phần tử $\ge 0$ và các tổng hàng là $2^{-n} (1 + 1)^n = 1$. Trong cột $k$ ta có $2^{-n} \binom nk \le 2^{-n} n^k \to 0$. Ma trận này chính quy, và là ma trận của các trung bình Euler trong @sec:smby-euler.

(c) Ma trận của $t_n = (n + 1) s_n - n s_{n-1}$. Các tổng hàng là $(n + 1) - n = 1$, và mỗi cột chỉ có hai phần tử khác 0. Vậy các điều kiện 2 và 3 đúng. Nhưng các tổng tuyệt đối của hàng là $2n + 1$, và chúng không bị chặn. Ma trận này không chính quy. Thật vậy, nó biến dãy hội tụ về 0 với $s_k = \frac{(-1)^k}{k + 1}$ thành $t_0 = 1$ và $t_n = 2 (-1)^n$ với $n \ge 1$, một dãy không hội tụ.
:::

::: figure fig:smby-matrix {fig=n23-smby-matrix width=1}
Các hàng $n = 0, \dots, 9$ của ba ma trận tam giác, với $n$ hướng xuống dưới và $k$ hướng sang phải. Độ đậm của một ô vuông là $|a_{nk}|$ chia cho giá trị tuyệt đối lớn nhất trong hàng của ô đó. (a) Các trung bình Cesàro trải đều trọng số trên mọi $s_k$ với $k \le n$. (b) Các trọng số $2^{-n} \binom nk$ dịch sang phải, quanh $k = \frac n2$. (c) Ma trận của $(n + 1) s_n - n s_{n-1}$ không chính quy, vì các phần tử của nó tăng vô hạn. Hình vẽ không cho thấy sự tăng này, vì mỗi hàng có thang riêng.
:::

## Những gì một ma trận chính quy không làm được

Một ma trận chính quy có thể lấy được tổng của mọi dãy bị chặn không? Nếu có, ta sẽ không cần phương pháp nào khác cho các dãy bị chặn. Câu trả lời là “không”, và dù ta chọn ma trận khéo đến đâu, câu trả lời cũng không đổi.

::: theorem thm:smby-steinhaus (Định lý Steinhaus) {lean="none: Mathlib không có phương pháp khả tổng nào cho chuỗi phân kỳ"}
Với mỗi ma trận chính quy $A$, có một dãy gồm các số không và số một mà phương pháp của $A$ không lấy được tổng.
:::

::: proof
Ta xây dựng dãy theo từng khối. Ở mỗi bước, trọng số của một hàng nào đó nằm gần như hoàn toàn trên một khối mới.

Đặt $k_0 = -1$. Với $j = 1, 2, \dots$ ta chọn một hàng $n_j > n_{j-1}$ (với $n_0 = 0$), rồi chọn một chỉ số $k_j > k_{j-1}$, sao cho
$$ \sum_{k \le k_{j-1}} |a_{n_j k}| \le \frac18 , \qquad \Big| \sum_{k=0}^{\infty} a_{n_j k} - 1 \Big| \le \frac18 , \qquad \sum_{k > k_j} |a_{n_j k}| \le \frac18 . $$
Hai bất đẳng thức đầu đạt được với mọi $n_j$ đủ lớn, theo các điều kiện 2 và 3 của @thm:smby-silverman-toeplitz. Bất đẳng thức thứ ba đúng với mọi $k_j$ đủ lớn, vì tổng của hàng hội tụ tuyệt đối theo điều kiện 1.

Với $k_{j-1} < k \le k_j$, đặt $s_k = 1$ nếu $j$ lẻ, và $s_k = 0$ nếu $j$ chẵn. Mọi biến đổi $t_n$ đều tồn tại, vì $(s_k)$ bị chặn.

Xét $j$ lẻ. Số $1 - s_k$ bằng 0 trên khối $j$, và bằng 0 hoặc 1 ở những chỗ khác. Vậy
$$ | t_{n_j} - 1 | \le \Big| \sum_{k=0}^{\infty} a_{n_j k} - 1 \Big| + \Big| \sum_{k=0}^{\infty} a_{n_j k} (1 - s_k) \Big| \le \frac18 + \frac18 + \frac18 = \frac38 . $$
Xét $j$ chẵn. Khi đó $s_k = 0$ trên khối $j$, và $|t_{n_j}| \le \frac18 + \frac18 = \frac14$. Vậy có vô số $t_n$ nằm trong đĩa $|t| \le \frac14$, và có vô số $t_n$ nằm trong đĩa $|t - 1| \le \frac38$. Khoảng cách giữa hai đĩa này là $\frac38$, nên $(t_n)$ không hội tụ.
:::

Một phương pháp chính quy cũng không thể đưa một dãy bị chặn ra khỏi phạm vi của nó, nếu mọi trọng số đều $\ge 0$. Đối với các trung bình Cesàro, điều này là hiển nhiên. Đối với một ma trận tổng quát, các tổng hàng không nhất thiết bằng 1, và phát biểu nói về các giới hạn.

::: proposition prop:smby-core (Các giới hạn nằm giữa lim inf và lim sup) {lean="none: Mathlib không có phương pháp khả tổng nào cho chuỗi phân kỳ"}
Cho $A$ là một ma trận chính quy có $a_{nk} \ge 0$ với mọi $n, k$. Với mỗi dãy số thực bị chặn $(s_k)$,
$$ \liminf_{k \to \infty} s_k \le \liminf_{n \to \infty} t_n \le \limsup_{n \to \infty} t_n \le \limsup_{k \to \infty} s_k . $$ {#eq:smby-core}
:::

::: proof
Đặt $L = \limsup s_k$, giả sử $|s_k| \le H$, và cho $\varepsilon > 0$. Có một $K$ sao cho $s_k \le L + \varepsilon$ với mọi $k \ge K$. Với $k < K$ ta có $s_k \le (L + \varepsilon) + 2H$, vì $|L| \le H$. Các trọng số đều $\ge 0$, nên
$$ t_n \le (L + \varepsilon) \sum_{k=0}^{\infty} a_{nk} + 2H \sum_{k < K} a_{nk} . $$
Khi $n \to \infty$, vế phải tiến tới $L + \varepsilon$ theo các điều kiện 3 và 2. Vậy $\limsup t_n \le L + \varepsilon$ với mỗi $\varepsilon > 0$, và đây là bất đẳng thức cuối. Bất đẳng thức đầu chính là bất đẳng thức cuối áp dụng cho dãy $(-s_k)$. Bất đẳng thức ở giữa luôn đúng.
:::

::: example ex:smby-core (Các trọng số có dấu có thể đưa giới hạn ra khỏi phạm vi)
Ma trận của $t_n = 2 s_n - s_{n-1}$ (với $t_0 = s_0$) là chính quy: các tổng tuyệt đối của hàng không vượt quá 3, và các tổng hàng bằng 1. Với $s_k = (-1)^k$, ma trận này cho $t_n = 3 (-1)^n$ với $n \ge 1$. Vậy điều kiện $a_{nk} \ge 0$ trong @prop:smby-core là cần thiết.
:::

Một số phương pháp dùng một tham số liên tục thay cho chỉ số $n$. Phương pháp Abel lấy giới hạn $x \to 1-$ của $\sum_k (1 - x) x^k s_k$. Nửa điều kiện đủ của @thm:smby-silverman-toeplitz cũng bao gồm các phương pháp này: một giới hạn khi $x \to 1-$ tồn tại nếu nó tồn tại dọc theo mỗi dãy $x_n \to 1$ trong $(0, 1)$, và khi đó $a_{nk} = (1 - x_n) x_n^k$ là một ma trận.

::: check chk:smby-matrix
1. Với những số $c \in \mathbb{C}$ nào thì ma trận của $t_n = c s_n + (1 - c) s_{n+1}$ là chính quy?
2. Những điều kiện nào trong ba điều kiện không đúng đối với ma trận của $t_n = s_n + s_0$? Tìm một dãy hội tụ cho thấy từng điều kiện không đúng đó.
3. Trong chứng minh của @thm:smby-steinhaus áp dụng cho các trung bình Cesàro, khối $j$ phải dài bao nhiêu so với tất cả các khối trước nó?
:::
