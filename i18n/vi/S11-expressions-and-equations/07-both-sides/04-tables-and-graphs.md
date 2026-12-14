---
title: Bảng và đồ thị
source: content/S11-expressions-and-equations/07-both-sides/04-tables-and-graphs.md
source_hash: "26f03659"
translator: agent
reviewed_by: ""
---

Ana có 4 euro trong ống tiết kiệm và mỗi tuần để dành thêm 3 euro. Ben có 10 euro và mỗi tuần để dành thêm 1 euro. Sau $x$ tuần, Ana có $3x + 4$ euro và Ben có $x + 10$ euro. Khi nào hai bạn có số tiền bằng nhau? Đây lại là câu hỏi $3x + 4 = x + 10$, phương trình về các viên bi của Mia. @fig:bot-table trả lời câu hỏi đó bằng một [[table-of-values|bảng giá trị]].

::: figure fig:bot-table {fig=s11-bot-table width=0.85}
Số tiền để dành của Ana và Ben qua từng tuần. Ở tuần 3, cả hai đều có 13 euro. Hàng cuối cho thấy số tiền của Ana trừ số tiền của Ben: hiệu này tăng 2 mỗi tuần, nên nó chỉ bằng 0 ở tuần 3.
:::

Hãy đọc bảng từ trái sang phải. Lúc đầu Ben có nhiều hơn 6 euro. Mỗi tuần Ana để dành nhiều hơn Ben 2 euro, nên khoảng cách giảm đi 2. Sau 3 tuần, khoảng cách bằng 0, và cả hai đều có 13 euro. Sau đó Ana có nhiều hơn. Vậy $x = 3$ là nghiệm, và hàng cuối cho thấy không có nghiệm nào khác.

## Phương pháp lập bảng

Bảng giá trị của hai vế cho ta một nghiệm ở cột mà hai vế bằng nhau. Đây là cách thử đầu tiên tốt khi nghiệm là một số tự nhiên nhỏ.

::: example ex:bot-table (Giải bằng bảng)
Giải $5x - 3 = 2x + 9$ bằng bảng.

Bước 1. Lập một hàng cho mỗi vế, và điền các giá trị $x = 1, 2, 3, 4, 5$.

Bước 2. Tìm cột mà hai hàng bằng nhau. Trong @fig:bot-sign-table, chúng bằng nhau tại $x = 4$, ở đó cả hai vế đều bằng 17.

Bước 3. Nhìn khoảng cách giữa hai hàng. Nó thay đổi 3 đơn vị từ cột này sang cột kế tiếp, nên hai hàng chỉ bằng nhau ở một cột. Nghiệm là $x = 4$.
:::

## Phương pháp đồ thị

Ta cũng có thể vẽ mỗi vế của $3x + 4 = x + 10$ thành một đường. Lấy các điểm $(x, 3x + 4)$ cho Ana và các điểm $(x, x + 10)$ cho Ben. Mỗi tập điểm nằm trên một đường thẳng, như trong @fig:bot-graph. Hai đường thẳng cắt nhau tại một điểm.

::: figure fig:bot-graph {fig=s11-bot-graph width=0.7}
Hai đường thẳng $y = 3x + 4$ và $y = x + 10$ cắt nhau tại điểm $(3, 13)$. Kẻ một đường từ giao điểm xuống trục $x$ để đọc nghiệm $x = 3$.
:::

Tại giao điểm, hai đường thẳng có cùng độ cao. Vậy tọa độ thứ nhất của giao điểm là một nghiệm của phương trình, còn tọa độ thứ hai là giá trị chung của hai vế.

::: remark rem:bot-graph (Nghiệm là giao điểm)
Một số $s$ là nghiệm của phương trình $A = B$ khi và chỉ khi đồ thị của $y = A$ và $y = B$ gặp nhau tại một điểm có tọa độ thứ nhất là $s$. Với một phương trình bậc nhất, các đồ thị là đường thẳng. Hai đường thẳng có độ dốc khác nhau cắt nhau tại đúng một điểm, khớp với @prop:bot-one-solution.
:::

