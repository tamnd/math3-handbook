---
title: Định lý Tennenbaum
source: content/F5-computability/09-incompleteness-theorems/07-ginc-tennenbaum.md
source_hash: "f535803f"
translator: agent
reviewed_by: ""
---

Các mô hình không chuẩn đếm được của $\mathsf{PA}$ tồn tại (@thm:pa-nonstandard-exists), và mỗi mô hình như vậy có một bản sao với miền là $\mathbb{N}$. F2 đã phát biểu rằng không mô hình nào trong số đó tính được (@thm:pa-tennenbaum). Đây là **định lý Tennenbaum**, và mục này chứng minh nó cho phép cộng. Chứng minh là một cặp tập không tách được được mã hóa vào một phần tử không chuẩn duy nhất.

Cho $p_x$ là số nguyên tố thứ $x$, với $p_0 = 2$. Đồ thị của nó định nghĩa được, và $\mathsf{PA}$ chứng minh các sự kiện về số nguyên tố dùng dưới đây: phép chia có dư (@prop:pa-division), và bổ đề Euclid nói rằng một số nguyên tố chia hết một tích thì chia hết một thừa số. Cho $\varphi(x)$ là một công thức, có thể có tham số. Bằng quy nạp theo $N$, $\mathsf{PA}$ chứng minh rằng có một $a$ với $p_x \mid a \leftrightarrow (x < N \wedge \varphi(x))$ với mọi $x$. Với $N = 0$, lấy $a = 1$. Ở bước quy nạp, giữ nguyên $a$ khi $\varphi(N)$ sai, và lấy $a \cdot p_N$ khi nó đúng: theo bổ đề Euclid, $p_x \mid a \cdot p_N$ khi và chỉ khi $p_x \mid a$ hoặc $x = N$.

::: theorem thm:ginc-tennenbaum (Định lý Tennenbaum) {lean="none: chứng minh cần phép mã hóa các tập hữu hạn bên trong một mô hình không chuẩn, và chứng minh này dài"}
Cho $\mathfrak{M}$ là một mô hình không chuẩn của $\mathsf{PA}$ có miền là $\mathbb{N}$. Khi đó phép cộng $+^{\mathfrak{M}}$ không tính được.
:::

::: proof
Cho $A$ và $B$ là hai tập không tách được bằng tập quyết định được của @thm:cenum-inseparable, được định nghĩa bởi $\exists w \, \theta_A(x, w)$ và $\exists w \, \theta_B(x, w)$ với $\theta_A$, $\theta_B$ bị chặn. Cho $\delta(y)$ là công thức bị chặn
$$ \forall x < y \; \neg \bigl( \exists w < y \; \theta_A(x, w) \wedge \exists w < y \; \theta_B(x, w) \bigr) . $$
Với mỗi $n$, câu $\delta(\bar{n})$ đúng, vì $A \cap B = \emptyset$, nên $\mathfrak{M} \models \delta(\bar{n})$ theo @prop:pa-delta-zero-absolute. Theo nguyên lý tràn (@thm:pa-overspill), $\mathfrak{M} \models \delta(N)$ với một $N$ không chuẩn nào đó. Lấy $a \in \mathfrak{M}$ với $p_x \mid a \leftrightarrow (x < N \wedge \exists w < N \, \theta_A(x, w))$ với mọi $x$, và cho $C = \{ n : \mathfrak{M} \models p_{\bar{n}} \mid a \}$.

$C$ tách $A$ khỏi $B$. Cho $n \in A$ với nhân chứng $w$. Khi đó $\mathfrak{M} \models \theta_A(\bar{n}, \bar{w})$, và $\bar{n}, \bar{w} < N$ vì $N$ không chuẩn, nên $n \in C$. Cho $n \in B$. Tương tự, $\mathfrak{M} \models \exists w < N \, \theta_B(\bar{n}, w)$, nên $\delta(N)$ loại trừ $\exists w < N \, \theta_A(\bar{n}, w)$, và $n \notin C$. Vậy $C$ không quyết định được.

Bây giờ giả sử $+^{\mathfrak{M}}$ tính được. Khi đó các số hạng số tính được: $\bar{n}^{\mathfrak{M}}$ là tổng của $n$ bản sao của số cố định $\bar{1}^{\mathfrak{M}}$. Theo phép chia trong $\mathfrak{M}$, $a = q \cdot \bar{p}_n + r$ với $r < \bar{p}_n$, và $r$ là một trong các $\bar{0}, \dots, \overline{p_n - 1}$ theo @prop:pa-numerals. Ở đây $q \cdot \bar{p}_n$ là tổng của $p_n$ bản sao của $q$. Vậy cuộc tìm kiếm $q \in \mathbb{N}$ và $j < p_n$ với $a = q + \dots + q + \bar{j}$, tính bằng $+^{\mathfrak{M}}$, sẽ dừng, và $n \in C$ khi và chỉ khi $j = 0$. Điều này quyết định được $C$, mâu thuẫn.
:::

@fig:ginc-tennenbaum vẽ chứng minh này. Tennenbaum đã chứng minh rằng $\cdot^{\mathfrak{M}}$ cũng không tính được (@thm:pa-tennenbaum) [@tennenbaum1959]. Một phần tử thứ hai $b$ mã hóa các $x < N$ với $p_x \nmid a$. Với mỗi $n$, đúng một trong hai phần tử $a$ và $b$ là một tích $\bar{p}_n \cdot c$, và một cuộc tìm kiếm bằng $\cdot^{\mathfrak{M}}$ tìm ra phần tử nào. Phần việc thêm là đi tới các số hạng số $\bar{p}_n$ mà không dùng $+$ [@kaye1991].

::: figure fig:ginc-tennenbaum {fig=f5-ginc-tennenbaum width=1.0}
Một mô hình không chuẩn: các số chuẩn, rồi đến các khối số không chuẩn. Nguyên lý tràn cho một $N$ không chuẩn mà dưới nó $A$ và $B$ vẫn rời nhau, và một phần tử $a$ mã hóa $A$ dưới $N$ bằng các số nguyên tố chia hết nó. Các số chuẩn $n$ với $p_n \mid a$ tạo thành một tập $C$ chứa $A$ và không giao với $B$.
:::

Thứ tự của một mô hình không chuẩn lại là chuyện khác. Kiểu thứ tự của nó là $\mathbb{N}$ theo sau là $\mathbb{Q}$ bản sao của $\mathbb{Z}$ (@thm:pa-order-type), và một chương trình có thể tính một thứ tự có kiểu này. Vậy một mô hình có thể có thứ tự tính được, nhưng không bao giờ có phép cộng tính được. Sai khác một phép đẳng cấu, mô hình chuẩn là mô hình duy nhất của $\mathsf{PA}$ mà một chương trình có thể tính được.

::: check chk:ginc-tennenbaum
1. Chứng minh dùng việc $N$ không chuẩn ở đâu?
2. Vì sao $\bar{n}^{\mathfrak{M}}$ tính được từ $n$ khi $+^{\mathfrak{M}}$ tính được?
3. Hàm kế tiếp $S^{\mathfrak{M}}$ có tính được khi $+^{\mathfrak{M}}$ tính được không?
:::
