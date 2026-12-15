---
title: "Chữ số 0 ở cuối"
source: content/S6-decimals-and-percent/03-comparing-rounding/01-rnd-equal-decimals.md
source_hash: "56d23fd0"
translator: agent
reviewed_by: ""
---

Ở Chương 2, bạn đã thấy rằng một chữ số 0 ở cuối một số thập phân không làm thay đổi số đó. Trong mục này, ta xem xét lí do, vì đó là công cụ đầu tiên để so sánh số thập phân.

## Cùng một phần, hai tên gọi

Hãy nhìn @fig:rnd-same-squares. Mỗi hình vuông là một cái nguyên. Ở (a), hình vuông được chia thành 10 cột, và 3 cột được tô màu. Phần được tô màu là 3 phần mười, tức là 0.3. Ở (b), hình vuông được chia thành 100 ô, và 30 ô được tô màu. Phần được tô màu là 30 phần trăm, tức là 0.30.

::: figure fig:rnd-same-squares {fig=s6-rnd-same-squares width=0.75}
Hai hình vuông cùng kích thước. (a) 10 cột, có 3 cột được tô màu: 0.3. (b) 100 ô, có 30 ô được tô màu: 0.30. Hai phần được tô màu như nhau.
:::

Hai phần được tô màu như nhau, nên $0.3 = 0.30$. Mỗi cột của (a) là 10 ô của (b), nên 3 cột là 30 ô.

Các trục số trong @fig:rnd-same-line cho thấy cùng điều đó. Trục ở trên được chia theo phần mười, và trục ở dưới được chia theo phần trăm. Hai trục dài bằng nhau. Điểm 0.3 trên trục ở trên nằm ngay phía trên điểm 0.30 trên trục ở dưới.

::: figure fig:rnd-same-line {fig=s6-rnd-same-line width=1}
Hai trục số dài bằng nhau từ 0 đến 1. Trục ở trên được chia theo phần mười, có một chấm tại 0.3. Trục ở dưới được chia theo phần trăm, có một chấm tại 0.30. Đường nét đứt cho thấy hai chấm ở cùng một chỗ.
:::

Hai số thập phân chỉ cùng một số là hai **số thập phân bằng nhau**. Vậy 0.3 và 0.30 là hai số thập phân bằng nhau. 0.30 và 0.300 cũng vậy, và 2.5 và 2.50 cũng vậy.

::: proposition prop:rnd-end-zeros (Chữ số 0 ở cuối)
Khi bạn viết thêm một chữ số 0 vào cuối một số thập phân, sau dấu chấm, bạn được một số thập phân bằng nó. Khi bạn bỏ một chữ số 0 ở cuối một số thập phân, sau dấu chấm, bạn cũng được một số thập phân bằng nó.
:::

::: proof (Vì sao lại như vậy)
Hãy viết số thập phân thành phân số. Ví dụ, $0.3 = \frac{3}{10}$ và $0.30 = \frac{30}{100}$. Hãy nhân cả tử số và mẫu số của $\frac{3}{10}$ với 10. Bạn được $\frac{30}{100}$, một phân số bằng nó (S5, Chương 3). Tương tự, $0.30 = \frac{30}{100} = \frac{300}{1000} = 0.300$. Mỗi chữ số 0 mới nhân cả tử số và mẫu số với 10, nên phân số vẫn giữ nguyên. Trong bảng giá trị theo vị trí, chữ số 0 mới vào một hàng trống ở bên phải. Mỗi chữ số khác vẫn ở hàng của nó, nên giá trị của nó vẫn như trước.
:::

::: example ex:rnd-write-same (Viết với nhiều chữ số thập phân hơn)
Hãy viết 0.7, 4.2 và 6 với hai chữ số thập phân. Hãy viết một chữ số 0 vào cuối mỗi số thập phân: $0.7 = 0.70$ và $4.2 = 4.20$. Số 6 không có dấu chấm. Một số tự nhiên có một dấu chấm sau hàng đơn vị, nhưng ta không viết nó ra. Hãy viết dấu chấm và hai chữ số 0: $6 = 6.00$.
:::

::: example ex:rnd-same-mass (Hai nhãn cho một khối lượng)
Một túi bột mì có nhãn ghi 1.5 kg. Kim đặt túi lên cân, và cân cho thấy 1.50 kg. Nhãn có sai không? Không. 1.50 là 150 phần trăm, và 1.5 là 15 phần mười, tức là 150 phần trăm. Nhiều cái cân cho thấy hai chữ số thập phân, nên chúng viết một chữ số 0 ở cuối.
:::

::: pitfall pit:rnd-middle-zero (Chỉ chữ số 0 ở cuối)
Ben nói rằng 0.35 và 0.305 là hai số thập phân bằng nhau, “vì chữ số 0 không làm thay đổi số”. Nhưng chữ số 0 trong 0.305 không ở cuối. Nó ở hàng phần trăm, và nó đẩy chữ số 5 sang hàng phần nghìn. $0.35 = 0.350$ là 350 phần nghìn, còn 0.305 là 305 phần nghìn. Ngoài ra, một chữ số 0 ở cuối một số tự nhiên làm thay đổi số đó: 3 và 30 không bằng nhau. Chỉ một chữ số 0 sau dấu chấm, ở cuối, mới giữ nguyên số đó.
:::

::: check chk:rnd-equal
1. Số nào trong các số sau bằng 0.6: 0.60, 0.06, 0.600, 6.0?
2. Hãy viết 2.4, 0.08 và 15 với ba chữ số thập phân.
3. Trên một hình vuông một trăm ô, bạn tô màu bao nhiêu ô cho 0.7? Hãy dùng câu trả lời của bạn để giải thích vì sao $0.7 = 0.70$.
:::
