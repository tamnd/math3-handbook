---
title: Lời giải
source: content/N6-measure/03-lebesgue-measure/solutions.md
source_hash: "6ab5b70b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:omeas-outer
1. Tập này chứa $[2, 5]$, nên độ đo ngoài của nó ít nhất là $3$ theo @thm:omeas-interval. Các điểm $1/n$ tạo thành một tập đếm được, có độ đo ngoài $0$ theo @prop:omeas-countable-null, nên tính cộng tính dưới cho chặn trên $0 + 3$.
2. Chuỗi bắt đầu bằng một khoảng chứa $a$, rồi lấy một khoảng chứa đầu mút phải của khoảng vừa lấy, và cứ thế. Với $N$ khoảng, ở mỗi bước chuỗi dùng một khoảng mới, nên nó vượt qua $b$ sau nhiều nhất $N$ bước. Với vô hạn khoảng, các đầu mút phải có thể tăng tới một điểm $c < b$, và chuỗi không bao giờ tới được $b$.
3. Không. Nó đơn điệu và $\mu^*(\emptyset) = 0$, nhưng $\mathbb{N}$ là hợp của các tập $\{n\}$, nên tính cộng tính dưới đếm được sẽ cho $1 \le 0$.
:::

::: answer chk:omeas-caratheodory
1. Mọi tập. Nếu $E = \emptyset$, phép thử là $0 = 0$. Nếu $E \ne \emptyset$ thì $\mu^*(E) = \infty$ và bất đẳng thức @eq:omeas-caratheodory-half đúng.
2. Cho $E$ là một tập thử. Vì $E \cap B \subseteq (E \cap A) \cup (A \triangle B)$ và $E \setminus B \subseteq (E \setminus A) \cup (A \triangle B)$, tính cộng tính dưới cho $\mu^*(E \cap B) + \mu^*(E \setminus B) \le \mu^*(E \cap A) + \mu^*(E \setminus A) = \mu^*(E)$.
3. Trong đẳng thức $(E \cap B_n) \setminus A_n = E \cap B_{n-1}$. Nó cần $A_n \cap B_{n-1} = \emptyset$. Đẳng thức kia, $(E \cap B_n) \cap A_n = E \cap A_n$, đúng với mọi tập.
:::

::: answer chk:omeas-lebesgue
1. Các khoảng chỉ có thể gặp nhau ở đầu mút, và một tập hữu hạn có độ đo $0$. Vậy độ đo là $\sum_n 1/n^2 = \pi^2/6$, như với các khoảng rời nhau $(n, n + \frac1{n^2}]$.
2. Nó không đếm được: các dãy chữ số gồm $0$ và $9$ cho các số khác nhau, và có bao nhiêu dãy như vậy thì có bấy nhiêu dãy nhị phân. Ở bước $k$, tập nằm trong $2^k$ khoảng độ dài $10^{-k}$, có tổng độ dài $0.2^k$. Vậy độ đo của nó là $0$.
3. Các mảnh $I_k \cap (-\infty, a]$ là các khoảng nửa mở $(c, a]$. Để chặn độ đo ngoài của hợp của chúng bởi tổng độ dài của chúng, ta cần $m^*(I) = \ell(I)$ với những khoảng như vậy.
:::

::: answer chk:omeas-regularity
1. $U = (-0.004, 1.004)$ và $K = [0.004, 0.996]$. Cả hai hiệu đều có độ đo $0.008$.
2. Liệt kê các số hữu tỉ của $[0, 1]$ thành $q_1, q_2, \dots$ và cho $U$ là hợp của các khoảng $(q_j - 0.001 \cdot 2^{-j}, q_j + 0.001 \cdot 2^{-j})$. Khi đó $m(U) \le 0.002$, và $F = [0, 1] \setminus U$ đóng, không chứa số hữu tỉ nào và có $m(F) \ge 0.998$.
3. Ở bước $m(U \setminus E) = m(U) - m(E)$. Nếu $m(E) = \infty$ thì vế phải là $\infty - \infty$, nên chứng minh cắt $E$ thành các mảnh có độ đo hữu hạn.
:::

