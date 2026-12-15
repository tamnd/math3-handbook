---
title: Lượng từ lồng nhau và thứ tự của chúng
source: content/F1-proofs/02-quantifiers/04-nested-quantifiers.md
source_hash: "bc030b9f"
translator: agent
reviewed_by: ""
---

Thẻ và cửa ở phần mở đầu có hai lượng từ liền nhau. Cho $P(c, d)$ là vị từ “thẻ $c$ mở được cửa $d$”. Người quản lý đã nói $\forall d \, \exists c \, P(c, d)$: với mỗi cửa, có một tấm thẻ mở được nó. Người dọn phòng đã nói $\exists c \, \forall d \, P(c, d)$: có một tấm thẻ mở được mỗi cửa. Trong mục này, bạn học cách đọc những mệnh đề như vậy, cách xác định chúng đúng hay sai, và thấy vì sao thứ tự là quan trọng.

## Đọc từ trái sang

Hãy đọc một mệnh đề có các lượng từ lồng nhau từ trái sang phải, mỗi lần một lượng từ. Mỗi lượng từ tạo ra một mệnh đề về vị từ ở bên phải nó, vị từ này vẫn còn chứa các chữ của những lượng từ nằm xa hơn về bên phải.

::: example ex:quant-order-integers (Hai thứ tự trên các số nguyên)
Cho $P(x, y)$ là “$x < y$” trên các cặp số nguyên.

1. $\forall x \in \mathbb{Z}, \; \exists y \in \mathbb{Z}, \; x < y$. Với mỗi số nguyên $x$, mệnh đề $\exists y, \; x < y$ đúng, với nhân chứng $y = x + 1$. Vậy cả mệnh đề là đúng: mỗi số nguyên đều có một số nguyên lớn hơn nó.
2. $\exists y \in \mathbb{Z}, \; \forall x \in \mathbb{Z}, \; x < y$. Mệnh đề này nói rằng có một số nguyên $y$ lớn hơn mọi số nguyên. Nó sai. Với mỗi $y$, mệnh đề $\forall x, \; x < y$ không đúng, với phản ví dụ $x = y$.
:::

Hai mệnh đề có cùng các lượng từ và cùng vị từ. Chỉ có thứ tự là khác, và một mệnh đề đúng còn mệnh đề kia sai. Ở mục 1, nhân chứng $y = x + 1$ phụ thuộc vào $x$: mỗi $x$ có $y$ riêng của nó. Ở mục 2, một $y$ phải dùng được cho mọi $x$ cùng một lúc. Đó là sự khác nhau giữa người quản lý và người dọn phòng.

## Một hình vẽ trên lưới

Trên một miền nhỏ, bạn có thể nhìn thấy sự khác nhau. Cho cả hai chữ chạy qua các số từ 1 đến 5, và vẽ một chấm tại điểm $(x, y)$ của một lưới khi $P(x, y)$ đúng. Khi đó $\forall x \, \exists y \, P(x, y)$ nói rằng mỗi cột có ít nhất một chấm. Mệnh đề $\exists y \, \forall x \, P(x, y)$ nói rằng có một hàng đầy chấm. @fig:quant-quantifier-grid cho thấy hai kiểu hình.

::: figure fig:quant-quantifier-grid {fig=f1-quantifier-grid width=0.9}
Hai vị từ trên các cặp số từ 1 đến 5, với một chấm ở chỗ vị từ đúng. (a) Với $x + y = 6$, mỗi cột có một chấm, nên $\forall x \, \exists y$ đúng, nhưng không hàng nào đầy, nên $\exists y \, \forall x$ sai. (b) Với $x \le y$, hàng trên cùng đầy, nên $\exists y \, \forall x$ đúng, với nhân chứng $y = 5$, và khi đó mỗi cột cũng có một chấm.
:::

Một hàng đầy cho một chấm ở mỗi cột. Vậy “có một hàng đầy” kéo theo “mỗi cột có một chấm”. Điều này đúng với mọi vị từ, không chỉ trên một lưới.

::: proposition prop:exists-forall-implies-forall-exists ($\exists\forall$ kéo theo $\forall\exists$)
Cho $P(x, y)$ là một vị từ có hai chữ. Nếu $\exists y \, \forall x \, P(x, y)$ đúng, thì $\forall x \, \exists y \, P(x, y)$ đúng.
:::

::: proof
Giả sử $\exists y \, \forall x \, P(x, y)$ đúng. Khi đó có một đối tượng $b$ sao cho $P(x, b)$ đúng với mỗi $x$. Bây giờ cho $a$ là một đối tượng tùy ý của miền của $x$. Khi đó $P(a, b)$ đúng, nên $b$ là một nhân chứng cho $\exists y \, P(a, y)$. Vì $a$ tùy ý, $\forall x \, \exists y \, P(x, y)$ đúng.
:::

