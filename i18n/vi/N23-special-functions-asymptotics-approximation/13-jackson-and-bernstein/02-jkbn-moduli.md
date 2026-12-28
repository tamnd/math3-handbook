---
title: "Các cách đo độ trơn"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/02-jkbn-moduli.md
source_hash: "ed2355e0"
translator: agent
reviewed_by: ""
---

## Hai môđun

Từ đây trở đi, một hàm được xét trên một đoạn $[a, b]$ hoặc trên đường tròn. Một hàm trên đường tròn là một hàm trên $\mathbb{R}$ có chu kỳ $2\pi$, và đối với hàm đó $x$ là số thực bất kỳ. Ta viết $\lVert f \rVert$ cho giá trị lớn nhất của $|f|$. Môđun liên tục so sánh hai điểm. Môđun thứ hai so sánh điểm giữa của một đoạn với hai đầu của đoạn đó.

::: definition def:jkbn-second-modulus (Môđun bậc hai) {lean="none: Mathlib không có môđun độ trơn nào; định nghĩa này sẽ có cùng với tệp Lean của tập này"}
Cho $f$ là một hàm liên tục trên $[a, b]$ hoặc trên đường tròn. **Môđun liên tục bậc hai** của $f$ là
$$ \omega_2(f, \delta) = \sup_{0 < h \le \delta} \ \sup_x \ | f(x + h) - 2 f(x) + f(x - h) | \qquad (\delta > 0) , $$
trong đó $x$ được lấy sao cho $x - h$ và $x + h$ thuộc miền xác định.
:::

Trên $[a, b]$ chỉ có thể lấy $h \le \frac{b - a}{2}$. N3 chỉ ra rằng $\omega(f, \delta) \to 0$ khi $\delta \to 0$ nếu $f$ liên tục (@prop:mcont-modulus). N3 cũng chỉ ra rằng $f$ [[holder-continuous|liên tục Hölder]] với số mũ $\alpha$ khi và chỉ khi $\omega(f, \delta) \le C \delta^\alpha$. Với $\alpha = 1$, một hàm như vậy là một hàm Lipschitz.

