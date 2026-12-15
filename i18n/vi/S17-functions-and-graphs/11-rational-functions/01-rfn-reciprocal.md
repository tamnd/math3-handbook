---
title: "Hàm phân thức và hàm số nghịch đảo"
source: content/S17-functions-and-graphs/11-rational-functions/01-rfn-reciprocal.md
source_hash: "812337d7"
translator: agent
reviewed_by: ""
---

Thương của hai đa thức nói chung không phải là một đa thức. Các thương cho ta một họ hàm số mới, giống như các phân số $\frac{m}{n}$ cho ta những số mới ngoài các số nguyên.

## Hàm phân thức

::: definition def:rfn-rational (Hàm phân thức)
Hàm số $f$ là một hàm phân thức khi có các đa thức $p$ và $q$, với $q$ không phải là đa thức không, sao cho
$$ f(x) = \frac{p(x)}{q(x)} $$
với mọi $x$ thuộc tập xác định của $f$. Nếu bài toán không nói gì khác, tập xác định là tập xác định tự nhiên, gồm mọi số thực $x$ với $q(x) \ne 0$.
:::

Như vậy các **hàm phân thức** là các phân thức đại số của Chương 7, được đọc như những hàm số. Mọi đa thức $p$ đều là một hàm phân thức, với $q = 1$. Nồng độ $\frac{30t}{t + 20}$, hàm số $\frac{x}{x^2 + 1}$ của Chương 1 và $\frac{x^3 - 1}{x^2 - 4}$ là các hàm phân thức. Hàm số $\frac{1}{\sqrt{x}}$ không phải là hàm phân thức, $|x|$ cũng vậy, dù ở đây ta không chứng minh hai sự kiện này.

Theo @thm:rft-at-most-n, mẫu số $q$ có nhiều nhất $n$ nghiệm, trong đó $n$ là bậc của nó. Vậy tập xác định tự nhiên của một hàm phân thức là cả đường thẳng số bỏ đi nhiều nhất $n$ số.

::: example ex:rfn-domain (Tập xác định tự nhiên)
(a) $\frac{2x - 1}{x^2 - 5x + 6}$: mẫu số là $(x - 2)(x - 3)$, nên tập xác định gồm mọi số thực $x$ trừ 2 và 3.

(b) $\frac{x}{x^2 + 1}$: mẫu số lớn hơn hoặc bằng 1, nên tập xác định là $\mathbb{R}$.

(c) $\frac{x^2 - 1}{x - 1}$: tập xác định gồm mọi $x \ne 1$. Với các $x$ này, giá trị bằng $x + 1$, nhưng hàm số không phải là đa thức $x + 1$, vì nó không có giá trị tại 1. Mục 2 gọi điểm bị thiếu đó là một điểm bị khuyết.
:::

## Hàm số nghịch đảo

Hàm phân thức đơn giản nhất không phải là đa thức là hàm số nghịch đảo $f(x) = \frac1x$, với tập xác định $x \ne 0$.

::: proposition prop:rfn-reciprocal (Hàm số nghịch đảo)
Cho $f(x) = \frac1x$ với $x \ne 0$.

1. $f$ là hàm số lẻ, và $f(f(x)) = x$ với mọi $x \ne 0$.
2. $f$ nghịch biến trên $(0, \infty)$ và nghịch biến trên $(-\infty, 0)$.
3. Tập giá trị của $f$ gồm mọi $y \ne 0$.
4. Với mọi $M > 0$: nếu $0 < |x| < \frac1M$ thì $|f(x)| > M$, và nếu $|x| > M$ thì $|f(x)| < \frac1M$.
:::

::: proof
1. $f(-x) = \frac{1}{-x} = -\frac1x = -f(x)$, và $f(f(x)) = \frac{1}{1/x} = x$.

2. Cho $0 < a < b$. Khi đó $f(a) - f(b) = \frac1a - \frac1b = \frac{b - a}{ab} > 0$, vì $b - a > 0$ và $ab > 0$. Vậy $f(a) > f(b)$. Với $a < b < 0$, phép tính tương tự vẫn đúng, vì ta lại có $ab > 0$.

