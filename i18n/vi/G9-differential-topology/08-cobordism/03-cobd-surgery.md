---
title: "Phẫu thuật"
source: content/G9-differential-topology/08-cobordism/03-cobd-surgery.md
source_hash: "b1006d0e"
translator: agent
reviewed_by: ""
---

Một cobordism có thể phức tạp. Một hàm Morse cắt nó thành các lát, mỗi lát có một điểm tới hạn, và điều xảy ra tại một điểm tới hạn là một phẫu thuật (@def:hndl-surgery). Một ống $S^{\lambda-1} \times D^{m-\lambda+1}$ bị bỏ đi, và một ống $D^\lambda \times S^{m-\lambda}$ có cùng biên được đưa vào. @fig:cobd-surgery cho thấy hai trường hợp ở số chiều 2.

::: figure fig:cobd-surgery {fig=g9-cobd-surgery width=0.95}
Hai phẫu thuật trên các mặt. (a) $\lambda = 1$: hai đĩa quanh các điểm $p$ và $q$ bị bỏ đi, và một ống $D^1 \times S^1$ được đưa vào. (b) $\lambda = 2$: một dải quanh đường tròn $C$ bị bỏ đi, và hai đĩa $D^2 \times S^0$ được đưa vào. Mỗi phẫu thuật làm ngược lại phẫu thuật kia.
:::

Với một mặt, có bốn loại phẫu thuật. Bảng sau cho thấy tác động của từng loại.

| $\lambda$ | bị bỏ đi | được đưa vào | tác động lên một mặt |
| --- | --- | --- | --- |
| 0 | không có gì | $D^0 \times S^2$ | một mặt cầu mới xuất hiện bên cạnh mặt đã cho |
| 1 | $S^0 \times D^2$, hai đĩa | $D^1 \times S^1$, một ống | hai thành phần được nối lại, hoặc một thành phần có thêm một quai |
| 2 | $S^1 \times D^1$, một dải | $D^2 \times S^0$, hai đĩa | một thành phần bị cắt rời, hoặc mất một quai |
| 3 | $S^2 \times D^0$, một mặt cầu | không có gì | một thành phần là mặt cầu biến mất |

