---
title: "Trục số về cả hai phía"
source: content/S10-integers-and-rational-numbers/01-below-zero/02-the-line-both-ways.md
source_hash: "060b0ed8"
translator: agent
reviewed_by: ""
---

Nhiệt kế là một trục số đứng thẳng. Các trục số trong những cuốn sách trước nằm ngang, và chúng bắt đầu từ 0. Trên một trục số nằm ngang, các [[negative-number|số âm]] nằm ở đâu? Và ta được những số nào nếu đếm từng bước 1 theo cả hai hướng từ 0?

## Ảnh qua gương của nửa trục số

@fig:bz-line-build cho thấy cách dựng trục số đầy đủ. Bắt đầu với trục số mà bạn đã biết (a). Nó bắt đầu từ 0, và các số 1, 2, 3, ... nằm ở bên phải, cách nhau một đơn vị. Bây giờ đặt một tấm gương tại 0 (b). Mỗi vạch bên phải có một ảnh ở bên trái, cách 0 cùng một khoảng. Ảnh của 1 là $-1$, ảnh của 2 là $-2$, và cứ thế tiếp tục. Kết quả (c) là một đường thẳng kéo dài mãi về cả hai hướng.

::: figure fig:bz-line-build {fig=s10-bz-line-build width=1}
Trục số có hai phía. (a) Nửa trục số của những cuốn sách trước, từ 0 sang phải. (b) Mỗi vạch được chép sang bên trái của 0, cách 0 cùng một khoảng: 1 sang $-1$, 2 sang $-2$ và 3 sang $-3$. (c) Trục số đầy đủ, ở đây từ $-6$ đến $6$. Phần tô màu đánh dấu phía âm.
:::

Như vậy trục số có hai phía. Các số dương nằm bên phải 0, và các số âm nằm bên trái. Số 0 là điểm ở giữa, nơi đặt tấm gương. Hình này chính là nhiệt kế của @fig:bz-opening được đặt nằm ngang, với phía trên trở thành phía bên phải.

Bạn hãy đọc phía âm của trục số thật cẩn thận. Từ 0 sang trái, các vạch là $-1$, $-2$, $-3$, và cứ thế tiếp tục. Từ trái sang phải, các vạch là $\dots, -3, -2, -1, 0, 1, 2, 3, \dots$. Mỗi bước sang phải đi một đơn vị về phía dương.

::: definition def:bz-integer (Số nguyên) {lean="none: school language for the whole numbers and their negatives on the line; Lean's integers are the type Int"}
Các **số nguyên** là các số tự nhiên $0, 1, 2, 3, \dots$ và các số âm $-1, -2, -3, \dots$. Trên trục số, chúng là những điểm mà bạn đi tới từ 0 bằng các bước trọn vẹn, mỗi bước một đơn vị, sang phải hoặc sang trái.
:::

Các số nguyên dương là $1, 2, 3, \dots$, và các số nguyên âm là $-1, -2, -3, \dots$. Số 0 cũng là một số nguyên, và nó không phải số dương cũng không phải số âm. @fig:bz-integers cho thấy các số nguyên từ $-8$ đến $8$ dưới dạng các chấm.

::: figure fig:bz-integers {fig=s10-bz-integers width=1}
Các số nguyên từ $-8$ đến $8$ là các chấm tại những bước trọn vẹn. Các vòng tròn tại $-2.5$, $\tfrac{1}{2}$ và $3.75$ đánh dấu những số không phải số nguyên: chúng nằm giữa hai chấm.
:::

::: example ex:bz-integers (Số nguyên và số không nguyên)
Các số $-7$, $0$, $15$ và $-100$ là số nguyên. Số $-2.5$ không phải số nguyên: nó nằm chính giữa $-3$ và $-2$. Số $\tfrac{1}{2}$ không phải số nguyên, và $3.75$ cũng không phải. Dấu âm không làm cho một số trở thành số nguyên, và cũng không ngăn một số là số nguyên.
:::

