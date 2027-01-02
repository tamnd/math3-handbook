---
title: "Các nghịch lý của quy nạp lùi"
source: content/C21-game-theory/05-extensive-games/08-exgm-paradoxes.md
source_hash: "7ff96f39"
translator: agent
reviewed_by: ""
---

Trong hai trò chơi, các câu trả lời của quy nạp lùi khó tin.

## Trò chơi con rết

Trong trò chơi con rết của @ex:exgm-centipede, quy nạp lùi nói rằng người chơi 1 lấy ngay. McKelvey và Palfrey cho các sinh viên được trả bằng tiền mặt chơi trò chơi sáu nước đi, với $281$ ván trong ba buổi [@mckelveypalfrey1992, Section 2]. Bảng cho, với mỗi nước đi, số ván đi đến nước đi đó và tỉ lệ các ván này trong đó người chơi lấy [@mckelveypalfrey1992, Table IIB].

| Nước đi | 1 | 2 | 3 | 4 | 5 | 6 |
|:--|--:|--:|--:|--:|--:|--:|
| Số ván đi đến nước đi | 281 | 279 | 261 | 205 | 97 | 26 |
| Tỉ lệ lấy | 0.01 | 0.06 | 0.21 | 0.53 | 0.73 | 0.85 |

Chỉ $1$ phần trăm các ván kết thúc ở nước đi 1, và trong $1.4$ phần trăm các ván, cả hai người chơi nhường ở cả sáu nước đi [@mckelveypalfrey1992, pp. 808 and 809]. McKelvey và Palfrey khớp một mô hình trong đó khoảng $5$ phần trăm người chơi là người vị tha, luôn nhường. Trong mô hình này, một người chơi ích kỷ được lợi khi nhường trong một thời gian để trông giống một người vị tha [@mckelveypalfrey1992, pp. 804 and 805]. Các trò chơi trong đó người chơi có các kiểu riêng là chủ đề của Chương 6.

## Chuỗi cửa hàng

Trò chơi chuỗi cửa hàng của Selten là một trò chơi đơn giản ở dạng mở rộng, trong đó lập luận của lý thuyết trò chơi mâu thuẫn với hành vi có thể tin được của con người [@selten1978]. Chúng tôi chỉ đọc bản tóm tắt của bài báo của ông, nên mô tả trò chơi sau đây không lấy từ bài báo đó. Trong trò chơi này, trò chơi gia nhập của @sec:exgm-opening được chơi lần lượt ở mỗi thị trấn trong $n$ thị trấn, mỗi lần với một người gia nhập mới, và chuỗi cửa hàng nhận tổng các lợi ích của nó ở các thị trấn. Ở thị trấn cuối cùng, một lần chống trả không thể thay đổi các lợi ích về sau, nên chuỗi cửa hàng nhượng bộ và người gia nhập vào; bằng quy nạp, trong mọi cân bằng hoàn hảo trò chơi con, mọi người gia nhập đều vào và chuỗi cửa hàng không bao giờ chống trả. Tuy vậy, một chuỗi cửa hàng có nhiều thị trấn dường như có một lý do tốt để chống trả sớm. Mâu thuẫn này là nghịch lý chuỗi cửa hàng trong tiêu đề bài báo của Selten. McKelvey và Palfrey đặt cách tiếp cận của họ trên các hiệu ứng danh tiếng và thông tin không đầy đủ [@mckelveypalfrey1992, p. 804]. Trong một chú thích, họ nêu tên, cùng các công trình khác, các bài báo năm 1982 của Kreps và Wilson và của Kreps, Milgrom, Roberts và Wilson [@mckelveypalfrey1992, p. 804, footnote 3]. Các công trình này giải thích nghịch lý như trên: nếu những người gia nhập nghĩ rằng chuỗi cửa hàng có thể, với một xác suất nhỏ, luôn chống trả, thì một chuỗi cửa hàng ích kỷ cũng chống trả sớm. Chúng tôi không mở các bài báo này; Chương 7 trở lại với các trò chơi lặp.

::: check chk:exgm-paradoxes
1. Trong bảng, trong tất cả $281$ ván, tỉ lệ các ván kết thúc bằng một lần lấy ở nước đi 4 là bao nhiêu?
2. Trong trò chơi chuỗi cửa hàng với $n = 2$ thị trấn, chuỗi cửa hàng có bao nhiêu chiến lược thuần?
:::