::: proposition prop:jkbn-moduli-rules (Các quy tắc cho các môđun) {lean="none: Mathlib không có môđun liên tục dưới dạng một hàm; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $f$ là một hàm liên tục trên $[a, b]$ hoặc trên đường tròn, và cho $\delta, \delta', \lambda > 0$.

1. Các hàm $\omega(f, \cdot)$ và $\omega_2(f, \cdot)$ không giảm, và $\omega(f, \delta + \delta') \le \omega(f, \delta) + \omega(f, \delta')$.
2. Ta có $\omega(f, \lambda \delta) \le (1 + \lambda) \, \omega(f, \delta)$.
3. Ta có $\omega_2(f, \delta) \le 2 \, \omega(f, \delta)$.
4. Nếu $\omega(f, \delta_j) / \delta_j \to 0$ với một dãy $\delta_j \to 0$, thì $f$ là hằng số.
:::

::: proof
1. Khẳng định đầu tiên suy ngay ra từ định nghĩa. Nếu $|x - y| \le \delta + \delta'$, thì có một điểm $z$ nằm giữa $x$ và $y$ với $|x - z| \le \delta$ và $|z - y| \le \delta'$. Vậy $|f(x) - f(y)| \le \omega(f, \delta) + \omega(f, \delta')$.
2. Gọi $m$ là số nguyên với $m - 1 < \lambda \le m$. Theo phần 1, $\omega(f, \lambda \delta) \le \omega(f, m \delta) \le m \, \omega(f, \delta)$, và $m \le 1 + \lambda$.
3. Sai phân bậc hai là $(f(x + h) - f(x)) - (f(x) - f(x - h))$.
4. Cho $x, y$ là hai điểm có khoảng cách $\lambda \delta_j$. Theo phần 2, $|f(x) - f(y)| \le (1 + \lambda) \, \omega(f, \delta_j) = (\delta_j + |x - y|) \, \omega(f, \delta_j) / \delta_j \to 0$.
:::

Phần 4 nói rằng không hàm nào khác hằng số có môđun nhỏ hơn cỡ của $\delta$. Môđun bậc hai đi xa hơn, xuống đến $\delta^2$ đối với các hàm trơn. Môđun này bằng 0 đối với các hàm bậc nhất. Trong @fig:jkbn-moduli, hai môđun có cỡ khác nhau đối với một trong ba hàm.

::: figure fig:jkbn-moduli {fig=n23-jkbn-moduli width=1}
Các môđun $\omega$ (nét liền) và $\omega_2$ (nét đứt) ở gần 0 trên các thang lôgarit. (a) Đối với $\sqrt{|t|}$, chúng là $\sqrt\delta$ và $2 \sqrt\delta$. (b) Đối với $|t|$, chúng là $\delta$ và $2\delta$. (c) Đối với $t \ln |t|$, chúng là $\delta \ln \frac2\delta$ và $1.763 \, \delta$. Trong (c), đường cong nét liền và đường thẳng nét đứt không song song, và $\omega / \delta$ không bị chặn.
:::

## Các trung bình Steklov

Để xấp xỉ một hàm không trơn, trước hết ta làm cho hàm đó trơn. Trung bình trên một đoạn ngắn làm được việc này, và các môđun đo cái giá phải trả.

::: lemma lem:jkbn-steklov (Các trung bình Steklov) {lean="none: Mathlib không có các trung bình như vậy; bổ đề này sẽ có cùng với tệp Lean của tập này"}
Cho $f$ là một hàm liên tục có chu kỳ $2\pi$, cho $h > 0$, và đặt
$$ f_h(x) = \frac1h \int_{-h/2}^{h/2} f(x + t) \, dt , \qquad f_{hh} = (f_h)_h . $$

1. Hàm $f_h$ có đạo hàm liên tục, và $\lVert f - f_h \rVert \le \omega(f, \frac h2)$ và $\lVert f_h' \rVert \le \frac1h \, \omega(f, h)$.
2. Hàm $f_{hh}$ có đạo hàm cấp hai liên tục, và $\lVert f - f_{hh} \rVert \le \frac12 \, \omega_2(f, h)$ và $\lVert f_{hh}'' \rVert \le \frac{1}{h^2} \, \omega_2(f, h)$.
:::

::: proof
*Phần 1.* Cận thứ nhất đúng vì $|t| \le \frac h2$ trong tích phân. Vì $f_h(x) = \frac1h \int_{x - h/2}^{x + h/2} f$, định lý cơ bản của giải tích cho
$$ f_h'(x) = \frac1h \Big( f \Big( x + \frac h2 \Big) - f \Big( x - \frac h2 \Big) \Big) . $$ {#eq:jkbn-steklov-derivative}

*Phần 2.* Ta áp dụng @eq:jkbn-steklov-derivative cho $f_h$ rồi cho $f$:
$$ f_{hh}''(x) = \frac1h \Big( f_h' \Big( x + \frac h2 \Big) - f_h' \Big( x - \frac h2 \Big) \Big) = \frac{f(x + h) - 2 f(x) + f(x - h)}{h^2} . $$
Hai trung bình có độ dài $h$ hợp thành một trung bình với hàm trọng có dạng tam giác. Thật vậy, hàm
$$ g(x) = \frac{1}{h^2} \int_{-h}^{h} (h - |t|) \, f(x + t) \, dt $$
thỏa mãn $g(x) = \frac{1}{h^2} \int_{-h/2}^{h/2} \int_{-h/2}^{h/2} f(x + s + t) \, ds \, dt = f_{hh}(x)$, vì tập các $(s, t)$ với $s + t = u$ có độ dài $h - |u|$ theo $t$. Ta ghép các phần ứng với $t$ và $-t$, và dùng $\int_0^h (h - t) \, dt = \frac{h^2}{2}$:
$$ f_{hh}(x) - f(x) = \frac{1}{h^2} \int_0^h (h - t) \, \big( f(x + t) - 2 f(x) + f(x - t) \big) \, dt . $$
Vậy $|f_{hh}(x) - f(x)| \le \frac12 \, \omega_2(f, h)$.
:::

## Lớp Zygmund

::: definition def:jkbn-zygmund (Lớp Zygmund) {lean="none: Mathlib không có lớp Zygmund; định nghĩa này sẽ có cùng với tệp Lean của tập này"}
Một hàm liên tục $f$ có chu kỳ $2\pi$ thuộc **lớp Zygmund** nếu có một $C$ sao cho $\omega_2(f, h) \le C h$ với mọi $h > 0$.
:::

Mỗi hàm Lipschitz đều thuộc lớp này, theo phần 3 của @prop:jkbn-moduli-rules. Điều ngược lại không đúng. Hàm tiếp theo cho thấy lớp này rộng đến đâu. Đó là trường hợp $ab = 1$ của các tổng $\sum a^k \cos b^k t$, còn @thm:fwrk-nowhere cần $ab > 1$.

::: example ex:jkbn-lacunary (Một hàm của lớp này không có đạo hàm)
Đặt $f(t) = \sum_{k=0}^\infty 2^{-k} \cos 2^k t$. Chuỗi hội tụ đều, nên $f$ liên tục.

*Hàm này thuộc lớp Zygmund.* Sai phân bậc hai của $\cos 2^k t$ là $2 \cos 2^k t \, (\cos 2^k h - 1)$. Giá trị tuyệt đối của nó không vượt quá $4$ và không vượt quá $4^k h^2$. Cho $0 < h \le 1$, và gọi $m \ge 0$ là số nguyên với $2^m \le \frac1h < 2^{m+1}$. Khi đó
$$ \omega_2(f, h) \le \sum_{k=0}^{m} 2^k h^2 + \sum_{k > m} 4 \cdot 2^{-k} \le 2^{m+1} h^2 + 4 \cdot 2^{-m} \le 2h + 8h = 10 h . $$
Với $h > 1$ ta có $\omega_2(f, h) \le 4 \lVert f \rVert \le 8 < 10h$.

*Hàm này không có đạo hàm hữu hạn tại điểm nào.* Giả sử $f'(t_0)$ tồn tại và hữu hạn. Khi đó
$$ r(t) = f(t_0 + t) - f(t_0) - f'(t_0) \sin t = t \, \eta(t) , \qquad \eta(t) \to 0 \ \text{ khi } t \to 0 , $$
và $\eta$ bị chặn trên $[-\pi, \pi]$. Cho $k \ge 3$ và $M = 2^{k-2}$. Ta thử $r$ với $e^{-i 2^k t} J(t)$, trong đó $J = F_{M-1}^2$ là bình phương của một [[fejer-kernel|nhân Fejér]] (@prop:fejr-fejer-formula). Đó là một đa thức lượng giác bậc $2M - 2 = 2^{k-1} - 2$ với $J \ge 0$. Vậy tích này chỉ có các tần số $-2^k + l$ với $|l| \le 2^{k-1} - 2$. Tích phân trên $[-\pi, \pi]$ của tích này nhân với $1$ hoặc với $\sin t$ bằng 0. Trong chuỗi của $f(t_0 + t)$ chỉ còn lại số hạng ứng với $2^k$, vì $2^{k-1}$ và $2^{k+1}$ cách $2^k$ quá xa. Vậy
$$ \int_{-\pi}^{\pi} r(t) \, e^{-i 2^k t} J(t) \, dt = 2^{-k-1} e^{i 2^k t_0} \int_{-\pi}^{\pi} J . $$
Theo đẳng thức Parseval, $\int J = 2\pi \sum_{|l| < M} (1 - \frac{|l|}{M})^2 \ge 2\pi \cdot \frac{2M}{3}$. Vậy vế trái có giá trị tuyệt đối ít nhất là $2^{-k-1} \cdot \frac{4\pi M}{3} = \frac{\pi}{6}$ với mỗi $k$.

Mặt khác, $J(t) \le \min(M^2, \frac{\pi^4}{M^2 t^4})$ theo các cận của $F_{M-1}$. Từ đó
$$ \int_{-\pi}^{\pi} |t| J(t) \, dt \le 2 \int_0^{\pi/M} M^2 t \, dt + 2 \int_{\pi/M}^\infty \frac{\pi^4}{M^2 t^3} \, dt = 2 \pi^2 . $$
Cho $\varepsilon > 0$, và chọn $\delta$ sao cho $|\eta(t)| \le \varepsilon$ khi $|t| \le \delta$. Phần của $\int |r| J$ với $|t| \le \delta$ không vượt quá $2 \pi^2 \varepsilon$. Phần còn lại không vượt quá một hằng số nhân với $M^{-2}$, trong đó hằng số phụ thuộc vào $\delta$. Vậy vế trái tiến tới 0 khi $k \to \infty$, một mâu thuẫn.

Nói riêng, $f$ không phải là hàm Lipschitz. Một hàm Lipschitz khả vi hầu khắp nơi (@thm:ldiff-ftc).
:::

::: check chk:jkbn-moduli
1. Môđun $\omega_2(f, \delta)$ của $f(x) = 3x + 2$ trên $[0, 1]$ là gì?
2. Cho $\omega(f, 0.1) = 0.02$. Hãy đưa ra một cận cho $\omega(f, 0.25)$.
3. Hàm nào trong hai hàm $|\sin t|$, $\sqrt{|\sin t|}$ thuộc lớp Zygmund?
:::
