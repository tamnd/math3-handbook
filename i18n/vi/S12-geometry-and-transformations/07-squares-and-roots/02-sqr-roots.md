---
title: Căn bậc hai
source: content/S12-geometry-and-transformations/07-squares-and-roots/02-sqr-roots.md
source_hash: "0c638df4"
translator: agent
reviewed_by: ""
---

Cạnh của một hình vuông có diện tích 49 là 7, vì $7^2 = 49$. Số $-7$ cũng có bình phương bằng 49, nhưng một cạnh không thể âm. Vậy trong hai số có bình phương bằng 49, ta chọn số không âm.

::: definition def:sqr-root (Căn bậc hai)
Cho $a \ge 0$. **Căn bậc hai** của $a$ là số bằng 0 hoặc dương có bình phương bằng $a$. Ta viết nó là $\sqrt{a}$. Vậy $\sqrt{a} \ge 0$ và $\left(\sqrt{a}\right)^2 = a$.
:::

Ký hiệu $\sqrt{\phantom{a}}$ là dấu căn, và bạn đọc $\sqrt{a}$ là “căn bậc hai của $a$” hoặc “căn $a$”. Vậy $\sqrt{49} = 7$, $\sqrt{1} = 1$ và $\sqrt{0} = 0$. Với mỗi kết quả, hãy kiểm tra hai điều. Kết quả không âm, và bình phương của nó bằng số dưới dấu căn.

::: example ex:sqr-roots (Căn bậc hai của phân số và số thập phân)
$\sqrt{\frac{9}{16}} = \frac{3}{4}$, vì $\frac{3}{4} \ge 0$ và $\left(\frac{3}{4}\right)^2 = \frac{9}{16}$. Tương tự, $\sqrt{0.25} = 0.5$, $\sqrt{1.44} = 1.2$, $\sqrt{400} = 20$ và $\sqrt{0.0009} = 0.03$.
:::

Nếu bạn muốn số âm có bình phương bằng 49, hãy viết $-\sqrt{49} = -7$. Riêng dấu $\sqrt{\phantom{a}}$ không bao giờ cho một số âm.

::: pitfall pit:sqr-plus-minus (Căn của 9 không phải là “cộng hoặc trừ 3”)
Phương trình $x^2 = 9$ có hai nghiệm, $3$ và $-3$. Nhưng $\sqrt{9}$ là một số, $3$. Khi bạn viết $\sqrt{9} = -3$, vế trái bằng 0 hoặc dương còn vế phải âm, nên câu đó sai.
:::

Còn $\sqrt{-4}$ thì sao? Theo @prop:sqr-square-nonneg, không có số nào có bình phương âm. Vậy $\sqrt{a}$ không có nghĩa khi $a < 0$, trong phạm vi các số của cuốn sách này.

## Đúng một căn

Định nghĩa nói “số”, chứ không nói “một số”. Đây là một khẳng định: với mỗi $a \ge 0$, có một số bằng 0 hoặc dương có bình phương bằng $a$, và chỉ có một số như vậy. Ta phải chứng minh điều này.

::: theorem thm:sqr-one-root (Một căn bậc hai)
Với mỗi số $a \ge 0$, có đúng một số $x \ge 0$ thỏa mãn $x^2 = a$.
:::

::: proof
Trước hết, có nhiều nhất một số như vậy. Lấy hai số khác nhau $x \ge 0$ và $y \ge 0$, và gọi số nhỏ hơn là $x$. Khi đó $0 \le x < y$, và theo @prop:sqr-order, $x^2 < y^2$. Vậy $x^2$ và $y^2$ không bằng nhau, và chúng không thể cùng bằng $a$.

Tiếp theo, có ít nhất một số như vậy. Vẽ một hình vuông có diện tích $a$. Cạnh của nó là một độ dài, nên cạnh của nó là một số $x \ge 0$, và $x^2 = a$.
:::

Phần thứ hai của chứng minh lấy một sự kiện từ hình học: với mỗi diện tích có một hình vuông như vậy, và cạnh của nó có một độ dài. @fig:sqr-exists cho thấy cùng sự kiện đó bằng đồ thị của $y = x^2$. Khi $x$ đi từ 0 đến 8, đường cong đi lên liền mạch, không có chỗ hở, từ 0 đến 64. Vậy đường cong cắt đường thẳng ở độ cao 40 tại một điểm nào đó. Phần thứ nhất của chứng minh nói rằng nó chỉ cắt đường thẳng này một lần. Một cuốn sách sau chứng minh sự kiện “không có chỗ hở” từ các tính chất của trục số.

