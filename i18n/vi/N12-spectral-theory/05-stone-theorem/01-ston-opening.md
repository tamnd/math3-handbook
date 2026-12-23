---
title: "Nhiệt và sóng trên đường thẳng"
source: content/N12-spectral-theory/05-stone-theorem/01-ston-opening.md
source_hash: "cb3f136d"
translator: agent
reviewed_by: ""
---

Cho $H = -\Delta$ trên $H^2(\mathbb{R}^n)$. Phương trình nhiệt $u_t = \Delta u$ và phương trình Schrödinger tự do $u_t = i \Delta u$ được giải bằng các nhân tử $e^{-4\pi^2 t |\xi|^2}$ và $e^{-4\pi^2 i t |\xi|^2}$ (@thm:fpde-heat, @thm:fpde-schrodinger). Theo @prop:spub-laplacian, $f(H) = \mathcal{F}^{-1} M_{f(4\pi^2 |\xi|^2)} \mathcal{F}$ với mọi hàm Borel $f$, nên
$$ e^{-tH} = \mathcal{F}^{-1} M_{e^{-4\pi^2 t |\xi|^2}} \mathcal{F} \quad (t \ge 0) , \qquad e^{-itH} = \mathcal{F}^{-1} M_{e^{-4\pi^2 i t |\xi|^2}} \mathcal{F} \quad (t \in \mathbb{R}) . $$ {#eq:ston-free-groups}
Các toán tử $U(t) = e^{-itH}$ là unita, vì các nhân tử của chúng có môđun $1$, và $U(s) U(t) = U(s + t)$. Với $u \in L^2(\mathbb{R}^n)$, định lý hội tụ bị trội (@thm:mct-dominated) và định lý Plancherel (@thm:plch-plancherel) cho $\lVert U(t) u - u \rVert^2 = \int |e^{-4\pi^2 i t |\xi|^2} - 1|^2 |\hat u(\xi)|^2 \, d\xi \to 0$ khi $t \to 0$.

::: example ex:ston-free-gaussian (Nhóm Schrödinger tự do tác động lên một hàm Gauss)
Cho $n = 1$ và $u(x) = e^{-\pi x^2}$, nên $\hat u(\xi) = e^{-\pi \xi^2}$ theo @thm:ftr-gaussian. Biến đổi của $U(t) u$ là $e^{-\pi (1 + 4\pi i t) \xi^2}$. Công thức của @thm:ftr-gaussian đúng cho $e^{-\pi a x^2}$ với $\operatorname{Re} a > 0$, do tính giải tích theo $a$, nên
$$ U(t) u (x) = (1 + 4\pi i t)^{-1/2} \exp ( -\frac{\pi x^2}{1 + 4\pi i t} ) , \qquad |U(t) u (x)|^2 = \frac{1}{\sqrt{1 + 16\pi^2 t^2}} \exp ( -\frac{2\pi x^2}{1 + 16\pi^2 t^2} ) , $$ {#eq:ston-free-gaussian}
với nhánh của căn bậc hai nhận giá trị dương tại $t = 0$. Độ rộng tăng như $(1 + 16\pi^2 t^2)^{1/2}$, trong khi tích phân vẫn bằng $1/\sqrt 2$ (@fig:ston-opening).
:::

Vậy các nhân tử của N8 cho một nhóm unita $U(t)$ liên tục mạnh, và $-\Delta$ được khôi phục từ nhóm đó: với $u \in H^2(\mathbb{R}^n)$, $(U(t) u - u)/t$ có biến đổi $(e^{-4\pi^2 i t |\xi|^2} - 1) \hat u / t$, hội tụ tới $-4\pi^2 i |\xi|^2 \hat u$ trong $L^2$ theo định lý hội tụ bị trội, nên $(U(t) u - u)/t \to -i H u$. Những họ unita nào là $e^{itA}$ với một toán tử tự liên hợp $A$, và tìm $A$ như thế nào? @sec:ston-stone trả lời câu hỏi này, sau khi @sec:ston-calculus mở rộng phép tính hàm.

::: check chk:ston-opening
1. Dùng @eq:ston-free-gaussian để tìm thời điểm $t > 0$ mà tại đó đỉnh $|U(t) u (0)|^2$ bằng một nửa giá trị của nó tại $t = 0$.
2. Chứng minh rằng $e^{-tH}$ với $t > 0$ không phải là unita, bằng cách tìm $\lVert e^{-tH} u \rVert$ với $u = e^{-\pi x^2}$.
:::
