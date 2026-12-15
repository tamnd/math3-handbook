---
title: "Nhắc lại căn bậc hai"
source: content/S15-polynomials-and-quadratic-equations/02-square-roots/01-surd-roots.md
source_hash: "b6748663"
translator: agent
reviewed_by: ""
---

Số nào có bình phương bằng 49? Cả 7 và $-7$, vì $7^2 = 49$ và $(-7)^2 = 49$. Một độ dài không thể là số âm, nên với cạnh của một hình vuông ta muốn lấy số dương. Dấu căn bậc hai chọn ra số này.

::: remark rem:surd-sqrt (Ý nghĩa của $\sqrt{a}$)
Cho $a \ge 0$. Căn bậc hai $\sqrt{a}$ là số bằng 0 hay dương mà bình phương của nó bằng $a$. Vậy $\sqrt{a} \ge 0$ và $\left(\sqrt{a}\right)^2 = a$. S12, Chương 7 cho thấy với mỗi $a \ge 0$ có đúng một số như thế. Với $a < 0$ không có số nào như thế trong các số của cuốn sách này, vì bình phương của mọi số đều bằng 0 hay là số dương (Chương 1).
:::

Vậy $\sqrt{49} = 7$, $\sqrt{0} = 0$, $\sqrt{\frac{9}{25}} = \frac{3}{5}$ và $\sqrt{0.01} = 0.1$. Trong mỗi trường hợp ta kiểm tra hai điều: số đó không âm, và bình phương của nó bằng số dưới dấu căn. Biểu thức $\sqrt{-4}$ không có nghĩa ở đây, vì không số nào có bình phương bằng $-4$.

## Căn thức

Một số căn bậc hai là số tự nhiên hay phân số, như $\sqrt{49} = 7$. Phần lớn thì không. Cạnh $\sqrt{2}$ của các hình vuông nhỏ trong @fig:surd-opening không phải là một phân số (@thm:surd-root2 ở dưới). Các chữ số thập phân $1.41421356\ldots$ của nó kéo dài mãi mãi mà không có khối chữ số nào lặp lại. Những căn như thế có một tên gọi.

::: definition def:surd-surd (Căn thức)
Một **căn thức** là một căn bậc hai $\sqrt{a}$ của một số hữu tỉ $a \ge 0$ mà bản thân nó không phải là một số hữu tỉ. Theo nghĩa rộng hơn, ta cũng gọi một biểu thức như $3\sqrt{2}$ hay $1 + \sqrt{5}$ là một căn thức, khi nó được tạo thành từ những căn như thế và các số hữu tỉ.
:::

Vậy $\sqrt{2}$, $\sqrt{3}$, $\sqrt{50}$ và $\sqrt{\frac{1}{2}}$ là các căn thức. Sách của Anh dùng từ “surd”, còn sách của Mỹ thường dùng từ “radical”. Ký hiệu $\sqrt{\phantom{a}}$ là dấu căn, và số ở dưới nó là biểu thức dưới dấu căn.

::: example ex:surd-not-surd
Các căn $\sqrt{16} = 4$, $\sqrt{\frac{4}{9}} = \frac{2}{3}$ và $\sqrt{1.44} = 1.2$ không phải là căn thức, vì giá trị của chúng là số hữu tỉ. Biểu thức $\sqrt{-3}$ cũng không phải là căn thức: nó không có nghĩa trong các số của ta.
:::

Làm sao ta biết $\sqrt{2}$ không phải là một phân số? S12, Chương 8 đã đưa ra chứng minh. Ta nhắc lại nó ở đây, vì cùng ý tưởng đó cho thấy nhiều căn khác cũng là căn thức.

::: theorem thm:surd-root2 ($\sqrt{2}$ không phải là một phân số)
Không có phân số $\frac{p}{q}$ nào với các số tự nhiên $p$ và $q \ge 1$ sao cho $\left(\frac{p}{q}\right)^2 = 2$.
:::

