---
title: "Kéo giãn và co lại"
source: content/S17-functions-and-graphs/02-moving-graphs/03-tr-stretch.md
source_hash: "a37ee0c5"
translator: agent
reviewed_by: ""
---

Một phép tịnh tiến di chuyển đồ thị mà không thay đổi hình dạng. Một phép co giãn thay đổi hình dạng. Một bức ảnh trên màn hình có thể được kéo cho cao hơn, hoặc kéo cho rộng hơn. Theo cùng cách đó, một đồ thị có thể được kéo ra xa trục $x$, hoặc ra xa trục $y$. Phép nhân đầu ra với một số làm điều thứ nhất. Phép nhân đầu vào với một số làm điều thứ hai, với một tác dụng ngược, như đối với các phép tịnh tiến.

## Nhân đầu ra với một số

Cho $a > 0$ và $g(x) = a f(x)$ trên tập xác định của $f$. Mọi giá trị được nhân với $a$. Các điểm di chuyển dọc theo các đường thẳng đứng, và mỗi điểm di chuyển ra xa trục $x$ hoặc lại gần trục này. Trong mục này, ta viết $(p, q)$ cho một điểm, vì các chữ $a$ và $b$ là các hệ số.

::: theorem thm:tr-vertical-stretch (Phép co giãn theo phương thẳng đứng)
Cho $f$ là một hàm số, $a > 0$, và $g(x) = a f(x)$ trên tập xác định của $f$. Khi đó một điểm $(p, q)$ nằm trên đồ thị của $f$ khi và chỉ khi điểm $(p, aq)$ nằm trên đồ thị của $g$.
:::

::: proof
Tập xác định của $f$ và của $g$ là như nhau. Lấy $p$ thuộc tập đó. Điểm $(p, q)$ nằm trên đồ thị của $f$ khi và chỉ khi $q = f(p)$. Vì $a \ne 0$, điều này đúng khi và chỉ khi $aq = a f(p) = g(p)$, tức là khi $(p, aq)$ nằm trên đồ thị của $g$.
:::

Phép biến đổi này là một **phép co giãn theo phương thẳng đứng** với hệ số $a$. Khoảng cách từ mỗi điểm tới trục $x$ được nhân với $a$. Với $a > 1$, đồ thị trở nên cao hơn. Với $0 < a < 1$, nó trở nên thấp hơn, và ta có thể gọi phép biến đổi này là một phép co. Các điểm trên trục $x$ không di chuyển, nên $f$ và $g$ có cùng các nghiệm. Tập xác định không thay đổi, và tập giá trị được nhân với $a$.

::: example ex:tr-shape-tall
@fig:tr-vstretch cho thấy $y = 2f(x)$ và $y = \frac12 f(x)$ với hàm số $f$ của @fig:tr-shape. Điểm $(-1, 3)$ đi tới $(-1, 6)$ và tới $(-1, 1.5)$. Điểm $(1, 0)$ đứng yên. Tập giá trị $[0, 3]$ trở thành $[0, 6]$ và $\left[0, \frac32\right]$.
:::

::: figure fig:tr-vstretch {fig=s17-tr-vstretch width=0.8}
Đồ thị của $f$ (nét liền), của $y = 2f(x)$ (nét đứt, cao hơn) và của $y = \frac12 f(x)$ (nét chấm, thấp hơn). Mỗi điểm di chuyển dọc theo một đường thẳng đứng. Điểm $(1, 0)$ trên trục $x$ không di chuyển.
:::

## Nhân đầu vào với một số

Cho $b > 0$ và $g(x) = f(bx)$. Cỗ máy $g$ nhân đầu vào với $b$, rồi cho $f$ chạy. Vậy $g$ nhận $x$ khi và chỉ khi $f$ nhận $bx$.

::: theorem thm:tr-horizontal-stretch (Phép co giãn theo phương ngang)
Cho $f$ là một hàm số, $b > 0$, và $g(x) = f(bx)$ với mọi $x$ mà $bx$ thuộc tập xác định của $f$. Khi đó một điểm $(p, q)$ nằm trên đồ thị của $f$ khi và chỉ khi điểm $\left(\frac{p}{b}, q\right)$ nằm trên đồ thị của $g$.
:::

::: proof
Lấy $(p, q)$ trên đồ thị của $f$, nên $q = f(p)$. Số $x = \frac{p}{b}$ có $bx = p$ thuộc tập xác định của $f$, và $g\left(\frac{p}{b}\right) = f(p) = q$. Vậy $\left(\frac{p}{b}, q\right)$ nằm trên đồ thị của $g$.

Bây giờ lấy $(c, q)$ trên đồ thị của $g$. Đặt $p = bc$. Khi đó $p$ thuộc tập xác định của $f$ và $q = g(c) = f(bc) = f(p)$. Vậy $(p, q)$ nằm trên đồ thị của $f$, và $(c, q) = \left(\frac{p}{b}, q\right)$.
:::

Phép biến đổi này là một **phép co giãn theo phương ngang** với hệ số $\frac1b$. Khoảng cách từ mỗi điểm tới trục $y$ được nhân với $\frac1b$. Vậy $f(2x)$ co đồ thị lại còn một nửa bề rộng, và $f\left(\frac{x}{2}\right)$ kéo giãn nó tới gấp đôi bề rộng. Lý do giống như đối với các phép tịnh tiến. Hàm số $f(2x)$ làm tại $x = 1$ điều mà $f$ làm tại 2. Nó sớm hơn, và mọi sự kiện xảy ra tại một nửa đầu vào. Các điểm trên trục $y$ không di chuyển. Tập giá trị không thay đổi, và tập xác định được nhân với $\frac1b$.

