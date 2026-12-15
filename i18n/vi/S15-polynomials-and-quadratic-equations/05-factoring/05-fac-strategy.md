---
title: "Một kế hoạch phân tích thành nhân tử"
source: content/S15-polynomials-and-quadratic-equations/05-factoring/05-fac-strategy.md
source_hash: "a1dcb807"
translator: agent
reviewed_by: ""
---

Phân tích $2x^3 - 18x$ thành nhân tử. Một học sinh thấy nhân tử chung $2x$ và viết $2x\left(x^2 - 9\right)$. Đã xong chưa? Chưa: biểu thức trong ngoặc là một hiệu hai bình phương, nên
$$ 2x^3 - 18x = 2x(x + 3)(x - 3). $$
Bây giờ không nhân tử nào có thể tách tiếp được nữa. Một phép phân tích chỉ xong khi mỗi nhân tử đã được kiểm tra lại.

::: definition def:fac-complete (Phân tích hoàn toàn)
Một đa thức có hệ số nguyên được **phân tích hoàn toàn** khi nó được viết thành tích của một số nguyên và các đa thức có hệ số nguyên, với hai điều kiện. Các hệ số của mỗi nhân tử đa thức không có ước chung lớn hơn 1. Không nhân tử đa thức nào là tích của hai đa thức có bậc thấp hơn với hệ số nguyên.
:::

Vậy $2x\left(x^2 - 9\right)$ chưa được phân tích hoàn toàn, vì $x^2 - 9 = (x + 3)(x - 3)$. Tích $2x(x + 3)(x - 3)$ được phân tích hoàn toàn: một nhân tử bậc 1 không thể tách thành các nhân tử có bậc thấp hơn. Nhân tử là số 2 được đặt ra ngoài; việc phân tích các số thành thừa số nguyên tố là một câu hỏi khác.

## Kế hoạch

Kế hoạch trong @fig:fac-plan sắp xếp các phương pháp của chương này theo thứ tự.

1. Đặt nhân tử chung lớn nhất của mọi hạng tử ra ngoài. Nếu hệ số cao nhất âm, hãy đặt một nhân tử âm ra ngoài.
2. Đếm các hạng tử trong ngoặc. Hai hạng tử: thử hiệu hai bình phương và tổng hoặc hiệu hai lập phương. Ba hạng tử: thử tam thức chính phương, sau đó quy tắc tổng và tích, hoặc tách hạng tử ở giữa. Bốn hạng tử: thử nhóm hạng tử.
3. Xem lại mỗi nhân tử mới, và quay lại bước 2 với nhân tử đó.
4. Kiểm tra bằng khai triển.

::: figure fig:fac-plan {fig=s15-fac-plan width=1}
Một kế hoạch phân tích thành nhân tử. Trước hết đặt nhân tử chung ra ngoài. Sau đó số hạng tử chọn phương pháp: hai hạng tử, ba hạng tử, hoặc bốn hạng tử. Mỗi nhân tử mới quay lại kế hoạch, và đáp số được kiểm tra bằng khai triển.
:::

::: example ex:fac-plan
(a) $3x^3 - 3x^2 - 18x = 3x\left(x^2 - x - 6\right) = 3x(x - 3)(x + 2)$. Bước 1 đặt $3x$ ra ngoài; biểu thức trong ngoặc có ba hạng tử, và cặp $-3$, $2$ có tích $-6$ và tổng $-1$.

(b) $x^4 - 13x^2 + 36$. Với $t = x^2$, nó là $t^2 - 13t + 36 = (t - 4)(t - 9)$. Vậy $x^4 - 13x^2 + 36 = \left(x^2 - 4\right)\left(x^2 - 9\right) = (x - 2)(x + 2)(x - 3)(x + 3)$.

(c) $x^3 - x^2 - 4x + 4 = x^2(x - 1) - 4(x - 1) = (x - 1)\left(x^2 - 4\right) = (x - 1)(x - 2)(x + 2)$. Nhóm hạng tử cho một hiệu hai bình phương, và bước 3 tìm ra nó.

(d) $-4a^2 + 24ab - 36b^2 = -4\left(a^2 - 6ab + 9b^2\right) = -4(a - 3b)^2$.

(e) $x^6 - 64$. Là một hiệu hai bình phương, $\left(x^3 - 8\right)\left(x^3 + 8\right)$, và sau đó là hai lập phương:
$$ x^6 - 64 = (x - 2)\left(x^2 + 2x + 4\right)(x + 2)\left(x^2 - 2x + 4\right). $$
:::

Ở (e), ta bắt đầu bằng các bình phương. Ta cũng có thể bắt đầu bằng các lập phương: $x^6 - 64 = \left(x^2\right)^3 - 4^3 = \left(x^2 - 4\right)\left(x^4 + 4x^2 + 16\right)$. Tích này đúng, nhưng chưa hoàn toàn: ngoặc thứ hai tách được thành $\left(x^2 + 2x + 4\right)\left(x^2 - 2x + 4\right)$, điều này khó nhận ra. Vậy khi cả hai quy tắc đều dùng được, hãy dùng hiệu hai bình phương trước.

