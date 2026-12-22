---
title: "Mọi đạo hàm cấp hai từ Laplacian"
source: content/N13-harmonic-analysis/04-singular-integrals/01-hcz-opening.md
source_hash: "c16d6b4d"
translator: agent
reviewed_by: ""
---

Cho $u \in \mathcal{S}(\mathbb{R}^n)$. Theo @prop:fpde-laplacian-multiplier, các biến đổi của $\Delta u$ và $\partial_i \partial_j u$ là $-4\pi^2 |\xi|^2 \hat u$ và $-4\pi^2 \xi_i \xi_j \hat u$. Vậy ta có thể đi từ hàm này sang hàm kia mà không cần $u$:
$$ \widehat{\partial_i \partial_j u}(\xi) = \frac{\xi_i \xi_j}{|\xi|^2} \, \widehat{\Delta u}(\xi) \qquad (\xi \ne 0) . $$ {#eq:hcz-second-symbol}
Thương $\xi_i \xi_j / |\xi|^2$ có giá trị tuyệt đối không quá $1$. Theo định lý Plancherel,
$$ \lVert \partial_i \partial_j u \rVert_2 \le \lVert \Delta u \rVert_2 . $$ {#eq:hcz-second-l2}
Gọi $T_{ij}$ là toán tử trên $L^2(\mathbb{R}^n)$ với [[fourier-multiplier|nhân tử]] $\xi_i \xi_j / |\xi|^2$. Khi đó @eq:hcz-question hỏi xem $T_{ij}$ có bị chặn theo chuẩn của $L^p$ không. Định lý Plancherel không nói gì về chuẩn này, nên ta xem xét nhân.

Trong mặt phẳng, cho $f \in \mathcal{S}(\mathbb{R}^2)$. Hàm $N(x) = \frac{1}{2\pi} \log |x|$ thỏa mãn $\Delta (N * f) = f$ (N9 chứng minh điều này trong Chương 4 của nó). Nếu ta chuyển cả hai đạo hàm của $\partial_1 \partial_2 (N * f)$ sang $N$, thì về mặt hình thức ta được tích chập của $f$ với
$$ \partial_1 \partial_2 N(x) = - \frac1\pi \cdot \frac{x_1 x_2}{|x|^4} . $$ {#eq:hcz-mixed-kernel}
Mục 4.5 chứng minh rằng $T_{12}$ có nhân này. Trong @fig:hcz-kernel ta vẽ nhân không kèm thừa số $-\frac1\pi$.

::: figure fig:hcz-kernel {fig=n13-hcz-kernel width=0.72}
Nhân $K(x) = \frac{x_1 x_2}{|x|^4}$ trong mặt phẳng, dương trong các góc phần tư màu xanh và âm trong các góc màu đỏ. Màu thay đổi ở các độ cao $\pm\frac14, \pm1, \pm4, \pm16$. Các đường của cùng một độ cao có cùng hình dạng, vì $K(rx) = r^{-2} K(x)$. Trên mỗi đường tròn quanh $0$ trung bình của $K$ là $0$.
:::

Độ lớn của một nhân như vậy là $|x|^{-n}$, và đây là độ lớn xấu nhất. Theo tọa độ cực,
$$ \int_{r < |x| < R} \frac{dx}{|x|^n} = n \omega_n \log \frac Rr , $$ {#eq:hcz-log}
và biểu thức này không có giới hạn khi $r \to 0$, cũng không có giới hạn khi $R \to \infty$. Vậy nhân không khả tích ở gần $0$, không khả tích ở xa $0$, và bất đẳng thức Young không cho cận nào. Tích phân $\int K(x - y) f(y) \, dy$ thậm chí không hội tụ tuyệt đối tại các điểm có $f(x) \ne 0$. Nếu có một cận, thì nó phải đến từ dấu của $K$.

::: example ex:hcz-no-cancellation (Một nhân không đổi dấu)
Trên đường thẳng cho $K(x) = \frac{1}{|x|}$ và $f = 1_{[0, 1]}$. Với $\varepsilon < x < 1 - \varepsilon$ phần của tích phân trên $|x - y| > \varepsilon$ là
$$ \int_{|x - y| > \varepsilon} \frac{f(y)}{|x - y|} \, dy = \log \frac x\varepsilon + \log \frac{1 - x}{\varepsilon} = \log \frac{x (1 - x)}{\varepsilon^2} . $$
Khi $\varepsilon \to 0$ biểu thức này tăng tới $\infty$ tại mỗi điểm của khối, và chuẩn của nó trong mỗi $L^p$ cũng vậy. Nhân $\frac1x$ có cùng độ lớn. Ở đó hai lôgarit được trừ cho nhau, và giới hạn $\log \frac{x}{1 - x}$ hữu hạn.
:::

Chứng minh có ba bước. Trên $L^2$ biến đổi Fourier quyết định, như trong @eq:hcz-second-l2 (Mục 4.4). Trên $L^1$ không có cận mạnh nào đúng. Một cận yếu suy ra từ cận trên $L^2$, vì mỗi $f$ là tổng của một hàm trong $L^2$ và các phần nhỏ có tích phân $0$ (Mục 4.2 và 4.3). Với $1 < p < 2$ ta nội suy, và với $p > 2$ ta dùng tính đối ngẫu.

::: check chk:hcz-opening
1. Chứng minh rằng với $i \ne j$ hằng số trong @eq:hcz-second-l2 có thể thay bằng $\frac12$.
2. Dùng $u(x) = v(x_1) w(x_2)$ để chứng minh rằng $\lVert \partial_1^2 u \rVert_2 \le C \lVert \Delta u \rVert_2$ sai với mỗi $C < 1$ trong mặt phẳng.
3. Những lũy thừa $|x|^{-a}$ nào trên $\mathbb{R}^n$ thỏa mãn $k(rx) = r^{-n} k(x)$? Những lũy thừa nào khả tích ở gần $0$, và những lũy thừa nào khả tích ở xa $0$?
:::
