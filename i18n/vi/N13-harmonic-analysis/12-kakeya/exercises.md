---
title: "Bài tập"
source: content/N13-harmonic-analysis/12-kakeya/exercises.md
source_hash: "8618ff8a"
translator: agent
reviewed_by: ""
---

::: exercise exr:hkk-triangle {level=1}
Hãy chứng minh rằng một tam giác đều có chiều cao $1$ có diện tích $\frac{1}{\sqrt3}$. Hãy chứng minh rằng một cây kim đơn vị có thể quay trong đó cho đến khi hai đầu của nó đã đổi chỗ cho nhau.
:::

::: exercise exr:hkk-three-steps {level=1}
Hãy dựng cây với $k = 3$ và $\alpha = \frac34$. Tính cận @eq:hkk-perron và tổng các diện tích của lõi cuối cùng và của mọi tai. Tam giác mỏng cuối cùng dời đi bao nhiêu phần độ dài của đáy? Diện tích chính xác là $0.407 \, |T|$. Vì sao nó nhỏ hơn tổng đó?
:::

::: exercise exr:hkk-crossing {level=1}
Hai dải có bề rộng $\delta$ trong mặt phẳng cắt nhau theo một góc $\theta \in (0, \frac\pi2]$. Hãy tính diện tích phần chung của chúng.
:::

::: exercise exr:hkk-product {level=1}
Cho $B$ là một tập Besicovitch trong $\mathbb{R}^2$ và $n \ge 3$. Hãy chứng minh rằng $B \times [0, 1]^{n-2}$ là một tập Besicovitch trong $\mathbb{R}^n$.
:::

