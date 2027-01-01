---
title: "Bài tập"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/exercises.md
source_hash: "fd86122e"
translator: agent
reviewed_by: ""
---

::: exercise exr:mhgs-symmetric-alpha {level=1}
Cho $q(x, y) = q(y, x)$. Chỉ ra rằng $\alpha(x, y) = \min(1, \pi(y)/\pi(x))$ ở mọi nơi $\pi(x) q(x, y) > 0$, và rằng $\alpha(x, y) = 1$ hoặc $\alpha(y, x) = 1$ nếu thêm vào đó $\pi(y) > 0$. Trên $\mathbb{Z}$, cho $\pi(x) = (1 - \theta) \theta^x$ với $x \ge 0$ và $\pi(x) = 0$ với $x < 0$, với $0 < \theta < 1$, và đề xuất $x \pm 1$, mỗi điểm với xác suất $1/2$. Tìm hạch tại $x = 0$ và tại $x \ge 1$.
:::

::: exercise exr:mhgs-three-states {level=1}
Trên $\{0, 1, 2\}$, cho $\pi = (1, 1, 2)/4$, và đề xuất mỗi điểm trong hai điểm còn lại với xác suất $1/2$. Viết hạch Metropolis $P$, kiểm tra cân bằng chi tiết tại mỗi cặp, và tính $\mathbb{P}(X_2 = 0 \mid X_0 = 0)$.
:::

::: exercise exr:mhgs-bivariate-conditional {level=1}
Cho $(X, Y)$ có phân phối chuẩn với các kỳ vọng $0$, các phương sai $\sigma_1^2, \sigma_2^2 > 0$ và hệ số tương quan $\rho \in (-1, 1)$. Bằng cách đưa về bình phương đầy đủ, chỉ ra rằng $X$ khi biết $Y = y$ có phân phối $\mathcal{N}(\rho \sigma_1 y / \sigma_2, \sigma_1^2 (1 - \rho^2))$. Kiểm tra @eq:mhgs-gibbs-normal.
:::

::: exercise exr:mhgs-independence-rejection {level=1}
Cho $\pi(x) = 2x$ trên $(0, 1)$ và cho $q$ là mật độ đều trên $(0, 1)$. Tính $r(x)$ cho bộ lấy mẫu độc lập. Tìm $M = \sup w$, và đưa ra cận của @thm:gssc-doeblin.
:::

::: exercise exr:mhgs-barker {level=2}
Chỉ ra rằng $\pi(x) q(x, y) a_B(x, y)$ đối xứng với quy tắc Barker @eq:mhgs-barker, nên $P_{a_B}$ khả nghịch. Chỉ ra rằng $\alpha/2 \le a_B \le \alpha$ ở những nơi $\pi(x) q(x, y) > 0$, và suy ra $\sigma^2(f, P_{a_B}) \ge \sigma^2(f, P)$ trên một tập hữu hạn với $P$ tối giản.
:::

::: exercise exr:mhgs-scan-not-reversible {level=2}
Trên $E = \{0, 1\}^2$, cho $\pi(0, 0) = 1/2$ và $\pi = 1/6$ tại ba điểm còn lại. Tính phép quét tuần tự $K = K_1 K_2$, phép quét cập nhật tọa độ thứ nhất rồi đến tọa độ thứ hai. Chỉ ra rằng $\pi K = \pi$ nhưng $K$ không khả nghịch.
:::

::: exercise exr:mhgs-palindrome {level=2}
Cho $R_1, \ldots, R_m$ là các hạch Markov trên $E$, mỗi hạch khả nghịch đối với $\pi$. Chỉ ra rằng $R_1 \cdots R_m R_m \cdots R_1$ khả nghịch đối với $\pi$. Gợi ý: một hạch $R$ khả nghịch khi và chỉ khi $\langle \varphi, R\psi \rangle_\pi = \langle R\varphi, \psi \rangle_\pi$ với mọi hàm đo được bị chặn $\varphi, \psi$. Với các hạch Gibbs, hãy chỉ ra $K_d K_d = K_d$.
:::

::: exercise exr:mhgs-da-mixture {level=2}
Cho $Y \in \{0, 1\}$ với $\mathbb{P}(Y = 1) = 1/2$, và khi biết $Y$, cho $X \sim \mathcal{N}((2Y - 1)\mu, 1)$ với $\mu > 0$. Viết hạch bổ sung dữ liệu cho hỗn hợp $\pi_X$. Cho $a$ là xác suất để một lượt quét từ $Y = 0$ kết thúc với $Y = 1$. Chỉ ra rằng $\Phi(-\mu) \le a \le 2\Phi(-\mu)$. Gợi ý: $\frac12 \min(1, e^t) \le (1 + e^{-t})^{-1} \le \min(1, e^t)$, và đẳng thức trong chứng minh của @prop:mhgs-gaussian-acceptance.
:::

::: exercise exr:mhgs-slice-bimodal {level=2}
Cho $f = \mathbf{1}_{(-3, -1)} + \mathbf{1}_{(1, 3)}$. (a) Chỉ ra rằng bộ lấy mẫu lát cắt chính xác chuyển sang khoảng kia với xác suất $1/2$ ở mỗi bước. (b) Chỉ ra rằng bộ lấy mẫu lát cắt với mở rộng dần và thu hẹp, với $w = 1$ và $m$ bất kỳ, không bao giờ rời $(1, 3)$ khi xuất phát trong $(1, 3)$. (c) Chỉ ra rằng với $w = 3$, nó có thể rời khỏi đó.
:::

