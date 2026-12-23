---
title: Định lý phân tích Weierstrass
source: content/N5-complex-analysis/11-entire/03-ent-weierstrass.md
source_hash: "14115956"
translator: agent
reviewed_by: ""
---

Cho $a_1, a_2, \dots$ là các số phức khác không với $|a_n| \to \infty$. Có hay không một hàm nguyên có đúng các không điểm này? Nếu $\sum 1/|a_n| < \infty$, tích $\prod (1 - z/a_n)$ hội tụ đều địa phương theo @thm:ent-product-holomorphic, và nó là một hàm như vậy. Với $a_n = n$ tích phân kỳ tại mỗi $z \ne 0$: các thừa số của nó dương với $z = -x < 0$, và $\sum x/n = \infty$. Tích của hàm sin tránh được điều này bằng cách ghép $n$ với $-n$. Weierstrass tìm ra một phương pháp dùng được cho mọi dãy.

## Nhân tử sơ cấp

Ý tưởng là nhân $1 - w$ với một hàm mũ triệt tiêu các số hạng đầu của lôgarit của nó. Vì $\operatorname{Log}(1 - w) = -w - \frac{w^2}{2} - \cdots$ với $|w| < 1$, thừa số $(1 - w) e^{w + w^2/2 + \cdots + w^p/p}$ bằng $e$ mũ một chuỗi lũy thừa bắt đầu từ $w^{p + 1}$.

::: definition def:ent-elementary-factor (Nhân tử sơ cấp)
Các **nhân tử sơ cấp** là các hàm nguyên
$$ E_0(w) = 1 - w , \qquad E_p(w) = (1 - w) \exp \Big( w + \frac{w^2}{2} + \cdots + \frac{w^p}{p} \Big) \quad (p \ge 1) . $$
:::

::: lean def:ent-elementary-factor
:::

Mỗi $E_p$ có một không điểm, tại $w = 1$, và nó là không điểm đơn. Gần $w = 0$, $E_p(w)$ gần $1$ tới cấp $p + 1$, với một cận đúng trên toàn bộ đĩa đóng.

