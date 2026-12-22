---
title: Bài tập
source: content/P4-stochastic-processes/01-kolmogorov-extension/exercises.md
source_hash: "eaa41ceb"
translator: agent
reviewed_by: ""
---

::: exercise exr:kext-coin-cylinders {level=1}
Trong $\{0, 1\}^{\mathbb{N}}$, xét các tập trụ $\{\omega : (\omega(1), \ldots, \omega(n)) \in B\}$ với $n \ge 1$ và $B \subseteq \{0, 1\}^n$.

1. Hãy chứng tỏ rằng các tập này tạo thành một đại số.
2. Hãy chứng tỏ rằng $\{\omega : \omega(k) = 1 \text{ với ít nhất một } k\}$ là một hợp đếm được các tập như vậy, nhưng bản thân nó không phải là một tập như vậy. Vậy đại số này không phải là một σ-đại số.
:::

::: exercise exr:kext-coins-consistent {level=1}
Với mỗi $t \in T$, cho $p_t \in [0, 1]$. Với một danh sách $t_1, \ldots, t_k$ gồm các thời điểm phân biệt, cho $\nu_{t_1 \ldots t_k}$ gán cho điểm $x \in \{0, 1\}^k$ khối lượng $\prod_i p_{t_i}^{x_i} (1 - p_{t_i})^{1 - x_i}$. Hãy kiểm tra @eq:kext-permute và @eq:kext-remove một cách trực tiếp.
:::

::: exercise exr:kext-walk-positive {level=1}
Với bước ngẫu nhiên Gauss, hãy chứng tỏ rằng $\mathbb{P}(S_1 > 0, \, S_2 > 0) = \frac38$. Hãy dùng việc $(S_1, S_2 - S_1)$ là một vectơ chuẩn tắc trong mặt phẳng, có phân phối không đổi qua các phép quay.
:::

::: exercise exr:kext-sup-not-measurable {level=1}
Hãy dùng @thm:kext-countable-coordinates để chứng tỏ rằng $\{\omega \in \mathbb{R}^{[0, 1]} : \sup_t \omega(t) \le 1\}$ không thuộc $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$.
:::

::: exercise exr:kext-cylinder-product {level=2}
1. Hãy chứng minh chi tiết phần 2 của @prop:kext-cylinder-product: các trụ đo được của $E^T$ tạo thành một đại số.
2. Hãy chứng tỏ rằng các tập trụ một điểm $\pi_t^{-1}(B)$ không tạo thành một đại số khi $T$ có hai điểm và $\mathcal{E}$ có một tập khác $\varnothing$ và $E$. Họ nào gồm các giao hữu hạn của chúng là một π-hệ sinh ra $\mathcal{E}^{\otimes T}$?
:::

::: exercise exr:kext-gaussian-consistent {level=2}
1. Cho $(X_t)_{t \in T}$ là một quá trình sao cho $(X_t)_{t \in J}$ là một vectơ Gauss với mỗi $J$ hữu hạn. Hãy chứng tỏ rằng $K(s, t) = \operatorname{Cov}(X_s, X_t)$ là nửa xác định dương, và các phân phối hữu hạn chiều là các phân phối $\mathcal{N}(m_J, K_J)$ của @prop:kext-gaussian-consistent với $m(t) = \mathbb{E} X_t$.
2. Hãy chứng tỏ rằng $K(s, t) = \cos(s - t)$ là nửa xác định dương trên $\mathbb{R}$, nhờ quá trình $X_t = Z_1 \cos t + Z_2 \sin t$ với $Z_1, Z_2$ chuẩn tắc độc lập.
:::

::: exercise exr:kext-markov-chain {level=2}
Cho $P$ là hạch trên $\mathbb{N}$ với $P(0, 1) = 1$, và $P(x, x + 1) = p$ và $P(x, x - 1) = 1 - p$ với $x \ge 1$, trong đó $p \in [0, 1]$.

1. Bằng @thm:kext-extension và @ex:kext-markov-family, hãy dựng một dãy $(X_n)$ với các phân phối @eq:kext-markov-fdd cho $\mu = \delta_0$. Ở đây $\mathbb{N}$ với mêtric rời rạc là không gian Ba Lan.
2. Hãy chứng tỏ rằng $\mathbb{P}(X_{n+1} = y \mid X_0, \ldots, X_n) = P(X_n, y)$ hầu chắc chắn.
3. Hãy tìm $\mathbb{P}(X_2 = 0)$ và $\mathbb{P}(X_4 = 0)$.
:::

::: exercise exr:kext-polya {level=2 compute=true}
Cho $(X_n)_{n \ge 0}$ là các lần rút của bình Pólya trong @ex:kext-polya-kernels.

