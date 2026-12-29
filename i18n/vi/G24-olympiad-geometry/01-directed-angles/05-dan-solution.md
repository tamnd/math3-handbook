---
title: "Từ hình vẽ đến lời giải"
source: content/G24-olympiad-geometry/01-directed-angles/05-dan-solution.md
source_hash: "fb820825"
translator: agent
reviewed_by: ""
---

Với góc định hướng, một chứng minh đúng cho mọi hình vẽ, nhưng bạn vẫn cần hình vẽ để tìm ra chứng minh. Mục này đi theo một bài toán từ bản phác họa đầu tiên đến lời giải viết đầy đủ, và kết thúc bằng một danh sách những điểm có thể trùng nhau.

::: example ex:dan-bcd (Một hình dạng cho mọi đường thẳng)
Hai đường tròn $\Gamma_1$ và $\Gamma_2$ cắt nhau tại $A$ và $B$. Một đường thẳng $a \ne AB$ đi qua $A$ cắt lại $\Gamma_1$ tại $C$ và cắt lại $\Gamma_2$ tại $D$, với $C = A$ khi $a$ tiếp xúc với $\Gamma_1$ và $D = A$ khi $a$ tiếp xúc với $\Gamma_2$. Chứng minh rằng tất cả các tam giác $BCD$ thu được theo cách này có các góc như nhau và chạy cùng chiều.
:::

## Vẽ, rồi vẽ lại

Trước hết hãy vẽ một hình lớn và chính xác bằng compa và thước, ở vị trí tổng quát: hai đường tròn có kích thước khác nhau, và không có đường thẳng nào tình cờ trông như vuông góc hay song song. Đo các góc của $BCD$, rồi quay đường thẳng $a$ và đo lại. Các góc tại $C$ và $D$ không thay đổi. Đó là dự đoán.

Bây giờ hãy vẽ thêm hai thế hình: một thế hình có $A$ nằm ngoài đoạn thẳng $CD$, và một thế hình có $a$ là tiếp tuyến của $\Gamma_1$, nên $C = A$. Một chứng minh chỉ đúng với hình vẽ đầu tiên thì không phải là chứng minh.

Góc tại $C$ chắn dây cung $AB$ của $\Gamma_1$, còn góc tại $D$ chắn dây cung $AB$ của $\Gamma_2$. Vì vậy @thm:dan-concyclic xác định cả hai góc, và @prop:dan-tangent xử lý thế hình có tiếp tuyến. Với chiều của tam giác, ta cần thêm một ý nữa, vì góc định hướng không nhìn thấy chiều.

## Lời giải viết đầy đủ

Một lời giải làm ba việc theo thứ tự. Nó nêu những điểm có thể trùng nhau và giải quyết từng trường hợp. Nó đưa ra một chuỗi góc định hướng với lý do cho mỗi bước. Cuối cùng, nếu bài toán hỏi về góc thông thường hoặc về chiều, nó chuyển kết quả về góc định hướng trở lại thành những điều đó.

::: proof
*Các điểm trùng nhau.* Hai điểm $C$ và $D$ khác nhau. Thật vậy, điểm chung khác $A$ của hai đường tròn là $B$, và $B$ không nằm trên $a$. Còn nếu $C = D = A$ thì $a$ là tiếp tuyến của cả hai đường tròn tại $A$. Khi đó cả hai tâm nằm trên đường thẳng vuông góc với $a$ tại $A$ (@thm:cir-tangent-radius (b)) và nằm trên đường trung trực của $AB$. Hai đường thẳng này khác nhau, vì chỉ đường thứ nhất đi qua $A$. Vậy hai đường tròn có cùng tâm và cùng đi qua điểm $A$. Khi đó chúng trùng nhau, và điều này sai. Điểm $B$ không nằm trên $a$, nên $B$, $C$, $D$ không thẳng hàng.

