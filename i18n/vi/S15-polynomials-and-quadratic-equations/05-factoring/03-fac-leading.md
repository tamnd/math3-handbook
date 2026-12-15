---
title: "Khi hệ số cao nhất khác 1"
source: content/S15-polynomials-and-quadratic-equations/05-factoring/03-fac-leading.md
source_hash: "4b5ff1d1"
translator: agent
reviewed_by: ""
---

Bây giờ hãy lấy hai tấm hình vuông $x^2$, bảy dải $x$ và ba hình vuông đơn vị: đa thức $2x^2 + 7x + 3$. Sau vài lần thử, chúng ghép vừa một hình chữ nhật có các cạnh $2x + 1$ và $x + 3$ (@fig:fac-tiles-two). Vậy $2x^2 + 7x + 3 = (2x + 1)(x + 3)$. Làm thế nào để tìm ra điều này mà không cần các tấm?

::: figure fig:fac-tiles-two {fig=s15-fac-tiles-two width=0.6}
Các tấm của $2x^2 + 7x + 3$ trong một hình chữ nhật. Hai hình vuông $x^2$ đặt chồng lên nhau, với một dải nằm phía trên chúng. Sáu dải và ba hình vuông đơn vị lấp đầy phần còn lại. Các cạnh là $2x + 1$ và $x + 3$.
:::

## Đặt nhân tử chung là số ra ngoài trước

Nếu mọi hệ số có một nhân tử chung, hãy đặt nó ra ngoài trước. Khi đó biểu thức trong ngoặc có thể có hệ số cao nhất bằng 1:
$$ 3x^2 + 6x - 24 = 3\left(x^2 + 2x - 8\right) = 3(x + 4)(x - 2). $$
Tương tự, một hệ số cao nhất âm trở thành dương khi ta đặt $-1$ ra ngoài:
$$ -x^2 + x + 6 = -\left(x^2 - x - 6\right) = -(x - 3)(x + 2). $$
Nhưng $2x^2 + 7x + 3$ không có nhân tử chung, và ta cần một phương pháp mới.

## Tách hạng tử ở giữa

Hãy xem khai triển của đáp số, và giữ hai hạng tử ở giữa tách riêng:
$$ (2x + 1)(x + 3) = 2x^2 + 6x + x + 3. $$
Hạng tử ở giữa $7x$ được tách thành $6x$ và $x$. Các hệ số $6$ và $1$ có tổng $b = 7$, và tích $6 = 2 \cdot 3 = ac$. Khi hạng tử ở giữa đã được tách, cách nhóm hạng tử hoàn tất công việc:
$$ 2x^2 + 6x + x + 3 = 2x(x + 3) + (x + 3) = (x + 3)(2x + 1). $$

::: definition def:fac-split (Tách hạng tử ở giữa)
**Tách hạng tử ở giữa** là phương pháp phân tích $ax^2 + bx + c$ thành nhân tử theo ba bước. Trước hết, tìm hai số $m$ và $n$ sao cho $m + n = b$ và $mn = ac$. Sau đó viết $bx$ thành $mx + nx$. Sau đó phân tích $ax^2 + mx + nx + c$ thành nhân tử bằng cách nhóm hạng tử.
:::

Khi $a = 1$, phương pháp này chính là quy tắc của Mục 2: ta cần $m + n = b$ và $mn = c$. Nhiều sách gọi nó là *phương pháp ac*, theo tích $ac$. @fig:fac-split-grid biểu diễn phép tách bằng một bảng gồm bốn ô, như ở Chương 3.

::: figure fig:fac-split-grid {fig=s15-fac-split-grid width=0.75}
Bảng của $6x^2 + 7x - 3$ sau phép tách $7x = 9x - 2x$. Các ô $6x^2$, $9x$, $-2x$ và $-3$ lấp đầy một bảng gồm hai hàng và hai cột. Các nhân tử chung của các hàng và của các cột, $3x$, $-1$ và $2x$, $3$, cho các cạnh $3x - 1$ và $2x + 3$.
:::

::: example ex:fac-split
Phân tích $6x^2 + 7x - 3$ thành nhân tử.

Bước 1. $ac = 6 \cdot (-3) = -18$. Ta cần một cặp có tích $-18$ và tổng 7. Các cặp $(18, -1)$, $(9, -2)$, $(6, -3)$ có tổng 17, 7 và 3. Vậy $m = 9$ và $n = -2$.

Bước 2. $6x^2 + 7x - 3 = 6x^2 + 9x - 2x - 3$.

Bước 3. $6x^2 + 9x - 2x - 3 = 3x(2x + 3) - (2x + 3) = (2x + 3)(3x - 1)$.

Kiểm tra: $(2x + 3)(3x - 1) = 6x^2 - 2x + 9x - 3 = 6x^2 + 7x - 3$.
:::

Thứ tự của $m$ và $n$ không quan trọng. Với $6x^2 - 2x + 9x - 3$, ta được $2x(3x - 1) + 3(3x - 1) = (3x - 1)(2x + 3)$, cũng là tích đó.

## Vì sao phương pháp này đúng