::: lean prop:exists-forall-implies-forall-exists
:::

Chiều ngược lại sai. Vị từ $x + y = 6$ ở @fig:quant-quantifier-grid là một phản ví dụ, và $x < y$ trên $\mathbb{Z}$ ở @ex:quant-order-integers cũng vậy. Một khách sạn có thể có một thẻ cho mỗi cửa mà không có thẻ vạn năng nào.

::: remark rem:quant-same-kind (Hai lượng từ cùng loại)
Hai lượng từ cùng loại có thể đổi chỗ cho nhau. Các mệnh đề $\forall x \, \forall y \, P(x, y)$ và $\forall y \, \forall x \, P(x, y)$ đều nói rằng $P(a, b)$ đúng với mọi cặp, nên chúng có cùng giá trị chân lý. Tương tự, $\exists x \, \exists y \, P(x, y)$ và $\exists y \, \exists x \, P(x, y)$ đều nói rằng $P(a, b)$ đúng với ít nhất một cặp. Chỉ một $\forall$ và một $\exists$ đứng cạnh nhau mới phải giữ nguyên thứ tự. Ta viết $\forall x, y$ thay cho $\forall x \, \forall y$, và $\exists x, y$ thay cho $\exists x \, \exists y$.
:::

## Mệnh đề như trò chơi

Có một cách xác định tính đúng sai của một mệnh đề lồng nhau, dùng tốt với ba lượng từ trở lên. Hãy coi mệnh đề như một trò chơi của hai người chơi. Người chứng minh muốn chỉ ra mệnh đề đúng, còn Người hoài nghi muốn chỉ ra nó sai. Họ đọc các lượng từ từ trái sang phải. Ở mỗi $\exists$, Người chứng minh chọn một giá trị cho chữ. Ở mỗi $\forall$, Người hoài nghi chọn một giá trị. Mỗi người chơi thấy các lựa chọn trước đó. Cuối cùng vị từ trở thành một mệnh đề, và Người chứng minh thắng khi mệnh đề đó đúng. Mệnh đề đúng khi và chỉ khi Người chứng minh có một cách thắng trước mọi cách chơi của Người hoài nghi.

::: example ex:quant-game-integers (Một trò chơi trên các số nguyên)
Lấy $\forall x \in \mathbb{Z}, \; \exists y \in \mathbb{Z}, \; x + y = 0$. Người hoài nghi đi trước và chọn $x$, chẳng hạn $x = 17$. Sau đó Người chứng minh chọn $y = -17$, và $17 + (-17) = 0$ đúng. Người chứng minh có một quy tắc luôn thắng: đáp lại bằng $y = -x$. Vậy mệnh đề đúng.

Bây giờ đổi thứ tự: $\exists y \in \mathbb{Z}, \; \forall x \in \mathbb{Z}, \; x + y = 0$. Người chứng minh đi trước và chọn $y$, chẳng hạn $y = 5$. Người hoài nghi thấy lựa chọn đó và chọn $x = 0$, và $0 + 5 = 0$ sai. Với mỗi $y$, Người hoài nghi có câu trả lời $x = 1 - y$, cho $x + y = 1$. Vậy mệnh đề sai.
:::

Thứ tự các nước đi là thứ tự các lượng từ. Người đi sau thấy nhiều hơn, nên có lợi thế. Trong $\forall x \, \exists y$, Người chứng minh thấy $x$ trước khi chọn $y$. Trong $\exists y \, \forall x$, Người chứng minh phải chọn $y$ mà không thấy gì. Đây là lý do đằng sau @prop:exists-forall-implies-forall-exists. @fig:quant-quantifier-game vẽ hai trò chơi này.

::: figure fig:quant-quantifier-game {fig=f1-quantifier-game width=1}
Các mệnh đề $\forall x \, \exists y, \; x + y = 0$ và $\exists y \, \forall x, \; x + y = 0$ trên $\mathbb{Z}$ như các trò chơi. Người hoài nghi chọn ở $\forall$, còn Người chứng minh chọn ở $\exists$. (a) Người chứng minh thấy $x$, đáp lại bằng $-x$, và thắng. (b) Người chứng minh phải chọn $y$ trước, và Người hoài nghi đáp lại bằng một $x$ làm cho tổng bằng 1.
:::

Trò chơi cũng cho ta phủ định. Phủ định của một mệnh đề là cùng trò chơi đó với vai trò của hai người chơi đổi cho nhau. Đây là quy tắc đổi lượng từ ở @sec:negating-quantifiers: mỗi $\forall$ thành một $\exists$, và mỗi $\exists$ thành một $\forall$.

## Xem trước về giới hạn

