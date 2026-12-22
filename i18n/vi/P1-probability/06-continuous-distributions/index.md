---
title: Các phân phối liên tục kinh điển
source: content/P1-probability/06-continuous-distributions/index.md
source_hash: "a2c76b44"
translator: agent
reviewed_by: ""
---

Một cửa hàng làm tròn mỗi giá tiền đến xu gần nhất. Một chuyến xe buýt đến vào một thời điểm ngẫu nhiên. Một cuộc thăm dò hỏi bao nhiêu cử tri ủng hộ một đạo luật mới. Trong mỗi trường hợp, kết quả là một số thực, và không trị riêng lẻ nào có xác suất dương. Chương 3 đã mô tả các kết quả như vậy bằng mật độ (@def:density). Chương này nghiên cứu sáu mật độ trong @fig:cl-laws, mô tả các tình huống như thế.

::: figure fig:cl-laws {fig=p1-continuous-laws width=1}
Sáu mật độ kinh điển. (a) Phân phối đều trên $[-\frac12, \frac12]$. (b) Phân phối mũ với cường độ 1. (c) Phân phối chuẩn tắc. (d) $\operatorname{Gamma}(3, 1)$. (e) $\operatorname{Beta}(2, 5)$. (f) Phân phối Cauchy (đường màu) so với phân phối chuẩn tắc (nét đứt).
:::

Sáu phân phối này liên hệ với nhau. Phân phối đều là nguồn gốc của mọi phân phối khác, vì một hàm phân vị biến một số có phân phối đều thành một số có phân phối cho trước bất kỳ (@thm:quantile-transform). Phân phối mũ là giới hạn của phân phối hình học ở Chương 5, và cũng như phân phối hình học, nó không có trí nhớ. Phân phối gamma là giới hạn của phân phối nhị thức âm. Phân phối chuẩn là phân phối của sai số, còn phân phối khi bình phương và phân phối Cauchy đến từ các số có phân phối chuẩn qua phép bình phương và phép chia.

Phân phối chuẩn được dành nhiều chỗ nhất. Hàm phân phối $\Phi$ của nó không có công thức sơ cấp, nên một chương trình tính nó bằng công thức Simpson. Mục cuối chỉ ra cách máy tính lấy mẫu từ mỗi phân phối.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận ra các phân phối đều, mũ, chuẩn, gamma, beta, khi bình phương và Cauchy, và tính kỳ vọng và phương sai của chúng;
- chứng minh rằng phân phối mũ không có trí nhớ, và rằng một hàm affine của một biến có phân phối chuẩn cũng có phân phối chuẩn;
- tính $\Phi$ bằng tích phân số, và dùng bảng của nó;
- lấy mẫu từ mỗi phân phối bằng các số ngẫu nhiên có phân phối đều.

## Kiến thức cần có

Từ Chương 1, bạn cần xác suất đều trên một khoảng (@def:uniform-interval). Từ Chương 2, bạn cần quy tắc cho phần bù của các biến cố độc lập (@prop:cp-independent-complements). Từ Chương 3, bạn cần mật độ, hàm phân phối, mật độ của một hàm đơn điệu và phép biến đổi phân vị (@def:density, @thm:cdf-properties, @thm:density-transform, @thm:quantile-transform). Từ Chương 4, bạn cần kỳ vọng của một biến có mật độ, luật của nhà thống kê vô thức, phương sai và công thức đuôi (@def:expectation-density, @thm:lotus, @prop:variance-formula, @prop:tail-formula). Từ Chương 5, bạn cần phân phối hình học và tính không nhớ của nó (@def:geometric, @thm:geometric-memoryless, @prop:dl-slots-limit). Từ giáo trình giải tích, bạn cần tích phân suy rộng, tích phân Gauss (@thm:gaussian-integral), hàm gamma (@def:gamma-function) và công thức Simpson (@def:simpson-rule, @thm:simpson-error).
