---
title: Lời giải
source: content/N10-dynamical-systems/07-logistic-family/solutions.md
source_hash: "7363f3ba"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:logi-family
1. Điểm bất động $p_\mu$ hút với $1 < \mu \le 3$, với một nhân tử trong $(-1, 1)$ khi $\mu < 3$ và theo @thm:logi-global tại $\mu = 3$. Với $\mu = 1 + hr$ điều này có nghĩa là $0 < h \le 2/r$.
2. Với $\mu = 2.5$, $p_\mu = 0.6$ với nhân tử $2 - \mu = -0.5$. Với $\mu = 4$, $p_\mu = \frac34$ với nhân tử $-2$.
3. Trên $I$ ánh xạ $f$ giảm, nên các quỹ đạo của nó nhảy từ phía này sang phía kia của $p_\mu$, và @lem:logi-monotone không áp dụng được cho nó. Ánh xạ $f^2$ tăng trên $I$, và bổ đề áp dụng được.
:::

::: answer chk:logi-period-doubling
1. Chu trình là $\{ \frac12, \frac{1 + \sqrt5}{4} \} = \{ 0.5, 0.809 \}$, và nhân tử của nó là $5 - (\sqrt5)^2 = 0$.
2. Nhân tử là $5 - 6 = -1$. Chu trình thôi hút, và một chu trình hút $4$ điểm ra đời gần nó.
3. Có. Mọi $\mu > 3$ cho một chu trình $2$ điểm, ở đây là $\{ \frac37, \frac67 \}$, nhưng nhân tử $-\frac54$ của nó cho thấy nó đẩy.
:::

::: answer chk:logi-sharkovskii
1. $7 \triangleright 10 \triangleright 12 \triangleright 24 \triangleright 96 \triangleright 64 \triangleright 1$, vì $10 = 2 \cdot 5$, $12 = 4 \cdot 3$, $24 = 8 \cdot 3$ và $96 = 32 \cdot 3$.
2. Ở đây $20 = 4 \cdot 5$. Nó kéo theo $40 = 8 \cdot 5$, $28 = 4 \cdot 7$ và $16$. Nó không kéo theo $3$ hay $5$, các số này đứng trước nó.
3. Không. $6 = 2 \cdot 3$ đứng trước $10 = 2 \cdot 5$, nên một điểm chu kỳ nguyên tố $6$ kéo theo một điểm chu kỳ nguyên tố $10$.
:::

::: answer chk:logi-li-yorke
1. Vì $3.835 > 1 + \sqrt8$, ánh xạ có một chu trình $3$ điểm và do đó có mọi chu kỳ. Chỉ chu trình $3$ điểm hút, theo @cor:logi-one-cycle.
2. Không. Khoảng cách $|f^n(x) - f^n(y)|$ bằng $q_2 - q_1$ với mọi $n$, nên giới hạn dưới của nó dương.
3. Không nhất thiết. Giả thiết đòi hỏi một điểm chu kỳ $3$, và một điểm chu kỳ nguyên tố $5$ không kéo theo một điểm như vậy (@exr:logi-period-five).
:::

::: answer chk:logi-schwarzian
1. Với $e^x$ mọi đạo hàm đều là $e^x$, và $S f = 1 - \frac32 = -\frac12$. Với $x^3$, $S f = 6/(3x^2) - \frac32 (6x/(3x^2))^2 = 2/x^2 - 6/x^2 = -4/x^2$.
2. Âm, theo @prop:logi-schwarzian-composition áp dụng hai lần.
3. Điểm tới hạn $\frac12$, và cùng với nó là các điểm của chu trình.
:::

::: answer chk:logi-feigenbaum
1. $\mu_5 \approx \mu_4 + (\mu_4 - \mu_3)/\delta = 3.564407 + 0.020317/4.669 = 3.568758$. Bảng cho $3.568759$.
2. $\mu_\infty \approx s_3 + (s_3 - s_2)/(\delta - 1) = 3.5546409 + 0.0560792/3.6692 = 3.569925$, nhỏ hơn giá trị thực $2 \cdot 10^{-5}$.
3. Nhân tử bằng $0$, theo @prop:logi-superstable. Không: cùng mệnh đề đó chứng tỏ rằng chu trình $4$ điểm là chu trình hút duy nhất.
:::

