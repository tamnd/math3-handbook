---
title: "Các quy tắc"
source: content/N13-harmonic-analysis/06-multipliers/02-hml-rules.md
source_hash: "18158241"
translator: agent
reviewed_by: ""
---

::: definition def:hml-lp-multiplier (Nhân tử) {lean="none: Mathlib has multipliers on Schwartz functions and tempered distributions, not on Lp"}
Cho $1 \le p \le \infty$. Một hàm $m \in L^\infty(\mathbb{R}^n)$ là một **nhân tử $L^p$** nếu có một hằng số $C$ sao cho
$$ \lVert T_m f \rVert_p \le C \lVert f \rVert_p \qquad (f \in L^2(\mathbb{R}^n) \cap L^p(\mathbb{R}^n)) . $$ {#eq:hml-multiplier}
Số $C$ nhỏ nhất là chuẩn $\lVert m \rVert_{\mathcal{M}_p}$, và $\mathcal{M}_p = \mathcal{M}_p(\mathbb{R}^n)$ là không gian các hàm $m$ như vậy. Các hàm bằng nhau hầu khắp nơi là cùng một phần tử của $\mathcal{M}_p$.
:::

Với $p < \infty$ không gian $L^2 \cap L^p$ trù mật trong $L^p$. Vậy $T_m$ có đúng một mở rộng thành một toán tử bị chặn trên $L^p$, với cùng chuẩn (@thm:cmpl-extension). Ta vẫn gọi nó là $T_m$. Chỉ cần kiểm tra cận với các hàm Schwartz: với mỗi $f \in L^2 \cap L^p$ có các $f_k \in \mathcal{S}$ dần tới $f$ theo cả hai chuẩn. Với $p = \infty$ ta lấy $f_k \to f$ trong $L^2$ với $\lVert f_k \rVert_\infty \le \lVert f \rVert_\infty$. Khi đó $T_m f_k \to T_m f$ trong $L^2$, nên một dãy con hội tụ hầu khắp nơi. Theo bổ đề Fatou, cận cho các $f_k$ cho cận với $f$, và với $p = \infty$ cận đúng tại hầu hết mọi điểm.

::: proposition prop:hml-rules (Các quy tắc cho nhân tử) {lean="none: new; Mathlib has the product rule on Schwartz functions but no norm on Lp"}
Cho $1 \le p \le \infty$.

1. Nếu $m_1, m_2 \in \mathcal{M}_p$, thì $T_{m_1} T_{m_2} = T_{m_1 m_2}$ trên $L^2 \cap L^p$, và $\lVert m_1 m_2 \rVert_{\mathcal{M}_p} \le \lVert m_1 \rVert_{\mathcal{M}_p} \lVert m_2 \rVert_{\mathcal{M}_p}$. Với phép nhân này $\mathcal{M}_p$ là một đại số Banach.
2. Ta có $\mathcal{M}_p = \mathcal{M}_{p'}$, với các chuẩn bằng nhau.
3. Nếu $q$ nằm giữa $p$ và $2$, thì $\lVert m \rVert_\infty = \lVert m \rVert_{\mathcal{M}_2} \le \lVert m \rVert_{\mathcal{M}_q} \le \lVert m \rVert_{\mathcal{M}_p}$.
4. Các ký hiệu $m(L\xi + b)$ và $e^{2\pi i a \cdot \xi} m(\xi)$ có cùng chuẩn với $m$, với mỗi ma trận khả nghịch $L$ và mọi $a, b \in \mathbb{R}^n$. Nếu $m(\xi) = m_1(\xi_1)$, thì $\lVert m \rVert_{\mathcal{M}_p(\mathbb{R}^n)} \le \lVert m_1 \rVert_{\mathcal{M}_p(\mathbb{R})}$.
5. Nếu $m_k \to m$ hầu khắp nơi và $\lVert m_k \rVert_{\mathcal{M}_p} \le C$ với mọi $k$, thì $\lVert m \rVert_{\mathcal{M}_p} \le C$.
:::

Các chứng minh nằm trong hai bài tập (@exr:hml-rules và @exr:hml-between). Quy tắc 5 cho phép ta chứng minh một cận với các ký hiệu đơn giản rồi lấy giới hạn. Trong quy tắc 4 ma trận $L$ có thể là một bội của ma trận đơn vị. Vậy một cận cho ký hiệu $m$ cũng là một cận cho mọi $m(t\xi)$ với $t > 0$, là các ký hiệu được từ nó bằng một phép co giãn. Một ví dụ là hàm chỉ thị của một hình cầu: mọi hình cầu của $\mathbb{R}^n$ cho cùng một chuẩn trong $\mathcal{M}_p$.

Quy tắc 2 là lý do vì sao @ex:hml-chirp cũng quyết định trường hợp $p > 2$. Toán tử liên hợp của $T_m$ có ký hiệu $\overline m$, và quy tắc 3 suy ra từ phép nội suy giữa $p$ và $p'$. Với $p = 2$ chuẩn là nhỏ nhất, và với $p = 1$ hoặc $p = \infty$ nó là lớn nhất. Trong trường hợp tận cùng này ta biết mọi nhân tử.

::: proposition prop:hml-one (Trường hợp $p = 1$) {lean="none: new; Mathlib has the transform of a measure but no multipliers on L1"}
Một hàm $m$ thuộc $\mathcal{M}_1(\mathbb{R}^n)$ khi và chỉ khi nó hầu khắp nơi bằng biến đổi Fourier $\hat\mu(\xi) = \int e^{-2\pi i x \cdot \xi} d\mu(x)$ của một độ đo Borel phức $\mu$ trên $\mathbb{R}^n$. Khi đó $T_m f = f * \mu$ và $\lVert m \rVert_{\mathcal{M}_1} = |\mu|(\mathbb{R}^n)$.
:::

Nếu $m = \hat\mu$, thì định lý Tonelli cho $\lVert f * \mu \rVert_1 \le |\mu|(\mathbb{R}^n) \lVert f \rVert_1$. Theo chiều ngược lại, $\mu$ là một giới hạn của các hàm $T_m \varphi_\varepsilon$ với $\varphi_\varepsilon(x) = \varepsilon^{-n} e^{-\pi |x|^2 / \varepsilon^2}$. Chúng có chuẩn không quá $\lVert m \rVert_{\mathcal{M}_1}$ trong $L^1$, và tính compact yếu-sao của các độ đo cho $\mu$. Lời giải của @exr:hml-one có các chi tiết.

Vậy một nhân tử với $p = 1$ hầu khắp nơi bằng một hàm liên tục. Các ký hiệu $\operatorname{sgn} \xi$ và $\xi_1^2 / |\xi|^2$, $n \ge 2$, không như vậy, nên chúng không thuộc $\mathcal{M}_1 = \mathcal{M}_\infty$. Đây là lý do vì sao các định lý của chương này có $1 < p < \infty$.

::: example ex:hml-positive (Nhân dương)
Nếu $\mu \ge 0$, thì $\hat\mu(0) = \mu(\mathbb{R}^n)$. Vậy $\lVert \hat\mu \rVert_{\mathcal{M}_p} = \mu(\mathbb{R}^n)$ với mọi $p$, vì theo quy tắc 3 chuẩn nằm giữa $\sup |\hat\mu|$ và $\lVert \hat\mu \rVert_{\mathcal{M}_1}$. Các ký hiệu $e^{-4\pi^2 t|\xi|^2}$ và $e^{-2\pi t|\xi|}$ của nhân nhiệt và nhân Poisson có chuẩn $1$.
:::

::: check chk:hml-rules
1. Chứng minh rằng $m \in \mathcal{M}_p$ kéo theo $\overline m \in \mathcal{M}_p$ với cùng chuẩn.
2. Cho $m \in \mathcal{M}_p$ với $|m| \ge c > 0$. Khẳng định $1/m \in \mathcal{M}_p$ có đúng với $p = 2$ không? Hãy nêu lý do.
3. Với những $a, b \in \mathbb{C}$ nào thì $a + b \operatorname{sgn} \xi$ thuộc $\mathcal{M}_1(\mathbb{R})$?
:::
