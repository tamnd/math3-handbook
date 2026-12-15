---
title: Biểu đồ tranh
source: content/S2-adding-and-subtracting/12-picture-graphs/02-picture-graph.md
source_hash: "b417022c"
translator: agent
reviewed_by: ""
---

Cô giáo vẽ thêm một hình nữa từ bảng kiểm đếm. Cô vẽ mỗi loại quả một hàng. Trong mỗi hàng, cô vẽ mỗi bạn một quả, tất cả cùng kích thước, theo các cột thẳng hàng trên dưới. Đây là một **biểu đồ tranh**. Nó có một tiêu đề ở trên, để mọi người biết nó biểu diễn điều gì. @fig:pic-picture là biểu đồ tranh của lớp Kim.

::: figure fig:pic-picture {fig=s2-graph-picture width=0.85}
Biểu đồ tranh “Quả chúng mình thích nhất”. Mỗi hình ứng với một bạn.
:::

Bây giờ bạn không cần đếm cũng thấy được loại quả nào thắng. Hàng táo dài nhất, nên táo là câu trả lời của nhiều bạn nhất. Hàng cam ngắn nhất.

::: proposition prop:pic-longest-row (Hàng dài nhất có nhiều nhất)
Trong một biểu đồ tranh, tất cả các hình có cùng kích thước và nằm trong cùng các cột. Khi đó hàng dài nhất có nhiều nhất, và hàng ngắn nhất có ít nhất.
:::

::: proof (Vì sao lại như vậy)
Các hình trong cùng một cột ghép thành từng cặp một, như ở @sec:match-one-to-one. Lấy hai hàng. Mỗi hình của hàng ngắn hơn có một hình ghép cặp ở hàng dài hơn, ngay phía trên hoặc phía dưới nó. Hàng dài hơn còn thừa những hình không có hình ghép cặp. Vậy nó có nhiều hơn.
:::

::: example ex:pic-how-many-more (Táo nhiều hơn cam bao nhiêu?)
Hãy nhìn hàng táo và hàng cam trong @fig:pic-picture. 3 quả táo đầu tiên có một quả cam ở dưới. 4 quả táo tiếp theo không có quả ghép cặp. Vậy số bạn muốn ăn táo nhiều hơn số bạn muốn ăn cam là 4. Bạn cũng có thể tìm bằng cách đếm thêm: từ 3 đến 7 là 4, nên $7 - 3 = 4$.
:::

::: pitfall pit:pic-uneven (Hàng dài không phải lúc nào cũng nhiều hơn)
Tom vẽ một biểu đồ táo và chuối trong @fig:pic-uneven. Bạn ấy vẽ các quả táo cách xa nhau và các quả chuối sát nhau. Hàng táo trông dài hơn, nhưng nó có 5 quả táo, còn hàng chuối có 6 quả. Các hình phải có cùng kích thước và nằm trong cùng các cột. Chỉ khi đó hàng dài nhất mới có nhiều nhất.
:::

::: figure fig:pic-uneven {fig=s2-graph-uneven width=0.85}
Biểu đồ của Tom: 5 quả táo trải rộng và 6 quả chuối xếp sát nhau. Hàng nào có nhiều hơn?
:::

::: check chk:pic-picture
1. Trong @fig:pic-picture, có bao nhiêu bạn muốn ăn nho?
2. Loại quả nào được ít bạn muốn nhất?
3. Số bạn muốn ăn nho nhiều hơn số bạn muốn ăn chuối bao nhiêu?
:::
