---
title: "Không ai nhận được tên của chính mình"
source: content/S21-counting-and-probability/06-complements-inclusion-exclusion/04-inx-derange.md
source_hash: "fe9d71f9"
translator: agent
reviewed_by: ""
---

Bây giờ ta quay lại trò Ông già Noel bí mật. Đánh số năm người bạn từ 1 đến 5, và đánh số tên của họ trên các tấm thẻ theo cùng cách đó. Một lần rút là một hoán vị của 5 tấm thẻ: người 1 nhận một tấm thẻ, người 2 nhận một tấm thẻ khác, và cứ thế. Lần rút thất bại khi có một người $i$ nào đó nhận tấm thẻ $i$.

::: definition def:inx-derangement (Hoán vị không điểm bất động)
Một **hoán vị không điểm bất động** của các đối tượng $1, 2, \dots, n$ là một cách sắp xếp chúng vào các vị trí $1, 2, \dots, n$ sao cho không đối tượng nào ở đúng vị trí của nó. Ta viết $D_n$ cho số hoán vị không điểm bất động của $n$ đối tượng.
:::

Các lần rút thẻ Ông già Noel bí mật không thất bại là các hoán vị không điểm bất động của 5 đối tượng. Các trường hợp nhỏ có thể liệt kê được. Một đối tượng không có hoán vị không điểm bất động nào, vì nó phải đi đến vị trí của chính nó, nên $D_1 = 0$. Hai đối tượng có một hoán vị không điểm bất động, 2 1, nên $D_2 = 1$. Với ba đối tượng, hãy viết hoán vị là danh sách các đối tượng ở các vị trí 1, 2 và 3. Trong $3! = 6$ hoán vị, chỉ có 2 3 1 và 3 1 2 di chuyển mọi đối tượng, nên $D_3 = 2$. Với $n$ lớn hơn, danh sách rất dài, và nguyên lý bao hàm và loại trừ làm thay công việc này.

## Số các hoán vị không điểm bất động

::: theorem thm:inx-derange (Số các hoán vị không điểm bất động)
Với mỗi $n \ge 1$,
$$ D_n = n!\left(1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \dots + (-1)^n \frac{1}{n!}\right). $$
:::

::: proof
Gọi $U$ là tập tất cả $n!$ hoán vị, và gọi $A_i$ là tập các hoán vị có đối tượng $i$ ở đúng vị trí của nó. Một hoán vị là hoán vị không điểm bất động khi và chỉ khi nó không thuộc tập nào trong các tập $A_1, \dots, A_n$. Vậy theo @prop:inx-complement, $D_n = n! - |A_1 \cup \dots \cup A_n|$.

Lấy $k$ tập trong số đó, chẳng hạn cho các đối tượng $i_1, \dots, i_k$. Một hoán vị thuộc cả $k$ tập có $k$ đối tượng này ở đúng vị trí của chúng, và $n - k$ đối tượng còn lại theo thứ tự bất kỳ ở $n - k$ vị trí còn lại. Vậy giao có $(n - k)!$ phần tử, như nhau với mỗi cách chọn $k$ tập. Có $\binom{n}{k}$ cách chọn, nên
$$ S_k = \binom{n}{k}(n - k)! = \frac{n!}{k!\,(n - k)!}\,(n - k)! = \frac{n!}{k!}. $$
Theo @thm:inx-principle, $|A_1 \cup \dots \cup A_n| = \frac{n!}{1!} - \frac{n!}{2!} + \dots + (-1)^{n-1}\frac{n!}{n!}$. Lấy $n! = \frac{n!}{0!}$ trừ đi số này, và đặt thừa số $n!$ ra ngoài.
:::

Với năm người bạn,
$$ D_5 = 120 - 120 + 60 - 20 + 5 - 1 = 44. $$
Vậy 44 trong 120 lần rút không thất bại, như ta đã nói ở đầu chương. 76 lần rút còn lại thất bại, nên một lần rút thất bại thường hơn là thành công.

::: example ex:inx-d4 (Bốn lá thư trong bốn phong bì)
Một thư ký cho 4 lá thư vào 4 phong bì đã ghi địa chỉ một cách ngẫu nhiên. Có bao nhiêu cách để không lá thư nào vào đúng phong bì của nó?

Theo @thm:inx-derange, $D_4 = 24 - 24 + 12 - 4 + 1 = 9$. Một danh sách xác nhận điều này. Các hoán vị không điểm bất động của 1 2 3 4 bắt đầu bằng 2 là 2 1 4 3, 2 3 4 1 và 2 4 1 3. Các hoán vị bắt đầu bằng 3 là 3 1 4 2, 3 4 1 2 và 3 4 2 1. Các hoán vị bắt đầu bằng 4 là 4 1 2 3, 4 3 1 2 và 4 3 2 1.
:::