::: example ex:tr-shape-wide
@fig:tr-hstretch cho thấy $y = f(2x)$ và $y = f\left(\frac x2\right)$. Với $f(2x)$, điểm $(-1, 3)$ đi tới $\left(-\frac12, 3\right)$, và tập xác định $[-3, 3]$ trở thành $\left[-\frac32, \frac32\right]$: đầu vào $x$ được chấp nhận khi $-3 \le 2x \le 3$. Với $f\left(\frac x2\right)$, điểm $(-1, 3)$ đi tới $(-2, 3)$ và tập xác định trở thành $[-6, 6]$. Tập giá trị vẫn là $[0, 3]$ trong cả hai trường hợp.
:::

::: figure fig:tr-hstretch {fig=s17-tr-hstretch width=1}
Đồ thị của $f$ (nét liền), của $y = f(2x)$ (nét đứt, rộng bằng một nửa) và của $y = f\left(\frac x2\right)$ (nét chấm, rộng gấp đôi). Mỗi điểm di chuyển dọc theo một đường nằm ngang. Điểm $(0, 1.5)$ trên trục $y$ không di chuyển.
:::

## Hai tên gọi cho một phép biến đổi

Với một số hàm số, một phép co giãn theo phương ngang và một phép co giãn theo phương thẳng đứng cho cùng một đồ thị. Với $f(x) = x^2$, ta có $f(2x) = (2x)^2 = 4x^2 = 4f(x)$. Vậy đồ thị của $y = 4x^2$ là parabol $y = x^2$ được co lại còn một nửa bề rộng, và cũng là chính parabol đó được kéo giãn tới gấp bốn chiều cao. Theo cùng cách đó, với $x \ge 0$,
$$ \sqrt{4x} = \sqrt4 \cdot \sqrt x = 2\sqrt x. $$
@fig:tr-squares cho thấy cả hai trường hợp. Hơn nữa, mọi parabol $y = ax^2$ với $a > 0$ có cùng một hình dạng. Để thấy điều này, ta phóng parabol $y = x^2$ từ gốc tọa độ với hệ số $\frac1a$ theo cả hai phương. Điểm $(p, p^2)$ đi tới $\left(\frac pa, \frac{p^2}{a}\right)$. Với $u = \frac pa$, đó là điểm $(u, au^2)$, vì $a\left(\frac pa\right)^2 = \frac{p^2}{a}$. Vậy mỗi parabol đó là parabol $y = x^2$ được nhìn ở một tỉ lệ khác.

::: figure fig:tr-squares {fig=s17-tr-squares width=1}
(a) $y = x^2$ (nét liền) và $y = (2x)^2 = 4x^2$ (nét đứt). Phép co lại còn một nửa bề rộng và phép kéo giãn tới gấp bốn chiều cao cho cùng một đường cong. (b) $y = \sqrt x$ (nét liền) và $y = \sqrt{4x} = 2\sqrt x$ (nét đứt).
:::

::: proposition prop:tr-power-stretch (Co giãn các lũy thừa)
Cho $n$ là một số nguyên dương, $f(x) = x^n$, và $b > 0$. Khi đó $f(bx) = b^n f(x)$ với mọi $x$. Vậy với đồ thị của $y = x^n$, phép co giãn theo phương ngang với hệ số $\frac1b$ chính là phép co giãn theo phương thẳng đứng với hệ số $b^n$.
:::

::: proof
$f(bx) = (bx)^n = b^n x^n = b^n f(x)$, vì lũy thừa của một tích là tích của các lũy thừa.
:::

Hàm số $f$ của @fig:tr-shape không có tính chất nào như vậy. Các đồ thị $y = f(2x)$ và $y = 2f(x)$ của nó có tập xác định khác nhau, $\left[-\frac32, \frac32\right]$ và $[-3, 3]$, nên chúng khác nhau.

::: example ex:tr-replay
Một bản ghi âm cho áp suất không khí $P(t)$ tại micrô $t$ giây sau khi bắt đầu. Khi phát với tốc độ gấp đôi, âm thanh tại thời điểm $t$ là âm thanh của bản ghi tại thời điểm $2t$, nên nó là $P(2t)$. Đồ thị bị co lại còn một nửa bề rộng. Một bản ghi dài 60 giây chỉ phát trong 30 giây, vì $P(2t)$ cần $0 \le 2t \le 60$. Mỗi sóng dài bằng một nửa, nên âm thanh cao hơn.
:::

::: pitfall pit:tr-factor-direction (Hệ số của một phép co giãn theo phương ngang)
Đồ thị của $f(3x)$ hẹp hơn đồ thị của $f$ ba lần, không phải rộng hơn ba lần. Điểm của $f$ tại $x = 6$ đi tới $x = 2$, vì $3 \cdot 2 = 6$. Như đối với các phép tịnh tiến, hãy kiểm tra bằng một điểm: hàm số mới làm ở đâu điều mà $f$ làm tại $p$? Giải phương trình $3x = p$.
:::

::: check chk:tr-stretch
1. Điểm $(4, -2)$ nằm trên đồ thị của $f$. Điểm nào nằm trên đồ thị của $y = 3f(x)$, và điểm nào nằm trên đồ thị của $y = f(4x)$?
2. Tập xác định của $f$ là $[-2, 6]$ và tập giá trị của nó là $[1, 5]$. Tìm tập xác định và tập giá trị của $y = \frac12 f(x)$ và của $y = f(2x)$.
3. Chứng tỏ rằng $\left(\frac x3\right)^2 = \frac19 x^2$. Mô tả đồ thị của $y = \frac19 x^2$ theo hai cách.
4. Đồ thị của $y = \sqrt{9x}$ có phải là ảnh của đồ thị của $y = \sqrt x$ qua một phép co giãn theo phương thẳng đứng không? Với hệ số nào?
:::
