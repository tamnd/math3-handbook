---
title: "Ba số và các ước nguyên tố của chúng"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/08-dsun-abc.md
source_hash: "666a8713"
translator: agent
reviewed_by: ""
---

Gọi $\operatorname{rad}(n)$ là tích các số nguyên tố khác nhau chia hết $n$. Với $3 + 125 = 128$, ta có $\operatorname{rad}(abc) = 2 \cdot 3 \cdot 5 = 30$, nhỏ hơn $c$ nhiều. Với $2 + 3^{10} \cdot 109 = 23^5 = 6436343$, nó là $2 \cdot 3 \cdot 23 \cdot 109 = 15042$, và $c = \operatorname{rad}(abc)^{1.6299\ldots}$. Những bộ ba như vậy rất hiếm. Trong $151896$ phương trình $a + b = c$ với $1 \leq a \leq b$ nguyên tố cùng nhau và $c < 1000$, chỉ có $31$ phương trình thỏa mãn $\operatorname{rad}(abc) < c$ (@fig:dsun-abc).

::: figure fig:dsun-abc {fig=t8-dsun-abc width=0.85}
Các bộ ba $a + b = c$ gồm các số nguyên dương nguyên tố cùng nhau với $c < 1000$, tại điểm $(\log\operatorname{rad}(abc), \log c)$; phía dưới đường thẳng chỉ vẽ một phần các điểm. Thương $\log c/\log\operatorname{rad}(abc)$ lớn nhất là $1.4266$, tại $3 + 125 = 128$.
:::

## Giả thuyết

