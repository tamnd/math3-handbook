---
title: Các bất đẳng thức
source: content/P3-probability-theory/02-expectation-integral/02-pexp-inequalities.md
source_hash: "9cbfc5c1"
translator: agent
reviewed_by: ""
---

Một kỳ vọng chỉ là một con số, nhưng nó kiểm soát xác suất của các giá trị lớn. Mục này tập hợp các bất đẳng thức làm việc đó và các bất đẳng thức giữa các mômen. Mỗi bất đẳng thức đi kèm một trường hợp mà nó là chặt, để bạn thấy rằng trong trường hợp tổng quát không thể làm tốt hơn.

::: example ex:pexp-sharp-cases (Khi nào bất đẳng thức Markov và Chebyshev là chặt)
Cố định $a > 0$ và $0 < m \le a$. Cho $X$ nhận giá trị $a$ với xác suất $m/a$ và giá trị $0$ trong trường hợp còn lại. Khi đó $\mathbb{E}[X] = m$ và $\mathbb{P}(X \ge a) = m/a = \mathbb{E}[X]/a$, nên cận Markov là một đẳng thức. Với Chebyshev, cố định $k \ge 1$ và cho $Y$ nhận mỗi giá trị $\pm k$ với xác suất $\frac{1}{2k^2}$ và giá trị $0$ trong trường hợp còn lại. Khi đó $\mathbb{E}[Y] = 0$, $\operatorname{Var}(Y) = 1$ và $\mathbb{P}(|Y| \ge k) = 1/k^2$, đúng bằng cận. Trong cả hai trường hợp, biến đặt toàn bộ khối lượng của nó tại $0$ và tại ngưỡng.
:::

## Markov, Chebyshev và Jensen

