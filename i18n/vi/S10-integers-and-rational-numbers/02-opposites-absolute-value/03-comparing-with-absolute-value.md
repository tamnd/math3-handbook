---
title: "So sánh bằng giá trị tuyệt đối"
source: content/S10-integers-and-rational-numbers/02-opposites-absolute-value/03-comparing-with-absolute-value.md
source_hash: "b45361c8"
translator: agent
reviewed_by: ""
---

Hai thợ lặn bơi dưới cùng một chiếc thuyền. Mai ở độ cao $-12$ m và Leo ở độ cao $-20$ m, như trong @fig:opp-depths. Ai ở sâu hơn? Leo cách mặt nước 20 m còn Mai cách mặt nước 12 m, nên Leo ở sâu hơn. Xét theo độ cao, $-20 < -12$, nên độ cao của Leo là số nhỏ hơn. Khoảng cách tới 0 lớn hơn đi cùng với số nhỏ hơn. Làm thế nào ta biến điều này thành một quy tắc đúng cho mọi số?

::: figure fig:opp-depths {fig=s10-opp-depths width=0.6}
Hai thợ lặn ở dưới một chiếc thuyền. Mai ở độ cao $-12$ m và Leo ở độ cao $-20$ m. Leo ở sâu hơn: độ cao của Leo có [[absolute-value-as-distance|giá trị tuyệt đối]] lớn hơn, và nó là số nhỏ hơn.
:::

## So sánh hai số

Chương 1 đã cho ta quy tắc: trong hai [[negative-number|số âm]], số nào xa 0 hơn thì nhỏ hơn. Với giá trị tuyệt đối, ta có thể viết quy tắc này gọn hơn. @fig:opp-compare cho thấy quy tắc này với $-8$ và $-3$.

::: figure fig:opp-compare {fig=s10-opp-compare width=1}
Các số $-8$ và $-3$. Dấu ngoặc nhọn từ $-3$ tới 0 có độ dài $\lvert -3 \rvert = 3$, và dấu ngoặc nhọn từ $-8$ tới 0 có độ dài $\lvert -8 \rvert = 8$. Giá trị tuyệt đối lớn hơn đi cùng với điểm nằm xa hơn về bên trái, nên $-8 < -3$.
:::

::: proposition prop:opp-compare (So sánh bằng giá trị tuyệt đối)
1. Trong hai số dương, số nào có giá trị tuyệt đối lớn hơn thì lớn hơn.
2. Trong hai số âm, số nào có giá trị tuyệt đối lớn hơn thì nhỏ hơn.
:::

::: proof
1. Một số dương bằng giá trị tuyệt đối của chính nó, nên với các số dương, giá trị tuyệt đối lớn hơn nghĩa là số lớn hơn.
2. Hai số âm nằm bên trái 0. Giá trị tuyệt đối của mỗi số là khoảng cách của nó tới 0. Số nào có giá trị tuyệt đối lớn hơn thì nằm xa 0 hơn ở phía bên trái, nên nó nằm xa hơn về bên trái. Trên trục số, xa hơn về bên trái nghĩa là nhỏ hơn.
:::

Khi hai số khác dấu, bạn hoàn toàn không cần giá trị tuyệt đối: số âm là số nhỏ hơn. Khi một trong hai số là 0, số âm nhỏ hơn 0 và số dương lớn hơn 0.

::: example ex:opp-compare (So sánh bằng giá trị tuyệt đối)
So sánh $-4.7$ và $-4.07$.

Bước 1. Nhìn dấu. Cả hai số đều là số âm, nên dùng quy tắc 2.

Bước 2. Tìm các giá trị tuyệt đối. $\lvert -4.7 \rvert = 4.7$ và $\lvert -4.07 \rvert = 4.07$.

Bước 3. So sánh các giá trị tuyệt đối. $4.7 = 4.70$ và $4.70 > 4.07$.

Bước 4. Đảo ngược thứ tự cho các số âm. Số có giá trị tuyệt đối lớn hơn là số nhỏ hơn: $-4.7 < -4.07$.
:::

