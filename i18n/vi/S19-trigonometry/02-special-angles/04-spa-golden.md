---
title: "Tam giác vàng: 18°, 36°, 54° và 72°"
source: content/S19-trigonometry/02-special-angles/04-spa-golden.md
source_hash: "0915d3b7"
translator: agent
reviewed_by: ""
---

Phép chia đôi của Mục 3 bắt đầu từ $30^\circ$ hoặc $45^\circ$. Nó không bao giờ đạt tới $36^\circ$ hay $72^\circ$, các góc của ngũ giác đều. Với các góc này, ta cần một tam giác mới. Một đường thẳng chia tam giác này thành một bản sao nhỏ hơn của chính nó và một tam giác cân.

## Một tam giác chứa bản sao của chính nó

Một **tam giác vàng** là một tam giác cân có góc ở đỉnh bằng $36^\circ$. Hai góc ở đáy của nó bằng nhau và có tổng bằng $180^\circ - 36^\circ = 144^\circ$, nên mỗi góc bằng $72^\circ$. @fig:spa-golden (a) cho thấy một tam giác vàng có hai cạnh bên bằng 1.

::: figure fig:spa-golden {fig=s19-spa-golden width=0.95}
(a) Tam giác vàng $ABC$ với $AB = AC = 1$ và góc ở đỉnh $36^\circ$. Đường phân giác của góc $B$ cắt $AC$ tại $D$, và $AD = BD = BC = x$. (b) Một ngũ giác đều $ABCDE$ có cạnh 1. Các đường chéo $AC$ và $AD$ tạo thành góc $36^\circ$ tại $A$.
:::

::: theorem thm:spa-golden (Cạnh đáy của tam giác vàng)
Trong một tam giác vàng có hai cạnh bên bằng 1, cạnh đáy là
$$ x = \frac{\sqrt5 - 1}{2} \approx 0.618 . $$
:::

::: proof
Cho $ABC$ là tam giác đó, với $AB = AC = 1$ và $\angle A = 36^\circ$, như trong @fig:spa-golden (a). Đặt $x = BC$. Đường phân giác của góc $B$ cắt $AC$ tại $D$, và nó chia góc $72^\circ$ thành hai góc $36^\circ$.

Trong tam giác $ABD$, các góc tại $A$ và tại $B$ đều bằng $36^\circ$. Vậy $AD = BD$ (@thm:iso-converse).

Trong tam giác $BCD$, góc tại $B$ bằng $36^\circ$ và góc tại $C$ bằng $72^\circ$. Vậy góc tại $D$ bằng $180^\circ - 36^\circ - 72^\circ = 72^\circ$. Các góc tại $C$ và tại $D$ bằng nhau, nên $BD = BC = x$. Cùng với bước trước, $AD = x$ và $DC = 1 - x$.

Các tam giác $ABC$ và $BCD$ có cùng các góc $36^\circ$, $72^\circ$ và $72^\circ$, nên chúng đồng dạng theo trường hợp g.g (@thm:smr-aa). Trong $ABC$, cạnh đáy chia cho cạnh bên là $\frac{x}{1}$. Trong $BCD$, cạnh đáy là $DC$, cạnh đối diện góc $36^\circ$, và các cạnh bên là $BC = BD = x$. Vậy
$$ \frac{x}{1} = \frac{1 - x}{x}, \qquad x^2 = 1 - x, \qquad x^2 + x - 1 = 0 . $$
Theo công thức nghiệm (@thm:qf-formula), $x = \frac{-1 \pm \sqrt5}{2}$. Một độ dài thì dương, nên $x = \frac{\sqrt5 - 1}{2}$.
:::

Bạn đã gặp tam giác này ở @exr:smr-golden của S16. Số $\frac{1}{x} = \frac{2}{\sqrt5 - 1} = \frac{\sqrt5 + 1}{2} \approx 1.618$ là tỉ số vàng của S15, Chương 7, và nó đặt tên cho tam giác.

## Các tỉ số của 36° và 72°

Mỗi tam giác cân trong @fig:spa-golden (a) tách thành hai tam giác vuông. Đường thẳng nối đỉnh với trung điểm của cạnh đáy vuông góc với cạnh đáy (@cor:cgr-isosceles-half). Điều này cho các tỉ số.

::: corollary cor:spa-golden-values (Côsin của 36° và 72°)
$$ \cos 72^\circ = \sin 18^\circ = \frac{\sqrt5 - 1}{4} \approx 0.3090, \qquad \cos 36^\circ = \sin 54^\circ = \frac{\sqrt5 + 1}{4} \approx 0.8090 . $$
:::

::: proof
Gọi $M$ là trung điểm của $BC$. Tam giác $ABM$ vuông tại $M$, có góc $72^\circ$ tại $B$ và cạnh huyền $AB = 1$. Cạnh kề là $BM = \frac{x}{2}$. Vậy $\cos 72^\circ = \frac{x}{2} = \frac{\sqrt5 - 1}{4}$.

