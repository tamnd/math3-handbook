---
title: Lời giải
source: content/N6-measure/09-radon-nikodym/solutions.md
source_hash: "87d7ee30"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:radn-signed
1. Tập $P = \mathbb{R} \setminus \{1\}$ là tập dương, vì mỗi tập con nhận giá trị $1$ hoặc $0$. Tập $N = \{1\}$ là tập âm.
2. $\nu([2, 3]) = F(3) - F(2) = \frac32 - 1 = \frac12$. Nó không là tập dương: $f < 0$ trên $(2 + x_0, 3]$, nên tập con này có giá trị âm.
3. Với các tập rời nhau $A_1, \dots, A_n$, đặt $A_k = \emptyset$ với $k > n$. Tính cộng tính đếm được và $\nu(\emptyset) = 0$ cho $\nu(A_1 \cup \dots \cup A_n) = \sum_{k \le n} \nu(A_k)$.
:::

::: answer chk:radn-hahn
1. $P = \mathbb{R} \setminus \{1\}$ và $N = \{1\}$. Giá trị lớn nhất là $\nu(P) = 1 + \frac12 = \frac32$.
2. Tập dương $P = [0, x_0] \cup [2 - x_0, 2 + x_0]$, với $\nu(P) = 3 \sin \pi x_0 + \frac32 x_0 \approx 3.788$.
3. Trong tính liên tục từ trên, cho $\nu(B_n)$, và trong tính liên tục từ dưới, cho $\nu(P)$. Cả hai đều dựa trên tính cộng tính đếm được. Cận $s < \infty$ của @exr:radn-hahn-proof cũng dùng nó.
:::

::: answer chk:radn-jordan
1. Với $P = \mathbb{R} \setminus \{1\}$, $\nu^+ = \delta_0$, $\nu^- = 2\delta_1$ và $|\nu| = \delta_0 + 2\delta_1$.
2. Có. Nếu $|\nu|(X) = 0$, thì $\nu^+ = \nu^- = 0$. Với $c < 0$ các tập $P$ và $N$ đổi vai trò cho nhau, nên $|c\nu| = |c| \, |\nu|$. Vì $\nu_1 + \nu_2 = (\nu_1^+ + \nu_2^+) - (\nu_1^- + \nu_2^-)$, phần cuối của @thm:radn-jordan cho $|\nu_1 + \nu_2| \le |\nu_1| + |\nu_2|$.
3. Theo @prop:radn-density-parts, $|\nu|([0, 1]) = \int_0^1 |2x - 1| \, dx = \frac12$.
:::

::: answer chk:radn-absolute
1. Không: $\delta_0([1, 2]) = 0$ nhưng $m([1, 2]) = 1$. Cũng không: $m(\{0\}) = 0$ nhưng độ đo đếm cho $\{0\}$ giá trị $1$.
2. Nếu $m(A) = 0$, thì $\int_A f \, dm = 0$ theo @prop:lint-zero-ae, nên $\nu \ll m$. Vì $f \ge 0$, $\nu$ là một độ đo. Với $E = C$, $\nu(C) = 0$ vì $m(C) = 0$, và $\mu_c(\mathbb{R} \setminus C) = 0$. Nên $\nu \perp \mu_c$.
3. Tập Cantor $C$ mang $\mu_c$, và $m(C) = 0$. Phần bù của nó mang $m$, và $\mu_c(\mathbb{R} \setminus C) = 0$.
:::

::: answer chk:radn-theorem
1. $\frac{d\nu}{dm} = e^{-x}$. Vì $e^{-x} > 0$, $m \ll \nu$, và $\frac{dm}{d\nu} = e^x$ theo quy tắc dây chuyền với $1 = \frac{dm}{d\nu} \frac{d\nu}{dm}$.
2. Nếu $f = f'$ ngoài một tập không đối với $\rho$, thì tập đó cũng là tập không đối với $\nu$, vì $\nu \le \rho$. Nên $\int f \, d\nu = \int f' \, d\nu$.
3. Cho $g = \frac{d\nu}{d\mu} \ge 0$ và $A = \{g > 1\}$. Khi đó $\int_A g \, d\mu = \nu(A) \le \mu(A)$, nên $\int_A (g - 1) \, d\mu \le 0$ với $g - 1 > 0$ trên $A$. Theo @prop:lint-zero-ae, $\mu(A) = 0$.
:::