::: proof
Giả sử có một phân số như thế. Ta có thể giản ước các thừa số chung, nên ta có thể giả sử $\frac{p}{q}$ là phân số tối giản: $p$ và $q$ không có thừa số chung nào lớn hơn 1. Từ $\frac{p^2}{q^2} = 2$ ta được $p^2 = 2q^2$. Vậy $p^2$ là số chẵn. Khi đó $p$ cũng là số chẵn, vì bình phương của một số lẻ là số lẻ: $(2k + 1)^2 = 4k^2 + 4k + 1$. Viết $p = 2m$. Khi đó $4m^2 = 2q^2$, nên $q^2 = 2m^2$, và $q^2$ là số chẵn. Như trên, $q$ là số chẵn. Bây giờ $p$ và $q$ có thừa số chung 2, và điều này sai với một phân số tối giản. Vậy phân số đó không thể tồn tại.
:::

Cũng chứng minh đó, với 3 thay cho 2, cho thấy $\sqrt{3}$ là một căn thức (@exr:surd-root3). Tổng quát hơn, @exr:surd-whole-or-surd cho thấy với một số tự nhiên $n$, căn $\sqrt{n}$ hoặc là một số tự nhiên hoặc là một căn thức. Nó không bao giờ là một phân số như $\frac{7}{2}$.

## Một đường xoắn ốc của các căn

Định lý Pythagoras (S12, Chương 9) cho ta một cách vẽ mỗi căn $\sqrt{n}$ thành một độ dài. Hãy bắt đầu với một tam giác vuông có hai cạnh góc vuông dài 1. Cạnh huyền của nó là $\sqrt{1 + 1} = \sqrt{2}$. Trên cạnh này, đặt một tam giác vuông thứ hai có cạnh góc vuông còn lại dài 1. Cạnh huyền của nó là $\sqrt{2 + 1} = \sqrt{3}$. Cứ tiếp tục như thế (@fig:surd-spiral).

::: figure fig:surd-spiral {fig=s15-surd-spiral width=0.7}
Đường xoắn ốc Theodorus. Mỗi tam giác có một góc vuông và một cạnh ngoài dài 1. Các cạnh huyền xuất phát từ tâm có độ dài $\sqrt{2}, \sqrt{3}, \sqrt{4} = 2, \sqrt{5}, \ldots, \sqrt{17}$. Thêm một tam giác nữa thì nó sẽ chồng lên tam giác đầu tiên.
:::

Ở mỗi bước, bình phương của cạnh huyền tăng thêm $1^2 = 1$. Vậy sau $n - 1$ tam giác, cạnh huyền là $\sqrt{n}$. Nhà toán học Hy Lạp Theodorus đã chứng tỏ rằng $\sqrt{3}, \sqrt{5}, \ldots, \sqrt{17}$ không phải là phân số, và đường xoắn ốc mang tên ông (xem phần ghi chú).

## Căn của một bình phương

$\sqrt{a^2}$ bằng bao nhiêu? Với $a = 5$ ta được $\sqrt{25} = 5$. Với $a = -5$ ta cũng được $\sqrt{(-5)^2} = \sqrt{25} = 5$, không phải $-5$. Đáp số là giá trị tuyệt đối của $a$.

::: proposition prop:surd-sqrt-square (Căn của một bình phương)
Với mọi số $a$, $\sqrt{a^2} = |a|$.
:::

::: proof
Số $|a|$ bằng 0 hay là số dương. Bình phương của nó là $|a|^2 = a^2$: với $a \ge 0$ đây là $a \cdot a$, và với $a < 0$ nó là $(-a)(-a) = a^2$. Vậy $|a|$ là số bằng 0 hay dương và có bình phương bằng $a^2$. Theo @rem:surd-sqrt, số này là $\sqrt{a^2}$.
:::

@fig:surd-abs cho thấy hai vế dưới dạng đồ thị. Với $x \ge 0$, đồ thị của $\sqrt{x^2}$ là đường thẳng $y = x$, và với $x < 0$ nó là đường thẳng $y = -x$.

::: figure fig:surd-abs {fig=s15-surd-abs width=0.6}
Đồ thị của $y = \sqrt{x^2}$ là đồ thị của $y = |x|$, một hình chữ V có góc ở gốc tọa độ. Đường nét đứt $y = x$ chỉ trùng với nó khi $x \ge 0$.
:::