## Một số ổn định dần

Bảng cho $D_n$ và tỉ lệ $\frac{D_n}{n!}$ của các hoán vị là hoán vị không điểm bất động.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $D_n$ | 0 | 1 | 2 | 9 | 44 | 265 | 1854 | 14 833 |
| $\frac{D_n}{n!}$ | 0 | 0.5 | 0.3333 | 0.375 | 0.3667 | 0.3681 | 0.3679 | 0.3679 |

Các tỉ lệ nhảy lên nhảy xuống, và chúng nhanh chóng ổn định gần 0.3679, như @fig:inx-ratio cho thấy. Mỗi số hạng mới của tổng trong @thm:inx-derange nhỏ hơn số hạng trước nó, và các dấu đan xen, nên các tổng dao động quanh một giới hạn với các bước ngày càng nhỏ. Giới hạn là $\frac{1}{e} = 0.367879\ldots$, trong đó $e$ là [[number-e]] của S18. N1 Giải tích chứng minh điều này bằng chuỗi của $e^x$. Vậy dù 5 người hay 500 người chơi Ông già Noel bí mật, lần rút thành công khoảng 37 lần trong 100 lần.

::: figure fig:inx-ratio {fig=s21-inx-ratio width=0.8}
Tỉ lệ $\frac{D_n}{n!}$ của các hoán vị của $n$ đối tượng di chuyển mọi đối tượng, với $n = 1$ đến 10. Các điểm nhảy lên trên và xuống dưới đường nét đứt tại $\frac{1}{e} \approx 0.3679$, và từ $n = 6$ trở đi chúng cách đường đó không quá 0.0002.
:::

## Một số đối tượng ở đúng vị trí của chúng

Có bao nhiêu lần rút thẻ Ông già Noel bí mật cho đúng một người tên của chính mình? Chọn người đó, có 5 cách. Khi đó 4 người còn lại đều phải không nhận tên của chính mình, đây là một hoán vị không điểm bất động của 4 đối tượng, có $D_4 = 9$ cách. Vậy có $5 \cdot 9 = 45$ lần rút như vậy. Cùng lập luận này chứng minh quy tắc tiếp theo.

::: proposition prop:inx-fixed (Đúng $k$ đối tượng ở đúng vị trí)
Cho $0 \le k \le n$. Số hoán vị của $n$ đối tượng có đúng $k$ đối tượng ở đúng vị trí của chúng là $\binom{n}{k} D_{n-k}$, trong đó $D_0 = 1$.
:::

::: proof
Chọn $k$ đối tượng ở lại đúng vị trí của chúng, có $\binom{n}{k}$ cách. $n - k$ đối tượng còn lại đều phải rời vị trí của chúng, có $D_{n-k}$ cách. Mỗi hoán vị có đúng $k$ đối tượng ở đúng vị trí đến từ đúng một cách chọn như vậy, nên [[multiplication-principle]] cho số đếm. Với $k = n$, hoán vị không di chuyển gì được đếm một lần, đó là lý do $D_0 = 1$.
:::

Với 5 người bạn, số lần rút có đúng 0, 1, 2, 3, 4 và 5 người nhận tên của chính mình là 44, 45, 20, 10, 0 và 1. Tổng của chúng là 120, như phải thế. Không lần rút nào cho đúng 4 người tên của chính mình: nếu 4 người có tên của chính mình, tấm thẻ cuối cùng là tên của người thứ năm.

::: pitfall pit:inx-each-avoids (Mỗi người tránh một tấm thẻ)
Ben nói: “Mỗi người trong 5 người phải tránh một tấm thẻ, nên mỗi người có 4 lựa chọn, và có $4^5 = 1024$ lần rút tốt.” Số này lớn hơn cả 120 lần rút. Các lựa chọn không tự do: các bạn rút từ cùng năm tấm thẻ, và mỗi tấm thẻ đến tay đúng một người. Quy tắc nhân cần cùng một số lựa chọn ở mỗi bước, bất kể các bước trước ra sao, còn ở đây các lựa chọn còn lại phụ thuộc vào các lần rút trước.
:::

::: check chk:inx-derange
1. Dùng @thm:inx-derange để tìm $D_6$.
2. Viết tất cả 6 hoán vị của 1 2 3, và đánh dấu các hoán vị không điểm bất động. Kiểm tra rằng $D_3 = 2$.
3. Sáu học sinh đổi bài kiểm tra cho nhau một cách ngẫu nhiên để chấm. Có bao nhiêu cách để đúng một học sinh nhận được bài của chính mình?
4. Tại sao $D_n$ gần với $\frac{n!}{e}$ khi $n$ lớn? Tính $\frac{6!}{e}$ và so sánh với $D_6$.
:::
