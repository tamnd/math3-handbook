---
title: Phân tích bằng đồ thị
source: content/N10-dynamical-systems/01-orbits/04-orb-cobweb.md
source_hash: "0e4791e6"
translator: agent
reviewed_by: ""
---

Quỹ đạo của một ánh xạ của một khoảng có thể được vẽ trên đồ thị của ánh xạ, mà không cần tính một con số nào. Hình vẽ cho thấy ngay một quỹ đạo có tiến tới một điểm bất động hay không, và hệ số góc của đồ thị tại điểm bất động quyết định điều đó.

## Biểu đồ mạng nhện

Để đi từ $x_n$ tới $x_{n+1} = f(x_n)$, đi theo chiều dọc từ điểm $(x_n, x_n)$ trên đường chéo tới điểm $(x_n, f(x_n))$ trên đồ thị. Sau đó đi theo chiều ngang trở lại đường chéo, tới điểm $(x_{n+1}, x_{n+1})$. Lặp lại hai bước đi này vẽ ra một đường gồm các đoạn thẳng dọc và ngang. Đường đó là **biểu đồ mạng nhện** của quỹ đạo, và các điểm mà nó gặp đường chéo là các điểm của quỹ đạo. Một điểm bất động là một điểm mà tại đó đồ thị cắt đường chéo.

::: algorithm alg:orb-cobweb (Các đỉnh của một biểu đồ mạng nhện)
1. đầu vào: một ánh xạ $f$, một điểm $x_0$ và một số bước $n$
2. bắt đầu đường tại $(x_0, 0)$ và đặt $x \leftarrow x_0$
3. lặp lại $n$ lần: $y \leftarrow f(x)$; thêm $(x, y)$ và $(y, y)$ vào đường; $x \leftarrow y$
4. trả về đường
:::

Đoạn thẳng đầu tiên đi lên từ trục tới đồ thị, và sau đó đường đi luân phiên giữa đồ thị và đường chéo. Hàm `Cobweb` của gói `iterate` trả về các đỉnh, và các hình của cuốn sách này vẽ đường gấp khúc qua chúng.

```go file=examples/N10/iterate/iterate.go region=cobweb
pts := [][2]float64{{x0, 0}}
x := x0
for k := 0; k < n; k++ {
    y := f(x)
    pts = append(pts, [2]float64{x, y}, [2]float64{y, y})
    x = y
}
return pts
```

@fig:orb-cobweb cho thấy hai biểu đồ mạng nhện của ánh xạ logistic gần điểm bất động $p_\mu = 1 - 1/\mu$ của nó. Tại đó $f_\mu'(x) = \mu (1 - 2x)$, nên $f_\mu'(p_\mu) = 2 - \mu$. Với $\mu = 2.8$ hệ số góc là $-0.8$, và đường cuộn quanh $p_\mu$ theo một đường xoắn vuông thu nhỏ dần. Với $\mu = 3.3$ hệ số góc là $-1.3$, và đường xoắn lớn dần. Nếu hệ số góc tại điểm bất động nằm giữa $0$ và $1$, đường là một cầu thang đi lên hoặc đi xuống về phía điểm bất động, không cuộn quanh nó.

::: figure fig:orb-cobweb {fig=n10-orb-cobweb panels=2 width=1.0}
Biểu đồ mạng nhện của ánh xạ logistic cùng với đường chéo (nét đứt). (a) $\mu = 2.8$, từ $x_0 = 0.15$: điểm bất động $p = \frac{9}{14}$ có $f'(p) = -0.8$, và đường xoắn vào trong. (b) $\mu = 3.3$, từ $x_0 = 0.69$: điểm bất động $p = \frac{23}{33}$ có $f'(p) = -1.3$, và đường xoắn ra ngoài, về phía một chu trình $2$ điểm.
:::

## Điểm bất động hút và điểm bất động đẩy

::: definition def:orb-attracting-point (Điểm bất động hút và điểm bất động đẩy)
Cho $p$ là một điểm bất động của một ánh xạ liên tục $f \colon X \to X$. Nó là một **điểm bất động hút** nếu nó có một lân cận $U$ với $f(U) \subseteq U$ và $f^n(x) \to p$ với mọi $x \in U$. Nó là một **điểm bất động đẩy** nếu nó có một lân cận $U$ sao cho mọi $x \in U$ với $x \ne p$ có $f^n(x) \notin U$ với một $n$ nào đó. Nếu $f$ là một ánh xạ lớp $C^1$ của một khoảng và $|f'(p)| = 1$, thì $p$ là một **điểm bất động trung hòa**.
:::

