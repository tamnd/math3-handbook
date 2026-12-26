---
title: Giới hạn của hàm số
source: content/N1-calculus/05-continuity/01-cont-function-limits.md
source_hash: "95e67385"
translator: agent
reviewed_by: ""
---

Công thức $f(x) = \dfrac{x^2 - 1}{x - 1}$ không cho giá trị nào tại $x = 1$, vì ở đó nó đòi tính $0/0$. Tại các điểm gần 1, nó cho giá trị mà không gặp khó khăn gì:

| $x$ | $0.9$ | $0.99$ | $0.999$ | $1.001$ | $1.01$ | $1.1$ |
| --- | --- | --- | --- | --- | --- | --- |
| $f(x)$ | $1.9$ | $1.99$ | $1.999$ | $2.001$ | $2.01$ | $2.1$ |

Các giá trị tiến gần đến 2 khi $x$ tiến gần đến 1, từ cả hai phía. Ở phổ thông, ta viết $\lim_{x \to 1} f(x) = 2$, và tìm nó bằng cách rút gọn: $f(x) = x + 1$ với $x \ne 1$. Một bảng số không chứng minh được giới hạn, vì nó chỉ cho thấy hữu hạn điểm. Ta cần một định nghĩa theo kiểu giới hạn của dãy (@def:sequence-limit), với khoảng cách từ $x$ đến 1 thay cho chỉ số $n$.

Lấy $f(x) = x^2$ gần $a = 1$, nơi các giá trị tiến gần đến $L = 1$. Ta đặt một câu hỏi có số cụ thể: $x$ phải gần 1 đến mức nào để $x^2$ cách 1 không quá $0.5$? Ta cần $0.5 < x^2 < 1.5$, tức là $0.707\dots < x < 1.224\dots$. Vậy mọi $x$ với $|x - 1| < 0.22$ đều thỏa mãn. Với dung sai $0.2$, cùng phép tính đó cho $0.894\dots < x < 1.095\dots$, và mọi $x$ với $|x - 1| < 0.09$ đều thỏa mãn. @fig:cont-epsilon-delta vẽ hai câu trả lời này thành hai hình chữ nhật. Dung sai trên các giá trị là một dải ngang có chiều cao $2\varepsilon$, còn các biến được phép là một dải dọc có chiều rộng $2\delta$. Trên dải dọc, đồ thị nằm trong hình chữ nhật là phần giao của hai dải.

::: figure fig:cont-epsilon-delta {fig=n1-epsilon-delta width=1}
Đồ thị của $x^2$ gần $a = 1$, với $L = 1$. Dải ngang chứa các giá trị cách $L$ không quá $\varepsilon$. Trên dải dọc có chiều rộng $2\delta$, đồ thị nằm trong hình chữ nhật. (a) Với $\varepsilon = 0.5$, mọi $\delta \le 0.22$ đều thỏa mãn. (b) Với $\varepsilon = 0.2$ nhỏ hơn, hình chữ nhật phải hẹp hơn, $\delta \le 0.095$.
:::

Một $\varepsilon$ nhỏ hơn đòi một $\delta$ nhỏ hơn. Giới hạn là $L$ khi ta trả lời được với mọi $\varepsilon$. Có hai chi tiết cần cẩn thận. Hàm không nhất thiết xác định tại $a$, và giá trị của nó tại đó không đóng vai trò gì, nên ta chỉ xét $x \ne a$. Và phải có các điểm của miền xác định ở gần $a$, nếu không thì câu hỏi trở nên rỗng.

