---
title: "Chọn một phương pháp"
source: content/S15-polynomials-and-quadratic-equations/08-quadratic-formula/04-qf-choosing.md
source_hash: "e4375b8f"
translator: agent
reviewed_by: ""
---

Công thức nghiệm giải được mọi phương trình bậc hai. Nhưng nó không phải lúc nào cũng là cách nhanh nhất. Với $x^2 - 9 = 0$, công thức cho $x = \frac{0 \pm \sqrt{36}}{2} = \pm 3$, sau một ít tính toán. Phương trình $x^2 = 9$ cho cùng đáp số chỉ trong một dòng. Một người giải giỏi trước hết nhìn vào phương trình, rồi mới chọn cách giải.

## Nhìn trước khi tính

Dưới đây là các câu hỏi cần đặt ra, theo thứ tự (@fig:qf-methods).

1. Có phải $b = 0$? Khi đó phương trình là $ax^2 + c = 0$, tức là $x^2 = -\frac{c}{a}$. Lấy căn bậc hai, như ở Chương 2.
2. Có phải $c = 0$? Khi đó phương trình là $ax^2 + bx = 0$, tức là $x(ax + b) = 0$. Các nghiệm là $0$ và $-\frac{b}{a}$.
3. Vế trái có phân tích nhanh thành nhân tử được không? Khi đó hãy dùng tính chất tích bằng không của Chương 6.
4. Có phải $b$ chẵn? Khi đó hãy dùng công thức thu gọn của Mục 3.
5. Trong mọi trường hợp khác, hãy dùng công thức nghiệm.

Trước khi bắt đầu, cũng hãy chia cho một ước chung của $a$, $b$ và $c$, và nhân với $-1$ nếu $a$ âm. Các số nhỏ hơn làm cho ta ít mắc lỗi hơn.

::: figure fig:qf-methods {fig=s15-qf-methods width=0.9}
Một kế hoạch để giải $ax^2 + bx + c = 0$. Mỗi câu hỏi dẫn tới một phương pháp nhanh hoặc tới câu hỏi tiếp theo. Công thức ở cuối dùng được trong mọi trường hợp.
:::

::: example ex:qf-choose
Giải mỗi phương trình sau bằng một phương pháp nhanh.

(a) $3x^2 - 27 = 0$. Ở đây $b = 0$. Vậy $x^2 = 9$, và $x = 3$ hoặc $x = -3$.

(b) $5x^2 + 7x = 0$. Ở đây $c = 0$. Vậy $x(5x + 7) = 0$, và $x = 0$ hoặc $x = -\frac{7}{5}$.

(c) $x^2 - x - 12 = 0$. Các số $-4$ và $3$ có tích $-12$ và tổng $-1$. Vậy $(x - 4)(x + 3) = 0$, và $x = 4$ hoặc $x = -3$.

(d) $x^2 + 10x + 7 = 0$. Ở đây $b = 10$ là số chẵn, với $b' = 5$. Vậy $D' = 25 - 7 = 18$, và $x = -5 \pm \sqrt{18} = -5 \pm 3\sqrt{2}$.

(e) $-4x^2 + 10x - 2 = 0$. Chia cho $-2$: $2x^2 - 5x + 1 = 0$. Bây giờ $D = 25 - 8 = 17$, và $x = \frac{5 \pm \sqrt{17}}{4}$.
:::

Trong (c), công thức cũng dùng được: $D = 1 + 48 = 49$ và $x = \frac{1 \pm 7}{2}$. Hai phương pháp cho cùng kết quả, đúng như phải thế. Phân tích thành nhân tử nhanh hơn, vì ta thấy ngay cặp số $-4$, $3$.

::: pitfall pit:qf-search-long
Việc tìm một cách phân tích thành nhân tử có thể mất nhiều thời gian. Nếu sau một vài lần thử mà không thấy cặp thừa số nào, hãy dừng lại và dùng công thức. Phần tiếp theo của mục này cho thấy biệt thức cho biết trước việc tìm kiếm có thể thành công hay không.
:::

## Khi nào các nghiệm là phân số?

Các nghiệm trong (c) là số nguyên, còn các nghiệm trong (d) và (e) có chứa căn bậc hai. Điều gì quyết định điều này? Với các phương trình có hệ số nguyên, câu trả lời lại là biệt thức.

