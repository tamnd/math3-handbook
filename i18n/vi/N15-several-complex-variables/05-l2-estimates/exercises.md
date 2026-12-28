---
title: "Bài tập"
source: content/N15-several-complex-variables/05-l2-estimates/exercises.md
source_hash: "b458c9e4"
translator: agent
reviewed_by: ""
---

::: exercise exr:dbar-gauss-adjoint {level=1}
Cho $\varphi = \lvert z \rvert^2$ trên $\mathbb{C}$.

1. Tính $- \delta \alpha$ với $\alpha = z^k \bar z^m$, trong đó $k, m \ge 0$ là các số nguyên.
2. Kiểm tra @eq:dbar-parts-one với $\alpha = \bar z$ và $v = \bar z^2$.
:::

::: exercise exr:dbar-bar-form {level=1}
Cho $f = \bar z \, d\bar z$ trên $\mathbb{C}$ và $\varphi = t \lvert z \rvert^2$ với $t > 0$. Tìm nghiệm có chuẩn nhỏ nhất và hai vế của @eq:dbar-one-bound. Vì sao thương của hai vế không phụ thuộc vào $t$?
:::

::: exercise exr:dbar-monomials {level=1}
Cho $\varphi = \lvert z \rvert^2$ trên $\mathbb{C}$ và $k \ge 0$.

1. Tìm nghiệm có chuẩn nhỏ nhất của $\bar\partial u = \bar z^k \, d\bar z$ và chuẩn của nghiệm đó. So sánh chuẩn này với cận.
2. Làm tương tự với $\bar\partial u = z^k \, d\bar z$. Chỉ ra rằng @eq:dbar-one-bound là một đẳng thức.
:::

::: exercise exr:dbar-log-levi {level=1}
Cho $n = 1$ và $\varphi = \log(1 + \lvert z \rvert^2)$. Tìm $\lvert f \rvert_\varphi^2$ và viết ra điều mà @thm:dbar-one-variable khẳng định trên $\mathbb{C}$. Tính hai vế với $f = (1 + \lvert z \rvert^2)^{-2}$ và $u = \bar z / (1 + \lvert z \rvert^2)$.
:::

::: exercise exr:dbar-derivative-domains {level=2}
Gọi $H^1$ là tập tất cả các hàm $u(x) = c + \int_0^x h(t) \, dt$ trên $[0, 1]$ với $c \in \mathbb{C}$ và $h \in L^2(0, 1)$, và đặt $u' = h$. Gọi $H^1_0$ là tập tất cả các $u \in H^1$ thỏa mãn $u(0) = u(1) = 0$. Trong $L^2(0, 1)$, đặt $A u = u'$ trên $\operatorname{dom} A = H^1$, và gọi $A_0$ là toán tử cho bởi cùng công thức trên $H^1_0$. Chỉ ra rằng $A_0^* = - \frac{d}{dx}$ trên $H^1$ và $A^* = - \frac{d}{dx}$ trên $H^1_0$. So sánh kết quả này với @ex:dbar-boundary-condition.
:::

::: exercise exr:dbar-double-adjoint {level=2}
Cho $T \colon H_1 \to H_2$ là một toán tử đóng và xác định trù mật. Chỉ ra rằng $\operatorname{dom} T^*$ trù mật trong $H_2$ và $T^{**} = T$.
:::

::: exercise exr:dbar-range-not-closed {level=2}
Cho $T$ là toán tử bị chặn trên $\ell^2$ thỏa mãn $T e_k = \frac1k e_k$ với $k \ge 1$. Chỉ ra rằng ảnh của $T$ trù mật và không đóng. Với $g = \sum_k \frac1k e_k$, chỉ ra theo hai cách rằng $T u = g$ không có nghiệm: bằng tọa độ, và bằng @eq:dbar-dual-bound.
:::

::: exercise exr:dbar-parts {level=2}
1. Chứng minh cả hai công thức của @eq:dbar-parts.
2. Cho $\Omega = \mathbb{C}^n$ và $\varphi = \lvert z \rvert^2$. Chỉ ra rằng hai công thức đó đúng với mọi đa thức $v$ và $w$ theo $z_j$ và $\bar z_j$.
:::

