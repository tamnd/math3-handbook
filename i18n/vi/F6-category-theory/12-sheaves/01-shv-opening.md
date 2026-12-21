---
title: Hàm trên các tập mở
source: content/F6-category-theory/12-sheaves/01-shv-opening.md
source_hash: "4974166b"
translator: agent
reviewed_by: ""
---

Mục này xét các hàm xác định trên các tập mở của $\mathbb{R}$, và hỏi khi nào các hàm xác định trên các mảnh của một phủ đến từ một hàm trên hợp. Câu trả lời phụ thuộc vào lớp hàm, và phần còn lại của chương biến nó thành một định nghĩa.

## Thu hẹp và dán

Với một tập mở $U \subseteq \mathbb{R}$, gọi $C(U)$ là tập các hàm liên tục $U \to \mathbb{R}$. Khi $V \subseteq U$ mở, mỗi $f \in C(U)$ có thu hẹp $f|_V \in C(V)$. Thu hẹp về chính $U$ không thay đổi gì, và với $W \subseteq V \subseteq U$, thu hẹp về $V$ rồi về $W$ cũng như thu hẹp thẳng về $W$.

Cho $U$ là hợp của các tập mở $U_i$, và cho $f_i \in C(U_i)$ là các hàm sao cho
$$ f_i|_{U_i \cap U_j} = f_j|_{U_i \cap U_j} \quad \text{với mọi } i, j . $$ {#eq:shv-compatible}
Khi đó có đúng một $f \in C(U)$ với $f|_{U_i} = f_i$ với mỗi $i$. Với $x \in U$, ta chọn một $i$ nào đó với $x \in U_i$ và đặt $f(x) = f_i(x)$, và @eq:shv-compatible nói rằng cách chọn $i$ không quan trọng. Hàm $f$ liên tục: với một tập mở $W \subseteq \mathbb{R}$, nghịch ảnh $f^{-1}(W)$ là hợp của các tập $f_i^{-1}(W)$, và mỗi tập này mở trong $U_i$, do đó mở trong $\mathbb{R}$. Nó là hàm duy nhất như vậy, vì giá trị của nó tại mỗi điểm đã được xác định.

Nửa bên trái của @fig:shv-opening cho thấy hàm $x^2$ trên $(-2, 1)$ và một hàm $g$ trên $(-1, 2)$ bằng $x^2$ đến $1$ và bằng tiếp tuyến $2x - 1$ sau $1$. Chúng trùng nhau trên $(-1, 1)$, nên dán được thành một hàm liên tục trên $(-2, 2)$.

## Ba loại hàm khác

Hai bước như vậy, thu hẹp và dán, cũng có nghĩa với các loại hàm khác. Chúng hành xử khác nhau.

::: example ex:shv-four-kinds (Hàm khả vi, hàm bị chặn và hàm hằng)
1. *Hàm khả vi.* Gọi $D(U)$ là tập các hàm khả vi $U \to \mathbb{R}$ (@def:derivative). Đạo hàm tại $x$ chỉ phụ thuộc vào các giá trị của hàm gần $x$, nên các hàm $f_i \in D(U_i)$ thỏa mãn @eq:shv-compatible dán được thành một hàm khả vi trên $U$. Hàm $g$ của @fig:shv-opening khả vi tại $1$, vì cả hai công thức đều có đạo hàm $2$ tại đó, nên $f$ và $g$ dán được thành một hàm khả vi trên $(-2, 2)$.
2. *Hàm bị chặn.* Gọi $B(U)$ là tập các hàm liên tục bị chặn trên $U$. Phép thu hẹp giữ cho một hàm vẫn bị chặn. Nhưng nửa bên phải của @fig:shv-opening cho thấy các thu hẹp của hàm $x$ về các khoảng $(n - 1, n + 1)$ với $n \in \mathbb{Z}$. Mỗi thu hẹp bị chặn bởi $|n| + 1$, và hai thu hẹp bất kỳ trùng nhau trên phần giao của chúng, thế nhưng hàm duy nhất mà chúng dán thành là $x$, vốn không bị chặn trên $\mathbb{R}$.
3. *Hàm hằng.* Gọi $K(U)$ là tập các hàm hằng $U \to \mathbb{R}$. Trên $U = (0, 1) \cup (2, 3)$, hằng $0$ trên $(0, 1)$ và hằng $1$ trên $(2, 3)$ trùng nhau trên phần giao rỗng, nhưng không có hàm hằng nào trên $U$ thu hẹp về cả hai. Hàm mà chúng dán thành là *hằng địa phương*: mỗi điểm có một lân cận mở mà trên đó hàm là hằng.
:::

Với cả ba loại, một hàm trên $U$ vẫn được xác định bởi các thu hẹp của nó về các mảnh của một phủ, vì nó là một hàm. Điều có thể không thành là sự tồn tại của hàm dán được bên trong loại đó.

## Điều kiện địa phương và điều kiện toàn cục

Ta gọi một điều kiện trên các hàm là *địa phương* nếu một hàm $f$ trên $U$ thỏa mãn nó mỗi khi mỗi điểm của $U$ có một lân cận mở $V \subseteq U$ sao cho $f|_V$ thỏa mãn nó. Tính liên tục, tính khả vi và tính hằng địa phương là các điều kiện địa phương. Tính bị chặn và tính hằng thì không, vì chúng nói về mọi giá trị cùng một lúc. Các hàm có một điều kiện địa phương thì dán được, theo lập luận cho $C(U)$: hàm dán được thỏa mãn điều kiện đó gần mỗi điểm.

Một câu hỏi liên quan tìm một hàm có dáng điệu địa phương cho trước, tồn tại gần mỗi điểm nhưng không tồn tại trên toàn không gian. Cho $p \colon \mathbb{R} \to S^1$ quấn đường thẳng quanh đường tròn, $p(t) = (\cos 2 \pi t, \sin 2 \pi t)$. Trên mỗi cung mở $A \ne S^1$ có các ánh xạ liên tục $s \colon A \to \mathbb{R}$ với $p \circ s = 1_A$, đó là các nhánh của góc chia cho $2 \pi$. Hai nhánh trùng nhau tại một điểm của một cung thì trùng nhau trên cả cung, nên các nhánh dán được dọc theo các phần giao liên thông. Thế nhưng không có ánh xạ liên tục $s \colon S^1 \to \mathbb{R}$ nào với $p \circ s = 1_{S^1}$. @sec:shv-etale quay lại ánh xạ này.

Chương này làm chính xác các nhận xét trên. Một tiền bó (@sec:shv-presheaves) ghi lại các tập $C(U)$, $D(U)$, $B(U)$ hay $K(U)$ cùng với các phép thu hẹp của chúng, và một bó (@sec:shv-sheaves) là một tiền bó trong đó phép dán luôn thành công. Câu hỏi của chương là những dữ liệu địa phương nào dán được thành dữ liệu toàn cục, và làm thế nào để sửa một tiền bó trong đó chúng không dán được.

::: check chk:shv-opening
1. Gọi $P(U)$ là tập các hàm liên tục $U \to \mathbb{R}$ chỉ có giá trị dương. Các hàm $f_i \in P(U_i)$ thỏa mãn @eq:shv-compatible có dán được thành một hàm trong $P(U)$ không?
2. Có bao nhiêu hàm hằng địa phương $(0, 1) \cup (2, 3) \cup (4, 5) \to \{0, 1\}$, và bao nhiêu trong số đó là hàm hằng?
3. Chứng minh rằng các hàm liên tục bị chặn dán được dọc theo mỗi phủ gồm hữu hạn tập mở.
:::
