---
title: Định lý đảo
source: content/S12-geometry-and-transformations/09-pythagoras/04-pyth-converse.md
source_hash: "1edd8b78"
translator: agent
reviewed_by: ""
---

Định lý Pythagore nói: nếu một tam giác có một góc vuông tại $C$ thì $a^2 + b^2 = c^2$. Bây giờ đảo câu lại: nếu $a^2 + b^2 = c^2$ thì tam giác có một góc vuông tại $C$ không? Câu mới này là định lý đảo của định lý. Một câu đảo là một khẳng định mới, và nó cần chứng minh riêng. Chẳng hạn, “nếu một hình là hình vuông thì nó có bốn cạnh bằng nhau” là đúng, nhưng câu đảo của nó sai, vì một hình thoi cũng có bốn cạnh bằng nhau.

## Sợi dây có mười hai nút

Ở đầu Chương 3, hai người làm vườn dùng dây để tạo một tam giác có các cạnh 3 m, 4 m và 5 m. Những người thợ xây dùng cùng ý tưởng đó. Họ lấy một vòng dây có 12 nút cách đều nhau và kéo căng nó quanh ba cái cọc, với 3, 4 và 5 đoạn trên các cạnh, như trong @fig:pyth-rope. Góc giữa các cạnh có 3 và 4 đoạn là một góc vuông. Vì sao?

::: figure fig:pyth-rope {fig=s12-pyth-rope width=0.45}
Một vòng dây có 12 nút cách đều nhau, được kéo căng thành một tam giác có 3, 4 và 5 đoạn trên các cạnh. Góc giữa các cạnh có 3 và 4 đoạn là một góc vuông.
:::

Các cạnh có độ dài 3, 4 và 5, và $3^2 + 4^2 = 9 + 16 = 25 = 5^2$. Vậy định lý đảo, nếu nó đúng, giải thích sợi dây.

::: theorem thm:pyth-converse (Định lý Pythagore đảo)
Nếu các cạnh của một tam giác $ABC$ thỏa mãn $a^2 + b^2 = c^2$ thì góc tại $C$ là một góc vuông.
:::

::: proof
Dựng một tam giác thứ hai $A'B'C'$ có một góc vuông tại $C'$, với cạnh góc vuông $C'B' = a$ và cạnh góc vuông $C'A' = b$. Chương 3 đã chỉ ra cách vẽ một góc vuông và chép một độ dài bằng thước và compa. Gọi $d$ là cạnh huyền $A'B'$ của nó, như trong @fig:pyth-converse.

Theo @thm:pyth-theorem, $d^2 = a^2 + b^2$. Theo giả thiết, $a^2 + b^2 = c^2$. Vậy $d^2 = c^2$. Các độ dài $d$ và $c$ dương và có cùng bình phương, nên $d = c$ theo @thm:sqr-one-root.

Bây giờ hai tam giác có ba cạnh tương ứng bằng nhau: $a$, $b$ và $c = d$. Theo [[sss-test|trường hợp bằng nhau cạnh cạnh cạnh]] (@thm:cng-sss), chúng bằng nhau. Vậy các góc đối diện cạnh $c$ của chúng bằng nhau (@prop:cng-parts). Góc tại $C'$ là một góc vuông, nên góc tại $C$ cũng là một góc vuông.
:::

::: figure fig:pyth-converse {fig=s12-pyth-converse width=0.85}
(a) Một tam giác $ABC$ với $a^2 + b^2 = c^2$; góc tại $C$ chưa biết. (b) Một tam giác $A'B'C'$ có một góc vuông tại $C'$ và các cạnh góc vuông $a$ và $b$. Cạnh huyền $d$ của nó bằng $c$, nên hai tam giác bằng nhau.
:::

Chứng minh dùng định lý để chứng minh định lý đảo của nó. Điều này thường xảy ra trong hình học.

::: example ex:pyth-test (Vuông hay không?)
Những tam giác nào sau đây có một góc vuông? (a) Các cạnh 6, 8 và 10. (b) Các cạnh 5, 6 và 8.

Lời giải. Kiểm tra cạnh dài nhất, vì chỉ cạnh huyền mới có thể là cạnh dài nhất (@prop:pyth-longest). (a) $6^2 + 8^2 = 36 + 64 = 100 = 10^2$. Theo @thm:pyth-converse, tam giác có một góc vuông, đối diện cạnh 10. (b) $5^2 + 6^2 = 25 + 36 = 61$, nhưng $8^2 = 64$. Tổng không bằng bình phương của cạnh dài nhất. Nếu tam giác có một góc vuông, định lý sẽ cho $61 = 64$. Vậy nó không có góc vuông.
:::

## Nhọn hay tù

Điều gì xảy ra khi $a^2 + b^2$ không bằng $c^2$? Hai tam giác của @fig:pyth-not-right gợi ý một câu trả lời. Với góc nhọn tại $C$, tổng $a^2 + b^2$ lớn hơn $c^2$. Với góc tù, nó nhỏ hơn. Để chứng minh điều này, vẽ đường vuông góc từ $B$ đến đường thẳng $CA$, với chân $H$, như trong @fig:pyth-acute-obtuse. Nó tồn tại và duy nhất theo @prop:apl-one-perpendicular-through. Đặt $h = BH$ và $x = CH$.