Một số là *số hữu tỉ* nếu nó là một phân số $\frac{p}{q}$ của hai số nguyên với $q \ne 0$. Một *số chính phương* là bình phương của một số nguyên: $0, 1, 4, 9, 16, \dots$. Trước hết, ta cần một sự kiện về căn bậc hai. Đó là @exr:surd-whole-or-surd của Chương 2, và ở đây ta đưa ra một chứng minh ngắn.

::: lemma lem:qf-sqrt-rational
Cho $n \ge 0$ là một số nguyên. Nếu $\sqrt{n}$ là số hữu tỉ, thì $\sqrt{n}$ là một số nguyên, và $n$ là một số chính phương.
:::

::: proof
Giả sử rằng $\sqrt{n}$ là số hữu tỉ nhưng không phải là số nguyên. Trong mọi cách viết $\sqrt{n} = \frac{p}{q}$ với các số nguyên $p$ và $q > 0$, ta chọn một cách có mẫu số $q$ nhỏ nhất. Khi đó $p^2 = nq^2$, nên $p\sqrt{n} = \frac{p^2}{q} = nq$.

Cho $k$ là số nguyên với $k < \sqrt{n} < k + 1$. Số $k$ như vậy tồn tại, vì $\sqrt{n}$ không phải là số nguyên. Đặt $q' = p - kq$. Nó là một số nguyên, và $q' = q\left(\sqrt{n} - k\right)$, nên $0 < q' < q$.

Bây giờ $q'\sqrt{n} = p\sqrt{n} - kq\sqrt{n} = nq - kp$. Đây là một số nguyên; gọi nó là $p'$. Vậy $\sqrt{n} = \frac{p'}{q'}$ với mẫu số dương $q' < q$. Điều này mâu thuẫn với cách chọn $q$. Vậy $\sqrt{n}$ là một số nguyên $m$, và $n = m^2$ là một số chính phương.
:::

Ví dụ, $\sqrt{2}$, $\sqrt{17}$ và $\sqrt{18}$ không phải là số hữu tỉ, vì 2, 17 và 18 không phải là số chính phương. Chương 2 đã chứng minh điều này cho $\sqrt{2}$ theo một cách khác (@thm:surd-root2).

::: proposition prop:qf-rational-roots (Nghiệm hữu tỉ)
Cho $a$, $b$ và $c$ là các số nguyên với $a \ne 0$, và cho $D = b^2 - 4ac \ge 0$. Khi đó các nghiệm của $ax^2 + bx + c = 0$ là số hữu tỉ khi và chỉ khi $D$ là một số chính phương.
:::

::: proof
Nếu $D = m^2$ với một số nguyên $m \ge 0$, thì $\sqrt{D} = m$, và các nghiệm $\frac{-b \pm m}{2a}$ là phân số của các số nguyên. Vậy chúng là số hữu tỉ.

Ngược lại, cho $r = \frac{-b + \sqrt{D}}{2a}$ là số hữu tỉ. Khi đó $\sqrt{D} = 2ar + b$ là số hữu tỉ, vì nó là tích và tổng của các số hữu tỉ. Theo @lem:qf-sqrt-rational, $D$ là một số chính phương. Lập luận tương tự dùng được cho nghiệm kia, với $\sqrt{D} = -(2ar + b)$.
:::

::: example ex:qf-rational
(a) $6x^2 - x - 2 = 0$. $D = 1 + 48 = 49 = 7^2$. Các nghiệm là số hữu tỉ: $x = \frac{1 \pm 7}{12}$, nên $x = \frac{2}{3}$ hoặc $x = -\frac{1}{2}$.

(b) $2x^2 + 3x - 1 = 0$. $D = 9 + 8 = 17$, không phải là số chính phương. Các nghiệm $\frac{-3 \pm \sqrt{17}}{4}$ không phải là số hữu tỉ.

(c) $x^2 - 6x + 9 = 0$. $D = 0 = 0^2$. Nghiệm kép 3 là số hữu tỉ.
:::

## Phép thử cho việc phân tích thành nhân tử