::: answer chk:omeas-extension
1. Không. Phần bù của $(0, 1)$ là $(-\infty, 0] \cup [1, \infty)$, tập này không phải là một hợp hữu hạn của các khoảng mở, vì nó không mở.
2. Các $A_k$ có thể chồng lên nhau và có thể chìa ra ngoài $A$. Ta chỉ biết một tiền độ đo cộng tính trên các hợp rời nằm trong $\mathcal{A}$. Các tập $B_k$ rời nhau, nằm trong $\mathcal{A}$ và có hợp là $A$, nên định nghĩa áp dụng được cho chúng.
3. Một độ đo $\nu$ trên các tập con của $X$ mở rộng $\mu_0$ khi và chỉ khi $\nu(\{1\}) = 1$, $\nu(\{2\}) = t$ và $\nu(\{3\}) = 2 - t$ với một $t \in [0, 2]$ nào đó. Độ đo ngoài cảm sinh có $\mu^*(\{2\}) = \mu^*(\{3\}) = 2$, nên $\{2\}$ trượt phép thử với $E = \{2, 3\}$. Do đó $\mathcal{M}_{\mu^*} = \mathcal{A} = \sigma(\mathcal{A})$ và $\mu = \mu_0$. Tính duy nhất đúng trên $\sigma(\mathcal{A})$, không phải trên mọi tập con.
:::

::: answer chk:omeas-stieltjes
1. $\mu_F(\{1\}) = 0.3$, chính là bước nhảy. $\mu_F([1, 2)) = F(2-) - F(1-) = 0.25 + 0.3 = 0.55$. $\mu_F((2, \infty)) = 1 - F(2) = 1 - 0.875 = 0.125$.
2. Các khoảng $(a, b + \frac1n]$ giảm tới $(a, b]$. Tính liên tục từ trên cho $F(b + \frac1n) \to F(b)$, đó là tính liên tục phải tại $b$.
3. $F(x) = 0$ với $x < 0$, $F(x) = 1 + x$ với $0 \le x < 1$, và $F(x) = 3$ với $x \ge 1$. Nó nhảy một lượng $1$ tại $0$ và tại $1$, và có hệ số góc $1$ ở giữa.
:::

::: answer chk:omeas-rn
1. Ba cạnh có thể tích không: $n$ hình vuông cạnh $\frac1n$ phủ cạnh huyền, với tổng diện tích $\frac1n$. Vậy tam giác đo được Jordan, và @prop:omeas-jordan cho $m_2 = \frac12$, diện tích của nó. Cùng phủ đó chỉ ra rằng cạnh huyền có độ đo $0$.
2. Mỗi hình vuông cạnh $\frac12$ trong $[-1, 1]^2$ có một đỉnh cách tâm không quá $\sqrt{0.5^2 + 0.5^2} \approx 0.71 < 1$.
3. Phép tịnh tiến không đổi độ đo và @eq:omeas-dilation cho thừa số $|-2|^3 = 8$. Vậy độ đo là $40$.
:::

::: answer chk:omeas-link-p1
1. Cả hai đều bằng $0$: tập thứ nhất đếm được, và tập Cantor có độ đo $0$ theo @prop:omeas-cantor.
2. $G(u) = -\ln(1 - u)$. Tại $u = \frac12$, $G(\frac12) = \ln 2$, và $\ln 2 \le x$ đúng khi và chỉ khi $1 - e^{-x} \ge \frac12$.
3. Theo @eq:omeas-switch, $G(u) > 1$ nghĩa là $u > F(1) = \frac34$, và $G(u) < 2$ nghĩa là $u \le F(x)$ với một $x < 2$ nào đó, tức là $u \le \frac34$. Vậy tập này rỗng và độ đo của nó là $0 = \mu_F((1, 2))$: $F$ phẳng trên $[1, 2)$.
:::

::: solution exr:omeas-rationals-cover
1. Phủ $q_j$ bằng một khoảng độ dài $0.01 \cdot 2^{-j}$ có tâm tại $q_j$. Mười khoảng đầu tiên có tổng độ dài $0.01 (1 - 2^{-10})$, và tất cả các khoảng cùng nhau có tổng độ dài $0.01$.
2. $[0, 1]$ là hợp của các số hữu tỉ và các số vô tỉ $I$ của nó. Vậy $1 \le 0 + m^*(I)$, và $m^*(I) \le m^*([0, 1]) = 1$.
:::

