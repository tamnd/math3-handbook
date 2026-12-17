---
title: "Điểm gấp và bậc thang"
source: content/S24-precalculus/01-twelve-functions/04-twf-corners-steps.md
source_hash: "c56cf6d3"
translator: agent
reviewed_by: ""
---

Hai trong mười hai hàm số được cho bởi các quy tắc khác nhau trên các phần khác nhau của trục số: hàm giá trị tuyệt đối và hàm phần nguyên. Đồ thị của chúng có một điểm gấp và những bước nhảy, và cả hai đều hữu ích trong các mô hình.

## Giá trị tuyệt đối

Hàm giá trị tuyệt đối của S17 được cho bởi hai phần:
$$ |x| = \begin{cases} x & \text{nếu } x \ge 0, \\ -x & \text{nếu } x < 0. \end{cases} $$
Nó là khoảng cách từ $x$ đến 0 trên trục số. Đồ thị của nó, ở bên trái của @fig:twf-abs-floor, gồm hai nửa đường thẳng: đường thẳng $y = -x$ ở bên trái trục $y$ và đường thẳng $y = x$ ở bên phải. Chúng gặp nhau tại gốc tọa độ, tạo thành một điểm gấp. Hàm số xác định với mọi số thực, tập giá trị là tập các số $y \ge 0$, và không điểm duy nhất là $x = 0$. Nó nghịch biến khi $x \le 0$ và đồng biến khi $x \ge 0$.

::: figure fig:twf-abs-floor {fig=s24-twf-abs-floor width=0.95}
Bên trái là đồ thị của $y = |x|$, với điểm gấp tại gốc tọa độ. Bên phải là đồ thị của $y = \lfloor x \rfloor$. Mỗi bậc chứa đầu mút trái (chấm tô đặc) và không chứa đầu mút phải (chấm rỗng).
:::

::: proposition prop:twf-abs-root (Giá trị tuyệt đối là một căn)
Với mọi số thực $x$, $|x| = \sqrt{x^2}$ và $|-x| = |x|$. Vậy hàm giá trị tuyệt đối là hàm số chẵn.
:::

::: proof
Số $\sqrt{x^2}$ là số $y \ge 0$ sao cho $y^2 = x^2$. Số $|x|$ thỏa mãn $\ge 0$, và $|x|^2 = x^2$, vì $|x|$ bằng $x$ hoặc $-x$. Vậy $|x| = \sqrt{x^2}$. Khi đó $|-x| = \sqrt{(-x)^2} = \sqrt{x^2} = |x|$.
:::

Parabol $y = x^2$ tròn trịa tại đỉnh, nhưng đồ thị của $|x|$ có một điểm gấp nhọn. Chương 9 đo độ dốc của một đồ thị bằng hệ số góc. Tại điểm gấp của $|x|$, hệ số góc nhảy từ $-1$ lên 1, và đồ thị không có hệ số góc tại điểm gấp.

## Hàm phần nguyên

Phần nguyên của một số thực $x$ là số nguyên lớn nhất nhỏ hơn hoặc bằng $x$. Nó được viết là $\lfloor x \rfloor$. Chẳng hạn, $\lfloor 2.7 \rfloor = 2$, $\lfloor 2 \rfloor = 2$ và $\lfloor -2.3 \rfloor = -3$. Trên trục số, $\lfloor x \rfloor$ là số nguyên gần nhất ở bên trái $x$, hoặc chính $x$ khi $x$ là số nguyên.

Đồ thị của $\lfloor x \rfloor$, ở bên phải của @fig:twf-abs-floor, là một cầu thang. Trên khoảng $n \le x < n + 1$, hàm số có giá trị không đổi $n$. Tại mỗi số nguyên, giá trị nhảy lên 1. Chấm tô đặc ở đầu mút trái của mỗi bậc cho thấy $\lfloor n \rfloor = n$, và chấm rỗng ở đầu mút phải cho thấy bậc đó không chứa điểm $(n + 1, n)$.

::: proposition prop:twf-floor (Giữa $x - 1$ và $x$)
Với mọi số thực $x$,
$$ x - 1 < \lfloor x \rfloor \le x. $$
:::

::: proof
Đặt $n = \lfloor x \rfloor$. Theo định nghĩa, $n \le x$. Số $n + 1$ là một số nguyên lớn hơn $n$, nên nó không thỏa mãn $\le x$, vì $n$ là số lớn nhất như vậy. Vậy $n + 1 > x$, tức là $n > x - 1$.
:::

