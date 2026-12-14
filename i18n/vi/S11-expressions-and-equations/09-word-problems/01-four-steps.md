---
title: Bốn bước giải một bài toán có lời văn
source: content/S11-expressions-and-equations/09-word-problems/01-four-steps.md
source_hash: "dae571ce"
translator: agent
reviewed_by: ""
---

Một câu lạc bộ thể thao đặt mua áo. Mỗi áo giá 6 euro, và phí giao hàng là 15 euro cho cả đơn hàng. Hóa đơn là 117 euro. Câu lạc bộ đã đặt bao nhiêu áo? @fig:wor-four-steps vẽ bốn bước biến câu chuyện này thành đáp số.

::: figure fig:wor-four-steps {fig=s11-wor-four-steps width=0.95}
Bốn bước cho bài toán mua áo: (a) gọi tên ẩn, (b) viết phương trình, (c) giải phương trình, (d) thử lại đáp số và nói đáp số bằng lời. Vòng nét đứt cho thấy bước thử lại quay về câu chuyện, không phải về phương trình.
:::

## Bốn bước

Đây là bốn bước cho bài toán mua áo. Hãy che từng bước, tự làm, rồi so sánh.

::: example ex:wor-shirts (Áo cho câu lạc bộ)
Bước 1. Gọi tên ẩn, kèm đơn vị. Gọi $n$ là số áo. Khi đó $n$ là một số tự nhiên, vì nó đếm số áo.

Bước 2. Viết phương trình. Số áo có giá $6n$ euro, và phí giao hàng thêm 15 euro. Hóa đơn là 117 euro. Vậy phương trình là $6n + 15 = 117$.

Bước 3. Giải phương trình, như ở Chương 6.

$$
\begin{aligned} 6n + 15 &= 117 && \text{phương trình} \\ 6n &= 102 && \text{trừ } 15 \\ n &= 17 && \text{chia cho } 6 \end{aligned}
$$

Bước 4. Trả lời bằng lời và thử lại với câu chuyện. Câu lạc bộ đã đặt 17 áo. Thử lại: 17 áo có giá $17 \cdot 6 = 102$ euro, cộng phí giao hàng thì hóa đơn là $102 + 15 = 117$ euro. Đây đúng là hóa đơn trong câu chuyện.
:::

Ở Bước 2, ta đã viết hóa đơn theo hai cách. Một cách là hóa đơn tính ra, $6n + 15$. Cách kia là hóa đơn mà câu chuyện cho, 117. Phương trình nói rằng hai cách cho cùng một số euro. Một phương trình làm được điều này cho một câu chuyện có một tên gọi riêng.

::: definition def:wor-model (Mô hình) {lean="none: a word of school language for an equation that stands for a story, not a statement"}
Một **mô hình** của một câu chuyện là một phương trình thay cho câu chuyện đó. Mỗi chữ trong phương trình là một số trong câu chuyện, kèm đơn vị, và hai vế nói cùng một lượng theo hai cách. Ta cũng gọi nó là **mô hình toán học**.
:::

Vậy $6n + 15 = 117$ là một mô hình của câu chuyện mua áo. Mô hình bỏ qua màu áo và tên câu lạc bộ. Nó giữ lại các số mà câu hỏi cần. Khi giải mô hình, ta tìm được số $n$, rồi ta quay về câu chuyện để nói số đó có nghĩa là gì.

::: example ex:wor-cinema (Vé cho một nhóm)
Một vé xem phim giá 9 euro cho người lớn và 6 euro cho trẻ em. Một nhóm gồm 2 người lớn và một số trẻ em trả 54 euro. Nhóm có bao nhiêu trẻ em?

Bước 1. Gọi $c$ là số trẻ em.

Bước 2. Người lớn trả $2 \cdot 9 = 18$ euro và trẻ em trả $6c$ euro, nên $18 + 6c = 54$.

Bước 3. Trừ 18: $6c = 36$. Chia cho 6: $c = 6$.

Bước 4. Nhóm có 6 trẻ em. Thử lại: $18 + 6 \cdot 6 = 18 + 36 = 54$ euro.
:::

Phương trình $6 + 15n = 117$ không phải là mô hình của câu chuyện mua áo. Nó là một phương trình, và nó có nghiệm $n = 7.4$. Nhưng nó nói rằng mỗi áo giá 15 euro và phí giao hàng là 6 euro. Đó là một câu chuyện khác. Trước khi giải, hãy đọc lại phương trình của bạn thành một câu chuyện và so sánh với bài toán.

## Hai lỗi thường gặp

::: pitfall pit:wor-name (Gọi tên ẩn là một số)
Đừng viết “$x$ = Ana” hay “$t$ = thời gian”. Ana là một người, còn một chữ thay cho một số. Hãy viết “$x$ là phần tiền của Ana, tính bằng euro” hoặc “$t$ là thời gian, tính bằng giờ”. Đơn vị cho bạn biết cách đọc đáp số. Nếu $t$ là thời gian tính bằng giờ thì $t = 0.5$ là nửa giờ. Nếu bạn không ghi đơn vị, bạn không thể biết đó là nửa giờ hay nửa phút.
:::

Đôi khi phương trình có nghiệm, nhưng câu chuyện không chấp nhận nghiệm đó. Một chuyến đi cho 230 người dùng các xe buýt, mỗi xe 50 chỗ. Cần bao nhiêu xe buýt? Gọi $b$ là số xe buýt. Nếu mọi chỗ đều có người ngồi thì $50b = 230$ và $b = 4.6$. Nhưng không có chuyện 4.6 xe buýt. @fig:wor-buses cho thấy đáp số.

::: figure fig:wor-buses {fig=s11-wor-buses width=0.8}
230 người trên các xe buýt 50 chỗ. Bốn xe đầy chở 200 người, và 30 người cuối cùng cần xe thứ năm. Xe đó còn 20 chỗ trống.
:::

::: pitfall pit:wor-story (Nghiệm của phương trình không hợp với câu chuyện)
Nghiệm của mô hình không phải lúc nào cũng là đáp số của câu hỏi. Nếu ẩn đếm số xe buýt, số người hay số áo thì nó phải là số tự nhiên. Nếu ẩn là một độ dài hay một số tuổi thì nó không thể âm. Với chuyến đi, $b = 4.6$ cho ta biết 4 xe buýt là quá ít, nên đáp số là 5 xe buýt. Trong một câu lạc bộ có 3 thành viên, số bạn nữ nhiều hơn số bạn nam là 5. Với $g$ bạn nữ, mô hình là $g + (g - 5) = 3$, nên $g = 4$ và có $-1$ bạn nam. Không câu lạc bộ nào hợp với câu chuyện này, nên câu chuyện không có đáp số.
:::

::: check chk:wor-four-steps
1. Một chiếc túi giá 7 euro và một chiếc bút giá 2 euro. Bạn mua một chiếc túi và một số bút hết 19 euro. Hãy gọi tên ẩn, viết phương trình, giải nó, và trả lời bằng lời.
2. Phương trình nào là mô hình của câu “Tôi nghĩ một số, trừ đi 4, nhân với 3, và được 15”? (a) $3n - 4 = 15$; (b) $3(n - 4) = 15$. Tìm số đó.
3. 100 học sinh đi tham quan bằng thuyền, mỗi thuyền chở 8 học sinh. Họ cần bao nhiêu thuyền?
:::