::: solution exr:omeas-floor
$\mu_F((0, \frac52]) = F(\frac52) - F(0) = 2$. Các khoảng $(n - \frac1k, n]$ giảm tới $\{n\}$, nên $\mu_F(\{n\}) = n - (n - 1) = 1$. Các khoảng $(n, n + 1 - \frac1k]$ tăng tới $(n, n + 1)$ và có độ đo $0$, nên $\mu_F((n, n+1)) = 0$. Do đó $\mu_F([0, 1)) = 1$ và $\mu_F(\{3\}) = 1$. Phần bù của $\mathbb{Z}$ là một hợp đếm được của các tập có độ đo $0$, nên $\mu_F(B) = \mu_F(B \cap \mathbb{Z}) = \sum_{n \in B \cap \mathbb{Z}} 1$.
:::

::: solution exr:omeas-simple-outer
Cả ba đều đơn điệu với $\mu^*(\emptyset) = 0$. Về tính cộng tính dưới ở 1: nếu một hợp khác rỗng thì một trong các tập khác rỗng, nên tổng ít nhất là $1$. Ở 2: nếu một hợp là $X$ thì một trong các tập là $X$, hoặc có ít nhất hai tập khác rỗng, nên tổng ít nhất là $2$. Ở 3, $\mu^*$ là độ đo Dirac tại $1$ trên mọi tập con.

1. Chỉ có $\emptyset$ và $X$. Với mọi $A$ khác, thử với $E = X$: $1 + 1 > 1$.
2. Chỉ có $\emptyset$ và $X$. Nếu $A$ có một điểm, chẳng hạn $A = \{1\}$, thử với $E = \{1, 2\}$: $\mu^*(\{1\}) + \mu^*(\{2\}) = 2 > 1$. Một tập hai điểm có phần bù một điểm, và phép thử đối xứng giữa $A$ và phần bù của nó.
3. Cả tám tập con. Trong hai tập $E \cap A$ và $E \setminus A$, nhiều nhất một tập chứa $1$, và có một tập chứa $1$ khi và chỉ khi $1 \in E$.
:::

::: solution exr:omeas-stieltjes-points
1. Các tập $(a - \frac1n, a]$ có độ đo hữu hạn và giảm tới $\{a\}$, nên $\mu_F(\{a\}) = \lim_n (F(a) - F(a - \frac1n)) = F(a) - F(a-)$. Các tập $(a, b - \frac1n]$ tăng tới $(a, b)$, nên $\mu_F((a, b)) = F(b-) - F(a)$. Cuối cùng $[a, b] = \{a\} \cup (a, b]$.
2. $F$ liên tục phải, nên nó liên tục tại $a$ khi và chỉ khi $F(a-) = F(a)$, tức là khi $\mu_F(\{a\}) = 0$.
3. Với các nguyên tử $a < a'$ ta có $F(a) \le F(a'-)$, nên các khoảng $(F(a-), F(a))$ đôi một rời nhau. Mỗi khoảng chứa một số hữu tỉ, nên có nhiều nhất đếm được nguyên tử.
:::

::: solution exr:omeas-left-continuous
1. $(0, 1] = \bigcup_{n \ge 1} (\frac1{n+1}, \frac1n]$. Mỗi mảnh có $\mu_0 = 1 - 1 = 0$, nhưng $\mu_0((0, 1]) = F(1) - F(0) = 1$.
2. $\tilde F(x) = 1$ với $x \ge 0$ và $0$ với $x < 0$, nên $\mu_{\tilde F} = \delta_0$, và $\mu_{\tilde F}((0, 1]) = 0$. Khối lượng mà $\mu_0$ gán cho $(0, 1]$ nằm tại $0$, điểm mà $(0, 1]$ không chứa.
:::

::: solution exr:omeas-finite-union
Theo @thm:omeas-regularity có một tập mở $U \supseteq E$ với $m(U \setminus E) < \varepsilon / 2$. Viết $U$ thành một hợp rời của các khoảng mở $I_1, I_2, \dots$. Khi đó $\sum_j m(I_j) = m(U) < \infty$, nên có $N$ với $\sum_{j > N} m(I_j) < \varepsilon / 2$. Đặt $J = I_1 \cup \dots \cup I_N$. Khi đó $E \triangle J \subseteq (U \setminus E) \cup (U \setminus J)$, tập này có độ đo nhỏ hơn $\varepsilon$.
:::

