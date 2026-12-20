---
title: Tính liên tục đều và ánh xạ Lipschitz
source: content/N3-real-analysis/05-continuous-maps/05-mcont-uniform.md
source_hash: "e6947411"
translator: agent
reviewed_by: ""
---

Trong @def:mcont-continuous, số $\delta$ có thể phụ thuộc vào điểm $x$. Trên $(0, 1]$, hàm $1/x$ liên tục, và gần $0$ nó cần $\delta$ ngày càng nhỏ với cùng một $\varepsilon$. Chương 3 đã gặp các ánh xạ mà một $\delta$ dùng được tại mọi điểm, và đã dùng chúng để thác triển ánh xạ lên bổ sung đầy đủ (@thm:cmpl-extension). Mục này nghiên cứu các ánh xạ đó.

::: definition def:mcont-uniformly-continuous (Ánh xạ liên tục đều)
Một ánh xạ $f \colon X \to Y$ là một **ánh xạ liên tục đều** khi với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho
$$ d_Y(f(x), f(y)) < \varepsilon \quad \text{với mọi } x, y \in X \text{ mà } d_X(x, y) < \delta . $$
:::

::: lean def:mcont-uniformly-continuous
:::

Điểm khác duy nhất so với tính liên tục là thứ tự của các từ. Tính liên tục nói: với mỗi $x$ và mỗi $\varepsilon$ có một $\delta$. Tính liên tục đều nói: với mỗi $\varepsilon$ có một $\delta$ dùng được cho mọi $x$. Với các hàm thực trên một khoảng, đây là @def:uniformly-continuous của N1. Một ánh xạ liên tục đều thì liên tục.

Hai dãy cho thấy một ánh xạ không liên tục đều. Nếu có một $\varepsilon > 0$ và các điểm $x_n, y_n$ với $d(x_n, y_n) \to 0$ và $d(f(x_n), f(y_n)) \ge \varepsilon$, thì không có $\delta$ nào dùng được cho $\varepsilon$ này. Trên $(0, 1]$, các điểm $x_n = 1/n$ và $y_n = 1/(n + 1)$ cho thấy điều này với $1/x$, với $\varepsilon = 1$. Trên $\mathbb{R}$, các điểm $x_n = n$ và $y_n = n + 1/n$ cho thấy điều đó với $x^2$ (@exr:mcont-square-not-uniform).

::: theorem thm:mcont-heine-cantor (Định lý Heine-Cantor)
Cho $K$ là một không gian mêtric compact. Mỗi ánh xạ liên tục $f \colon K \to Y$ là liên tục đều.
:::

::: proof
Giả sử $f$ không liên tục đều. Khi đó một $\varepsilon > 0$ nào đó không có $\delta$, nên với mỗi $n$ có các điểm $x_n, y_n \in K$ với $d(x_n, y_n) < 1/n$ và $d(f(x_n), f(y_n)) \ge \varepsilon$. Vì $K$ compact dãy (@thm:cpt-sequential-equivalence), một dãy con $x_{n_k}$ hội tụ tới một điểm $x \in K$. Khi đó $d(y_{n_k}, x) \le d(y_{n_k}, x_{n_k}) + d(x_{n_k}, x) \to 0$, nên cũng có $y_{n_k} \to x$. Theo tính liên tục tại $x$, cả $f(x_{n_k})$ và $f(y_{n_k})$ đều dần tới $f(x)$. Vậy $d(f(x_{n_k}), f(y_{n_k})) \to 0$, mâu thuẫn với $d(f(x_{n_k}), f(y_{n_k})) \ge \varepsilon$.
:::

::: lean thm:mcont-heine-cantor
:::

Với $K = [a, b]$, đây là định lý của N1 (@thm:heine-cantor). @exr:mcont-heine-cantor-lebesgue cho một chứng minh thứ hai bằng một số Lebesgue, gần hơn với chứng minh của Heine năm 1872.

## Ánh xạ Lipschitz và ánh xạ Hölder

Cách đơn giản nhất để chứng minh tính liên tục đều là một bất đẳng thức giữa các khoảng cách.

::: definition def:mcont-lipschitz (Ánh xạ Lipschitz)
Một ánh xạ $f \colon X \to Y$ là một **ánh xạ Lipschitz** khi có một số $L \ge 0$ với
$$ d_Y(f(x), f(y)) \le L\, d_X(x, y) \quad \text{với mọi } x, y \in X . $$
Một số $L$ như vậy là một hằng số Lipschitz của $f$.
:::

::: lean def:mcont-lipschitz
:::

