---
title: Ghi chú
source: content/D11-olympiad-combinatorics/12-games/notes.md
source_hash: "69a16681"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1913, E. Zermelo đặt câu hỏi một người chơi cờ vua ở thế thắng nghĩa là gì, và một chiến thắng như vậy có thể cần bao nhiêu nước đi [@zermelo1913]. Những người viết sau này phát biểu kết quả của ông thành khẳng định rằng một người chơi có thể ép thắng hoặc cả hai có thể ép ít nhất một trận hòa, ý tưởng đằng sau @thm:cgt-zermelo. U. Schwalbe và P. Walker so sánh các phát biểu này với bài báo của ông, và họ lưu ý rằng ông không dùng quy nạp ngược [@schwalbe2001]. C. L. Bouton giải trò chơi Nim và đặt tên cho nó năm 1901 [@bouton1901]. Sáu năm sau, W. A. Wythoff giải trò chơi hai đống mang tên ông, và câu trả lời của ông dùng tỉ số vàng [@wythoff1907]. R. P. Sprague năm 1935 [@sprague1935] và P. M. Grundy năm 1939 [@grundy1939] tìm ra @thm:cgt-sprague-grundy một cách độc lập với nhau. Năm 1956, R. K. Guy và C. A. B. Smith tính các giá trị của Kayles và nhiều trò chơi khác cùng kiểu, và họ chứng minh chu kỳ 12 của Kayles [@guy1956].

P. Hein phát minh ra Hex năm 1942, và từ tháng 12 năm 1942 ông viết về nó trên tờ báo Đan Mạch Politiken dưới tên Polygon [@hayward2019]. J. Nash tìm ra trò chơi một lần nữa tại Princeton năm 1948. M. Gardner ghi công cho Nash chứng minh rằng người đi trước trong Hex có một chiến lược thắng, đó là chứng minh bằng đánh cắp chiến lược của @prop:cgt-hex-first [@lagarias1999]. D. Gale mô tả Chomp năm 1974 [@gale1974], và năm 1979 ông chứng minh định lý Hex và chỉ ra rằng nó tương đương với định lý điểm bất động của Brouwer trong mặt phẳng [@gale1979].

Ba bài toán có tên đến từ kỳ thi Putnam. Đống sỏi của @prop:cgt-prime-heap là Bài A2 năm 2006 [@putnam2006], khối đa diện của @prop:cgt-polyhedron là Bài B2 năm 2002 [@putnam2002], và các chốt của @prop:cgt-pegs là Bài B2 năm 2020 [@putnam2020].

## Đi tiếp từ đây

Mọi trò chơi của chương này đều vô tư: cả hai người chơi có cùng các nước đi. Trong một trò chơi thiên vị, như cờ vua hay cờ vây, hai người chơi có các nước đi khác nhau. J. H. Conway xây dựng một lý thuyết về các trò chơi thiên vị vào những năm 1970, trong đó mỗi trò chơi có một giá trị có thể là một số, một số nim như các giá trị của chương này, hoặc không phải cả hai. Lý thuyết này là chủ đề của [@berlekamp2001].

C21, Lý thuyết trò chơi, nghiên cứu các trò chơi thuộc một loại khác, trong đó hai người chơi chọn cùng lúc và với thông tin bị ẩn. Các định lý tồn tại của nó dùng định lý điểm bất động của Brouwer, định lý mà Gale liên hệ với Hex.

Đây là chương cuối cùng của D11. Các phương pháp của những chương trước quay trở lại ở đây. Các thế P tạo thành một tập bất biến như trong Chương 2, các chứng minh rằng trò chơi kết thúc là các đơn biến như trong Chương 3, và một chiến lược thắng là một phép xây dựng như trong Chương 11.

## Sách khác

[@berlekamp2001] là cuốn sách kinh điển về các trò chơi tổ hợp, với trò chơi Nim, Kayles, trò chơi Wythoff và nhiều trò chơi khác trong tập đầu tiên của nó. [@engel1998] có một chương về trò chơi với nhiều bài toán ngắn thuộc loại trong @exr:cgt-take-three và @exr:cgt-dominoes.
