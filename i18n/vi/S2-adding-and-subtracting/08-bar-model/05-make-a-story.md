---
title: Đặt một câu chuyện cho một sơ đồ
source: content/S2-adding-and-subtracting/08-bar-model/05-make-a-story.md
source_hash: "f5501530"
translator: agent
reviewed_by: ""
---

Bạn biết đọc một sơ đồ đoạn thẳng, và bạn cũng có thể đi theo chiều ngược lại: bắt đầu từ một đoạn thẳng, và đặt một câu chuyện cho nó. Hãy nhìn đoạn thẳng trong @fig:bar-game (a). Tổng thể là 90, một phần là 35, và một phần còn thiếu. Đây là một câu chuyện cho nó. “Một lớp có 90 quả bóng bay. 35 quả màu đỏ, còn lại là màu xanh. Có bao nhiêu quả màu xanh?” Kết quả là $90 - 35 = 55$.

Cùng một đoạn thẳng hợp với nhiều câu chuyện. “Lan muốn đọc một quyển sách có 90 trang. Bạn ấy đã đọc 35 trang. Còn lại bao nhiêu trang?” Kết quả lại là 55. Một đoạn thẳng cho thấy các số của một câu chuyện khớp với nhau như thế nào. Các thứ trong câu chuyện có thể là bóng bay, trang sách hay người.

Một đoạn thẳng cũng cho bốn phép tính. Đoạn thẳng có các phần 35 và 55 và tổng thể 90 cho thấy nhóm phép tính (@prop:fact-family) của ba số đó: $35 + 55 = 90$, $55 + 35 = 90$, $90 - 35 = 55$ và $90 - 55 = 35$. Vậy một câu chuyện mà bạn cộng và một câu chuyện mà bạn trừ có thể có cùng một đoạn thẳng.

::: proposition prop:bar-four-facts (Một đoạn thẳng, bốn phép tính)
Một đoạn thẳng có hai phần $a$ và $b$ và tổng thể $c$ cho thấy bốn phép tính: $a + b = c$, $b + a = c$, $c - a = b$ và $c - b = a$. Một phần còn thiếu hoặc một tổng thể còn thiếu có thể tìm được từ một trong các phép tính này.
:::

::: proof (Vì sao lại như vậy)
Hai phần gộp lại làm thành tổng thể, theo thứ tự nào cũng được, nên $a + b = c$ và $b + a = c$. Nếu bạn lấy tổng thể bớt đi một phần, thì còn lại phần kia, nên $c - a = b$ và $c - b = a$.
:::

::: example ex:bar-two-stories (Cùng một đoạn thẳng, khác lời)
Đây là hai câu chuyện cho đoạn thẳng của @fig:bar-game (c), với tổng thể 60 và các phần ? và 25. “Có một số bạn nhỏ ở bể bơi. Có thêm 25 bạn nữa đến. Bây giờ có 60 bạn. Lúc đầu có bao nhiêu bạn?” Và: “Kim có 60 đồng xu. Bạn ấy cho Ben 25 đồng. Kim giữ lại bao nhiêu đồng xu?” Trong cả hai câu chuyện, kết quả là $60 - 25 = 35$, dù câu chuyện thứ nhất nói “đến” và câu chuyện thứ hai nói “cho”.
:::

::: pitfall pit:bar-story-must-fit (Câu chuyện phải hợp với đoạn thẳng)
Ben đặt một câu chuyện cho đoạn thẳng của @fig:bar-game (a): “Lan có 90 cái bút mực và 35 cái bút chì. Bạn ấy có bao nhiêu cái bút?” Nhưng trong câu chuyện của bạn ấy, 90 là một phần, không phải tổng thể. Câu chuyện của bạn ấy có đoạn thẳng với các phần 90 và 35. Trước khi kể câu chuyện của bạn, hãy kiểm tra xem tổng thể của đoạn thẳng có phải là tổng thể của câu chuyện không.
:::

## Trò chơi: Người kể chuyện

Đây là trò chơi cho hai người chơi trở lên. Làm một số tấm thẻ, mỗi thẻ có một sơ đồ đoạn thẳng, như trong @fig:bar-game. Úp các thẻ xuống. Một người chơi lật một thẻ và kể một câu chuyện hợp với đoạn thẳng đó. Những người chơi khác kiểm tra xem câu chuyện có hợp không. Nếu hợp, người chơi đó tìm số còn thiếu và được một điểm. Nếu kết quả đúng, người chơi đó được thêm một điểm. Sau đó người chơi tiếp theo lật một thẻ.

::: figure fig:bar-game {fig=s2-bar-game width=1}
Ba tấm thẻ của trò chơi Người kể chuyện. (a) Một tổng thể và một phần. (b) Hai đoạn để so sánh. (c) Một phần và một tổng thể.
:::

Với thẻ (b) của @fig:bar-game, Lan nói: “Ben có 70 hình dán và Kim có 45 hình. Ben có nhiều hơn Kim bao nhiêu hình dán?” Câu chuyện của bạn ấy hợp, và kết quả là $70 - 45 = 25$. Bạn ấy được hai điểm.

::: check chk:bar-story
1. Đặt một câu chuyện cho một đoạn thẳng có các phần 120 và 80. Tổng thể là bao nhiêu?
2. Viết bốn phép tính của đoạn thẳng có các phần 47 và 53 và tổng thể 100.
3. Câu chuyện này có hợp với một đoạn thẳng có tổng thể 75 và một phần 30 không? “Ben có 75 viên bi. Bạn ấy thắng thêm 30 viên nữa. Bây giờ bạn ấy có bao nhiêu viên?”
:::
