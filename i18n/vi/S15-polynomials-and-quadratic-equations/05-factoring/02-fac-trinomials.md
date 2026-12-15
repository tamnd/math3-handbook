---
title: "Tam thức $x^2 + bx + c$"
source: content/S15-polynomials-and-quadratic-equations/05-factoring/02-fac-trinomials.md
source_hash: "7b463ada"
translator: agent
reviewed_by: ""
---

Ở phần mở đầu, ta đã tìm được $x^2 + 5x + 6 = (x + 2)(x + 3)$ bằng các tấm. Các tấm thì chậm, và chúng không dùng tốt với các số âm. Hãy tìm quy tắc ẩn sau chúng. Khai triển một tích của hai biểu thức trong ngoặc có dạng $x + p$:
$$ (x + p)(x + q) = x^2 + qx + px + pq = x^2 + (p + q)x + pq. $$
Hệ số của $x$ là tổng $p + q$, và hạng tử tự do là tích $pq$. Ở phần mở đầu, $2 + 3 = 5$ và $2 \cdot 3 = 6$.

::: definition def:fac-quadratic-trinomial (Tam thức bậc hai)
Một **tam thức bậc hai** là một đa thức bậc hai $ax^2 + bx + c$ với $a \ne 0$, được xem như một biểu thức theo ba hệ số $a$, $b$ và $c$ của nó. Trong mục này, hệ số cao nhất là $a = 1$.
:::

Tên gọi tam thức có nghĩa là ba hạng tử. Ta cũng dùng nó khi $b$ hoặc $c$ bằng 0, nhưng trường hợp đáng chú ý là khi có ba hạng tử.

## Quy tắc tổng và tích

::: proposition prop:fac-monic
Cho $b$, $c$, $p$ và $q$ là các số. Khi đó $x^2 + bx + c = (x + p)(x + q)$ với mọi số $x$ khi và chỉ khi $p + q = b$ và $pq = c$.
:::

::: proof
Trước hết, giả sử $p + q = b$ và $pq = c$. Khai triển ở trên cho $(x + p)(x + q) = x^2 + (p + q)x + pq = x^2 + bx + c$ với mọi $x$.

Bây giờ giả sử $x^2 + bx + c = (x + p)(x + q)$ với mọi $x$. Theo khai triển, $x^2 + bx + c = x^2 + (p + q)x + pq$ với mọi $x$. Thay $x = 0$: ta được $c = pq$. Sau đó trừ $x^2 + c$ khỏi hai vế, ta còn $bx = (p + q)x$ với mọi $x$. Thay $x = 1$: ta được $b = p + q$.
:::

Vậy để phân tích $x^2 + bx + c$ thành nhân tử, ta tìm hai số có tích $c$ và tổng $b$. Với các số nguyên, chỉ có ít cặp số có một tích cho trước, nên ta có thể liệt kê tất cả.

::: example ex:fac-list
Phân tích $x^2 + 7x + 12$ thành nhân tử.

Ta cần $pq = 12$ và $p + q = 7$. Cả hai số đều dương, vì tích và tổng của chúng đều dương. Liệt kê các cặp số có tích 12, và tổng của chúng:

| $p$ | $q$ | $p + q$ |
|---|---|---|
| 1 | 12 | 13 |
| 2 | 6 | 8 |
| 3 | 4 | 7 |

Cặp 3 và 4 có tổng 7. Vậy $x^2 + 7x + 12 = (x + 3)(x + 4)$. Kiểm tra: $(x + 3)(x + 4) = x^2 + 4x + 3x + 12 = x^2 + 7x + 12$.
:::

@fig:fac-pairs biểu diễn các cặp số bằng các hình chữ nhật gồm 12 hình vuông đơn vị. Mỗi hình chữ nhật cho một cặp, và nửa chu vi của hình chữ nhật là tổng. Tổng lớn nhất với hình chữ nhật dài và hẹp, và nhỏ nhất với hình chữ nhật gần hình vuông nhất.

::: figure fig:fac-pairs {fig=s15-fac-pairs width=0.9}
Ba hình chữ nhật có diện tích 12 với các cạnh là số tự nhiên: 1 nhân 12, 2 nhân 6 và 3 nhân 4. Tổng các cạnh là 13, 8 và 7. Chỉ hình cuối cùng phù hợp với $x^2 + 7x + 12$.
:::

## Dấu của $p$ và $q$

Khi $b$ hoặc $c$ âm, các dấu cho ta biết cần tìm ở đâu.

