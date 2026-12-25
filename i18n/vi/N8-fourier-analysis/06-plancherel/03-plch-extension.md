---
title: "Phép biến đổi trên $L^2$"
source: content/N8-fourier-analysis/06-plancherel/03-plch-extension.md
source_hash: "46c3c7d4"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính giữ nguyên chuẩn trên một không gian con trù mật thì mở rộng được lên bao đóng. Ở đây không gian con là $\mathcal{S}(\mathbb{R}^n)$, bao đóng là $L^2(\mathbb{R}^n)$, và ánh xạ mở rộng là phép biến đổi của các hàm bình phương khả tích.

Ánh xạ $f \mapsto \hat f$ từ $\mathcal{S}(\mathbb{R}^n)$ vào $L^2(\mathbb{R}^n)$ thỏa mãn $\lVert \hat f - \hat g \rVert_2 = \lVert f - g \rVert_2$ theo @thm:plch-schwartz, nên nó liên tục đều đối với khoảng cách của $L^2$. Không gian Schwartz trù mật trong $L^2(\mathbb{R}^n)$, và $L^2(\mathbb{R}^n)$ đầy đủ (@thm:lsp-riesz-fischer). Theo @thm:cmpl-extension có đúng một ánh xạ liên tục từ $L^2(\mathbb{R}^n)$ vào chính nó trùng với $f \mapsto \hat f$ trên $\mathcal{S}(\mathbb{R}^n)$ (@fig:plch-extension).

::: definition def:plch-transform-l2 (Biến đổi Fourier-Plancherel)
Ánh xạ gọi là **biến đổi Fourier-Plancherel** là ánh xạ liên tục $\mathcal{F} \colon L^2(\mathbb{R}^n) \to L^2(\mathbb{R}^n)$ với $\mathcal{F} f = \hat f$ cho $f \in \mathcal{S}(\mathbb{R}^n)$. Nếu $f_k \in \mathcal{S}(\mathbb{R}^n)$ và $\lVert f_k - f \rVert_2 \to 0$, thì $\mathcal{F} f$ là giới hạn trong $L^2$ của $\hat f_k$.
:::

::: lean def:plch-transform-l2
:::

::: figure fig:plch-extension {fig=n8-plch-extension width=0.85}
Phép mở rộng. Các hàm Schwartz $f_k \to f$ có các biến đổi $\hat f_k$ cách nhau những khoảng như cũ, nên các biến đổi này hội tụ, và giới hạn của chúng là $\mathcal{F} f$.
:::

::: theorem thm:plch-plancherel (Định lý Plancherel)
1. $\mathcal{F}$ là một toán tử unita của $L^2(\mathbb{R}^n)$: nó tuyến tính và toàn ánh, và $\langle \mathcal{F} f, \mathcal{F} g \rangle = \langle f, g \rangle$ với mọi $f, g$. Nói riêng $\lVert \mathcal{F} f \rVert_2 = \lVert f \rVert_2$. Nghịch đảo của nó là phép mở rộng liên tục của $g \mapsto \check g$ từ $\mathcal{S}(\mathbb{R}^n)$.
2. Nếu $f \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$, thì $\mathcal{F} f = \hat f$ hầu khắp nơi.
:::

::: proof
Phần 1. Cho $f_k \to f$ và $g_k \to g$ trong $L^2$, với $f_k, g_k \in \mathcal{S}(\mathbb{R}^n)$, và cho $a, b \in \mathbb{C}$. Khi đó $a f_k + b g_k \to a f + b g$, nên $\mathcal{F}(a f + b g)$ là giới hạn của $a \hat f_k + b \hat g_k$, tức $a \mathcal{F} f + b \mathcal{F} g$. Tích trong liên tục trên $L^2 \times L^2$, theo bất đẳng thức Cauchy-Schwarz. Vậy giới hạn của $\langle \hat f_k, \hat g_k \rangle = \langle f_k, g_k \rangle$ (@thm:plch-schwartz) cho $\langle \mathcal{F} f, \mathcal{F} g \rangle = \langle f, g \rangle$.

Cũng như vậy $g \mapsto \check g$ mở rộng thành một ánh xạ tuyến tính liên tục $\mathcal{G}$ của $L^2(\mathbb{R}^n)$, vì $\lVert \check g \rVert_2 = \lVert g \rVert_2$ trên $\mathcal{S}(\mathbb{R}^n)$. Theo phép nghịch đảo Fourier, $\mathcal{G} \mathcal{F} f = f$ và $\mathcal{F} \mathcal{G} f = f$ với $f \in \mathcal{S}(\mathbb{R}^n)$. Cả hai vế liên tục theo $f$ và trùng nhau trên một tập trù mật, nên chúng trùng nhau trên $L^2(\mathbb{R}^n)$. Do đó $\mathcal{F}$ là một song ánh có nghịch đảo $\mathcal{G}$.

Phần 2. Cho $f \in L^1 \cap L^2$. Theo sự hội tụ bị trội (@thm:mct-dominated), $g_k = f \, \mathbf{1}_{\{|x| \le R_k\}}$ thỏa mãn $\lVert f - g_k \rVert_1 < \frac1k$ và $\lVert f - g_k \rVert_2 < \frac1k$ với một $R_k$ thích hợp. Cho $\varphi$ là một hàm làm trơn (@def:lsp-mollifier). Theo @prop:lsp-mollify với $p = 1$ và $p = 2$, một $r_k > 0$ nào đó cho $f_k = g_k * \varphi_{r_k}$ sai khác không quá $\frac1k$ so với $g_k$ trong cả hai chuẩn. Hàm $f_k$ có giá compact, và nó có đạo hàm mọi cấp theo @thm:mct-parameter-derivative, như trong chứng minh của @prop:ftr-schwartz-dense. Vậy $f_k \in \mathcal{S}(\mathbb{R}^n)$, và $f_k \to f$ trong $L^1$ và trong $L^2$.

