---
title: "Tích của một hàm và một nhân tử"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/04-trid-kss.md
source_hash: "6a7aad55"
translator: agent
reviewed_by: ""
---

Nhiều toán tử trong lý thuyết phổ là tích của một hàm theo $x$ và một hàm của $-\Delta$, chẳng hạn $\mathbf{1}_U e^{t\Delta}$. Thừa số thứ hai là một nhân tử $T_g$ (@def:fpde-multiplier).

Cho $f, g \in L^2(\mathbb{R}^n)$ và $\check g(x) = \int e^{2\pi i x \cdot \xi} g(\xi) \, d\xi$, biến đổi ngược theo nghĩa của @thm:plch-plancherel. Với $u \in L^2(\mathbb{R}^n)$, tích $g \hat u$ khả tích, nên $T_g u(x) = \int e^{2\pi i x \cdot \xi} g(\xi) \hat u(\xi) \, d\xi$ là một hàm bị chặn, và ta đặt $(f(x) T_g) u = f \cdot T_g u$. Theo định lý Plancherel,
$$ T_g u(x) = \int \check g(x - y) \, u(y) \, dy . $$ {#eq:trid-tg-kernel}

::: proposition prop:trid-kss-two (Trường hợp Hilbert-Schmidt)
Cho $f, g \in L^2(\mathbb{R}^n)$. Khi đó $f(x) T_g$ là toán tử tích phân với nhân $f(x) \check g(x - y)$, nó là một toán tử Hilbert-Schmidt, và
$$ \lVert f(x) T_g \rVert_{\mathcal{S}_2} = \lVert f \rVert_2 \, \lVert g \rVert_2 . $$ {#eq:trid-kss-two}
:::

::: proof
Nhân này là @eq:trid-tg-kernel nhân với $f(x)$. Theo định lý Tonelli (@thm:fub-tonelli) và định lý Plancherel, tích phân của bình phương nhân là $\int |f(x)|^2 \lVert \check g \rVert_2^2 \, dx = \lVert f \rVert_2^2 \lVert g \rVert_2^2$. Chứng minh của @thm:cst-hilbert-schmidt-kernel vẫn dùng được trên $L^2(\mathbb{R}^n)$ thay cho $L^2[0, 1]$: một toán tử tích phân với nhân $k \in L^2(\mathbb{R}^n \times \mathbb{R}^n)$ là một toán tử Hilbert-Schmidt với $\lVert T_k \rVert_{HS} = \lVert k \rVert_2$. Cùng với @prop:cst-hs-compact, đây là @eq:trid-kss-two.
:::

Chẳng hạn, $f(x) e^{t\Delta}$ là trường hợp $g = \hat K_t$, nên $\lVert f(x) e^{t\Delta} \rVert_{\mathcal{S}_2}^2 = \lVert f \rVert_2^2 \int e^{-8\pi^2 t |\xi|^2} d\xi = (8\pi t)^{-n/2} \lVert f \rVert_2^2$. Với các $p$ khác, ta chỉ có một cận cho chuẩn.

::: theorem thm:trid-kss (Bất đẳng thức Kato-Seiler-Simon)
Cho $2 \le p < \infty$ và $f, g \in L^p(\mathbb{R}^n)$. Khi đó $f(x) T_g \in \mathcal{S}_p$ và $\lVert f(x) T_g \rVert_{\mathcal{S}_p} \le \lVert f \rVert_p \, \lVert g \rVert_p$. Với $g \notin L^2$, trước hết toán tử $f(x) T_g$ được định nghĩa bởi $u \mapsto f \cdot T_g u$ trên tập trù mật gồm các $u$ có $\hat u$ bị chặn và có giá compact. Khẳng định là nó thác triển được thành một toán tử trong $\mathcal{S}_p$ với cận chuẩn này.
:::

Đây là **bất đẳng thức Kato-Seiler-Simon** [@simon2005, Theorem 4.1]. Tại $p = 2$, nó là @eq:trid-kss-two, và tại $p = \infty$, nó là cận $\lVert f T_g \rVert \le \lVert f \rVert_\infty \lVert g \rVert_\infty$ cho các hàm bị chặn. Chứng minh nối hai đầu mút này bằng phép nội suy phức (N13). Với biến đổi dùng $e^{-ix \cdot \xi}$ của các sách khác, $g(-i\nabla) = T_{g(2\pi \cdot)}$, và hằng số trở thành $(2\pi)^{-n/p}$.

::: check chk:trid-kss
1. Tính $\lVert \mathbf{1}_{[0, 1]}(x) \, T_{\mathbf{1}_{[-1, 1]}} \rVert_{\mathcal{S}_2}$ trên $L^2(\mathbb{R})$, và tìm nhân của toán tử.
2. Với những $p$ nào thì @thm:trid-kss cho $\mathbf{1}_{B}(x) (-\Delta + 1)^{-1}$ thuộc $\mathcal{S}_p$ trên $L^2(\mathbb{R}^3)$, với $B$ là hình cầu đơn vị?
:::