::: figure fig:pyth-acute-obtuse {fig=s12-pyth-acute-obtuse width=0.95}
Đường vuông góc từ $B$ đến đường thẳng $CA$ cắt nó tại $H$. (a) Góc tại $C$ là góc nhọn, và $H$ nằm cùng phía với $A$ đối với $C$. (b) Góc tại $C$ là góc tù, và $H$ nằm ở phía bên kia của $C$.
:::

::: proposition prop:pyth-acute-obtuse (Góc tại C và các bình phương)
Trong một tam giác $ABC$:

1. nếu góc tại $C$ là góc nhọn thì $c^2 = a^2 + b^2 - 2bx$, nên $c^2 < a^2 + b^2$;
2. nếu góc tại $C$ là góc tù thì $c^2 = a^2 + b^2 + 2bx$, nên $c^2 > a^2 + b^2$.
:::

::: proof
Trước hết, $H$ nằm ở đâu? Nó không phải là $C$, vì góc tại $C$ không vuông. Vậy $BHC$ là một tam giác có một góc vuông tại $H$, và góc tại $C$ của nó là góc nhọn, vì tổng các góc là $180^\circ$ (@thm:asum-triangle-sum). Nếu $H$ nằm trên tia từ $C$ đi qua $A$ thì góc nhọn này là góc $ACB$. Nếu $H$ nằm ở phía bên kia của $C$ thì góc $ACB$ bù với góc nhọn này, nên nó là góc tù. Vậy một góc nhọn tại $C$ cho trường hợp (a), và một góc tù cho trường hợp (b). Trong cả hai trường hợp $x > 0$.

Dùng định lý trong tam giác vuông $BHC$: $a^2 = x^2 + h^2$.

(1) Khoảng cách từ $H$ đến $A$ là $b - x$ hoặc $x - b$, và bình phương của nó là $(b - x)^2$ trong cả hai trường hợp. Trong tam giác vuông $BHA$ (nếu $H = A$ thì $c = h$ và dòng sau vẫn đúng),
$$
c^2 = (b - x)^2 + h^2 = b^2 - 2bx + x^2 + h^2 = b^2 - 2bx + a^2 .
$$
Ở đây $(b - x)^2 = b^2 - 2bx + x^2$ là quy tắc cho bình phương của một hiệu, mà bạn có thể kiểm tra bằng một hình vẽ như trong @sec:pyth-proof. Vì $2bx > 0$, ta được $c^2 < a^2 + b^2$.

(2) Khoảng cách từ $H$ đến $A$ là $b + x$. Trong tam giác vuông $BHA$,
$$
c^2 = (b + x)^2 + h^2 = b^2 + 2bx + x^2 + h^2 = b^2 + 2bx + a^2 ,
$$
nên $c^2 > a^2 + b^2$.
:::

Mỗi góc là góc nhọn, góc vuông hoặc góc tù, và mỗi trường hợp cho một kết quả khác nhau. Vậy các kết quả cũng đúng theo chiều ngược lại.

::: theorem thm:pyth-angle-test (Cách nhận biết góc tại C)
Trong một tam giác $ABC$, góc tại $C$ là

- góc nhọn khi và chỉ khi $c^2 < a^2 + b^2$;
- góc vuông khi và chỉ khi $c^2 = a^2 + b^2$;
- góc tù khi và chỉ khi $c^2 > a^2 + b^2$.
:::

::: proof
Ba trường hợp của góc loại trừ lẫn nhau, và ba trường hợp của phép so sánh cũng vậy. Theo @thm:pyth-theorem và @prop:pyth-acute-obtuse, mỗi trường hợp của góc cho trường hợp của phép so sánh trên cùng dòng. Bây giờ giả sử $c^2 < a^2 + b^2$. Nếu góc là góc vuông thì $c^2 = a^2 + b^2$; nếu nó là góc tù thì $c^2 > a^2 + b^2$. Cả hai đều sai, nên góc là góc nhọn. Hai dòng kia chứng minh tương tự.
:::

Để biết loại của cả tam giác, dùng cách nhận biết trên cạnh dài nhất $c$ của nó. Hai góc kia luôn là góc nhọn. Với góc tại $A$, cạnh $a$ không dài hơn $c$, nên $a^2 \le c^2 < b^2 + c^2$, và @thm:pyth-angle-test với các chữ cái theo thứ tự khác nói rằng góc tại $A$ là góc nhọn. Điều tương tự đúng tại $B$.

::: check chk:pyth-converse
1. Tam giác có các cạnh 9, 40 và 41 có phải là tam giác vuông không?
2. Một tam giác có các cạnh 4, 5 và 6. Nó là tam giác nhọn, tam giác vuông hay tam giác tù?
3. Một bạn học sinh nói: “Tam giác 2, 3, 4 có $2^2 + 3^2 = 13$, và 13 không bằng 16, nên nó không có góc vuông. Vậy nó là tam giác nhọn.” Sai ở đâu?
:::