1. Nếu $c > 0$, thì $p$ và $q$ cùng dấu, vì tích của chúng dương. Dấu chung của chúng là dấu của $b = p + q$.
2. Nếu $c < 0$, thì $p$ và $q$ trái dấu. Số có giá trị tuyệt đối lớn hơn mang dấu của $b$.

@fig:fac-signs đưa bốn trường hợp vào một bảng.

::: figure fig:fac-signs {fig=s15-fac-signs width=0.75}
Dấu của $p$ và $q$ trong $x^2 + bx + c = (x + p)(x + q)$, đọc từ dấu của $b$ và $c$. Khi $c > 0$, cả hai số mang dấu của $b$. Khi $c < 0$, các dấu khác nhau, và số có giá trị tuyệt đối lớn hơn mang dấu của $b$.
:::

::: example ex:fac-signs
(a) $x^2 - 9x + 20$. Ở đây $c = 20 > 0$ và $b = -9 < 0$, nên cả hai số đều âm. Các cặp $(-1, -20)$, $(-2, -10)$, $(-4, -5)$ có tổng $-21$, $-12$, $-9$. Vậy $x^2 - 9x + 20 = (x - 4)(x - 5)$.

(b) $x^2 + 2x - 15$. Ở đây $c < 0$, nên các dấu khác nhau, và số lớn hơn là số dương. Cặp $5$ và $-3$ có tổng 2. Vậy $x^2 + 2x - 15 = (x + 5)(x - 3)$.

(c) $x^2 - x - 12$. Các dấu khác nhau, và số lớn hơn là số âm. Cặp $-4$ và $3$ có tổng $-1$. Vậy $x^2 - x - 12 = (x - 4)(x + 3)$.

(d) $a^2 - 5ab + 6b^2$. Hãy xem nó là một tam thức theo $a$ với các hệ số $-5b$ và $6b^2$. Ta cần tích $6b^2$ và tổng $-5b$: đó là cặp $-2b$ và $-3b$. Vậy $a^2 - 5ab + 6b^2 = (a - 2b)(a - 3b)$.
:::

::: pitfall pit:fac-sum-only
Một cặp có tích đúng nhưng tổng sai cho một đáp số sai. Với $x^2 + x - 12$, cặp $4$ và $-3$ có tổng $1$, nhưng cặp $-4$ và $3$ có tổng $-1$. Cả hai cặp đều có tích $-12$. Vậy $x^2 + x - 12 = (x + 4)(x - 3)$, còn $(x - 4)(x + 3)$ là sai. Luôn kiểm tra cả tổng và tích.
:::

## Một tam thức ẩn

Một số đa thức là tam thức theo một chữ mới. Trong $x^4 - 5x^2 + 4$, chỉ có các lũy thừa bậc chẵn của $x$. Đặt $t = x^2$: khi đó đa thức là $t^2 - 5t + 4 = (t - 1)(t - 4)$. Thay $x^2$ trở lại:
$$ x^4 - 5x^2 + 4 = \left(x^2 - 1\right)\left(x^2 - 4\right) = (x - 1)(x + 1)(x - 2)(x + 2). $$
Bước cuối dùng hiệu hai bình phương hai lần. Cũng ý tưởng đó phân tích được $(x + 1)^2 + 3(x + 1) + 2$: với $t = x + 1$, nó là $t^2 + 3t + 2 = (t + 1)(t + 2) = (x + 2)(x + 3)$.

## Khi không có cặp số nào

Không phải tam thức nào cũng phân tích được với các số nguyên. Với $x^2 + 3x + 5$, các cặp có tích 5 là $(1, 5)$ và $(-1, -5)$, với tổng 6 và $-6$. Không tổng nào bằng 3, nên không có các số nguyên $p$ và $q$. Danh sách là hữu hạn, nên đây là một chứng minh. Ở Mục 5, ta chứng minh điều tương tự cho $x^2 + x + 1$, và Chương 8 đưa ra một phép thử cho mọi tam thức.

::: check chk:fac-trinomials
1. Phân tích thành nhân tử $x^2 + 8x + 15$, $x^2 - 10x + 21$ và $x^2 + 4x - 21$.
2. Phân tích thành nhân tử $y^2 - y - 30$ và $x^2 - 7xy + 12y^2$.
3. Phân tích hoàn toàn $x^4 - 10x^2 + 9$.
4. Với những số nguyên $b$ nào thì $x^2 + bx + 6$ phân tích được với các số nguyên?
:::
