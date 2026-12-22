---
title: Bài tập
source: content/N5-complex-analysis/07-argument-principle/exercises.md
source_hash: "61c7b5d6"
translator: agent
reviewed_by: ""
---

::: exercise exr:argp-rouche-polynomials {level=1}
Tìm số không điểm trong đĩa đơn vị và trong hình vành khăn $1 < |z| < 2$ của $z^4 - 5z + 1$ và của $z^6 + 4z^2 - 1$.
:::

::: exercise exr:argp-index-picture {level=1}
Cho $f(z) = (z - 1/2)(z + 2i/5)(z - 9/5)$, hàm của @fig:argp-count. Đọc từ hình vẽ xem phương trình $f(z) = w$ có bao nhiêu nghiệm trong đĩa đơn vị với $w = 2$, $w = -0.3$ và $w = 4$.
:::

::: exercise exr:argp-residues {level=1}
Tìm các cực điểm và các thặng dư của $f'/f$ với $f(z) = \frac{(z - 1)^2 (z + i)}{(z^2 + 1)^3}$, với $f(z) = \frac{\sin z}{z^3}$ và với $f(z) = \cos(\pi z)$.
:::

::: exercise exr:argp-quintic {level=2}
Chứng tỏ rằng $z^5 + 15z + 1$ có một không điểm trong $|z| < 1/2$ và bốn không điểm trong $3/2 < |z| < 2$.
:::

::: exercise exr:argp-exp-power {level=2}
Cho $n \ge 1$. Chứng tỏ rằng phương trình $e^{z} = 3 z^n$ có $n$ nghiệm trong đĩa đơn vị, và các nghiệm đó là đơn.
:::

::: exercise exr:argp-injective-entire {level=2}
Cho $f$ là một hàm nguyên đơn ánh.

1. Dùng @thm:argp-open-mapping để chứng tỏ rằng $f(1/z)$ không có điểm bất thường cốt yếu tại $0$. Gợi ý: so sánh ảnh của $\mathbb{D}$ và của $\{ |z| > 1 \}$, và dùng @thm:laur-casorati-weierstrass.
2. Suy ra rằng $f$ là một đa thức, và cùng với @prop:argp-univalent-derivative rằng $f(z) = az + b$ với $a \ne 0$.
:::

::: exercise exr:argp-open-z2 {level=2}
1. Chứng tỏ trực tiếp rằng $z \mapsto z^2$ ánh xạ đĩa $D(0, r)$ lên $D(0, r^2)$, và nửa đĩa $\{ |z| < 1, \operatorname{Re} z > 0 \}$ lên đĩa đơn vị bỏ đi nửa đường thẳng $(-1, 0]$.
2. Cho $a \ne 0$ và $0 < r \le |a|$. Chứng tỏ rằng ảnh của $D(a, r)$ chứa $D(a^2, r(2|a| - r))$.
3. Chứng tỏ rằng $x \mapsto x^2$ không phải là một ánh xạ mở từ $\mathbb{R}$ vào $\mathbb{R}$. Bước nào của chứng minh @thm:argp-open-mapping không có tương tự thực?
:::

::: exercise exr:argp-stable-cubic {level=2}
Dùng @thm:argp-routh-hurwitz để quyết định những đa thức nào là ổn định: $z^3 + 4z^2 + 5z + 2$, $z^3 + z^2 + 4z + 30$ và $z^4 + 2z^3 + 3z^2 + 2z + 1$. Với đa thức thứ hai, tìm $L$ và $R$ của @prop:argp-imaginary-axis từ độ biến thiên của acgumen của $p(iy)$.
:::

::: exercise exr:argp-one-root {level=2}
Cho $\lambda > 1$. Chứng tỏ rằng $z e^{\lambda - z} = 1$ có đúng một nghiệm trong đĩa đơn vị, và nghiệm đó là số thực dương.
:::

