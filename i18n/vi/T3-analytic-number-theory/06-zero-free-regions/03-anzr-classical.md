---
title: "Miền cổ điển của hàm zeta"
source: content/T3-analytic-number-theory/06-zero-free-regions/03-anzr-classical.md
source_hash: "3c6dc342"
translator: agent
reviewed_by: ""
---

## Bất đẳng thức về góc

Chứng minh của @thm:gz-no-zeros-line đã loại các không điểm khỏi đường thẳng $\sigma = 1$ bằng
$$ 3 + 4 \cos\theta + \cos 2\theta = 2 (1 + \cos\theta)^2 \ge 0 . $$ {#eq:anzr-angle}
Với $\sigma > 1$ ta có $-\operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + it) = \sum_n \Lambda(n) n^{-\sigma} \cos(t \log n)$. Vậy @eq:anzr-angle với $\theta = t \log n$ cho, với mọi số thực $t$,
$$ -3 \, \frac{\zeta'}{\zeta}(\sigma) - 4 \operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + it) - \operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + 2it) \ge 0 . $$ {#eq:anzr-three-four-one}
Trường hợp dấu bằng xảy ra là quan trọng (@fig:anzr-trigonometric): một không điểm ở gần $\sigma = 1$ đòi hỏi $\cos(\gamma \log p)$ gần $-1$ với hầu hết các số nguyên tố, và khi đó $\cos(2\gamma \log p)$ gần $1$.

::: figure fig:anzr-trigonometric {fig=t3-anzr-trigonometric width=0.8}
Tổng $3 + 4\cos\theta + \cos 2\theta$ (nét liền) và các phần của nó: $3$ (chấm chấm), $4\cos\theta$ (nét đứt) và $\cos 2\theta$ (gạch chấm). Tổng chỉ bằng $0$ tại $\theta = \pi$.
:::

Đặt $\sigma = 1 + \delta$, và cho $\beta + i\gamma$ là một không điểm. Cực điểm tại $1$ cho khoảng $\frac3\delta$ trong số hạng thứ nhất. Không điểm cho khoảng $-\frac{4}{\delta + 1 - \beta}$ trong số hạng thứ hai. Nếu $1 - \beta$ nhỏ hơn $\delta$ nhiều, thì tổng này khoảng $-\frac1\delta$, và phần còn lại của công thức phải bù cho nó. Phần còn lại có cỡ $\log|\gamma|$. Vậy $1 - \beta$ không thể nhỏ hơn một hằng số chia cho $\log|\gamma|$.

## Hai cận của hàm zeta

Để có một giá trị bằng số của hằng số này, ta cần hai ước lượng với các con số cụ thể. Ước lượng thứ nhất là
$$ - \frac{\zeta'}{\zeta}(\sigma) < \frac{1}{\sigma - 1} \qquad (1 < \sigma \le 2) . $$ {#eq:anzr-pole}
Hàm $x^{-\sigma}$ lồi. Vì thế tích phân của nó trên $[n, n + 1]$ không vượt quá trung bình của các giá trị tại hai đầu mút, và lấy tổng theo $n \ge 1$, ta được $\zeta(\sigma) \ge \frac{1}{\sigma - 1} + \frac12$. Hàm $x^{-\sigma} \log x$ lúc đầu tăng rồi giảm, với giá trị lớn nhất $\frac{1}{e\sigma}$. Vì thế tổng của nó theo $n$ không vượt quá tích phân của nó cộng với giá trị này, và $-\zeta'(\sigma) \le \frac{1}{(\sigma - 1)^2} + \frac{1}{e\sigma}$. Vì $\frac{1}{e\sigma} < \frac12 \le \frac{1}{2(\sigma - 1)}$, đại lượng này nhỏ hơn $\frac{1}{\sigma - 1} \zeta(\sigma)$.

Ước lượng thứ hai là một cận của độ lớn của $\zeta(s)$ trong các đĩa của @eq:anzr-center:
$$ |\zeta(s)| \le 2.4 \, |t|^{7/16} \qquad \big( \tfrac{9}{16} \le \sigma \le \tfrac{25}{16} , \ |t| \ge 13 \big) . $$ {#eq:anzr-zeta-size}
Giả sử $t > 0$, và lấy $K = 0$ cùng số nguyên nhỏ nhất $N \ge t$ trong @eq:anzf-zeta-em. Tổng theo $n < N$ không vượt quá $1 + \int_1^t x^{-9/16} dx = \frac{16}{7} t^{7/16} - \frac97$. Hai số hạng tiếp theo không vượt quá $\frac{(t + 1)^{7/16}}{t} + \frac12 t^{-9/16}$, và số này nhỏ hơn $\frac97$. Theo @eq:anzf-em-bound, phần dư không vượt quá
$$ \frac{|s| |s + 1|}{12 (\sigma + 1)} N^{-\sigma - 1} \le \frac{(t + 3)^2}{18.75} \, t^{-25/16} \le \frac{(16/13)^2}{18.75} \, t^{7/16} < 0.081 \, t^{7/16} . $$
Cộng lại, ta được một số nhỏ hơn $2.37 \, t^{7/16}$.

Với $\sigma > 1$ ta còn cần $\big| \frac{1}{\zeta(s)} \big| = \big| \sum_n \mu(n) n^{-s} \big| \le \zeta(\sigma)$. Tại $\sigma = \frac{17}{16}$, số này không vượt quá $1 + \frac{1}{\sigma - 1} = 17$.

## Định lý

Một **miền không chứa không điểm** của $\zeta(s)$ là một tập có dạng $\sigma \ge 1 - \eta(t)$, trong đó $\eta$ là một hàm dương, sao cho tập này không chứa không điểm nào của $\zeta(s)$.

::: theorem thm:anzr-zeta (Miền cổ điển, de la Vallée Poussin)
Có một hằng số $c > 0$ sao cho $\zeta(s) \neq 0$ với mọi $s \neq 1$ thỏa mãn
$$ \sigma \ge 1 - \frac{c}{\log(|t| + 2)} . $$ {#eq:anzr-zeta}
Ta có thể lấy $c = \frac{1}{4100}$.
:::

::: proof
*Các không điểm thấp.* Miền này nằm trong $\sigma > 0$, và $\zeta$ không có không điểm với $\sigma \ge 1$. Vì thế ta chỉ cần xét các không điểm không tầm thường. Chúng có $|\gamma| > 14$ theo @prop:anzf-no-low-zero. Vậy cực điểm tại $1$ không bao giờ đến gần các đĩa của ta. Vì $\zeta(\bar s) = \overline{\zeta(s)}$, ta có thể giả sử $\rho = \beta + i\gamma$ là một không điểm với $\gamma > 14$. Ta có thể giả sử $\beta \ge \frac{13}{16}$, vì nếu không thì không còn gì để chứng minh.

*Công thức địa phương.* Dùng @lem:anzr-local với $R = \frac12$ và tâm $s_0 = \frac{17}{16} + i\gamma$. Trong đĩa lớn, các độ cao nằm giữa $13$ và $\gamma + \frac12$. Theo @eq:anzr-zeta-size và $\frac{1}{|\zeta(s_0)|} \le 17$, ta có thể lấy $M = M_1 = \log 40.8 + \frac{7}{16} \log(\gamma + \frac12)$. Không điểm $\rho$ cách $s_0$ không quá $\frac14$. Đặt $\sigma = 1 + \delta$ với $0 < \delta \le \frac{3}{16}$. Giữ lại không điểm $\rho$ trong @eq:anzr-one-sided và bỏ các không điểm khác. Với tâm $\frac{17}{16} + 2i\gamma$, bỏ mọi không điểm:
$$ -\operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + i\gamma) \le 32 M_1 - \frac{1}{\sigma - \beta} , \qquad -\operatorname{Re} \frac{\zeta'}{\zeta}(\sigma + 2i\gamma) \le 32 M_2 , $$
với $M_2 = \log 40.8 + \frac{7}{16} \log(2\gamma + \frac12)$.

*Ghép lại.* Từ @eq:anzr-three-four-one tại $t = \gamma$ và từ @eq:anzr-pole, ta được
$$ \frac{4}{\delta + 1 - \beta} < \frac3\delta + 32 (4 M_1 + M_2) . $$ {#eq:anzr-main-inequality}
Đặt $U = \log(\gamma + 2)$. Khi đó $\log(2\gamma + \frac12) \le U + \log 2$, và $4 M_1 + M_2 \le 5 \log 40.8 + \frac{7}{16} \log 2 + \frac{35}{16} U < 18.85 + 2.1875 \, U < 9U$, vì $U > \log 16$ và $6.8125 \cdot \log 16 = 18.88\ldots$ Vậy số hạng cuối trong @eq:anzr-main-inequality nhỏ hơn $288 U$.

*Chọn $\delta$.* Đặt $\delta = \frac{u}{288 U}$ với một số $u$ giữa $0$ và $1$. Khi đó $\frac{4}{\delta + 1 - \beta} < \frac{3 + u}{\delta}$, nên
$$ 1 - \beta > \delta \Big( \frac{4}{3 + u} - 1 \Big) = \frac{u (1 - u)}{3 + u} \cdot \frac{1}{288 U} . $$ {#eq:anzr-choice}
Thừa số thứ nhất lớn nhất tại $u = \sqrt{12} - 3 = 0.4641\ldots$, và ở đó nó bằng $(2 - \sqrt3)^2 = 0.07179\ldots$ Vậy $1 - \beta > \frac{1}{4012 \, U} > \frac{1}{4100 \, U}$, và $\delta < \frac{3}{16}$ như ta cần.
:::

::: example ex:anzr-constant (Hằng số này từ đâu ra)
Ba con số cho $4100$. Thừa số $32$ là $\frac{16}{R}$. Số $9$ là cận của $\frac{4M_1 + M_2}{U}$, và thương này bằng $8.905$ tại $\gamma = 14$ rồi giảm về $\frac{35}{16}$ khi $\gamma \to \infty$. Số thứ ba là $(2 - \sqrt3)^{-2} = 13.93$. Với các độ cao lớn, tích của chúng là $32 \cdot \frac{35}{16} \cdot 13.93 = 975$.
:::

Tổng quát, một tổng lượng giác $a_0 + a_1 \cos\theta + \dots$ không bao giờ âm dẫn tới thừa số $\frac{u (a_1 - a_0 - u)}{a_0 + u}$ trong @eq:anzr-choice. Chương trình cho giá trị lớn nhất của nó và số $u$ tốt nhất:

```go file=examples/T3/regions/regions.go region=gain
d := math.Sqrt(a1) - math.Sqrt(a0)
return d * d, math.Sqrt(a0) * d
```

Các hệ số khác được nhân vào sai số, và @exr:anzr-polynomials so sánh hai tổng. Điều kiện $a_1 > a_0$ là cần thiết (@exr:anzr-coefficients).

## Các hằng số tốt hơn

Các phương pháp tốt hơn thêm nhiều ý tưởng và dùng các không điểm đã tính được. Năm 2005, Kadiri chứng minh rằng $\zeta(s)$ không có không điểm với
$$ \sigma \ge 1 - \frac{1}{5.69693 \, \log|t|} , \qquad |t| \ge 2 $$ {#eq:anzr-kadiri}
[@kadiri2005]. Chúng tôi phát biểu kết quả này nhưng không chứng minh. Bảng sau so sánh các độ rộng.

| $t$ | $10^3$ | $10^6$ | $10^{12}$ |
|---|---|---|---|
| $\frac{1}{5.69693 \log t}$ | $0.0254$ | $0.0127$ | $0.00635$ |
| $\frac{1}{4100 \log(t + 2)}$ | $0.0000353$ | $0.0000177$ | $0.00000883$ |

Hai hằng số khác nhau $720$ lần, nhưng dạng thì như nhau: khi bình phương $t$, độ rộng giảm một nửa.

::: check chk:anzr-classical
1. Vì sao chứng minh lại cần dùng độ cao $2\gamma$?
2. Thay $4$ bằng $3$ trong @eq:anzr-main-inequality. Khi đó bất đẳng thức nói gì?
3. Giả sử ta biết rằng $|\zeta(s)| \le e^{\sqrt{\log|t|}}$ với $\sigma \ge \frac{9}{16}$ và $|t|$ lớn. Chứng minh sẽ cho độ rộng nào?
:::
