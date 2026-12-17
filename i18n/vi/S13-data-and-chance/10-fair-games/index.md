---
title: "Trò chơi công bằng và trò chơi không công bằng"
source: content/S13-data-and-chance/10-fair-games/index.md
source_hash: "9508dc0d"
translator: agent
reviewed_by: ""
---

Mai và Leo gieo hai con xúc xắc và nhân hai số với nhau. Mai được một điểm khi tích là số chẵn, và Leo được một điểm khi tích là số lẻ. Mai nói: “Có hai loại tích, chẵn và lẻ, nên trò chơi là công bằng.” Sau 20 ván, Mai có 16 điểm và Leo có 4 điểm. @fig:fair-opening cho thấy vì sao.

::: figure fig:fair-opening {fig=s13-fair-opening width=0.95}
(a) Các tích của hai con xúc xắc. 27 ô có tích chẵn được tô màu, và chỉ 9 ô có hai số lẻ để trắng. (b) Điểm của Mai và Leo sau 20 ván.
:::

Tích là số chẵn ở 27 trong 36 cặp đồng khả năng, nên Mai thắng một ván với xác suất $\tfrac{27}{36} = \tfrac{3}{4}$. Trong 20 ván, bạn ấy có thể chờ đợi khoảng $\tfrac{3}{4} \times 20 = 15$ điểm. Trong chương này, ta quyết định khi nào một trò chơi là công bằng, và ta tìm tiền thắng trung bình mỗi ván của nhiều ván. Ta dùng nó để làm cho các trò chơi không công bằng trở nên công bằng, và ta chỉ ra rằng một đồng xu không nhớ các lần tung trước của nó.

::: note {for=teachers}
Chương này kết hợp xác suất của Chương 7 đến Chương 9 với số trung bình cộng của Chương 3. Mục thứ nhất định nghĩa trò chơi công bằng bằng các xác suất thắng bằng nhau, và quyết định tính công bằng từ các bảng kết quả. Mục thứ hai định nghĩa giá trị kỳ vọng của tiền thắng là tổng của các khoản thắng nhân với xác suất. Mục này chứng minh rằng tiền thắng trung bình của các ván thật là cùng tổng đó, với các tần số tương đối thay cho các xác suất. Mục thứ ba tìm giá công bằng của một trò chơi và các số điểm làm cho một trò chơi không công bằng trở nên công bằng; đây là kỹ năng cột mốc của chương. Mục cuối cùng chứng minh bằng quy tắc nhân rằng đồng xu không có trí nhớ, và nghiên cứu các chuỗi kết quả liên tiếp trong các danh sách lần tung thật và bịa ra. Các lỗi thường gặp là đếm các loại kết quả như thể chúng đồng khả năng, và lấy trung bình cộng đơn giản của các khoản thắng có thể có. Học sinh cũng chờ đợi giá trị kỳ vọng trong một ván, và nghĩ rằng sau một chuỗi mặt ngửa thì đã đến lượt mặt sấp.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- quyết định một trò chơi có công bằng hay không từ một bảng hoặc một sơ đồ cây các kết quả của nó;
- tìm giá trị kỳ vọng của tiền thắng của một trò chơi, và giải thích nó là tiền thắng trung bình mỗi ván của nhiều ván;
- tìm giá công bằng của một trò chơi, và đưa ra các số điểm làm cho một trò chơi không công bằng trở nên công bằng;
- giải thích vì sao đồng xu không có trí nhớ, và vì sao các chuỗi kết quả liên tiếp thường gặp trong các lần tung thật.

## Trước khi bắt đầu

Từ Chương 3, bạn cần số trung bình cộng của một danh sách số. Từ Chương 7, bạn cần [[probability-of-event|xác suất]] và [[complementary-event|biến cố đối]]. Từ Chương 8, bạn cần [[relative-frequency|tần số tương đối]] và cách nó ổn định dần sau nhiều lần thử. Từ Chương 9, bạn cần [[table-of-outcomes|bảng kết quả]], [[tree-diagram|sơ đồ cây]] và quy tắc nhân.
