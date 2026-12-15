---
title: Tự vẽ biểu đồ của bạn
source: content/S2-adding-and-subtracting/12-picture-graphs/05-make-a-graph.md
source_hash: "69cad138"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể tự vẽ một biểu đồ tranh. Bạn cần một câu hỏi, một số câu trả lời, và một tờ giấy kẻ ô vuông, để mỗi hình có một ô cùng kích thước.

::: proposition prop:pic-make (Năm bước để vẽ một biểu đồ tranh)
1. Đặt một câu hỏi, và chọn những câu trả lời có thể có.
2. Thu thập các câu trả lời vào một bảng kiểm đếm, và kiểm tra xem các hàng có cộng lại bằng tất cả các câu trả lời không.
3. Vẽ mỗi câu trả lời một hàng, với tên của nó ở đầu hàng.
4. Vẽ các hình cùng kích thước, mỗi hình trong một ô, theo cột.
5. Viết một tiêu đề ở trên, và một dòng chữ cho biết một hình ứng với bao nhiêu.
:::

::: proof (Vì sao lại như vậy)
Bước 2 bảo đảm rằng không có câu trả lời nào bị mất và không có câu nào bị đếm hai lần, theo @prop:pic-tally-total. Bước 4 làm cho các hàng công bằng, nên hàng dài nhất có nhiều nhất, theo @prop:pic-longest-row. Bước 5 cho người đọc biết biểu đồ biểu diễn điều gì và đếm mỗi hình như thế nào.
:::

::: example ex:pic-pets (Thú cưng của lớp)
Lan hỏi các bạn của mình “Bạn nuôi con vật gì?” Các câu trả lời là: mèo, chó, chó, cá, mèo, chó, mèo, chó. Bảng kiểm đếm của bạn ấy có mèo 3, chó 4, cá 1, và $3 + 4 + 1 = 8$ câu trả lời. Bạn ấy vẽ một hàng 3 con mèo, một hàng 4 con chó và một hàng 1 con cá, mỗi hình trong một ô. Ở trên, bạn ấy viết tiêu đề “Thú cưng của chúng mình”, và ở dưới: một hình là 1 con vật.
:::

::: pitfall pit:pic-no-title (Biểu đồ không có chữ)
Tom vẽ các hàng hình tròn mà không có tiêu đề và không có tên. Bạn của Tom nhìn vào và hỏi: “Các hình tròn đếm cái gì vậy?” Một biểu đồ không có chữ thì không cho biết điều gì cả. Mỗi hàng cần một cái tên, và biểu đồ cần một tiêu đề.
:::

## Trò chơi: Gieo và đếm

Đây là trò chơi cho hai đến bốn người chơi. Bạn cần một con xúc xắc, giấy và một cái bút chì. Trước khi bắt đầu, mỗi người chơi đoán xem mặt nào của con xúc xắc sẽ xuất hiện nhiều nhất. Sau đó gieo con xúc xắc 20 lần. Sau mỗi lần gieo, ghi một vạch đếm vào hàng của mặt đó. @fig:pic-game cho thấy một ván chơi. Đếm các vạch của mỗi hàng, và kiểm tra xem các hàng có cộng lại bằng 20 không. Sau đó vẽ một biểu đồ tranh từ bảng kiểm đếm của bạn. Người chơi đã đoán đúng mặt có hàng dài nhất thắng. Chơi lại: cùng một mặt có thắng nữa không?

::: figure fig:pic-game {fig=s2-graph-game width=0.35}
Một ván Gieo và đếm: 20 lần gieo một con xúc xắc, mỗi lần gieo một vạch đếm.
:::

Trong ván này, mặt 4 xuất hiện 5 lần, nên nó có hàng dài nhất. Các hàng cộng lại bằng $3 + 4 + 2 + 5 + 3 + 3 = 20$, mỗi lần gieo một vạch.

::: check chk:pic-make
1. Năm bước nào tạo nên một biểu đồ tranh?
2. Trong @fig:pic-game, mặt nào xuất hiện ít lần nhất?
3. Vì sao tất cả các hình trong một biểu đồ phải có cùng kích thước?
:::
