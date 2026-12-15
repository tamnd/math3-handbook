---
title: "Phép trừ hỏi điều gì"
source: content/S10-integers-and-rational-numbers/04-subtracting-integers/01-what-subtraction-asks.md
source_hash: "83e2540f"
translator: agent
reviewed_by: ""
---

$7 - 3$ bằng bao nhiêu? Bạn biết đáp số là 4, nhưng vì sao? Một lý do là $3 + 4 = 7$. Hiệu $7 - 3$ là số mà bạn cộng vào 3 để được 7. Trong những cuốn sách trước, bạn đã dùng ý này để kiểm tra một phép trừ bằng một phép cộng. Trong mục này, nó trở thành ý nghĩa của phép trừ, cho mọi số.

## Số hạng còn thiếu

Với số tự nhiên, một số phép trừ không có đáp số. Không có số tự nhiên nào mà bạn cộng vào 5 để được 2. Nhưng bây giờ ta có số âm. Nếu bạn cộng $-3$ vào 5, bạn được $5 + (-3) = 2$. Vậy câu hỏi “mình phải cộng bao nhiêu vào 5 để được 2?” có câu trả lời, và câu trả lời là $-3$.

::: definition def:isb-difference (Hiệu) {lean="none: the school meaning of a - b as the missing addend; Mathlib defines subtraction on Int and Rat directly"}
Với hai số $a$ và $b$, hiệu $a - b$ là số mà bạn cộng vào $b$ để được $a$. Vậy $b + (a - b) = a$.
:::

Ví dụ, $7 - 3 = 4$ vì $3 + 4 = 7$, và $2 - 5 = -3$ vì $5 + (-3) = 2$.

## Phép trừ trên trục số

Ở Chương 3, tổng $b + c$ là một lần di chuyển: bắt đầu tại $b$ và di chuyển một đoạn $c$. Hiệu $a - b$ là lần di chuyển $c$ đưa bạn từ $b$ đến $a$. Để tìm nó, bạn đặt một chấm tại $b$ và một chấm tại $a$, rồi nhìn lần di chuyển từ chấm thứ nhất đến chấm thứ hai.

::: proposition prop:isb-move (Một hiệu là một lần di chuyển)
Hiệu $a - b$ là lần di chuyển từ $b$ đến $a$ trên trục số. Nó là số dương khi $a$ nằm bên phải $b$, là số âm khi $a$ nằm bên trái $b$, và bằng 0 khi $a = b$. Độ lớn của nó là số đơn vị từ $b$ đến $a$.
:::

::: proof
Theo định nghĩa, $b + (a - b) = a$. Nói bằng lời: bắt đầu tại $b$, di chuyển một đoạn $a - b$, và bạn đến $a$. Vậy $a - b$ là lần di chuyển từ $b$ đến $a$. Một lần di chuyển sang phải là một số dương, và một lần di chuyển sang trái là một [[negative-number|số âm]], như ở Chương 3. Một lần di chuyển kết thúc ở chỗ nó bắt đầu là 0.
:::

@fig:isb-missing cho thấy ba hiệu như ba lần di chuyển. Mỗi lần di chuyển bắt đầu tại một chấm rỗng, tại $b$, và kết thúc tại một chấm tô đầy, tại $a$.

::: figure fig:isb-missing {fig=s10-isb-missing width=1}
Một hiệu là một lần di chuyển. (a) $7 - 3$: lần di chuyển từ 3 đến 7 là $+4$. (b) $2 - 5$: lần di chuyển từ 5 đến 2 là $-3$. (c) $-1 - (-4)$: lần di chuyển từ $-4$ đến $-1$ là $+3$.
:::

::: example ex:isb-missing (Hiệu như những lần di chuyển)
1. $7 - 3 = 4$. Lần di chuyển từ 3 đến 7 đi 4 đơn vị sang phải. Kiểm tra: $3 + 4 = 7$.
2. $2 - 5 = -3$. Lần di chuyển từ 5 đến 2 đi 3 đơn vị sang trái. Kiểm tra: $5 + (-3) = 2$.
3. $-1 - (-4) = 3$. Lần di chuyển từ $-4$ đến $-1$ đi 3 đơn vị sang phải. Kiểm tra: $-4 + 3 = -1$.
4. $-6 - 2 = -8$. Lần di chuyển từ 2 đến $-6$ đi 2 đơn vị sang trái tới 0, và thêm 6 đơn vị nữa. Kiểm tra: $2 + (-8) = -6$.
:::

::: example ex:isb-missing-non (Một phản ví dụ)
Leo nói: “$2 - 5$ không có đáp số, vì không thể bớt 5 từ 2.” Với số tự nhiên, Leo đúng. Nhưng câu hỏi của phép trừ là “mình phải cộng bao nhiêu vào 5 để được 2?”, và với số nguyên câu hỏi này có câu trả lời. Câu trả lời là $-3$, vì $5 + (-3) = 2$. Với số nguyên, mọi phép trừ đều có đáp số.
:::

## Một cách làm bằng lần di chuyển

::: example ex:isb-move-method (Trừ bằng một lần di chuyển)
Tìm $-4 - 3$.

Bước 1. Số đứng sau dấu trừ là $b = 3$. Đặt một chấm rỗng tại 3. Đây là chỗ lần di chuyển bắt đầu.

Bước 2. Số thứ nhất là $a = -4$. Đặt một chấm tô đầy tại $-4$. Đây là chỗ lần di chuyển kết thúc.

Bước 3. Đếm số đơn vị từ 3 đến $-4$. Có 3 đơn vị từ 3 đến 0, và thêm 4 đơn vị từ 0 đến $-4$. Đó là 7 đơn vị, sang trái.

Bước 4. Một lần di chuyển 7 đơn vị sang trái là $-7$. Vậy $-4 - 3 = -7$.

Bước 5. Kiểm tra bằng một phép cộng: $3 + (-7) = -4$. Kết quả đúng.
:::

::: pitfall pit:isb-order (Lần di chuyển đi theo chiều nào?)
Hiệu $a - b$ là lần di chuyển từ $b$ đến $a$, từ số thứ hai đến số thứ nhất. Nó không phải là lần di chuyển từ $a$ đến $b$. Thứ tự là quan trọng: $2 - 5 = -3$, nhưng $5 - 2 = 3$. Nếu bạn không chắc, hãy kiểm tra bằng một phép cộng: $b + (a - b)$ phải bằng $a$.
:::

::: check chk:isb-what-subtraction-asks
1. Tìm mỗi hiệu bằng một lần di chuyển trên trục số: $6 - 9$, $-2 - 5$ và $-3 - (-8)$.
2. Bạn cộng số nào vào $-4$ để được 3? Viết câu hỏi thành một phép trừ.
3. Tìm $4 - 4$ và $-4 - (-4)$.
4. $9 - 12$ là số dương hay số âm? Giải thích bằng trục số, không cần tính.
:::
