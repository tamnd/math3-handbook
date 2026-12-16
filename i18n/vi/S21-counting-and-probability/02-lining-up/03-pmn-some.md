---
title: "Một số đồ vật theo thứ tự"
source: content/S21-counting-and-probability/02-lining-up/03-pmn-some.md
source_hash: "55961bbe"
translator: agent
reviewed_by: ""
---

Tám vận động viên chạy trong một trận chung kết. Ba người đầu tiên nhận huy chương vàng, bạc và đồng. Các huy chương có thể được trao cho các vận động viên theo bao nhiêu cách, nếu không có hai người về cùng lúc?

Huy chương vàng có thể trao cho bất kỳ ai trong 8 vận động viên. Với mỗi người giành huy chương vàng, huy chương bạc có thể trao cho bất kỳ ai trong 7 vận động viên còn lại. Sau đó huy chương đồng có thể trao cho bất kỳ ai trong 6 vận động viên còn lại. Theo @cor:mpr-steps, có $8 \cdot 7 \cdot 6 = 336$ cách. Ở đây ta chỉ xếp thứ tự 3 trong 8 vận động viên.

::: definition def:pmn-permutation (Chỉnh hợp chập k của n đồ vật)
Cho $S$ là một tập gồm $n$ đồ vật, và cho $0 \le k \le n$. Một **chỉnh hợp** chập $k$ từ $S$ là một danh sách gồm $k$ đồ vật khác nhau của $S$, theo thứ tự.
:::

Các kết quả của trận chung kết là các chỉnh hợp chập 3 từ tập 8 vận động viên. Một hoán vị của $S$, như ở @sec:pmn-orders, là một chỉnh hợp của tất cả $n$ đồ vật của $S$.

## Số các chỉnh hợp

::: theorem thm:pmn-some (Số các chỉnh hợp)
Cho $0 \le k \le n$. Số các chỉnh hợp chập $k$ từ một tập gồm $n$ đồ vật là
$$ n \cdot (n - 1) \cdots (n - k + 1) = \frac{n!}{(n - k)!}. $$
Tích ở vế trái có $k$ thừa số. Với $k = 0$, đó là tích rỗng, bằng 1.
:::

::: proof
Điền $k$ vị trí của danh sách từ trái sang. Với mỗi cách điền $j - 1$ vị trí đầu, vị trí $j$ có thể nhận bất kỳ đồ vật nào trong $n - (j - 1)$ đồ vật chưa được dùng. Theo @cor:mpr-steps, số danh sách là tích của các số $n, n - 1, \dots, n - k + 1$. Với $k = 0$, có một danh sách, đó là danh sách rỗng.

Với dạng thứ hai, viết $n!$ thành tích của các thừa số từ $n$ giảm xuống $n - k + 1$ và các thừa số từ $n - k$ giảm xuống 1:
$$ n! = \bigl(n \cdot (n - 1) \cdots (n - k + 1)\bigr) \cdot (n - k)!. $$
Chia cả hai vế cho $(n - k)!$.
:::

Với $k = n$, định lý cho $\frac{n!}{0!} = n!$, là số các hoán vị. Với $k = 1$, định lý cho $n$, vì một danh sách gồm một đồ vật chính là một đồ vật.

Hai dạng của phép đếm có những công dụng khác nhau. Tích tốt hơn cho việc tính toán: số các chỉnh hợp chập 3 từ 100 đồ vật là $100 \cdot 99 \cdot 98 = 970\,200$, và không ai cần tính $100!$. Thương của các giai thừa tốt hơn cho đại số, như ở Chương 3.

::: example ex:pmn-officers (Ban cán sự của một câu lạc bộ)
Một câu lạc bộ có 20 thành viên bầu ra một chủ nhiệm, một thư ký và một thủ quỹ. Đây là ba người khác nhau. Câu lạc bộ có thể chọn người cho ba chức vụ theo bao nhiêu cách?

Một kết quả là một danh sách gồm 3 thành viên khác nhau: đầu tiên là chủ nhiệm, sau đó là thư ký, rồi đến thủ quỹ. Thứ tự là quan trọng, vì Ana làm chủ nhiệm và Bo làm thư ký không phải là cùng một kết quả với Bo làm chủ nhiệm và Ana làm thư ký. Theo @thm:pmn-some, có $20 \cdot 19 \cdot 18 = 6840$ kết quả.
:::

::: example ex:pmn-digits (Các số có các chữ số khác nhau)
Bạn có thể lập được bao nhiêu số có 4 chữ số từ các chữ số 1 đến 9, nếu không có chữ số nào lặp lại?

Một số là một chỉnh hợp chập 4 từ 9 chữ số. Vậy có $9 \cdot 8 \cdot 7 \cdot 6 = 3024$ số. Hãy so sánh với @ex:mpr-codes, ở đó chữ số 0 cũng được dùng.
:::

## Khi thứ tự không quan trọng

::: pitfall pit:pmn-order-matters (Một nhóm không phải là một danh sách)
“Ba trong 8 vận động viên được vào cuộc đua tiếp theo. Có bao nhiêu cách chọn ba người này?” Đáp số không phải là 336. Một nhóm ba vận động viên, chẳng hạn $\{A, B, C\}$, xuất hiện 6 lần trong danh sách các chỉnh hợp, dưới dạng $ABC$, $ACB$, $BAC$, $BCA$, $CAB$ và $CBA$. Vậy số nhóm là $\frac{336}{6} = 56$. Chỉ dùng chỉnh hợp khi thứ tự của các đồ vật được chọn là quan trọng. Chương 3 đếm các nhóm.
:::

::: check chk:pmn-some
1. Hai vị trí đầu của một cuộc đua có 5 vận động viên có thể được xác định theo bao nhiêu cách, nếu không có hai người về cùng lúc?
2. Tính số các chỉnh hợp chập 2 từ 10 đồ vật và chập 10 từ 10 đồ vật.
3. Có bao nhiêu xâu gồm 3 chữ cái khác nhau lấy từ 26 chữ cái A đến Z?
4. Phép đếm nào dùng chỉnh hợp: (a) các mã gồm 4 chữ số khác nhau của một ổ khóa, (b) các đội 3 người chơi chọn từ một lớp?
:::