::: answer chk:logi-kneading
1. $RRR\ldots$ lớn hơn: phần chung $RR$ có hai chữ $R$, và $L < R$. $RLLL\ldots$ lớn hơn: phần chung $RLL$ có một chữ $R$, nên thứ tự của các chữ thứ tư bị đảo ngược.
2. Chứng minh của @thm:logi-global chứng tỏ rằng $f_\mu$ ánh xạ $I = [\frac12, \frac{\mu}{4}]$ vào chính nó, nên $f_\mu^k(\frac12) \ge \frac12$ với mọi $k$. Đẳng thức với một $k \ge 1$ nào đó sẽ đặt $\frac12$ trên một chu trình không phải là điểm bất động, vì $f_\mu(\frac12) = \frac{\mu}{4} > \frac12$. Với $\mu \le 3$ mọi quỹ đạo dần tới các điểm bất động, nên không có chu trình như vậy. Vậy mọi chữ đều là $R$.
3. $W_3 = RLRRRLR$ có năm chữ $R$, nên $x = L$ và $W_4 = RLRRRLR\,L\,RLRRRLR$.
:::

## Bài tập

::: solution exr:logi-fixed-multipliers
1. Nhân tử $2 - \mu$ triệt tiêu tại $\mu = 2$, nơi $p_2 = \frac12$, và bằng $-\frac12$ tại $\mu = \frac52$.
2. Các điểm bất động của $f_\mu$ là điểm bất động của $f_\mu^2$, nên $f_\mu(x) - x = -x (\mu x - \mu + 1)$ chia hết $f_\mu^2(x) - x$. Khai triển,
$$ f_\mu^2(x) - x = -x (\mu x - \mu + 1) \bigl( \mu^2 x^2 - \mu (\mu + 1) x + \mu + 1 \bigr) . $$
Tại $\mu = 3$ nhân tử bậc hai là $9x^2 - 12x + 4 = (3x - 2)^2$, và $\mu x - \mu + 1 = 3x - 2$.
3. Theo định lý giá trị trung bình, $f_\mu(x) - p_\mu = f_\mu'(\xi)(x - p_\mu)$ với $\xi$ nằm giữa $x$ và $p_\mu$. Gần $p_\mu$, $f_\mu'(\xi)$ gần $2 - \mu$, nên nó dương khi $\mu < 2$ và âm khi $\mu > 2$. Trong trường hợp thứ nhất $f_\mu(x) - p_\mu$ cùng dấu với $x - p_\mu$, trong trường hợp thứ hai thì trái dấu. Quỹ đạo ở gần $p_\mu$, vì $p_\mu$ hút.
:::

::: solution exr:logi-seven-halves
1. $f(\frac37) = \frac72 \cdot \frac37 \cdot \frac47 = \frac67$ và $f(\frac67) = \frac72 \cdot \frac67 \cdot \frac17 = \frac37$. Trong công thức, $(\mu + 1)(\mu - 3) = \frac92 \cdot \frac12 = \frac94$, và $q_{1,2} = (\frac92 \mp \frac32)/7 = \frac37, \frac67$.
2. $f'(x) = \frac72 (1 - 2x)$ cho $f'(\frac37) = \frac12$ và $f'(\frac67) = -\frac52$, với tích $-\frac54 = 5 - (\frac52)^2$. Điểm bất động $p_\mu = \frac57$ có nhân tử $2 - \frac72 = -\frac32$. Không cái nào hút.
3. $\mu_2 = 3.449 < 3.5 < \mu_3 = 3.544$, nên chu trình hút có chu kỳ $4$. Về mặt số, nó là $0.38282$, $0.50088$, $0.82694$, $0.87500$.
:::