3. Giá trị $\frac1x$ không bao giờ bằng 0, vì $x \cdot \frac1x = 1$. Với $y \ne 0$, số $x = \frac1y$ thỏa mãn $f(x) = y$.

4. Nếu $0 < |x| < \frac1M$ thì $|f(x)| = \frac{1}{|x|} > M$. Nếu $|x| > M$ thì $|f(x)| = \frac{1}{|x|} < \frac1M$.
:::

Phần 1 nói rằng $f$ là hàm số ngược của chính nó (@prop:finv-self), nên đồ thị là ảnh của chính nó qua phép đối xứng qua đường thẳng $y = x$. Phần 4 là sự kiện chính. Gần 0, các giá trị có giá trị tuyệt đối lớn, còn ở xa 0 chúng nhỏ. Đồ thị chạy lên dọc theo nửa dương của trục $y$, chạy xuống dọc theo nửa âm của trục $y$, và tiến gần tới trục $x$ ở cả hai đầu. Nó không bao giờ gặp trục nào. Đường cong này là một đường hypebol, và hai phần của nó là hai nhánh của nó.

Hàm số $g(x) = \frac{1}{x^2}$ có dáng điệu tương tự ở gần 0 và ở xa, với một điểm khác. Nó là hàm số chẵn và luôn dương, nên cả hai nhánh nằm phía trên trục $x$. @fig:rfn-reciprocal cho thấy hai đồ thị.

::: figure fig:rfn-reciprocal {fig=s17-rfn-reciprocal width=1}
(a) Đồ thị của $y = \frac1x$. Nó có một nhánh ở góc phần tư thứ nhất và một nhánh ở góc phần tư thứ ba, và đường thẳng nét chấm $y = x$ là một trục đối xứng. (b) Đồ thị của $y = \frac{1}{x^2}$. Cả hai nhánh nằm phía trên trục $x$, và đồ thị đối xứng qua trục $y$.
:::

## Các đường hypebol được dịch chuyển

Ở Chương 2 ta đã viết $\frac{x + 1}{x - 2} = 1 + \frac{3}{x - 2}$ (@ex:tr-fraction-moved). Đồ thị của nó là đồ thị của $\frac1x$ được kéo giãn tới gấp ba chiều cao, dịch sang phải 2 đơn vị và dịch lên trên 1 đơn vị. Điều tương tự đúng với mọi thương của hai đa thức bậc nhất.

::: proposition prop:rfn-moebius (Thương của hai đa thức bậc nhất)
Cho $f(x) = \frac{ax + b}{cx + d}$ với $c \ne 0$, và đặt $D = ad - bc$. Khi đó với mọi $x \ne -\frac{d}{c}$,
$$ f(x) = \frac{a}{c} - \frac{D}{c^2} \cdot \frac{1}{x + \frac{d}{c}}. $$
Nếu $D \ne 0$, đồ thị của $f$ là đồ thị của $\frac1x$ được kéo giãn với hệ số $\frac{|D|}{c^2}$, được lấy đối xứng qua trục $x$ khi $D > 0$, và được dịch chuyển sao cho tâm của nó là điểm $\left(-\frac dc, \frac ac\right)$. Nếu $D = 0$ thì $f$ nhận giá trị không đổi $\frac ac$ trên tập xác định của nó.
:::

::: proof
Chia $ax + b$ cho $cx + d$. Thương là số $\frac ac$, và
$$ ax + b = \frac ac (cx + d) + b - \frac{ad}{c} = \frac ac (cx + d) - \frac{D}{c}. $$
Chia cho $cx + d = c\left(x + \frac dc\right)$:
$$ f(x) = \frac ac - \frac{D}{c} \cdot \frac{1}{c\left(x + \frac dc\right)} = \frac ac - \frac{D}{c^2} \cdot \frac{1}{x + \frac dc}. $$
Đây là $A \cdot \frac{1}{x - h} + k$ với $A = -\frac{D}{c^2}$, $h = -\frac dc$ và $k = \frac ac$, và @thm:tr-combined cho ta các phép dịch chuyển. Nếu $D = 0$ thì số hạng thứ hai bằng 0.
:::