::: answer chk:radn-lebesgue-decomposition
1. Một tập không đối với $\mu$ không chứa $0$, nên $\delta_0 \ll \mu$. Ngoài ra $\mu(\{1\}) = 0$ và $\delta_1$ sống trên $\{1\}$, nên $\delta_1 \perp \mu$. Do đó $\nu_a = \delta_0$ và $\nu_s = \delta_1$.
2. $\nu_{ac}([0, \frac12]) = 0.4 \cdot \frac14 = 0.1$, $\nu_{sc}([0, \frac12]) = 0.35 \, c(\frac12) = 0.175$ và $\nu_d([0, \frac12]) = 0.15$.
3. Vì $\nu(A) \le \mu(A) + \nu(A) = \rho(A)$ với mọi $A$.
:::

::: answer chk:radn-conditional
1. Nó bằng $2 \int_0^{1/2} x^2 \, dx = \frac{1}{12}$ trên $[0, \frac12)$ và $2 \int_{1/2}^1 x^2 \, dx = \frac{7}{12}$ trên $[\frac12, 1]$.
2. $\mathbb{E}[f \mid \mathcal{A}] = f$, theo @prop:radn-tower. Với $\mathcal{G} = \{\emptyset, X\}$ nó là hằng số $\int f \, d\mu$.
3. Lấy $G = X$ trong @eq:radn-conditional.
:::

::: answer chk:radn-link-p1
1. $\nu(\{1\}) = \mathbb{E}[3 \cdot \mathbf{1}_{\{X = 1\}}] = \frac32$. Vì $\mu_X(\{1\}) = \frac12$, $g(1) = 3$, và tương tự $g(0) = 1$. Nên $g(x) = 2x + 1$ và $Z = Y$.
2. $F_X(t) = \mathbb{P}(U \ge e^{-t}) = 1 - e^{-t}$ với $t \ge 0$, nên $\frac{d\mu_X}{dm} = e^{-t}$ trên $[0, \infty)$ và bằng $0$ ở những chỗ khác.
3. Không. $\mu_X(\{0\}) = \frac12$ trong khi $m(\{0\}) = 0$, nên $\mu_X$ không liên tục tuyệt đối đối với $m$.
:::

## Bài tập

::: solution exr:radn-hahn-line
$P = [1, 3]$ và $N = [0, 1)$. Theo @prop:radn-density-parts, $\nu^+([0, 3]) = \int_1^3 (x - 1) \, dx = 2$, $\nu^-([0, 3]) = \int_0^1 (1 - x) \, dx = \frac12$ và $|\nu|([0, 3]) = \frac52$. Để kiểm tra, $\nu([0, 3]) = 2 - \frac12 = \frac32$.
:::

::: solution exr:radn-dirac-lebesgue
Không: $m(\{0\}) = 0 < \delta_0(\{0\})$. Không: $\delta_0((1, 2)) = 0 < m((1, 2))$. Có: với $E = \{0\}$, $m(E) = 0$ và $\delta_0(\mathbb{R} \setminus E) = 0$.
:::

::: solution exr:radn-twice
$2\mu(A) = \int_A 2 \, d\mu$, nên $\frac{d(2\mu)}{d\mu} = 2$, và theo tính duy nhất trong @thm:radn-radon-nikodym mọi phiên bản khác bằng $2$ hầu khắp nơi. Tương tự $\mu(A) = \int_A \frac12 \, d(2\mu)$, nên $\frac{d\mu}{d(2\mu)} = \frac12$.
:::

::: solution exr:radn-variation-sup
Với một phân hoạch $A_1, \dots, A_k$ của $A$, $\sum_i |\nu(A_i)| \le \sum_i |\nu|(A_i) = |\nu|(A)$. Phân hoạch $A \cap P$, $A \cap N$ cho $\nu^+(A) + \nu^-(A) = |\nu|(A)$, nên cận này đạt được. Với $\nu = f \cdot \mu$, @prop:radn-density-parts cho $|\nu|(A) = \int_A |f| \, d\mu$.
:::

::: solution exr:radn-chain-three
Cả ba độ đo đều σ-hữu hạn, và $\frac{d\nu}{d\mu} = e^{-x}$, $\frac{d\lambda}{d\mu} = x e^{-x}$. Vì $e^{-x} > 0$, các tập không đối với $\nu$ là các tập không đối với $m$, nên $\lambda \ll \nu$. Theo @prop:radn-chain-rule, $x e^{-x} = \frac{d\lambda}{d\nu} e^{-x}$ hầu khắp nơi, nên $\frac{d\lambda}{d\nu} = x$.

