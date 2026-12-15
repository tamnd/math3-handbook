---
title: So sánh hai đoạn thẳng
source: content/S2-adding-and-subtracting/08-bar-model/03-compare-two-bars.md
source_hash: "42f454cf"
translator: agent
reviewed_by: ""
---

Lan có 132 tấm thẻ, và Ben có 87 tấm. Lan có nhiều hơn Ben bao nhiêu tấm thẻ? Câu chuyện này không có tổng thể. Nó có hai số để so sánh. Vậy hãy vẽ hai đoạn, đoạn này dưới đoạn kia, và cho chúng bắt đầu ở cùng một chỗ, như trong @fig:bar-compare. Đoạn của Lan dài hơn. Phần của đoạn của Lan nhô ra quá chỗ kết thúc của đoạn của Ben là hiệu.

::: figure fig:bar-compare {fig=s2-bar-compare width=0.8}
Lan có 132 tấm thẻ và Ben có 87 tấm. Hai đoạn bắt đầu ở cùng một chỗ. Phần nét đứt cho thấy Lan có nhiều hơn bao nhiêu tấm thẻ.
:::

Hãy nhìn đoạn của Lan. Nó được tạo thành từ hai phần: một phần dài bằng đoạn của Ben, 87, và hiệu. Vậy hiệu là một phần còn thiếu, và bạn trừ: $132 - 87 = 45$. Lan có nhiều hơn Ben 45 tấm thẻ. Bạn cũng có thể nói Ben có ít hơn Lan 45 tấm thẻ.

::: proposition prop:bar-compare (Hai đoạn thẳng)
Hai đoạn thẳng cho thấy một số lớn hơn, một số nhỏ hơn và hiệu của chúng. Số lớn hơn là số nhỏ hơn và hiệu gộp lại. Vậy:

- hiệu là số lớn hơn trừ đi số nhỏ hơn;
- số lớn hơn là số nhỏ hơn cộng với hiệu;
- số nhỏ hơn là số lớn hơn trừ đi hiệu.
:::

::: proof (Vì sao lại như vậy)
Cắt đoạn dài hơn ở chỗ đoạn ngắn hơn kết thúc. Mẩu thứ nhất dài bằng đoạn ngắn hơn, và mẩu thứ hai là hiệu. Vậy đoạn dài hơn là một tổng thể có hai phần: số nhỏ hơn và hiệu. Khi đó ba quy tắc trên là các quy tắc cho tổng thể và một phần còn thiếu (@prop:bar-whole, @prop:bar-part).
:::

Câu chuyện ở đầu chương này là một câu chuyện có hai đoạn thẳng. Lan có 52, và hiệu là 17. Lan có nhiều hơn, nên 52 là số lớn hơn. Số của Ben là số nhỏ hơn: $52 - 17 = 35$.

::: pitfall pit:bar-fewer-add (Chữ “ít hơn” không có nghĩa là trừ)
Đây là một câu chuyện. “Kim có ít hơn Ben 25 tấm thẻ. Kim có 60 tấm thẻ. Ben có bao nhiêu tấm thẻ?” Ben thấy chữ “ít hơn”, và bạn ấy trừ: $60 - 25 = 35$. Nhưng Kim có ít hơn, nên Ben có nhiều hơn Kim. Hãy vẽ các đoạn, như trong @fig:bar-fewer. Đoạn của Ben là đoạn dài hơn, và nó là 60 của Kim và 25 gộp lại. Vậy Ben có $60 + 25 = 85$ tấm thẻ.
:::

::: figure fig:bar-fewer {fig=s2-bar-fewer width=0.8}
Kim có ít hơn Ben 25 tấm thẻ, và Kim có 60 tấm. Đoạn của Ben dài hơn 25.
:::

::: example ex:bar-old-trees (Hơn bao nhiêu tuổi?)
Một cây sồi trong công viên đã 315 tuổi. Một cây thông đã 178 tuổi. Cây sồi hơn cây thông bao nhiêu tuổi? Vẽ hai đoạn, với đoạn của cây sồi dài hơn. Hiệu còn thiếu. Trừ: $315 - 178 = 137$. Cây sồi hơn cây thông 137 tuổi.
:::

Để tìm hiệu, bạn cũng có thể đếm thêm từ số nhỏ hơn (@sec:count-up-to-subtract). Từ 178 đến 200 là 22, và từ 200 đến 315 là 115. Vậy hiệu là $22 + 115 = 137$.

::: check chk:bar-compare
1. Một đoàn tàu đỏ có 94 chỗ ngồi, và một đoàn tàu xanh có 58 chỗ ngồi. Vẽ hai đoạn. Tàu đỏ có nhiều hơn tàu xanh bao nhiêu chỗ ngồi?
2. Ben có 230 con tem. Lan có nhiều hơn Ben 45 con tem. Lan có bao nhiêu con tem?
3. Kim được 512 điểm. Như vậy là nhiều hơn Ben 87 điểm. Ben được bao nhiêu điểm?
:::