::: solution exr:omeas-quantile-examples
1. $G(u) = k$ với $\frac{k-1}{6} < u \le \frac k6$, tức là $G(u) = \lceil 6u \rceil$. Với $B = \{k\}$, $m(G^{-1}(B)) = \frac16 = \mu_F(\{k\})$.
2. $c = \frac12$ trên $[\frac13, \frac23]$ và $c < \frac12$ ở bên trái, nên $G(\frac12) = \frac13$. Tương tự $G(\frac14) = \frac19$. Vì $c$ liên tục, $c(G(u)) = u$ và $c(x) < u$ với $x < G(u)$. Nếu $G(u)$ nằm trong một khoảng mở bị bỏ đi thì $c$ là hằng số gần $G(u)$, nên $c(x) = u$ với một $x < G(u)$ nào đó. Do đó $G(u) \in C$. Với $B = C$, @eq:omeas-quantile cho $\mu_c(C) = m((0, 1)) = 1$, như trong @prop:omeas-cantor-measure.
:::

::: solution exr:omeas-dyadic-counts
1. Các hình vuông thế hệ $k$ chỉ gặp nhau ở các cạnh, có diện tích $0$, nên $A_k(K)$ là độ đo của hợp của chúng. Hợp đó chứa $K$ và nằm trong $K_\delta = \{ x : d(x, K) \le \delta \}$ với $\delta = \sqrt2 \cdot 2^{-k}$. Các tập $K_\delta$ compact và giảm tới $K$, vì $K$ đóng. Theo tính liên tục từ trên, $m(K) \le A_k(K) \le m(K_\delta) \to m(K)$. Không cần số đếm trong nào.
2. Chương trình cho khoảng cách $3.149094 - 3.133484 \approx 0.0156$ tại $k = 9$ và $3.145397 - 3.137589 \approx 0.0078$ tại $k = 10$. Vậy $k = 10$.
3. Diện tích ngoài tại $k = 4, 6, 8, 10$ là $0.8750$, $0.7188$, $0.6172$, $0.5605$, với các sai số $0.375$, $0.219$, $0.117$, $0.061$. Sai số giảm khoảng một nửa khi $k$ tăng thêm $2$, nên nó giảm như $2^{-k/2}$. Với hình tròn, khoảng cách giảm một nửa khi $k$ tăng thêm $1$. Các khe hở ở bước $j$ của $S$ có độ dài $4^{-j}$, nên một hình vuông cạnh $2^{-k}$ chỉ lọt vào chúng khi $j \le k/2$.
:::

::: solution exr:omeas-lean
Phần thứ nhất và phần thứ ba dùng công thức độ dài của một khoảng, còn phần thứ hai dùng việc độ đo Lebesgue không có nguyên tử. Với hợp, hai khoảng rời nhau và khoảng thứ hai đo được.