Bây giờ $|\hat f_k(\xi) - \hat f(\xi)| \le \lVert f_k - f \rVert_1$ với mọi $\xi$, nên $\hat f_k \to \hat f$ tại mọi điểm. Ngoài ra $\hat f_k \to \mathcal{F} f$ trong $L^2$. Theo @prop:lsp-modes và @prop:lsp-riesz-subsequence, một dãy con của $(\hat f_k)$ hội tụ tới $\mathcal{F} f$ hầu khắp nơi. Do đó $\mathcal{F} f = \hat f$ hầu khắp nơi.
:::

::: lean thm:plch-plancherel
:::

Đây là **định lý Plancherel**. Theo phần 1, $\mathcal{F}$ là một [[unitary-operator|toán tử unita]] theo nghĩa của A2, nay trên một không gian vô hạn chiều. Phần 1 giữ lời hứa của N7 rằng N8 sẽ chứng minh điều này. Theo phần 2 ta có thể viết $\hat f$ cho $\mathcal{F} f$ mà không gây nhầm lẫn, và ta thường làm như vậy.

Phần 2 không phải là hiển nhiên. Biến đổi $\mathcal{F} f$ là một lớp các hàm bằng nhau hầu khắp nơi, không có giá trị tại một điểm, và phần 2 nói rằng lớp này chứa hàm liên tục $\hat f$.

## Phép biến đổi như một giới hạn

Với $f \in L^2$ tích phân $\int f(x) e^{-2\pi i x \cdot \xi} \, dx$ có thể phân kỳ, nhưng các tích phân bị cắt của nó hội tụ trong $L^2$.

::: proposition prop:plch-limit (Phép biến đổi như một giới hạn của các tích phân) {lean="none: Mathlib defines the transform on L2 by density from Schwartz functions and has no truncated integrals converging to it"}
Cho $f \in L^2(\mathbb{R}^n)$, và với $R > 0$ đặt
$$ F_R(\xi) = \int_{|x| \le R} f(x) \, e^{-2\pi i x \cdot \xi} \, dx . $$
Khi đó $F_R(\xi)$ được xác định với mọi $\xi$, và $\lVert F_R - \mathcal{F} f \rVert_2 \to 0$ khi $R \to \infty$.
:::

::: proof
Cho $f_R = f \, \mathbf{1}_{\{|x| \le R\}}$, và cho $B_R$ là hình cầu bán kính $R$. Theo bất đẳng thức Hölder với $p = 2$ (@thm:lsp-holder), $\lVert f_R \rVert_1 \le m(B_R)^{1/2} \lVert f \rVert_2$, nên $f_R \in L^1 \cap L^2$ và $F_R = \hat f_R$ được xác định khắp nơi. Theo phần 2 của @thm:plch-plancherel, $F_R = \mathcal{F} f_R$ hầu khắp nơi. Theo phần 1, $\lVert F_R - \mathcal{F} f \rVert_2 = \lVert f_R - f \rVert_2$. Số này dần tới $0$ theo sự hội tụ bị trội, vì $|f - f_R|^2 \le |f|^2$ và $f_R \to f$ tại mọi điểm.
:::

Lấy hàm $s(x) = \frac{\sin \pi x}{\pi x}$ của Mục 6.1, với $n = 1$. Theo @prop:plch-limit, $\hat s_R \to \mathcal{F} s$ trong $L^2$. Theo phép nghịch đảo hàm hộp trong @prop:ftr-dirichlet-integral, $\hat s_R(\xi) \to \chi(\xi)$ với $\xi \ne \pm\frac12$. Một dãy $R_k \to \infty$ có một dãy con mà theo đó $\hat s_{R_k} \to \mathcal{F} s$ hầu khắp nơi, theo @prop:lsp-riesz-subsequence. Vậy $\mathcal{F} s = \chi$, đúng biến đổi mà Mục 6.1 mong đợi. Theo phần 1 của @thm:plch-plancherel,
$$ \lVert \hat s_R - \chi \rVert_2^2 = \lVert s_R - s \rVert_2^2 = 2 \int_R^\infty \frac{\sin^2 \pi x}{\pi^2 x^2} \, dx \approx \frac{1}{\pi^2 R} , $$
vì $\sin^2$ có trung bình $\frac12$. Điều này cho $0.2251$, $0.1125$ và $0.0563$ với $R = 2$, $8$ và $32$, so với các giá trị đúng $0.2237$, $0.1125$ và $0.0563$ của Mục 6.1.

Mệnh đề đúng với các hình lập phương $[-R, R]^n$ thay cho các hình cầu, với cùng chứng minh. Nó không nói rằng $F_R(\xi) \to \mathcal{F} f(\xi)$ với hầu hết mọi $\xi$. Đó là câu hỏi mà định lý Carleson (@rem:fejr-carleson) trả lời cho chuỗi Fourier, và chương này không cần đến nó.

::: check chk:plch-extension
1. Vì sao một ánh xạ $T$ của một không gian định chuẩn với $\lVert T f - T g \rVert = \lVert f - g \rVert$ liên tục đều?
2. Cho $f = \mathbf{1}_{[0, 1]}$. $\mathcal{F} f$ là gì?
3. Dùng phần 1 của @thm:plch-plancherel và $\mathcal{F} s = \chi$ để tính $\int s(x) \, \frac{\sin 2\pi x}{2\pi x} \, dx$, trong đó $s(x) = \frac{\sin \pi x}{\pi x}$.
:::
