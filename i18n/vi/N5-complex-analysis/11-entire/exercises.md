---
title: Bài tập
source: content/N5-complex-analysis/11-entire/exercises.md
source_hash: "279262fe"
translator: agent
reviewed_by: ""
---

::: exercise exr:ent-products-converge {level=1}
Xác định tích nào hội tụ, và tìm giá trị khi có thể.

1. $\prod_{n \ge 2} \frac{n^3 - 1}{n^3 + 1}$. Gợi ý: phân tích $n^3 \pm 1$ và tìm các thừa số triệt tiêu nhau theo kiểu dây chuyền.
2. $\prod_{n \ge 1} \big( 1 + \frac{i}{n} \big)$. Gợi ý: xét môđun và acgumen của các tích riêng.
3. $\prod_{n \ge 2} \big( 1 + \frac{(-1)^n}{\sqrt{n}} \big)$, mặc dù $\sum (-1)^n/\sqrt{n}$ hội tụ. Gợi ý: ghép cặp các thừa số với $n = 2k$ và $n = 2k + 1$.
:::

::: exercise exr:ent-zeros-order {level=1}
Tìm các không điểm cùng cấp của chúng, cấp của hàm, và số mũ hội tụ của các không điểm.

1. $e^{z} - 1$.
2. $\sin(z^2)$.
3. $\cosh \sqrt{z} = \sum_{n \ge 0} \frac{z^n}{(2n)!}$.
4. $\prod_{n \ge 1} (1 - z/2^n)$. Chứng tỏ rằng $\log M(r) \le C (\log r)^2$ với $r$ lớn.
:::

::: exercise exr:ent-jensen-polynomial {level=1}
Cho $p(z) = z^2 - 3z + 2$. Tính cả hai vế của @eq:ent-jensen với $r = \frac{3}{2}$ và với $r = 3$. Dùng sự kiện rằng trung bình của $\log |z - a|$ trên $|z| = r$ là $\log \max(r, |a|)$, và chứng minh sự kiện này từ @eq:ent-jensen với một không điểm.
:::

::: exercise exr:ent-dyadic {level=2}
Chứng tỏ rằng với $|z| < 1$
$$ \prod_{n = 0}^{\infty} \big( 1 + z^{2^n} \big) = \frac{1}{1 - z} . $$
Gợi ý: nhân tích riêng với $1 - z$. Công thức này diễn tả sự kiện nào về các chữ số nhị phân của các số nguyên?
:::

::: exercise exr:ent-cos-product {level=2}
1. Dùng $\sin 2\pi z = 2 \sin \pi z \cos \pi z$ và @eq:ent-sine-product để chứng tỏ rằng
$$ \cos \pi z = \prod_{k=1}^{\infty} \Big( 1 - \frac{4z^2}{(2k - 1)^2} \Big) . $$
2. Suy ra $\sum_{k \ge 1} \frac{1}{(2k - 1)^2} = \frac{\pi^2}{8}$ từ hệ số của $z^2$.
3. Lấy đạo hàm lôgarit để tìm khai triển phân thức đơn giản của $\pi \tan \pi z$.
:::

::: exercise exr:ent-order-sum-product {level=2}
Cho $f$ và $g$ là các hàm nguyên có cấp $\rho_f$ và $\rho_g$.

1. Chứng tỏ rằng $fg$ và $f + g$ có cấp không quá $\max(\rho_f, \rho_g)$.
2. Chứng tỏ rằng $f + g$ có cấp $\max(\rho_f, \rho_g)$ khi $\rho_f \ne \rho_g$.
3. Chứng tỏ rằng cấp của $f'$ bằng cấp của $f$. Gợi ý: dùng các ước lượng Cauchy trên một đường tròn bán kính $r + 1$, và $f(z) = f(0) + \int_0^z f'$.
4. Cho ví dụ $f$ và $g$ cấp $1$ với $f + g$ cấp $0$.
:::