Tâm $\left(-\frac dc, \frac ac\right)$ là giao điểm của hai đường thẳng $x = -\frac dc$ và $y = \frac ac$. Theo @thm:eo-centre, đồ thị đối xứng qua điểm này, vì $\frac{A}{t}$ là hàm số lẻ theo $t$. Đồ thị tiến gần tới cả hai đường thẳng, như @fig:rfn-moved cho thấy.

::: figure fig:rfn-moved {fig=s17-rfn-moved width=0.6}
Đồ thị của $y = \frac{3x - 1}{x - 2} = 3 + \frac{5}{x - 2}$. Đó là đồ thị của $\frac1x$ được kéo giãn tới gấp năm chiều cao và được dịch chuyển sao cho tâm của nó là $(2, 3)$. Các đường thẳng nét chấm $x = 2$ và $y = 3$ cắt nhau tại tâm.
:::

::: example ex:rfn-moebius (Ba thương của các đa thức bậc nhất)
(a) $\frac{3x - 1}{x - 2}$: ở đây $3x - 1 = 3(x - 2) + 5$, nên giá trị là $3 + \frac{5}{x - 2}$. Tâm là $(2, 3)$, và các nhánh nằm ở phía trên bên phải và phía dưới bên trái của tâm, như với $\frac1x$.

(b) $\frac{x}{1 - x}$: ở đây $x = -(1 - x) + 1$, nên giá trị là $-1 + \frac{1}{1 - x} = -1 - \frac{1}{x - 1}$. Tâm là $(1, -1)$, và dấu trừ lấy đối xứng các nhánh: chúng nằm ở phía trên bên trái và phía dưới bên phải của tâm.

(c) $\frac{2x + 4}{x + 2}$: ở đây $D = 2 \cdot 2 - 4 \cdot 1 = 0$, và quả thật $2x + 4 = 2(x + 2)$. Hàm số nhận giá trị 2 với mọi $x \ne -2$. Đồ thị của nó là đường thẳng $y = 2$ bỏ đi điểm $(-2, 2)$.
:::

Mệnh đề này cũng cho ta tập giá trị. Nếu $D \ne 0$, số hạng $\frac{1}{x + d/c}$ nhận mọi giá trị trừ 0 (@prop:rfn-reciprocal), nên $f$ nhận mọi giá trị trừ $\frac ac$. Đây là tập giá trị mà ta đã tìm được trong @ex:dom-range-fraction cho $\frac{x + 1}{x - 2}$.

::: pitfall pit:rfn-decreasing (Nghịch biến trên từng nhánh)
Hàm số $\frac1x$ nghịch biến trên $(-\infty, 0)$ và trên $(0, \infty)$. Nói “$\frac1x$ là hàm số nghịch biến” mà không nêu các khoảng, rồi từ $-1 < 2$ suy ra $\frac{1}{-1} > \frac12$, là sai. Để so sánh hai giá trị, trước hết hãy kiểm tra rằng hai số nằm trên cùng một nhánh.
:::

::: check chk:rfn-reciprocal
1. Tìm tập xác định tự nhiên của $\frac{x + 3}{x^2 - 9}$, của $\frac{1}{x^2 + 2x + 2}$ và của $\frac{x^2}{x^3 - x}$.
2. Viết $\frac{2x + 5}{x + 1}$ dưới dạng $k + \frac{A}{x - h}$. Cho biết tâm của đồ thị và tập giá trị của nó.
3. Với những $x$ nào thì $\frac{1}{x^2} > 100$? Với những $x$ nào thì $\frac{1}{x^2} < 0.01$?
:::