Bất đẳng thức Markov của P1 (@thm:markov-inequality) đúng với mỗi biến ngẫu nhiên $X \ge 0$, và N6 chứng minh nó ở @prop:lint-markov: với $a > 0$,
$$ \mathbb{P}(X \ge a) \le \frac{\mathbb{E}[X]}{a} . $$ {#eq:pexp-markov}
Chứng minh chỉ có một dòng: $a \mathbf{1}\{X \ge a\} \le X$, và kỳ vọng bảo toàn thứ tự. Áp dụng nó cho $\varphi(|X|)$ với một hàm không giảm $\varphi \ge 0$ có $\varphi(a) > 0$. Khi đó $\mathbb{P}(|X| \ge a) \le \mathbb{E}[\varphi(|X|)] / \varphi(a)$. Với $\varphi(x) = x^2$ và $X - \mathbb{E}[X]$ thay cho $X$, đây là bất đẳng thức Chebyshev (@thm:chebyshev-inequality). Với $\varphi(x) = e^{\theta x}$, đây là cận Chernoff của P1, mà Chương 8 làm cho chặt.

Bất đẳng thức Jensen của P1 (@thm:jensen) nói rằng $\varphi(\mathbb{E}[X]) \le \mathbb{E}[\varphi(X)]$ với một hàm lồi $\varphi$ và một biến khả tích $X$. N6 chứng minh nó cho mỗi độ đo xác suất ở @prop:lsp-jensen, nhờ một đường thẳng tựa của $\varphi$ tại điểm $\mathbb{E}[X]$. Nếu $\varphi$ lồi chặt thì đẳng thức chỉ xảy ra khi $X$ là hằng số hầu chắc chắn. Chẳng hạn $(\mathbb{E}[X])^2 \le \mathbb{E}[X^2]$, với đẳng thức chỉ khi biến là hằng số, và hiệu giữa hai vế là phương sai.

## Hölder và Lyapunov

Cho $1 < p < \infty$ và cho $q$ là số mũ liên hợp, với $\frac1p + \frac1q = 1$. Với các biến ngẫu nhiên, bất đẳng thức Hölder (N6, @thm:lsp-holder) có dạng
$$ \mathbb{E}|XY| \le \big(\mathbb{E}|X|^p\big)^{1/p} \big(\mathbb{E}|Y|^q\big)^{1/q} . $$ {#eq:pexp-holder}
Với $p = q = 2$, đó là bất đẳng thức Cauchy-Schwarz $\mathbb{E}|XY| \le \sqrt{\mathbb{E}[X^2] \, \mathbb{E}[Y^2]}$. Trên một không gian xác suất, ta có thể lấy $Y = 1$, và khi đó bất đẳng thức Hölder so sánh các mômen của một biến. Điều này cho **bất đẳng thức Lyapunov**.

::: proposition prop:pexp-lyapunov (Bất đẳng thức Lyapunov)
Cho $X$ là một biến ngẫu nhiên và $0 < p < q < \infty$. Khi đó
$$ \big(\mathbb{E}|X|^p\big)^{1/p} \le \big(\mathbb{E}|X|^q\big)^{1/q} , $$
trong $[0, \infty]$. Vậy $p \mapsto (\mathbb{E}|X|^p)^{1/p}$ là hàm không giảm, và một biến ngẫu nhiên có mômen hữu hạn cấp $q$ thì có mômen hữu hạn mọi cấp $p < q$.
:::

::: proof
Đặt $r = q/p > 1$ và áp dụng @eq:pexp-holder với số mũ $r$ cho các biến $|X|^p$ và $1$:
$$ \mathbb{E}|X|^p = \mathbb{E}\big[|X|^p \cdot 1\big] \le \big(\mathbb{E}|X|^{pr}\big)^{1/r} \big(\mathbb{E}[1]\big)^{1 - 1/r} = \big(\mathbb{E}|X|^q\big)^{p/q} . $$
Lấy lũy thừa $1/p$ của cả hai vế. Nếu $\mathbb{E}|X|^q = \infty$ thì không có gì phải chứng minh.
:::

@fig:pexp-lyapunov vẽ hàm $p \mapsto (\mathbb{E}|X|^p)^{1/p}$ cho ba phân phối, với các giá trị chính xác tính từ hàm gamma. Một mô phỏng với hạt giống $3$ và $400\,000$ lần rút từ mỗi phân phối cho các giá trị sau, với giá trị chính xác trong ngoặc:

| $p$ | đều trên $[0, 1]$ | mũ | chuẩn tắc |
| --- | --- | --- | --- |
| $0.5$ | $0.4448$ ($0.4444$) | $0.7852$ ($0.7854$) | $0.6785$ ($0.6760$) |
| $1$ | $0.5005$ ($0.5000$) | $0.9998$ ($1.0000$) | $0.8005$ ($0.7979$) |
| $2$ | $0.5779$ ($0.5774$) | $1.4140$ ($1.4142$) | $1.0028$ ($1.0000$) |
| $4$ | $0.6692$ ($0.6687$) | $2.2151$ ($2.2134$) | $1.3190$ ($1.3161$) |

Mỗi cột đều tăng, đúng như mệnh đề khẳng định. Với phân phối đều, các giá trị tiến tới $1$, giá trị lớn nhất của biến. Với phân phối mũ, chúng tăng không bị chặn, xấp xỉ như $p/e$, vì phân phối này không có giá trị lớn nhất.

::: figure fig:pexp-lyapunov {fig=p3-pexp-lyapunov width=0.8}
Các chuẩn $(\mathbb{E}|X|^p)^{1/p}$ theo $p$ cho phân phối đều trên $[0, 1]$, phân phối chuẩn tắc và phân phối mũ với kỳ vọng $1$. Mỗi đường cong đều không giảm. Các chấm đánh dấu kỳ vọng $\frac12$ của phân phối đều, độ lệch chuẩn $1$ của phân phối chuẩn tắc và kỳ vọng $1$ của phân phối mũ.
:::

::: pitfall pit:pexp-lyapunov-needs-probability (Bất đẳng thức Lyapunov cần một độ đo hữu hạn)
Chứng minh đã dùng $\mathbb{E}[1] = 1$. Trên đường thẳng với độ đo Lebesgue, không có bất đẳng thức như vậy. Hàm $f(x) = 1/x$ trên $[1, \infty)$ có $\int f^2 < \infty$ và $\int f = \infty$, nên nó thuộc $L^2$ nhưng không thuộc $L^1$. Các bao hàm $L^q \subseteq L^p$ với $p < q$ đúng trên một không gian xác suất (N6, @prop:lsp-inclusions), còn trên đường thẳng thì chúng sai.
:::

## Công thức đuôi

P1 đã chứng minh rằng $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > t) \, dt$ với một biến $X \ge 0$ có mật độ, và dạng tổng cho một biến nhận giá trị trong $\{0, 1, 2, \ldots\}$ (@prop:tail-formula). Nhờ định lý Tonelli, công thức đúng với mỗi $X \ge 0$, và N6 chứng minh nó ở @prop:fub-tail-formula. Chứng minh viết $X$ thành một tích phân của các hàm chỉ thị, $X(\omega) = \int_0^\infty \mathbf{1}\{X(\omega) > t\} \, dt$, rồi đổi thứ tự hai tích phân:
$$ \mathbb{E}[X] = \mathbb{E} \int_0^\infty \mathbf{1}\{X > t\} \, dt = \int_0^\infty \mathbb{P}(X > t) \, dt . $$ {#eq:pexp-tail}
Tương tự, $\mathbb{E}[X^p] = \int_0^\infty p t^{p - 1} \, \mathbb{P}(X > t) \, dt$ với $p > 0$. @fig:pexp-tail-formula biểu diễn công thức như một diện tích. Kỳ vọng là diện tích nằm giữa hàm phân phối và mức $1$.

::: figure fig:pexp-tail-formula {fig=p3-pexp-tail-formula width=1.0 panels=2}
Kỳ vọng là diện tích nằm trên hàm phân phối $F$ và dưới mức $1$. (a) Một con xúc xắc cân đối: sáu dải có chiều cao $\mathbb{P}(X > k) = 1, \frac56, \ldots, \frac16$ với $k = 0, \ldots, 5$, tổng diện tích $3.5$. (b) Phân phối mũ với kỳ vọng $1$: diện tích dưới đồ thị của $e^{-t}$, bằng $1$.
:::

Công thức đúng với mọi phân phối, nên nó đúng với phân phối thực nghiệm của một mẫu. Khi đó nó là một đồng nhất thức mà một chương trình có thể kiểm tra. Tích phân của tỉ lệ các phần tử mẫu lớn hơn $t$ là một tổng trên mẫu đã sắp xếp, và nó bằng trung bình mẫu.

```go file=examples/P3/integrability/integrability.go region=tail
a := append([]float64(nil), xs...)
sort.Float64s(a)
n := float64(len(a))
s, prev := 0.0, 0.0
for i, x := range a {
    s += (x - prev) * (n - float64(i)) / n // n - i points lie above t in (prev, x)
    prev = x
}
return s
```

Với $100\,000$ lần rút từ phân phối hình học có xác suất thành công $\frac14$ và hạt giống $4$, trung bình mẫu và tích phân đuôi đều bằng $3.9935$, và kỳ vọng chính xác là $4$.

::: check chk:pexp-inequalities
1. Cho $X$ có phân phối mũ với kỳ vọng $1$. So sánh $\mathbb{P}(X \ge 3)$ với cận Markov, và so sánh với cận Chebyshev cho $\mathbb{P}(|X - 1| \ge 2)$.
2. Dùng bất đẳng thức Lyapunov để chứng tỏ rằng $\mathbb{E}|X| \le \sqrt{\mathbb{E}[X^2]}$.
3. Cho $X$ có phân phối đều trên $\{1, 2, 3\}$. Tính $\sum_{k \ge 0} \mathbb{P}(X > k)$.
:::
