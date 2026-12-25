---
title: Hàm siêu điều hòa và tính hồi quy
source: content/P4-stochastic-processes/03-harmonic-drift/03-drift-superharmonic.md
source_hash: "fc4cd027"
translator: agent
reviewed_by: ""
---

Trong @thm:drift-minimal-solution, một bất đẳng thức là đủ. Bây giờ ta đặt tên cho các hàm thỏa mãn bất đẳng thức này, và theo dõi chúng dọc theo một quỹ đạo.

::: definition def:drift-superharmonic (Hàm siêu điều hòa của xích)
Cho $D \subseteq S$. Một hàm $f : S \to \mathbb{R}$ là siêu điều hòa trên $D$ nếu $\sum_y P(x, y) |f(y)| < \infty$ và $Pf(x) \le f(x)$ với mỗi $x \in D$. Nếu $D = S$ thì $f$ là một **hàm siêu điều hòa của xích** với ma trận $P$.
:::

::: lean def:drift-superharmonic
:::

Với mỗi $A \subseteq S$, xác suất chạm $h(x) = \mathbb{P}_x(\tau_A < \infty)$ là siêu điều hòa: nó điều hòa ngoài $A$, và trên $A$ ta có $Ph \le 1 = h$.

::: lemma lem:drift-supermartingale (Hàm siêu điều hòa dọc theo một quỹ đạo) {lean="none: chứng minh cần tính Markov của phân phối quỹ đạo của một xích ở dạng dùng được, mà Mathlib không có"}
Cho $F \subseteq S$, và cho $V : S \to [0, \infty)$ siêu điều hòa trên $S \setminus F$. Dưới mỗi $\mathbb{P}_x$, quá trình $V(X_{n \wedge \tau_F})$ là một martingale trên không âm. Nó hội tụ hầu chắc chắn đến một giới hạn hữu hạn, và
$$ \mathbb{E}_x\big[ V(X_{\tau_F}) \mathbf{1}_{\{\tau_F < \infty\}} \big] \le V(x) . $$ {#eq:drift-stopped}
:::

::: proof
Đặt $M_n = V(X_{n \wedge \tau_F})$. Trên $\{\tau_F \le n\}$ ta có $M_{n+1} = M_n$. Trên $\{\tau_F > n\}$, trạng thái $X_n$ không thuộc $F$, nên tính Markov cho $\mathbb{E}_x[M_{n+1} \mid \mathcal{F}_n] = PV(X_n) \le V(X_n) = M_n$. Vậy $\mathbb{E}_x[M_{n+1}] \le \mathbb{E}_x[M_n] \le V(x)$ theo quy nạp. Mỗi $M_n$ khả tích, và $M$ là một martingale trên. Theo @prop:mconv-supermartingale, nó hội tụ hầu chắc chắn đến một giới hạn có trung bình không vượt quá $V(x)$, nên giới hạn đó hữu hạn. Trên $\{\tau_F < \infty\}$, giới hạn là $V(X_{\tau_F})$.
:::

Với $F = \emptyset$, bổ đề nói rằng $V(X_n)$ hội tụ với mỗi hàm siêu điều hòa không âm $V$ của xích. Chứng minh trong P3 dựa trên định lý hội tụ Doob (@thm:mconv-doob). Một xích hồi quy thăm mỗi trạng thái hết lần này đến lần khác, và điều này không để lại cho $V$ một lựa chọn nào.

::: theorem thm:drift-recurrence-superharmonic (Tính hồi quy và hàm siêu điều hòa) {lean="none: chứng minh dựa vào hàm siêu điều hòa dọc theo một quỹ đạo và lý thuyết hồi quy cho xích, mà Lean chưa có"}
Cho $P$ tối giản. Khi đó $P$ hồi quy khi và chỉ khi mọi hàm siêu điều hòa không âm của $P$ đều là hằng.
:::

::: proof
Cho $P$ hồi quy, và cho $f \ge 0$ siêu điều hòa. Cố định $x$ và $y$. Dưới $\mathbb{P}_x$, dãy $f(X_n)$ hội tụ hầu chắc chắn, theo @lem:drift-supermartingale. Xích thăm $x$ và $y$ vô hạn lần (@prop:cmc-recurrent-closed). Vậy giới hạn bằng $f(x)$, và nó cũng bằng $f(y)$. Do đó $f(x) = f(y)$.

Ngược lại, giả sử mọi hàm siêu điều hòa không âm đều là hằng. Cố định một trạng thái $a$. Hàm $f(x) = \mathbb{P}_x(\tau_a < \infty)$ siêu điều hòa với $f(a) = 1$, nên $f = 1$. Khi đó $\mathbb{P}_a(\tau_a^+ < \infty) = Pf(a) = 1$. Vậy $a$ hồi quy, và theo @prop:markov-recurrence-class mọi trạng thái đều hồi quy.
:::

Với bước ngẫu nhiên đơn giản trên $\mathbb{Z}$, vốn hồi quy, định lý này nói rằng một hàm với $f(x) \ge \frac12 (f(x + 1) + f(x - 1))$ với mọi $x$ là hằng nếu nó không âm. Một hàm như vậy là lõm, và một hàm lõm trên $\mathbb{Z}$ không phải hằng thì tiến đến $-\infty$ về một phía.

## Hàm điều hòa bị chặn

::: proposition prop:drift-liouville (Hàm điều hòa bị chặn của một xích hồi quy) {lean="none: chứng minh dựa vào mối liên hệ giữa tính hồi quy và hàm siêu điều hòa, mà Lean chưa có"}
Cho $P$ tối giản và hồi quy. Khi đó mọi hàm điều hòa bị chặn của $P$ đều là hằng.
:::

::: proof
Cho $|f| \le M$ và $Pf = f$. Khi đó $f + M$ không âm và điều hòa, nên nó là hằng theo @thm:drift-recurrence-superharmonic.
:::

**Tính chất Liouville của xích** là khẳng định rằng mọi hàm điều hòa bị chặn của xích đều là hằng. Cái tên đến từ định lý Liouville về các hàm nguyên bị chặn. Theo mệnh đề trên, mỗi xích tối giản hồi quy đều có tính chất này. Một xích tạm thời có thể có hoặc không có nó.

::: example ex:drift-outward (Hai bước ngẫu nhiên tạm thời)
1. Cho $\frac12 < p < 1$, và xét bước ngẫu nhiên trên $\mathbb{Z}$ với xác suất bước lên không đổi $p$. Với $r = (1 - p)/p < 1$, các hàm điều hòa của nó là $\alpha + \beta r^x$. Hàm này bị chặn khi $x \to -\infty$ chỉ khi $\beta = 0$. Vậy bước ngẫu nhiên này là tạm thời và có tính chất Liouville.
2. Bước ngẫu nhiên hướng ra ngoài trên $\mathbb{Z}$ bước lên với xác suất $0.6$ tại $x > 0$, với xác suất $0.4$ tại $x < 0$ và với xác suất $\frac12$ tại $0$. Đặt
$$ h(x) = 1 - \tfrac12 \big(\tfrac23\big)^{x} \ (x \ge 0) , \qquad h(x) = \tfrac12 \big(\tfrac23\big)^{|x|} \ (x < 0) . $$ {#eq:drift-outward}
Tại $x > 0$, hàm $(\frac23)^x$ điều hòa, theo phần đầu với $p = 0.6$. Trường hợp $x < 0$ suy ra nhờ tính đối xứng, vì $h(-x) = 1 - h(x)$. Tại $0$ ta có $\frac12 (h(1) + h(-1)) = \frac12 (\frac23 + \frac13) = \frac12 = h(0)$. Vậy $h$ bị chặn, điều hòa và không phải hằng.
:::

Martingale $h(X_n)$ của bước ngẫu nhiên hướng ra ngoài hội tụ về $1$ khi bước ngẫu nhiên đi ra $+\infty$, và về $0$ khi nó đi ra $-\infty$ (@fig:drift-supermartingale). Giới hạn $\mathbf{1}_{\{X_n \to \infty\}}$ của nó bị chặn, nên $h(x) = \mathbb{P}_x(X_n \to \infty)$ theo định lý hội tụ bị trội. Một hàm điều hòa bị chặn không phải hằng đến từ hai cách khác nhau để đi ra vô cùng.

::: figure fig:drift-supermartingale {fig=p4-drift-supermartingale width=1.0 panels=2}
Các martingale trên không âm thì ổn định dần. (a) Năm quỹ đạo của $(\frac23)^{X_n}$ cho bước ngẫu nhiên phản xạ với $p = 0.6$ từ $2$. Bước ngẫu nhiên đi ra vô cùng, và các giá trị tiến đến $0$. (b) Sáu quỹ đạo của $h(X_n)$ cho bước ngẫu nhiên hướng ra ngoài từ $0$, với $h$ lấy từ @eq:drift-outward. Mỗi quỹ đạo tiến đến $0$ hoặc đến $1$.
:::

::: check chk:drift-superharmonic
1. Hãy chứng tỏ rằng cực tiểu của hai hàm siêu điều hòa của $P$ là một hàm siêu điều hòa.
2. Bước ngẫu nhiên phản xạ với $p = 0.6$ là tạm thời. Hãy cho một hàm siêu điều hòa không âm không phải hằng.
3. Chứng minh của @thm:drift-recurrence-superharmonic dùng $f \ge 0$ ở đâu? Hãy dùng $f(x) = x$ trên $\mathbb{Z}$ để chứng tỏ rằng điều kiện này là cần thiết.
:::
