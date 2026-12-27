---
title: "Hàm hữu tỉ"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/08-chba-rational.md
source_hash: "3abdcb0e"
translator: agent
reviewed_by: ""
---

## Kiểu của một hàm hữu tỉ

Thương của hai đa thức tốn một khối lượng tính toán gần bằng một đa thức có cùng số hệ số. Đối với các hàm trơn, thương này thường chỉ tốt hơn một ít. Ở gần một điểm góc hay một cực điểm, nó tốt hơn nhiều.

::: definition def:chba-type (Kiểu) {lean="none: Mathlib có trường các hàm hữu tỉ dưới tên RatFunc, nhưng không có kiểu theo nghĩa này; định nghĩa này sẽ có cùng với tệp Lean của tập này"}
Cho $m, n \ge 0$. Ta nói rằng một hàm hữu tỉ $r$ có **kiểu của hàm hữu tỉ** là $(m, n)$, hay có kiểu $(m, n)$, nếu $r = \frac pq$ với các đa thức thực $p$ bậc nhiều nhất là $m$ và $q \ne 0$ bậc nhiều nhất là $n$. Tử số được viết trước.
:::

Một hàm có kiểu $(m, n)$ cũng có mọi kiểu $(m', n')$ với $m' \ge m$ và $n' \ge n$. Cho $r = \frac pq \ne 0$ ở dạng tối giản, tức là $p$ và $q$ không có nhân tử chung nào có bậc dương. *Số khuyết* của $r$ trong kiểu $(m, n)$ là $\min(m - \deg p, \; n - \deg q)$. Số khuyết của $r = 0$ là $n$.

Với $f \in C[a, b]$, ta xét các hàm có kiểu $(m, n)$ không có cực điểm trong $[a, b]$. Các hàm này không lập thành một không gian tuyến tính, vì tổng của hai hàm như vậy nói chung có kiểu $(m + n, 2n)$. Vậy không định lý nào của @sec:chba-haar hay @sec:chba-alternation áp dụng được. Các kết quả chính vẫn đúng ở một dạng khác, và ta phát biểu chúng mà không chứng minh [@trefethen2019, Chương 24]. Trong các hàm có kiểu $(m, n)$ như trên, có đúng một xấp xỉ tốt nhất $r$ của $f$. Một hàm $r$ có kiểu này với số khuyết $\delta$ là hàm tốt nhất khi và chỉ khi $f - r$ nhận các giá trị $\pm \lVert f - r \rVert$ với dấu xen kẽ tại $m + n + 2 - \delta$ điểm. Với $n = 0$, đây là định lý cho các đa thức. @exr:chba-rational-alternation chứng minh rằng sự luân phiên là đủ.

::: example ex:chba-defect (Một số khuyết)
Hàm $f = |x|$ có đa thức tốt nhất bậc 2 là $x^2 + \frac18$, với sai số $\frac18$ và năm điểm luân phiên $-1$, $-\frac12$, $0$, $\frac12$, $1$. Trong kiểu $(3, 0)$, số khuyết là $\min(3 - 2, 0 - 0) = 0$, và ta cần $3 + 0 + 2 = 5$ điểm. Vậy chính đa thức ấy cũng là tốt nhất đối với kiểu $(3, 0)$. Trong kiểu $(3, 1)$, số khuyết là 1, và ta lại cần 5 điểm. Vậy không có hàm hữu tỉ nào có kiểu $(3, 1)$ gần $|x|$ hơn $x^2 + \frac18$.
:::

## Định lý Newman

Đối với các đa thức, sai số $E_n(|x|)$ giảm như $\frac1n$ và không nhanh hơn, xem Mục 13.9. Năm 1964, Newman chỉ ra rằng các hàm hữu tỉ tốt hơn nhiều [@newman1964]. Ý tưởng là chọn một hàm bằng $|x|$ tại 0 và tại các điểm $\pm \xi^k$ dồn về 0 như một cấp số nhân.

