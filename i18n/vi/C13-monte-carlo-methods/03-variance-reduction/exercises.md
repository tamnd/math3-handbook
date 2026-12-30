---
title: "Bài tập"
source: content/C13-monte-carlo-methods/03-variance-reduction/exercises.md
source_hash: "1ec00db5"
translator: agent
reviewed_by: ""
---

::: exercise exr:vred-exp-antithetic {level=1}
Cho $f(x) = 1/(1 + x)$ trên $[0, 1]$, nên $\theta = \ln 2$. Hãy tìm $\operatorname{Var} f(U)$, $\operatorname{Cov}(f(U), f(1 - U))$ và phương sai của cặp đối nghịch. Hệ số lợi cho mỗi giá trị của $f$ là bao nhiêu?
:::

::: exercise exr:vred-exp-beta {level=1}
Với $f(x) = e^x$ và $h(x) = x$ trên $[0, 1]$, chỉ ra rằng $\beta^* = 6(3 - e)$. Hãy tìm phương sai của một số hạng của $\hat{\theta}_\beta$ với $\beta = 1.5$.
:::

::: exercise exr:vred-two-strata {level=1}
Cho $f(x) = x$ trên $[0, 1]$, với $K$ tầng có độ dài $1/K$ và phân bổ tỉ lệ. Hãy tìm $\operatorname{Var} \hat{\theta}_{\mathrm{str}}$ và hệ số lợi so với lấy mẫu thô.
:::

::: exercise exr:vred-latin-hand {level=1}
Cho $n = 4$, $d = 2$, $V_{ij} = \frac{1}{2}$ với mọi $i, j$, và $(\tau_1(i))_{i=1}^{4} = (2, 0, 3, 1)$, $(\tau_2(i))_{i=1}^{4} = (1, 3, 0, 2)$. Hãy viết ra bốn điểm, và kiểm tra rằng mỗi hàng và mỗi cột chứa một điểm. Hãy tìm giá trị ước lượng của $\int x_1 x_2 \, dx = \frac{1}{4}$.
:::

::: exercise exr:vred-antithetic-worse {level=2}
Cho $f(x) = (x - \frac{1}{2})^2$ trên $[0, 1]$. Chỉ ra rằng cặp đối nghịch có phương sai gấp đôi phương sai của trung bình của hai giá trị độc lập. Sau đó hãy tìm một hàm không đơn điệu mà với nó cặp đối nghịch có phương sai 0.
:::

::: exercise exr:vred-multiple-r2 {level=2}
Cho $\Sigma_h$ khả nghịch và $\sigma^2 > 0$. Chỉ ra rằng giá trị lớn nhất của bình phương hệ số tương quan của $f(X)$ với $a^{\top} h(X)$ trên các $a \ne 0$ là $R^2$, và $a = \beta^*$ đạt giá trị đó.
:::

::: exercise exr:vred-pilot {level=2}
Một lần chạy thử, độc lập với lần chạy chính, cho các số $s_k > 0$ để dùng thay cho các $\sigma_k$. Lần chạy chính dùng $n_k = n p_k s_k/\sum_j p_j s_j$. Chỉ ra rằng phương sai của nó là $\frac{1}{n}(\sum_k p_k s_k)(\sum_k p_k \sigma_k^2/s_k)$. Nếu $\lvert s_k/\sigma_k - 1 \rvert \le \varepsilon < 1$ với mọi $k$, chỉ ra rằng phương sai này không quá $\frac{1 + \varepsilon}{1 - \varepsilon}$ lần phương sai nhỏ nhất của phân bổ Neyman. Khi nào một lần chạy thử với $m$ điểm là đáng giá, so với phân bổ tỉ lệ dùng toàn bộ $n + m$ điểm?
:::

::: exercise exr:vred-post-stratification {level=2}
Rút $X_1, \dots, X_n$ độc lập với phân phối $\pi$, và gọi $N_k$ là số điểm nằm trong $A_k$. Trên biến cố mọi $N_k \ge 1$, đặt $\tilde{\theta} = \sum_k p_k \bar{f}_k$, với $\bar{f}_k$ là trung bình của $f$ trên các điểm nằm trong $A_k$. Chỉ ra rằng khi biết $N_1, \dots, N_K$, ước lượng này không chệch với phương sai $\sum_k p_k^2 \sigma_k^2/N_k$. Gọi $E$ là biến cố mọi $N_j \ge 1$. Dùng bất đẳng thức Jensen và $\mathbb{E}[N_k 1_E] \le n p_k$ để chỉ ra rằng $\mathbb{E}[1/N_k \mid E] \ge \mathbb{P}(E)/(n p_k)$, và so sánh với phân bổ tỉ lệ.
:::

::: exercise exr:vred-max-normals {level=2}
Cho $Z_1, Z_2$ độc lập và có phân phối chuẩn tắc, với mật độ $\varphi$ và hàm phân phối $\Phi$. Chỉ ra rằng $\mathbb{E}[\max(Z_1, Z_2) \mid Z_1] = Z_1 \Phi(Z_1) + \varphi(Z_1)$. Chỉ ra rằng $\operatorname{Var} \max(Z_1, Z_2) = 1 - 2\varphi(0)^2$, và tìm hệ số lợi của việc lấy điều kiện bằng một chương trình.
:::

::: exercise exr:vred-crn-calls {level=2}
Với hai quyền chọn mua của @sec:vred-conditional, chỉ ra rằng $0 \le f - g \le 5e^{-rT}$, và suy ra $\operatorname{Var}(f - g) \le 25 e^{-2rT}/4$. Bao nhiêu cặp với các số độc lập cho cùng sai số như 100 cặp với số ngẫu nhiên chung?
:::

