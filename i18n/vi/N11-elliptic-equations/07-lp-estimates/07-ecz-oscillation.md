---
title: "Dao độ bị chặn"
source: content/N11-elliptic-equations/07-lp-estimates/07-ecz-oscillation.md
source_hash: "b572c906"
translator: agent
reviewed_by: ""
---

## Điều gì thay cho một cận

Với $p = \infty$ bất đẳng thức sai (@prop:ecz-endpoint), nhưng $\partial_{12} u$ không thể tệ hơn một lôgarit. Để nói chính xác điều này, ta cần một đại lượng hữu hạn với $\log r$ và không thay đổi khi ta cộng thêm một hằng số. Đó là dao độ trung bình $\frac{1}{|Q|} \int_Q |w - w_Q| \, dx$ trên các hình lập phương.

Với $w = \log |x|$, đại lượng này bị chặn bởi cùng một số trên mọi hình lập phương: một phép đổi thang cộng một hằng số vào $w$, và các hằng số không được tính. Trên một hình lập phương ở xa $0$ so với cạnh của hình, $w$ gần như không đổi. Ở đây ta cần hai sự kiện. Toán tử $T$ biến các hàm bị chặn thành các hàm có dao độ trung bình bị chặn. Và các hàm như vậy vẫn khả tích ngay cả sau khi ta lấy hàm mũ.