::: exercise exr:mhgs-gibbs-variance {level=2}
Với xích biên $X_{k+1} = \rho^2 X_k + \sqrt{1 - \rho^4} \, \zeta_{k+1}$ của @sec:mhgs-data-augmentation, kiểm tra rằng $g(x) = x/(1 - \rho^2)$ là nghiệm của $g - Pg = x$, và rằng $2 \langle x, g \rangle_\pi - \langle x, x \rangle_\pi$ bằng giá trị $(1 + \rho^2)/(1 - \rho^2)$ của @eq:mhgs-gibbs-variance.
:::

::: exercise exr:mhgs-two-state-peskun {level=2}
Cho $E = \{0, 1\}$ và $\pi = (p, 1 - p)$ với $0 < p \le 1/2$. Chỉ ra rằng mọi hạch $\pi$-khả nghịch đều có $P(0, 1) = a$ và $P(1, 0) = pa/(1 - p)$ với $0 \le a \le 1$. Tính $\sigma^2(\mathbf{1}_{\{1\}}, P)$ bằng @lem:mhgs-variance-formula, và chỉ ra rằng nó nhỏ nhất khi $a = 1$, tức là với hạch Metropolis.
:::

::: exercise exr:mhgs-acceptance-compute {level=2 compute=true}
Chạy Metropolis bước ngẫu nhiên trên $\mathcal{N}(0, I_d)$ với bước $\ell / \sqrt{d}$ từ một lần rút từ $\pi$, với $d = 10, 100, 1000$ và $\ell = 1, 2.38, 4$. So sánh các tỉ lệ chấp nhận với bảng của @sec:mhgs-scaling, và so sánh $d$ nhân với trung bình bình phương bước nhảy của tọa độ thứ nhất với $\ell^2 a_d(\ell)$.
:::

::: exercise exr:mhgs-rwm-gap {level=3}
Cho $\pi$ là mật độ đều trên $(-3, -1) \cup (1, 3)$ và $g$ là mật độ đều trên $(-\delta, \delta)$. Chỉ ra rằng với $\delta \le 2$, Metropolis bước ngẫu nhiên từ $x \in (1, 3)$ ở lại trong $(1, 3)$ mãi mãi, nên nó không $\pi$-tối giản và có nhiều hơn một phân phối bất biến. Chỉ ra rằng với $\delta > 2$, nó là $\pi$-tối giản.
:::

::: exercise exr:mhgs-two-block-spectrum {level=3}
Cho $P$ là một hạch bổ sung dữ liệu. Chỉ ra rằng $0 \le \langle \varphi, P\varphi \rangle_{\pi_X} \le \langle \varphi, \varphi \rangle_{\pi_X}$, và suy ra rằng phổ của $P$ trên $L^2(\pi_X)$ nằm trong $[0, 1]$.
:::

::: exercise exr:mhgs-tierney-peskun {level=4 source=tierney1998}
Đây là chứng minh của Tierney cho thứ tự Peskun trên một không gian tổng quát [@tierney1998, Lemma 3 and Theorem 4]. Cho $P_1 \succeq P_2$ là $\pi$-khả nghịch, và cho $f \in L^2(\pi)$ với $\pi(f) = 0$. (a) Chỉ ra rằng $\langle f, (P_2 - P_1) f \rangle_\pi \ge 0$. (b) Với $0 \le \lambda < 1$ và một hạch $\pi$-khả nghịch $H$, cho $v_\lambda(f, H) = \langle f, (I + \lambda H)(I - \lambda H)^{-1} f \rangle_\pi$. Chỉ ra rằng $v_\lambda(f, P_1) \le v_\lambda(f, P_2)$. (c) Chấp nhận rằng $v(f, H) = \lim_{\lambda \uparrow 1} v_\lambda(f, H)$ trong $[0, \infty]$, điều mà Tierney suy ra từ định lý phổ. Kết luận rằng $v(f, P_1) \le v(f, P_2)$.
:::

::: exercise exr:mhgs-lean-detailed-balance {level=2 lean=true}
Cho $Q$ là một ma trận đối xứng trên một tập hữu hạn với $Q \ge 0$, và cho $\pi > 0$. Ma trận Metropolis $M$ có các phần tử ngoài đường chéo $Q(i, j) \min(\pi_i, \pi_j)/\pi_i$. Chỉ ra trên giấy rằng $D_\pi M$ đối xứng, trong đó $D_\pi$ là ma trận đường chéo của $\pi$. Sau đó chứng minh điều này trong Lean.

```lean
open Matrix

noncomputable def metropolis {n : Type*} [Fintype n] [DecidableEq n]
    (Q : Matrix n n ℝ) (π : n → ℝ) : Matrix n n ℝ :=
  Matrix.of fun i j =>
    if i = j then 1 - ∑ k ∈ Finset.univ.erase i, Q i k * min (π i) (π k) / π i
    else Q i j * min (π i) (π j) / π i

example {n : Type*} [Fintype n] [DecidableEq n] (Q : Matrix n n ℝ) (hQ : Qᵀ = Q)
    (π : n → ℝ) (hπ : ∀ i, 0 < π i) :
    (diagonal π * metropolis Q π)ᵀ = diagonal π * metropolis Q π := by
  sorry
```
:::

## Cùng trao đổi

- Một xích với tỉ lệ chấp nhận $0.99$ và một xích với tỉ lệ $0.01$ đều có thể kém. Mỗi xích lãng phí điều gì?
- Định lý Peskun nói rằng di chuyển thường xuyên hơn không bao giờ làm hại một xích khả nghịch. Bạn có thể nghĩ ra một xích không khả nghịch mà với nó điều này sai không?