::: solution exr:logi-order
1. Thứ tự bắt đầu bằng $3, 5, 7, 9, 11, 13, 15, 17$ và kết thúc bằng $16, 8, 4, 2, 1$.
2. Chu kỳ $6 = 2 \cdot 3$ kéo theo mọi số trừ các số lẻ $m \ge 3$. Chu kỳ $9$ kéo theo mọi số trừ $3$, $5$ và $7$. Chu kỳ $16$ kéo theo $8$, $4$, $2$ và $1$.
3. Cho $n = 2^a m$ với $m \ge 3$ lẻ là một chu kỳ. Khi đó $n \triangleright 2^a (m + 2) \triangleright 2^a (m + 4) \triangleright \cdots$, nên theo @thm:logi-sharkovskii mọi số này đều là chu kỳ. Nếu mọi chu kỳ là lũy thừa của $2$ và $2^a$ là một chu kỳ, thì mọi lũy thừa nhỏ hơn của $2$ cũng vậy. Vậy tập này là $\{ 1, 2, \ldots, 2^a \}$ với chu kỳ lớn nhất $2^a$, hoặc mọi lũy thừa của $2$ nếu không có chu kỳ lớn nhất.
:::

::: solution exr:logi-euler
1. $y_{n+1} = (1 + hr) y_n - hr \, y_n^2/K = \mu y_n \bigl( 1 - hr \, y_n/(\mu K) \bigr)$. Nhân với $hr/(\mu K)$ cho $x_{n+1} = \mu x_n (1 - x_n)$.
2. Ánh xạ $f_\mu$ đưa $[0, 1]$ vào chính nó đúng khi $\mu/4 \le 1$, tức là $h \le 3/r$. Với $h > 3/r$ điểm $x_0 = \frac12$ cho $x_1 = \mu/4 > 1$ và $x_2 < 0$. Với $x < 0$ ta có $f_\mu(x) = \mu x (1 - x) < \mu x < x$, nên $x_n$ giảm, và nó dần tới $-\infty$, vì không có điểm bất động nào dưới $0$. Quần thể $y_n$ trở thành âm.
3. Ở đây $\mu = 3.2$, và lược đồ dần tới chu trình $2$ điểm $q_1 = 0.51304$, $q_2 = 0.79946$ (@exr:logi-two-cycle-global). Với $y = \mu K x/(hr) = 1.4545 x$ các giá trị là $0.7462$ và $1.1628$, ở hai phía của sức chứa $1$.
:::

::: solution exr:logi-superstable-two
1. $f_\mu(\frac12) = \frac{\mu}{4}$ và $f_\mu(\frac{\mu}{4}) = \mu^2 (4 - \mu)/16$. Giá trị này bằng $\frac12$ khi $\mu^2 (4 - \mu) = 8$, tức là $\mu^3 - 4\mu^2 + 8 = 0$, và $(\mu - 2)(\mu^2 - 2\mu - 4) = \mu^3 - 4\mu^2 + 8$.
2. Các nghiệm là $2$ và $1 \pm \sqrt5$. Chỉ $1 + \sqrt5 = 3.236$ nằm trong $(2, 4]$, và tại đó $f_\mu(\frac12) = \frac{1 + \sqrt5}{4} \ne \frac12$, nên chu kỳ nguyên tố là $2$. Ngoài ra $3 < 3.236 < 3.449$.
3. Tại $\mu = 1 + \sqrt5$, $(\mu + 1)(\mu - 3) = (2 + \sqrt5)(\sqrt5 - 2) = 1$, nên $q_{1,2} = (2 + \sqrt5 \mp 1)/(2 + 2\sqrt5)$. Điều này cho $q_1 = \frac12$ và $q_2 = (3 + \sqrt5)/(2 + 2\sqrt5) = \frac{1 + \sqrt5}{4}$. Nhân tử là $5 - (\sqrt5)^2 = 0$.
:::

::: solution exr:logi-schwarzian-examples
1. $f' = \mu (1 - 2x)$, $f'' = -2\mu$ và $f''' = 0$, nên $S f = -\frac32 \bigl( 2/(1 - 2x) \bigr)^2 = -6/(1 - 2x)^2$.
2. $f' = 3(x^2 - 1)$, $f'' = 6x$, $f''' = 6$, và
$$ S f = \frac{2}{x^2 - 1} - \frac32 \cdot \frac{4x^2}{(x^2 - 1)^2} = -\frac{2(2x^2 + 1)}{(x^2 - 1)^2} < 0 . $$
3. Với $\Delta = ad - bc$, $f' = \Delta/(cx + d)^2$, $f''/f' = -2c/(cx + d)$ và $f'''/f' = 6c^2/(cx + d)^2$. Vậy $S f = 6c^2/(cx + d)^2 - \frac32 \cdot 4c^2/(cx + d)^2 = 0$.
4. Viết $f'(x) = a \prod_i (x - a_i)$ với các $a_i$ thực, có ít nhất một số như vậy. Khi đó $N = f''/f' = \sum_i 1/(x - a_i)$ và $N' = -\sum_i 1/(x - a_i)^2 < 0$, nên $S f = N' - \frac12 N^2 < 0$.
5. $f' = 3x^2 + 1$, $f'' = 6x$, $f''' = 6$, nên $S f(0) = 6 > 0$. Các nghiệm của $f'$ là $\pm i/\sqrt3$, chúng không thực.
:::