::: exercise exr:ent-blaschke-two {level=2}
1. Tìm tích Blaschke $B$ bậc $2$ với các không điểm $\frac{1}{2}$ và $-\frac{1}{2}$ và $B(0) > 0$.
2. Chứng tỏ rằng $B(z) = \varphi(z^2)$ với một tự đẳng cấu $\varphi$ của đĩa, và tìm $\varphi$.
3. Tìm các điểm của $\mathbb{D}$ tại đó $B$ nhận một giá trị chỉ một lần, đếm không theo cấp. Kiểm tra @cor:ent-finite-blaschke tại đó.
:::

::: exercise exr:ent-sinh-product {level=2}
1. Đặt $z = i$ trong @eq:ent-sine-product để tìm $\prod_{n \ge 1} (1 + \frac{1}{n^2})$.
2. Đặt $z = ix$ với $x$ thực, lấy lôgarit, và lấy đạo hàm để tìm $\sum_{n \ge 1} \frac{1}{n^2 + x^2}$.
3. Tìm giới hạn của tổng này khi $x \to 0$, và so sánh nó với $\sum 1/n^2$.
:::

::: exercise exr:ent-gamma-preview {level=2}
Cho $G(z) = z \prod_{n \ge 1} (1 + \frac{z}{n}) e^{-z/n}$.

1. Chứng tỏ rằng $G$ là hàm nguyên giống $1$, với các không điểm đơn tại $0, -1, -2, \dots$.
2. Chứng tỏ rằng $G(z) G(-z) = -\frac{z \sin \pi z}{\pi}$.
3. Chứng tỏ rằng $\frac{G(z - 1)}{(z - 1) G(z)}$ thác triển thành một hàm nguyên không có không điểm. Chương 12 chứng tỏ rằng nó là hằng số $e^{\gamma}$, trong đó $\gamma$ là hằng số Euler.
:::

::: exercise exr:ent-compute-sine {level=2 compute=true}
Dùng @alg:ent-sine-product, bằng Go hoặc một ngôn ngữ khác.

1. Tính $P_N(z)$ và sai số $|P_N(z) - \sin \pi z|$ với $z = 0.5$, $2.5$ và $0.5 + i$ và $N = 10$, $100$, $1000$ và $10^4$.
2. Kiểm tra rằng $N$ nhân với sai số tương đối gần $|z|^2$.
3. Tích của các thừa số với $n > N$ gần $e^{-z^2/N}$. Dùng điều này để hiệu chỉnh $P_N$, và tìm các sai số mới.
:::

::: exercise exr:ent-lean-euler {level=2 lean=true}
Mathlib phát biểu tích của hàm sin là `Complex.tendsto_euler_sin_prod`: với mỗi số phức $z$, các tích riêng $\pi z \prod_{j < n} (1 - z^2/(j + 1)^2)$ dần tới $\sin \pi z$. Phát biểu điều này trong Lean với một $z$ tổng quát. Sau đó suy ra rằng tại $z = \frac{1}{2}$ các tích riêng dần tới $1$.
:::

::: lean exr:ent-lean-euler
:::

::: exercise exr:ent-weierstrass-proof {level=3}
Bài tập này xét việc chọn các $p_n$ trong @thm:ent-weierstrass.

1. Cho $\sum_n |a_n|^{-(p + 1)} < \infty$ với một số nguyên $p \ge 0$. Chứng tỏ rằng lựa chọn hằng $p_n = p$ thỏa @eq:ent-weierstrass-condition.
2. Cho $a_n = \log(n + 1)$. Chứng tỏ rằng không có hằng số $p$ nào thỏa @eq:ent-weierstrass-condition, và $p_n = n - 1$ thì thỏa.
3. Dựng một hàm nguyên có một không điểm cấp $n$ tại mỗi điểm $\sqrt{n}$, với $n \ge 1$, và không có không điểm nào khác. Bạn có thể dùng hằng số $p$ nào?
:::

::: exercise exr:ent-mittag-leffler-proof {level=3}
Cho $\Lambda = \{ m + ni : m, n \in \mathbb{Z} \}$.