Masser và Oesterlé hỏi vào năm 1985 liệu tích các ước nguyên tố này có kiểm soát $c$ hay không. **Giả thuyết abc** nói: với mọi $\varepsilon > 0$ có một số $K_\varepsilon$ sao cho mọi số nguyên dương nguyên tố cùng nhau với $a + b = c$ thỏa mãn
$$ c < K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon} . $$ {#eq:dsun-abc}
Ngoài một chứng minh còn bị tranh cãi, giả thuyết này còn mở trong các tài liệu đã qua phản biện mà ta biết (2026-12-25). Phần ghi chú cho biết những gì đã được tuyên bố. Giả thuyết sai với $\varepsilon = 0$: $a = 1$, $c = 9^{2^k}$ và $b = c - 1$ có $2^{k+3} \mid b$, nên $\operatorname{rad}(abc) \leq 3b/2^{k+2} < 3c/2^{k+2}$.

## Định lý cho đa thức

Với các đa thức, điều tương tự là một định lý, với bậc thay cho $\log$. Với $f \neq 0$ trong $k[t]$, gọi $\operatorname{rad}(f)$ là tích các nhân tử monic bất khả quy khác nhau của $f$. Trên một bao đóng đại số, bậc của nó là số các nghiệm khác nhau của $f$.

::: theorem thm:dsun-mason-stothers (Mason và Stothers) {lean="none: Mathlib has it for a + b + c = 0 as the theorem Polynomial.abc; the tie is not made yet"}
Cho $k$ là một trường có đặc số $0$, và cho $a, b, c \in k[t]$ khác không, nguyên tố cùng nhau, không phải tất cả là hằng số, với $a + b = c$. Khi đó
$$ \max(\deg a, \deg b, \deg c) \leq \deg\operatorname{rad}(abc) - 1 . $$
:::

::: proof
Đặt $W = ab' - a'b$. Vì $c = a + b$, ta cũng có $W = ac' - a'c = cb' - c'b$. Giả sử $W = 0$. Khi đó $a$ chia hết $a'b$, và $a$ và $b$ nguyên tố cùng nhau, nên $a$ chia hết $a'$, một đa thức có bậc nhỏ hơn. Vậy $a' = 0$, và tương tự $b' = 0$. Trong đặc số $0$, khi đó cả ba là hằng số, trái với giả thiết. Vậy $W \neq 0$.

Nếu $\pi^e$ với $e \geq 1$ là lũy thừa đúng của một đa thức bất khả quy $\pi$ trong $a$ thì $\pi^{e-1}$ chia hết $a$ và $a'$, nên nó chia hết $W$. Điều này cũng đúng với $b$ và $c$. Vì $a$, $b$, $c$ đôi một nguyên tố cùng nhau, $abc/\operatorname{rad}(abc)$ chia hết $W$. Bậc của nó không quá $\deg W \leq \deg a + \deg b - 1$, nên $\deg c \leq \deg\operatorname{rad}(abc) - 1$. Hai biểu thức kia của $W$ cho cùng cận này với $\deg b$ và $\deg a$.
:::

Đây là **định lý Mason-Stothers** [@stothers1981; @mason1984]. Định lý này chặt: $t^2 + (1 - t^2) = 1$ có $\operatorname{rad}(abc) = t(t^2 - 1)$ sai khác một hằng số, có bậc $3 = 2 + 1$. Trong đặc số $p$, nó sai với $t^{p^e} + (1 - t)^{p^e} = 1$, vì các đạo hàm triệt tiêu.

::: corollary cor:dsun-fermat-polynomials (Phương trình Fermat cho đa thức) {lean="none: Mathlib has it as the theorem Polynomial.flt; the tie is not made yet"}
Cho $k$ là một trường có đặc số $0$ và $n \geq 3$. Không có các đa thức $a, b, c \in k[t]$ khác không, nguyên tố cùng nhau, không phải tất cả là hằng số, với $a^n + b^n = c^n$.
:::

::: proof
Gọi $D$ là bậc lớn nhất trong ba bậc. Vì $\operatorname{rad}(a^nb^nc^n) = \operatorname{rad}(abc)$ có bậc không quá $3D$, @thm:dsun-mason-stothers cho $nD \leq 3D - 1$, và điều này sai với $n \geq 3$.
:::

## Giả thuyết cho điều gì

*Định lý Roth.* Lấy $\sqrt[3]2$, và cho $p/q > 0$ ở dạng tối giản với $m = p^3 - 2q^3$. Các số $p^3$, $2q^3$ và $\lvert m\rvert$ thỏa mãn một phương trình $a + b = c$, sau khi chia cho $2$ nếu $p$ chẵn. Số lớn nhất trong chúng ít nhất là $q^3$, nên @eq:dsun-abc cho $q^3 < K_\varepsilon(2pq\lvert m\rvert)^{1+\varepsilon}$. Nếu $\lvert\sqrt[3]2 - p/q\rvert < 1$ thì $p < 3q$, và do đó $\lvert m\rvert \geq c_\varepsilon q^{3/(1+\varepsilon)-2}$. Vì $\lvert m\rvert \leq c\,q^3\lvert\sqrt[3]2 - p/q\rvert$ với một $c$ cố định, đây là số mũ $2$ của Roth, sai khác $\varepsilon$. Một công thức cho $K_\varepsilon$ sẽ làm cho hằng số tính được. Với một số đại số tổng quát, giả thuyết trên các trường số cho cùng kết quả [@bombierigubler2006, Chapter 12].

*Phương trình Catalan.* Cho $x^p - y^q = 1$ với $x, y, p, q \geq 2$. Với $p = q = 2$ không có nghiệm. Trong các trường hợp khác, $\frac1p + \frac1q \leq \frac56$, và $y < x^{p/q}$. Vậy @eq:dsun-abc với $\varepsilon = \frac1{10}$ và $K = K_{1/10}$ cho $x^p < K(xy)^{11/10} < Kx^{11p/12}$, và $x^p < K^{12}$. Vậy có hữu hạn nghiệm. Định lý Tijdeman (@thm:dbak-tijdeman) cho điều này mà không cần giả thuyết, và Mihăilescu chứng tỏ rằng $3^2 - 2^3 = 1$ là nghiệm duy nhất [@mihailescu2004]. @exr:dsun-abc-fermat xét phương trình Fermat.

::: check chk:dsun-abc
1. Tính $\operatorname{rad}(abc)$ với $1 + 8 = 9$. Nó có nhỏ hơn $9$ không?
2. Kiểm tra @thm:dsun-mason-stothers với $t^3 + (1 - t^3) = 1$.
3. Chứng minh của @thm:dsun-mason-stothers dùng đặc số $0$ ở đâu?
:::