Một ánh xạ Lipschitz với hằng số $L > 0$ là liên tục đều, với $\delta = \varepsilon / L$. Các ví dụ của @sec:mcont-continuity là các ánh xạ Lipschitz. Khoảng cách tới một tập có hằng số $1$, và phép lấy giá trị tại một điểm của $C[a, b]$ với $d_\infty$ cũng vậy. Tích phân có hằng số $b - a$ với $d_\infty$ và $1$ với $d_1$. Một phép đẳng cự có hằng số $1$. Trong N1, định lý Picard đã dùng một điều kiện Lipschitz theo một biến (@def:lipschitz).

Với một hàm khả vi $f$ trên một khoảng với $|f'(x)| \le L$ với mọi $x$, định lý giá trị trung bình (@thm:mean-value) cho $|f(x) - f(y)| = |f'(\xi)|\, |x - y| \le L |x - y|$. Vậy $\sin$ là một hàm Lipschitz trên $\mathbb{R}$ với hằng số $1$, và $x^2$ là một hàm như vậy trên $[-R, R]$ với hằng số $2R$. Ngược lại, một hàm Lipschitz khả vi có $|f'| \le L$, vì mỗi tỉ sai phân có giá trị tuyệt đối nhiều nhất là $L$.

Một số hàm liên tục đều mà không có hằng số Lipschitz. Hàm căn bậc hai trên $[0, 1]$ liên tục trên một tập compact, nên nó liên tục đều theo @thm:mcont-heine-cantor. Nó không phải là một hàm Lipschitz, vì $\sqrt{x}/x = 1/\sqrt{x}$ không bị chặn gần $0$. Thay vào đó, nó thỏa mãn một bất đẳng thức với một lũy thừa của khoảng cách.

::: definition def:mcont-holder (Ánh xạ liên tục Hölder)
Cho $0 < \alpha \le 1$. Một ánh xạ $f \colon X \to Y$ là **liên tục Hölder** với số mũ $\alpha$ khi có một số $C \ge 0$ với
$$ d_Y(f(x), f(y)) \le C\, d_X(x, y)^\alpha \quad \text{với mọi } x, y \in X . $$
:::

::: lean def:mcont-holder
:::

Số mũ $1$ cho các ánh xạ Lipschitz. Một ánh xạ liên tục Hölder là liên tục đều, với $\delta = (\varepsilon/C)^{1/\alpha}$ khi $C > 0$. Số mũ nhiều nhất là $1$ vì các số mũ lớn hơn không cho gì mới trên một khoảng: một hàm với $|f(x) - f(y)| \le C|x - y|^\alpha$ và $\alpha > 1$ có đạo hàm bằng $0$ tại mỗi điểm, nên nó là hằng.

::: example ex:mcont-powers (Các lũy thừa $x^\alpha$)
Cho $0 < \alpha \le 1$. Với $0 \le y \le x$,
$$ x^\alpha - y^\alpha \le (x - y)^\alpha . $$
Để thấy điều này, đặt $s = y$ và $t = x - y$, rồi chia cho $(s + t)^\alpha$. Khẳng định trở thành $1 \le u^\alpha + v^\alpha$ với $u = s/(s + t)$ và $v = t/(s + t)$, hai số trong $[0, 1]$ với $u + v = 1$. Điều này đúng vì $u^\alpha \ge u$ và $v^\alpha \ge v$. Vậy $x \mapsto x^\alpha$ là liên tục Hölder trên $[0, \infty)$ với số mũ $\alpha$ và $C = 1$. Trên $[0, 1]$, nó không liên tục Hölder với một số mũ $\beta > \alpha$, vì $x^\alpha / x^\beta$ không bị chặn gần $0$.
:::

@fig:mcont-holder cho thấy ba hàm như vậy. Số mũ càng nhỏ, đồ thị càng dốc gần $0$.

::: figure fig:mcont-holder {fig=n3-mcont-holder width=0.5}
Đồ thị của $x$, $x^{1/2}$ và $x^{1/4}$ trên $[0, 1]$. Mỗi hàm thỏa mãn $|x^\alpha - y^\alpha| \le |x - y|^\alpha$ với số mũ $\alpha$ của nó. Các số mũ nhỏ hơn cho phép tăng dốc hơn tại $0$.
:::

## Môđun liên tục

Các hằng số $\delta$ của tính liên tục đều có thể được gom lại thành một hàm. Với mỗi bước $\delta$, lấy độ thay đổi lớn nhất của $f$ trên bước đó.

