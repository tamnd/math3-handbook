---
title: Sự hồi quy
source: content/N10-dynamical-systems/11-ergodic-basics/06-erg-recurrence.md
source_hash: "c178c37c"
translator: agent
reviewed_by: ""
---

Các trung bình hỏi một quỹ đạo ghé thăm một miền thường xuyên đến mức nào. Một câu hỏi thô hơn hỏi nó có quay lại hay không. @fig:erg-recurrence theo dõi phép quay $(x, y) \mapsto (x + \sqrt2 - 1, \ y + \sqrt3 - 1)$ của xuyến $\mathbb{R}^2/\mathbb{Z}^2$ từ $(0, 0)$. Khoảng cách tới điểm xuất phát lập kỷ lục mới tại $n = 1, 3, 7, 19, 22, 34, 41, 1183, 1463, 2646, 4109$ với $n \le 5000$. Kỷ lục giảm từ $0.0223$ tại $n = 41$ xuống $0.0048$ tại $n = 4109$.

::: figure fig:erg-recurrence {fig=n10-erg-recurrence panels=2 width=1.0}
Quỹ đạo của $(0, 0)$ dưới $(x, y) \mapsto (x + \sqrt2 - 1, \ y + \sqrt3 - 1)$ trên xuyến, vẽ dưới dạng hình vuông $(-\frac12, \frac12]^2$ có tâm tại điểm xuất phát. (a)~$50$ điểm đầu tiên, với các lần quay lại gần nhất tính đến lúc đó được đánh dấu. (b)~Hình vuông cạnh $0.06$ quanh điểm xuất phát, với $16$ điểm của quỹ đạo với $n \le 5000$ nằm trong nó; các kỷ lục $41, 1183, 1463, 2646, 4109$ được ghi nhãn.
:::

::: definition def:erg-recurrent (Điểm hồi quy)
Một điểm $x$ là một **điểm hồi quy** của $f$ khi $x \in \omega(x)$, nghĩa là khi $f^{n_i}(x) \to x$ với một dãy $n_i \to \infty$ nào đó.
:::

Các điểm tuần hoàn là hồi quy, và mọi điểm của một phép quay vô tỉ cũng vậy. Với ánh xạ $S$ của @fig:erg-two-integrals chỉ có ba điểm bất động là hồi quy: mọi quỹ đạo khác rời điểm xuất phát của nó và dần tới $0$ hoặc $1$. Với ánh xạ nhân đôi, các điểm có quỹ đạo trù mật là hồi quy (so sánh @prop:symb-dense-orbit). Các điểm hồi quy đến từ những tập không thể làm nhỏ hơn.

::: definition def:erg-minimal-set (Tập cực tiểu)
Một tập $M \subseteq X$ là một **tập cực tiểu** của $f$ khi nó khác rỗng, đóng và bất biến, $f(M) \subseteq M$, và không có tập con thực sự nào của $M$ có cả ba tính chất này.
:::

::: proposition prop:erg-minimal-exists (Tập cực tiểu tồn tại)
Mọi tập con đóng bất biến khác rỗng $Y$ của $X$ chứa một tập cực tiểu. Nếu $M$ là một tập cực tiểu thì $\omega(x) = M$ với mọi $x \in M$, nên quỹ đạo của mỗi điểm của $M$ trù mật trong $M$.
:::

::: proof
Cho $\mathcal{F}$ là họ các tập con đóng bất biến khác rỗng của $Y$, sắp thứ tự theo quan hệ bao hàm ngược. Một xích $\mathcal{C}$ trong $\mathcal{F}$ có tính chất giao hữu hạn, vì hữu hạn tập bất kỳ của nó lồng nhau. Vì $X$ compact, giao của $\mathcal{C}$ khác rỗng. Giao này đóng và bất biến, nên nó là một chặn của $\mathcal{C}$ trong $\mathcal{F}$. Theo bổ đề Zorn (@thm:fld-zorn), $\mathcal{F}$ có một phần tử cực đại theo thứ tự này, và đó là một tập cực tiểu.

Cho $x \in M$. Quỹ đạo của $x$ nằm trong tập đóng $M$, nên $\omega(x) \subseteq M$. Theo nhận xét tại @eq:orb-omega-intersection, $\omega(x)$ khác rỗng, đóng và bất biến. Vậy $\omega(x) = M$.
:::

::: theorem thm:erg-birkhoff-recurrence (Định lý hồi quy Birkhoff)
Một ánh xạ liên tục của một không gian mêtric compact có một điểm hồi quy. Mọi điểm của một tập cực tiểu là hồi quy.
:::

::: proof
Theo @prop:erg-minimal-exists với $Y = X$ có một tập cực tiểu $M$, và mỗi $x \in M$ thỏa mãn $x \in M = \omega(x)$.
:::