Sau đây là mệnh đề có ba lượng từ quan trọng nhất trong cuốn sách này. Hãy xem các số $a_n = \tfrac1n$ với $n = 1, 2, 3, \dots$, tức là $1, \tfrac12, \tfrac13, \tfrac14, \dots$. Chúng tiến lại gần 0 hơn và gần hơn nữa. Để nói điều này một cách chính xác, ta nói rằng với mỗi sai số cho phép $\varepsilon > 0$, kể từ một chỉ số $N$ nào đó trở đi, mỗi $a_n$ đều cách 0 một khoảng nhỏ hơn $\varepsilon$:
$$ \forall \varepsilon > 0, \; \exists N \in \mathbb{N}, \; \forall n \ge N, \; |a_n - 0| < \varepsilon . $$
Đây là định nghĩa của “$a_n$ dần tới 0” mà N1 sẽ trình bày đầy đủ. Như một trò chơi, nó có ba nước đi. Người hoài nghi chọn một sai số $\varepsilon > 0$, nhỏ bao nhiêu tùy ý. Người chứng minh chọn một chỉ số $N$. Sau đó Người hoài nghi chọn một $n \ge N$ bất kỳ, và Người chứng minh thắng khi $|a_n| < \varepsilon$.

::: example ex:quant-limit-game (Người chứng minh thắng với $1/n$)
Cho Người hoài nghi chọn $\varepsilon = \tfrac{1}{100}$. Người chứng minh chọn $N = 101$. Với mỗi $n \ge 101$, ta có $\tfrac1n \le \tfrac{1}{101} < \tfrac{1}{100}$, nên Người chứng minh thắng. Với một $\varepsilon > 0$ tùy ý, Người chứng minh chọn một số tự nhiên $N > \tfrac1\varepsilon$. Khi đó với mỗi $n \ge N$, ta có $n > \tfrac1\varepsilon$, nên $\tfrac1n < \varepsilon$. Người chứng minh có một quy tắc thắng trước mọi cách chơi, và vì vậy mệnh đề đúng.
:::

Trong trò chơi, chỉ số $N$ phụ thuộc vào $\varepsilon$: một sai số nhỏ hơn đòi hỏi một chỉ số muộn hơn. @fig:quant-limit-preview cho thấy dải có độ rộng $\varepsilon$ quanh 0 và chỉ số $N$ mà sau nó mọi điểm đều nằm trong dải.

::: figure fig:quant-limit-preview {fig=f1-limit-preview width=0.9}
Các số $a_n = 1/n$ được vẽ thành các điểm tại $n = 1, 2, \dots, 20$. Dải được tô đậm chứa các số cách 0 một khoảng nhỏ hơn $\varepsilon = 0.15$. Kể từ chỉ số $N = 7$ trở đi, mỗi điểm đều nằm trong dải. Một $\varepsilon$ nhỏ hơn cần một $N$ lớn hơn.
:::

Bây giờ quy tắc đổi lượng từ cho bạn biết việc các số $b_n$ không dần tới 0 có nghĩa là gì:
$$ \exists \varepsilon > 0, \; \forall N \in \mathbb{N}, \; \exists n \ge N, \; |b_n| \ge \varepsilon . $$
Có một sai số $\varepsilon$ sao cho, dù bạn bắt đầu muộn đến đâu, vẫn có một số hạng về sau cách 0 ít nhất là $\varepsilon$. Với $b_n = (-1)^n$, sai số $\varepsilon = \tfrac12$ thỏa mãn: mỗi số hạng có $|b_n| = 1 \ge \tfrac12$.

::: pitfall pit:quant-order-limit (Đổi thứ tự trong một định nghĩa)
Đổi chỗ hai lượng từ đầu tiên trong định nghĩa giới hạn, bạn được $\exists N, \; \forall \varepsilon > 0, \; \forall n \ge N, \; |a_n| < \varepsilon$. Mệnh đề này nói rằng một chỉ số $N$ dùng được cho mọi sai số cùng một lúc, nên $|a_n| < \varepsilon$ với mỗi $\varepsilon > 0$, và vì vậy $a_n = 0$ với mọi $n \ge N$. Các số $\tfrac1n$ không có tính chất này. Đừng bao giờ đổi thứ tự của một $\forall$ và một $\exists$ trong một định nghĩa.
:::

::: check chk:quant-nested
1. Hãy cho biết giá trị chân lý của mỗi mệnh đề trên $\mathbb{N}$. (a) $\exists x \, \forall y, \; x \le y$. (b) $\forall y \, \exists x, \; x < y$. (c) $\forall x \, \exists y, \; y = x^2$. (d) $\exists y \, \forall x, \; y = x^2$.
2. Trong trò chơi giới hạn với $a_n = \tfrac1n$, Người hoài nghi chọn $\varepsilon = 0.003$. Hãy đưa ra một chỉ số $N$ giúp Người chứng minh thắng.
3. Hãy phủ định $\forall x \in \mathbb{R}, \; \exists y \in \mathbb{R}, \; y^2 = x$. Mệnh đề nào đúng, mệnh đề đó hay phủ định của nó?
:::