::: example ex:opp-compare-non (Một phản ví dụ)
Leo nói: "Giá trị tuyệt đối lớn hơn luôn cho số lớn hơn, nên $-9 > 2$." Quy tắc 1 chỉ dành cho các số dương. Một số âm luôn nhỏ hơn một số dương, nên $-9 < 2$, mặc dù $\lvert -9 \rvert = 9$ lớn hơn $\lvert 2 \rvert = 2$.
:::

## Hai đáp số, hoặc không có đáp số nào

Những số nào có giá trị tuyệt đối bằng 3? Đó là những số cách 0 là 3 đơn vị. Có hai số như vậy, mỗi phía một số, như @fig:opp-two-answers cho thấy: $3$ và $-3$.

::: figure fig:opp-two-answers {fig=s10-opp-two-answers width=1}
Các số có giá trị tuyệt đối bằng 3: hai điểm $3$ và $-3$, mỗi điểm cách 0 là 3 đơn vị.
:::

Vì vậy một câu hỏi như "$\lvert x \rvert = 3$, $x$ bằng bao nhiêu?" có hai đáp số, $x = 3$ và $x = -3$. Câu hỏi $\lvert x \rvert = 0$ có một đáp số, $x = 0$. Câu hỏi $\lvert x \rvert = -2$ không có đáp số nào, vì không có khoảng cách nào là số âm.

## Trong một khoảng cách tới 0

Nhiều khi ta muốn tìm tất cả các số gần 0, chứ không chỉ những số ở một khoảng cách chính xác. @fig:opp-within cho thấy các số có giá trị tuyệt đối bằng 3 hoặc nhỏ hơn 3. Chúng lấp đầy trục số từ $-3$ đến $3$, kể cả hai đầu mút. Ta viết $\lvert x \rvert \le 3$ cho điều kiện này.

::: figure fig:opp-within {fig=s10-opp-within width=1}
Các số $x$ với $\lvert x \rvert \le 3$: tất cả các điểm từ $-3$ đến $3$, kể cả hai đầu mút. Đó là những số cách 0 nhiều nhất là 3 đơn vị.
:::

Giá trị tuyệt đối mô tả sai số rất tốt. Trong một trò chơi, một cái lọ chứa 50 hạt đậu, và bốn người bạn đoán xem có bao nhiêu hạt. Mai nói 46, Leo nói 53, Kim nói 49 và Ben nói 52. Sai số của một lần đoán là số đoán trừ 50: Mai $-4$, Leo $+3$, Kim $-1$ và Ben $+2$. @fig:opp-guesses cho thấy các sai số trên một trục số. Dấu cho bạn biết lần đoán đó quá thấp hay quá cao. Giá trị tuyệt đối cho bạn biết lần đoán đó lệch bao xa. Lần đoán tốt nhất có sai số với giá trị tuyệt đối nhỏ nhất. Đó là lần đoán của Kim, với $\lvert -1 \rvert = 1$.

::: figure fig:opp-guesses {fig=s10-opp-guesses width=1}
Sai số của bốn lần đoán số hạt đậu trong một cái lọ có 50 hạt: Mai $-4$, Kim $-1$, Ben $2$ và Leo $3$. Sai số của Kim gần 0 nhất, nên lần đoán của Kim là tốt nhất.
:::

::: pitfall pit:opp-one-answer (Nhìn cả hai phía)
Khi bạn tìm các số có một giá trị tuyệt đối cho trước, rất dễ chỉ tìm thấy số dương. Câu hỏi “những số nào cách 0 là 3 đơn vị?” có một đáp số ở mỗi phía của 0. Bạn hãy vẽ trục số, và nhìn cả bên trái lẫn bên phải.
:::

::: check chk:opp-comparing-with-absolute-value
1. Viết $<$ hoặc $>$: $-15$ và $-51$; $-0.6$ và $-0.06$; $-\tfrac{2}{3}$ và $-\tfrac{3}{4}$.
2. Tìm tất cả các số $x$ với $\lvert x \rvert = 8$. Tìm tất cả các số $x$ với $\lvert x \rvert = -8$.
3. Những số nguyên $x$ nào có $\lvert x \rvert \le 2$?
4. Một túi bột mì phải chứa 1000 g. Những túi có sai số lớn hơn 15 g bị loại. Một túi chứa 982 g. Túi đó có bị loại không?
:::
