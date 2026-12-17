---
title: Khoảng cách trong mặt phẳng tọa độ
source: content/S12-geometry-and-transformations/10-distance-in-the-plane/index.md
source_hash: "9ffeb9b7"
translator: agent
reviewed_by: ""
---

Một con tàu gửi vị trí của nó về cảng bằng sóng vô tuyến. Trên bản đồ của @fig:dist-opening, mỗi ô vuông của lưới là 1 km nhân 1 km. Cảng ở điểm $H(-3, 1)$, và con tàu ở điểm $S(9, 6)$. Một chiếc ca nô rời cảng và đi thẳng đến con tàu. Nó phải đi bao xa?

::: figure fig:dist-opening {fig=s12-dist-opening width=0.6}
Một bản đồ có lưới ô vuông 1 km. Cảng ở $H(-3, 1)$ và con tàu ở $S(9, 6)$. Đoạn thẳng nét đứt là đường đi thẳng của ca nô.
:::

Đoạn thẳng $HS$ không nằm trên một đường lưới, nên bạn không thể đếm ô dọc theo nó. Ở S10, bạn chỉ tìm khoảng cách dọc theo một đường nằm ngang hoặc một đường thẳng đứng. Trong chương này, bạn dùng định lý Pythagore của Chương 9 để tìm khoảng cách giữa hai điểm bất kỳ từ tọa độ của chúng. Với cùng ý tưởng đó, bạn tìm trung điểm của một đoạn thẳng, viết phương trình của một đường tròn, và tìm que dài nhất vừa trong một cái hộp.

::: note {for=teachers}
Chương này nối mặt phẳng tọa độ của S10 với định lý Pythagore. Công thức khoảng cách đến từ một tam giác vuông có các cạnh góc vuông nằm trên các đường lưới. Công thức trung điểm được chứng minh, không chỉ được phát biểu: hai nửa bằng nhau theo công thức khoảng cách, và điểm nằm trên đoạn thẳng theo bất đẳng thức tam giác. Đường tròn là đường cong đầu tiên có phương trình trong chương trình; S15 và S23 dùng nó. Học sinh thường làm mất một dấu khi bình phương một hiệu âm, và đọc $(y + 1)^2$ thành tâm tại $y = 1$. Mỗi lỗi có một khung cảnh báo. Kodaira [@kodaira1996] đưa ra cùng các công thức ở lớp 10 của Nhật Bản.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tìm khoảng cách giữa hai điểm từ tọa độ của chúng, và viết đáp số chính xác bằng một căn;
- tìm trung điểm của một đoạn thẳng, và tìm một đầu mút của đoạn thẳng từ đầu mút kia và trung điểm;
- viết phương trình của một đường tròn từ tâm và bán kính của nó, và đọc tâm và bán kính từ phương trình;
- quyết định một điểm nằm trong, nằm trên hay nằm ngoài một đường tròn;
- dùng độ dài để chỉ ra rằng một tam giác có một góc vuông, rằng nó là tam giác cân, hoặc rằng bốn điểm tạo thành một hình bình hành;
- tìm đường chéo của một cái hộp, và khoảng cách từ gốc tọa độ đến một điểm có ba tọa độ.

## Những gì bạn cần

Từ S10, bạn cần [[coordinate-plane|mặt phẳng tọa độ]] với bốn [[quadrant|góc phần tư]] của nó, và khoảng cách giữa hai điểm trên cùng một đường lưới (@prop:quad-distance). Từ Chương 7, bạn cần [[square-root|căn bậc hai]], và @thm:sqr-one-root: hai số dương có cùng bình phương thì bằng nhau. Từ Chương 9, bạn cần định lý Pythagore (@thm:pyth-theorem) và định lý đảo của nó (@thm:pyth-converse). Từ Chương 3, bạn cần [[midpoint|trung điểm]] của một đoạn thẳng và bất đẳng thức tam giác (@thm:ruc-triangle-inequality). Từ S8, bạn cần [[mean|số trung bình cộng]] của hai số.
