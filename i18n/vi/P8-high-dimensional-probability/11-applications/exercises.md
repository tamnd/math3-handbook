---
title: "Bài tập"
source: content/P8-high-dimensional-probability/11-applications/exercises.md
source_hash: "4f93b977"
translator: agent
reviewed_by: ""
---

::: exercise exr:aps-halves {level=1}
Hãy tính hạng hữu hiệu của $\operatorname{diag}(1, \frac12, \frac14, \ldots, 2^{-(n-1)})$. Khi $n \to \infty$, @eq:aps-effective-rank cho cận nào?
:::

::: exercise exr:aps-accuracy {level=1}
Một mẫu gồm $10000$ điểm cho $\Sigma$ với sai số bằng $10$ phần trăm của $\lVert \Sigma \rVert$. Sai số tỉ lệ với $1/\sqrt N$. Số $N$ nào cho sai số $1$ phần trăm?
:::

::: exercise exr:aps-corner {level=1}
Hãy tìm nón giảm của $\lVert \cdot \rVert_1$ tại $(1, 1)$ trong $\mathbb{R}^2$. Những ma trận $1 \times 2$ nào khôi phục được $(1, 1)$?
:::

::: exercise exr:aps-dependent {level=1}
Cho $2s \le n$, và cho $A$ là một ma trận có $2s$ cột phụ thuộc tuyến tính. Hãy chứng tỏ rằng không có phương pháp nào tìm được mọi vectơ $s$-thưa $x$ từ $Ax$. Từ đó hãy suy ra rằng $m \ge 2s$ là điều kiện cần.
:::

::: exercise exr:aps-unknown-mean {level=2}
Cho $X$ có ma trận hiệp phương sai $\Sigma$ và kỳ vọng $\mu$ chưa biết. Đặt $\bar X = \frac1N \sum_i X_i$ và $\hat\Sigma = \frac1N \sum_i (X_i - \bar X)(X_i - \bar X)^{\mathsf T}$.

1. Hãy chứng tỏ rằng $\hat\Sigma = \frac1N \sum_i (X_i - \mu)(X_i - \mu)^{\mathsf T} - (\bar X - \mu)(\bar X - \mu)^{\mathsf T}$.
2. Hãy chứng tỏ rằng ma trận cuối cùng có chuẩn với kỳ vọng không vượt quá $\frac nN \lVert \Sigma \rVert$. Từ đó hãy suy ra rằng @eq:aps-covariance đúng với $\hat\Sigma$ và một hằng số $C$ khác, nếu $X - \mu$ thỏa mãn @eq:aps-relative.
3. Phải thay $\frac1N$ bằng nhân tử nào để kỳ vọng của $\hat\Sigma$ bằng $\Sigma$?
:::

::: exercise exr:aps-kernel {level=2}
Hãy chứng minh @prop:aps-kernel. Đừng quên chứng minh rằng có một nghiệm.
:::

::: exercise exr:aps-supports {level=2}
Cho $A$ là một ma trận $m \times n$ có các phần tử $N(0, 1)$ độc lập và $1 \le s \le n$. Với $u \ge 0$, đặt
$$ \delta = \frac1{\sqrt m} \Big( \sqrt s + \sqrt{2s \log \frac{en}s} + u \Big) . $$
Hãy dùng @thm:gcp-gaussian-matrix để chứng tỏ rằng @eq:aps-isometry đúng với xác suất ít nhất là $1 - 2e^{-u^2/2}$, nếu $\delta \le 1$. Cần bao nhiêu hàng khi $n = 1000$, $s = 30$ và $\delta = \frac16$?
:::

::: exercise exr:aps-few-samples {level=2}
Cho $\Sigma$ khả nghịch, với giá trị riêng nhỏ nhất $\lambda_n > 0$.

1. Hãy chứng tỏ rằng $\Sigma_N$ khả nghịch nếu $\lVert \Sigma_N - \Sigma \rVert < \lambda_n$. Từ đó hãy suy ra rằng muốn có bất đẳng thức này thì phải có $N \ge n$.
2. Hãy chứng tỏ rằng $\lVert \Sigma^{-1/2} \Sigma_N \Sigma^{-1/2} - I \rVert \ge 1$ với mỗi $N < n$ và mỗi mẫu.
:::