::: solution exr:logi-period-three-hand
1. Các giá trị cho chu trình $0 \mapsto \frac12 \mapsto 1 \mapsto 0$. Trên $[0, \frac12]$, $f(x) = \frac12 + x > x$, và trên $[\frac12, 1]$, $f(x) = 2 - 2x$, với điểm bất động $\frac23$.
2. $f(\frac13) = \frac56$ và $f(\frac56) = 2 - \frac53 = \frac13$.
3. $f(I) = J$ và $f(J) = [0, 1]$, nên $I \to J$, $J \to I$ và $J \to J$. Cho $x \in I$ đi theo vòng. Khi đó $x_1 = \frac12 + x$, $x_2 = 2 - 2x_1 = 1 - 2x$, $x_3 = 2 - 2x_2 = 4x$ và $x_4 = 2 - 8x$. Đặt $x_4 = x$ cho $x = \frac29$, và quỹ đạo $\frac29, \frac{13}{18}, \frac59, \frac89$ đi theo vòng. Bốn điểm khác nhau, nên chu kỳ nguyên tố là $4$.
4. Mọi $n \ge 1$, theo @thm:logi-period-three.
:::

::: solution exr:logi-newton-superstable
1. $G$ suy ra từ phần 1 của @exr:logi-superstable-two. Trong @eq:logi-parameter-derivative, $x_1 = \frac{\mu}{4}$ và $x_1' = \frac14$, và $x_2' = \frac{\mu}{4}(1 - \frac{\mu}{4}) + \mu (1 - \frac{\mu}{2}) \frac14 = \frac{\mu}{2} - \frac{3\mu^2}{16}$, chính là $G'(\mu)$.
2. $G(3.2) = 0.012$ và $G'(3.2) = -0.32$, nên bước này cho $3.2375$, với sai số $1.4 \cdot 10^{-3}$. Hai bước tiếp theo cho $3.2360701$ và $3.2360679775$, với sai số $2 \cdot 10^{-6}$ và $5 \cdot 10^{-12}$.
3. $G'$ triệt tiêu tại $\mu = \frac83$, nơi $G$ đạt cực đại $\frac{16}{27} - \frac12 > 0$. Gần điểm này bước $G/G'$ rất lớn: từ $2.7$ nó dẫn tới $8.17$, ngoài $[0, 4]$.
:::

::: solution exr:logi-doubling-operator
1. $D(\mathrm{id})(x) = \frac23 + x$ trên $[0, \frac13]$, $2 - 3x$ trên $[\frac13, \frac23]$ và $x - \frac23$ trên $[\frac23, 1]$. Điểm bất động là $\frac12$. Một điểm $x \in [0, \frac13]$ đi tới $\frac23 + x$ rồi quay lại $x$, nên nó có chu kỳ nguyên tố $2$. Các chu kỳ nguyên tố là $\{ 1, 2 \} = \{ 1 \} \cup 2 \{ 1 \}$.
2. Ở đây $S$ chứa mọi số trừ $3$, và các chu kỳ của $D g$ là $1$ và các số $2k$ với $k \ne 3$. Vậy $10$, $12$ và $20$ là chu kỳ, còn $3$ và $6$ thì không.
3. Chứng minh cho thấy mọi điểm tuần hoàn khác $z$ nằm trong hai phần ba ở ngoài và có chu kỳ nguyên tố chẵn. Hai phần ba ở ngoài không chứa điểm bất động nào, vì $F$ hoán đổi chúng. Vậy $z$ là điểm bất động duy nhất, và không có chu kỳ lẻ nào khác.
:::