::: definition def:mcont-modulus (Môđun liên tục)
**Môđun liên tục** của một ánh xạ $f \colon X \to Y$ là hàm
$$ \omega_f(\delta) = \sup \{ d_Y(f(x), f(y)) : x, y \in X, \ d_X(x, y) \le \delta \} , \qquad \delta \ge 0 . $$
Các giá trị của nó nằm trong $[0, \infty]$.
:::

::: lean def:mcont-modulus
:::

Môđun không giảm khi $\delta$ tăng, và $\omega_f(0) = 0$. Nó mô tả mọi tính chất của mục này cùng một lúc.

::: proposition prop:mcont-modulus (Tính liên tục đều qua môđun)
Cho $f \colon X \to Y$.

1. Ánh xạ $f$ liên tục đều khi và chỉ khi $\omega_f(\delta) \to 0$ khi $\delta \to 0^+$.
2. Ánh xạ $f$ liên tục Hölder với số mũ $\alpha$ và hằng số $C$ khi và chỉ khi $\omega_f(\delta) \le C \delta^\alpha$ với mọi $\delta \ge 0$. Nói riêng, $f$ là Lipschitz với hằng số $L$ khi và chỉ khi $\omega_f(\delta) \le L \delta$.
:::

::: proof
1. Cho $f$ liên tục đều và $\varepsilon > 0$. Chọn $\delta$ như trong @def:mcont-uniformly-continuous. Với $\eta < \delta$, mỗi cặp với $d(x, y) \le \eta$ có $d(f(x), f(y)) < \varepsilon$, nên $\omega_f(\eta) \le \varepsilon$. Ngược lại, cho $\omega_f(\delta) \to 0$ và $\varepsilon > 0$. Chọn $\delta$ với $\omega_f(\delta) < \varepsilon$. Khi đó $d(x, y) < \delta$ cho $d(f(x), f(y)) \le \omega_f(\delta) < \varepsilon$.
2. Nếu $\omega_f(\delta) \le C\delta^\alpha$, lấy $\delta = d(x, y)$. Ngược lại, nếu $d(f(x), f(y)) \le C d(x, y)^\alpha$, thì mỗi cặp với $d(x, y) \le \delta$ có $d(f(x), f(y)) \le C\delta^\alpha$.
:::

::: lean prop:mcont-modulus
:::

::: example ex:mcont-sqrt-modulus (Môđun của hàm căn bậc hai)
Cho $f(x) = \sqrt{x}$ trên $[0, 1]$, và cho $0 \le \delta \le 1$. Hiệu $\sqrt{a + \delta} - \sqrt{a} = \delta / (\sqrt{a + \delta} + \sqrt{a})$ giảm khi $a$ tăng. Vậy độ thay đổi lớn nhất trên một bước có độ dài nhiều nhất là $\delta$ xảy ra tại $a = 0$, và
$$ \omega_f(\delta) = \sqrt{\delta} . $$
Môđun này dần tới $0$, và nó nhiều nhất là $\delta^{1/2}$, nhưng không có chặn $L\delta$ nào đúng với $\delta$ nhỏ. @fig:mcont-sqrt-modulus cho thấy hai bước.
:::

::: figure fig:mcont-sqrt-modulus {fig=n3-mcont-sqrt-modulus width=0.6}
Đồ thị của $\sqrt{x}$ trên $[0, 1]$, với hai bước cùng độ dài $\delta = 0.16$. Trên bước tại $0$, đồ thị tăng $\sqrt{\delta} = 0.4$, nhiều nhất trong mọi bước có độ dài này. Trên bước tại $0.6$, nó tăng khoảng $0.097$.
:::

Với $x^2$ trên $[0, 1]$, độ thay đổi lớn nhất trên một bước $\delta$ nằm ở đầu mút phải, và $\omega(\delta) = 1 - (1 - \delta)^2 = 2\delta - \delta^2$. Với $x^\alpha$ trên $[0, 1]$, độ thay đổi lớn nhất nằm tại $0$, và $\omega(\delta) = \delta^\alpha$.

## Môđun từ các mẫu

Trong thực tế, một hàm thường chỉ được biết qua các giá trị của nó tại các điểm mẫu $x_1 < x_2 < \dots < x_n$ của một khoảng. Môđun của các mẫu tại một bước $\delta$ là giá trị lớn nhất của $|y_i - y_j|$ trên các cặp với $x_j - x_i \le \delta$, ở đây $y_i = f(x_i)$. Kiểm tra mọi cặp tốn thời gian tỉ lệ với $n^2$. Một cửa sổ trượt dọc theo các mẫu làm tốt hơn.