::: exercise exr:aps-components {level=2}
Hãy chứng minh @prop:aps-components. Sau đó cho $\Sigma = \operatorname{diag}(1 + \gamma, 1)$ và $S = \operatorname{diag}(1, 1 + \gamma)$. Chuẩn của $S - \Sigma$ là bao nhiêu, và các vectơ riêng thứ nhất cách nhau bao xa?
:::

::: exercise exr:aps-width {level=3}
Cho $1 \le s \le n$ và $\tau = \sqrt{2 \log(n/s)}$.

1. Hãy chứng tỏ rằng $\mathbb{E} (\lvert g_1 \rvert - \tau)_+^2 = \frac{2 e^{-\tau^2/2}}{\sqrt{2\pi}} \int_0^\infty v^2 e^{-\tau v - v^2/2} \, dv$.
2. Hãy chứng tỏ rằng $1 - \frac sn \le \frac{\tau}{\sqrt2}$ và $\tau e^{-\tau v} \le \frac1{ev}$ với $v > 0$.
3. Hãy chứng minh @eq:aps-descent-width.
:::

::: exercise exr:aps-lower {level=3}
Cho $X$ là một vectơ Gauss chuẩn tắc và $L = \lVert \Sigma_N - I \rVert$. Hãy chứng minh @prop:aps-covariance-lower theo các bước sau.

1. Với $n \ge 2$, hãy dùng hướng của $X_1$ để chứng tỏ rằng $\mathbb{E} L \ge \frac{n-1}N$.
2. Với $n \ge 2$, hãy dùng cột thứ nhất của $\Sigma_N - I$ để chứng tỏ rằng $\mathbb{E} L \ge \frac1N a_N a_{n-1} \ge \frac2\pi \sqrt{\frac{n-1}N}$.
3. Với $n = 1$, hãy dùng mômen cấp hai và mômen cấp bốn của $\sum_i (X_i^2 - 1)$ để chứng tỏ rằng $\mathbb{E} L \ge \frac{0.36}{\sqrt N}$.
:::

::: exercise exr:aps-low-rank {level=3}
Cho $X = U \operatorname{diag}(\sigma_k) V^{\mathsf T}$ có hạng $r \ge 1$, như trong @sec:aps-low-rank. Với một ma trận $G$, đặt $G_\perp = (I - UU^{\mathsf T}) G (I - VV^{\mathsf T})$ và $G_1 = G - G_\perp$.

1. Hãy chứng tỏ rằng $\langle UV^{\mathsf T} + W, H \rangle \le 0$ với mọi $H$ trong bao đóng của nón giảm, nếu $\lVert W \rVert \le 1$, $U^{\mathsf T} W = 0$ và $WV = 0$.
2. Cho $G$ có các phần tử $N(0, 1)$ độc lập. Hãy chứng tỏ rằng $G_1$ và $G_\perp$ độc lập và $\mathbb{E} \lVert G_1 \rVert_F^2 = r(n_1 + n_2 - r)$.
3. Hãy lấy $Z = \tau UV^{\mathsf T} + G_\perp$ với $\tau = \lVert G_\perp \rVert$, và chứng minh @eq:aps-low-rank.
:::

::: exercise exr:aps-coupons {level=3}
Cho $X = \sqrt n \, e_J$ như trong @ex:aps-basis, $n \ge 10$ và $N \le \frac12 n \log n$. Hãy chứng tỏ rằng $\mathbb{E} \lVert \Sigma_N - I \rVert \ge 0.6$. Vậy trong @thm:aps-covariance-general, một mẫu có cỡ nhỏ hơn $n \log n$ là không đủ.
:::

::: exercise exr:aps-noise {level=3}
Hãy chứng minh @cor:aps-noise. Hãy dùng tập $V$ trong @eq:aps-long-directions với $\rho = 4 (w(T) + \eta \sqrt m)/a_m$, và dùng @thm:lsi-herbst cho hàm $A \mapsto \min_{v \in V} \lvert Av \rvert$.
:::

::: exercise exr:aps-one-bit {level=3 source=planvershynin2013}
Cho $T \subseteq S^{n-1}$ là một tập compact và $x \in T$. Cho $A_1, \ldots, A_m$ là các vectơ Gauss chuẩn tắc độc lập trong $\mathbb{R}^n$. Ta chỉ thấy các dấu $b_i = \operatorname{sgn} \langle A_i, x \rangle$. Đặt $z = \sqrt{\frac\pi2} \, \frac1m \sum_i b_i A_i$, và cho $\hat x$ là một điểm bất kỳ của $T$ có $\langle z, \hat x \rangle$ lớn nhất.