Vậy cầu thang nằm giữa các đường thẳng $y = x - 1$ và $y = x$. Hàm phần nguyên xác định với mọi số thực. Tập giá trị của nó là tập mọi số nguyên. Các không điểm của nó là các số $x$ với $0 \le x < 1$: cả một khoảng không điểm. Nó không bao giờ giảm: nếu $a < b$ thì $\lfloor a \rfloor \le \lfloor b \rfloor$. Nhưng nó không đồng biến theo nghĩa chặt, vì nó không đổi trên mỗi bậc.

::: pitfall pit:twf-floor-negative (Phần nguyên của một số âm)
Phần nguyên không phải là “số bị cắt bỏ phần thập phân”. Với $2.7$ hai cách cho cùng kết quả: cả hai đều cho 2. Với $-2.3$, cắt bỏ phần thập phân cho $-2$, nhưng $-2 > -2.3$, nên $-2$ không nằm bên trái $-2.3$. Phần nguyên là $\lfloor -2.3 \rfloor = -3$. Tương tự, $\lfloor -0.5 \rfloor = -1$ trong khi $\lfloor 0.5 \rfloor = 0$. Vậy hàm phần nguyên không chẵn cũng không lẻ.
:::

## Làm tròn

Để làm tròn một số đến số nguyên gần nhất, ta lấy số nguyên gần nó nhất, và làm tròn lên khi số đó nằm chính giữa. Với hàm phần nguyên, việc này chỉ là một công thức:
$$ r(x) = \left\lfloor x + \tfrac{1}{2} \right\rfloor. $$

::: example ex:twf-round (Làm tròn bằng phần nguyên)
$r(1.3) = \lfloor 1.8 \rfloor = 1$, $r(1.7) = \lfloor 2.2 \rfloor = 2$, và $r(2.5) = \lfloor 3 \rfloor = 3$. Theo @prop:twf-floor, $x + \frac{1}{2} - 1 < r(x) \le x + \frac{1}{2}$, nên $|r(x) - x| \le \frac{1}{2}$: phép làm tròn dịch chuyển một số đi nhiều nhất một nửa. @fig:twf-round vẽ đồ thị của $r$. Đó là cầu thang phần nguyên tịnh tiến sang trái $\frac{1}{2}$.
:::

::: figure fig:twf-round {fig=s24-twf-round width=0.55}
Đồ thị của $r(x) = \lfloor x + \frac{1}{2} \rfloor$, phép làm tròn đến số nguyên gần nhất. Mỗi bậc chạy từ $n - \frac{1}{2}$ đến $n + \frac{1}{2}$, và luôn cách đường nét đứt $y = x$ không quá $\frac{1}{2}$.
:::

## Giá cước theo khối lượng

Nhiều mức giá tăng theo bậc. Một dịch vụ bưu chính có thể tính cước theo mỗi 20 g khối lượng của lá thư, trong đó mỗi khối 20 g đã bắt đầu đều được tính trọn. Một nhà để xe có thể tính tiền cho mỗi giờ đã bắt đầu.

::: example ex:twf-postage (Một lá thư theo khối lượng)
Một lá thư có giá 1.20 euro cho mỗi khối 20 g đã bắt đầu. Một lá thư 45 g bắt đầu ba khối: 0 đến 20, 20 đến 40 và 40 đến 60. Vậy nó có giá $3 \times 1.20 = 3.60$ euro. Với khối lượng $w$ tính bằng gam không phải là bội của 20, số khối đã bắt đầu là $\left\lfloor \frac{w}{20} \right\rfloor + 1$, và giá cước là
$$ P(w) = 1.20 \left( \left\lfloor \tfrac{w}{20} \right\rfloor + 1 \right). $$
Với $w = 45$, công thức cho $1.20 \times (2 + 1) = 3.60$. Một lá thư đúng 40 g bắt đầu hai khối, nhưng công thức cho ba: bội của 20 cần một quy tắc riêng. @exr:twf-ceiling đưa ra một công thức duy nhất cho mọi khối lượng.
:::

::: check chk:twf-corners-steps
1. Tính $\lfloor 3.99 \rfloor$, $\lfloor -3.99 \rfloor$, $\lfloor \pi \rfloor$ và $\lfloor -\pi \rfloor$.
2. Giải $\lfloor x \rfloor = -2$, và vẽ tập nghiệm trên một trục số.
3. Giải $|x - 1| = 3$.
4. Trong @ex:twf-postage, một lá thư 59 g có giá bao nhiêu, và một lá thư 61 g có giá bao nhiêu?
:::