Độ dốc của một đường thẳng là hệ số của $x$. Đường thẳng của Ana đi lên 3 đơn vị với mỗi bước 1 đơn vị sang phải, còn đường thẳng của Ben đi lên 1 đơn vị. Chương 12 và các tập sau nói thêm về độ dốc.

## Khi bảng bỏ sót đáp số

Một bảng chỉ có các số tự nhiên có thể bỏ sót nghiệm. Phương trình $6x + 5 = 2x + 7$ có nghiệm $\frac{1}{2}$, nằm giữa cột $x = 0$ và cột $x = 1$. Tại $x = 0$ vế trái nhỏ hơn, tại $x = 1$ vế trái lớn hơn, nên giữa hai cột đó hai vế đổi thứ tự. @fig:bot-between điền thêm các cột giữa 0 và 1.

::: figure fig:bot-between {fig=s11-bot-between width=0.7}
Hai vế của $6x + 5 = 2x + 7$ với $x$ từ 0 đến 1, mỗi bước $\frac{1}{4}$. Hai vế bằng nhau tại $x = \frac{1}{2}$, ở đó cả hai đều bằng 8.
:::

Đồ thị cho thấy cùng một điều: các đường thẳng cắt nhau ở giữa các đường lưới. Bạn thấy được chúng cắt nhau ở khoảng nào, nhưng không thấy giá trị chính xác. Vậy bảng hoặc đồ thị giúp bạn đoán, còn các bước biến đổi của @sec:moving-terms tìm ra đáp số chính xác.

## Những đường thẳng không bao giờ gặp nhau

Đây là một ví dụ mà cách làm này không dùng được: một phương trình mà không bảng nào và không đồ thị nào giải được. Xét $x + 2 = x + 5$. Vế phải luôn lớn hơn vế trái 3 đơn vị. @fig:bot-parallel cho thấy hai đường thẳng $y = x + 5$ và $y = x + 2$.

::: figure fig:bot-parallel {fig=s11-bot-parallel width=0.7}
Hai đường thẳng $y = x + 5$ và $y = x + 2$ có cùng độ dốc. Khoảng cách giữa chúng là 3 tại mọi $x$, nên chúng không bao giờ gặp nhau.
:::

Hai đường thẳng không bao giờ cắt nhau, nên phương trình không có nghiệm. Với các bước biến đổi, bạn cũng thấy điều đó: lấy $x$ ra khỏi cả hai vế, bạn được $2 = 5$, là một câu sai. Điều này xảy ra khi $a = c$ trong $ax + b = cx + d$, và Chương 12 sẽ nghiên cứu trường hợp đó.

::: pitfall pit:bot-read-graph (Đồ thị chỉ cho một số đoán)
Các đường thẳng của $6x + 5 = 2x + 7$ cắt nhau gần $x = 0.5$. Bạn có thể đọc nhầm thành $x = 0.4$ hoặc $x = 0.6$. Hãy coi một giá trị đọc từ đồ thị là một số đoán, và thử lại bằng cách thay số: $6 \cdot 0.4 + 5 = 7.4$ và $2 \cdot 0.4 + 7 = 7.8$, nên $0.4$ không phải là nghiệm.
:::

::: check chk:bot-tables
1. Lập bảng giá trị của $2x + 1$ và $x + 4$ với $x = 0$ đến $5$. Hai hàng bằng nhau ở đâu?
2. Không vẽ hình: hai đường thẳng $y = 4x - 1$ và $y = 2x + 5$ cắt nhau ở đâu?
3. Hai đường thẳng $y = 2x + 1$ và $y = 2x - 3$ có cắt nhau không? Hãy giải thích bằng phương trình $2x + 1 = 2x - 3$.
:::