::: proposition prop:ent-elementary-bound (Cận cho các nhân tử sơ cấp) {lean="none: needs the signs of the Taylor coefficients of an elementary factor; the proof is long"}
Với $p \ge 0$ và $|w| \le 1$,
$$ |1 - E_p(w)| \le |w|^{p + 1} . $$ {#eq:ent-elementary-bound}
:::

::: proof
Với $p = 0$ đẳng thức xảy ra. Cho $p \ge 1$ và $q(w) = w + \cdots + w^p/p$. Khi đó $q'(w) = 1 + w + \cdots + w^{p-1}$ và $(1 - w) q'(w) = 1 - w^p$, nên
$$ E_p'(w) = -e^{q(w)} + (1 - w) q'(w) e^{q(w)} = -w^p e^{q(w)} . $$
Chuỗi lũy thừa của $e^{q(w)}$ có các hệ số không âm, vì $q$ có các hệ số dương. Vậy $-E_p'(w) = \sum_{k \ge p} c_k w^k$ với mọi $c_k \ge 0$. Lấy tích phân từ $0$: $1 - E_p(w) = \sum_{k \ge p} \frac{c_k}{k + 1} w^{k + 1} = \sum_{j \ge p + 1} b_j w^j$ với mọi $b_j \ge 0$. Tại $w = 1$ điều này cho $\sum_j b_j = 1 - E_p(1) = 1$. Vậy với $|w| \le 1$,
$$ |1 - E_p(w)| \le \sum_{j \ge p + 1} b_j |w|^{j} \le |w|^{p + 1} \sum_{j} b_j = |w|^{p + 1} . $$
:::

@fig:ent-elementary so sánh ba nhân tử đầu tiên trên đoạn thực $[-1, 1]$. Gần $0$, mỗi số hạng mới của hàm mũ cho thêm một lũy thừa của $|w|$.

::: figure fig:ent-elementary {fig=n5-ent-elementary width=0.55}
Các giá trị $|1 - E_p(x)|$ với $p = 0$, $1$ và $2$ và $-1 \le x \le 1$, trên thang lôgarit (nét liền), cùng các cận $|x|^{p+1}$ của @eq:ent-elementary-bound (nét đứt). Tại $x = 1/2$ các giá trị là $0.5$, $0.176$ và $0.066$, dưới các cận $0.5$, $0.25$ và $0.125$. Tại $x = 1$ mọi giá trị và mọi cận đều bằng $1$.
:::

## Hàm nguyên với các không điểm cho trước

::: theorem thm:ent-weierstrass (Định lý phân tích Weierstrass) {lean="none: rests on prop:ent-elementary-bound"}
1. Cho $a_1, a_2, \dots$ là các số phức khác không với $|a_n| \to \infty$, trong đó một số có thể xuất hiện nhiều lần, và cho $m \ge 0$. Cho $p_1, p_2, \dots$ là các số nguyên $p_n \ge 0$ với
$$ \sum_{n} \Big( \frac{r}{|a_n|} \Big)^{p_n + 1} < \infty \qquad \text{với mọi } r > 0 . $$ {#eq:ent-weierstrass-condition}
Khi đó
$$ P(z) = z^m \prod_{n=1}^{\infty} E_{p_n} \Big( \frac{z}{a_n} \Big) $$ {#eq:ent-weierstrass-product}
hội tụ đều địa phương trên $\mathbb{C}$. Nó là một hàm nguyên có các không điểm là $0$, với cấp $m$, và các điểm $a_n$, mỗi điểm có cấp bằng số lần nó xuất hiện. Cách chọn $p_n = n - 1$ thỏa @eq:ent-weierstrass-condition với mọi dãy như vậy.
2. Cho $f \ne 0$ là hàm nguyên, có một không điểm cấp $m \ge 0$ tại $0$ và có các không điểm khác là $a_n$, lặp lại theo cấp của chúng. Khi đó $f = e^{g} P$ với một hàm nguyên $g$ và tích $P$ của phần 1.
:::

::: proof
1. Cố định $r > 0$. Với mọi $n$ trừ hữu hạn giá trị, ta có $|a_n| \ge r$, và khi đó $|z/a_n| \le 1$ trên $|z| \le r$. Với các $n$ này, @prop:ent-elementary-bound cho $|1 - E_{p_n}(z/a_n)| \le (r/|a_n|)^{p_n + 1}$ trên $|z| \le r$. Hữu hạn thừa số còn lại bị chặn trên đĩa. Vậy @eq:ent-weierstrass-condition cho $\sum_n \sup_{|z| \le r} |1 - E_{p_n}(z/a_n)| < \infty$, và @thm:ent-product-holomorphic áp dụng được trên $D(0, r)$ với mỗi $r$. Thừa số $E_{p_n}(z/a_n)$ có một không điểm đơn, tại $a_n$, nên phần 2 của @thm:ent-product-holomorphic cho các không điểm và cấp của chúng. Với $p_n = n - 1$, mọi $n$ trừ hữu hạn giá trị đều có $|a_n| \ge 2r$, và với chúng $(r/|a_n|)^{n} \le 2^{-n}$.

2. Hàm $f/P$ chỉnh hình trên $\mathbb{C}$ bỏ đi các không điểm của $P$. Tại mỗi không điểm, $f$ và $P$ có cùng cấp, nên theo @prop:cif-factor thương có một kỳ dị khử được với giá trị khác không. Vậy $f/P$ là một hàm nguyên không có không điểm. Theo @cor:cint-log-simply-connected nó có một lôgarit $g$ trên $\mathbb{C}$: $f/P = e^{g}$.
:::

Tên gọi **định lý tích Weierstrass** cũng được dùng cho @thm:ent-weierstrass. Thừa số $e^{g}$ trong phần 2 nói chung không duy nhất: tích phụ thuộc vào cách chọn các $p_n$, và thay đổi các $p_n$ sẽ làm thay đổi $g$. Định lý Hadamard trong @sec:ent-hadamard đưa ra một cách chọn chính tắc cho các hàm có tăng trưởng hữu hạn.

Hai trường hợp thường gặp. Nếu $\sum 1/|a_n| < \infty$, thì $p_n = 0$ dùng được, và $P(z) = z^m \prod (1 - z/a_n)$. Nếu $\sum 1/|a_n|^{2} < \infty$, thì $p_n = 1$ dùng được, và
$$ P(z) = z^m \prod_{n=1}^{\infty} \Big( 1 - \frac{z}{a_n} \Big) e^{z/a_n} . $$
Với $a_n = n$ và $a_n = -n$ điều này cho $z \prod_{n \ne 0} (1 - z/n) e^{z/n}$. Các thừa số ứng với $n$ và $-n$ nhân với nhau được $1 - z^2/n^2$, nên tích này bằng $\sin(\pi z)/\pi$.

Với các điểm $a_n = -n$ và không có không điểm nào khác, $p_n = 1$ cho
$$ G(z) = z \prod_{n=1}^{\infty} \Big( 1 + \frac{z}{n} \Big) e^{-z/n} , $$
một hàm nguyên có các không điểm đơn tại $0, -1, -2, \dots$. Chương 12 chứng tỏ rằng $1/\Gamma(z) = e^{\gamma z} G(z)$, trong đó $\gamma$ là hằng số Euler. Với dãy tăng chậm $a_n = \log(n + 1)$ không có hằng số $p$ nào dùng được, vì $\sum (\log n)^{-k} = \infty$ với mỗi $k$. Cách chọn $p_n = n - 1$ vẫn dùng được (@exr:ent-weierstrass-proof).

::: check chk:ent-weierstrass
1. Viết ra $E_1(w)$ và $E_2(w)$, và kiểm tra rằng $E_1(w) = 1 - \frac{w^2}{2} + \cdots$ gần $0$.
2. Giá trị $p$ nào làm cho $\prod E_p(z/a_n)$ hội tụ với $a_n = n^{2/3}$?
3. Cho $f$ là hàm nguyên không có không điểm. Phần 2 của @thm:ent-weierstrass nói gì về $f$?
:::