1. Chứng tỏ rằng $\sum_{\omega \in \Lambda, \, \omega \ne 0} |\omega|^{-s} < \infty$ đúng khi $s > 2$. Gợi ý: có $8k$ điểm của $\Lambda$ với $\max(|m|, |n|) = k$.
2. Chứng tỏ rằng
$$ \wp(z) = \frac{1}{z^2} + \sum_{\omega \ne 0} \Big( \frac{1}{(z - \omega)^2} - \frac{1}{\omega^2} \Big) $$
hội tụ đều địa phương trên $\mathbb{C} \setminus \Lambda$, và là hàm phân hình với một cực điểm kép tại mỗi điểm của $\Lambda$. Chuỗi này dùng các đa thức $q_n$ nào của @thm:ent-mittag-leffler?
3. Chứng tỏ rằng chuỗi không có các số hạng $-\frac{1}{\omega^2}$ không hội tụ tuyệt đối.
:::

::: exercise exr:ent-jensen-proof {level=3}
1. Chứng tỏ rằng $\int_0^{2\pi} \log |1 - e^{it}| \, dt = 0$. Gợi ý: áp dụng @eq:ent-jensen cho $1 - z$ trên đường tròn $|z| = r < 1$, và cho $r \to 1$ với một cận của $\log|1 - re^{it}|$ gần $t = 0$.
2. Suy ra rằng @eq:ent-jensen đúng khi $f$ có không điểm trên đường tròn $|z| = r$, trong đó tích phân hội tụ như một tích phân suy rộng.
3. Cho một chứng minh thứ hai của @thm:ent-jensen với các đa thức, từ phần 1 và phân tích $f(z) = c \prod (z - a_k)$.
:::

::: exercise exr:ent-noninteger-proof {level=3}
1. Cho $P$ là một đa thức khác không và $g$ là một đa thức bậc $d$. Chứng tỏ rằng $P e^{g}$ có cấp $d$.
2. Chứng minh @cor:ent-noninteger-order từ @thm:ent-hadamard. Áp dụng khẳng định thứ nhất cho $f - w$.
3. Tìm mọi nghiệm của $\cos \sqrt{z} = 2$, và kiểm tra rằng có vô hạn nghiệm.
:::

::: exercise exr:ent-hadamard-borel {level=4 source=titchmarsh1939}
Bài tập này phác thảo chứng minh @thm:ent-hadamard trong sách của Titchmarsh.

1. Chứng minh bổ đề Borel và Carathéodory. Cho $g$ chỉnh hình trên một lân cận của $\bar D(0, R)$ và $A(R) = \max_{|z| = R} \operatorname{Re} g(z)$. Khi đó với $r < R$
$$ \max_{|z| = r} |g(z)| \le \frac{2r}{R - r} A(R) + \frac{R + r}{R - r} |g(0)| . $$
Gợi ý: áp dụng @prop:harm-schwarz-formula, hoặc bổ đề Schwarz cho $(g - g(0)) / (2A - g)$ khi $g(0) = 0$.
2. Cho $P$ là tích chính tắc của các không điểm của một hàm nguyên cấp $\rho$. Chứng tỏ rằng $\log |P(z)| \ge -|z|^{\rho + \varepsilon}$ với $|z| = r$ trên một dãy bán kính $r \to \infty$.
3. Áp dụng phần 1 cho $g = \log(f/P)$ để chứng tỏ rằng $|g(z)| \le C r^{\rho + \varepsilon}$ trên các đường tròn này, và kết luận bằng các ước lượng Cauchy.
:::

::: exercise exr:ent-quotient-region {level=4 source=weierstrass1876}
Cho $U$ là một miền bị chặn và $f$ phân hình trên $U$. Bài tập này chứng tỏ rằng $f = g/h$ với $g$ và $h$ chỉnh hình trên $U$. Kết quả đúng với mọi miền, và trường hợp tổng quát quy về trường hợp này.

1. Cho $b_1, b_2, \dots$ là các cực điểm của $f$, mỗi cực điểm lặp lại theo cấp của nó. Với mỗi $n$ lấy một điểm $c_n \in \mathbb{C} \setminus U$ gần $b_n$ nhất. Chứng tỏ rằng $|b_n - c_n| \to 0$ khi có vô hạn cực điểm.
2. Chứng tỏ rằng tích $\prod_n E_n \big( \frac{b_n - c_n}{z - c_n} \big)$ hội tụ đều địa phương trên $U$, và các không điểm của nó là các cực điểm của $f$, cùng cấp của chúng.
3. Kết luận như trong @thm:ent-quotient.
:::
