---
title: "Hàm cực đại"
source: content/N6-measure/10-differentiation/03-ldiff-maximal.md
source_hash: "fd23af56"
translator: agent
reviewed_by: ""
---

Chứng minh định lý vi phân phải kiểm soát mọi trung bình cùng một lúc, với mọi bán kính nhỏ. Vì thế ta lấy trung bình lớn nhất trong chúng.

::: definition def:ldiff-maximal (Hàm cực đại Hardy-Littlewood)
Cho $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$. **Hàm cực đại Hardy-Littlewood** của $f$ là
$$ Mf(x) = \sup_{r > 0} A_r |f|(x) = \sup_{r > 0} \frac{1}{m(B(x, r))} \int_{B(x, r)} |f| \, dm , $$ {#eq:ldiff-maximal}
với giá trị trong $[0, \infty]$.
:::

Theo @prop:ldiff-continuous-averages mỗi $A_r |f|$ liên tục, nên $\{ Mf > \alpha \} = \bigcup_{r > 0} \{ A_r |f| > \alpha \}$ mở với mỗi $\alpha$. Vậy $Mf$ nửa liên tục dưới, và nói riêng là đo được Borel. Từ định nghĩa, $M(f + g) \le Mf + Mg$ và $M(tf) = |t| \, Mf$, và $Mf \le L$ khi $|f| \le L$ hầu khắp nơi. @fig:ldiff-maximal vẽ $Mf$ cho một hàm Gauss.

::: figure fig:ldiff-maximal {fig=n6-ldiff-maximal width=0.95}
Hàm $f(x) = e^{-x^2}$ (màu mực) và hàm cực đại $Mf$ của nó (màu nhấn), được tính với các bán kính trên một lưới mịn. $Mf(0) = 1$, và $Mf \ge f$. Với $|x|$ lớn, hình cầu tốt nhất chứa gần hết khối lượng $\int f = \sqrt{\pi}$, và $Mf(x)$ xử sự như $\frac{\sqrt{\pi}}{2 |x|}$ (nét đứt), nhưng tỉ số dần tới $1$ một cách chậm chạp. Tại $x = 6$, $Mf(x) \approx 0.118$ và $\frac{\sqrt{\pi}}{12} \approx 0.148$.
:::

::: proposition prop:ldiff-maximal-not-integrable (Hàm cực đại không khả tích)
Cho $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ khác không trên một tập có độ đo dương. Khi đó có $\kappa > 0$ và $R > 0$ với $Mf(x) \ge \kappa \, |x|^{-n}$ khi $|x| \ge R$, và $Mf$ không khả tích trên $\mathbb{R}^n$.
:::

::: proof
Theo định lý hội tụ đơn điệu $\int_{B(0, k)} |f| \to \int |f| > 0$, nên $\beta = \int_{B(0, R)} |f| > 0$ với một $R$ nào đó. Nếu $|x| \ge R$, thì $B(0, R) \subseteq B(x, 2|x|)$, nên $Mf(x) \ge \beta / m(B(x, 2|x|)) = \kappa \, |x|^{-n}$ với $\kappa = \beta / (2^n m(B(0, 1)))$. Trên lớp vỏ $D_k = \{ 2^k R \le |x| < 2^{k+1} R \}$, có độ đo $(2^n - 1) \, 2^{kn} R^n \, m(B(0, 1))$, ta có $|x|^{-n} > 2^{-(k+1)n} R^{-n}$. Vậy $\int_{D_k} Mf \ge \kappa (1 - 2^{-n}) \, m(B(0, 1))$, cùng một số dương với mọi $k \ge 0$, và các lớp vỏ rời nhau.
:::

Vậy $Mf$ không thuộc $L^1$, ngay cả khi $f \in L^1$. Tuy vậy nó gần thuộc $L^1$. Bất đẳng thức Markov cho $m\{ |f| > \alpha \} \le \frac{1}{\alpha} \lVert f \rVert_1$ (@prop:lint-markov), và $Mf$ thỏa mãn cùng cận đó, sai khác một hằng số.

::: theorem thm:ldiff-maximal-inequality (Bất đẳng thức cực đại Hardy-Littlewood)
Với $f \in L^1(\mathbb{R}^n)$ và $\alpha > 0$,
$$ m\{ Mf > \alpha \} \le \frac{3^n}{\alpha} \lVert f \rVert_1 . $$ {#eq:ldiff-weak-type}
:::

::: proof
Cho $E = \{ Mf > \alpha \}$, một tập mở, và cho $K \subseteq E$ là tập compact. Với mỗi $x \in K$ có một bán kính $r_x$ với $A_{r_x} |f|(x) > \alpha$, tức là
$$ m(B(x, r_x)) < \frac{1}{\alpha} \int_{B(x, r_x)} |f| \, dm . $$
Các hình cầu mở $B(x, r_x)$ phủ $K$, nên hữu hạn hình cầu trong chúng phủ $K$. Phần 1 của @thm:ldiff-vitali-lemma cho các hình cầu rời nhau $B_1, \dots, B_j$ trong số đó với
$$ m(K) \le 3^n \sum_{l=1}^{j} m(B_l) \le \frac{3^n}{\alpha} \sum_{l=1}^{j} \int_{B_l} |f| \, dm \le \frac{3^n}{\alpha} \lVert f \rVert_1 . $$
Tính chính quy (@thm:omeas-regularity) đúng trên $\mathbb{R}^n$ theo @sec:omeas-rn. Theo đó, với mỗi $\varepsilon > 0$ có một tập đóng $F \subseteq E$ với $m(E \setminus F) < \varepsilon$. Các tập compact $F \cap \{ |x| \le k \}$ có độ đo tăng tới $m(F)$, nên $m(E) \le \frac{3^n}{\alpha} \lVert f \rVert_1 + \varepsilon$ với mọi $\varepsilon$.
:::

Một cận $m\{ |Tf| > \alpha \} \le \frac{C}{\alpha} \lVert f \rVert_1$ với mọi $f$ và mọi $\alpha > 0$ là một **bất đẳng thức kiểu yếu** cho ánh xạ $T$. Ánh xạ đồng nhất thỏa mãn nó với $C = 1$, theo bất đẳng thức Markov. @fig:ldiff-weak-type kiểm tra @eq:ldiff-weak-type cho một hàm.

::: figure fig:ldiff-weak-type {fig=n6-ldiff-weak-type width=0.95}
Hàm $f$ với hai cái bướu $\max(0, 1 - 4|x|)$ và $\max(0, 1 - 2|x - 2|)$, với $\lVert f \rVert_1 = 0.75$ (màu mực), và $Mf$ (màu nhấn). Với $\alpha = 0.3$ tập $\{ Mf > \alpha \}$ là hai đoạn đậm trên trục, có tổng độ dài khoảng $1.45$. Cận của @eq:ldiff-weak-type là $3 \cdot 0.75 / 0.3 = 7.5$.
:::

Với $p > 1$ các cận yếu với mọi $\alpha$ cộng lại thành một cận trong $L^p$.

::: proposition prop:ldiff-maximal-lp (Bất đẳng thức cực đại trong $L^p$)
Cho $1 < p \le \infty$ và $f \in L^p(\mathbb{R}^n)$. Khi đó $\lVert Mf \rVert_p \le C_p \lVert f \rVert_p$, với $C_\infty = 1$ và $C_p = 2 \big( \frac{3^n p}{p - 1} \big)^{1/p}$ khi $p < \infty$.
:::

::: proof
Trường hợp $p = \infty$ là $Mf \le \lVert f \rVert_\infty$. Cho $p < \infty$ và $\alpha > 0$. Tách $f = f_1 + f_2$ với $f_1 = f \mathbf{1}_{\{ |f| > \alpha/2 \}}$. Khi đó $|f_2| \le \alpha/2$, nên $Mf \le Mf_1 + \frac{\alpha}{2}$, và $\{ Mf > \alpha \} \subseteq \{ Mf_1 > \alpha/2 \}$. Ngoài ra $f_1 \in L^1$, vì $|f_1| \le |f|^p (2/\alpha)^{p-1}$. Theo @thm:ldiff-maximal-inequality,
$$ m\{ Mf > \alpha \} \le \frac{2 \cdot 3^n}{\alpha} \int_{\{ |f| > \alpha/2 \}} |f| \, dm . $$
Như trong chứng minh của @prop:fub-layer-cake, định lý Tonelli cho $\int (Mf)^p = p \int_0^\infty \alpha^{p-1} m\{ Mf > \alpha \} \, d\alpha$. Với cận trên và định lý Tonelli một lần nữa,
$$ \int (Mf)^p \, dm \le 2 \cdot 3^n p \int |f(x)| \int_0^{2|f(x)|} \alpha^{p-2} \, d\alpha \, dx = \frac{2^p \, 3^n p}{p - 1} \int |f|^p \, dm . $$
Tích phân bên trong hữu hạn vì $p > 1$.
:::

Với $p = 1$ chứng minh chỉ hỏng ở bước cuối, nơi $\int_0 \alpha^{-1} \, d\alpha = \infty$, và @prop:ldiff-maximal-not-integrable chứng tỏ rằng không có cận nào trong $L^1$ đúng.

Cùng các ý tưởng đó dùng được cho dãy số. Với $a_1, \dots, a_N$, đặt $a_j = 0$ với các số nguyên $j$ khác, và cho $Ma(i)$ là trung bình lớn nhất của $|a_j|$ trên các cửa sổ $i - k \le j \le i + k$ với $k \ge 0$. Phép chọn tham lam của @alg:ldiff-vitali dùng được cho các cửa sổ số nguyên, và cho $\#\{ i : 1 \le i \le N, \ Ma(i) > \alpha \} \le \frac{3}{\alpha} \sum_j |a_j|$.

::: algorithm alg:ldiff-maximal (Hàm cực đại rời rạc)
1. cho các số $a_1, \dots, a_N$
2. đặt $S_0 = 0$ và $S_j = S_{j-1} + |a_j|$ với $j = 1, \dots, N$
3. với mỗi $i$, cho $Ma(i)$ là giá trị lớn nhất của $(S_{\min(i+k, N)} - S_{\max(i-k, 1) - 1}) / (2k + 1)$ với $k = 0, \dots, N$
4. trả về $Ma$
:::

```go file=examples/N6/maximal/maximal.go region=maximal
for i := range n {
    for k := 0; k <= n; k++ {
        lo, hi := max(i-k, 0), min(i+k+1, n)
        avg := (s[hi] - s[lo]) / float64(2*k+1)
        m[i] = max(m[i], avg)
    }
}
```

Các tổng tiền tố cho mỗi tổng trên cửa sổ trong một bước, nên thuật toán cần $O(N^2)$ bước, so với $O(N^3)$ nếu cộng lại từng cửa sổ. Các cửa sổ với $k > N$ chỉ thêm các số không, nên chúng làm giảm trung bình.

::: check chk:ldiff-maximal
1. Cho $f = \mathbf{1}_{[0, 1]}$ trên $\mathbb{R}$. Chứng tỏ rằng $Mf(3) \ge \frac16$ với hình cầu $B(3, 3)$.
2. Vì sao $Mf(x) \ge |f(x)|$ tại mỗi điểm mà $f$ liên tục?
3. Tìm $Ma$ cho dãy $a = (0, 3, 0)$.
:::
