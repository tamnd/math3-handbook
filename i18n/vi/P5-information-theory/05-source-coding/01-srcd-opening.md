---
title: "Năm chữ cái, hai mã"
source: content/P5-information-theory/05-source-coding/01-srcd-opening.md
source_hash: "7ee27cc2"
translator: agent
reviewed_by: ""
---

Các chữ cái $a, b, c, d, e$ có các xác suất 0.4, 0.2, 0.2, 0.1 và 0.1. Một mã cho mỗi chữ cái một từ gồm các bit, và văn bản trở thành danh sách các từ này, viết liền nhau không có dấu cách.

| Chữ cái | Xác suất | Độ dài cố định | Mã A | Mã B | Mã C |
| --- | --- | --- | --- | --- | --- |
| $a$ | 0.4 | 000 | 00 | 0 | 0 |
| $b$ | 0.2 | 001 | 01 | 10 | 1 |
| $c$ | 0.2 | 010 | 10 | 110 | 00 |
| $d$ | 0.1 | 011 | 110 | 1110 | 01 |
| $e$ | 0.1 | 100 | 111 | 1111 | 10 |
| độ dài trung bình | | 3 | 2.2 | 2.2 | 1.4 |

Độ dài trung bình là số bit trung bình cho một chữ cái. Với mã A, độ dài này là $0.4 \cdot 2 + 0.2 \cdot 2 + 0.2 \cdot 2 + 0.1 \cdot 3 + 0.1 \cdot 3 = 2.2$. Với mã B, độ dài này là $0.4 \cdot 1 + 0.2 \cdot 2 + 0.2 \cdot 3 + 0.1 \cdot 4 + 0.1 \cdot 4$, và kết quả lại là 2.2. Theo luật số lớn, một văn bản gồm 1000 chữ cái cần khoảng 2200 bit với mỗi mã trong hai mã này. Với độ dài cố định, văn bản cần 3000 bit.

Mã C trông tốt nhất, với 1.4 bit cho mỗi chữ cái. Nhưng không thể đọc lại mã này. Các bit 00 có thể có nghĩa là $aa$ hoặc $c$, và không có gì trong văn bản cho bạn biết đó là trường hợp nào. Một từ mã còn phải cho biết nó kết thúc ở đâu, và việc này tốn các chữ số.

Mã A và mã B không gặp vấn đề như vậy. Hãy đọc 0110110 với mã B, bắt đầu từ bên trái. Bit đầu tiên 0 là từ mã của $a$, và không từ mã nào khác bắt đầu bằng 0. Vậy chữ cái đầu tiên là $a$. Sau đó, 1 và 11 không phải là từ mã, còn 110 là $c$. Phần còn lại cũng là $c$. Trong cây của @fig:srcd-trees, ta đi xuống từ gốc, viết ra một chữ cái tại mỗi lá, rồi nhảy về gốc.

## Entropy cho biết điều gì

Entropy của năm chữ cái là
$$ H = 0.4 \log \tfrac1{0.4} + 2 \cdot 0.2 \log \tfrac1{0.2} + 2 \cdot 0.1 \log \tfrac1{0.1} = 2.122 . $$
Trong Chương 1, entropy là một cận dưới cho số câu hỏi có/không trung bình (@ex:entr-no-fewer). Một bit của một từ mã là câu trả lời cho một câu hỏi, nên ta chờ đợi cận 2.122 cho mỗi mã đọc lại được. Mã C, với trung bình 1.4, cho thấy cận này cần điều kiện đó.

Giữa 2.122 và 2.2 có một khoảng cách, và khoảng cách này dẫn tới ba câu hỏi.

1. Có mã nào đọc lại được theo một cách khác với mã A và mã B, và ngắn hơn không? @sec:srcd-codes và @sec:srcd-kraft chỉ ra rằng không cách nào khác cho các độ dài mới.
2. Có mã nào cùng loại mà trung bình nhỏ hơn 2.2 không? @sec:srcd-huffman chỉ ra rằng không có mã nào như vậy. Mã A và mã B đều tối ưu.
3. Nếu không mã hóa từng chữ cái một, ta có thể đến gần 2.122 hơn không? Có. Với các mã cho cặp, cho bộ ba và cho khối dài, ta đến gần entropy tùy ý (@cor:srcd-blocks), và @sec:srcd-arithmetic làm được điều này mà không cần danh sách mọi khối.

Chương 4 đã trả lời một câu hỏi cùng loại với một quy tắc khác. Trong chương ấy, $n$ chữ cái nhận một số bit cố định, và một phần nhỏ của các văn bản bị mất. Khoảng $nH$ bit là đủ. Ở đây không văn bản nào bị mất. Cái giá phải trả là độ dài của văn bản được lưu là ngẫu nhiên.

::: check chk:srcd-opening
1. Viết văn bản $abacad$ với mã A và mã B. Bạn cần bao nhiêu bit?
2. Đọc 11101001111 với mã B.
3. Một người bạn thêm một dấu phẩy vào sau mỗi từ của mã C, để có thể đọc lại văn bản. Bây giờ người ấy dùng bao nhiêu ký hiệu khác nhau, và một chữ cái cần trung bình bao nhiêu ký hiệu?
:::