::: definition def:function-limit (Giới hạn của hàm số)
Cho $D$ là một tập hợp số thực, $f : D \to \mathbb{R}$ là một hàm, và $a$ là một số thực sao cho mỗi khoảng $(a - r, a + r)$ với $r > 0$ chứa một điểm của $D$ khác $a$. Số $L$ là **giới hạn của hàm số** $f$ tại $a$, viết là $\lim_{x \to a} f(x) = L$ hay $f(x) \to L$ khi $x \to a$, nếu với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho
$$ |f(x) - L| < \varepsilon \quad\text{với mọi } x \in D \text{ mà } 0 < |x - a| < \delta . $$ {#eq:cont-limit-def}
:::

::: lean def:function-limit
:::

Điều kiện $0 < |x - a|$ loại bỏ chính điểm $a$. Điều kiện về $a$ đúng với mọi điểm của một khoảng có nhiều hơn một điểm, và với mọi đầu mút của khoảng đó. Vậy với các hàm trên khoảng, nó không phải là một hạn chế. Nhờ điều kiện này, một hàm có nhiều nhất một giới hạn tại $a$.

::: proposition prop:cont-limit-unique (Giới hạn là duy nhất)
Nếu $\lim_{x \to a} f(x) = L$ và $\lim_{x \to a} f(x) = M$ thì $L = M$.
:::

::: proof
Giả sử $L \ne M$, và đặt $\varepsilon = |L - M|/2 > 0$. Hai giới hạn cho hai số $\delta_1$ và $\delta_2$. Gọi $\delta$ là số nhỏ hơn trong hai số đó, và chọn một điểm $x \in D$ với $0 < |x - a| < \delta$; điểm này tồn tại nhờ điều kiện về $a$. Khi đó $|L - M| \le |L - f(x)| + |f(x) - M| < 2\varepsilon = |L - M|$, vô lý.
:::

::: lean prop:cont-limit-unique
:::

Chứng minh $\lim_{x \to a} f(x) = L$ là đưa ra một cách biến mỗi $\varepsilon$ thành một $\delta$. Ta tìm cách đó như với dãy: viết $|f(x) - L|$ thành tích của thừa số $|x - a|$ với một biểu thức nào đó, rồi chặn biểu thức ấy.

::: example ex:cont-limit-proofs (Giới hạn từ định nghĩa)
1. $\lim_{x \to 3} (2x + 1) = 7$. Ở đây $|(2x + 1) - 7| = 2|x - 3|$. Cho $\varepsilon > 0$, đặt $\delta = \varepsilon/2$. Nếu $0 < |x - 3| < \delta$ thì $|(2x + 1) - 7| < 2\delta = \varepsilon$.
2. $\lim_{x \to 1} x^2 = 1$. Ở đây $|x^2 - 1| = |x - 1|\,|x + 1|$. Thừa số thứ hai không phải hằng số, nên trước hết ta giữ $x$ ở gần 1: nếu $|x - 1| < 1$ thì $0 < x < 2$ và $|x + 1| < 3$. Cho $\varepsilon > 0$, đặt $\delta = \min(1, \varepsilon/3)$. Nếu $0 < |x - 1| < \delta$ thì $|x^2 - 1| < 3\delta \le \varepsilon$. Với $\varepsilon = 0.5$, cách này cho $\delta = 1/6$, nhỏ hơn $\delta \approx 0.22$ tốt nhất của @fig:cont-epsilon-delta. Bất kỳ $\delta$ nào thỏa mãn đều dùng được.
3. $\lim_{x \to 1} \dfrac{x^2 - 1}{x - 1} = 2$. Với $x \ne 1$, hàm bằng $x + 1$, nên $|f(x) - 2| = |x - 1|$ và $\delta = \varepsilon$ thỏa mãn. Định nghĩa không bao giờ xét $x = 1$.
4. $\lim_{x \to 2} \dfrac1x = \dfrac12$. Ở đây $\left|\dfrac1x - \dfrac12\right| = \dfrac{|x - 2|}{2|x|}$. Nếu $|x - 2| < 1$ thì $x > 1$ và phân số nhỏ hơn $|x - 2|/2$. Vậy $\delta = \min(1, 2\varepsilon)$ thỏa mãn.
:::

::: example ex:cont-no-limit (Một hàm không có giới hạn)
Cho $H(x) = 0$ với $x < 0$ và $H(x) = 1$ với $x \ge 0$. Ta chứng minh $H$ không có giới hạn tại 0. Giả sử $\lim_{x \to 0} H(x) = L$, và lấy $\varepsilon = \tfrac12$. Mỗi khoảng $(-\delta, \delta)$ chứa một điểm $x < 0$ với $H(x) = 0$ và một điểm $x > 0$ với $H(x) = 1$. Cả hai giá trị đều phải cách $L$ không quá $\tfrac12$, nên $1 = |1 - 0| < \tfrac12 + \tfrac12$, vô lý.
:::

Hàm $H$ không có giới hạn vì nó làm hai việc khác nhau ở hai phía của 0. Mỗi phía riêng rẽ đều có dáng điệu tốt, và một giới hạn một phía chỉ nhìn một phía. @fig:cont-one-sided vẽ một hàm mà hai phía tiến đến hai độ cao khác nhau.

::: figure fig:cont-one-sided {fig=n1-one-sided-limits width=0.8}
Hàm $f(x) = 1 + x^2/2$ với $x < 1$ và $f(x) = x - \tfrac12$ với $x \ge 1$. Từ bên trái, các giá trị tiến đến $\tfrac32$ (chấm rỗng); từ bên phải, chúng tiến đến $\tfrac12$, cũng là $f(1)$ (chấm đặc). Hai giới hạn một phía tồn tại và khác nhau, nên $\lim_{x \to 1} f(x)$ không tồn tại.
:::

::: definition def:one-sided-limit (Giới hạn một phía)
Cho $f : D \to \mathbb{R}$, và cho $a$ là một số sao cho mỗi khoảng $(a, a + r)$ với $r > 0$ chứa một điểm của $D$. Số $L$ là **giới hạn một phía** bên phải của $f$ tại $a$, viết là $\lim_{x \to a^+} f(x) = L$, nếu với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $|f(x) - L| < \varepsilon$ với mọi $x \in D$ mà $a < x < a + \delta$. Giới hạn bên trái, $\lim_{x \to a^-} f(x)$, định nghĩa tương tự với $a - \delta < x < a$.
:::

::: lean def:one-sided-limit
:::

Với hàm $H$ ở trên, $\lim_{x \to 0^-} H(x) = 0$ và $\lim_{x \to 0^+} H(x) = 1$: ở mỗi phía hàm là hằng số, và mọi $\delta$ đều thỏa mãn. Tại một đầu mút của một khoảng chỉ có một phía. Chẳng hạn $\lim_{x \to 0^+} \sqrt x = 0$, vì $\sqrt x < \varepsilon$ khi $0 < x < \varepsilon^2$.

::: proposition prop:cont-two-sides (Giới hạn là hai giới hạn một phía bằng nhau)
Giả sử mỗi khoảng $(a - r, a + r)$ chứa các điểm của $D$ ở cả hai phía của $a$. Khi đó $\lim_{x \to a} f(x) = L$ khi và chỉ khi cả hai giới hạn một phía tại $a$ tồn tại và bằng $L$.
:::

::: proof
Nếu $\lim_{x \to a} f(x) = L$ thì $\delta$ ứng với một $\varepsilon$ dùng được cho mỗi phía, vì $a < x < a + \delta$ và $a - \delta < x < a$ đều kéo theo $0 < |x - a| < \delta$. Ngược lại, giả sử hai giới hạn một phía đều bằng $L$, và cho $\varepsilon > 0$. Hai phía cho $\delta_1$ và $\delta_2$. Với $\delta = \min(\delta_1, \delta_2)$, mỗi $x$ mà $0 < |x - a| < \delta$ nằm ở một trong hai phía, nên $|f(x) - L| < \varepsilon$.
:::

::: lean prop:cont-two-sides
:::

Loại giới hạn cuối cùng cho $x$ tăng không bị chặn. Hàm $f(x) = \dfrac{2x + 1}{x + 1}$ có các giá trị $1.5$, $1.833\dots$, $1.990\dots$ tại $x = 1, 5, 100$. Chúng tiến đến 2, và @fig:cont-limit-at-infinity cho thấy đồ thị đi vào một dải quanh mức 2 và ở lại trong dải đó. Bây giờ câu hỏi không còn là “gần $a$ đến mức nào” mà là “lớn đến mức nào”.

::: figure fig:cont-limit-at-infinity {fig=n1-limit-at-infinity width=0.8}
Đồ thị của $f(x) = (2x + 1)/(x + 1) = 2 - 1/(x + 1)$. Với $\varepsilon = 0.2$, đồ thị nằm trong dải $|y - 2| < \varepsilon$ với mọi $x > M = 4$. Một $\varepsilon$ nhỏ hơn cần một $M$ lớn hơn.
:::

::: definition def:limit-at-infinity (Giới hạn tại vô cùng)
Cho $f : D \to \mathbb{R}$, trong đó $D$ không bị chặn trên. Số $L$ là **giới hạn tại vô cùng** của $f$, viết là $\lim_{x \to \infty} f(x) = L$, nếu với mỗi $\varepsilon > 0$ có một số $M$ sao cho $|f(x) - L| < \varepsilon$ với mọi $x \in D$ mà $x > M$. Giới hạn $\lim_{x \to -\infty} f(x)$ định nghĩa tương tự với $x < M$, cho một tập $D$ không bị chặn dưới.
:::

::: lean def:limit-at-infinity
:::

Với ví dụ trên, $|f(x) - 2| = \dfrac{1}{x + 1}$, và số này nhỏ hơn $\varepsilon$ khi $x > 1/\varepsilon - 1$. Vậy $M = 1/\varepsilon - 1$ thỏa mãn, và $\varepsilon = 0.2$ cho $M = 4$ như trong hình. Một dãy $(a_n)$ là một hàm trên tập $D = \{1, 2, 3, \dots\}$, và với dãy, @def:limit-at-infinity chính là @def:sequence-limit.

::: remark rem:cont-infinite-limits (Giới hạn vô cùng)
Một hàm cũng có thể tăng không bị chặn gần một điểm. Ta viết $\lim_{x \to a} f(x) = \infty$ nếu với mỗi số $K$ có một $\delta > 0$ sao cho $f(x) > K$ với mọi $x \in D$ mà $0 < |x - a| < \delta$. Chẳng hạn $\lim_{x \to 0} 1/x^2 = \infty$, với $\delta = 1/\sqrt K$ khi $K > 0$. Đổi lời theo cùng cách đó, ta được $\lim_{x \to \infty} f(x) = \infty$ và các dạng một phía. Giới hạn vô cùng là một cách để giới hạn không tồn tại, được mô tả chính xác hơn.
:::

::: pitfall pit:cont-plug-in
Ở phổ thông, ta thường tìm giới hạn bằng cách thay $x = a$ vào công thức. Đó không phải là định nghĩa, và cách này có thể cho đáp số sai. Với hàm $H$ của @ex:cont-no-limit, giá trị $H(0) = 1$ tồn tại, nhưng giới hạn thì không. Với $(x^2 - 1)/(x - 1)$, giới hạn tồn tại, nhưng giá trị thì không. Giới hạn chỉ xét các điểm gần $a$, và không bao giờ xét $a$. Cách thay $x = a$ cho kết quả đúng với các hàm liên tục của @sec:cont-continuity, và chỉ với chúng.
:::

::: check chk:cont-function-limits
1. Với $\lim_{x \to 4} (5 - 3x) = -7$, hãy cho một $\delta$ thỏa mãn với $\varepsilon = 0.03$, và một công thức cho $\delta$ theo $\varepsilon$.
2. Tìm $\lim_{x \to 0^-} \dfrac{|x|}{x}$ và $\lim_{x \to 0^+} \dfrac{|x|}{x}$. Giới hạn $\lim_{x \to 0} \dfrac{|x|}{x}$ có tồn tại không?
3. Với $\lim_{x \to \infty} \dfrac{x}{x + 3} = 1$, hãy tìm một $M$ thỏa mãn với $\varepsilon = 0.01$.
:::