::: figure fig:sqr-exists {fig=s12-sqr-exists width=0.6}
Đường cong $y = x^2$ với $x \ge 0$ đi lên không có chỗ hở. Nó gặp đường thẳng $y = 40$ tại một điểm. Điểm này nằm phía trên $\sqrt{40}$, một số nằm giữa 6 và 7.
:::

Chứng minh không nói rằng $\sqrt{a}$ là một số tự nhiên hay một phân số. Thường thì nó không phải cả hai. Chương 8 chứng minh rằng $\sqrt{2}$ không phải là một phân số (@thm:irr-root-two).

## Bình phương và lấy căn

Bình phương và lấy căn triệt tiêu nhau, nhưng chỉ với các số bằng 0 hoặc dương. @fig:sqr-machine vẽ hai cỗ máy nối tiếp nhau. Trong (a), 7 đi vào máy bình phương và 49 đi ra. Máy lấy căn đưa 49 trở về 7. Trong (b), $-7$ đi vào và 49 đi ra, nhưng máy lấy căn cho 7, chứ không cho $-7$.

::: figure fig:sqr-machine {fig=s12-sqr-machine width=0.95}
Máy thứ nhất bình phương và máy thứ hai lấy căn bậc hai. (a) Bắt đầu với 7, và 7 trở lại. (b) Bắt đầu với $-7$, và 7 đi ra, chứ không phải $-7$.
:::

Vậy $\left(\sqrt{a}\right)^2 = a$ với mọi $a \ge 0$, và $\sqrt{x^2} = x$ với mọi $x \ge 0$. Với $x$ âm, căn của $x^2$ là số đối của $x$. Giá trị tuyệt đối gộp cả hai trường hợp vào một công thức.

::: proposition prop:sqr-root-abs (Căn của một bình phương)
Với mọi số $x$, $\sqrt{x^2} = |x|$.
:::

::: proof
Số $|x|$ bằng 0 hoặc dương. Bình phương của nó là $x^2$. Với $x \ge 0$, điều này đúng vì $|x| = x$. Với $x < 0$, nó đúng vì $|x| = -x$ và $(-x)^2 = x^2$. Vậy $|x|$ là một số bằng 0 hoặc dương có bình phương bằng $x^2$. Theo @thm:sqr-one-root, chỉ có một số như vậy, và đó là $\sqrt{x^2}$. Vậy $\sqrt{x^2} = |x|$.
:::

Chứng minh này cho thấy cách dùng @thm:sqr-one-root. Để chứng minh $\sqrt{a} = b$, hãy chỉ ra rằng $b \ge 0$ và $b^2 = a$. Khi đó $b$ phải là căn. @fig:sqr-abs vẽ đồ thị của $y = \sqrt{x^2}$. Đó là hình chữ V của $y = |x|$, và nó trùng với đường thẳng $y = x$ chỉ ở bên phải 0.

::: figure fig:sqr-abs {fig=s12-sqr-abs width=0.55}
Đồ thị của $y = \sqrt{x^2}$ là đồ thị của $y = |x|$. Tại $x = -3$ giá trị là 3. Đường thẳng nét đứt $y = x$ đi bên dưới nó ở bên trái 0.
:::

::: pitfall pit:sqr-root-square (Căn của x bình phương không phải lúc nào cũng là x)
Công thức $\sqrt{x^2} = x$ sai với $x$ âm. Với $x = -5$, vế trái là $\sqrt{25} = 5$, và vế phải là $-5$. Hãy viết $\sqrt{x^2} = |x|$, hoặc chỉ viết $\sqrt{x^2} = x$ sau khi bạn biết $x \ge 0$.
:::

::: check chk:sqr-roots
1. Tìm $\sqrt{81}$, $\sqrt{\frac{4}{25}}$, $\sqrt{0.36}$ và $\sqrt{900}$.
2. Tìm $\sqrt{(-8)^2}$ và $\left(\sqrt{8}\right)^2$.
3. Một bạn nói rằng $\sqrt{16} = -4$, vì $(-4)^2 = 16$. Sai ở đâu?
4. $\sqrt{-9}$ có nghĩa không? Hãy giải thích.
:::