::: exercise exr:argp-principle-direct {level=3}
Chứng minh @eq:argp-inside cho một đường tròn $\gamma = C(c, r)$ mà không dùng định lý thặng dư. Viết $f = g \prod_j (z - a_j) / \prod_k (z - b_k)$ với $g$ chỉnh hình và không có không điểm trên một đĩa $D(c, r')$, $r' > r$, và dùng @eq:argp-log-rules và @thm:cint-cauchy-disc.
:::

::: exercise exr:argp-rouche-symmetric {level=3}
Cho $f$, $g$, $U$ và $\Gamma$ như trong @thm:argp-rouche, nhưng chỉ giả sử rằng
$$ |f(z) - g(z)| < |f(z)| + |g(z)| \qquad \text{với mọi } z \in \Gamma^* . $$
Chứng tỏ rằng kết luận của @thm:argp-rouche vẫn đúng. Gợi ý: chứng tỏ rằng $g/f$ không nhận giá trị nào trong $(-\infty, 0]$ trên $\Gamma^*$, và dùng nhánh chính của lôgarit.
:::

::: exercise exr:argp-open-minimum {level=3}
Chứng minh @thm:argp-open-mapping mà không dùng nguyên lý acgumen. Cho $f$ chỉnh hình và khác hằng gần $\bar D(a, r)$, với $f(z) \ne f(a)$ trên $C(a, r)$, và đặt $\delta = \frac12 \min_{C(a, r)} |f - f(a)|$. Với $|w - f(a)| < \delta$, áp dụng @cor:cif-minimum-modulus cho $f - w$ trên $D(a, r)$ để chứng tỏ rằng $f - w$ có một không điểm trong $D(a, r)$.
:::

::: exercise exr:argp-hurwitz-integral {level=3}
Chứng minh phần 1 của @thm:argp-hurwitz mà không dùng định lý Rouché. Chứng tỏ rằng $f_n'/f_n \to f'/f$ đều trên $C(a, r)$, bằng @thm:cif-weierstrass, và suy ra rằng các số nguyên $\frac{1}{2\pi i} \oint_{C(a, r)} f_n'/f_n \, dz$ hội tụ tới số không điểm của $f$.
:::

::: exercise exr:argp-szego {level=4 source=szego1924}
Cho $s_n(w) = \sum_{k = 0}^{n} w^k/k!$.

1. Cho $|z| > 1$. Chứng tỏ rằng $\frac{n!}{(nz)^n} s_n(nz) \to \frac{1}{1 - 1/z}$ khi $n \to \infty$, đều địa phương trong $|z| > 1$. Gợi ý: viết tổng bắt đầu từ số hạng cuối và dùng định lý hội tụ bị trội.
2. Cho $|z| < 1$. Chứng tỏ rằng $\frac{n!}{(nz)^n} \big( e^{nz} - s_n(nz) \big) \to \frac{z}{1 - z}$, đều địa phương trong $|z| < 1$.
3. Dùng công thức Stirling để chứng tỏ rằng $\big| (nz)^n / (n! \, e^{nz}) \big|^{1/n} \to |z e^{1 - z}|$.
4. Cho $K$ là một tập compact không giao đường tròn $|z| = 1$ và đường cong $|z e^{1 - z}| = 1$, $|z| \le 1$. Suy ra rằng $s_n(nz)$ không có không điểm trong $K$ với $n$ lớn.
:::

::: exercise exr:argp-delves-lyness {level=4 source=delveslyness1967}
Cho $f$ chỉnh hình trên $D(0, R)$ với các không điểm $a_1, \dots, a_m$ trong $D(0, r)$, không có không điểm trên $C(0, r)$, và không có không điểm nào khác trong $D(0, \rho)$, trong đó $r < \rho \le R$.

1. Cho $\omega = e^{2\pi i/N}$ và $|a| < r$. Chứng tỏ rằng $\frac{1}{N} \sum_{k = 0}^{N - 1} \frac{(r\omega^k)^{p + 1}}{r\omega^k - a} = \frac{a^p}{1 - (a/r)^N}$ với $0 \le p < N$.
2. Viết $z^{p} f'/f = \sum_j z^p/(z - a_j) + z^p h(z)$ với $h$ chỉnh hình trên $D(0, \rho)$. Dùng phần 1 và @prop:cif-trapezoid-error để chứng tỏ rằng sai số của @eq:argp-trapezoid không vượt quá một hằng số nhân với $\max_j (|a_j|/r)^{N} + (r/\rho')^{N}$ với mọi $\rho' < \rho$.
3. Giải thích tại sao Delves và Lyness chia nhỏ đĩa khi $s_0$ lớn hơn vài đơn vị, và tại sao họ giữ đường tròn cách xa mọi không điểm.
:::

::: exercise exr:argp-count-compute {level=2 compute=true}
Cho $f(z) = e^{z} - 5z^2$. Các không điểm có môđun dưới $20$ của nó là $-0.3714$, $0.6053$, $4.7079$, $6.2633 \pm 8.1095 i$ và $7.2119 \pm 14.8012 i$.

1. Dùng hàm Go của @alg:argp-count để đếm các không điểm của $f$ trong các hình vuông $|\operatorname{Re} z|, |\operatorname{Im} z| < h$ với $h = 1$, $5$, $8$ và $9$, với $n = 1$ và $n = 4$ bước ban đầu trên mỗi cạnh.
2. Bỏ việc chia đôi khỏi hàm và lặp lại với $n = 1$, $2$, $4$ và $8$.
3. Giải thích các kết quả bằng nhận xét về quy tắc chia đôi trong @sec:argp-counting.
:::

::: exercise exr:argp-lean {level=2 lean=true}
Chứng minh trong Lean với Mathlib rằng một hàm nguyên khác hằng $f \colon \mathbb{C} \to \mathbb{C}$ có tập giá trị mở. Dùng `AnalyticOnNhd.is_constant_or_isOpen` trên `Set.univ`.
:::

::: lean exr:argp-lean
:::