::: solution exr:logi-kneading-word
1. Quỹ đạo là $0.87464$, $0.38360$, $0.82724$, $0.5$, nên $K = RLRC$.
2. Dưới $s_1$ nó là $RRR\ldots$ và trên đó nó là $RLRL\ldots$. Điểm thứ hai $f_\mu^2(\frac12)$ đi qua $\frac12$ tại $s_1$, và quỹ đạo đi theo chu trình $2$ điểm, mà điểm $q_1$ của nó nằm trên $\frac12$ trước $s_1$ và nằm dưới điểm này sau đó.
3. Độ dài $\ell_n$ thỏa mãn $\ell_1 = 1$ và $\ell_{n+1} = 2 \ell_n + 1$, nên $\ell_n = 2^n - 1$. Cho $r_n$ là số chữ $R$ trong $W_n$, với $r_1 = 1$. Nếu $r_n$ lẻ, thì $x = L$ và $r_{n+1} = 2 r_n$ chẵn. Nếu $r_n$ chẵn, thì $x = R$ và $r_{n+1} = 2 r_n + 1$ lẻ. Vậy $r_n$ lẻ đúng khi $n$ lẻ, và $x$ là $L$ với $n$ lẻ và $R$ với $n$ chẵn.
:::

::: solution exr:logi-tent-periods
1. Với $n = 1$ đây là định nghĩa. Ánh xạ $T$ đưa mỗi khoảng $[k 2^{-n}, (k + 1) 2^{-n}]$ một cách tuyến tính, với độ dốc $\pm 2$, lên một khoảng $[k' 2^{-(n-1)}, (k' + 1) 2^{-(n-1)}]$, và $T^{n-1}$ ánh xạ khoảng đó lên $[0, 1]$ với độ dốc $\pm 2^{n-1}$, theo quy nạp. Trên mỗi khoảng trong $2^n$ khoảng, $T^n(x) - x$ đơn điệu ngặt và đổi dấu, nên nó triệt tiêu một lần. Một đầu mút chung $j 2^{-n}$ với $0 < j < 2^n$ không phải là điểm bất động, vì $T^n$ đưa nó tới $0$ hoặc $1$. Vậy có $2^n$ điểm bất động, và phép liên hợp $h$ chuyển chúng thành các điểm bất động của $f_4^n$.
2. $T^3$ có $8$ điểm bất động, gồm các điểm bất động $0$ và $\frac23$ của $T$ và hai chu trình $3$ điểm, $\frac27 \mapsto \frac47 \mapsto \frac67$ và $\frac29 \mapsto \frac49 \mapsto \frac89$. Với $h(x) = \sin^2(\pi x/2)$ chúng trở thành $\sin^2(\pi/7), \sin^2(2\pi/7), \sin^2(3\pi/7) = 0.1883, 0.6113, 0.9505$ và $\sin^2(\pi/9), \sin^2(2\pi/9), \sin^2(4\pi/9) = 0.1170, 0.4132, 0.9698$.
3. Điểm bất động $0$ có nhân tử $4$. Một chu trình của $f_4$ trong $(0, 1)$ đến từ một chu trình của $T$ trong $(0, 1)$ tránh $\frac12$, vì $\frac12 \mapsto 1 \mapsto 0$. Ở đó $h$ khả vi với $h' \ne 0$, và quy tắc dây chuyền áp dụng cho $f_4^n \circ h = h \circ T^n$ chứng tỏ rằng nhân tử là $(T^n)' = \pm 2^n$. Vậy mọi chu trình đều đẩy.
:::

::: solution exr:logi-feigenbaum-compute
1. `Superstable(15)` trả về $s_0, \ldots, s_{11}$ và lỗi của `Newton` tại $n = 12$. Khoảng cách $s_{12} - s_{11}$ vào khoảng $5 \cdot 10^{-8}$, và $G$ được tính dọc theo một quỹ đạo $4096$ bước. Gần nghiệm, sai số làm tròn của nó vượt quá mức mà một bước cỡ $10^{-15} \mu$ có thể phân giải, nên các bước không bao giờ xuống dưới dung sai. Các tỉ số là $\delta_9 = 4.669201157$ và $\delta_{10} = 4.669201190$, nên chúng cho $\delta$ tới khoảng bảy chữ số.
2. Các tỉ số là $-2.6547$, $-2.5318$, $-2.5087$, $-2.5041$, $-2.5032$, $-2.50296$, $-2.50292$, $-2.502910$, $-2.5029084$, $-2.5029079$. Tỉ số cuối cùng khớp với $-\alpha = -2.5029078750$ tới bảy chữ số.
3. Họ sin cho $s_1 = 0.7777338$, $s_2 = 0.8463822$, $s_3 = 0.8614504$, $s_4 = 0.8646942$, và các tỉ số $4.0457$, $4.5559$, $4.6452$, $4.6641$, $4.6681$, $4.66897$, $4.66915$, $4.66919$, $4.669199$. Chúng tiến tới cùng $\delta$, như @thm:logi-feigenbaum khẳng định, dù các tỉ số đầu tiên khác các tỉ số của họ logistic.
:::