Ngoài ra $\mu \ll \nu$. Quy tắc dây chuyền cho $\mu \ll \nu \ll \mu$ cho $1 = \frac{d\mu}{d\mu} = \frac{d\mu}{d\nu} \frac{d\nu}{d\mu}$ hầu khắp nơi, nên $\frac{d\mu}{d\nu} = e^x = 1 / \frac{d\nu}{d\mu}$.
:::

::: solution exr:radn-dirac-plus-lebesgue
Cho $\nu = \delta_0 + m$. Khi đó $m \ll m$ và $\delta_0 \perp m$, vì $m(\{0\}) = 0$ và $\delta_0(\mathbb{R} \setminus \{0\}) = 0$. Theo tính duy nhất trong @thm:radn-lebesgue-decomposition, $\nu_a = m$, với mật độ $1$, và $\nu_s = \delta_0$.

Nếu $\delta_0(A) + m(A) = 0$, thì $m(A) = 0$, nên $m \ll \delta_0 + m$. Cho $g = \mathbf{1}_{\mathbb{R} \setminus \{0\}}$. Khi đó $\int_A g \, d(\delta_0 + m) = \delta_0(A \setminus \{0\}) + m(A \setminus \{0\}) = 0 + m(A)$. Nên $\frac{dm}{d(\delta_0 + m)} = g$. Nó bằng $0$ tại nguyên tử của $\delta_0$.
:::

::: solution exr:radn-partition
Một hàm $\mathcal{G}$-đo được là hằng trên $\{1, 2, 3\}$ và trên $\{4, 5, 6\}$. Các giá trị trung bình cho $\mathbb{E}[f \mid \mathcal{G}] = \frac{1 + 4 + 9}{3} = \frac{14}{3}$ trên $\{1, 2, 3\}$ và $\frac{16 + 25 + 36}{3} = \frac{77}{3}$ trên $\{4, 5, 6\}$. Với $\mathcal{H} = \{\emptyset, \Omega\}$, $\mathbb{E}[\, \cdot \mid \mathcal{H}]$ là giá trị trung bình. Cả hai vế của @prop:radn-tower đều bằng $\frac12 \big( \frac{14}{3} + \frac{77}{3} \big) = \frac{91}{6} = \frac{1 + 4 + 9 + 16 + 25 + 36}{6}$.
:::

::: solution exr:radn-hahn-proof
Gọi $E \in \mathcal{A}$ là lớn nếu $\sup \{\nu(F) : F \subseteq E\} = \infty$. Giả sử $X$ lớn. Với một tập lớn $E$, chọn $F \subseteq E$ với $\nu(F) \ge |\nu(E)| + 1$. Khi đó $|\nu(F)| \ge 1$ và $\nu(E \setminus F) = \nu(E) - \nu(F) \le -1$. Mỗi $G \subseteq E$ có $\nu(G) = \nu(G \cap F) + \nu(G \setminus F)$, nên một trong hai tập $F$ và $E \setminus F$ là lớn.

Bắt đầu với $E_0 = X$. Cho một tập lớn $E_{k-1}$, tách nó như trên, cho $E_k$ là một phần lớn và $D_k$ là phần còn lại. Các tập $D_1, D_2, \dots$ rời nhau, vì $D_j$ và $E_j$ rời nhau và $D_k \subseteq E_{k-1} \subseteq E_j$ với $k > j$. Mỗi tập có $|\nu(D_k)| \ge 1$, nên chuỗi $\sum_k \nu(D_k)$ không hội tụ. Điều này mâu thuẫn với @def:radn-signed. Nên $\sup \nu < \infty$, và với $-\nu$ thay cho $\nu$, $\inf \nu > -\infty$.
:::

::: solution exr:radn-jordan-proof
Cho $\lambda_1(E) = 0$ và $\lambda_2(X \setminus E) = 0$, và đặt $P' = X \setminus E$ và $N' = E$. Với $A \subseteq P'$, $\nu(A) = \lambda_1(A) \ge 0$, và với $A \subseteq N'$, $\nu(A) = -\lambda_2(A) \le 0$. Nên $(P', N')$ là một phân tích Hahn, và $\lambda_1(A) = \lambda_1(A \cap P') = \nu(A \cap P')$.