::: theorem thm:chba-newman (Newman) {lean="none: Mathlib không có định lý nào về xấp xỉ hữu tỉ; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $n \ge 5$, $\xi = e^{-1/\sqrt n}$, và
$$ p(x) = \prod_{k=1}^{n-1} (x + \xi^k) , \qquad r(x) = x \, \frac{p(x) - p(-x)}{p(x) + p(-x)} . $$ {#eq:chba-newman}
Khi đó $r$ là một hàm hữu tỉ có kiểu $(n, n)$, không có cực điểm trên $\mathbb{R}$, và
$$ \big| \, |x| - r(x) \, \big| \le 3 \, e^{-\sqrt n} \qquad (-1 \le x \le 1) . $$
:::

Đây là **định lý Newman về xấp xỉ hữu tỉ**.

*Kế hoạch chứng minh.* Với $x > 0$, sai số vào khoảng $2x$ nhân với thương $\frac{p(-x)}{p(x)}$. Thương này là tích của các số $\frac{\xi^k - x}{\xi^k + x}$. Trên thang lôgarit, các điểm $\xi^k$ cách đều nhau, nên với mỗi $x$ không quá nhỏ có nhiều thừa số nhỏ hơn 1 rõ rệt. Với những $x$ nhỏ nhất, sai số không vượt quá $x$.

::: proof
*Hàm $r$.* Tổng $p(x) + p(-x)$ là hai lần phần chẵn của $p$, và hiệu $p(x) - p(-x)$ là hai lần phần lẻ. Bậc của $p$ là $n - 1$. Vậy $r$ có kiểu $(n - 1, n - 1)$ khi $n$ lẻ và có kiểu $(n, n - 2)$ khi $n$ chẵn. Với $x > 0$ thực ta có $|\xi^k - x| < \xi^k + x$ với mọi $k$, nên $|p(-x)| < p(x)$, và mẫu số dương. Mẫu số cũng dương tại 0, và là hàm chẵn. Vậy $r$ không có cực điểm nào trên $\mathbb{R}$. Hàm $r$ là chẵn, nên chỉ cần xét $0 \le x \le 1$. Đặt $R(x) = \frac{p(-x)}{p(x)}$. Khi đó
$$ x - r(x) = \frac{2x \, p(-x)}{p(x) + p(-x)} = \frac{2x \, R(x)}{1 + R(x)} . $$ {#eq:chba-newman-error}

*Các $x$ nhỏ.* Cho $0 \le x \le \xi^n = e^{-\sqrt n}$. Mọi thừa số $\xi^k - x$ đều dương, nên $0 < R(x) \le 1$ và $0 \le x - r(x) \le x \le e^{-\sqrt n}$.

*Một tích cho mọi $x$ còn lại.* Đặt $g(i) = \frac{1 - \xi^i}{1 + \xi^i}$ với $i \ge 1$. Các số này ở giữa 0 và 1 và tăng theo $i$. Cho $\xi^{j+1} \le x \le \xi^j$ với $0 \le j \le n - 1$. Với $k \le j$ ta có $x \le \xi^k$, và
$$ \frac{\xi^k - x}{\xi^k + x} \le \frac{\xi^k - \xi^{j+1}}{\xi^k + \xi^{j+1}} = g(j + 1 - k) . $$
Với $k \ge j + 1$ ta có $x \ge \xi^k$, và
$$ \frac{x - \xi^k}{x + \xi^k} \le \frac{\xi^j - \xi^k}{\xi^j + \xi^k} = g(k - j) . $$
Ta nhân vế với vế mọi bất đẳng thức này, $1 \le k \le n - 1$. Vì $g$ tăng,
$$ |R(x)| \le \prod_{i=1}^{j} g(i) \cdot \prod_{i=1}^{n-1-j} g(i) \le \prod_{i=1}^{j} g(i) \cdot \prod_{i=j+1}^{n-1} g(i) = \prod_{i=1}^{n-1} g(i) . $$

*Độ lớn của tích.* Với $0 \le t < 1$ ta có $\ln \frac{1 - t}{1 + t} = -2 \big( t + \frac{t^3}{3} + \cdots \big) \le -2t$. Vậy
$$ \prod_{i=1}^{n-1} g(i) \le \exp \Big( -2 \sum_{i=1}^{n-1} \xi^i \Big) , \qquad \sum_{i=1}^{n-1} \xi^i = \frac{1 - \xi^{n-1}}{\xi^{-1} - 1} . $$
Với $s = \sqrt n$, ta khẳng định rằng hai lần tổng này ít nhất bằng $s$, tức là
$$ 2 \big( 1 - e^{-s + 1/s} \big) \ge s \, \big( e^{1/s} - 1 \big) \qquad (s \ge \sqrt5) . $$
Vế trái tăng theo $s$. Vế phải là $\frac{e^u - 1}{u}$ với $u = \frac1s$, biểu thức này tăng theo $u$ nên giảm theo $s$. Với $s = \sqrt5$, vế trái là $1.6656\ldots$ và vế phải là $1.2610\ldots$ Vậy khẳng định đúng.

*Kết thúc.* Với $\xi^n \le x \le 1$, bây giờ ta có $|R(x)| \le \rho$ với $\rho = e^{-\sqrt n} \le e^{-\sqrt5} < 0.107$. Theo @eq:chba-newman-error
$$ |x - r(x)| \le \frac{2 \rho}{1 - \rho} \le \frac{2}{0.893} \, \rho < 3 \, e^{-\sqrt n} . $$
:::

Các ước lượng trong chứng minh còn khá rộng, và các sai số thật nhỏ hơn cận.

| $n$ | sai số lớn nhất của $r$ | $3 e^{-\sqrt n}$ | $8 e^{-\pi \sqrt n}$ |
| --- | --- | --- | --- |
| 5 | $0.0742591$ | $0.320634$ | $0.00711626$ |
| 9 | $0.0105868$ | $0.149361$ | $6.45596 \cdot 10^{-4}$ |
| 16 | $0.00147906$ | $0.0549469$ | $2.78987 \cdot 10^{-5}$ |
| 25 | $4.18090 \cdot 10^{-4}$ | $0.0202138$ | $1.20561 \cdot 10^{-6}$ |

Để so sánh, $E_{20}(|x|) = 0.0139866$. Hàm Newman với $n = 9$ đã tốt hơn mỗi đa thức bậc 20.

@fig:chba-newman cho thấy sai số với hai giá trị của $n$.

::: figure fig:chba-newman {fig=n23-chba-newman width=1}
Giá trị tuyệt đối của sai số $|x| - r(x)$ của hàm Newman trên $[10^{-4}, 1]$. Cả hai trục ghi lôgarit cơ số 10. Sai số bằng 0 tại các điểm $\xi^k$ (các chấm trên trục), các điểm này cách đều nhau trên thang này. (a) Với $n = 9$, sai số lớn nhất là $0.0106$, tại $x = 1$. (b) Với $n = 16$, sai số lớn nhất là $0.00148$, ở vòm thứ nhất, tại $x = 0.0034$.
:::

Chương trình cần một vòng lặp. Biến `quotient` là $R(|x|)$.

```go file=examples/N23/bestapprox/newman.go region=newman
xi, node := math.Exp(-1/math.Sqrt(float64(n))), 1.0
quotient := 1.0 // p(-|x|)/p(|x|)
x = math.Abs(x)
for k := 1; k < n; k++ {
    node *= xi
    quotient *= (node - x) / (node + x)
}
return x * (1 - quotient) / (1 + quotient)
```

Các cực điểm của $r$ ở đâu? Nếu $\operatorname{Re} x > 0$, thì $|x + \xi^k| > |x - \xi^k|$ với mỗi $k$, nên $|p(x)| > |p(-x)|$, và trong nửa mặt phẳng bên trái thì ngược lại. Vậy mọi không điểm của $p(x) + p(-x)$ đều ở trên trục ảo. Chúng dồn về 0 như các điểm $\xi^k$. Một đa thức không có cực điểm nào để làm việc này.

## Tốc độ chính xác

Gọi $E_{n,n}(|x|)$ là sai số tốt nhất đối với kiểu $(n, n)$. Định lý Newman nói rằng $E_{n,n}(|x|) \le 3 e^{-\sqrt n}$ với $n \ge 5$. Hệ số trong số mũ có thể cải thiện thành $\pi$ và không hơn được nữa. Varga, Ruttan và Carpenter tính các số này với $n \le 80$ chẵn và nêu giả thuyết về một giới hạn, và Stahl chứng minh giả thuyết đó [@stahl1993a; @filip2018, Mục 7]:
$$ \lim_{n \to \infty} \frac{E_{n,n}(|x|)}{8 \, e^{-\pi \sqrt n}} = 1 . $$ {#eq:chba-stahl}
Ta phát biểu điều này mà không chứng minh. Về sau Stahl cũng tìm ra các hằng số cho $x^\alpha$ trên $[0, 1]$ [@stahl2003]. @fig:chba-rates so sánh ba độ lớn.

::: figure fig:chba-rates {fig=n23-chba-rates width=0.9}
Các sai số đối với $|x|$ trên $[-1, 1]$ theo $n$, trên thang lôgarit. Các chấm: các đa thức tốt nhất bậc $n$, với $n$ chẵn từ 2 đến 50. Các ô vuông: hàm Newman với $n = 5, 9, 16, 25, 36, 49$. Đường liền: hàm $8 e^{-\pi \sqrt n}$, cho cỡ của sai số tốt nhất đối với kiểu $(n, n)$. Ở đầu bên phải, các độ cao là $0.0056$ khi $n = 50$, còn là $3.9 \cdot 10^{-5}$ và $2.3 \cdot 10^{-9}$ khi $n = 49$.
:::

::: pitfall pit:chba-type-count (Hãy so sánh cùng một số hệ số)
Một hàm có kiểu $(n, n)$ có $2n + 1$ hệ số tự do, còn một đa thức bậc $n$ có $n + 1$ hệ số tự do. Vậy để công bằng, phải so sánh kiểu $(n, n)$ với bậc $2n$. Đối với $|x|$, điều này không làm thay đổi nhiều: $E_{2n}$ vẫn giảm như $\frac1n$. Đối với $e^x$ thì có. Đường thẳng tốt nhất có sai số $0.278802$, hàm tốt nhất có kiểu $(1, 1)$ có sai số $0.0210$, và đa thức tốt nhất bậc 2 có sai số $0.0450$. Vậy với ba hệ số, sai số nhỏ đi khoảng 2 lần.
:::

::: check chk:chba-rational
1. Các hàm $\frac{x^2 - 1}{x^3 - x}$ và $\frac{x}{x^2 + 1}$ có kiểu $(m, n)$ nào với $m$ và $n$ nhỏ nhất? Số khuyết của hàm thứ hai trong kiểu $(3, 3)$ là bao nhiêu?
2. Vì sao $r(x)$ trong @thm:chba-newman bằng $|x|$ tại các điểm $\pm \xi^k$?
3. Với những $n$ nào thì @thm:chba-newman bảo đảm sai số không vượt quá $10^{-6}$?
:::