::: solution exr:logi-lean
```lean
import Mathlib.Dynamics.PeriodicPts.Lemmas
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.NormNum

/-- The logistic map with `μ = 7/2`, on the rationals. -/
def logi (x : ℚ) : ℚ := 7 / 2 * x * (1 - x)

theorem logi_three : logi (3 / 7) = 6 / 7 := by
  norm_num [logi]

theorem logi_six : logi (6 / 7) = 3 / 7 := by
  norm_num [logi]

theorem logi_isPeriodicPt : Function.IsPeriodicPt logi 2 (3 / 7) := by
  show logi^[2] (3 / 7) = 3 / 7
  rw [Function.iterate_succ_apply', Function.iterate_one, logi_three, logi_six]

theorem logi_not_fixed : ¬ Function.IsFixedPt logi (3 / 7) := by
  intro h
  have h' : logi (3 / 7) = 3 / 7 := h
  rw [logi_three] at h'
  norm_num at h'

theorem logi_minimalPeriod : Function.minimalPeriod logi (3 / 7) = 2 :=
  Function.minimalPeriod_eq_prime logi_isPeriodicPt logi_not_fixed
```

Tệp đã được kiểm tra với Mathlib.
:::

::: solution exr:logi-two-cycle-global
1. Ánh xạ $f_\mu$ giảm trên $I$, với $f_\mu(\frac12) = \frac{\mu}{4}$ và $f_\mu(\frac{\mu}{4}) = \mu^2 (4 - \mu)/16$. Theo @exr:logi-superstable-two, giá trị này ít nhất là $\frac12$ đúng khi $(\mu - 2)(\mu^2 - 2\mu - 4) \le 0$, điều này đúng với $2 \le \mu \le 1 + \sqrt5$. Vậy $f_\mu(I) \subseteq I$, và $f_\mu^2$, hợp của hai ánh xạ giảm của $I$, tăng trên $I$.
2. $q_1 \ge \frac12$ có nghĩa là $1 \ge \sqrt{(\mu + 1)(\mu - 3)}$, tức là $\mu^2 - 2\mu - 4 \le 0$. Ngoài ra $q_2 = f_\mu(q_1) \le \frac{\mu}{4}$, và $q_1 < p_\mu < q_2$ theo @prop:logi-two-cycle. Các điểm bất động của $f_\mu^2$ là $0$, $p_\mu$, $q_1$ và $q_2$, và $0 \notin I$.
3. Bốn nghiệm của $f_\mu^2(x) - x$ phân biệt, nên mỗi nghiệm là nghiệm đơn, và dấu đổi tại mỗi nghiệm. Tại $p_\mu$ độ dốc của $f_\mu^2$ là $(2 - \mu)^2 > 1$, nên $f_\mu^2(x) - x$ chuyển từ âm sang dương tại đó. Vậy nó dương trên $[\frac12, q_1)$, âm trên $(q_1, p_\mu)$, dương trên $(p_\mu, q_2)$ và âm trên $(q_2, \frac{\mu}{4}]$. Vì $f_\mu^2$ tăng trên $I$ và giữ cố định $q_1$, $p_\mu$ và $q_2$, nó ánh xạ mỗi khoảng $[\frac12, q_1]$, $[q_1, p_\mu]$, $[p_\mu, q_2]$ và $[q_2, \frac{\mu}{4}]$ vào chính nó. Theo @lem:logi-monotone, áp dụng trên mỗi khoảng đó, và theo các dấu ở trên, quỹ đạo của các điểm của $[\frac12, p_\mu)$ dần tới $q_1$ và quỹ đạo của các điểm của $(p_\mu, \frac{\mu}{4}]$ dần tới $q_2$.
4. Với $x \in (0, 1)$, $f_\mu(x) \in (0, \frac{\mu}{4}]$. Nếu nó nằm dưới $\frac12$, quỹ đạo tăng chừng nào nó còn ở dưới $\frac12$, vì $f_\mu(t) > t$ trên $(0, p_\mu)$, và nó không thể hội tụ dưới $\frac12$, vì không có điểm bất động nào ở đó. Vậy một $f_\mu^k(x)$ nào đó nằm trong $I$. Theo phần 3, quỹ đạo của điểm đó dưới $f_\mu^2$ dần tới $q_1$ hoặc tới $q_2$, trừ khi nó là $p_\mu$, và khi đó $f_\mu^{2n+1}$ của nó dần tới điểm kia của chu trình.
:::