Theo @thm:radn-hahn, các tập $P \setminus P'$ và $P' \setminus P$ là tập không đối với $\nu$. Nên $\nu(A \cap P') - \nu(A \cap P) = \nu(A \cap (P' \setminus P)) - \nu(A \cap (P \setminus P')) = 0$, và $\lambda_1 = \nu^+$. Khi đó $\lambda_2 = \lambda_1 - \nu = \nu^-$.
:::

::: solution exr:radn-rn-proof
Tính duy nhất: cho $g, g' \ge 0$ cùng thỏa mãn @eq:radn-rn, và cho $X_k$ là các tập có độ đo $\nu$ hữu hạn với hợp là $X$. Với $A = X_k \cap \{g > g'\}$, $\int_A g \, d\mu = \nu(A) = \int_A g' \, d\mu \le \nu(X_k) < \infty$. Nên $\int_A (g - g') \, d\mu = 0$ với $g - g' > 0$ trên $A$, và $\mu(A) = 0$ theo @prop:lint-zero-ae. Hợp theo $k$ cho $\mu\{g > g'\} = 0$, và tương tự $\mu\{g' > g\} = 0$.

Trường hợp có dấu: $\nu \ll \mu$ cho $\nu^\pm \ll \mu$ (@sec:radn-absolute). Đây là các độ đo hữu hạn, nên chúng có đạo hàm $g_\pm \ge 0$ với $\int g_\pm \, d\mu = \nu^\pm(X) < \infty$. Khi đó $g = g_+ - g_-$ khả tích và $\int_A g \, d\mu = \nu^+(A) - \nu^-(A) = \nu(A)$. Nếu $g'$ là một hàm khác như vậy, thì với $A = \{g > g'\}$, $\int_A (g - g') \, d\mu = \nu(A) - \nu(A) = 0$, nên $\mu(A) = 0$ như trên.
:::

::: solution exr:radn-epsilon-delta-proof
Giả sử khẳng định sai với một $\varepsilon > 0$ nào đó. Khi đó với mỗi $n$ có một $A_n$ với $\mu(A_n) < 2^{-n}$ và $|\nu|(A_n) \ge \varepsilon$. Đặt $U_n = \bigcup_{k \ge n} A_k$ và $B = \bigcap_n U_n = \limsup_n A_n$. Vì $\sum_n \mu(A_n) < \infty$, @prop:mct-borel-cantelli cho $\mu(B) = 0$, nên $|\nu|(B) = 0$, vì $|\nu| \ll \mu$. Nhưng các $U_n$ giảm về $B$, $|\nu|(U_n) \ge |\nu|(A_n) \ge \varepsilon$ và $|\nu|$ hữu hạn. Nên tính liên tục từ trên cho $|\nu|(B) \ge \varepsilon$, một mâu thuẫn.

Độ đo $\nu(A) = \int_A \frac{dx}{x}$ liên tục tuyệt đối đối với $m$ theo @prop:mct-density-measure. Nhưng $\nu((0, \delta)) = \infty$ trong khi $m((0, \delta)) = \delta$, với mọi $\delta$. Chứng minh không còn đúng ở bước dùng tính liên tục từ trên, bước này cần $|\nu|(U_1) < \infty$.
:::

::: solution exr:radn-radon1913
Nếu $\nu = g \cdot m$ với $0 \le g \le K$, thì $\nu(I) = \int_I g \, dm \le K m(I)$.

Ngược lại, một tập mở của $\mathbb{R}$ là một hợp đếm được rời nhau của các khoảng mở. Nên với mỗi tập $U \subseteq [0, 1]$ mở tương đối, cộng trên các khoảng này cho $\nu(U) \le K m(U)$. Với một tập Borel $A$ và $\varepsilon > 0$, @thm:omeas-regularity cho một tập mở $U \supseteq A$ với $m(U \cap [0, 1]) < m(A) + \varepsilon$. Khi đó $\nu(A) \le \nu(U \cap [0, 1]) \le K m(A) + K \varepsilon$. Nên $\nu(A) \le K m(A)$ với mọi tập Borel $A$, và $\nu \ll m$.

Cho $g = \frac{d\nu}{dm}$, và $A = \{g > K\}$. Khi đó $\int_A g \, dm = \nu(A) \le K m(A)$, nên $\int_A (g - K) \, dm \le 0$ với $g - K > 0$ trên $A$. Do đó $m(A) = 0$, và ta có thể lấy $0 \le g \le K$.
:::

::: solution exr:radn-nikodym1930
Cho $\mathcal{C}$ là lớp các tập $C \in \mathcal{A}$ là hợp đếm được của các tập có độ đo $\nu$ hữu hạn. Lớp này đóng với phép hợp đếm được. Đặt $s = \sup \{\mu(C) : C \in \mathcal{C}\} \le \mu(X)$. Lấy $C_j \in \mathcal{C}$ với $\mu(C_j) \to s$. Khi đó $C_0 = \bigcup_j C_j \in \mathcal{C}$ và $\mu(C_0) = s$.

Nếu $A \subseteq X \setminus C_0$ có $\nu(A) < \infty$, thì $C_0 \cup A \in \mathcal{C}$, nên $s + \mu(A) \le s$ và $\mu(A) = 0$. Nên mỗi tập đo được $A \subseteq X \setminus C_0$ có $\nu(A) = \infty$ hoặc $\mu(A) = 0$, và trong trường hợp thứ hai $\nu(A) = 0$.

Trên $C_0$ các thu hẹp của $\mu$ và $\nu$ là σ-hữu hạn, nên @thm:radn-radon-nikodym cho một mật độ $g_0$ ở đó. Đặt $g = g_0$ trên $C_0$ và $g = \infty$ trên $X \setminus C_0$. Với $A \subseteq X \setminus C_0$, $\int_A \infty \, d\mu$ bằng $\infty$ nếu $\mu(A) > 0$ và bằng $0$ nếu $\mu(A) = 0$, và trong cả hai trường hợp đó là $\nu(A)$. Cộng các phần trong $C_0$ và ngoài nó cho $\nu = g \cdot \mu$. Chẳng hạn, độ đo bằng $\infty$ trên mọi tập có độ dài dương và bằng $0$ trên các tập không đối với $m$ là $\infty \cdot m$.
:::

::: solution exr:radn-compute
Với $F(x) = x^2$ tỉ số trên $(s, s + w]$ là $\frac{(s + w)^2 - s^2}{w} = 2s + w$. Tại $0.3$ các tỉ số là $0.5625$, $0.5977$, $0.599991$ và $0.59999996$ với $n = 4$, $8$, $16$ và $24$. Chúng dần tới $2 \cdot 0.3 = 0.6$. Điểm $0.5$ là đầu mút phải của khoảng chứa nó, nên tỉ số là $1 - 2^{-n}$: $0.9375$, $0.99609$, $0.999985$ và $0.99999994$. Chúng dần tới $1$, mật độ tại $0.5$.

Với độ đo Cantor tại $0.5$, mọi tỉ số đều bằng $0$: các khoảng ở mức $n \ge 3$ chứa $0.5$ nằm trong $(\frac13, \frac23)$, nơi $c$ là hằng. Tại $\frac14$, điểm nằm trong $C$, các tỉ số là $1.333$, $5.333$, $21.33$ và $341.3$. Sai khác một thừa số bị chặn, chúng tăng như $2^{n (1 - \log 2 / \log 3)}$, vì $c(\frac14) - c(\frac14 - h)$ giảm $4$ lần khi $h$ giảm $9$ lần. Nên đạo hàm tại đó bằng $\infty$, như $\mu_c \perp m$ gợi ý.
:::

::: solution exr:radn-lean
Độ đo có mật độ $f$ là `μ.withDensity f`, với `(μ.withDensity f) s = ∫⁻ a in s, f a ∂μ`. Mật độ hằng $2$ dùng `MeasureTheory.withDensity_const`.

```lean
import Mathlib.MeasureTheory.Measure.WithDensity

open MeasureTheory
open scoped ENNReal

theorem withDensity_one_eq {α : Type*} [MeasurableSpace α] (μ : Measure α) :
    μ.withDensity 1 = μ :=
  withDensity_one

theorem withDensity_two_eq {α : Type*} [MeasurableSpace α] (μ : Measure α) :
    μ.withDensity (fun _ ↦ (2 : ℝ≥0∞)) = (2 : ℝ≥0∞) • μ :=
  withDensity_const 2
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
