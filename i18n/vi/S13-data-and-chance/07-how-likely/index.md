---
title: "Khả năng đến đâu? Xác suất từ 0 đến 1"
source: content/S13-data-and-chance/07-how-likely/index.md
source_hash: "1136908a"
translator: agent
reviewed_by: ""
---

Mai có một cái túi đựng sáu thẻ: 3 thẻ đỏ, 2 thẻ xanh lam và 1 thẻ xanh lá. Leo sẽ lấy một thẻ mà không nhìn. Leo nói: “Có ba màu, nên mỗi màu có khả năng 1 trên 3.” Mai lắc đầu: “Có sáu thẻ, và ba thẻ trong số đó màu đỏ. Màu đỏ có khả năng 3 trên 6.” Ai đúng? @fig:prb-opening cho thấy cái túi, và câu trả lời.

::: figure fig:prb-opening {fig=s13-prb-opening width=0.95}
Một túi có 3 thẻ đỏ (R), 2 thẻ xanh lam (B) và 1 thẻ xanh lá (G). Mỗi thẻ trong sáu thẻ đều có khả năng được lấy ra như nhau. Trên đoạn thẳng từ 0 đến 1, màu xanh lá có xác suất $\tfrac{1}{6}$, màu xanh lam $\tfrac{1}{3}$ và màu đỏ $\tfrac{1}{2}$.
:::

Mai đúng. Sáu thẻ có khả năng như nhau, nhưng ba màu thì không. Ở S8, bạn đã gặp khả năng dưới dạng “số cách xảy ra trên tổng số cách”. Trong chương này, ý tưởng đó có một tên gọi là xác suất, và một ký hiệu là $P$. Ta chứng minh rằng một xác suất luôn là một số từ 0 đến 1, và xác suất để một điều không xảy ra bằng 1 trừ xác suất để điều đó xảy ra. Ta cũng học cách tìm các kết quả đồng khả năng trước khi đếm.

::: note {for=teachers}
Chương này biến khả năng của S8 thành xác suất của một biến cố. Mục thứ nhất gọi tên các kết quả của một phép thử và hỏi khi nào chúng đồng khả năng: nhờ tính đối xứng của con xúc xắc hay đồng xu, hoặc nhờ các phần bằng nhau của một vòng quay. Mục thứ hai định nghĩa xác suất của một biến cố, khi các kết quả đồng khả năng, là một tỉ số phần với toàn thể của S9, và viết nó dưới dạng phân số, số thập phân hoặc phần trăm. Mục thứ ba chứng minh rằng mọi xác suất đều nằm giữa 0 và 1, và so sánh xác suất của các túi khác nhau. Mục cuối chứng minh quy tắc cho “không A” và phép cộng xác suất của các biến cố không có kết quả chung, rồi xét tổng số chấm của hai con xúc xắc, vốn không đồng khả năng. Các lỗi hay gặp là xác suất $\tfrac{1}{3}$ cho ba màu có số thẻ khác nhau, tỉ số phần với phần thay cho tỉ số phần với toàn thể, và $\tfrac{1}{11}$ cho mỗi tổng của hai con xúc xắc.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- liệt kê các kết quả của một phép thử, và quyết định xem chúng có đồng khả năng không;
- tìm xác suất của một biến cố khi các kết quả đồng khả năng, dưới dạng phân số, số thập phân và phần trăm;
- đặt một xác suất lên đoạn thẳng từ 0 đến 1, và so sánh hai xác suất;
- tìm xác suất để một biến cố không xảy ra;
- tìm xác suất của các tổng số chấm của hai con xúc xắc từ 36 cặp.

## Trước khi bắt đầu

Từ S8, bạn cần khả năng của một điều là số cách điều đó xảy ra trên tổng số cách, và 36 cách rơi của hai con xúc xắc. Từ S9, bạn cần [[ratio|tỉ số]], [[part-to-whole-ratio|tỉ số phần với toàn thể]] và [[percent|phần trăm]]. Từ S5 và S6, bạn cần rút gọn, so sánh và cộng phân số, và viết một phân số dưới dạng số thập phân.