Một điểm tuần hoàn $x$ chu kỳ $n$ là một điểm tuần hoàn hút hoặc một điểm tuần hoàn đẩy nếu nó là một điểm bất động hút hoặc một điểm bất động đẩy của $f^n$. Dù $f$ là gì, giới hạn của một quỹ đạo là điểm bất động: nếu $f^n(x) \to p$ và $f$ liên tục, thì $f(p) = \lim f(f^n(x)) = \lim f^{n+1}(x) = p$.

Trong N1, phép lặp $x_{n+1} = g(x_n)$ hội tụ gần một điểm bất động $p$ với $|g'(p)| < 1$ (@cor:num-local-fixed-point). Theo cách nói của chương này, điểm bất động là điểm hút, và khoảng cách tới nó giảm theo cấp số nhân.

::: theorem thm:orb-attracting (Điểm bất động hút)
Cho $f$ là một ánh xạ lớp $C^1$ của một khoảng mở $I$ vào chính nó, và cho $p \in I$ là một điểm bất động với $|f'(p)| < 1$. Khi đó $p$ là điểm hút. Chính xác hơn, với mọi $k$ thỏa $|f'(p)| < k < 1$ có một $r > 0$ với
$$ |f^n(x) - p| \le k^n |x - p| \qquad (|x - p| \le r , \ n \ge 0) . $$ {#eq:orb-attracting-rate}
:::

::: proof
Vì $f'$ liên tục, có một $r > 0$ với $J = [p - r, p + r] \subseteq I$ và $|f'(y)| \le k$ với mọi $y \in J$. Với $x \in J$, định lý giá trị trung bình cho một điểm $y$ giữa $x$ và $p$ với
$$ |f(x) - p| = |f(x) - f(p)| = |f'(y)| \, |x - p| \le k |x - p| . $$
Vậy $f(x) \in J$, và theo quy nạp $|f^n(x) - p| \le k^n |x - p|$. Vì $k^n \to 0$, quỹ đạo của mọi điểm của $J$ dần tới $p$, và ta có thể lấy $U$ là phần trong của $J$.
:::

Chiều ngược lại của phát biểu của N1 đúng ở một dạng mạnh: một quỹ đạo không thể hội tụ tới một điểm bất động với $|f'(p)| > 1$, trừ khi nó rơi đúng vào điểm đó.

::: proposition prop:orb-repelling (Điểm bất động đẩy)
Cho $f$ là một ánh xạ lớp $C^1$ của một khoảng mở $I$ vào chính nó, và cho $p \in I$ là một điểm bất động với $|f'(p)| > 1$. Khi đó $p$ là điểm đẩy. Nếu $f^n(x) \to p$ với một $x \in I$ nào đó, thì $f^N(x) = p$ với một $N$ nào đó.
:::

::: proof
Chọn $k$ với $1 < k < |f'(p)|$ và $r > 0$ với $J = [p - r, p + r] \subseteq I$ và $|f'(y)| \ge k$ trên $J$. Với $x \in J$, định lý giá trị trung bình cho $|f(x) - p| \ge k |x - p|$. Cho $x \in J$, $x \ne p$. Nếu $f^j(x) \in J$ với $0 \le j < m$, thì $|f^m(x) - p| \ge k^m |x - p|$. Vì $k^m |x - p| \to \infty$, có một lần lặp nằm ngoài $J$, và $p$ là điểm đẩy với $U$ là phần trong của $J$.

Cho $f^n(x) \to p$. Khi đó có một $N$ sao cho $f^n(x)$ nằm trong phần trong của $J$ với mọi $n \ge N$. Nếu $f^N(x) \ne p$, phần thứ nhất áp dụng cho $f^N(x)$ cho một lần lặp nằm ngoài $J$, điều này không thể xảy ra. Vậy $f^N(x) = p$.
:::

Vậy một điểm bất động với $|f'(p)| \ne 1$ hút hoặc đẩy tùy theo đạo hàm, và biểu đồ mạng nhện cho thấy trường hợp nào. Nếu $0 < f'(p) < 1$ hoặc $f'(p) > 1$, các quỹ đạo gần $p$ tiến tới hoặc rời xa nó từ một phía, và nếu $f'(p) < 0$ chúng luân phiên giữa hai phía. Chương 2 gọi một điểm bất động như vậy là hyperbolic. Một điểm bất động với $f'(p) = 0$ là *siêu hút*: khi đó $|f(x) - p| \le C |x - p|^2$ gần $p$ nếu $f$ thuộc lớp $C^2$, và số chữ số đúng tăng gần gấp đôi sau mỗi bước.

::: example ex:orb-cosine
Ánh xạ $\cos$ biến $[0, 1]$ vào $[\cos 1, 1] \subseteq [0, 1]$, và nó có một điểm bất động ở đó, $p = 0.7390851332\ldots$. Đạo hàm của nó là $-\sin p = -0.6736$, nên $p$ hút, và các quỹ đạo luân phiên quanh nó. Các kiểm thử của gói `iterate` theo quỹ đạo của $1$ cho tới khi nó khớp với $p$ tới $15$ chữ số.
:::

Phương pháp Newton @eq:orb-newton là một ánh xạ có các điểm bất động siêu hút. Đạo hàm của nó là $N'(x) = g(x) g''(x)/g'(x)^2$, triệt tiêu tại một nghiệm đơn $r$ của $g$. Với $g(x) = x^2 - 2$, ánh xạ là $N(x) = \frac12 (x + 2/x)$, và quỹ đạo của $3$ là $3, \frac{11}{6}, 1.4621, 1.414998, 1.4142138$, với $0, 1, 2, 4$ và $7$ chữ số đúng của $\sqrt2$. Hình (a) của @fig:orb-newton cho thấy biểu đồ mạng nhện.

::: figure fig:orb-newton {fig=n10-orb-newton panels=2 width=1.0}
Phương pháp Newton như một ánh xạ, cùng với đường chéo (nét đứt). (a) $N(x) = \frac12 (x + 2/x)$ cho $x^2 - 2$: biểu đồ mạng nhện từ $x_0 = 3$ đi xuống tới $\sqrt2$ sau vài bước, vì $N'(\sqrt2) = 0$. (b) $N(x) = \frac12 (x - 1/x)$ cho $x^2 + 1$, hàm không có nghiệm thực: $10$ bước đầu tiên từ $x_0 = 1.3$ lang thang ở cả hai phía của $0$ và không dừng lại ở đâu.
:::

## Điểm bất động trung hòa

Khi $|f'(p)| = 1$, đạo hàm không quyết định được gì, và các số hạng tiếp theo của khai triển Taylor đảm nhận vai trò đó. @fig:orb-neutral cho thấy hai điểm bất động trung hòa tại $0$, nơi đồ thị tiếp xúc với đường chéo.

::: example ex:orb-neutral
1. Với $f(x) = x + x^2$ ta có $f(0) = 0$ và $f'(0) = 1$. Với $x < 0$ gần $0$, $f(x) - x = x^2 > 0$ và $f(x) < 0$ khi $x > -1$, nên quỹ đạo của $x \in (-1, 0)$ tăng tới một điểm bất động trong $[x, 0]$, điểm này chỉ có thể là $0$. Với $x > 0$ quỹ đạo tăng và rời khỏi mọi lân cận của $0$. Vậy $0$ không hút cũng không đẩy: nó hút từ bên trái và đẩy về bên phải.
2. Với $g(x) = \sin x$ ta có $g(0) = 0$ và $g'(0) = 1$, và $0 < \sin x < x$ với $0 < x \le \pi/2$. Vậy quỹ đạo của $x \in (0, \pi/2]$ giảm tới một điểm bất động, đó là $0$. Điều tương tự đúng với $x < 0$ do tính đối xứng, nên $0$ là điểm hút, dù $g'(0) = 1$.
:::

Sự hội tụ tại một điểm trung hòa là chậm. Với $g(x) = \sin x$, khai triển $\sin x = x - x^3/6 + O(x^5)$ cho
$$ \frac{1}{\sin^2 x} = \frac{1}{x^2} + \frac13 + O(x^2) , $$
nên $1/x_{n+1}^2 - 1/x_n^2 \to \frac13$ dọc theo một quỹ đạo dần tới $0$. Lấy trung bình các hiệu này cho $1/x_n^2 \sim n/3$, tức là $x_n \sim \sqrt{3/n}$. Tương tự, với $f(x) = x + x^2$ ta được $1/f(x) = 1/x - 1 + O(x)$, và $x_n \sim -1/n$. Chương trình của @fig:orb-neutral kiểm tra cả hai tốc độ: $n x_n^2$ sai khác $3$ không quá $10\%$ tại $n = 20000$, và $n x_n$ sai khác $-1$ không quá $10\%$ tại $n = 2000$. Hãy so sánh với $k^n$ tại một điểm bất động hút với $f'(p) \ne 0$: sau $20000$ bước của $\sin$, quỹ đạo vẫn còn cách $0$ khoảng $0.012$.

::: figure fig:orb-neutral {fig=n10-orb-neutral panels=2 width=1.0}
Các điểm bất động trung hòa tại $0$, cùng với đường chéo (nét đứt). (a) $f(x) = x + x^2$: quỹ đạo của $-0.5$ đi lên chậm tới $0$, gần như $-1/n$, và quỹ đạo của $0.06$ đi lên rời xa nó. (b) $g(x) = \sin x$: quỹ đạo của $1.3$ giảm tới $0$, gần như $\sqrt{3/n}$.
:::

## Quỹ đạo tuần hoàn và quy tắc dây chuyền

Một điểm tuần hoàn chu kỳ $n$ là một điểm bất động của $f^n$, nên định lý và mệnh đề ở trên áp dụng được cho $f^n$. Đạo hàm của $f^n$ có thể tính dọc theo chu trình.

::: proposition prop:orb-cycle-derivative (Đạo hàm dọc theo một chu trình)
Cho $f$ là một ánh xạ lớp $C^1$ của một khoảng và cho $x_0$ là một điểm tuần hoàn chu kỳ $n$, với quỹ đạo $x_j = f^j(x_0)$. Khi đó
$$ (f^n)'(x_0) = \prod_{j=0}^{n-1} f'(x_j) , $$ {#eq:orb-cycle-derivative}
và $(f^n)'(x_j) = (f^n)'(x_0)$ với mọi $j$.
:::

::: proof
Quy tắc dây chuyền áp dụng cho $f^n = f \circ f^{n-1}$ cho $(f^n)'(x_0) = f'(f^{n-1}(x_0)) \, (f^{n-1})'(x_0)$, và quy nạp cho @eq:orb-cycle-derivative. Quỹ đạo của $x_j$ là cùng chu trình đó, được đi qua từ một điểm khác, nên tích cho $x_j$ có cùng các thừa số theo một thứ tự khác.
:::

Số @eq:orb-cycle-derivative là nhân tử của chu trình. Theo @thm:orb-attracting và @prop:orb-repelling, một chu trình hút nếu nhân tử của nó có môđun nhỏ hơn $1$ và đẩy nếu môđun lớn hơn $1$, và điều này đúng đồng thời tại mọi điểm của nó.

::: example ex:orb-logistic-two-cycle
Các chu trình $2$ điểm của ánh xạ logistic là các điểm bất động của $f_\mu^2$ mà $f_\mu$ không giữ cố định. Khai triển,
$$ f_\mu^2(x) - x = -x \big( \mu x - (\mu - 1) \big) \big( \mu^2 x^2 - \mu (\mu + 1) x + (\mu + 1) \big) . $$
Hai thừa số đầu cho các điểm bất động $0$ và $p_\mu$. Tam thức bậc hai có nghiệm thực khi $(\mu + 1)(\mu - 3) > 0$, nên với $\mu > 3$ có một chu trình $2$ điểm
$$ q_{1,2} = \frac{(\mu + 1) \mp \sqrt{(\mu + 1)(\mu - 3)}}{2\mu} , $$
với $q_1 + q_2 = (\mu + 1)/\mu$ và $q_1 q_2 = (\mu + 1)/\mu^2$. Theo @eq:orb-cycle-derivative, nhân tử của nó là
$$ \mu^2 (1 - 2q_1)(1 - 2q_2) = \mu^2 \big( 1 - 2(q_1 + q_2) + 4 q_1 q_2 \big) = 4 + 2\mu - \mu^2 . $$
Nó nằm trong $(-1, 1)$ với $3 < \mu < 1 + \sqrt6 = 3.449$, và khi đó chu trình hút. Tại $\mu = 3.3$ chu trình là $\{ 0.4794, 0.8236 \}$ với nhân tử $-0.29$ (@fig:orb-two-cycle). Tại $\mu = 3$ chu trình sinh ra từ điểm bất động $p_\mu$, có đạo hàm $2 - \mu$ đi qua $-1$ tại đó. Chương 5 nghiên cứu rẽ nhánh nhân đôi chu kỳ này, và Chương 7 theo dõi dãy thác các rẽ nhánh như vậy.
:::

::: figure fig:orb-two-cycle {fig=n10-orb-two-cycle panels=2 width=1.0}
Chu trình $2$ điểm của ánh xạ logistic với $\mu = 3.3$. (a) Trong biểu đồ mạng nhện, chu trình $\{ q_1, q_2 \}$ là một hình vuông có hai đỉnh trên đồ thị và hai đỉnh trên đường chéo. (b) Đồ thị của $f^2$ cắt đường chéo bốn lần: tại các điểm bất động $0$ và $p$ của $f$, và tại $q_1$ và $q_2$. Hệ số góc của $f^2$ tại $q_1$ và tại $q_2$ là $4 + 2\mu - \mu^2 = -0.29$.
:::

::: check chk:orb-cobweb
1. Phân loại các điểm bất động của $f_\mu$ với $\mu = 0.5$, $\mu = 2$ và $\mu = 3.5$ thành hút, đẩy hoặc trung hòa.
2. Tìm các điểm bất động của $x \mapsto 2x - x^2$ và cho biết chúng có hút không.
3. Các điểm $0$ và $-1$ tạo thành một chu trình $2$ điểm của $x \mapsto x^2 - 1$. Tính nhân tử của nó.
:::
