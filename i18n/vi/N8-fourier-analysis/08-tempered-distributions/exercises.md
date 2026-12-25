---
title: "Bài tập"
source: content/N8-fourier-analysis/08-tempered-distributions/exercises.md
source_hash: "94361a2d"
translator: agent
reviewed_by: ""
---

::: exercise exr:tdis-delta-pairs {level=1}
Cho $a > 0$. Tìm biến đổi của $\frac12(\delta_a + \delta_{-a})$, $\delta_a - \delta_{-a}$ và $\delta_a'$ trên $\mathbb{R}$.
:::

::: exercise exr:tdis-square {level=1}
Tìm biến đổi của $(x - 1)^2$ trên $\mathbb{R}$. Kiểm tra nó trên hàm thử $e^{-\pi x^2}$.
:::

::: exercise exr:tdis-sign {level=1}
Chứng tỏ từ định nghĩa rằng $|x|' = \operatorname{sgn}$ và $|x|'' = 2\delta$ trong $\mathcal{S}'(\mathbb{R})$. Suy ra rằng biến đổi $U$ của $|x|$ thỏa mãn $\xi^2 U = -\frac{1}{2\pi^2}$.
:::

::: exercise exr:tdis-not-tempered {level=2}
1. Chứng tỏ rằng $e^x \cos(e^x)$ xác định một phân bố ôn hòa trên $\mathbb{R}$, dưới dạng đạo hàm của một hàm bị chặn.
2. Chứng tỏ rằng $\sum_{k \ge 1} k^5 \delta_k$ là ôn hòa, và phân bố $\sum_{k \ge 1} e^k \delta_k$ thì không.
:::

::: exercise exr:tdis-cos {level=2}
Cho $a > 0$. Tìm biến đổi của $\cos 2\pi a x$, $\cos^2 2\pi a x$ và $\operatorname{sgn}(x) \cos 2\pi a x$ trên $\mathbb{R}$.
:::

::: exercise exr:tdis-pv {level=2}
Tìm biến đổi của $\operatorname{pv} \frac1x$ mà không dùng hàm dấu. Với $0 < \varepsilon < R$, viết $\int_{\varepsilon \le |x| \le R} \frac{\hat \varphi(x)}{x} \, dx$ dưới dạng $\int m_{\varepsilon, R}(\xi) \varphi(\xi) \, d\xi$, và dùng tích phân Dirichlet (@prop:res-dirichlet-integral).
:::

::: exercise exr:tdis-delta-h {level=2}
Với những $s$ nào thì $\delta^{(m)}$, $m \ge 0$, và $\operatorname{pv} \frac1x$ nằm trong $H^s(\mathbb{R})$? Chứng tỏ rằng $\operatorname{sgn}$ không nằm trong $H^s(\mathbb{R})$ nào.
:::

::: exercise exr:tdis-division {level=2}
1. Cho $T \in \mathcal{S}'(\mathbb{R})$ với $xT = 0$. Chứng tỏ rằng $T = c \, \delta$ với một hằng số $c$.
2. Tìm mọi $T \in \mathcal{S}'(\mathbb{R})$ với $xT = 1$. Những nghiệm nào trong số đó là lẻ?
3. Suy ra biến đổi của $\operatorname{sgn}$ từ $\operatorname{sgn}' = 2\delta$.
:::

::: exercise exr:tdis-chirp {level=2}
Với $\operatorname{Re} z > 0$, biến đổi của $e^{-\pi z x^2}$ là $z^{-1/2} e^{-\pi \xi^2 / z}$, với căn có phần thực dương. Chứng minh điều này từ trường hợp $z > 0$, và cho $z \to -i$ để chứng tỏ rằng biến đổi của $e^{i\pi x^2}$ là $e^{i\pi/4} e^{-i\pi \xi^2}$.
:::

::: exercise exr:tdis-isomorphism {level=3}
1. Cho $T \in \mathcal{S}'(\mathbb{R}^n)$. Tìm các hàm $f_j \in C_c^\infty(\mathbb{R}^n)$ với $f_j \to T$ trong $\mathcal{S}'(\mathbb{R}^n)$.
2. Chứng tỏ rằng $T \mapsto \hat T$ là ánh xạ liên tục yếu-sao duy nhất từ $\mathcal{S}'(\mathbb{R}^n)$ vào chính nó được cho bởi tích phân trên $C_c^\infty(\mathbb{R}^n)$.
:::

::: exercise exr:tdis-l2-restriction {level=3}
Đưa ra một chứng minh thứ hai của @thm:tdis-l2-restriction, dùng @thm:plch-schwartz nhưng không dùng @thm:plch-plancherel. Trước hết chứng tỏ rằng $T \in \mathcal{S}'(\mathbb{R}^n)$ là một hàm $f \in L^2(\mathbb{R}^n)$ khi và chỉ khi $|T(\varphi)| \le C \lVert \varphi \rVert_2$ với mọi $\varphi \in \mathcal{S}(\mathbb{R}^n)$, và $C$ nhỏ nhất là $\lVert f \rVert_2$.
:::

