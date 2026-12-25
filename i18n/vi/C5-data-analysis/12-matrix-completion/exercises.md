---
title: "Bài tập"
source: content/C5-data-analysis/12-matrix-completion/exercises.md
source_hash: "d0a6cd54"
translator: agent
reviewed_by: ""
---

::: exercise exr:mcp-two-by-two {level=1}
Hãy chứng minh rằng mỗi $A \in \mathbb{R}^{2 \times 2}$ có $\lVert A \rVert_*^2 = \lVert A \rVert_F^2 + 2 |\det A|$. Tìm chuẩn hạt nhân của ma trận có các hàng $(1, 2)$ và $(3, 4)$.
:::

::: exercise exr:mcp-threshold {level=1}
Cho $A = \operatorname{diag}(5, 2, 0.5)$. Hãy tìm $\mathcal{D}_1(A)$ và $H_1(A)$, cùng hạng và chuẩn hạt nhân của chúng. Tính giá trị của @eq:mcp-prox với $\lambda = 1$ tại cả hai, và kiểm tra rằng $\mathcal{D}_1(A)$ cho giá trị nhỏ hơn.
:::

::: exercise exr:mcp-degrees {level=1}
Hãy chứng minh rằng mỗi ma trận $n \times p$ hạng $r$ có dạng $A B^{\mathsf T}$ với $A$ cỡ $n \times r$ và $B$ cỡ $p \times r$, cả hai đều có hạng $r$. Chứng minh rằng $A B^{\mathsf T} = A' B'^{\mathsf T}$ với hai cặp như vậy khi và chỉ khi $A' = A R$ và $B' = B R^{-\mathsf T}$ với một ma trận khả nghịch $R$ cỡ $r \times r$. Kết luận rằng các ma trận này có $r (n + p - r)$ số tự do, và tìm con số đó khi $n = p = 200$ và $r = 5$.
:::

::: exercise exr:mcp-unrecoverable {level=2}
Hãy chứng minh @prop:mcp-unrecoverable.
:::

::: exercise exr:mcp-als-ridge {level=2}
Hãy chứng minh @prop:mcp-als-ridge.
:::

::: exercise exr:mcp-trace-subgradient {level=2}
Cho $X = U \Sigma V^{\mathsf T}$ là một SVD rút gọn. Hãy chứng minh bằng bất đẳng thức vết @eq:cond-trace-inequality, và không dùng @thm:mcp-subdifferential, rằng $U V^{\mathsf T}$ là một dưới gradient của chuẩn hạt nhân tại $X$.
:::

::: exercise exr:mcp-psd-trace {level=2}
Hãy chứng minh rằng chuẩn hạt nhân của một ma trận nửa xác định dương là vết của nó, và rằng một ma trận đối xứng có các trị riêng $\lambda_i$ có chuẩn hạt nhân $\sum_i |\lambda_i|$. Chứng minh rằng $|\operatorname{tr} A| \le \lVert A \rVert_*$ với mỗi ma trận vuông $A$. Khi nào đẳng thức xảy ra với một ma trận đối xứng $A$?
:::

::: exercise exr:mcp-norm-chain {level=2}
Cho $A$ có hạng $r \ge 1$. Hãy chứng minh rằng $\lVert A \rVert_2 \le \lVert A \rVert_F \le \lVert A \rVert_* \le \sqrt r \, \lVert A \rVert_F \le r \lVert A \rVert_2$. Những ma trận nào cho đẳng thức trong bất đẳng thức thứ ba?
:::

::: exercise exr:mcp-diagonal-subdifferential {level=3}
Hãy cho một chứng minh thứ hai của @thm:mcp-subdifferential. (a) Cho $\lVert \cdot \rVert$ là một chuẩn trên $\mathbb{R}^d$ với chuẩn đối ngẫu $\lVert \cdot \rVert_D$ của @def:cond-dual-norm. Chứng minh rằng $\partial \lVert x \rVert = \{ g : \lVert g \rVert_D \le 1 , \ \langle g, x \rangle = \lVert x \rVert \}$, và tìm dưới vi phân của chuẩn 1. (b) Cho $\Sigma \in \mathbb{R}^{m \times n}$ là ma trận đường chéo với $\Sigma_{ii} = \sigma_i > 0$ khi $i \le r$ và mọi phần tử khác bằng 0. Chứng minh rằng các dưới gradient của $\lVert \cdot \rVert_*$ tại $\Sigma$ là các ma trận có các khối $I_r$ và $W$ trên đường chéo, các khối không ở những chỗ khác, và $\lVert W \rVert_2 \le 1$. (c) Suy ra định lý từ một SVD đầy đủ $A = \tilde U \Sigma \tilde V^{\mathsf T}$.
:::

::: exercise exr:mcp-balanced {level=3}
Cho $Z \in \mathbb{R}^{m \times n}$ và $k \ge \operatorname{rank} Z$. Hãy chứng minh rằng $\lVert Z \rVert_*$ là giá trị nhỏ nhất của $\lVert U \rVert_F \lVert V \rVert_F$ trên các phân tích nhân tử $Z = U V^{\mathsf T}$ với $k$ cột. Sau đó chứng minh rằng mỗi điểm cực tiểu của @eq:mcp-variational là cân bằng: $U^{\mathsf T} U = V^{\mathsf T} V$. Hãy xét các nhân tử $U (I + t E)$ và $V (I + t E)^{-\mathsf T}$ với $t$ nhỏ.
:::