```lean
import Mathlib

open MeasureTheory Set

theorem vol_Icc_one_three : volume (Icc (1 : ℝ) 3) = 2 := by
  rw [Real.volume_Icc]; norm_num

theorem vol_singleton (a : ℝ) : volume ({a} : Set ℝ) = 0 :=
  measure_singleton a

theorem vol_union : volume (Ioc (0 : ℝ) 1 ∪ Ioc 2 4) = 3 := by
  have hd : Disjoint (Ioc (0 : ℝ) 1) (Ioc 2 4) := by
    rw [Set.disjoint_left]
    intro x hx hx'
    linarith [hx.2, hx'.1]
  rw [measure_union hd measurableSet_Ioc, Real.volume_Ioc, Real.volume_Ioc,
    ← ENNReal.ofReal_add (by norm_num) (by norm_num)]
  norm_num
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:omeas-lebesgue-original
Nếu $A$ đo được, thử nó với $E = [a, b]$. Ngược lại, giả sử @eq:omeas-lebesgue-original đúng. Theo @lem:omeas-outer-regular có các tập mở $U_k \supseteq A$ với $m(U_k) < m^*(A) + \frac1k$. Khi đó $G = [a, b] \cap \bigcap_k U_k$ là một tập Borel với $A \subseteq G \subseteq [a, b]$ và $m(G) = m^*(A)$. Cũng vậy, lấy $H$ cho $[a, b] \setminus A$. Khi đó $G \cup H = [a, b]$, nên
$$ m(G \cap H) = m(G) + m(H) - (b - a) = 0. $$
Một điểm của $G$ không thuộc $A$ thì nằm trong $[a, b] \setminus A \subseteq H$, nên $G \setminus A \subseteq G \cap H$ có độ đo ngoài $0$. Nó đo được theo @prop:omeas-null-measurable, và $A = G \setminus (G \setminus A)$ cũng vậy.
:::

::: solution exr:omeas-completion
1. Theo @eq:omeas-induced-outer, với mỗi $k$ có các $A_{k, j} \in \mathcal{A}$ phủ $E$ với $\sum_j \mu_0(A_{k,j}) < \mu(E) + \frac1k$. Đặt $B_k = \bigcup_j A_{k, j}$ và $B = \bigcap_k B_k$. Khi đó $B \in \sigma(\mathcal{A})$, $E \subseteq B$, và $\mu(B) \le \mu(B_k) < \mu(E) + \frac1k$ theo tính cộng tính dưới và phần 1 của @thm:omeas-extension. Vậy $\mu(B) = \mu(E)$, và $\mu(B \setminus E) = \mu(B) - \mu(E) = 0$, vì $\mu(E)$ hữu hạn.
2. Cho $X = \bigcup_n X_n$ với $X_n \in \mathcal{A}$ và $\mu_0(X_n) < \infty$. Phần 1 cho các $B_n \supseteq E \cap X_n$ thuộc $\sigma(\mathcal{A})$ với $\mu(B_n \setminus (E \cap X_n)) = 0$. Đặt $B = \bigcup_n B_n$ và $N = B \setminus E$. Khi đó $N \subseteq \bigcup_n (B_n \setminus (E \cap X_n))$, nên $\mu(N) = 0$, và phần 1 áp dụng cho $N$ cho một $Z \supseteq N$ thuộc $\sigma(\mathcal{A})$ với $\mu(Z) = 0$. Cuối cùng $E = B \setminus N$.
3. Mọi tập đo được Lebesgue là một tập Borel trừ đi một tập con của một tập Borel có độ đo không. Đây lại là @cor:omeas-borel-modulo-null, giờ cho mọi tiền độ đo $\sigma$-hữu hạn. Nói cách khác: $\mathcal{M}_{\mu^*}$ là bổ sung của $\sigma(\mathcal{A})$.
:::

::: solution exr:omeas-non-borel
1. $c$ liên tục và tăng còn $x$ tăng ngặt, nên $\varphi$ liên tục và tăng ngặt, với $\varphi(0) = 0$ và $\varphi(1) = 2$. Nó là toàn ánh lên $[0, 2]$ theo định lý giá trị trung gian. Phần bù $[0, 1] \setminus C$ là một hợp rời của các khoảng mở có tổng độ dài $1$, và $c$ là hằng số trên mỗi khoảng, nên $\varphi$ biến mỗi khoảng thành một khoảng cùng độ dài. Các ảnh này rời nhau, nên $m(\varphi([0, 1] \setminus C)) = 1$ và $m(\varphi(C)) = 2 - 1 = 1$.
2. Các tập $V + q$, $q \in \mathbb{Q}$, phủ $\mathbb{R}$, nên $m^*(P \cap (V + q)) > 0$ với một $q$ nào đó. Cho $M \subseteq V + q$ đo được. Các tập $M - q + r$ với $r$ hữu tỉ thuộc $[-1, 1]$ đôi một rời nhau, đo được, có cùng độ đo $m(M)$, và nằm trong $[-1, 2)$. Vô hạn độ đo bằng nhau có tổng không quá $3$ thì bằng $0$. Vậy $m(M) = 0$, và $P \cap (V + q)$, có độ đo ngoài dương, không đo được.
3. $A \subseteq C$ có độ đo ngoài $0$, nên $A \in \mathcal{L}$. Ánh xạ ngược $\psi = \varphi^{-1}$ liên tục. Các tập $B$ mà $\psi^{-1}(B)$ là tập Borel tạo thành một $\sigma$-đại số chứa các tập mở, nên nó chứa các tập Borel. Nếu $A$ là tập Borel thì $W = \varphi(A) = \psi^{-1}(A)$ sẽ là tập Borel và do đó đo được, điều này sai.
:::

::: solution exr:omeas-steinhaus
Theo tính chính quy trong có một tập compact $K \subseteq E$ với $0 < m(K) < \infty$, và theo @lem:omeas-outer-regular có một tập mở $U \supseteq K$ với $m(U) < 2 m(K)$. Khi đó $U \ne \mathbb{R}$, và khoảng cách $\delta$ từ tập compact $K$ tới tập đóng $\mathbb{R} \setminus U$ là dương. Cho $|t| < \delta$. Khi đó $K + t \subseteq U$. Nếu $K$ và $K + t$ rời nhau thì $m(U) \ge m(K) + m(K + t) = 2 m(K)$. Vậy có $x \in K$ với $x = y + t$, $y \in K$, và $t = x - y \in E - E$.
:::

::: solution exr:omeas-metric-outer
Cho $F$ đóng và $E$ là một tập thử với $\mu^*(E) < \infty$. Đặt $E_k = \{ x \in E : d(x, F) \ge \frac1k \}$. Khoảng cách từ nó tới $E \cap F$ ít nhất là $\frac1k$, nên
$$ \mu^*(E \cap F) + \mu^*(E_k) = \mu^*((E \cap F) \cup E_k) \le \mu^*(E). $$
Vì $F$ đóng, $d(x, F) > 0$ ở ngoài $F$, nên $E \setminus F = E_k \cup \bigcup_{j \ge k} R_j$. Nếu $j \ge i + 2$, $x \in R_i$ và $y \in R_j$ thì $d(x, y) \ge d(x, F) - d(y, F) \ge \frac1{i+1} - \frac1{i+2} > 0$. Vậy bằng quy nạp $\sum_{i \le N} \mu^*(R_{2i}) = \mu^*(\bigcup_{i \le N} R_{2i}) \le \mu^*(E)$, và tương tự cho các chỉ số lẻ. Do đó $\sum_j \mu^*(R_j) \le 2 \mu^*(E) < \infty$ và
$$ \mu^*(E \cap F) + \mu^*(E \setminus F) \le \mu^*(E) + \sum_{j \ge k} \mu^*(R_j). $$
Phần đuôi tiến tới $0$. Vậy $F$ đo được. Theo @thm:omeas-caratheodory các tập đo được tạo thành một $\sigma$-đại số, và nó chứa các tập mở, nên nó chứa các tập Borel.
:::

::: solution exr:omeas-caratheodory-linear
1. Mỗi $\Lambda_\delta$ là một độ đo ngoài, theo chứng minh của @prop:omeas-outer-properties với $\operatorname{diam}$ thay cho độ dài. Khi $\delta$ giảm thì có ít phủ hơn, nên $\Lambda_\delta$ tăng và $\Lambda = \sup_\delta \Lambda_\delta$. Khi đó $\Lambda_\delta(\bigcup_j E_j) \le \sum_j \Lambda_\delta(E_j) \le \sum_j \Lambda(E_j)$, nên $\Lambda$ cộng tính dưới đếm được. Nếu $d(A, B) > \delta$, một tập có đường kính nhỏ hơn $\delta$ giao nhiều nhất một trong hai tập $A$ và $B$, nên một phủ của $A \cup B$ tách thành một phủ của $A$ và một phủ của $B$, và $\Lambda_\delta(A \cup B) \ge \Lambda_\delta(A) + \Lambda_\delta(B)$. Cho $\delta \to 0$.
2. Với $\frac1n < \delta$, đoạn thẳng được phủ bởi $n$ đoạn độ dài $\frac1n$, nên $\Lambda_\delta \le 1$. Ngược lại, đặt $p(x, y) = x$. Với một tập $U$, $p(U)$ nằm trong một khoảng đóng có độ dài không quá $\operatorname{diam} U$. Vậy một phủ của đoạn thẳng cho một phủ của $[0, 1]$ bằng các khoảng có tổng độ dài không quá $\sum_j \operatorname{diam} U_j$, và tổng này ít nhất là $1$ theo @thm:omeas-interval.
3. Hình vuông chứa các đoạn thẳng $[0, 1] \times \{ \frac in \}$ với $i = 0, \dots, n$, cách nhau $\frac1n$. Theo phần 1 và phần 2, $\Lambda$ của nó ít nhất là $n + 1$, với mọi $n$.
:::