Tiếp theo, tam giác $ABD$ cân với $DA = DB = x$, cạnh đáy $AB = 1$ và hai góc ở đáy bằng $36^\circ$. Gọi $N$ là trung điểm của $AB$. Tam giác $ADN$ vuông tại $N$, có góc $36^\circ$ tại $A$, cạnh huyền $AD = x$ và cạnh kề $AN = \frac12$. Vậy
$$ \cos 36^\circ = \frac{1/2}{x} = \frac{1}{2x} = \frac12 \cdot \frac{\sqrt5 + 1}{2} = \frac{\sqrt5 + 1}{4} . $$
Sin của $18^\circ$ và $54^\circ$ suy ra từ @prop:rtt-complement.
:::

Các tỉ số còn lại suy ra từ @prop:rtt-basic. Ví dụ, $\sin^2 36^\circ = 1 - \frac{(\sqrt5 + 1)^2}{16} = 1 - \frac{6 + 2\sqrt5}{16} = \frac{10 - 2\sqrt5}{16}$, nên
$$ \sin 36^\circ = \frac{\sqrt{10 - 2\sqrt5}}{4} \approx 0.5878 . $$
Có một quy tắc ngắn giữa hai giá trị côsin:
$$ \cos 36^\circ - \cos 72^\circ = \frac{\sqrt5 + 1}{4} - \frac{\sqrt5 - 1}{4} = \frac12 . $$ {#eq:spa-difference}

::: pitfall pit:spa-golden-order (Căn nào đi với góc nào)
Hai giá trị côsin chỉ khác nhau ở một dấu, nên rất dễ nhầm chỗ cho nhau. Hãy kiểm tra bằng độ lớn: $72^\circ$ gần $90^\circ$, nên côsin của nó nhỏ (@prop:rtt-increasing). Giá trị nhỏ hơn $\frac{\sqrt5 - 1}{4} \approx 0.31$ thuộc về $72^\circ$.
:::

## Ngũ giác đều

Tam giác vàng có mặt trong mọi ngũ giác đều. Mỗi góc của một ngũ giác đều bằng $108^\circ$ (@cor:pll-regular).

::: example ex:spa-pentagon (Đường chéo của ngũ giác đều)
Một ngũ giác đều $ABCDE$ có cạnh 1. Tìm độ dài $d$ của một đường chéo.

Tam giác $ABC$ có $BA = BC = 1$ và góc $108^\circ$ tại $B$, nên hai góc ở đáy của nó bằng $\frac{180^\circ - 108^\circ}{2} = 36^\circ$. Vậy $\angle BAC = 36^\circ$, và tương tự $\angle EAD = 36^\circ$. Góc của ngũ giác tại $A$ bằng $108^\circ$, nên $\angle CAD = 108^\circ - 36^\circ - 36^\circ = 36^\circ$, như trong @fig:spa-golden (b).

Các tam giác $ABC$ và $AED$ bằng nhau theo trường hợp c.g.c, nên $AC = AD = d$. Bây giờ $ACD$ là một tam giác vàng có hai cạnh bên bằng $d$ và cạnh đáy $CD = 1$. Nó gấp $d$ lần tam giác vàng có hai cạnh bên bằng 1, nên $1 = d \cdot \frac{\sqrt5 - 1}{2}$. Vậy
$$ d = \frac{2}{\sqrt5 - 1} = \frac{\sqrt5 + 1}{2} \approx 1.618 . $$
Đường chéo bằng cạnh nhân với tỉ số vàng. Có một cách thứ hai để thấy điều này. Đường cao kẻ từ $B$ chia tam giác $ABC$ thành hai tam giác vuông có cạnh huyền $BA = 1$, góc $36^\circ$ tại $A$ và cạnh kề $\frac{d}{2}$. Vậy $d = 2 \cos 36^\circ$, cùng một số.
:::

## Những góc nào có giá trị chính xác

Bây giờ ta có giá trị chính xác của mọi bội của $15^\circ$ và của $18^\circ$ nằm giữa $0^\circ$ và $90^\circ$, và của $22.5^\circ$ và $67.5^\circ$. Chương 9 cho một quy tắc tính sin của một hiệu. Nhờ nó, $\sin 3^\circ = \sin(18^\circ - 15^\circ)$ cũng có một giá trị chính xác với các căn bậc hai, và mọi bội của $3^\circ$ cũng vậy. Góc $1^\circ$ thì khác: sin của nó không có biểu thức nào chỉ gồm số nguyên và căn bậc hai. Với những góc như vậy, máy tính cầm tay cho giá trị thực dụng duy nhất.

::: check chk:spa-golden
1. Vì sao các góc ở đáy của một tam giác vàng bằng $72^\circ$?
2. Dùng $\cos 36^\circ = \frac{\sqrt5 + 1}{4}$ để tìm $\cos^2 36^\circ$, và kiểm tra rằng $\cos^2 36^\circ = \frac{1 + \cos 72^\circ}{2}$.
3. Một ngũ giác đều có cạnh 10 cm. Một đường chéo dài bao nhiêu, làm tròn tới milimét?
:::
