---
title: "Từ đường thẳng đến đường tròn"
source: content/N13-harmonic-analysis/06-multipliers/08-hml-transference.md
source_hash: "e559114f"
translator: agent
reviewed_by: ""
---

Trên hình xuyến một nhân tử là một họ bị chặn các số $m(k)$, $k \in \mathbb{Z}^n$. Với một đa thức lượng giác $P = \sum_k c_k e_k$ đặt
$$ \tilde T_m P = \sum_{k \in \mathbb{Z}^n} m(k) \, c_k \, e_k . $$ {#eq:hml-torus}
Nếu các số $m(k)$ là các giá trị của một ký hiệu trên $\mathbb{R}^n$, thì cận trên $\mathbb{R}^n$ cũng đúng trên hình xuyến. Ta không cần chứng minh mới nào cho chuỗi Fourier.

::: theorem thm:hml-transference (Chuyển nhân tử) {lean="none: new; Mathlib has no multipliers on Lp"}
Cho $1 \le p \le \infty$ và $m \in \mathcal{M}_p(\mathbb{R}^n)$. Cho hàm $m$ bị chặn, và liên tục tại mỗi điểm $k \in \mathbb{Z}^n$. Khi đó với mọi đa thức lượng giác $P$
$$ \lVert \tilde T_m P \rVert_{L^p(\mathbb{T}^n)} \le \lVert m \rVert_{\mathcal{M}_p(\mathbb{R}^n)} \lVert P \rVert_{L^p(\mathbb{T}^n)} . $$ {#eq:hml-transference}
Vậy với $p < \infty$ toán tử $\tilde T_m$ mở rộng được lên $L^p(\mathbb{T}^n)$ với cùng cận.
:::

Đây là phép **chuyển nhân tử sang hình xuyến**. Một đa thức $P$ trên hình xuyến là một hàm tuần hoàn trên $\mathbb{R}^n$, nhưng nó không thuộc $L^p(\mathbb{R}^n)$. Vậy ta nhân nó với một hàm Gauss rộng. Khi đó biến đổi của nó tập trung gần các số nguyên $k$ với $c_k \ne 0$, và ở đó $m$ gần với $m(k)$. Đây là chỗ duy nhất dùng tính liên tục. Hai hàm Gauss trong chứng minh được chọn sao cho độ rộng của chúng vừa khớp với bất đẳng thức Hölder mà không mất gì.

::: proof
*Trường hợp $1 < p < \infty$.* Đặt $g_\varepsilon(x) = e^{-\pi \varepsilon |x|^2}$ với $\varepsilon > 0$. Ta chứng minh với mọi đa thức lượng giác $P$ và $Q$
$$ \lim_{\varepsilon \to 0} \varepsilon^{n/2} \int_{\mathbb{R}^n} T_m (P g_{\varepsilon / p}) \; \overline{Q g_{\varepsilon / p'}} \, dx = \int_{\mathbb{T}^n} \tilde T_m P \; \overline Q \, dx . $$ {#eq:hml-transfer-limit}
Cả hai vế tuyến tính theo $P$ và theo $\overline Q$, nên ta có thể lấy $P = e_k$ và $Q = e_l$. Theo @thm:ftr-gaussian biến đổi của $e_k g_{\varepsilon/p}$ là $(p/\varepsilon)^{n/2} e^{-\pi p |\xi - k|^2 / \varepsilon}$. Ta có $p p' = p + p'$. Vậy theo định lý Plancherel vế trái của @eq:hml-transfer-limit trước khi lấy giới hạn là
$$ \Big( \frac{p + p'}{\varepsilon} \Big)^{n/2} \int_{\mathbb{R}^n} m(\xi) \, e^{-\pi (p |\xi - k|^2 + p' |\xi - l|^2) / \varepsilon} \, d\xi . $$ {#eq:hml-transfer-integral}
Với $k = l$ đây là trung bình của $m$ theo một hàm Gauss quanh $k$ có tích phân $1$, và độ rộng của nó tiến tới $0$. Vì $m$ bị chặn và liên tục tại $k$, giới hạn là $m(k) = \int_{\mathbb{T}^n} m(k) e_k \overline{e_k} \, dx$. Cho $k \ne l$. Vì $p, p' > 1$ và $|\xi - k|^2 + |\xi - l|^2 \ge \frac12 |k - l|^2$, một nửa của số mũ không quá $-\frac{\pi}{4\varepsilon} |k - l|^2$. Nửa còn lại cho một tích phân có độ lớn $C \varepsilon^{n/2}$. Vậy @eq:hml-transfer-integral tiến tới $0$, và vế phải của @eq:hml-transfer-limit cũng là $0$.

Tiếp theo, với mỗi hàm liên tục $h$ trên $\mathbb{T}^n$, xem như một hàm tuần hoàn trên $\mathbb{R}^n$,
$$ \lim_{\varepsilon \to 0} \varepsilon^{n/2} \int_{\mathbb{R}^n} h(x) \, e^{-\pi \varepsilon |x|^2} \, dx = \int_{\mathbb{T}^n} h \, dx . $$ {#eq:hml-gauss-mean}
Với $h = e_k$ vế trái là $\lim e^{-\pi |k|^2 / \varepsilon}$, bằng $1$ với $k = 0$ và bằng $0$ trong các trường hợp khác. Các đa thức lượng giác trù mật trong các hàm liên tục trên $\mathbb{T}^n$ (@thm:sw-complex), và cả hai vế bị chặn bởi $\sup |h|$. Vậy @eq:hml-gauss-mean đúng với mọi $h$.

Theo bất đẳng thức Hölder và cận cho $T_m$,
$$ \Big| \varepsilon^{\frac n2} \int T_m (P g_{\varepsilon / p}) \; \overline{Q g_{\varepsilon / p'}} \, dx \Big| \le \lVert m \rVert_{\mathcal{M}_p} \Big( \varepsilon^{\frac n2} \int |P|^p g_\varepsilon \, dx \Big)^{\frac1p} \Big( \varepsilon^{\frac n2} \int |Q|^{p'} g_\varepsilon \, dx \Big)^{\frac{1}{p'}} . $$
Cho $\varepsilon \to 0$. Theo @eq:hml-transfer-limit và @eq:hml-gauss-mean tích phân của $\tilde T_m P \, \overline Q$ trên $\mathbb{T}^n$ có giá trị tuyệt đối không quá $\lVert m \rVert_{\mathcal{M}_p} \lVert P \rVert_p \lVert Q \rVert_{p'}$. Các đa thức $Q$ trù mật trong $L^{p'}(\mathbb{T}^n)$. Điều này cho @eq:hml-transference.

*Các trường hợp $p = 1$ và $p = \infty$.* Theo quy tắc 2 và quy tắc 3 của @prop:hml-rules ta có $\lVert m \rVert_{\mathcal{M}_q} \le \lVert m \rVert_{\mathcal{M}_p}$ với $1 < q < \infty$. Vậy @eq:hml-transference đúng với $q$, với $\lVert m \rVert_{\mathcal{M}_p}$ ở vế phải. Khi $q \to p$ các chuẩn của các hàm bị chặn $P$ và $\tilde T_m P$ trong $L^q(\mathbb{T}^n)$ tiến tới các chuẩn trong $L^p(\mathbb{T}^n)$.
:::

::: example ex:hml-partial-sums (Các tổng riêng trên đường tròn)
Tổng riêng $S_N f = \sum_{|k| \le N} \hat f(k) e_k$ ứng với các số $m(k) = 1$ với $|k| \le N$ và $m(k) = 0$ trong các trường hợp khác. Hàm chỉ thị của $(-N - \frac12, N + \frac12)$ có các giá trị này tại các số nguyên, và các bước nhảy của nó không nằm tại số nguyên. Theo @prop:hml-polygon và @thm:hml-transference
$$ \lVert S_N f \rVert_{L^p(\mathbb{T})} \le N_p \, \lVert f \rVert_{L^p(\mathbb{T})} \qquad (N \ge 0, \; 1 < p < \infty) . $$ {#eq:hml-partial-sums}
Hằng số không phụ thuộc vào $N$. Với $p = 4$ nó là $\cot \frac\pi8 = 1 + \sqrt2 = 2.4142$, còn chứng minh của @thm:hht-partial-sums cho $B_4 + 1 = 2 \cot \frac\pi8 + 1 = 5.8284$.
:::

::: corollary cor:hml-square-sums (Tổng trên các hình vuông) {lean="none: new; Mathlib has convergence of Fourier series in L2 only"}
Cho $1 < p < \infty$, và với $f \in L^p(\mathbb{T}^n)$ gọi $S_N f$ là tổng của $\hat f(k) e_k$ trên mọi $k \in \mathbb{Z}^n$ với $|k_i| \le N$, $i = 1, \dots, n$. Khi đó $\lVert S_N f \rVert_p \le N_p^n \lVert f \rVert_p$, và $S_N f \to f$ trong $L^p(\mathbb{T}^n)$ khi $N \to \infty$.
:::

::: proof
Hàm chỉ thị của hình lập phương $(-N - \frac12, N + \frac12)^n$ có chuẩn không quá $N_p^n$ theo phần 2 của @prop:hml-polygon. Nó liên tục tại các điểm nguyên, nên @thm:hml-transference cho cận với các đa thức. Cả hai vế liên tục trên $L^p(\mathbb{T}^n)$, nên cận đúng với mọi $f$. Nếu $P$ là một đa thức, thì $S_N P = P$ khi $N$ lớn. Do đó $\limsup \lVert S_N f - f \rVert_p \le (N_p^n + 1) \lVert f - P \rVert_p$, và có thể chọn $P$ gần $f$.
:::

Chứng minh này dùng được cho mọi loại hình mà chuẩn của các phép cắt bị chặn đều, chẳng hạn các hình được từ một đa giác bằng phép co giãn (@exr:hml-boxes). Với các hình tròn $|k| \le N$ nó sẽ cần chuẩn của hàm chỉ thị của một hình tròn trong $\mathcal{M}_p(\mathbb{R}^2)$. Trong @fig:hml-square-disc ta thấy hai tập tần số với $N = 8$.

::: figure fig:hml-square-disc {fig=n13-hml-square-disc width=0.8}
Các tần số của các tổng riêng trên một hình vuông và trên một hình tròn trong $\mathbb{Z}^2$ với $N = 8$. Hình vuông có $289$ điểm, và hình tròn có $197$ điểm.
:::

::: check chk:hml-transference
1. Vì sao định lý sai với một hàm $m$ bằng $1$ tại các số nguyên và bằng $0$ ở mọi chỗ khác?
2. Với các dấu $\varepsilon_k$ đặt $m(k) = \varepsilon_k$ với $k \in \mathbb{Z}$. Các chuẩn của $\tilde T_m$ trên $L^p(\mathbb{T})$, $p \ne 2$, có bị chặn đều theo cách chọn dấu không?
3. Định lý cho cận nào với các số $m(k) = \operatorname{sgn} k$, nếu ta định nghĩa hàm $m$ thích hợp ở gần $0$?
:::
