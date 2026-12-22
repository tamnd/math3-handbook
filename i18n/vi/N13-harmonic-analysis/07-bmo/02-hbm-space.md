---
title: "Không gian BMO"
source: content/N13-harmonic-analysis/07-bmo/02-hbm-space.md
source_hash: "b4c90014"
translator: agent
reviewed_by: ""
---

::: definition def:hbm-bmo (Dao động trung bình bị chặn) {lean="none: Mathlib has no functions of bounded mean oscillation"}
Với $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ đặt
$$ \lVert f \rVert_{\mathrm{BMO}} = \sup_Q \frac{1}{|Q|} \int_Q |f - f_Q| \, dx , $$ {#eq:hbm-bmo}
ở đó $Q$ chạy qua mọi hình lập phương. Trung bình trong công thức này là dao động trung bình của $f$ trên $Q$. Nếu số này hữu hạn, $f$ có **dao động trung bình bị chặn**. Không gian các hàm này là **BMO**, hay $\mathrm{BMO}(\mathbb{R}^n)$. Nếu $Q$ chỉ chạy qua các hình lập phương nhị phân, ta viết $\lVert f \rVert_{\mathrm{BMO}_d}$.
:::

Số này là một nửa chuẩn, và nó bằng $0$ đúng với các hàm không đổi hầu khắp nơi. Vậy nó là một chuẩn trên không gian các lớp $f + \mathbb{C}$. Ta vẫn nói về các hàm trong BMO, nhưng hai hàm khác nhau một hằng số là cùng một phần tử.

Nửa chuẩn này không thay đổi qua $f \mapsto f(\cdot - h)$ và $f \mapsto f(r \, \cdot)$, vì các ánh xạ này đưa hình lập phương thành hình lập phương. Với $f \in L^\infty$ bất đẳng thức Cauchy-Schwarz cho
$$ \frac{1}{|Q|} \int_Q |f - f_Q| \, dx \le \Big( \frac{1}{|Q|} \int_Q |f|^2 \, dx - |f_Q|^2 \Big)^{1/2} \le \lVert f \rVert_\infty . $$ {#eq:hbm-bounded}
Vậy $L^\infty \subseteq \mathrm{BMO}$, và $\lVert f \rVert_{\mathrm{BMO}} \le \lVert f - c \rVert_\infty$ với mỗi hằng số $c$.

## Các hằng số khác và các tập khác

::: proposition prop:hbm-equivalent (Các nửa chuẩn tương đương) {lean="none: the comparison with any constant is new; Mathlib has no BMO"}
Cho $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$.

1. Với mỗi hình lập phương $Q$ và mỗi hằng số $c$
$$ \frac{1}{|Q|} \int_Q |f - f_Q| \, dx \le \frac{2}{|Q|} \int_Q |f - c| \, dx . $$ {#eq:hbm-any-constant}
2. Cho $S = \sup_B \frac{1}{|B|} \int_B |f - f_B| \, dx$, ở đó $B$ chạy qua mọi hình cầu. Có $C$ chỉ phụ thuộc vào $n$ sao cho $\frac1C S \le \lVert f \rVert_{\mathrm{BMO}} \le C S$.
3. Nếu $Q \subseteq R$ là các hình lập phương, thì $|f_Q - f_R| \le \frac{|R|}{|Q|} \lVert f \rVert_{\mathrm{BMO}}$. Với $j \ge 1$
$$ |f_{2^j Q} - f_Q| \le 2^n j \, \lVert f \rVert_{\mathrm{BMO}} . $$ {#eq:hbm-drift}
:::

::: proof
*Phần 1.* Ta có $|f - f_Q| \le |f - c| + |c - f_Q|$, và $|c - f_Q|$ không quá trung bình của $|f - c|$. Cùng chứng minh đó đúng với các hình cầu.

*Phần 2.* Một hình cầu $B$ bán kính $r$ nằm trong một hình lập phương $Q$ cạnh $2r$. Trung bình của $|f - f_Q|$ trên $B$ không quá $\frac{|Q|}{|B|}$ lần trung bình của nó trên $Q$, và thương này chỉ phụ thuộc vào $n$. Bây giờ dùng phần 1 với $B$ và $c = f_Q$. Tương tự, một hình lập phương $Q$ nằm trong một hình cầu bán kính $\frac12 \sqrt n \, \ell(Q)$.

*Phần 3.* Số $|f_Q - f_R|$ không quá trung bình của $|f - f_R|$ trên $Q$. Trung bình này không quá $\frac{|R|}{|Q|}$ lần trung bình trên $R$. Để có khẳng định thứ hai, cộng $j$ bất đẳng thức với các cặp $2^{i-1} Q \subseteq 2^i Q$.
:::

Vậy mỗi lần gấp đôi hình lập phương dời trung bình đi một lượng bị chặn (@fig:hbm-chain). Với $\log |x|$ và $Q = [-r, r]$ mỗi lần trung bình dời đi đúng $\log 2$, nên thừa số $j$ trong @eq:hbm-drift là cần thiết.

::: figure fig:hbm-chain {fig=n13-hbm-chain width=0.95}
Trái: một hình vuông $Q$ cùng với $2Q$ và $4Q$. Phải: các trung bình của $\log |x|$ trên các hình vuông $2^j Q$, ở đó $Q$ có cạnh $1$ và tâm $0$. Chúng nằm trên một đường thẳng có hệ số góc $\log 2$.
:::

Các trọng số giảm dần biến thừa số $j$ thành một hằng số. Phần lớn các chứng minh của chương này dùng bổ đề sau.

::: lemma lem:hbm-tail (Các hình lập phương ở xa) {lean="none: new; Mathlib has no BMO"}
Cho $f \in \mathrm{BMO}(\mathbb{R}^n)$, cho $Q$ là một hình lập phương có tâm $z$, và cho $\delta > 0$. Có $C$ chỉ phụ thuộc vào $n$ và $\delta$ sao cho
$$ \int_{\mathbb{R}^n \setminus Q} \frac{|f(y) - f_Q|}{|y - z|^{n + \delta}} \, dy \le C \, \ell(Q)^{-\delta} \, \lVert f \rVert_{\mathrm{BMO}} . $$ {#eq:hbm-tail}
:::

::: proof
Với $j \ge 0$ và $y \in 2^{j+1} Q \setminus 2^j Q$ ta có $|y - z| \ge 2^{j-1} \ell(Q)$. Theo @eq:hbm-drift tích phân của $|f - f_Q|$ trên $2^{j+1} Q$ không quá $|2^{j+1} Q| \, (1 + 2^n (j + 1)) \, \lVert f \rVert_{\mathrm{BMO}}$. Vậy vế trái không quá
$$ \sum_{j=0}^\infty \big( 2^{j-1} \ell(Q) \big)^{-n-\delta} \, 2^{(j+1)n} \ell(Q)^n \, (1 + 2^n (j + 1)) \, \lVert f \rVert_{\mathrm{BMO}} = \ell(Q)^{-\delta} \, \lVert f \rVert_{\mathrm{BMO}} \sum_{j=0}^\infty 2^{2n + \delta - j \delta} (1 + 2^n (j + 1)) , $$
và chuỗi cuối hội tụ.
:::

Với hình lập phương $Q$ có tâm $0$ và cạnh $1$ điều này cho thấy rằng
$$ \int_{\mathbb{R}^n} \frac{|f(x)|}{(1 + |x|)^{n + \delta}} \, dx < \infty \qquad (f \in \mathrm{BMO}, \ \delta > 0) . $$ {#eq:hbm-growth}
Nói riêng, tích phân Poisson của $f$ hội tụ.

::: proposition prop:hbm-complete (Tính đầy đủ) {lean="none: new; Mathlib has no BMO"}
Với chuẩn $\lVert \cdot \rVert_{\mathrm{BMO}}$ không gian các lớp $f + \mathbb{C}$, $f \in \mathrm{BMO}(\mathbb{R}^n)$, là một không gian Banach.
:::

Chứng minh là @exr:hbm-complete.

## Ví dụ

::: example ex:hbm-log (Lôgarit trong mọi số chiều)
Hàm $\log |x|$ thuộc $\mathrm{BMO}(\mathbb{R}^n)$. Vì $\log |rx| = \log r + \log |x|$, chỉ cần xét các hình lập phương $Q$ với $\ell(Q) = 1$. Gọi $z$ là tâm của $Q$. Nếu $|z| \le 2 \sqrt n$, thì $Q$ nằm trong hình cầu $|x| \le 3 \sqrt n$. Theo @eq:hbm-any-constant với $c = 0$ dao động trung bình không quá $2 \int_{|x| \le 3 \sqrt n} \big| \log |x| \big| \, dx < \infty$. Nếu $|z| > 2 \sqrt n$, thì $\big| |x| - |z| \big| \le \frac12 \sqrt n < \frac14 |z|$ với $x \in Q$. Vậy $\log |x|$ khác $\log |z|$ không quá $\log \frac43$, và dao động trung bình không quá $2 \log \frac43$.
:::

Trên đường thẳng nửa chuẩn của $\log |x|$ lớn hơn giá trị $\frac2e$ của các khoảng $(0, r)$. Tính bằng số, dao động trung bình lớn nhất là $0.9306$, đạt được với các khoảng như $(-0.1374, 1)$.

Cho $\varphi \colon \mathbb{C} \to \mathbb{C}$ thỏa mãn $|\varphi(s) - \varphi(t)| \le L |s - t|$. Theo @eq:hbm-any-constant với $c = \varphi(f_Q)$
$$ \lVert \varphi \circ f \rVert_{\mathrm{BMO}} \le 2L \, \lVert f \rVert_{\mathrm{BMO}} . $$ {#eq:hbm-lipschitz}
Vậy $|f|$ thuộc BMO, và với $f$ thực, các hàm bị cắt $f_N = \max(-N, \min(f, N))$ thuộc BMO với cùng một cận cho mọi $N$. Một phép cắt theo biến $x$ thì khác.

::: pitfall
Tích của một hàm trong BMO với một hàm chỉ thị có thể không thuộc BMO. Cho $f(x) = \log x$ với $x > 0$ và $f(x) = 0$ với $x \le 0$, và cho $0 < r \le \frac1e$. Trên $[-r, r]$ trung bình của $f$ là $m = -\frac12 (1 + \log \frac1r)$. Các điểm có $f > m$ là các điểm của $[-r, 0]$, sai khác một tập có độ đo không, vì $\log x < -\log \frac1r \le m$ trên $(0, r)$. Vậy dao động trung bình là
$$ \frac{1}{2r} \int_{-r}^r |f - m| \, dx = \frac{2}{2r} \int_{-r}^0 (0 - m) \, dx = \frac{1 + \log \frac1r}{2} , $$ {#eq:hbm-cut}
và nó không có cận nào (@fig:hbm-cut).
:::

::: figure fig:hbm-cut {fig=n13-hbm-cut width=0.95}
Dao động trung bình trên $[-r, r]$ theo $\log \frac1r$, với $1_{\{x > 0\}} \log x$ và với $\log |x|$. Với $\log \frac1r \ge 1$ đại lượng thứ nhất tăng với hệ số góc $\frac12$. Đại lượng thứ hai là $\frac2e$ với mỗi $r$.
:::

::: check chk:hbm-space
1. Cho $f \in \mathrm{BMO}$ với $\lVert f \rVert_{\mathrm{BMO}} = 1$. Theo @eq:hbm-drift, các trung bình trên $Q$ và trên $8Q$ có thể cách nhau bao xa?
2. Vì sao @eq:hbm-any-constant cho thấy rằng trung bình kém hằng số tốt nhất nhiều nhất một thừa số $2$?
3. Hàm $1_{\{x > 0\}} \log x$ có thuộc không gian với nửa chuẩn $\lVert \cdot \rVert_{\mathrm{BMO}_d}$ không?
:::