1. Hãy chứng tỏ bằng quy nạp theo $n$ rằng một dãy $n$ lần rút với $k$ lần ra bi đỏ có xác suất $k! \, (n - k)! / (n + 1)!$. Hãy suy ra rằng các lần rút là hoán đổi được.
2. Hãy chứng tỏ rằng số lần rút ra bi đỏ trong $n$ lần rút đầu tiên có phân phối đều trên $\{0, \ldots, n\}$.
3. Theo P3, Chương 11, tỉ lệ bi đỏ hội tụ hầu chắc chắn. Hãy chứng tỏ rằng giới hạn của nó có phân phối đều trên $[0, 1]$.
4. Hãy chạy `PolyaFraction` và `KSUniform` với $10^3$ lần chạy, mỗi lần $10^3$ lần rút, và so sánh khoảng cách Kolmogorov với khoảng cách ứng với $10^4$ lần chạy.
:::

::: exercise exr:kext-not-measurable-sets {level=2}
Hãy dùng @thm:kext-countable-coordinates để chứng tỏ rằng không tập quỹ đạo nào dưới đây thuộc $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$:

1. các quỹ đạo có $\omega(t) = 0$ với một $t$ nào đó;
2. các quỹ đạo tăng;
3. các quỹ đạo bị chặn;
4. các quỹ đạo là hàm Borel theo $t$. Hãy dùng một tập $V \subseteq [0, 1]$ không phải là tập Borel.
:::

::: exercise exr:kext-bridge {level=2}
Cho $(B_t)$ là một chuyển động Brown và $X_t = B_t - t B_1$ với $t \in [0, 1]$.

1. Hãy chứng tỏ rằng $\operatorname{Cov}(X_s, X_t) = \min(s, t) - st$. Hãy suy ra rằng hàm này nửa xác định dương trên $[0, 1]$.
2. Hãy dùng @cor:kext-existence để có một quá trình với các phân phối hữu hạn chiều này, và tìm phương sai của giá trị của nó tại thời điểm $t$. Phương sai lớn nhất ở đâu?
:::

::: exercise exr:kext-ulam {level=3}
Bổ đề Ulam cần một mêtric đầy đủ. Hãy thừa nhận rằng có một tập $V \subseteq [0, 1]$ sao cho cả $V$ và $[0, 1] \setminus V$ đều có độ đo ngoài Lebesgue bằng $1$. Trang bị cho $V$ mêtric của đường thẳng thực và vết của các tập Borel.

1. Hãy chứng tỏ rằng $\mu(B \cap V) = \lambda(B)$, với $B \subseteq [0, 1]$ là tập Borel, là một xác suất xác định tốt trên các tập Borel của $V$.
2. Hãy chứng tỏ rằng $\mu(K) = 0$ với mỗi tập compact $K \subseteq V$. Vậy @lem:kext-ulam sai trên không gian mêtric khả li $V$.
3. Bước nào của chứng minh @lem:kext-ulam không thực hiện được với $V$?
:::

::: exercise exr:kext-extension-from-it {level=3}
Hãy thừa nhận dạng tổng quát của định lý Ionescu-Tulcea trong P3 (@thm:mkv-ionescu-tulcea), dạng không có điều kiện nào trên $E$ [@ionescutulcea1949]. Cho $(\lambda_n)$ là các phân phối trên $\mathbb{R}^{n+1}$ với $\lambda_{n+1}(C \times \mathbb{R}) = \lambda_n(C)$.

1. Cho $(Y_0, \ldots, Y_{n+1})$ có phân phối $\lambda_{n+1}$. Bằng @thm:cexp-regular-exists, hãy tìm một hạch $P_n$ từ $\mathbb{R}^{n+1}$ đến $\mathbb{R}$ sao cho $\lambda_{n+1}$ được cho bởi @eq:kext-it-step.
2. Hãy suy ra @thm:kext-extension với $S = \mathbb{R}$ và $T = \mathbb{N}$.
:::

