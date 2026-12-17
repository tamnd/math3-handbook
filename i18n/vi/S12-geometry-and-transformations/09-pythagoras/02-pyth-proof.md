---
title: Chứng minh
source: content/S12-geometry-and-transformations/09-pythagoras/02-pyth-proof.md
source_hash: "cec0c940"
translator: agent
reviewed_by: ""
---

Đây là quy tắc mà bảng của @sec:pyth-squares gợi ý. Chứng minh của nó chỉ dùng diện tích, và bạn có thể làm nó với một cái kéo.

::: theorem thm:pyth-theorem (Định lý Pythagore)
Trong một tam giác vuông có các cạnh góc vuông $a$ và $b$ và cạnh huyền $c$,
$$
a^2 + b^2 = c^2 .
$$
Hình vuông trên cạnh huyền có cùng diện tích với hai hình vuông trên các cạnh góc vuông gộp lại.
:::

Phát biểu của @thm:pyth-theorem là **định lý Pythagore**. Nó còn được gọi là định lý của Pythagore.

## Cắt và di chuyển

Cắt bốn bản sao của tam giác vuông từ giấy. Sau đó vẽ hai hình vuông có cạnh $a + b$. Đặt bốn tam giác vào mỗi hình vuông theo hai cách của @fig:pyth-proof.

::: figure fig:pyth-proof {fig=s12-pyth-proof width=0.95}
Hai hình vuông cạnh $a + b$ với cùng bốn tam giác vuông. (a) Các tam giác nằm ở bốn góc và để lại một hình có cạnh $c$ ở giữa. (b) Các tam giác tạo thành hai hình chữ nhật $a$ nhân $b$ và để lại một hình vuông cạnh $a$ và một hình vuông cạnh $b$.
:::

Trong (a), mỗi cạnh của hình vuông lớn được chia thành một phần $a$ và một phần $b$, theo cùng một thứ tự khi bạn đi vòng quanh. Bốn tam giác vừa khít vào các góc, và các cạnh huyền của chúng tạo thành một hình ở giữa có bốn cạnh dài $c$. Trong (b), các tam giác tạo thành hai hình chữ nhật ở hai góc. Phần còn lại là một hình vuông cạnh $a$ và một hình vuông cạnh $b$.

::: proof
Hai hình vuông lớn có cùng diện tích, $(a + b)^2$. Mỗi hình chứa bốn tam giác, với cùng diện tích. Bỏ bốn tam giác ra khỏi cả hai. Trong (a), còn lại hình ở giữa. Trong (b), còn lại hai hình vuông có diện tích $a^2$ và $b^2$. Các diện tích bằng nhau trừ đi các diện tích bằng nhau thì bằng nhau. Vậy hình ở giữa của (a) có diện tích $a^2 + b^2$.

Hình ở giữa có bốn cạnh dài $c$. Dưới đây, ta chỉ ra rằng các góc của nó là góc vuông. Khi đó nó là một hình vuông cạnh $c$, và diện tích của nó là $c^2$. Vậy $a^2 + b^2 = c^2$.
:::

## Hình ở giữa là một hình vuông

Một hình có bốn cạnh bằng nhau không phải lúc nào cũng là hình vuông. Một hình thoi có bốn cạnh bằng nhau và không có góc vuông. Vậy chứng minh phải chỉ ra rằng mỗi góc của hình ở giữa là góc vuông. Một hình vẽ trông giống hình vuông là chưa đủ.

Gọi các góc nhọn của tam giác vuông là $\alpha$ và $\beta$, với $\alpha$ đối diện cạnh góc vuông $a$ và $\beta$ đối diện cạnh góc vuông $b$. Theo tổng các góc của một tam giác (@thm:asum-triangle-sum), $\alpha + \beta + 90^\circ = 180^\circ$. Vậy
$$
\alpha + \beta = 90^\circ .
$$
@fig:pyth-corner vẽ đỉnh $P$ của hình ở giữa trên cạnh dưới của hình vuông lớn.

::: figure fig:pyth-corner {fig=s12-pyth-corner width=0.45}
Tại điểm $P$ của cạnh dưới, tam giác bên trái có góc $\beta$ và tam giác bên phải có góc $\alpha$. Góc của hình ở giữa nằm giữa chúng.
:::

Tam giác bên trái gặp $P$ bằng góc đối diện cạnh góc vuông $b$, tức là bằng $\beta$. Tam giác bên phải gặp $P$ bằng góc đối diện cạnh góc vuông $a$, tức là bằng $\alpha$. Ba góc tại $P$ lấp đầy góc bẹt của cạnh dưới. Vậy góc của hình ở giữa là
$$
180^\circ - (\alpha + \beta) = 180^\circ - 90^\circ = 90^\circ .
$$
Ba góc kia cũng vậy, với cạnh tiếp theo của hình vuông lớn. Vậy cả bốn góc đều là góc vuông, và hình ở giữa là một hình vuông. Chứng minh hoàn tất.

::: note {for=teachers}
Một phép quay một phần tư vòng quanh tâm của hình vuông lớn đưa mỗi tam giác của @fig:pyth-proof (a) đến tam giác tiếp theo (Chương 4, @def:mov-turn). Điều này giải thích vì sao các mảnh vừa khít. Chứng minh ở trên không cần nó: nó chỉ dùng độ dài các cạnh và tổng các góc.
:::

## Chứng minh bằng đại số

Cùng chứng minh đó có thể viết chỉ bằng các số. Trong (a), hình vuông lớn gồm hình vuông ở giữa và bốn tam giác:
$$
(a + b)^2 = c^2 + 4 \cdot \tfrac{1}{2}ab = c^2 + 2ab .
$$
Trong (b), hình vuông lớn gồm hai hình vuông và hai hình chữ nhật:
$$
(a + b)^2 = a^2 + b^2 + 2ab .
$$
Các vế trái bằng nhau, nên $c^2 + 2ab = a^2 + b^2 + 2ab$. Bớt $2ab$ ở cả hai vế, ta được $c^2 = a^2 + b^2$.

Dòng thứ hai là một quy tắc cho bình phương của một tổng, đọc ra từ một hình vẽ. S15 chứng minh nó với mọi số bằng đại số. Ở đây ta chỉ cần nó cho các độ dài, và hình (b) là chứng minh của nó.

## Công viên

Bây giờ ta có thể trả lời câu hỏi ở đầu chương. Lối đi dọc theo hai cạnh và đường đi tắt tạo thành một tam giác vuông có các cạnh góc vuông 40 m và 30 m. Gọi $d$ là độ dài đường đi tắt, tính bằng mét. Theo @thm:pyth-theorem,
$$
d^2 = 40^2 + 30^2 = 1600 + 900 = 2500 .
$$
Độ dài $d$ bằng 0 hoặc dương, nên $d = \sqrt{2500} = 50$. Đường đi tắt dài 50 m, và nó ngắn hơn lối đi 20 m.

::: check chk:pyth-proof
1. Trong @fig:pyth-proof, lấy $a = 2$ và $b = 5$. Tính diện tích của hình vuông lớn, diện tích của bốn tam giác, và diện tích của hình vuông ở giữa.
2. Vì sao chỉ nói hình ở giữa có bốn cạnh dài $c$ là chưa đủ?
3. Một hình chữ nhật có các cạnh 12 cm và 5 cm. Đường chéo của nó dài bao nhiêu?
:::
