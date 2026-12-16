---
title: "Khi một biến cố cho biết về một biến cố khác: xác suất có điều kiện"
source: content/S21-counting-and-probability/08-given-information/index.md
source_hash: "0fd01d59"
translator: agent
reviewed_by: ""
---

Một gia đình có hai con. Bạn không biết các con là trai hay gái, nhưng người mẹ nói với bạn: “Ít nhất một đứa là con gái.” Xác suất để cả hai đứa đều là con gái là bao nhiêu? Hầu hết mọi người trả lời $\frac{1}{2}$, vì đứa còn lại là trai hoặc gái. Đáp số là $\frac{1}{3}$.

::: figure fig:cnd-opening {fig=s21-cnd-opening width=0.6}
Bốn gia đình hai con đồng khả năng, với con lớn viết trước. Tin “ít nhất một đứa là con gái” loại bỏ gia đình BB. Còn lại ba gia đình, và chỉ một trong số đó, GG, có hai con gái.
:::

@fig:cnd-opening cho thấy lý do. Với con lớn viết trước, bốn gia đình BB, BG, GB và GG là đồng khả năng. Tin này chỉ loại bỏ BB. Còn lại ba gia đình, đồng khả năng, và hai con gái là một trong số đó. Tin này đã thay đổi không gian mẫu, và vì vậy nó đã thay đổi xác suất. Chương này chỉ ra cách tìm một xác suất sau khi ta biết rằng một biến cố nào đó đã xảy ra.

::: note {for=teachers}
@sec:cnd-restrict bắt đầu từ phép đếm: khi ta biết rằng $B$ đã xảy ra, $B$ trở thành không gian mẫu mới. @sec:cnd-definition biến điều này thành định nghĩa $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$, định nghĩa này cũng dùng được cho các bảng tần số và cho các mô hình có các kết quả không đồng khả năng. @sec:cnd-product viết định nghĩa dưới dạng một tích và giải thích các số trên các nhánh của một sơ đồ cây. @sec:cnd-total cộng các đường đi của một cây: đây là công thức xác suất toàn phần. @sec:cnd-reverse chỉ ra rằng $P(A \mid B)$ và $P(B \mid A)$ là hai số khác nhau, và chuẩn bị cho công thức Bayes ở Chương 10. Lỗi thường gặp là đọc $P(A \mid B)$ thành $P(B \mid A)$. Hãy yêu cầu học sinh nói mỗi xác suất có điều kiện bằng lời, với cụm “trong số những người”.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. tìm một xác suất có điều kiện bằng cách đếm trong không gian mẫu mới, hoặc từ một bảng tần số;
2. dùng định nghĩa $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ và các quy tắc mà xác suất có điều kiện tuân theo;
3. tìm xác suất của “$A$ và $B$” bằng công thức nhân và một sơ đồ cây, cả cho các lần rút không hoàn lại;
4. tìm xác suất của một biến cố có thể xảy ra theo nhiều cách bằng công thức xác suất toàn phần;
5. phân biệt $P(A \mid B)$ với $P(B \mid A)$, và tìm số này từ số kia.

## Những gì bạn cần

Từ Chương 7, bạn cần [[sample-space-school|không gian mẫu]], các [[event-school|biến cố]], quy tắc $P(A) = \frac{|A|}{|\Omega|}$ cho các kết quả đồng khả năng, [[addition-rule-probability|công thức cộng xác suất]] cho các biến cố [[mutually-exclusive-events|xung khắc]], và quy tắc của phần bù. Từ S13, Chương 9, bạn cần [[tree-diagram|sơ đồ cây]] của một phép thử nhiều giai đoạn và các lần rút [[without-replacement|không hoàn lại]].