::: exercise exr:dbar-zero-origin {level=2}
Cho $f \in C^\infty(\mathbb{C})$ thỏa mãn $I = \int_{\mathbb{C}} \lvert f \rvert^2 \lvert z \rvert^{-2} e^{-\lvert z \rvert^2} \, d\lambda < \infty$. Dùng @thm:dbar-one-variable, và không dùng @thm:dbar-singular, để tìm một nghiệm trơn của $\bar\partial u = f$ trên $\mathbb{C}$ thỏa mãn $u(0) = 0$ và $\int_{\mathbb{C}} \lvert u \rvert^2 \lvert z \rvert^{-2} e^{-\lvert z \rvert^2} \, d\lambda \le I$.
:::

::: exercise exr:dbar-poincare {level=2}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập con mở của một hình cầu bán kính $R$, và cho $\alpha \in C^2(\Omega)$ có giá compact. Chỉ ra rằng
$$ \int_\Omega \lvert \alpha \rvert^2 \, d\lambda \le \frac{e R^2}{n} \int_\Omega \lvert \bar\partial \alpha \rvert^2 \, d\lambda . $$
Gợi ý: dùng trọng $- t \lvert z - a \rvert^2$, có dạng Levi âm.
:::

::: exercise exr:dbar-strip {level=2}
Cho $D$ là một tập con mở của dải $\{ \lvert \operatorname{Im} z \rvert < 1 \}$ và $f \in L^2(D)$. Chỉ ra rằng $\bar\partial u = f$ có một nghiệm thỏa mãn $\int_D \lvert u \rvert^2 d\lambda \le 2 e \int_D \lvert f \rvert^2 d\lambda$. Từ các trọng $t \lvert z \rvert^2$, ta được thừa số nào cho hình chữ nhật $\{ \lvert \operatorname{Re} z \rvert < L, \ \lvert \operatorname{Im} z \rvert < 1 \}$?
:::

::: exercise exr:dbar-ball {level=2}
Tìm nghiệm có chuẩn nhỏ nhất của $\bar\partial u = d\bar z_1$ trên hình cầu $B_n$ với trọng 0, và tính chuẩn của nghiệm đó.
:::

::: exercise exr:dbar-compute {level=2 compute=true}
1. Viết một chương trình tìm giá trị nhỏ nhất của cận @eq:dbar-disc-bound.
2. Với $f = \sum_{j=0}^m a_j \lvert z \rvert^{2j}$ trên $\Delta$, tìm nghiệm có chuẩn nhỏ nhất đối với trọng 0. Tính thương lớn nhất $\int_\Delta \lvert u \rvert^2 / \int_\Delta \lvert f \rvert^2$ trên tất cả các $a$, với $m = 0, 1, \ldots, 4$. So sánh thương này với phần 1.
:::

::: exercise exr:dbar-bounded {level=2}
Cho $\Omega \subset \mathbb{C}^n$ là một tập mở giả lồi bị chặn có đường kính $R$, và cho $f \in L^2_{(0,q)}(\Omega, 0)$ thỏa mãn $\bar\partial f = 0$. Chỉ ra rằng tồn tại một nghiệm của $\bar\partial u = f$ thỏa mãn $\int_\Omega \lvert u \rvert^2 d\lambda \le \frac{e R^2}{q} \int_\Omega \lvert f \rvert^2 d\lambda$.
:::

::: exercise exr:dbar-exact-q {level=3}
Cho $f$ và $u$ như trong @ex:dbar-sharp-q, và cho $T$ là toán tử ứng với các trọng đều bằng $\varphi = \lvert z \rvert^2$ trên $\mathbb{C}^n$.

1. Chỉ ra rằng công thức của $T^*$ cho ta $T^* f = q u$.
2. Cho $v \in L^2_{(0,q-1)}(\mathbb{C}^n, \varphi)$ là một nghiệm của $\bar\partial v = f$. Dùng các hàm cắt để chỉ ra rằng $(f, f)_\varphi = (q u, v)_\varphi$.
3. Suy ra rằng $\lVert v \rVert_\varphi^2 \ge \frac{\pi^n}{q}$, và đẳng thức chỉ xảy ra khi $v = u$.
:::

