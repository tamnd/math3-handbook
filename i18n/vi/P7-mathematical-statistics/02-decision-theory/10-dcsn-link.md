---
title: "Liên kết: trò chơi giữa hai người"
source: content/P7-mathematical-statistics/02-decision-theory/10-dcsn-link.md
source_hash: "586014f2"
translator: agent
reviewed_by: ""
---

## Trò chơi giữa hai người {#sec:dcsn-link-games link=C4}

C4 xét [[matrix-game|trò chơi ma trận]]. Một người chơi chọn một hàng, người kia chọn một cột, và phần tử của ma trận là số tiền mà người chơi thứ hai phải trả. Cả hai có thể chọn ngẫu nhiên. [[minimax-theorem|Định lý minimax]] nói rằng trò chơi có một giá trị (@thm:lpsx-minimax). Một bài toán quyết định với hữu hạn tham số và hữu hạn quy tắc là một trò chơi như vậy. Các hàng là các tham số, các cột là các quy tắc, và các phần tử là các rủi ro. Một chiến lược hỗn hợp của người chơi thứ nhất là một tiên nghiệm, và một chiến lược hỗn hợp của người chơi thứ hai là một quy tắc ngẫu nhiên hóa. Một chiến lược tối ưu của người chơi thứ nhất là một tiên nghiệm bất lợi nhất.

Hai cuốn sách chứng minh định lý theo hai cách khác nhau. C4 dùng tính đối ngẫu của quy hoạch tuyến tính, và cách này cũng cho một phương pháp chính xác để tính các chiến lược. Ở đây ta tách một tập lồi khỏi tập mọi vectơ có tất cả các tọa độ nhỏ hơn giá trị của trò chơi, và cách này cũng dùng được cho vô hạn quy tắc.
