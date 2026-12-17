---
title: "Góc nhân ba và góc 36 độ"
source: content/S19-trigonometry/10-double-half-angles/03-dha-triple.md
source_hash: "c338ff2c"
translator: agent
reviewed_by: ""
---

Chương 2 đã tìm $\cos 36^\circ$ nhờ tam giác vàng. Trong mục này ta tìm lại nó bằng một công thức cho góc nhân ba, và không cần hình vẽ. Cũng công thức đó cho thấy vì sao $\cos 20^\circ$ lại khác.

## Công thức nhân ba

::: proposition prop:dha-triple (Công thức nhân ba)
Với mọi góc $a$,
$$ \sin 3a = 3\sin a - 4\sin^3 a , \qquad \cos 3a = 4\cos^3 a - 3\cos a . $$ {#eq:dha-triple}
:::

::: proof
Viết $3a = 2a + a$ và dùng công thức cộng, rồi dùng @eq:dha-double:
$$ \sin 3a = \sin 2a \cos a + \cos 2a \sin a = 2\sin a \cos^2 a + \left(1 - 2\sin^2 a\right)\sin a . $$
Thay $\cos^2 a$ bằng $1 - \sin^2 a$. Ta được $2\sin a - 2\sin^3 a + \sin a - 2\sin^3 a = 3\sin a - 4\sin^3 a$. Công thức cho $\cos 3a$ suy ra theo cùng cách từ $\cos 3a = \cos 2a \cos a - \sin 2a \sin a$, với $\cos 2a = 2\cos^2 a - 1$ và $\sin^2 a = 1 - \cos^2 a$.
:::

Ta gọi đây là các **công thức nhân ba**. Hãy thử chúng với $a = 30^\circ$. Khi đó $\sin 90^\circ = 3 \cdot \frac12 - 4 \cdot \frac18 = 1$, và $\cos 90^\circ = 4 \cdot \frac{3\sqrt3}{8} - 3 \cdot \frac{\sqrt3}{2} = 0$. Cả hai đều đúng.

## Góc 36 độ

::: theorem thm:dha-cos36 (Côsin của $36^\circ$)
$$ \cos 36^\circ = \frac{1 + \sqrt5}{4} , \qquad \sin 18^\circ = \frac{\sqrt5 - 1}{4} . $$ {#eq:dha-cos36}
:::

::: proof
Đặt $a = 36^\circ$, và viết $s = \sin a$, $c = \cos a$. Khi đó $3a = 180^\circ - 2a$. Hai góc có tổng $180^\circ$ thì có cùng sin (@thm:uci-symmetry), nên $\sin 3a = \sin 2a$. Theo công thức nhân ba và công thức nhân đôi,
$$ 3s - 4s^3 = 2sc . $$
Chia cho $s$, vốn khác 0, và thay $s^2$ bằng $1 - c^2$. Ta được $3 - 4\left(1 - c^2\right) = 2c$, nên $4c^2 - 2c - 1 = 0$. Các nghiệm là $c = \frac{2 \pm \sqrt{4 + 16}}{8} = \frac{1 \pm \sqrt5}{4}$. Vì $36^\circ$ là góc nhọn nên $c > 0$, do đó $c = \frac{1 + \sqrt5}{4}$. Cuối cùng, $\sin 18^\circ = \cos 72^\circ = 2c^2 - 1$, và
$$ 2c^2 - 1 = \frac{2\left(6 + 2\sqrt5\right)}{16} - 1 = \frac{6 + 2\sqrt5 - 8}{8} = \frac{\sqrt5 - 1}{4} . $$
:::

Đây là các giá trị của @cor:spa-golden-values. Hãy so sánh hai chứng minh. Chương 2 cần tam giác vàng, một đường phân giác và các tam giác đồng dạng. Ở đây ta chỉ cần sự kiện $3 \cdot 36^\circ + 2 \cdot 36^\circ = 180^\circ$ và một phương trình bậc 2. Tỉ số vàng $\frac{1 + \sqrt5}{2}$ bằng $2\cos 36^\circ$, và nó đến từ nghiệm của $4c^2 - 2c - 1 = 0$.

Cùng ý tưởng đó dùng được cho các góc $a$ khác mà một bội của $a$ là một góc đã biết. @exr:dha-golden-again chỉ dùng công thức nhân đôi.

## Một góc không có căn bậc hai

::: example ex:dha-cubic (Một phương trình cho $\cos 20^\circ$)
Đặt $a = 20^\circ$ trong công thức của $\cos 3a$. Vì $\cos 60^\circ = \frac12$, số $c = \cos 20^\circ$ thỏa mãn $4c^3 - 3c = \frac12$, tức là
$$ 8c^3 - 6c - 1 = 0 . $$
Đây là một phương trình bậc 3. Các nghiệm của nó không thể viết được bằng các số tự nhiên, bốn phép tính số học và căn bậc hai. Vậy $\cos 20^\circ$ không có công thức kiểu như ta có cho $\cos 15^\circ$ và $\cos 36^\circ$. Phần ghi chú nói thêm về điều này.
:::

Cũng vì lý do đó, công thức góc chia đôi và công thức cộng đạt tới các bội của $3^\circ$, như Chương 2 đã nói, nhưng chúng không bao giờ đạt tới $1^\circ$ hay $20^\circ$.

::: check chk:dha-triple
1. Cho $\sin a = \frac13$. Tìm $\sin 3a$.
2. Dùng công thức nhân ba cho côsin với $a = 45^\circ$, và kiểm tra kết quả.
3. Dùng @eq:dha-cos36 và $\sin 54^\circ = \cos 36^\circ$ để chứng tỏ rằng $\sin 54^\circ - \sin 18^\circ = \frac12$.
:::