::: proposition prop:ecz-bounded-oscillation (Vế phải bị chặn)
Tồn tại một hằng số $C$ chỉ phụ thuộc vào $n$ sao cho với $f \in L^2(\mathbb{R}^n) \cap L^\infty(\mathbb{R}^n)$ và mọi hình lập phương $Q$,
$$ \frac{1}{|Q|} \int_Q |Tf - (Tf)_Q| \, dx \le C \, \lVert f \rVert_\infty . $$ {#eq:ecz-bounded-oscillation}
:::

::: proof
Gọi $y_Q$ là tâm và $s$ là cạnh của $Q$, và gọi $B$ là hình cầu quanh $y_Q$ với bán kính $s \sqrt n$. Viết $f = f_1 + f_2$ với $f_1 = f$ trên $B$ và $f_1 = 0$ ở ngoài. Với phần gần, dùng bất đẳng thức Cauchy-Schwarz và cận trong $L^2$:
$$ \frac{1}{|Q|} \int_Q |T f_1| \, dx \le \Big( \frac{1}{|Q|} \int |T f_1|^2 \, dx \Big)^{1/2} \le \Big( \frac{|B|}{|Q|} \Big)^{1/2} \lVert f \rVert_\infty . $$
Với phần xa, đặt $m = \int_{\mathbb{R}^n \setminus B} K(y_Q - y) f(y) \, dy$. Đại lượng này hữu hạn, vì $K$ và $f$ thuộc $L^2$ ở đó. Theo @eq:ecz-off-support và @eq:ecz-kernel-difference, với vai trò của $x$ và $y$ đổi cho nhau, với hầu hết mọi $x \in Q$,
$$ |T f_2(x) - m| \le \lVert f \rVert_\infty \int_{|y - y_Q| > s\sqrt n} \frac{C s}{|y - y_Q|^{n+1}} \, dy \le C \, \lVert f \rVert_\infty . $$
Vậy trung bình của $|Tf - m|$ trên $Q$ không vượt quá $C \lVert f \rVert_\infty$. Với mọi hằng số $m$, trung bình của $|w - w_Q|$ không vượt quá hai lần trung bình của $|w - m|$.
:::

## Hàm mũ

@fig:ecz-oscillation cho thấy lôgarit trên khoảng đơn vị. Tập mà trên đó hàm này vượt trung bình của nó một lượng lớn hơn $s$ có độ đo giảm như $e^{-s}$. Bổ đề tiếp theo nói rằng đây là trường hợp xấu nhất cho mọi hàm có dao độ trung bình bị chặn. Chứng minh dùng các hình lập phương dừng lặp đi lặp lại, mỗi lần bên trong các hình của lần trước.

::: figure fig:ecz-oscillation {fig=n11-ecz-oscillation width=0.95}
Hàm $w = \log \frac1x$ trên $Q_0 = (0, 1)$. (a) $w$ với trung bình $1$ của nó trên $Q_0$, và các trung bình trên $(0, \frac12)$ và $(0, \frac14)$, tăng thêm $\log 2$ ở mỗi bước. (b) Độ đo của tập mà trên đó $|w - 1| > s$, trên thang lôgarit. Với $s \ge 1$, độ đo này là $e^{-1-s}$.
:::

::: lemma lem:ecz-exponential (Tính khả tích của hàm mũ)
Cho $Q_0$ là một hình lập phương và $w \in L^1(Q_0)$. Cho $M > 0$ và giả sử $\frac{1}{|Q|} \int_Q |w - w_Q| \, dx \le M$ với mọi hình lập phương $Q \subseteq Q_0$. Với $c_n = 2^{-n-1} \log 2$,
$$ \big| \{ x \in Q_0 : |w - w_{Q_0}| > s \} \big| \le 2 e^{-c_n s / M} \, |Q_0| \qquad \text{với mọi } s \ge 0 , $$ {#eq:ecz-exponential}
$$ \frac{1}{|Q_0|} \int_{Q_0} e^{c \, |w - w_{Q_0}|} \, dx \le 3 \quad \text{và} \quad \frac{1}{|Q_0|} \int_{Q_0} e^{c w} \, dx \cdot \frac{1}{|Q_0|} \int_{Q_0} e^{-c w} \, dx \le 9 , \qquad c = \frac{c_n}{2M} . $$ {#eq:ecz-exponential-mean}
:::

::: proof
Chia $w$ cho $M$, để có $M = 1$.

*Một bước.* Cho $Q$ là một hình lập phương trong $Q_0$, và lấy các hình lập phương dừng $Q_k$ của $w - w_Q$ trong $Q$ ở mức $2$. Điều này được phép, vì trung bình của $|w - w_Q|$ không vượt quá $1$. Theo @lem:ecz-stopping-cubes,
$$ \sum_k |Q_k| \le \frac12 |Q| , \qquad |w_{Q_k} - w_Q| \le 2^{n+1} , \qquad |w - w_Q| \le 2 \ \text{ hầu khắp nơi ngoài } \textstyle\bigcup_k Q_k . $$

*Mọi bước.* Bắt đầu với $Q_0$. Thực hiện bước trên trong mỗi hình lập phương dừng của nó, rồi trong mỗi hình lập phương dừng của các hình đó, và cứ thế. Các hình lập phương của bước $m$ có tổng thể tích không vượt quá $2^{-m} |Q_0|$. Cho $x \in Q_0$ không nằm trong hình lập phương nào của bước $m$. Trừ một tập có độ đo không, tồn tại bước đầu tiên $j \le m$ sao cho $x$ không nằm trong hình lập phương nào của bước đó. Đi xuống từ $Q_0$, ta qua $j - 1$ hình lập phương, và trong hình cuối, $w$ chênh với trung bình của nó trên hình đó không quá $2$. Vậy
$$ |w(x) - w_{Q_0}| \le (j - 1) \, 2^{n+1} + 2 \le m \, 2^{n+1} . $$
Do đó $|\{ |w - w_{Q_0}| > m \, 2^{n+1} \}| \le 2^{-m} |Q_0|$ với $m = 0, 1, 2, \dots$ Với $s \ge 0$, gọi $m$ là phần nguyên của $2^{-n-1} s$. Khi đó $2^{-m} \le 2 \cdot 2^{-s / 2^{n+1}} = 2 e^{-c_n s}$.

*Các tích phân.* Theo công thức bánh nhiều tầng, với $c = \frac12 c_n$,
$$ \frac{1}{|Q_0|} \int_{Q_0} e^{c \, |w - w_{Q_0}|} \, dx = 1 + \int_0^\infty c \, e^{cs} \, \frac{|\{ |w - w_{Q_0}| > s \}|}{|Q_0|} \, ds \le 1 + \int_0^\infty 2c \, e^{-cs} \, ds = 3 . $$
Hai thừa số trong khẳng định cuối không vượt quá $3 e^{c w_{Q_0}}$ và $3 e^{-c w_{Q_0}}$.
:::

Khẳng định cuối sẽ được dùng trong Chương 9. Nếu $w$ là lôgarit của một hàm dương $u$, thì khẳng định này so sánh trung bình của một lũy thừa nhỏ của $u$ với trung bình của cùng lũy thừa đó của $\frac1u$. Đây là chiếc cầu từ lũy thừa dương sang lũy thừa âm trong chứng minh bất đẳng thức Harnack.

::: example ex:ecz-log (Lôgarit)
Lấy $w = \log \frac1x$ trên $(0, 1)$. Trung bình của hàm này là $1$, và
$$ \int_0^1 e^{c w} \, dx = \int_0^1 x^{-c} \, dx = \frac{1}{1 - c} \qquad \text{với } c < 1 , $$
còn với $c \ge 1$, tích phân bằng vô cực. Vậy cần một số mũ $c$ phụ thuộc vào độ lớn của dao độ. Dao độ trung bình của $w$ trên $(0, 1)$ là $2 \int_0^{1/e} (\log \frac1x - 1) \, dx = \frac2e \approx 0.736$. Do phép đổi thang, nó có cùng giá trị trên mỗi khoảng $(0, a)$.
:::

Gộp lại, hai kết quả này nói: nếu $|\Delta u| \le 1$ với một hàm $u \in C_c^\infty(\mathbb{R}^n)$, thì $e^{c \, |D^2 u - (D^2 u)_Q|}$ có trung bình bị chặn trên mọi hình lập phương $Q$, trong đó $c$ và cận chỉ phụ thuộc vào $n$. Đây là đầu mút đúng của bất đẳng thức Calderón-Zygmund tại $p = \infty$.

::: check chk:ecz-oscillation
1. Hãy chứng tỏ rằng trung bình của $|w - w_Q|$ trên $Q$ không vượt quá hai lần trung bình của $|w - m|$ với mỗi hằng số $m$.
2. Hãy tính dao độ trung bình của hàm chỉ thị của $(0, \frac12)$ trên $(0, 1)$. Dao độ trung bình lớn nhất của một hàm chỉ thị là bao nhiêu?
3. Hàm $\sqrt{\log \frac1x}$ có dao độ trung bình bị chặn trên các khoảng $(0, a)$ với $a \le 1$ không?
4. Trong @eq:ecz-exponential-mean, $c$ có giá trị nào với $n = 1$ và $M = 1$?
:::
