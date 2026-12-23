---
title: Quá trình chính tắc
source: content/P4-stochastic-processes/01-kolmogorov-extension/05-kext-canonical.md
source_hash: "d77dba09"
translator: agent
reviewed_by: ""
---

Định lý mở rộng cho một xác suất trên các quỹ đạo. Khi đó chính các quỹ đạo tạo thành một quá trình.

::: definition def:kext-canonical-process (Quá trình chính tắc)
Cho $S$ là một không gian Ba Lan, $T$ là một tập khác rỗng, $(\mu_J)$ là một họ xạ ảnh các phân phối trên các không gian $S^J$, và $\mu$ là xác suất của @thm:kext-extension. Trên không gian xác suất $(S^T, \mathcal{B}(S)^{\otimes T}, \mu)$, đặt $X_t(\omega) = \omega(t)$. Quá trình $(X_t)_{t \in T}$ là **quá trình chính tắc** của họ đó.
:::

::: lean def:kext-canonical-process
:::

Vậy điểm mẫu $\omega$ chính là quỹ đạo, và tọa độ $X_t = \pi_t$ đọc ra giá trị của nó tại thời điểm $t$. @fig:kext-canonical vẽ các ánh xạ tọa độ.

::: figure fig:kext-canonical {fig=p4-kext-canonical width=1.0 panels=2}
Quá trình chính tắc của họ Gauss với hiệp phương sai $\min(s, t)$, từ hạt giống numpy $4$. (a) Ba điểm $\omega$ của $\mathbb{R}^{[0, 4]}$, được vẽ thành các quỹ đạo, và các giá trị $X_2(\omega) = \omega(2)$ của chúng trên đường thẳng đứng $t = 2$. (b) Biểu đồ tần suất của $X_2$ trên $2000$ quỹ đạo, cùng hàm mật độ của $\mathcal{N}(0, 2)$.
:::

::: corollary cor:kext-existence (Các quá trình với các phân phối hữu hạn chiều cho trước)
Cho $S$ là một không gian Ba Lan, $T$ là một tập khác rỗng và $(\mu_J)$ là một họ xạ ảnh các phân phối trên các không gian $S^J$. Khi đó có một quá trình với tập chỉ số $T$, không gian trạng thái $S$ và các phân phối hữu hạn chiều $\mu_J$. Nói riêng:

1. với các phân phối $\nu_t$ trên $S$, $t \in T$, có các phần tử ngẫu nhiên độc lập $X_t$ với các phân phối $\nu_t$;
2. với mỗi $m \colon T \to \mathbb{R}$ và mỗi hàm nửa xác định dương $K$ trên $T \times T$, có một quá trình Gauss với kỳ vọng $m$ và hiệp phương sai $K$;
3. với một hạch Markov $P$ và một phân phối $\mu$ trên $S$, có một dãy $(X_n)_{n \ge 0}$ với các phân phối @eq:kext-markov-fdd.
:::

::: proof
Với quá trình chính tắc, $(X_t)_{t \in J} = \pi_J$, nên phân phối của nó là $\mu \circ \pi_J^{-1} = \mu_J$ theo @eq:kext-extension. Ba trường hợp là các họ của @ex:kext-products, @prop:kext-gaussian-consistent và @ex:kext-markov-family.
:::

::: lean cor:kext-existence
:::

Phần 1 đúng với mọi tập chỉ số, chẳng hạn với một đồng xu tại mỗi điểm của $[0, 1]$ (@exr:kext-uncountable-coins). Phần 2 với $m = 0$ và $K(s, t) = \min(s, t)$ trên $[0, \infty)$ cho một quá trình có các phân phối hữu hạn chiều của chuyển động Brown (@def:brown-brownian). @sec:kext-countable cho thấy nó không nói gì về tính liên tục của các quỹ đạo. Phần 3 cho một dãy có đúng các phân phối cần có, và @sec:kext-ionescu chứng tỏ rằng đó là một xích Markov với hạch $P$.

## Một mô hình cho mỗi phân phối

::: proposition prop:kext-unique (Quá trình chính tắc là một mô hình của mỗi quá trình)
Cho $Y$ là một quá trình trên $(\Omega, \mathcal{F}, \mathbb{P})$ với không gian trạng thái $S$ và các phân phối hữu hạn chiều $(\mu_J)$, và cho $\mu$ là xác suất của @thm:kext-extension. Khi đó:

1. ta có $\mu_Y = \mu$, nên $\mathbb{P}(Y \in A) = \mu(A)$ với mỗi $A \in \mathcal{B}(S)^{\otimes T}$;
2. ta có $\mathbb{E}\, \Phi(Y) = \int_{S^T} \Phi \, d\mu$ với mỗi hàm đo được $\Phi \colon S^T \to [0, \infty]$, và với mỗi hàm đo được bị chặn $\Phi$.
:::

::: proof
Các quá trình $Y$ và $X$ có cùng các phân phối hữu hạn chiều, nên $\mu_Y = \mu_X = \mu$ theo @prop:kext-fdd-determine. Phần 2 là công thức đổi biến @thm:pexp-change-variables cho phần tử ngẫu nhiên $Y$ của $S^T$.
:::

::: lean prop:kext-unique
:::

Tính duy nhất trong @thm:kext-extension đúng với mọi không gian đo được $E$ thay cho $S$, với cùng chứng minh. Mathlib có dạng này dưới tên `MeasureTheory.IsProjectiveLimit.unique`, cho các độ đo hữu hạn trên một tích các không gian đo được. @exr:kext-lean-unique dùng nó.

Xích chính tắc của @def:mkv-canonical, là quá trình chính tắc của họ Markov với $T = \mathbb{N}$, và phân phối $\mathbb{P}_\mu$ của nó là xác suất của @thm:kext-extension cho họ này. Một mệnh đề về phân phối của một xích, chẳng hạn xác suất chạm một tập, là một mệnh đề về $\mathbb{P}_\mu$. Vậy nó đúng với mọi xích có cùng hạch và cùng phân phối ban đầu, trên một không gian xác suất bất kỳ.

::: check chk:kext-canonical
1. Với quá trình chính tắc của các đồng xu cân đối độc lập trên $\mathbb{N}$, hãy viết $\{X_1 = X_2\}$ thành một tập quỹ đạo, và tìm xác suất của nó.
2. Cho $Y$ là bước ngẫu nhiên Gauss, và $\Phi(\omega) = \max(\omega(1), \omega(2), \omega(3))$. Vì sao $\mathbb{E}\, \Phi(Y)$ chỉ phụ thuộc vào $\mu_{\{1, 2, 3\}}$?
3. Vì sao định nghĩa của quá trình chính tắc cần một họ xạ ảnh?
:::