::: pitfall pit:surd-sqrt-square ($\sqrt{a^2}$ có luôn bằng $a$ không?)
Không. Nó chỉ bằng $a$ khi $a \ge 0$. Với $a = -3$ ta được $\sqrt{(-3)^2} = \sqrt{9} = 3 = -a$. Vậy câu “căn làm ngược lại bình phương” chỉ đúng với các số bằng 0 hay dương. Thứ tự ngược lại thì an toàn: $\left(\sqrt{a}\right)^2 = a$ với mọi $a \ge 0$.
:::

::: example ex:surd-root-square
(a) $\sqrt{(-7)^2} = |-7| = 7$.

(b) $\sqrt{x^2 - 6x + 9} = \sqrt{(x - 3)^2} = |x - 3|$. Ta kiểm tra bước đầu bằng cách khai triển: $(x - 3)^2 = x^2 - 6x + 9$. Với $x = 1$, giá trị là $|1 - 3| = 2$, và $\sqrt{1 - 6 + 9} = \sqrt{4} = 2$ khớp với nó.

(c) $\sqrt{x^4} = \sqrt{\left(x^2\right)^2} = \left|x^2\right| = x^2$, vì $x^2 \ge 0$.
:::

## Số lớn hơn có căn lớn hơn

Từ $4 < 9$ ta chờ đợi $\sqrt{4} < \sqrt{9}$, và quả thật $2 < 3$. @fig:surd-graph cho thấy đồ thị của $y = \sqrt{x}$: nó đi lên từ trái sang phải.

::: figure fig:surd-graph {fig=s15-surd-graph width=0.8}
Đồ thị của $y = \sqrt{x}$ với $0 \le x \le 10$. Nó đi qua $(1, 1)$, $(4, 2)$ và $(9, 3)$, và nó đi lên ở mọi chỗ. Các căn $\sqrt{2} \approx 1.41$ và $\sqrt{3} \approx 1.73$ nằm giữa 1 và 2.
:::

::: proposition prop:surd-increasing (Căn bậc hai giữ nguyên thứ tự)
Cho $0 \le a < b$. Khi đó $\sqrt{a} < \sqrt{b}$.
:::

::: proof
Viết $x = \sqrt{a}$ và $y = \sqrt{b}$, nên $x \ge 0$, $y \ge 0$, $x^2 = a$ và $y^2 = b$. Giả sử $y \le x$. Khi đó $y \cdot y \le x \cdot y \le x \cdot x$: bước thứ nhất nhân $y \le x$ với $y \ge 0$, và bước thứ hai nhân nó với $x \ge 0$. Vậy $b = y^2 \le x^2 = a$. Điều này sai, vì $a < b$. Vậy $y \le x$ là không thể, và $x < y$.
:::

Mệnh đề này cho phép ta đặt một căn vào giữa hai số tự nhiên. Vì $36 < 40 < 49$, ta được $6 < \sqrt{40} < 7$. Để tìm chữ số thập phân đầu tiên, ta thử $6.3^2 = 39.69$ và $6.4^2 = 40.96$. Vậy $6.3 < \sqrt{40} < 6.4$.

::: example ex:surd-compare
Số nào lớn hơn, $3\sqrt{5}$ hay $5\sqrt{2}$? Cả hai đều dương, nên ta có thể so sánh bình phương của chúng, theo Chương 1 và @prop:surd-increasing. Ta được $\left(3\sqrt{5}\right)^2 = 9 \cdot 5 = 45$ và $\left(5\sqrt{2}\right)^2 = 25 \cdot 2 = 50$. Vì $45 < 50$, ta có $3\sqrt{5} < 5\sqrt{2}$.
:::

Bước “so sánh các bình phương” chỉ an toàn với các số bằng 0 hay dương. Với $-3$ và $2$ ta có $-3 < 2$, nhưng $(-3)^2 = 9 > 4 = 2^2$.

::: check chk:surd-roots
1. Tìm $\sqrt{121}$, $\sqrt{\frac{16}{49}}$, $\sqrt{0.09}$ và $\sqrt{(-11)^2}$.
2. Số nào trong các số sau là căn thức: $\sqrt{8}$, $\sqrt{\frac{25}{4}}$, $\sqrt{0.4}$, $\sqrt{0.04}$?
3. $\sqrt{90}$ nằm giữa hai số tự nhiên nào?
4. Số nào lớn hơn, $2\sqrt{7}$ hay $3\sqrt{3}$?
:::