Còn lại hai câu hỏi. Cách nhóm hạng tử có luôn thành công sau phép tách không? Và nếu có một cách phân tích với các số nguyên, thì việc tìm $m$ và $n$ có luôn tìm được một cặp không? Cả hai câu trả lời đều là có.

::: proposition prop:fac-split
Cho $a \ne 0$, và cho $m + n = b$ và $mn = ac$. Khi đó
$$ a\left(ax^2 + bx + c\right) = (ax + m)(ax + n). $$
:::

::: proof
| Bước | Lí do |
|---|---|
| $a\left(ax^2 + bx + c\right) = a^2x^2 + abx + ac$ | tính chất phân phối |
| $= a^2x^2 + (m + n)ax + mn$ | $b = m + n$ và $ac = mn$ |
| $= a^2x^2 + max + nax + mn$ | tính chất phân phối |
| $= (ax + m)(ax + n)$ | khai triển của tích |
:::

Vậy $ax^2 + bx + c = \frac{1}{a}(ax + m)(ax + n)$. Trong @ex:fac-split, $6\left(6x^2 + 7x - 3\right) = (6x + 9)(6x - 2) = 3(2x + 3) \cdot 2(3x - 1)$, và thừa số $3 \cdot 2 = 6$ được giản ước. Cách nhóm hạng tử thực hiện cùng phép giản ước đó từng bước một.

::: proposition prop:fac-split-converse
Cho $ax^2 + bx + c = (px + q)(rx + s)$ với các số nguyên $p$, $q$, $r$ và $s$. Khi đó các số nguyên $m = ps$ và $n = qr$ thỏa mãn $m + n = b$ và $mn = ac$.
:::

::: proof
Khai triển là $(px + q)(rx + s) = prx^2 + (ps + qr)x + qs$. Vậy $ax^2 + bx + c = prx^2 + (ps + qr)x + qs$ với mọi $x$. Giá trị tại $x = 0$ cho $c = qs$. Các giá trị tại $x = 1$ và $x = -1$ cho $a + b = pr + (ps + qr)$ và $a - b = pr - (ps + qr)$. Cộng hai đẳng thức này rồi chia cho 2: $a = pr$. Khi đó $b = ps + qr$. Vậy $m + n = ps + qr = b$, và $mn = ps \cdot qr = (pr)(qs) = ac$.
:::

Vậy nếu $ax^2 + bx + c$ phân tích được với các số nguyên, thì có một cặp $m$, $n$ trong số hữu hạn các cặp có tích $ac$. Nếu không cặp nào trong danh sách có tổng $b$, thì tam thức không phân tích được với các số nguyên.

::: example ex:fac-split-two
(a) $2x^2 - 5x - 12$. Ở đây $ac = -24$, và cặp $-8$, $3$ có tổng $-5$. Vậy $2x^2 - 8x + 3x - 12 = 2x(x - 4) + 3(x - 4) = (x - 4)(2x + 3)$.

(b) $4x^2 - 4x - 15$. Ở đây $ac = -60$, và cặp $-10$, $6$ có tổng $-4$. Vậy $4x^2 - 10x + 6x - 15 = 2x(2x - 5) + 3(2x - 5) = (2x - 5)(2x + 3)$.

(c) $3x^2 + 4x + 2$. Ở đây $ac = 6$, và các cặp số dương $(1, 6)$, $(2, 3)$ có tổng 7 và 5. Không cặp nào có tổng 4, nên theo @prop:fac-split-converse tam thức không phân tích được với các số nguyên.
:::

::: pitfall pit:fac-split-ac
Cặp số phải có tích $ac$, không phải $c$. Với $2x^2 + 7x + 3$, các cặp có tích $c = 3$ là $1$, $3$ và $-1$, $-3$, và không cặp nào có tổng 7. Tích đúng là $ac = 6$, với cặp $1$, $6$.
:::

## Đoán và kiểm tra

Với các hệ số nhỏ, bạn cũng có thể đoán trực tiếp các biểu thức trong ngoặc $(px + q)(rx + s)$. Tích $pr$ phải bằng $a$ và tích $qs$ phải bằng $c$. Hãy thử lần lượt từng lựa chọn, và mỗi lần khai triển hạng tử ở giữa $(ps + qr)x$. Với $3x^2 + 10x + 8$: với $(3x + q)(x + s)$ và $qs = 8$, lựa chọn $q = 4$, $s = 2$ cho hạng tử ở giữa $6x + 4x = 10x$. Vậy $3x^2 + 10x + 8 = (3x + 4)(x + 2)$. Cách này nhanh khi $a$ và $c$ có ít ước, còn tách hạng tử ở giữa thì an toàn hơn khi chúng có nhiều ước.

::: check chk:fac-leading
1. Phân tích $2x^2 + 11x + 5$ và $3x^2 - 10x + 8$ thành nhân tử bằng cách tách hạng tử ở giữa.
2. Phân tích $6x^2 + x - 2$ thành nhân tử.
3. Phân tích $-2x^2 + 8x + 10$ thành nhân tử.
4. Chỉ ra rằng $2x^2 + 3x + 4$ không phân tích được với các số nguyên.
:::