::: solution exr:logi-period-five
1. $1 \mapsto 3 \mapsto 4 \mapsto 2 \mapsto 5 \mapsto 1$.
2. $f(I_1) = [3, 5] = I_3 \cup I_4$, $f(I_2) = [4, 5] = I_4$, $f(I_3) = [2, 4] = I_2 \cup I_3$ và $f(I_4) = [1, 2] = I_1$. Vậy các cạnh là $I_1 \to I_3$, $I_1 \to I_4$, $I_2 \to I_4$, $I_3 \to I_2$, $I_3 \to I_3$ và $I_4 \to I_1$.
3. Chỉ $I_4$ phủ $I_1$, và chỉ $I_1$ và $I_2$ phủ $I_4$. Vậy một vòng $I_1 \to A \to B \to I_1$ cần $B = I_4$ và $A \in \{ I_1, I_2 \}$, nhưng $I_1$ không phủ cái nào trong hai cái đó. Một vòng qua $I_2$ là $I_2 \to I_4 \to I_1 \to I_2$, và $I_1$ không phủ $I_2$. Một vòng qua $I_4$ đi qua $I_1$. Vậy một vòng độ dài $3$ ở lại trong $I_3$. Trên $I_3$, $f(x) = 10 - 2x$, với điểm bất động $\frac{10}{3}$, và $|f(x) - \frac{10}{3}| = 2 |x - \frac{10}{3}|$. Vậy mọi điểm khác của $I_3$ đều rời khỏi nó.
4. Các số nguyên $1, \ldots, 5$ có chu kỳ $5$, nên một điểm chu kỳ nguyên tố $3$ và các ảnh của nó nằm bên trong các khoảng $I_i$. Mỗi $f(I_i)$ là hợp của các khoảng nguyên vẹn, nên nếu $x \in I_i$ và $f(x)$ nằm bên trong $I_j$, thì $I_i \to I_j$. Do đó quỹ đạo đi theo một vòng độ dài $3$, và theo phần 3 điều này buộc nó là điểm bất động $\frac{10}{3}$. Vậy không có điểm chu kỳ nguyên tố $3$, dù có một điểm chu kỳ nguyên tố $5$.
:::

