---
title: Máy tính bỏ túi và thứ tự tính
source: content/S4-big-numbers/07-which-comes-first/05-ord-calculators.md
source_hash: "e49919c6"
translator: agent
reviewed_by: ""
---

Không phải máy tính bỏ túi nào cũng làm theo thứ tự thực hiện phép tính. Trong mục này bạn học cách kiểm tra một chiếc máy tính, và bạn chơi một trò chơi.

## Hai chiếc máy tính

Lan và Kim mỗi bạn có một chiếc máy tính bỏ túi. Cả hai bấm cùng những phím: 5, $+$, 3, $\times$, 4 và $=$. Máy tính của Lan hiện 32. Máy tính của Kim hiện 17.

Máy tính của Lan là một máy tính đơn giản. Nó tính mỗi dấu ngay lập tức, khi bạn bấm dấu tiếp theo. Khi Lan bấm $\times$, nó tính $5 + 3 = 8$. Khi bạn ấy bấm $=$, nó tính $8 \times 4 = 32$. Vì vậy nó luôn tính từ trái sang phải, như Lan đã làm ở đầu chương.

Máy tính của Kim thì chờ. Nó giữ $5 +$ trong bộ nhớ, tính $3 \times 4 = 12$ trước, rồi mới cộng 5. Vì vậy nó làm theo thứ tự thực hiện phép tính. Nhiều máy tính trên điện thoại và máy vi tính làm theo thứ tự này. Một số máy tính bỏ túi nhỏ thì không.

::: example ex:ord-test (Kiểm tra máy tính của bạn)
Làm thế nào để biết một chiếc máy tính có làm theo thứ tự thực hiện phép tính hay không?

*Đáp án.* Bấm 2, $+$, 3, $\times$, 4 và $=$. Thứ tự thực hiện phép tính cho $2 + 12 = 14$. Nếu tính từ trái sang phải, máy tính tìm được $5 \times 4 = 20$. Vậy nếu máy hiện 14, nó làm theo thứ tự. Nếu máy hiện 20, nó tính từ trái sang phải.
:::

## Dùng tốt một máy tính đơn giản

Bạn vẫn có thể dùng một máy tính đơn giản để tính $5 + 3 \times 4$. Hãy bấm các phím theo thứ tự của các bước, chứ không theo thứ tự của biểu thức. Hãy tính tích trước: bấm 3, $\times$, 4, $+$, 5 và $=$. Máy tính tìm được $12 + 5 = 17$. Cách này đúng vì bạn có thể cộng 5 trước hoặc sau khi tính tích. Cả hai thứ tự đều cho cùng một tổng.

Với $50 - 3 \times 8$, hãy tính $3 \times 8 = 24$ trước, và viết nó ra. Rồi bấm 50, $-$, 24 và $=$.

::: pitfall pit:ord-trust (Hãy kiểm tra màn hình)
Ben gõ $7 + 6 \times 5$ vào một máy tính đơn giản và được 65. Bạn ấy viết 65 làm đáp số. Nhưng giá trị là $7 + 30 = 37$. Máy tính làm đúng những gì bạn bấm, và không hơn. Trước khi dùng máy tính, hãy ước lượng đáp số: $6 \times 5$ là 30, và thêm 7 thì nhỏ hơn 40. Khi đó 65 là quá lớn, và bạn biết rằng đã có gì đó sai.
:::

## Trò chơi: Ba con xúc xắc

Người chơi: 2. Bạn cần ba con xúc xắc, mỗi người chơi một cây bút chì và giấy, và một bàn chơi có các số từ 1 đến 30 xếp thành 5 hàng, mỗi hàng 6 số. Mỗi người chơi có các quân cờ cùng một màu. @fig:s4-ord-game cho thấy bàn chơi giữa một ván.

::: figure fig:s4-ord-game {fig=s4-ord-game width=1}
Trò chơi Ba con xúc xắc. (a) Các con xúc xắc hiện 2, 3 và 5. (b) Bàn chơi. Các hình tròn tô màu là các số của một người chơi, và các vòng tròn nét đậm là các số của người chơi kia. Các ô tô màu là các số mà 2, 3 và 5 có thể tạo ra.
:::

1. Đến lượt mình, bạn gieo ba con xúc xắc.
2. Viết một biểu thức với ba số đó. Dùng mỗi số một lần. Đặt một dấu $+$, $-$ hoặc $\times$ giữa hai số. Bạn có thể dùng cùng một dấu hai lần, và bạn có thể dùng dấu ngoặc.
3. Tìm giá trị của biểu thức. Nếu giá trị đó có trên bàn chơi và còn trống, hãy đặt quân cờ của bạn lên đó.
4. Bạn của bạn kiểm tra giá trị của bạn theo thứ tự thực hiện phép tính. Nếu sai, hãy lấy quân cờ của bạn lại.
5. Người chơi đầu tiên có 4 quân cờ thẳng hàng, theo hàng ngang, theo cột dọc hoặc theo đường chéo, sẽ thắng.

Ví dụ, các con xúc xắc trong @fig:s4-ord-game hiện 2, 3 và 5. Bạn có thể tạo ra $(2 + 3) \times 5 = 25$, $2 + 3 \times 5 = 17$, $2 \times 3 + 5 = 11$, $2 \times (3 + 5) = 16$, $3 \times 5 - 2 = 13$ hoặc $2 \times 5 - 3 = 7$. Hãy chọn số giúp bạn nhiều nhất, hoặc một số chặn hàng của bạn mình.

::: check chk:ord-calculators
1. Một máy tính đơn giản nhận các phím 4, $+$, 6, $\times$, 2 và $=$. Nó hiện số nào? Giá trị của $4 + 6 \times 2$ là bao nhiêu?
2. Bạn có thể bấm các phím của một máy tính đơn giản theo thứ tự nào để tính $9 + 4 \times 7$?
3. Các con xúc xắc hiện 1, 4 và 6. Hãy viết một biểu thức có giá trị 25 và một biểu thức có giá trị 10.
:::