*Chuỗi góc.* Cố định một điểm $Y_1$ của $\Gamma_1$ và một điểm $Y_2$ của $\Gamma_2$, cả hai đều khác $A$ và $B$. Nếu $C \ne A$ thì $C$ không nằm trên $AB$, và @thm:dan-concyclic cho $\measuredangle BCD = \measuredangle BCA \equiv \measuredangle BY_1A$. Nếu $C = A$ thì @prop:dan-tangent cho $\measuredangle(a, AB) \equiv \measuredangle AY_1B$, nên ta lại được $\measuredangle BCD = \measuredangle(AB, a) \equiv \measuredangle BY_1A$. Theo cùng cách đó, $\measuredangle CDB = \measuredangle(a, DB) \equiv \measuredangle AY_2B$ trong cả hai trường hợp. Theo @prop:dan-triangle-sum, $\measuredangle DBC \equiv -\measuredangle BY_1A - \measuredangle AY_2B$. Vậy ba góc định hướng của $BCD$ không phụ thuộc vào $a$.

*Trở lại góc thông thường.* Lấy hai trong các tam giác đó, $BCD$ và $BC'D'$. Các bộ ba $B, C, D$ và $C, D, B$ và $D, B, C$ chạy cùng một chiều (@lem:dan-orientation). Vậy @prop:dan-signed cho $\measuredangle BCD \equiv s\angle BCD$, $\measuredangle CDB \equiv s\angle CDB$ và $\measuredangle DBC \equiv s\angle DBC$ với cùng một dấu $s$. Tương tự, có một dấu $s'$ cho $BC'D'$. Nếu $s' = -s$ thì mỗi góc của $BC'D'$ bằng $180^\circ$ trừ đi góc tương ứng của $BCD$. Khi đó tổng các góc của $BC'D'$ bằng $540^\circ - 180^\circ = 360^\circ$, trái với @thm:asum-triangle-sum. Vậy $s' = s$, và hai tam giác chạy cùng chiều. Một góc nằm giữa $0^\circ$ và $180^\circ$ được xác định bởi giá trị của nó theo môđun $180^\circ$, nên mỗi góc thông thường của $BC'D'$ bằng góc tương ứng của $BCD$.
:::

## Những điểm có thể trùng nhau

Một lời giải dùng góc định hướng chỉ đầy đủ khi nó nói rõ điều gì xảy ra ở các vị trí đặc biệt. Hãy kiểm tra danh sách này với mọi bài toán.

1. Một đường thẳng đi qua một điểm của đường tròn có thể tiếp xúc với đường tròn. Khi đó “giao điểm thứ hai” là chính điểm ấy, và @prop:dan-tangent thay cho @thm:dan-concyclic.
2. Hai đường thẳng đáng lẽ cắt nhau có thể song song. Hãy nói rõ điều đó, rồi xét trường hợp này hoặc chỉ ra rằng nó không xảy ra.
3. @thm:dan-concyclic cần $X$ và $Y$ không nằm trên đường thẳng $AB$. Hãy chỉ ra điều đó, chẳng hạn bằng @cor:cir-line-twice. Nếu ba điểm trong một chuỗi góc thẳng hàng, hãy dùng @cor:dan-collinear.
4. Góc định hướng $\measuredangle ABC$ cần $A \ne B$ và $C \ne B$. Hãy nêu từng điểm có thể rơi vào một đỉnh, và nói vì sao điều đó không xảy ra.

::: check chk:dan-solution
1. Với đường thẳng $a$ nào trong @ex:dan-bcd thì $C = A$?
2. Tam giác $BCD$ có $\measuredangle BCD \equiv 40^\circ$ và $\measuredangle CDB \equiv 60^\circ$, và $B$, $C$, $D$ chạy theo chiều kim đồng hồ. Tìm các góc thông thường của nó. Điều gì thay đổi nếu chúng chạy ngược chiều kim đồng hồ?
3. Trong chuỗi góc của @ex:dan-bcd, vì sao $C$ không nằm trên đường thẳng $AB$ khi $C \ne A$?
:::
