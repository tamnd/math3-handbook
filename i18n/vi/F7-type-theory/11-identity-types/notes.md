---
title: Ghi chú
source: content/F7-type-theory/11-identity-types/notes.md
source_hash: "15e20f76"
translator: agent
reviewed_by: ""
---

## Lịch sử

Martin-Löf đưa ra kiểu đồng nhất cùng hàm khử của nó trong lý thuyết kiểu vị từ năm 1973 của ông [@martinlof1975]. Các bài giảng năm 1980 dùng dạng ngoại diên, với quy tắc biến một chứng minh của một đẳng thức thành một đẳng thức định nghĩa [@martinlof1984]. Streicher phát biểu tiên đề K trong luận án habilitation năm 1993 của ông. Hofmann và Streicher dựng mô hình grupoit và qua đó chỉ ra rằng UIP không suy ra được từ các quy tắc nội hàm [@hofmann1998]. Luận án của Hofmann nghiên cứu xem lý thuyết nội hàm có thể đạt tới bao nhiêu phần của lý thuyết kiểu ngoại diên [@hofmann1997]. Hedberg chứng minh UIP cho các kiểu có đẳng thức quyết định được [@hedberg1998].

Awodey và Warren đọc các kiểu đồng nhất trong lý thuyết đồng luân của các phạm trù mô hình [@awodey2009], và Lumsdaine, cùng một cách độc lập van den Berg và Garner, chứng minh rằng mỗi kiểu là một ∞-grupoit yếu [@lumsdaine2010; @vandenberg2011]. Voevodsky đề xuất tiên đề đơn trị và dựng mô hình trong các tập đơn hình mà Kapulkin và Lumsdaine đã viết lại [@kapulkin2021]. Năm chuyên đề về các nền tảng đơn trị tại Institute for Advanced Study trong các năm 2012 và 2013 đã cho ra cuốn sách HoTT [@hottbook2013]. Cohen, Coquand, Huber và Mörtberg đưa ra lý thuyết kiểu lập phương, trong đó tính đơn trị là một định lý [@cohen2018]. Ahrens, Kapulkin và Shulman xây dựng lý thuyết các phạm trù đơn trị [@ahrens2015].

## Đi tiếp từ đây

Chương 12 đọc ba tiên đề của Lean, `propext`, `Quot.sound` và `Classical.choice`. `#print axioms` liệt kê cả ba cho định lý của Mục 11.7, dù lập luận của nó không dùng tiên đề nào trong số đó. F11 Lý thuyết kiểu đồng luân bắt đầu từ kiểu đồng nhất, các mức h và tiên đề đơn trị của chương này, và thêm các kiểu quy nạp bậc cao. Phần Lean của chương này dựa trên hai quy tắc của Chương 10: quy tắc cho phép `Eq` khử từ `Prop` vào mọi loại, và tính không phân biệt chứng minh cho ra UIP.

## Sách khác

[@hottbook2013] là giáo trình chuẩn: Chương 1 của nó đưa ra các quy tắc và quy nạp đường, Chương 2 đưa ra cấu trúc grupoit và phép vận chuyển, và Chương 4 đưa ra các định nghĩa của tương đương. [@martinlof1984] đưa ra các quy tắc ở dạng ngoại diên, và [@hofmann1997] so sánh lý thuyết nội hàm với lý thuyết ngoại diên.
