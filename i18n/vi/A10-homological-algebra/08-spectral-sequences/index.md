---
title: "Dãy phổ"
source: content/A10-homological-algebra/08-spectral-sequences/index.md
source_hash: "60a1eced"
translator: agent
reviewed_by: ""
---

Một phức với một phức con có một dãy khớp dài. Dãy này so sánh đối đồng điều của phức con, của thương và của toàn bộ phức, và một cấu xạ nối quyết định mọi điều. Nhiều phức đi kèm với một chuỗi dài hơn các phức con. @fig:spsq-opening cho thấy một phức nhỏ có ba tầng. Đối đồng điều của mỗi tầng thì dễ tìm. Bao nhiêu phần của nó sống sót trong đối đồng điều của toàn bộ phức?

::: figure fig:spsq-opening {fig=a10-spsq-opening width=0.95}
Một phức có ba tầng. Mỗi chấm là một phần tử cơ sở, và mỗi mũi tên là một phần của vi phân. Các mũi tên bên trong một tầng triệt tiêu trước, sau đó đến các mũi tên rơi xuống một tầng, rồi đến các mũi tên rơi xuống hai tầng. Hai chấm rỗng sống sót.
:::

Câu trả lời đến theo từng vòng. Ở mỗi vòng, một vi phân xóa đi các cặp lớp, và vi phân của các vòng sau nối những tầng ở xa nhau hơn. Một *dãy phổ* là bản ghi của các vòng này. Chương này nghiên cứu cỗ máy mà chưa có các ứng dụng của nó. Chương định nghĩa các trang và giới hạn của chúng, và xây dựng chúng từ một cặp khớp. Chương cho thấy giới hạn nói gì về câu trả lời, và không nói gì. Chương 9 đưa các phức kép vào cỗ máy, và Chương 10 đưa vào hợp thành của hai hàm tử.

## Mục tiêu

Sau chương này, bạn có thể:

- đọc một trang của một dãy phổ, và nói mỗi vi phân bắt đầu và kết thúc ở đâu;
- lấy cặp dẫn xuất của một cặp khớp, và tìm các trang của một phức có lọc trên một trường;
- nói sự hội tụ nghĩa là gì, và dùng các cạnh cùng định lý so sánh;
- viết ra dãy khớp của năm số hạng ở bậc thấp, và dãy khớp dài của một trang có hai hàng;
- nhận ra khi nào trang giới hạn xác định câu trả lời, và dùng một tích để tìm các vi phân.

## Kiến thức cần có

Bạn cần các phức và bổ đề con rắn từ Chương 1, và dãy khớp dài cùng cấu xạ nối của nó từ Chương 2. Giới hạn dẫn xuất của Chương 4 xuất hiện trong một bài tập. Phần lớn các ví dụ là không gian vectơ trên một trường, mà trong chương này chúng tôi gọi là $K$, vì $k$ là tên của một ánh xạ.