::: exercise exr:tdis-comb {level=3}
Chứng minh rằng $\hat \delta_{\mathbb{Z}} = \delta_{\mathbb{Z}}$ mà không dùng công thức tổng Poisson.

1. Cho $T \in \mathcal{S}'(\mathbb{R})$ với $T(\cdot - 1) = T$ và $e^{2\pi i x} T = T$. Chứng tỏ rằng $T = c \, \delta_{\mathbb{Z}}$.
2. Chứng tỏ rằng $\hat \delta_{\mathbb{Z}}$ có cả hai tính chất, và tìm $c$ bằng một hàm Gauss.
:::

::: exercise exr:tdis-sobolev-embedding {level=3}
1. Cho $0 < \sigma < 1$ và $s = \frac n2 + \sigma$. Chứng tỏ rằng $|f(x) - f(y)| \le C |x - y|^\sigma \lVert f \rVert_{H^s}$ với $f \in H^s(\mathbb{R}^n)$.
2. Cho $\hat T(\xi) = \frac{(1 + |\xi|^2)^{-n/2}}{\log(2 + |\xi|^2)}$. Chứng tỏ rằng $T \in H^{n/2}(\mathbb{R}^n)$, và $T$ không phải là một hàm bị chặn.
:::

::: exercise exr:tdis-liouville {level=3}
Cho $T \in \mathcal{S}'(\mathbb{R}^n)$ với $\Delta T = 0$. Chứng tỏ rằng $T$ là một đa thức. Suy ra rằng một hàm điều hòa bị chặn trên $\mathbb{R}^n$ là hằng.
:::

::: exercise exr:tdis-schwartz-structure {level=4 source=schwartz1950}
Chứng minh @thm:tdis-structure trên $\mathbb{R}$. Cho $|T(\varphi)| \le C q_N(\varphi)$.

1. Chứng tỏ rằng $|T(\varphi)| \le C' \sum_{j \le N + 1} \int (1 + |x|)^N |\varphi^{(j)}(x)| \, dx$.
2. Suy ra rằng $T = \sum_{j \le N + 1} g_j^{(j)}$ với các $g_j$ đo được và $|g_j(x)| \le C''(1 + |x|)^N$.
3. Viết $T$ dưới dạng một đạo hàm của một hàm liên tục có độ tăng đa thức.
:::

::: exercise exr:tdis-bochner {level=4 source=bochner1932}
Bochner đã cho các hàm có độ tăng đa thức những biến đổi trước khi có các phân bố. Cho $\int_{\mathbb{R}} \frac{|f(x)|}{1 + x^2} \, dx < \infty$ và
$$ E(\xi) = \int_{\mathbb{R}} f(x) \, \frac{e^{-2\pi i x \xi} - \ell(x, \xi)}{(-2\pi i x)^2} \, dx , \qquad \ell(x, \xi) = \begin{cases} 1 - 2\pi i x \xi , & |x| \le 1 , \\ 0 , & |x| > 1 . \end{cases} $$
Chứng tỏ rằng $E$ liên tục với $|E(\xi)| \le C(1 + \xi^2)$, và $\hat f = E''$ trong $\mathcal{S}'(\mathbb{R})$. Tìm $E$ cho $f = 1$, sai khác một đa thức bậc $1$.
:::

::: exercise exr:tdis-delta-compute {level=2 compute=true}
Cho $b(x) = e^{1 - 1/(1 - x^2)}$ với $|x| < 1$ và $b(x) = 0$ ở nơi khác. Tính phép ghép cặp của $\sum_{|k| \le N} e^{2\pi i k x}$ với $b$ cho $N = 4, 8, 16, 32$. Giới hạn là gì, và vì sao sai số nhỏ hơn mọi lũy thừa của $\frac1N$ khi $N$ lớn?
:::

::: exercise exr:tdis-lean {level=2 lean=true}
Phát biểu trong Lean rằng biến đổi của delta tại $0$ trên $\mathbb{R}$ là độ đo Lebesgue, với tư cách một phân bố ôn hòa. Chứng minh điều đó từ Mathlib.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao lớp các phiếm hàm nhỏ lại khi lớp các hàm thử lớn lên. Dùng $e^x$ và hàm Gauss.
- Hãy thảo luận trong nhóm: một sóng thuần túy có một tần số, còn một delta có mọi tần số với lượng bằng nhau. Những phân bố ôn hòa nào nằm giữa hai loại này?
- Hãy dạy ý tưởng chính bằng lời của bạn: làm sao ta có thể biến đổi một đối tượng mà chỉ thay đổi hàm dùng để thử nó?
- Dự án: vẽ các tổng riêng $\sum_{|k| \le N} e^{2\pi i k x}$ và các trung bình của chúng theo $N$, tức các nhân Fejér của Chương 2. Trình bày cả hai, và giải thích mỗi hình cho thấy sự hội tụ nào.