Định lý không nói gì về thời gian cần để quay lại: trong @fig:erg-recurrence kỷ lục sau $41$ chỉ đến tại $1183$.

::: proposition prop:erg-minimal-rotation (Tập cực tiểu của phép quay và của phép dịch)
1. Với $\alpha$ vô tỉ, toàn bộ đường tròn là tập cực tiểu duy nhất của $R_\alpha$.
2. Với $\alpha = p/q$, các tập cực tiểu của $R_\alpha$ là các quỹ đạo tuần hoàn của nó.
3. Mọi quỹ đạo tuần hoàn của phép dịch $\sigma$ trên $\{0, 1\}^{\mathbb{N}}$ là một tập cực tiểu, còn toàn bộ không gian thì không.
:::

::: proof
1. Một tập đóng bất biến khác rỗng chứa quỹ đạo của một điểm của nó, quỹ đạo này trù mật theo @thm:orb-irrational-rotation, nên tập đó là đường tròn.
2. và 3. Một quỹ đạo tuần hoàn là hữu hạn, nên đóng, và bất biến. Mọi tập con bất biến chứa một điểm của nó đều chứa tất cả các điểm của nó. Vậy nó là cực tiểu. Với $R_{p/q}$ mọi điểm đều tuần hoàn, và một tập cực tiểu chứa một quỹ đạo, nên nó chính là quỹ đạo đó. Phép dịch đầy đủ chứa điểm bất động $000\ldots$, một tập đóng bất biến nhỏ hơn.
:::

Phép dịch cũng có những tập cực tiểu vô hạn, chẳng hạn bao đóng quỹ đạo của dãy $c_n = \lfloor (n + 1)\alpha \rfloor - \lfloor n\alpha \rfloor$ với $\alpha \in (0, 1)$ vô tỉ. Một điểm có quỹ đạo trù mật là hồi quy, nhưng bao đóng quỹ đạo của nó, tức toàn bộ không gian, không là cực tiểu.

@fig:erg-minimal cho thấy một đồng phôi đường tròn với số quay $\frac13$. Phép nâng của nó $F(x) = x + \frac13 + 0.03 \sin 6\pi x$ có $F' \ge 1 - 0.18\pi = 0.4345$. Quỹ đạo $\{0, \frac13, \frac23\}$ có nhân tử $(1 + 0.18\pi)^3 = 3.837$ và đẩy, còn $\{\frac16, \frac12, \frac56\}$ có nhân tử $(1 - 0.18\pi)^3 = 0.0820$ và hút. Đồ thị của $F^3 - 1$ chỉ gặp đường chéo tại sáu điểm này. Mọi quỹ đạo khác dần tới chu trình hút (@prop:rotn-rational-limit), và quỹ đạo của $0.02$ cách nó không quá $10^{-6}$ sau $30$ bước. Vậy các tập cực tiểu là hai chu trình, và các điểm hồi quy là sáu điểm của chúng.

::: figure fig:erg-minimal {fig=n10-erg-minimal panels=2 width=1.0}
Đồng phôi đường tròn $f(x) = x + \frac13 + 0.03 \sin 6\pi x \bmod 1$. (a)~$F^3(x) - 1$ theo $x$ cùng với đường chéo; chúng gặp nhau tại sáu điểm của hai chu trình. (b)~Đường tròn với chu trình đẩy $\{0, \frac13, \frac23\}$, chu trình hút $\{\frac16, \frac12, \frac56\}$ và quỹ đạo của $0.02$.
:::

Các bước đi ngẫu nhiên cũng quay lại, và ở đó thời gian quay lại trung bình có một công thức. Cho $P$ là một xích chính quy (@def:regular-chain) với trạng thái dừng $\mathbf{q}$ (@def:steady-state). Bổ đề Kac nói rằng một xích bắt đầu tại trạng thái $i$ quay lại $i$ sau một thời gian ngẫu nhiên có trung bình $1/q_i$. Với xích hai trạng thái của @ex:mk-two-state, với $\mathbf{q} = (b, a)/(a + b)$, thời gian quay lại trung bình về trạng thái thứ nhất là $1 + a/b$ (@exr:erg-kac-two-state). Các trạng thái hiếm cần lâu để quay lại, đúng theo tỉ lệ.

::: check chk:erg-recurrence
1. Tìm các tập cực tiểu và các điểm hồi quy của ánh xạ $x \mapsto x^2$ của $[0, 1]$.
2. Tập $\{0\} \cup \{1/n : n \ge 1\}$ có là một tập cực tiểu của một ánh xạ liên tục nào đó từ nó vào chính nó không?
3. Một tập cực tiểu của một đồng phôi của một không gian liên thông không nhất thiết liên thông. Hãy cho một ví dụ từ mục này.
:::