Đặc trưng Euler thay đổi lần lượt là $+2$, $-2$, $+2$ và $-2$. Tổng quát, giả sử $M_\varphi$ nhận được từ một $m$-đa tạp đóng $M$ bằng phẫu thuật trên một mặt cầu có số chiều $\lambda - 1$. Mảnh bị bỏ đi và mảnh được đưa vào được dán dọc theo cùng một $S^{\lambda-1} \times S^{m-\lambda}$, và một đĩa có $\chi = 1$. Đặc trưng Euler của một hợp là $\chi(A) + \chi(B) - \chi(A \cap B)$, theo dãy Mayer-Vietoris (@thm:exc-mayer-vietoris). Vậy
$$ \chi(M_\varphi) - \chi(M) = \chi(S^{m-\lambda}) - \chi(S^{\lambda-1}) = (-1)^\lambda \bigl( 1 + (-1)^m \bigr) . $$ {#eq:cobd-surgery-euler}
Vậy một phẫu thuật làm $\chi$ thay đổi một số chẵn. Khi số chiều lẻ, phẫu thuật không làm $\chi$ thay đổi.

## Mỗi cobordism là một chuỗi phẫu thuật

Giả sử $M$ có định hướng. Phần của $M$ ở ngoài ống vẫn còn trong $M_\varphi$. Ta gọi phẫu thuật là *có định hướng* nếu $M_\varphi$ có một định hướng trùng với định hướng của $M$ trên phần đó, và vết được định hướng với $\partial W = M_\varphi - M$. Theo phần 4 của @prop:hndl-trace, đòi hỏi này không đặt thêm điều kiện nào khi $\lambda \neq 1$. Khi $\lambda = 1$, điều này có nghĩa là $\varphi$ bảo toàn định hướng trên một trong hai đĩa và đảo ngược định hướng trên đĩa kia. Khi $\lambda = 0$, mặt cầu mới có thể mang một trong hai định hướng tùy ý.

::: theorem thm:cobd-surgery (Cobordism là phẫu thuật) {lean="none: Mathlib không có hàm Morse và không có quan hệ cobordism"}
Cho $M$ và $M'$ là các đa tạp đóng có cùng số chiều.

1. Hai đa tạp này cobordant với nhau khi và chỉ khi $M'$ nhận được từ $M$ bằng hữu hạn phẫu thuật, sai khác một vi phôi.
2. Giả sử cả hai có định hướng. Khi đó chúng cobordant có định hướng với nhau khi và chỉ khi $M'$ nhận được từ $M$ bằng hữu hạn phẫu thuật có định hướng, sai khác một vi phôi bảo toàn định hướng.
:::

::: proof
Phần 1 là phần 3 của @prop:hndl-trace. Chứng minh ở đó lấy một phân tích quai tương đối với $M$ và đọc mỗi quai như một phẫu thuật của biên trên. Ta theo dõi các định hướng qua chứng minh này.

*Từ các phẫu thuật đến một cobordism.* Mỗi phẫu thuật có định hướng có một vết có định hướng từ $M$ đến $M_\varphi$, và một vi phôi bảo toàn định hướng cũng cho một cobordism. Hãy dán các cobordism này lại, như trong phần 1 của @thm:cobd-group.

*Từ một cobordism đến các phẫu thuật.* Cho $W$ là một đa tạp compact có định hướng với $\partial W = M' - M$. Theo @cor:hndl-existence, có các đa tạp $[0, 1] \times M \cong W_0 \subset W_1 \subset \dots \subset W_r \cong W$, trong đó $W_j$ nhận được từ $W_{j-1}$ bằng cách gắn một quai vào biên trên $N_{j-1}$, và mọi vi phôi là ánh xạ đồng nhất trên $M = \{0\} \times M$. Cho mỗi $W_j$ mang định hướng của $W$, và cho $N_j$ mang định hướng biên. Vậy $\partial W_j = N_j - M$. Ta có $N_0 \cong M$ và $N_r \cong M'$ như các đa tạp có định hướng. Gọi $\varphi$ là ánh xạ dán của quai $h$, chỉ số $\lambda$, được gắn vào $W_{j-1}$ để có $W_j$. Theo phần 1 của @prop:hndl-trace, $N_j$ là $(N_{j-1})_\varphi$. Các định hướng của $N_{j-1}$ và $N_j$ trùng nhau ở ngoài ống, vì cả hai đến từ $W$ với vectơ hướng ra ngoài đứng đầu.

Khi $\lambda = 1$, phần 5 của @lem:hndl-side nói rằng $\varphi$ đảo ngược định hướng của $S^0 \times D^m$, xem như một phần của $\partial h$. Các định hướng biên của $1 \times D^m$ và $-1 \times D^m$ ngược nhau. Vậy $\varphi$ bảo toàn định hướng của $D^m$ trên một đĩa và đảo ngược định hướng đó trên đĩa kia. Do đó mỗi bước là một phẫu thuật có định hướng.
:::

Trường hợp $\lambda = 0$ là cần thiết: một mặt cầu cobordant với $\emptyset$, và không có cách nào khác để làm phẫu thuật trên đa tạp rỗng. Nếu $M$ khác rỗng và $W$ liên thông, @prop:hndl-one-zero-handle tìm được một chuỗi không có chỉ số $0$. Nếu $M'$ cũng khác rỗng thì cũng không cần chỉ số $m + 1$.

::: example ex:cobd-rp2-surgery (Hai cách gỡ một chai Klein)
@fig:cobd-surgery (b) có một phiên bản trên $\mathbb{R}P^2 \mathbin{\#} \mathbb{R}P^2$. Mặt này là một mặt cầu có hai mũ chéo, được nối với nhau bằng một cái cổ.

*Cắt cổ.* Gọi $C$ là đường tròn quanh cổ. Phẫu thuật trên $C$ với dải quanh nó cho $\mathbb{R}P^2 \sqcup \mathbb{R}P^2$. Đa tạp này là biên của $[0, 1] \times \mathbb{R}P^2$.

*Cắt dọc theo một đường tròn đi qua cả hai mũ chéo.* Chai Klein là hình chữ nhật $[0, 1]^2$ với $(x, 0) \sim (x, 1)$ và $(0, y) \sim (1, 1 - y)$. Ảnh $C'$ của đường thẳng $x = 1/2$ là một đường tròn có một dải $(1/2 - \varepsilon, 1/2 + \varepsilon) \times S^1$ quanh nó. Nếu cắt mặt này dọc theo $C'$, ta được một hình vành khăn. Hai đĩa đóng hình vành khăn đó lại thành một mặt cầu $S^2$, và $S^2$ là biên của một quả cầu.

Vậy một phẫu thuật và một quả cầu lại cho thấy $\mathbb{R}P^2 \mathbin{\#} \mathbb{R}P^2$ là biên. Đa tạp 3 chiều của cách thứ hai là chai Klein đặc của @ex:cobd-klein.
:::

## Một đại diện đơn liên

Một phẫu thuật trên một đường tròn lấp đường tròn đó bằng một đĩa. Vậy các phẫu thuật có thể làm cho nhóm cơ bản nhỏ đi. Từ số chiều 4 trở đi, có đủ chỗ để làm điều này.

::: proposition prop:cobd-simply-connected (Triệt tiêu nhóm cơ bản) {lean="none: Mathlib không có phẫu thuật trên các đa tạp"}
Giả sử $m \geq 4$. Mỗi $m$-đa tạp đóng có định hướng cobordant có định hướng với một đa tạp [[simply-connected-space|đơn liên]].
:::

::: proof
*Liên thông.* Nếu $M = \emptyset$, lấy $S^m$. Nếu $M$ có từ hai thành phần liên thông trở lên, hãy chọn hai thành phần của $M$ và lấy một điểm trong mỗi thành phần đó. Một phẫu thuật có định hướng với $\lambda = 1$ trên hai điểm này nối hai thành phần đó lại. Sau hữu hạn bước, $M$ liên thông.

*Hữu hạn phần tử sinh.* Theo @thm:mrse-cw, $M$ tương đương đồng luân với một phức CW hữu hạn liên thông. Nhóm cơ bản của khung 1 chiều của phức này là nhóm tự do có hạng hữu hạn, và có một toàn ánh từ nhóm này lên nhóm cơ bản của phức (@thm:svk-attach-cell, @prop:svk-higher-cells). Vậy có các phần tử $g_1, \dots, g_r$ sinh ra $\pi_1(M)$.

*Một đường tròn được nhúng.* Cho vòng $\gamma \colon S^1 \to M$ đại diện cho $g_1$. Vì $m \geq 3 = 2 \cdot 1 + 1$, vòng này đồng luân với một phép nhúng $c \colon S^1 \to M$ có ảnh $C$. Đây là @prop:trnv-discs. Chứng minh của mệnh đề đó dùng được cho một đường tròn ở số chiều từ $3$ trở lên, như phần lời sau mệnh đề đã nói. Phép đồng luân có thể di chuyển điểm gốc. Vậy $c$ đại diện cho một phần tử liên hợp với $g_1$, sau khi ta nối nó với điểm gốc bằng một đường.

*Phân thớ pháp của nó tầm thường.* Kéo $\nu_C$ về $[0, 1]$. Ở đó nó tầm thường, nên nó nhận được từ $[0, 1] \times \mathbb{R}^{m-1}$ bằng cách dán hai đầu theo một ma trận $A \in \mathrm{GL}_{m-1}(\mathbb{R})$. Vì $M$ và $S^1$ có định hướng, $\nu_C$ cũng có định hướng, và $\det A > 0$. Các ma trận có định thức dương được nối với nhau bằng các đường. Một đường từ $A$ đến ma trận đơn vị cho một khung của $\nu_C$. Vậy có một phép nhúng $\varphi \colon S^1 \times D^{m-1} \to M$ với $\varphi(u, 0) = c(u)$, theo @thm:tubn-tubular.

*Tác động của phẫu thuật.* Đặt $M_0 = M \setminus \varphi(S^1 \times \operatorname{int} D^{m-1})$. Khi đó
$$ M_\varphi = M_0 \cup (D^2 \times S^{m-2}) \quad \text{dọc theo } T = S^1 \times S^{m-2} . $$
Phần bù $M \setminus C$ có thể được đẩy vào $M_0$ dọc theo các bán kính của ống. Vì $C$ có đối chiều $m - 1 \geq 3$, theo @prop:trnv-complement, $M_0$ liên thông và $\pi_1(M_0) \to \pi_1(M)$ là một đẳng cấu.

Với $M_\varphi$, ta dùng định lý van Kampen (@thm:svk-van-kampen), trong đó hai mảnh được làm lớn thêm bằng các vành cổ mở của $T$. Vì $m - 2 \geq 2$, mặt cầu $S^{m-2}$ đơn liên. Vậy $D^2 \times S^{m-2}$ đơn liên, và $\pi_1(T) = \mathbb{Z}$ được sinh bởi $t = [S^1 \times w]$. Do đó $\pi_1(M_\varphi)$ là thương của $\pi_1(M_0)$ theo nhóm con chuẩn tắc sinh bởi ảnh của $t$. Trong $\pi_1(M)$, ảnh này là một phần tử liên hợp với $g_1$, vì $\varphi(S^1 \times w)$ đồng luân với $c$. Do đó $\pi_1(M_\varphi)$ là $\pi_1(M)$ modulo nhóm con chuẩn tắc sinh bởi $g_1$. Các ảnh của $g_2, \dots, g_r$ sinh ra nhóm này. Phẫu thuật có $\lambda = 2$, nên nó có định hướng, và $M_\varphi$ liên thông. Sau $r$ bước, nhóm này tầm thường.
:::

Với $m = 4$, trường hợp đầu tiên là $M = S^1 \times S^3$ với đường tròn $S^1 \times w$. Phần còn lại là $S^1 \times D^3$, và cùng với $D^2 \times S^2$, nó tạo thành biên của $D^2 \times D^3$. Vậy một phẫu thuật biến $S^1 \times S^3$ thành $S^4$.

Chứng minh dùng $m \geq 4$ ở hai chỗ: đường tròn phải có đối chiều ít nhất là $3$, và $S^{m-2}$ phải đơn liên. Với $m = 3$, mảnh mới $D^2 \times S^1$ có nhóm cơ bản của riêng nó, và một phẫu thuật có thể đưa vào cũng nhiều như phần nó lấy đi. Bước tiếp theo sẽ là triệt tiêu đồng điều ở số chiều 2 bằng các phẫu thuật trên các mặt cầu. Ở số chiều $2q$, một cố gắng như vậy gặp một vật cản ở số chiều giữa. Với các $4k$-đa tạp, một phần của vật cản này là ký số của Mục 8.6.

::: check chk:cobd-surgery
1. Giả sử một phẫu thuật với $\lambda = 1$ trên hai điểm thuộc cùng một thành phần liên thông của một mặt có định hướng không phải là phẫu thuật có định hướng. Phẫu thuật này biến $S^2$ thành mặt nào?
2. Những phẫu thuật nào dẫn từ ba mặt cầu $S^2$ đến tập rỗng? Cobordism này trông như thế nào?
3. Hãy kiểm tra @eq:cobd-surgery-euler với phẫu thuật từ $S^1 \times S^3$ đến $S^4$.
:::