::: exercise exr:hkk-deltoid {level=2}
1. Hãy tính diện tích của miền bên trong đường deltoid của @ex:hkk-deltoid bằng tích phân $\frac12 \int_0^{2\pi} \operatorname{Im}(\bar z z') \, d\theta$.
2. Hãy chứng minh rằng đường deltoid là một đường cong kín đơn, và mọi đoạn thẳng đơn vị của ví dụ nằm trong miền đóng bên trong nó. Gợi ý: xét mọi điểm $\frac14(u_1 + u_2 + u_3)$ với $|u_i| = 1$ và $u_1 u_2 u_3 = 1$.
:::

::: exercise exr:hkk-best-ratio {level=2 source=schoenberg1962}
1. Hãy chứng minh rằng $\alpha^{2k} + 2(1 - \alpha)$ nhỏ nhất với $\alpha_k = k^{-1/(2k-1)}$, và giá trị nhỏ nhất chia cho $\frac{\log k}{k}$ dần tới $1$.
2. Bây giờ cho bước $i$ có tỉ số riêng $\alpha_i$. Hãy chứng minh rằng lõi cuối cùng và mọi tai cùng nhau có diện tích $\big( P_k^2 + 2 \sum_{i=1}^k (P_{i-1} - P_i)^2 \big) |T|$ với $P_i = \alpha_1 \cdots \alpha_i$.
3. Hãy chứng minh rằng giá trị nhỏ nhất của thừa số này là $\frac{2}{k+2}$. Những tỉ số nào cho giá trị đó?
:::

::: exercise exr:hkk-pal {level=2}
1. Cây kim trượt bao xa dọc theo đường thẳng cắt trong một phép nối Pál có diện tích $0.01$ giữa hai đường thẳng cách nhau $1$?
2. Cho một cây kim đơn vị chuyển động liên tục trong một tập $K$ có độ đo $0$. Hãy chứng minh rằng hướng của nó không thay đổi.
:::

::: exercise exr:hkk-kakeya-l1 {level=2}
1. Hãy chứng minh rằng $\lVert K_\delta f \rVert_\infty \le \lVert f \rVert_\infty$ và $\lVert K_\delta f \rVert_{L^1(S^{n-1})} \le C \delta^{-(n-1)} \lVert f \rVert_1$.
2. Hãy chứng minh rằng lũy thừa của $\delta$ trong cận thứ hai không thể tốt hơn.
:::

::: exercise exr:hkk-lower {level=2}
Với $0 < \delta \le \frac14$ cho $f(x) = \min(\frac1\delta, \frac{1}{|x|})$ khi $|x| \le 1$ trong mặt phẳng, và $f = 0$ ở nơi khác. Hãy tính $\lVert f \rVert_2$ và tìm một cận dưới cho $K_\delta f$. Suy ra rằng số mũ $\frac12$ của lôgarit trong @thm:hkk-cordoba không thể nhỏ hơn.
:::

::: exercise exr:hkk-dimension {level=3}
Hãy chứng minh @lem:hkk-dimension.
:::

::: exercise exr:hkk-slices {level=3}
Hãy chứng minh @lem:hkk-slices. Thử $m$ với các hàm $\varepsilon^{1/p} f(x') e^{-(\varepsilon x_n)^2/p}$ và $\varepsilon^{1/p'} g(x') e^{-(\varepsilon x_n)^2/p'}$.
:::

::: exercise exr:hkk-tubes {level=3}
1. Trong mặt phẳng cho $T_1, \dots, T_N$ là các ống có bề rộng $\delta \le \frac12$ với các hướng cách nhau ít nhất $\delta$. Hãy chứng minh rằng $\big| \bigcup T_j \big| \ge \frac{c N \delta}{\log(1/\delta)}$.
2. Cắt một tam giác $T$ thành $2^k$ tam giác mỏng như trong @thm:hkk-perron. Hãy chứng minh rằng các bản tịnh tiến bất kỳ của chúng có hợp với diện tích ít nhất là $\frac ck |T|$.
:::

::: exercise exr:hkk-partial-sums {level=3}
Với $f \in L^p(\mathbb{T}^2)$ cho $S_N f$ là tổng riêng của chuỗi Fourier trên $|k| \le N$. Cho $1 \le p < \infty$ và $p \ne 2$. Hãy chứng minh rằng có một hàm $f \in L^p(\mathbb{T}^2)$ mà $S_N f$ không hội tụ trong $L^p$.
:::

::: exercise exr:hkk-box {level=3}
Hãy chứng minh @prop:hkk-restriction-kakeya.
:::

::: exercise exr:hkk-wolff {level=4 source=wolff1995}
Cho $T_1, \dots, T_N$ là các ống có bề rộng $\delta \le \frac12$ trong $\mathbb{R}^3$ với các hướng cách nhau ít nhất $\delta$, và cho $N \ge c_0 \delta^{-2}$. Cho $\theta_{jk} \in [0, \frac\pi2]$ là góc giữa các đường thẳng của $T_j$ và $T_k$. Giả sử với một $\theta_0 > 0$ nào đó, ít nhất một nửa của sự chồng nhau đến từ các góc lớn:
$$ \sum_{\theta_{jk} \ge \theta_0} |T_j \cap T_k| \ge \frac12 \sum_{j, k} |T_j \cap T_k| . $$
Hãy chứng minh rằng hợp có thể tích ít nhất là $c \, \delta^{1/2} \, (\log \frac1\delta)^{-1/2}$, trong đó $c$ phụ thuộc vào $c_0$ và $\theta_0$.
:::

::: exercise exr:hkk-finite-fields {level=4 source=dvir2009}
Cho $F$ là một trường có $q$ phần tử, và cho $K \subseteq F^n$ chứa một đường thẳng theo mọi phương: với mỗi $b \in F^n$, $b \ne 0$, có $a \in F^n$ sao cho $a + tb \in K$ với mọi $t \in F$. Hãy chứng minh rằng
$$ |K| \ge \binom{q + n - 1}{n} \ge \frac{q^n}{n!} . $$
:::

::: exercise exr:hkk-search {level=2 compute=true}
Cho $k = 6$. Hãy bắt đầu với sáu tỉ số đều bằng $\alpha_6$ và mỗi lần thay đổi một tỉ số, chừng nào diện tích chính xác của cây còn giảm. So sánh kết quả với $\frac{2}{k+2}$ và so sánh các tỉ số với các tỉ số của @exr:hkk-best-ratio. Sau đó tính diện tích với $k = 3$ và các tỉ số $\frac23$, $\frac78$, $\frac23$. Số $\frac{2}{k+2}$ có phải là diện tích nhỏ nhất không?
:::

::: exercise exr:hkk-lean {level=2 lean=true}
Cho $\alpha_k = 1 - \frac{\log k}{k}$. Hãy chứng minh trong Lean rằng $\alpha_k^{2k} + 2(1 - \alpha_k) \to 0$ khi $k \to \infty$.
:::

::: lean exr:hkk-lean
:::

## Cùng trao đổi

- Hãy cắt một tam giác bằng giấy thành tám tam giác mỏng và trượt chúng như trong @fig:hkk-step. Đo xem bạn có thể làm cho bóng của chồng giấy nhỏ đến mức nào.
- Hãy giải thích cho một người bạn vì sao hình tròn đường kính $1$ không phải là miền tốt nhất cho cây kim.
- Hãy thảo luận: một hình vuông là một nhân tử, còn một hình tròn thì không. Tính chất nào của biên quyết định điều này?
