---
title: Bài tập
source: content/G3-curves-and-surfaces/01-space-curves/exercises.md
source_hash: "5677e135"
translator: agent
reviewed_by: ""
---

::: exercise exr:scv-three-curves {level=1}
Tìm độ cong và độ xoắn của mỗi đường cong bằng @thm:scv-any-parameter.

1. $(3t - t^3, \, 3t^2, \, 3t + t^3)$.
2. $(e^t, \, e^{-t}, \, \sqrt{2}\,t)$.
3. $(\cosh t, \, \sinh t, \, t)$.

Những đường nào trong ba đường cong này là đường đinh ốc tổng quát?
:::

::: exercise exr:scv-twisted-cubic-planes {level=1}
Tìm phương trình của mặt phẳng mật tiếp, mặt phẳng pháp và mặt phẳng trực đạc của đường bậc ba xoắn $(t, t^2, t^3)$ tại $t = 1$.
:::

::: exercise exr:scv-rigid-matrix {level=1}
1. Tìm phép dời hình thuận mang gốc tọa độ đến $(1, 2, 3)$ và mang cơ sở chính tắc $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ thành hệ khung $\mathbf{T} = \mathbf{e}_2$, $\mathbf{N} = \mathbf{e}_3$, $\mathbf{B} = \mathbf{e}_1$.
2. Cho $F_1$ và $F_2$ là các ma trận có các hàng là hai hệ khung trực chuẩn thuận, tại các điểm $\mathbf{p}_1$ và $\mathbf{p}_2$. Chứng tỏ rằng $M(\mathbf{x}) = F_2^{\mathsf T}F_1(\mathbf{x} - \mathbf{p}_1) + \mathbf{p}_2$ là phép dời hình duy nhất mang điểm và hệ khung thứ nhất thành điểm và hệ khung thứ hai, và nó là phép dời hình thuận.
:::

::: exercise exr:scv-evolute-parabola {level=1}
Chứng tỏ rằng đường túc bế của parabol $y = x^2/2$ là $(-t^3, \, 1 + 3t^2/2)$, và viết nó dưới dạng đồ thị $y = 1 + \tfrac{3}{2}\lvert x \rvert^{2/3}$. Nó không chính quy tại đâu?
:::

::: exercise exr:scv-planar-det {level=2}
1. Cho $\boldsymbol{\gamma}$ là một đường cong thuộc lớp $C^3$ trên một khoảng với $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \ne \mathbf{0}$ và $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}''') = 0$ ở mọi nơi. Chứng tỏ rằng $\boldsymbol{\gamma}$ nằm trong một mặt phẳng.
2. Cho $\boldsymbol{\gamma}(t) = (t, e^{-1/t^2}, 0)$ với $t > 0$, $\boldsymbol{\gamma}(t) = (t, 0, e^{-1/t^2})$ với $t < 0$ và $\boldsymbol{\gamma}(0) = \mathbf{0}$. Chứng tỏ rằng $\boldsymbol{\gamma}$ chính quy và thuộc lớp $C^\infty$, rằng định thức bằng $0$ ở mọi nơi, và rằng $\boldsymbol{\gamma}$ không nằm trong một mặt phẳng.
:::

::: exercise exr:scv-cone-helix {level=2}
Tìm độ cong và độ xoắn của đường đinh ốc nón $(t\cos t, \, t\sin t, \, t)$, nằm trên mặt nón $x^2 + y^2 = z^2$. Nó có phải là một đường đinh ốc tổng quát không?
:::

::: exercise exr:scv-log-spiral {level=2}
Tìm đường cong phẳng tốc độ đơn vị với $\kappa(s) = 1/s$ với $s > 0$, điểm $\boldsymbol{\beta}(1) = \tfrac{1}{2}(1, -1)$ và $\mathbf{T}(1) = (1, 0)$. Chứng tỏ rằng nó là một đường xoắn ốc lôgarit $r = a e^{\varphi}$ trong tọa độ cực.
:::

::: exercise exr:scv-sphere-curvature {level=2}
Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị với $\kappa > 0$ trên mặt cầu bán kính $r$. Chứng tỏ rằng $\kappa \ge 1/r$ tại mọi điểm, và đẳng thức xảy ra tại mọi điểm đúng khi đường cong là một đường tròn lớn.
:::

::: exercise exr:scv-exp-skew {level=2}
Cho $K$ là một ma trận thực $3 \times 3$ với $K^{\mathsf T} = -K$. Chứng tỏ rằng $\exp(K)$ trực giao với định thức $1$. Chứng tỏ rằng $F(s) = \exp((s - s_0)K)F_0$ là nghiệm của $F' = KF$ với $F(s_0) = F_0$, và dùng nó để viết hệ khung của đường đinh ốc trong @cor:scv-helix-unique dưới dạng đóng.
:::

::: exercise exr:scv-cylinder {level=3}
Cho $\boldsymbol{\beta}$ là một đường đinh ốc tổng quát tốc độ đơn vị với $\mathbf{T} \cdot \mathbf{u} = \cos\theta$, $0 < \theta < \pi$. Cho $\boldsymbol{\beta}_\perp = \boldsymbol{\beta} - (\boldsymbol{\beta} \cdot \mathbf{u})\mathbf{u}$ là hình chiếu của nó lên mặt phẳng trực giao với $\mathbf{u}$. Chứng tỏ rằng $\boldsymbol{\beta}_\perp$ có tốc độ $\sin\theta$ và độ cong $\kappa/\sin^2\theta$. Suy ra rằng một đường đinh ốc tổng quát nằm trên mặt trụ dựng trên một đường cong phẳng, và nó là một đường đinh ốc tròn khi $\kappa$ là hằng.
:::

::: exercise exr:scv-osculating-sphere {level=3}
Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị với $\kappa > 0$ và $\tau(s_0) \ne 0$, và đặt $f(s) = \lVert \boldsymbol{\beta}(s) - \mathbf{c} \rVert^2$. Chứng tỏ rằng $f'(s_0) = f''(s_0) = f'''(s_0) = 0$ khi và chỉ khi $\mathbf{c} = \boldsymbol{\beta}(s_0) + \rho\mathbf{N} + \rho'\sigma\mathbf{B}$ tại $s_0$. Mặt cầu này là mặt cầu mật tiếp tại $s_0$.
:::