1. Hãy chứng tỏ rằng $\mathbb{E} z = x$.
2. Hãy chứng tỏ rằng $\lvert \hat x - x \rvert^2 \le 2 \langle z - x, \hat x - x \rangle$.
3. Viết $A_i = \langle A_i, x \rangle x + A_i'$. Hãy chứng tỏ rằng $\frac{1}{\sqrt m} \sum_i b_i A_i'$ là một vectơ Gauss chuẩn tắc trong $x^\perp$.
4. Hãy chứng tỏ rằng giá trị lớn nhất của $\lvert \hat x - x \rvert^2$ trên mọi cách chọn $\hat x$ có kỳ vọng không vượt quá $7 w(T)/\sqrt m$.
:::

::: exercise exr:aps-four-moments {level=4 source=srivastavavershynin2013}
Cho $X$ là một vectơ đẳng hướng với $\mathbb{E} \langle X, x \rangle^4 \le L$ cho mỗi vectơ đơn vị $x$. Hãy chứng tỏ rằng $N \ge 1700 L n$ mẫu là đủ để có $\mathbb{E} \lambda_{\min}(\Sigma_N) \ge \frac12$. Kết quả này không cần cận nào cho độ dài của $X$ và không cần lôgarit.

1. Cho $R > 0$ và $\psi(u) = \min(u^2, R^2)$. Hãy chứng tỏ rằng $\mathbb{E} \psi(\langle X, x \rangle) \ge 1 - L/R^2$, và rằng $\psi$ là $2R$-Lipschitz.
2. Đặt $D = \sup_{\lvert x \rvert = 1} \big( \mathbb{E} \psi(\langle X, x \rangle) - \frac1N \sum_i \psi(\langle X_i, x \rangle) \big)$. Hãy dùng một bản sao độc lập của mẫu để chứng tỏ rằng $\mathbb{E} D \le \frac2N \sqrt{\frac\pi2} \, \mathbb{E} \sup_{\lvert x \rvert = 1} \sum_i g_i \psi(\langle X_i, x \rangle)$, trong đó các $g_i$ có phân phối chuẩn tắc và độc lập với mẫu.
3. Hãy dùng @thm:gcp-sudakov-fernique để bỏ $\psi$, và hoàn thành chứng minh.
:::

::: exercise exr:aps-table {level=2 compute=true}
Lấy $n = 200$ và $s = 5, 10, 20$. Với $m = 10, 20, \ldots, 120$, hãy đếm số lần thành công của @alg:aps-l1 trong $20$ lần chạy. Hãy so sánh số $m$ đầu tiên có ít nhất $10$ lần thành công, và số $m$ đầu tiên có $20$ lần thành công, với $2s \log(n/s) + \frac54 s$.
:::

::: exercise exr:aps-lean-unique {level=2 lean=true}
Hãy chứng minh một nửa của @prop:aps-kernel bằng Lean. Nếu $\lVert x + h \rVert_1 > \lVert x \rVert_1$ với mỗi $h \ne 0$ trong hạt nhân của $A$ thì $x$ là nghiệm duy nhất có chuẩn $\ell^1$ nhỏ nhất.

```lean
example {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (x : Fin n → ℝ)
    (hx : ∀ h : Fin n → ℝ, A.mulVec h = 0 → h ≠ 0 →
      ∑ i, |x i| < ∑ i, |x i + h i|)
    (z : Fin n → ℝ) (hz : A.mulVec z = A.mulVec x) (hne : z ≠ x) :
    ∑ i, |x i| < ∑ i, |z i| := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Hãy vẽ hình cầu $\ell^1$ trong mặt phẳng và giải thích vì sao một đường thẳng qua một đỉnh thường không cắt phần còn lại của hình cầu. Sau đó hãy giải thích có gì thay đổi trong $\mathbb{R}^{100}$.
- **Thảo luận.** Một ngân hàng có lợi suất hằng ngày của $1000$ cổ phiếu trong $500$ ngày. Ngân hàng có thể biết gì về ma trận hiệp phương sai, và kiến thức nào thêm vào sẽ có ích?
- **Dự án.** Trong chương trình, hãy thay các phần tử Gauss của $A$ bằng các dấu ngẫu nhiên, và làm lại @fig:aps-success. Sau đó hãy dùng các hàng lấy từ cơ sở của $\mathbb{R}^n$. Điều gì xảy ra, và vì sao?
