---
title: "Chiếc máy dùng lần thứ hai thì rẻ hơn"
source: content/C7-combinatorial-optimization/09-submodular-functions/01-subm-opening.md
source_hash: "b1a02d69"
translator: agent
reviewed_by: ""
---

Lấy xưởng trong hình, và viết ra mọi lựa chọn. Với một tập $S$ các dự án, gọi $f(S)$ là chi phí của các máy mà $S$ cần, trừ đi các khoản thu của các dự án trong $S$. Vậy $f(S)$ là khoản lỗ, và $-f(S)$ là lợi nhuận.

| Các dự án $S$ | $\emptyset$ | 1 | 2 | 3 | 1, 2 | 1, 3 | 2, 3 | 1, 2, 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Máy | không có | A, B | A | B, C | A, B | A, B, C | A, B, C | A, B, C |
| Chi phí | 0 | 10 | 6 | 9 | 10 | 15 | 15 | 15 |
| Khoản thu | 0 | 8 | 5 | 4 | 13 | 12 | 9 | 17 |
| $f(S)$ | 0 | 2 | 1 | 5 | $-3$ | 3 | 6 | $-2$ |

Giá trị nhỏ nhất là $-3$. Vậy các dự án 1 và 2 là lựa chọn tốt nhất, với lợi nhuận 3. Một người chủ bắt đầu từ chỗ chưa có gì và thêm từng dự án một, chừng nào lợi nhuận còn tăng, thì không bao giờ đến được đó. Ngay bước đầu tiên đã dẫn đến một khoản lỗ.

## Cũng lựa chọn ấy dưới dạng một lát cắt

Với 30 dự án, bảng có $2^{30}$ cột, hơn một tỉ. Nhưng ta biết một cách tốt hơn từ D12 (@prop:flw-project-selection). Dựng mạng của @fig:subm-opening. Cung từ $s$ đến một dự án có khả năng thông qua bằng khoản thu của dự án ấy, cung từ một máy đến $t$ có khả năng thông qua bằng chi phí của máy ấy, và các cung ở giữa có khả năng thông qua $\infty$. Nếu một lát cắt có khả năng thông qua hữu hạn và có một dự án ở phía của $s$, thì các máy của dự án ấy cũng ở phía đó.

Gọi $S$ là tập các dự án ở phía của $s$, và giả sử các máy ở phía đó đúng là các máy mà chúng cần. Các cung của lát cắt đi từ $s$ đến các dự án mà ta từ chối, và từ các máy mà ta mua đến $t$. Vậy khả năng thông qua của lát cắt là
$$ \underbrace{17 - \text{khoản thu của } S}_{\text{từ chối}} + \underbrace{\text{chi phí của } S}_{\text{mua}} = 17 + f(S) . $$ {#eq:subm-cut-value}
Ở đây 17 là tổng của mọi khoản thu. Lợi nhuận *lớn nhất* đã trở thành lát cắt *nhỏ nhất*, vì lợi nhuận có mặt với dấu trừ. Với $S = \{1, 2\}$, lát cắt có các cung $(s, 3)$, $(\mathrm{A}, t)$ và $(\mathrm{B}, t)$, và khả năng thông qua của nó là $4 + 6 + 4 = 14 = 17 - 3$. Chỉ một lần tính [[network-flow|luồng]] là tìm được một lát cắt nhỏ nhất (Mục 4.2), và luồng có giá trị 14 chứng minh rằng không có lát cắt nào nhỏ hơn.

## Điều gì làm cho cách này thành công?

Mạng này biết các máy. Giả sử có người giấu các máy đi và chỉ trả lời những câu hỏi có dạng “$f(S)$ bằng bao nhiêu?”. Ta còn tìm được tập tốt nhất mà không phải hỏi về mọi tập không?

Với một hàm tùy ý thì không thể: tập tốt nhất có thể đúng là tập mà ta chưa hỏi. Vậy ta cần một tính chất của $f$. Hãy xem chi phí tăng thêm về máy cho dự án 2.

| Đã chọn | $\emptyset$ | 3 | 1 | 1, 3 |
| --- | --- | --- | --- | --- |
| Chi phí tăng thêm cho dự án 2 | 6 | 6 | 0 | 0 |

Khi tập đã chọn lớn lên, chi phí tăng thêm chỉ có thể giảm hoặc giữ nguyên. Một máy đã có thì không bao giờ phải mua lần thứ hai, và một máy là mới đối với một tập lớn thì cũng là mới đối với mỗi tập nhỏ hơn. Các khoản thu không làm hỏng điều này, vì mỗi dự án thêm cùng một khoản thu vào mỗi tập. *Chương này cho thấy rằng tính chất trong bảng cuối là đủ.* Nó cho một đa diện, một hàm lồi, một chứng chỉ cho giá trị nhỏ nhất, và một thuật toán chỉ hỏi về các giá trị.

::: check chk:subm-opening
1. Tính chi phí tăng thêm về máy cho dự án 3, với mỗi tập gồm các dự án khác.
2. Lát cắt nào ứng với các dự án 1 và 3? Kiểm tra khả năng thông qua của nó bằng @eq:subm-cut-value.
3. Khoản thu của dự án 3 phải lớn đến mức nào để cả ba dự án cùng nhau là một lựa chọn tốt nhất?
4. Một chiếc máy bị mòn: với một dự án nó tốn 4, còn với hai dự án nó cần sửa chữa và tốn tổng cộng 9. Chi phí tăng thêm có còn giảm không?
:::