::: example ex:bz-not-integer (Một phản ví dụ)
Leo nói: "$-\tfrac{8}{4}$ không phải số nguyên, vì nó là một phân số." Nhưng $\tfrac{8}{4} = 2$, nên $-\tfrac{8}{4} = -2$, là một số nguyên. Một số là số nguyên là do vị trí của nó trên trục số, chứ không phải do cách ta viết nó.
:::

## Đếm sang phải

Ở phía bên phải, một bước một đơn vị sang phải đưa 3 tới 4: số lớn thêm một. Ở phía bên trái, một bước sang phải đưa $-4$ tới $-3$. Các số âm tiến gần 0 hơn khi bạn đi sang phải. Tấm gương cho ta quy tắc.

::: proposition prop:bz-next (Số nguyên kế tiếp bên phải)
Cho $n$ là một số tự nhiên lớn hơn 1. Số nguyên ở bên phải $-n$ một bước là $-(n - 1)$, số âm có ít hơn một đơn vị. Số nguyên ở bên phải $-1$ một bước là $0$.
:::

::: proof
Điểm $-n$ là ảnh qua gương của $n$, nằm bên trái 0 và cách 0 là $n$ đơn vị. Một bước sang phải đưa nó lại gần 0 thêm một đơn vị, nên bây giờ nó nằm bên trái 0 và cách 0 là $n - 1$ đơn vị. Điểm nằm bên trái 0 và cách 0 là $n - 1$ đơn vị là ảnh qua gương của $n - 1$, tức là $-(n - 1)$. Khi $n = 1$, điểm $-1$ cách 0 một đơn vị, và một bước sang phải đi tới chính 0.
:::

Như vậy các số nguyên ở bên phải $-5$ là $-4, -3, -2, -1, 0, 1, 2, \dots$, mỗi số ở sau số đứng trước nó một bước. Cùng hình ảnh này dùng được cho mọi số, không chỉ cho số nguyên. Số $-2.5$ nằm bên trái 0 và cách 0 là 2.5 đơn vị, nên nó nằm chính giữa $-3$ và $-2$.

::: example ex:bz-place (Đặt một số lên trục số)
Bạn hãy đặt $-1.5$ và $-\tfrac{1}{2}$ lên trục số.

Bước 1. Dùng dấu để chọn phía. Cả hai số đều là số âm, nên chúng nằm bên trái 0.

Bước 2. Đếm số đơn vị trọn vẹn từ 0. Số $-1.5$ cách 0 một đơn vị trọn vẹn và một nửa đơn vị. Vì vậy nó nằm giữa $-1$ và $-2$.

Bước 3. Đặt phần lẻ của đơn vị. Điểm chính giữa $-1$ và $-2$ là $-1.5$. Số $-\tfrac{1}{2}$ cách 0 nửa đơn vị, nên nó nằm chính giữa 0 và $-1$. @fig:bz-halves trong mục sau cho thấy cả hai điểm này.
:::

::: pitfall pit:bz-wrong-half (Đếm từ 0, đừng đếm từ bên trái)
Leo đặt $-2.5$ vào giữa $-2$ và $-1$, vì “2.5 đứng sau 2”. Ở phía âm, khoảng cách tới 0 tăng dần khi bạn đi sang trái. Số $-2.5$ cách 0 là 2.5 đơn vị, nên nó xa 0 hơn $-2$. Nó nằm giữa $-3$ và $-2$. Bạn hãy luôn đếm từ 0, rồi đi theo hướng mà dấu chỉ cho bạn.
:::

::: check chk:bz-the-line-both-ways
1. Vẽ một trục số từ $-6$ đến $6$, và đánh dấu các số nguyên $-5$, $-1$, $0$ và $4$ trên đó.
2. Trong các số sau, số nào là số nguyên: $-9$, $4.5$, $-\tfrac{6}{3}$, $0$, $-0.1$?
3. Số nguyên nào ở bên phải $-10$ một bước? Số nguyên nào ở bên trái $-10$ một bước?
4. Số $-3.7$ nằm giữa hai số nguyên nào?
:::