::: exercise exr:dbar-entire-value {level=3}
Cho $\varphi \in \operatorname{PSH}(\mathbb{C}^n)$, và giả sử $e^{-\varphi}$ khả tích trên một lân cận của $a$. Chỉ ra rằng tồn tại một hàm nguyên $F$ thỏa mãn $F(a) = 1$ và
$$ \int_{\mathbb{C}^n} \lvert F \rvert^2 e^{-\varphi} \, (1 + \lvert z \rvert^2)^{-n-2} \, d\lambda < \infty . $$
:::

::: exercise exr:dbar-donnelly-fefferman {level=4}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở giả lồi và $\varphi \in C^\infty(\Omega)$ là một hàm đa điều hòa dưới. Cho $\psi \in C^\infty(\Omega)$ là một hàm thực có dạng Levi xác định dương và thỏa mãn $\lvert \bar\partial \psi \rvert_\psi \le 1$ trên $\Omega$. Donnelly và Fefferman phát hiện rằng khi đó có thể bỏ thừa số $e^{-\psi}$ ra khỏi đánh giá [@donnellyfefferman1983]. Chứng minh dạng sau đây của định lý của họ: nếu $\bar\partial f = 0$ và $\int_\Omega \lvert f \rvert_\psi^2 e^{-\varphi} d\lambda < \infty$, thì tồn tại $u$ sao cho $\bar\partial u = f$ và
$$ \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le 4 \int_\Omega \lvert f \rvert_\psi^2 \, e^{-\varphi} \, d\lambda . $$
Ý tưởng của các bước lấy từ [@berndtssoncharpentier2000].

1. Chỉ ra rằng $\psi = - \log(1 - \lvert z \rvert^2)$ trên $\Delta$ thỏa mãn giả thiết. Định lý nói gì khi $\varphi = 0$?
2. Giả sử $\psi$ bị chặn và $0 < t < 2$. Gọi $u$ là nghiệm có chuẩn nhỏ nhất đối với trọng $\varphi + t\psi$. Chỉ ra rằng $v = u e^{t \psi}$ là nghiệm có chuẩn nhỏ nhất của $\bar\partial v = e^{t\psi} (f + t u \, \bar\partial \psi)$ đối với trọng $\varphi + 2t\psi$.
3. Áp dụng @thm:dbar-hormander cho $v$ và chọn $t = \frac12$.
4. Bỏ giả thiết $\psi$ bị chặn.
:::

::: exercise exr:dbar-lean {level=2 lean=true}
Chứng minh @lem:dbar-functional trong Lean cho các toán tử bị chặn. Trong Mathlib, `adjoint T` là $T^*$, và `inner ℂ g f` tuyến tính theo `f`. Các định lý `Submodule.exists_add_mem_mem_orthogonal` và `exists_extension_norm_eq` giúp ích cho hai bước.

```lean
import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Analysis.InnerProductSpace.Projection.Basic
import Mathlib.Analysis.Normed.Module.HahnBanach

open ContinuousLinearMap InnerProductSpace

variable {H₁ H₂ H₃ : Type*}
  [NormedAddCommGroup H₁] [InnerProductSpace ℂ H₁] [CompleteSpace H₁]
  [NormedAddCommGroup H₂] [InnerProductSpace ℂ H₂] [CompleteSpace H₂]
  [NormedAddCommGroup H₃] [InnerProductSpace ℂ H₃]

theorem exists_solution (T : H₁ →L[ℂ] H₂) (S : H₂ →L[ℂ] H₃) (hST : ∀ u, S (T u) = 0)
    {g : H₂} (hg : S g = 0) {C : ℝ} (hC : 0 ≤ C)
    (h : ∀ f, S f = 0 → ‖inner ℂ g f‖ ≤ C * ‖adjoint T f‖) :
    ∃ u, T u = g ∧ ‖u‖ ≤ C := by
  sorry
```
:::

## Cùng trao đổi

- Chứng minh của định lý Hörmander cho ta một nghiệm mà không cho công thức nào của nghiệm đó. Ta được gì và mất gì, nếu so sánh chứng minh này với biến đổi Cauchy?
- Một người bạn nói: “Một hàm trọng $\varphi$ lớn hơn làm cho vế trái của đánh giá nhỏ hơn, nên ta có thể chọn hàm này thật lớn.” Điều gì xảy ra với vế phải, và dạng Levi có vai trò gì?
- Trong chứng minh, các trọng tăng nhanh ở gần biên. Sau đó, bước nào loại bỏ sự tăng này, và tính giả lồi được dùng đến ở chỗ nào?