::: exercise exr:scv-bertrand {level=3}
Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị với $\kappa > 0$ và $\tau \ne 0$.

1. Chứng tỏ rằng $\boldsymbol{\beta}$ là một đường cong Bertrand khi và chỉ khi có các hằng số $a \ne 0$ và $b$ với $a\kappa + b\tau = 1$. Chứng tỏ rằng đường cong bạn là $\boldsymbol{\beta} + a\mathbf{N}$ và góc giữa các tiếp tuyến tại các điểm tương ứng là hằng.
2. Chứng tỏ rằng một đường đinh ốc tròn có vô số đường cong bạn Bertrand.
:::

::: exercise exr:scv-unique-direct {level=3}
Chứng minh phần 2 của @thm:scv-fundamental mà không dùng @thm:scv-linear-ode. Cho hai đường cong có cùng $\kappa$ và $\tau$ và cùng hệ khung tại $s_0$, và đặt $f = \mathbf{T}_1 \cdot \mathbf{T}_2 + \mathbf{N}_1 \cdot \mathbf{N}_2 + \mathbf{B}_1 \cdot \mathbf{B}_2$. Chứng tỏ rằng $f' = 0$, và suy ra rằng các hệ khung trùng nhau.
:::

::: exercise exr:scv-rebuild-compute {level=2 compute=true}
Đường cong $(\cosh t, \sinh t, t)$ có độ dài cung $s = \sqrt{2}\sinh t$ tính từ $t = 0$, và $\kappa(s) = \tau(s) = 1/(2 + s^2)$. Dùng hàm `Rebuild` của `examples/G3/frenet` để dựng lại nó trên $[0, 5]$ từ điểm và hệ khung của nó tại $t = 0$, với $n = 25$, $50$ và $100$ bước. So sánh điểm cuối với điểm chính xác và ước lượng bậc của phương pháp.
:::

::: exercise exr:scv-lean {level=2 lean=true}
Trong Mathlib, `u ⬝ᵥ v` là tích vô hướng của các vectơ `Fin 3 → ℝ`, và `u ⨯₃ v` là tích có hướng của chúng. Hãy hoàn thành chứng minh rằng trùng pháp tuyến $\mathbf{T} \times \mathbf{N}$ của một cặp trực chuẩn là một vectơ đơn vị trực giao với cả hai.

```lean
open Matrix

example (T N : Fin 3 → ℝ) (hT : T ⬝ᵥ T = 1) (hN : N ⬝ᵥ N = 1) (hTN : T ⬝ᵥ N = 0) :
    (T ⨯₃ N) ⬝ᵥ T = 0 ∧ (T ⨯₃ N) ⬝ᵥ N = 0 ∧ (T ⨯₃ N) ⬝ᵥ (T ⨯₃ N) = 1 := by
  sorry
```

Hằng đẳng thức nào của cuốn A1 cho phần thứ ba?
:::

::: lean exr:scv-lean
:::

::: exercise exr:scv-frenet-paper {level=4 source=frenet1852}
Đọc bài báo năm 1852 của Frenet [@frenet1852]. Ông dùng côsin của các góc mà tiếp tuyến, pháp tuyến chính và trục của mặt phẳng mật tiếp tạo với các trục tọa độ. Ông cũng dùng góc tiếp liên $\omega$ và góc xoắn $u$ của một phần tử cung. Tìm các công thức của ông cho vi phân của các côsin của pháp tuyến chính, và viết chúng theo ký hiệu của @eq:cur-frenet. Ông ghi công hệ thức nào cho Lancret, và hệ thức đó nói gì về $\mathbf{N}'$?
:::

::: exercise exr:scv-serret-paper {level=4 source=serret1851}
Đọc bài báo năm 1851 của Serret [@serret1851]. Tìm các công thức của ông cho $d\cos\alpha$, $d\cos\lambda$ và $d\cos\xi$, trong đó $\alpha$, $\xi$ và $\lambda$ là các góc của tiếp tuyến, pháp tuyến chính và trục của mặt phẳng mật tiếp với một trục tọa độ. Viết chúng theo ký hiệu của @eq:cur-frenet, và so sánh dấu của độ xoắn của ông với dấu của chúng ta. Ông đã gửi một số kết quả này đến đâu đầu tiên?
:::

::: exercise exr:scv-bertrand-paper {level=4 source=bertrand1850}
Đọc tiểu luận năm 1850 của Bertrand [@bertrand1850]. Ông chia các mặt kẻ thành bốn lớp theo số đường cong mà các pháp tuyến chính của chúng nằm trên mặt đó. Những mặt nào tạo thành lớp có vô số đường cong? Tìm hệ thức tuyến tính của ông giữa hai bán kính cong, và so sánh nó với $a\kappa + b\tau = 1$ của @exr:scv-bertrand. Ông thu được gì khi hằng số của ông bằng $0$?
:::
