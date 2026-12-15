---
title: "Trung bình cộng của các số có dấu"
source: content/S10-integers-and-rational-numbers/06-dividing-integers/04-mean-of-signed-numbers.md
source_hash: "1d5da363"
translator: agent
reviewed_by: ""
---

Ở một làng trên núi, nhiệt độ thấp nhất của năm ngày mùa đông là $-6$, $-2$, $1$, $-4$ và $-4$ độ. Trung bình cộng của các nhiệt độ này là bao nhiêu? Như trong những cuốn sách trước, hãy cộng các giá trị và chia cho số các giá trị. Tổng là
$$-6 + (-2) + 1 + (-4) + (-4) = -15.$$
Có 5 giá trị, nên trung bình cộng là $(-15) \div 5 = -3$ độ. @fig:idv-mean cho thấy năm giá trị và trung bình cộng trên trục số.

::: figure fig:idv-mean {fig=s10-idv-mean width=0.8}
Nhiệt độ thấp nhất của năm ngày. Hai ngày có nhiệt độ $-4$ độ. Trung bình cộng, $-3$, được đánh dấu ở dưới trục.
:::

Trung bình cộng của một dãy số là tổng các số chia cho số các số. Với các số có dấu, tổng có thể là số âm hoặc bằng 0. Vì vậy trung bình cộng cũng có thể là số âm hoặc bằng 0.

::: proposition prop:idv-mean-balance (Trung bình cộng làm cân bằng dãy số)
Cho $m$ là trung bình cộng của một dãy $n$ số. Lấy mỗi số trong dãy trừ đi $m$. Khi đó tổng các hiệu bằng 0.
:::

::: proof
Gọi tổng các số là $S$. Khi đó $m = S \div n$, nên $m \times n = S$. Tổng các hiệu là tổng các số trừ đi $m$ lấy $n$ lần. Đó là $S - n \times m = S - S = 0$.
:::

Với các nhiệt độ trên, các hiệu so với $-3$ là $-3$, $1$, $4$, $-1$ và $-1$. Tổng của chúng bằng 0. Các giá trị dưới trung bình cộng và các giá trị trên nó cân bằng nhau, như các vật nặng trên một chiếc bập bênh.

::: example ex:idv-mean (Trung bình cộng có số âm)
1. Trung bình cộng của $-2$, $-5$, $-3$ và $-6$ là $(-16) \div 4 = -4$.
2. Trung bình cộng của $-7$, $3$, $-1$ và $5$ là $0 \div 4 = 0$.
3. Mực nước một cái hồ thay đổi $3$, $-8$, $-1$ và $-2$ cm trong bốn tuần. Sự thay đổi trung bình là $(-8) \div 4 = -2$ cm mỗi tuần.
4. Trung bình cộng của $-1.5$, $-0.5$ và $0.5$ là $(-1.5) \div 3 = -0.5$.
:::

::: example ex:idv-mean-non (Một ví dụ sai)
Leo tìm trung bình cộng của $-6$, $-2$, $1$, $-4$ và $-4$. Bạn ấy bỏ dấu và cộng $6 + 2 + 1 + 4 + 4 = 17$. Rồi bạn ấy chia: $17 \div 5 = 3.4$. Nhưng những ngày đó lạnh, và bốn trong năm giá trị ở dưới 0. Trung bình cộng 3.4 độ không thể đúng. Dấu là một phần của số, và trung bình cộng đúng là $-3$.
:::

## Tìm một giá trị còn thiếu

::: example ex:idv-method-mean (Một nhiệt độ còn thiếu)
Trung bình cộng của nhiệt độ lúc 06:00 trong bốn ngày là $-2$ độ. Trong ba ngày, nhiệt độ là $-5$, $1$ và $-3$ độ. Tìm nhiệt độ của ngày thứ tư.

Bước 1. Tìm tổng mà trung bình cộng cần: $4 \times (-2) = -8$.

Bước 2. Cộng ba giá trị đã biết: $-5 + 1 + (-3) = -7$.

Bước 3. Giá trị thứ tư là hiệu: $-8 - (-7) = -8 + 7 = -1$. Nhiệt độ là $-1$ độ.

Bước 4. Kiểm tra: $-5 + 1 + (-3) + (-1) = -8$, và $(-8) \div 4 = -2$.
:::

::: pitfall pit:idv-zero-counts (Giá trị 0 vẫn được đếm)
Trung bình cộng của $-6$, $0$ và $3$ là $(-3) \div 3 = -1$, không phải $(-3) \div 2$. Một ngày có nhiệt độ 0 độ vẫn là một ngày. Hãy đếm mọi giá trị, kể cả các số 0, khi bạn chia.
:::

::: check chk:idv-mean-of-signed-numbers
1. Tìm trung bình cộng của $-8$, $-3$, $2$ và $-7$.
2. Tìm trung bình cộng của $4$, $-9$, $0$, $-2$ và $7$.
3. Trung bình cộng của ba số là $-5$. Hai trong ba số là $-9$ và $2$. Tìm số thứ ba.
4. Cho ba số khác nhau có trung bình cộng bằng 0.
:::