::: exercise exr:vred-cube-sharp {level=2}
Cho $f(x) = x_1$ trên $[0, 1]^d$. Chỉ ra rằng căn sai số bình phương trung bình của $\hat{\theta}_{\mathrm{cube}}$ đúng bằng $n^{-1/2 - 1/d}/\sqrt{12}$. Hãy so sánh nó với cận của @thm:vred-stratified-lipschitz.
:::

::: exercise exr:vred-compute-table {level=2 compute=true}
Dùng `Crude`, `Antithetic`, `Latin` và `ReplicateSE` của examples/C13/varred để lặp lại các hàng cho hàm tích trong $d = 5$ của bảng trong @sec:vred-compare. Lấy $4000$ giá trị ước lượng và các hạt giống do bạn chọn. Các giá trị của bạn có khớp với bảng trong phạm vi ba sai số chuẩn không? Hãy giải thích công thức của `ReplicateSE` cho sai số chuẩn của một phương sai mẫu.
:::

::: exercise exr:vred-dependent-harris {level=3}
Hãy cho một vectơ ngẫu nhiên $(U_1, U_2)$ và các hàm không giảm $f, g$ với $\operatorname{Cov}(f(U), g(U)) < 0$. Bước nào của chứng minh @lem:vred-monotone-correlation không còn đúng? Sau đó chỉ ra rằng bổ đề vẫn đúng nếu $U_2 = \phi(U_1)$ với một hàm Borel $\phi$ không giảm.
:::

::: exercise exr:vred-latin-product {level=3}
Cho $f(x) = x_1 x_2$ và $n \ge 2$. Chỉ ra rằng $\mathbb{E}[X_{11} X_{21}] = c_n = \frac{1}{4} - \frac{n + 1}{12 n^2}$, và

$$ \operatorname{Var} \hat{\theta}_{\mathrm{LHS}} = \frac{7}{144 \, n} + \frac{n - 1}{n} \Big( c_n^2 - \frac{1}{16} \Big) . $$

Chỉ ra rằng $n \operatorname{Var} \hat{\theta}_{\mathrm{LHS}}$ dần tới phương sai $\frac{1}{144}$ của phần còn lại $r$ của @eq:vred-anova.
:::

::: exercise exr:vred-latin-owen-bound {level=3 source=owen1997}
Chứng minh @thm:vred-latin-owen. Đặt $a = n/(n - 1)$, và đặt $S(s, t) = 1$ nếu $s$ và $t$ nằm trong cùng một khoảng $[m/n, (m + 1)/n)$, còn $S(s, t) = 0$ trong trường hợp ngược lại.

1. Chỉ ra rằng $(X_1, X_2)$ có mật độ $\prod_{j=1}^{d} a(1 - S(x_j, y_j))$ trên $[0, 1)^{2d}$.
2. Gọi $P_j g$ là trung bình của $g$ theo $x_j$, và $A_j g$ là trung bình của $g$ trên khoảng chứa $x_j$. Chỉ ra rằng $P_j$, $A_j$ và $Q_j = A_j - P_j$ là các phép chiếu trực giao trên $L^2[0, 1]^d$, giao hoán với nhau khi các chỉ số $j$ khác nhau, và $P_j Q_j = 0$.
3. Chỉ ra rằng $\mathbb{E}[f(X_1) f(X_2)] = \langle f, \prod_j (P_j - Q_j/(n - 1)) f \rangle$.
4. Khai triển tích thành $\sum_{B} (-1/(n - 1))^{\lvert B \rvert} \Pi_B$ với $\Pi_B = \prod_{j \in B} Q_j \prod_{j \notin B} P_j$. Với $\theta = 0$, hãy suy ra $\operatorname{Cov}(f(X_1), f(X_2)) \le \sigma^2/(n - 1)^2$, và hoàn thành chứng minh.
:::

::: exercise exr:vred-lean-total-variance {level=2 lean=true}
Chứng minh trong Lean bước của @prop:vred-conditional: nếu $Y - G$ và $G$ không tương quan, thì $\operatorname{Var} Y = \operatorname{Var}(Y - G) + \operatorname{Var} G$. Với $G = \mathbb{E}[Y \mid \mathcal{G}]$, trong đó $\mathcal{G}$ sinh bởi một phân hoạch hữu hạn, đây là công thức phương sai toàn phần. Dùng `ProbabilityTheory.variance_add` cho $(Y - G) + G$.

```lean
open MeasureTheory ProbabilityTheory in
example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {Y G : Ω → ℝ} (hY : MemLp Y 2 μ) (hG : MemLp G 2 μ) (horth : cov[Y - G, G; μ] = 0) :
    Var[Y; μ] = Var[Y - G; μ] + Var[G; μ] := by
  sorry
```
:::

## Cùng trao đổi

- Với một tích phân mà bạn không biết gì về nó, bạn sẽ thử phương pháp nào của chương này trước tiên, và vì sao?
- Một đồng nghiệp báo cáo hệ số lợi 100 từ một biến điều khiển, đo trên 20 mẫu. Bạn hỏi lại điều gì?
- Vì sao một phương pháp thắng trong một biến lại có thể mất gần hết phần lợi của nó trong mười biến?
- *Dạy lại cho người khác.* Vẽ @fig:vred-strata lên bảng. Giải thích vì sao mẫu phân tầng không để trống ô vuông nào, và vì sao điều này làm sai số nhỏ đi.
- Dự án: Với quyền chọn mua của @sec:vred-control, hãy kết hợp 64 tầng của $u$ với biến điều khiển $e^{-rT} S_T$. Đo hệ số lợi so với từng phương pháp khi dùng riêng.