::: pitfall pit:fac-not-complete
Một đáp số như $\left(x^2 - 1\right)\left(x^2 + 4\right)$ cho $x^4 + 3x^2 - 4$ là một tích đúng, nhưng chưa hoàn toàn: $x^2 - 1 = (x - 1)(x + 1)$. Hãy xem lại mọi nhân tử trước khi dừng.
:::

## Các tam thức không phân tích được

Làm thế nào để biết một tam thức không phân tích được? Một lần tìm không thành công không phải là một chứng minh, trừ khi việc tìm bao quát mọi trường hợp. Với các số nguyên, số trường hợp là hữu hạn.

::: proposition prop:fac-no-integer-factors
Không có các số nguyên $p$ và $q$ sao cho $x^2 + x + 1 = (x + p)(x + q)$ với mọi $x$.
:::

::: proof
Giả sử có các số nguyên $p$ và $q$ như vậy. Theo @prop:fac-monic, $p + q = 1$ và $pq = 1$. Các số nguyên duy nhất có tích 1 là $p = q = 1$ và $p = q = -1$. Tổng của chúng là $2$ và $-2$, và không tổng nào bằng 1. Điều này mâu thuẫn với $p + q = 1$, nên $p$ và $q$ không tồn tại.
:::

@fig:fac-fail biểu diễn cùng sự kiện đó bằng các tấm. Chỉ có một dải $x$, nên nó chỉ có thể nằm dọc theo một cạnh của hình vuông.

::: figure fig:fac-fail {fig=s15-fac-fail width=0.9}
Hai lần thử xếp các tấm của $x^2 + x + 1$ thành một hình chữ nhật. (a) Hình vuông và dải tạo thành một hình chữ nhật $x$ nhân $x + 1$, và hình vuông đơn vị bị thừa ra. (b) Với hình vuông đơn vị ở góc, thiếu một dải thứ hai (nét đứt): đó sẽ là các tấm của $(x + 1)^2 = x^2 + 2x + 1$.
:::

Theo @prop:fac-split-converse, điều tương tự đúng cho mọi cách phân tích $(px + q)(rx + s)$ với các số nguyên: việc tìm trong các cặp có tích $ac$ là hữu hạn. Thật ra $x^2 + x + 1$ không có nhân tử $x - r$ nào với bất kì số $r$ nào, kể cả một phân số hay một căn thức. Một nhân tử như vậy sẽ làm giá trị bằng 0 tại $x = r$. Nhưng khai triển cho $x^2 + x + 1 = \left(x + \frac{1}{2}\right)^2 + \frac{3}{4}$, và một bình phương không bao giờ âm, nên giá trị luôn ít nhất bằng $\frac{3}{4}$. Chương 7 chỉ ra cách tìm một dạng như vậy, và Chương 8 đưa ra một phép thử cho mọi tam thức.

Thế nào là đã phân tích được phụ thuộc vào các số mà ta cho phép. Với các số nguyên, $x^2 - 2$ không phân tích được: các cặp có tích $-2$ là $1, -2$ và $-1, 2$, với tổng $-1$ và $1$, không phải 0. Với các căn thức thì nó phân tích được: $x^2 - 2 = \left(x + \sqrt{2}\right)\left(x - \sqrt{2}\right)$. Trong chương này, “phân tích thành nhân tử” có nghĩa là “phân tích thành nhân tử với các số nguyên”, trừ khi ta nói khác.

## Sử dụng phân tích thành nhân tử

Một tích dễ đọc hơn một tổng. Đây là ba cách dùng sẽ quay lại ở các chương sau.

::: example ex:fac-uses
(a) Phân thức. Với $x \ne 3$ và $x \ne -3$,
$$ \frac{x^2 - 5x + 6}{x^2 - 9} = \frac{(x - 2)(x - 3)}{(x + 3)(x - 3)} = \frac{x - 2}{x + 3}. $$
Ta chỉ được giản ước $x - 3$ ở những chỗ nó khác 0.

(b) Giá trị. $x^2 + 5x + 6 = (x + 2)(x + 3)$ bằng 0 tại $x = -2$ và tại $x = -3$. Chương 6 chỉ ra rằng không có $x$ nào khác như vậy.

(c) Dấu. $x^2 - 4 = (x + 2)(x - 2)$ âm khi và chỉ khi hai nhân tử trái dấu, tức là khi $-2 < x < 2$.
:::

::: check chk:fac-strategy
1. Phân tích hoàn toàn: $5x^3 - 20x$, $2x^3 + 4x^2 - 30x$ và $x^4 - 1$.
2. Phân tích hoàn toàn: $x^3 + 2x^2 - 9x - 18$.
3. Một học sinh phân tích $x^4 - 16$ thành $\left(x^2 - 4\right)\left(x^2 + 4\right)$. Đáp số đó đã hoàn toàn chưa?
4. Chứng minh rằng $x^2 + 5$ không phân tích được thành $(x + p)(x + q)$ với các số nguyên $p$ và $q$.
:::