::: algorithm alg:mcont-modulus (Môđun của các giá trị mẫu)
1. cho các mẫu $(x_1, y_1), \dots, (x_n, y_n)$ với $x_1 < \dots < x_n$, và một bước $\delta \ge 0$
2. đặt $\ell = 1$, $\omega = 0$, và cho $Q_{\max}$ và $Q_{\min}$ là các hàng đợi chỉ số rỗng
3. với $r = 1, 2, \dots, n$
4. | bỏ khỏi cuối $Q_{\max}$ các chỉ số $i$ với $y_i \le y_r$, rồi thêm $r$ vào cuối
5. | bỏ khỏi cuối $Q_{\min}$ các chỉ số $i$ với $y_i \ge y_r$, rồi thêm $r$ vào cuối
6. | khi $x_r - x_\ell > \delta$, tăng $\ell$ thêm $1$
7. | bỏ khỏi đầu cả hai hàng đợi các chỉ số nhỏ hơn $\ell$
8. | đặt $\omega = \max(\omega, y_{\text{đầu của } Q_{\max}} - y_{\text{đầu của } Q_{\min}})$
9. trả về $\omega$
:::

Tại bước $r$, cửa sổ chứa các chỉ số $\ell, \dots, r$, các mẫu cách $x_r$ về bên trái không quá $\delta$. Hàng đợi $Q_{\max}$ chứa các chỉ số của cửa sổ với các giá trị $y_i$ giảm dần. Một chỉ số rời khỏi nó khi một chỉ số sau có giá trị ít nhất lớn bằng, và một chỉ số như vậy không bao giờ còn có thể là lớn nhất trong một cửa sổ chứa chỉ số sau đó. Vậy đầu của $Q_{\max}$ là chỉ số của giá trị lớn nhất trong cửa sổ, và đầu của $Q_{\min}$ là chỉ số của giá trị nhỏ nhất. Hiệu của chúng là độ thay đổi lớn nhất trong các cặp kết thúc tại $r$. Mỗi cặp với $x_j - x_i \le \delta$ nằm trong cửa sổ của $r = j$, nên giá trị lớn nhất theo $r$ là môđun.

Mỗi chỉ số vào mỗi hàng đợi một lần và rời nó nhiều nhất một lần, và $\ell$ chỉ tăng. Vậy tổng khối lượng công việc tỉ lệ với $n$. Chương trình Go của chương này thực hiện các bước 4 đến 8 như sau.

```go file=examples/N3/modulus/modulus.go region=window
for len(maxq) > 0 && ys[maxq[len(maxq)-1]] <= ys[r] {
    maxq = maxq[:len(maxq)-1] // r beats the last candidate for the maximum
}
maxq = append(maxq, r)
for len(minq) > 0 && ys[minq[len(minq)-1]] >= ys[r] {
    minq = minq[:len(minq)-1] // r beats the last candidate for the minimum
}
minq = append(minq, r)
for xs[r]-xs[lo] > delta {
    lo++ // the window keeps the samples within delta of xs[r]
}
for maxq[0] < lo {
    maxq = maxq[1:]
}
for minq[0] < lo {
    minq = minq[1:]
}
w = math.Max(w, ys[maxq[0]]-ys[minq[0]])
```

Các phép kiểm thử của gói lấy mẫu $\sqrt{x}$ tại $1025$ điểm $i/1024$ và tìm lại đúng $\omega(\delta) = \sqrt{\delta}$ tại các bước $\delta = k/1024$. Nếu $\omega(\delta) \approx C\delta^\alpha$, thì $\log \omega(\delta) \approx \log C + \alpha \log \delta$. Vậy hệ số góc của một đường thẳng khớp với các điểm $(\log \delta, \log \omega(\delta))$ ước lượng một số mũ Hölder. Với $x^{1/4}$, $x^{1/2}$ và $x$, chương trình tìm được các hệ số góc $0.25$, $0.5$ và $1$. @exr:mcont-modulus-compute áp dụng nó cho các hàm có môđun không phải là một lũy thừa.

::: check chk:mcont-uniform
1. Chứng minh rằng $f(x) = 1/x$ liên tục đều trên $[1, \infty)$, và tìm một hằng số Lipschitz.
2. Tìm môđun liên tục của $f(x) = |x|$ trên $\mathbb{R}$ và của $f(x) = \sin x$ trên $\mathbb{R}$, tại một bước $\delta \le \pi$.
3. Chứng minh rằng một hàm liên tục đều $f \colon (0, 1) \to \mathbb{R}$ là bị chặn.
:::