::: exercise exr:kext-countable-functions {level=3}
1. Cho $f \colon E^T \to \mathbb{R}$ đo được đối với $\mathcal{E}^{\otimes T}$. Hãy chứng tỏ rằng có một tập đếm được $T_0 \subseteq T$ sao cho $f(\omega) = f(\omega')$ mỗi khi $\omega$ và $\omega'$ trùng nhau trên $T_0$. Hãy dùng các tập $\{f < q\}$ với $q$ hữu tỉ.
2. Cho $(X_t)_{t \in [0, 1]}$ là một quá trình mà mọi quỹ đạo đều liên tục. Hãy chứng tỏ rằng $\sup_t X_t$ là một biến ngẫu nhiên, và giải thích vì sao điều này không mâu thuẫn với @exr:kext-sup-not-measurable.
:::

::: exercise exr:kext-uncountable-coins {level=3}
Cho $\mu$ là phân phối của các đồng xu cân đối độc lập $X_t$, $t \in [0, 1]$, trên $\{0, 1\}^{[0, 1]}$.

1. Hãy giải thích vì sao $\mu$ tồn tại.
2. Hãy chứng tỏ rằng $\{\omega : \omega(t) = 1 \text{ với ít nhất một } t\}$ không thuộc σ-đại số tích, và nó chứa một tập của σ-đại số tích có xác suất $1$.
3. Giả sử $(t, \omega) \mapsto X_t(\omega)$ đo được đối với $\mathcal{B}[0, 1] \otimes \mathcal{F}$. Với mỗi khoảng $A \subseteq [0, 1]$, hãy tìm $\mathbb{E}\big[\big(\int_A (X_t - \frac12) \, dt\big)^2\big]$ bằng định lý Fubini. Hãy suy ra rằng hầu hết mọi quỹ đạo có $X_t = \frac12$ với hầu hết $t$, điều này sai. Vậy không quá trình nào như vậy đo được đồng thời.
:::

::: exercise exr:kext-doob1953 {level=4 source=doob1953}
Cuốn sách năm 1953 của Doob dựng một quá trình từ các phân phối hữu hạn chiều của nó. Hãy tìm chỗ đó, và ghi lại giả thiết mà ông đặt lên không gian trạng thái. Sau đó hãy chứng tỏ rằng cần có một giả thiết nào đó. Hãy thừa nhận rằng $[0, 1]$ là hợp rời của các tập $V_1, V_2, \ldots$ có độ đo ngoài Lebesgue $\lambda^*(V_k) = 1$. Đặt $A_n = \bigcup_{k \ge n} V_k$, với vết của các tập Borel.

1. Hãy chứng tỏ rằng $P_n(B \cap A_n) = \lambda(B)$, với $B \subseteq [0, 1]$ là tập Borel, là một xác suất xác định tốt trên $A_n$.
2. Cho $\mu_n$ là ảnh của $P_n$ qua $x \mapsto (x, \ldots, x)$ trong $A_1 \times \cdots \times A_n$. Hãy chứng tỏ rằng các $\mu_n$ tương thích.
3. Hãy chứng tỏ rằng không có xác suất nào trên $\prod_n A_n$ có các ảnh $\mu_n$. Hãy dùng các biến cố $\{\omega_1 = \cdots = \omega_n\}$.

Ở đây các không gian $A_n$ khác nhau, trong khi @def:kext-projective-family chỉ có một $E$. Định nghĩa đó và @thm:kext-extension chuyển sang được cho tích của các không gian Ba Lan khác nhau, với cùng chứng minh.
:::

::: exercise exr:kext-daniell1919 {level=4 source=daniell1919}
Bài báo năm 1919 của Daniell dựng một tích phân trong một không gian vô hạn chiều từ các tích phân trong các không gian hữu hạn chiều. Hãy đọc cách ông làm, và so sánh với @eq:kext-mu0. Sau đó hãy chứng minh @thm:kext-extension cho một không gian mêtric compact $S$ và $T = \mathbb{N}$ bằng tích phân của các hàm:

1. Hãy chứng tỏ rằng $S^{\mathbb{N}}$ là một không gian mêtric compact.
2. Gọi $\mathcal{C}$ là tập các hàm $g \circ \pi_J$ với $J$ hữu hạn và $g \in C(S^J)$. Bằng @thm:sw-stone-weierstrass, hãy chứng tỏ rằng $\mathcal{C}$ trù mật trong $C(S^{\mathbb{N}})$.
3. Hãy chứng tỏ rằng $\Lambda(g \circ \pi_J) = \int g \, d\mu_J$ xác định tốt, dương và tuyến tính trên $\mathcal{C}$, với $\lvert \Lambda f \rvert \le \lVert f \rVert_\infty$. Hãy mở rộng nó lên $C(S^{\mathbb{N}})$, và áp dụng @thm:rmk-riesz.
:::

::: exercise exr:kext-brownian-grid {level=2 compute=true}
Hãy dùng `CovMatrix`, `Cholesky` và `GaussianSample` với hiệp phương sai $\min(s, t)$ tại $1000$ thời điểm $k / 1000$.

1. Hãy kiểm tra rằng mỗi phần tử của nhân tử $L$ nằm trên hoặc dưới đường chéo đều bằng $\sqrt{1/1000}$.
2. Hãy lấy mẫu $2000$ vectơ với hạt giống $1$, và tính phương sai mẫu của mỗi số gia trong $1000$ số gia. Hãy so sánh trung bình, giá trị nhỏ nhất và giá trị lớn nhất của chúng với $\frac{1}{1000}$.
3. Hãy giải thích độ phân tán ở câu 2 bằng phân phối của phương sai mẫu của $2000$ giá trị chuẩn.
:::

::: exercise exr:kext-lean-unique {level=2 lean=true}
Mathlib chứng minh rằng một độ đo hữu hạn trên một tích được xác định bởi các ảnh của nó trên các tích con hữu hạn, dưới tên `MeasureTheory.IsProjectiveLimit.unique`. Hãy chứng minh dạng của @prop:kext-fdd-determine cho một xác suất $\mu$.

```lean
open MeasureTheory

example {ι : Type*} {α : ι → Type*} [∀ i, MeasurableSpace (α i)]
    (μ ν : Measure (∀ i, α i)) [IsProbabilityMeasure μ]
    (h : ∀ I : Finset ι, μ.map I.restrict = ν.map I.restrict) : μ = ν := by
  sorry
```
:::