::: solution exr:logi-convex
1. Cho $N = f''/f'$, sao cho $(\log |f'|)' = N$. Khi đó $u' = -\frac12 u N$ và $u'' = -\frac12 (u' N + u N') = u \bigl( \frac14 N^2 - \frac12 N' \bigr)$. Vậy $-2u''/u = N' - \frac12 N^2 = S f$ theo @eq:logi-schwarzian-n.
2. Một cực tiểu địa phương dương của $|f'|$ tại $x$ là một cực đại địa phương của $u$, điều này cần $u''(x) \le 0$. Nhưng $S f < 0$ cho $u'' > 0$.
3. Với $f_\mu$ trên $x < \frac12$, $u = (\mu (1 - 2x))^{-1/2}$ và $u'' = 3\mu^2 (\mu (1 - 2x))^{-5/2}$, nên $-2u''/u = -6/(1 - 2x)^2$. Trường hợp $x > \frac12$ cũng vậy. Với một ánh xạ Möbius, $u = |cx + d|/\sqrt{|ad - bc|}$, hàm này tuyến tính ở mỗi phía của $-d/c$, nên $S f = 0$.
:::

::: solution exr:logi-sharkovskii-full
1. Cho $x_1 < \cdots < x_n$ là chu trình và $j$ là chỉ số lớn nhất với $f(x_j) > x_j$, sao cho $I = [x_j, x_{j+1}]$ phủ chính nó. Lập luận của Sharkovskii tìm một khoảng thứ hai $K$ giữa các điểm của chu trình với $I \to K \to I$. Vòng này cho $y \in I$ với $f(y) \in K$ và $f^2(y) = y$. Nếu $y$ là điểm bất động, nó sẽ nằm trong $I \cap K$, tập này rỗng hoặc là một điểm của chu trình, và các điểm của chu trình có chu kỳ nguyên tố $n \ge 2$. Vậy $y$ có chu kỳ nguyên tố $2$.
2. Lấy $m$ là chu kỳ lẻ nhỏ nhất lớn hơn $1$. Ta chứng tỏ bằng quy nạp rằng các khoảng được phủ từ $I_1$ sau $k$ bước tăng thêm một ở mỗi bước, điều này cho vòng $I_1 \to \cdots \to I_{m-1}$. Ta cũng chứng tỏ rằng $I_{m-1}$ phủ mọi $I_j$ với $j$ lẻ. Xét một vòng độ dài $k$ không phải là sự lặp lại của một vòng ngắn hơn và không phải là $I_1 \to I_1 \to \cdots$. Như trong chứng minh của @thm:logi-period-three, điểm mà nó cho không nằm trên chu trình, và do đó nó có chu kỳ nguyên tố $k$.
3. Với $b = a$ và $m' > m$, dùng $g = f^{2^a}$. Dưới $g$ điểm đó có chu kỳ nguyên tố $m$, và trường hợp lẻ cho một điểm chu kỳ nguyên tố $m'$ dưới $g$. Theo @lem:logi-iterate-period chu kỳ nguyên tố của nó dưới $f$ là $2^c m'$ với $c \le a$. Nếu $c < a$, thì $f$ có chu kỳ nguyên tố $2^c m'$, và trường hợp $b > a$, áp dụng cho $2^c m'$ và $2^a m'$, cho chu kỳ nguyên tố $2^a m'$.
:::

::: solution exr:logi-li-yorke-chaos
1. Với một chu trình $3$ điểm $x < y < z$, hoặc $f(x) = y$, $f(y) = z$, $f(z) = x$, và $a = x$ thỏa mãn với $f^3(a) = a$, hoặc chu trình chạy theo chiều ngược lại và $a = z$ cho các bất đẳng thức ngược lại. Một điểm với $f^3(a) < a$ thỏa mãn giả thiết và không tuần hoàn với chu kỳ $3$, và nó hoàn toàn không cần tuần hoàn.
2. Các bổ đề của họ nói rằng nếu $f(I) \supseteq J$ với các khoảng compact, thì $J = f(Q)$ với một khoảng compact $Q \subseteq I$, và rằng một dãy khoảng $I_n$ với $f(I_n) \supseteq I_{n+1}$ có một điểm $x$ với $f^n(x) \in I_n$ với mọi $n$. Bổ đề thứ nhất là phần 2 của @prop:logi-covering, và bổ đề thứ hai là phiên bản của phần 3 cho các dãy vô hạn.
3. Với mỗi $r$ trong một khoảng tham số, họ chọn một dãy gồm hai khoảng $K = [b, c]$ và $L = [a, b]$, trong đó $L$ chỉ xuất hiện tại các thời điểm chính phương $n = k^2$, với tần suất do $r$ quy định. Bổ đề cho một điểm đi theo mỗi dãy. Hai tham số khác nhau cho các dãy không khớp nhau tại vô hạn thời điểm chính phương, và họ chứng tỏ rằng điều này giữ cho giới hạn trên dương. Giữa các số chính phương, cả hai điểm cùng chạy qua $K$ trong những đoạn ngày càng dài, và họ chứng tỏ rằng điều này đưa hai quỹ đạo lại gần nhau, cho giới hạn dưới bằng $0$.
4. Nếu $x \in S$ dần tới một chu trình, sẽ có một điểm $p$ của chu trình với $f^n(x) - f^n(p) \to 0$. Khi đó $\limsup |f^n(x) - f^n(p)| = 0$, điều mà định lý loại trừ.
:::