::: exercise exr:mcp-svt-trace {level=3}
Hãy cho một chứng minh thứ hai của @thm:mcp-svt không dùng @thm:mcp-subdifferential. Chứng minh bằng @eq:cond-trace-inequality rằng @eq:mcp-prox ít nhất bằng $\sum_i \big( \frac12 (\sigma_i(A) - \sigma_i(Z))^2 + \lambda \sigma_i(Z) \big)$, cực tiểu hóa biểu thức này theo các số $\sigma_i(Z) \ge 0$, và kiểm tra rằng $\mathcal{D}_\lambda(A)$ đạt cận đó. Vì sao điểm cực tiểu là duy nhất?
:::

::: exercise exr:mcp-soft-impute-rate {level=3}
Cho $Z^*$ cực tiểu hóa @eq:mcp-objective. Hãy mở rộng @thm:mcp-soft-impute: chứng minh rằng các điểm lặp của soft-impute thỏa mãn $f(Z_K) - f^* \le \lVert Z_0 - Z^* \rVert_F^2 / (2K)$ với $K \ge 1$. Dùng bất đẳng thức $Q_k(Z) \ge Q_k(Z_{k+1}) + \frac12 \lVert Z - Z_{k+1} \rVert_F^2$ trong chứng minh của định lý tại $Z = Z^*$.
:::

::: exercise exr:mcp-certificate {level=4 source=candes2009}
Cho $M$ có hạng $r$ và SVD rút gọn $U \Sigma V^{\mathsf T}$. Cho $T$ là tập các ma trận $U A^{\mathsf T} + B V^{\mathsf T}$, và đặt $P_{T^\perp}(H) = (I - U U^{\mathsf T}) H (I - V V^{\mathsf T})$ và $P_T = I - P_{T^\perp}$. Giả sử rằng (a) ma trận $H \in T$ duy nhất có $P_\Omega(H) = 0$ là $H = 0$, và (b) có một $\Lambda$ với $P_\Omega(\Lambda) = \Lambda$ thỏa mãn $P_T(\Lambda) = U V^{\mathsf T}$ và $\lVert P_{T^\perp}(\Lambda) \rVert_2 < 1$. Hãy chứng minh rằng $M$ là nghiệm duy nhất của @eq:mcp-nuclear-min.
:::

::: exercise exr:mcp-tangent-bound {level=4 source=recht2011}
Cho $M \in \mathbb{R}^{n_1 \times n_2}$ và $T$ như trong @exr:mcp-certificate, với không gian cột $\mathcal{U}$ và không gian hàng $\mathcal{V}$ có độ kết hợp không quá $\mu_0$. Hãy chứng minh rằng $\lVert P_T(e_a e_b^{\mathsf T}) \rVert_F^2 = \alpha + \beta - \alpha \beta$ với $\alpha = \lVert P_{\mathcal U} e_a \rVert^2$ và $\beta = \lVert P_{\mathcal V} e_b \rVert^2$, và kết luận rằng nó không vượt quá $\mu_0 r (n_1 + n_2) / (n_1 n_2)$. Với $\Omega$ theo mô hình Bernoulli với xác suất $q$, chứng minh rằng $\mathbb{E} \, P_T P_\Omega P_T = q P_T$. Giải thích vì sao cận thứ nhất quan trọng cho một chứng minh rằng $q^{-1} P_T P_\Omega P_T$ gần với $P_T$.
:::

::: exercise exr:mcp-fractions {level=2 compute=true}
Hãy hoàn thiện các chữ số từ 30, 50 và 70 phần trăm phần tử của chúng, với các mặt nạ của hạt giống 12 trong @sec:mcp-opening. Dùng soft-impute dọc theo đường đi của @alg:mcp-soft-impute, và ALS với $k = 16$ và $\lambda = \lambda_3$ từ điểm xuất phát của hạt giống 1. In ra sai số tương đối @eq:mcp-test-error trên các phần tử bị ẩn cho cả hai phương pháp và cho các trung bình cột.
:::

::: exercise exr:mcp-phase {level=2 compute=true}
Hãy làm lại @fig:mcp-phase bằng gói `complete`, với các hạng từ 1 đến 6 và các tỉ lệ từ 0.1 đến 0.9, với các hạt giống của @sec:mcp-problem. Tính một lần thử là khôi phục được khi sai số tương đối của toàn bộ ma trận dưới $10^{-3}$. Sau đó làm lại với các ma trận $60 \times 60$ và so sánh các đường biên.
:::

::: exercise exr:mcp-rpca-border {level=2 compute=true}
Hãy chạy `RPCA` trên các ma trận của @fig:mcp-rpca với các hạng từ 1 đến 5 và xác suất một phần tử bị sai từ 0.05 đến 0.3. Ghi lại số vòng, sai số tương đối của $L$ và việc $S$ có cùng giá với $S_0$ hay không.
:::

::: exercise exr:mcp-lean-rank {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng $\operatorname{rank}(X^{\mathsf T} X) = \operatorname{rank} X$ với một ma trận thực $X$. Đây là lý do các trị riêng của $A^{\mathsf T} A$ trong @alg:mcp-svt đếm các giá trị kỳ dị khác không. Mathlib có kết quả này dưới tên `Matrix.rank_transpose_mul_self`.

```lean
import Mathlib

open Matrix

theorem mcp_rank_gram {m n : Type*} [Fintype m] [Fintype n] (X : Matrix m n ℝ) :
    (Xᵀ * X).rank = X.rank := by
  sorry
```
:::

::: lean exr:mcp-lean-rank
:::