Chương 5 tìm hai số nguyên $m$ và $n$ với $m + n = b$ và $mn = ac$. Khi chúng tồn tại, ta tách được hạng tử ở giữa của tam thức và phân tích nó thành nhân tử. Biệt thức cho biết trước việc tìm kiếm có thể thành công hay không.

::: proposition prop:qf-split-test (Biệt thức và phép tách)
Cho $a$, $b$ và $c$ là các số nguyên với $a \ne 0$. Có các số nguyên $m$ và $n$ với $m + n = b$ và $mn = ac$ khi và chỉ khi $D = b^2 - 4ac$ là một số chính phương.
:::

::: proof
Giả sử rằng $m + n = b$ và $mn = ac$. Khi đó
$$ D = b^2 - 4ac = (m + n)^2 - 4mn = m^2 - 2mn + n^2 = (m - n)^2. $$
Vậy $D$ là một số chính phương.

Ngược lại, cho $D = d^2$ với một số nguyên $d \ge 0$. Các số $b^2$ và $d^2 = b^2 - 4ac$ hơn kém nhau một bội của 4, nên chúng cùng chẵn hoặc cùng lẻ. Một số chẵn có bình phương chẵn, và một số lẻ có bình phương lẻ. Vậy $b$ và $d$ cùng chẵn hoặc cùng lẻ, và $b + d$ và $b - d$ là số chẵn. Vậy
$$ m = \frac{b + d}{2} \quad\text{và}\quad n = \frac{b - d}{2} $$
là các số nguyên. Tổng của chúng là $b$, và tích của chúng là $\frac{b^2 - d^2}{4} = \frac{4ac}{4} = ac$.
:::

Theo @prop:fac-split-converse, mọi cách phân tích $(px + q)(rx + s)$ với các số nguyên đều cho một cặp số như vậy. Vậy nếu $D$ không phải là số chính phương, thì tam thức không phân tích được thành nhân tử với các số nguyên. Với $2x^2 + 3x - 1$, $D = 17$, và việc tìm kiếm ở Chương 5 chắc chắn thất bại. Khi $D$ là một số chính phương, chứng minh còn cho ta cặp số đó: $m$ và $n$ là $\frac{b \pm \sqrt{D}}{2}$.

::: example ex:qf-split-test
Phân tích $12x^2 + 7x - 12$ thành nhân tử.

$D = 49 + 576 = 625 = 25^2$. Vậy cặp số tồn tại: $m = \frac{7 + 25}{2} = 16$ và $n = \frac{7 - 25}{2} = -9$. Thử lại: $16 + (-9) = 7$ và $16 \cdot (-9) = -144 = 12 \cdot (-12)$. Tách và nhóm:
$$ 12x^2 + 16x - 9x - 12 = 4x(3x + 4) - 3(3x + 4) = (3x + 4)(4x - 3). $$
:::

Danh sách các cặp số có tích $-144$ có 15 cặp với số thứ nhất dương. Biệt thức tìm ra ngay cặp đúng.

::: pitfall pit:qf-perfect-square-integer
Phép thử này dùng cho các hệ số nguyên. Phương trình $x^2 - \frac{1}{4} = 0$ có $D = 1$ và các nghiệm hữu tỉ $\pm\frac{1}{2}$. Nhưng $x^2 - 2\sqrt{2}\,x + 1 = 0$ có $D = 8 - 4 = 4 = 2^2$, và các nghiệm $\sqrt{2} \pm 1$ không phải là số hữu tỉ. Trước khi dùng phép thử, hãy làm cho các hệ số thành số nguyên.
:::

::: check chk:qf-choosing
1. Chọn một phương pháp và giải: (a) $7x^2 - 28 = 0$ (b) $x^2 - 7x + 10 = 0$ (c) $x^2 - 4x - 1 = 0$ (d) $3x^2 + x - 1 = 0$.
2. Không giải, hãy cho biết phương trình nào có nghiệm hữu tỉ: (a) $x^2 + x - 6 = 0$ (b) $2x^2 + 5x + 1 = 0$ (c) $4x^2 - 4x - 3 = 0$.
3. Dùng biệt thức để tìm cặp số dùng để tách cho $10x^2 - 11x - 6$, và phân tích nó thành nhân tử.
:::
