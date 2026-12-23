---
title: "Ba dạng của một cận"
source: content/N13-harmonic-analysis/11-restriction/02-hrs-tt-star.md
source_hash: "e588bff5"
translator: agent
reviewed_by: ""
---

## Toán tử thác triển

Một cận cho một toán tử tương đương với một cận cho toán tử liên hợp của nó. Toán tử liên hợp của phép hạn chế dựng một hàm trên $\mathbb{R}^n$ từ một hàm trên mặt.

::: definition def:hrs-extension (Toán tử hạn chế và toán tử thác triển) {lean="none: Mathlib has the Fourier integral of a function against a measure, but no extension operator of a surface"}
Cho $\mu$ là một độ đo Borel hữu hạn trên $\mathbb{R}^n$. Với $f \in L^1(\mathbb{R}^n)$ gọi $Rf$ là hạn chế của $\hat f$ lên giá của $\mu$. Với $g \in L^1(\mu)$ đặt
$$ Eg(x) = \int e^{2\pi i x \cdot \xi} \, g(\xi) \, d\mu(\xi) \qquad (x \in \mathbb{R}^n) . $$ {#eq:hrs-extension}
Nếu $\mu = \psi\sigma$ với độ đo mặt $\sigma$ của một siêu mặt trơn $S$, thì $E$ là **toán tử thác triển của một mặt**.
:::

Hàm $Eg$ bị chặn và liên tục. Với mặt cầu đơn vị nó là một tổng các sóng phẳng $e^{2\pi i x \cdot \xi}$ có $|\xi| = 1$. Mỗi sóng này thỏa mãn $\Delta u = -4\pi^2 u$, và $Eg$ cũng vậy.

Cho $f \in L^1(\mathbb{R}^n)$ và $g \in L^1(\mu)$. Định lý Fubini cho
$$ \int_{\mathbb{R}^n} f \, \overline{Eg} \, dx = \int \hat f \, \overline{g} \, d\mu , \qquad E(Rf) = f * \check\mu , \qquad \check\mu(x) = \int e^{2\pi i x \cdot \xi} \, d\mu(\xi) . $$ {#eq:hrs-duality}
Công thức thứ nhất nói rằng $E$ là toán tử liên hợp của $R$. Với công thức thứ hai ta viết $E(Rf)(x) = \int \int e^{2\pi i (x - y) \cdot \xi} f(y) \, dy \, d\mu(\xi)$ và đổi thứ tự.

Cho $1 \le p, q \le \infty$ và $A \ge 0$. Hai cận
$$ \lVert \hat f \rVert_{L^q(\mu)} \le A \, \lVert f \rVert_p \quad (f \in \mathcal{S}(\mathbb{R}^n)) , \qquad \lVert Eg \rVert_{p'} \le A \, \lVert g \rVert_{L^{q'}(\mu)} \quad (g \in L^{q'}(\mu)) $$ {#eq:hrs-dual-bounds}
là tương đương. Trước hết giả sử cận cho $E$ đúng, ít nhất với các hàm Borel bị chặn $g$. Khi đó $\big| \int \hat f \, \overline g \, d\mu \big| = \big| \int f \, \overline{Eg} \, dx \big| \le A \lVert f \rVert_p \lVert g \rVert_{L^{q'}(\mu)}$ với mọi hàm đơn giản $g$. Mệnh đề đảo của bất đẳng thức Hölder (@lem:hip-converse) cho cận của $\hat f$.

Bây giờ giả sử cận cho $\hat f$ đúng. Khi đó cũng bất đẳng thức ấy đúng với $f \in \mathcal{S}(\mathbb{R}^n)$ và $g \in L^{q'}(\mu)$. Cho $f$ là một hàm đơn giản bằng $0$ ở ngoài một tập có độ đo hữu hạn. Ta cắt bỏ $f$ ở ngoài một hình cầu lớn và lấy tích chập với một hàm làm trơn. Ta được $f_k \in \mathcal{S}(\mathbb{R}^n)$ với $f_k \to f$ trong $L^1$ và $\lVert f_k \rVert_p \le \lVert f \rVert_p$. Hàm $Eg$ bị chặn, nên bất đẳng thức cũng đúng với $f$, và @lem:hip-converse cho cận của $Eg$.

## Phương pháp

Với $q = 2$ có một dạng thứ ba, và dạng này chỉ chứa nhân $\check\mu$.

::: lemma lem:hrs-tt-star (Bổ đề $TT^*$) {lean="none: Mathlib has the identity of the norms of T and TT* for bounded operators, but not this form with p and p'"}
Cho $\mu$ là một độ đo Borel hữu hạn trên $\mathbb{R}^n$, $1 \le p < \infty$ và $A \ge 0$. Các điều sau tương đương.

1. Ta có $\lVert \hat f \rVert_{L^2(\mu)} \le A \lVert f \rVert_p$ với mọi $f \in \mathcal{S}(\mathbb{R}^n)$.
2. Ta có $\lVert Eg \rVert_{p'} \le A \lVert g \rVert_{L^2(\mu)}$ với mọi $g \in L^2(\mu)$.
3. Ta có $\lVert f * \check\mu \rVert_{p'} \le A^2 \lVert f \rVert_p$ với mọi $f \in \mathcal{S}(\mathbb{R}^n)$.
:::

Chứng minh là @exr:hrs-tt-star. Bước từ 3 đến 1 chỉ là một dòng:
$$ \lVert \hat f \rVert_{L^2(\mu)}^2 = \int \hat f \, \overline{Rf} \, d\mu = \int f \, \overline{E(Rf)} \, dx \le \lVert f \rVert_p \, \lVert f * \check\mu \rVert_{p'} . $$ {#eq:hrs-tt-star}

Đây là **phương pháp $TT^*$**: để chặn $T$ từ một không gian Hilbert đến $L^{p'}$, ta chặn $TT^*$ từ $L^p$ đến $L^{p'}$. Ở đây $T = E$ và $T^* = R$, và dấu sao chỉ toán tử liên hợp. Không gian Hilbert $L^2(\mu)$ biến mất, và cùng với nó là hàm $g$ có thể dao động theo cách bất kỳ. Ta chỉ còn một tích chập với một hàm đã biết. Có hai sự kiện về hàm này:

- giá trị $|\check\mu(x)|$ nhỏ khi $|x|$ lớn, nếu mặt có độ cong (@thm:hos-surface-decay);
- biến đổi của $\check\mu$ là độ đo $\mu$, nên các mảnh của $\check\mu$ có các biến đổi chỉ lớn ở gần $S$.

::: example ex:hrs-young (Độ lớn của nhân cho điều gì)
Cho $\sigma$ là độ đo mặt của $S^{n-1}$. Theo @thm:hos-surface-decay ta có $|\check\sigma(x)| \le C (1 + |x|)^{-(n-1)/2}$. Vậy $\check\sigma \in L^r$ với $r > \frac{2n}{n-1}$. Bất đẳng thức Young (@cor:hip-young) chặn tích chập với $\check\sigma$ từ $L^p$ đến $L^{p'}$ nếu $\frac{1}{p'} + 1 = \frac1p + \frac1r$, tức là $r = \frac{p'}{2}$. Điều này cho @eq:hrs-restriction với $q = 2$ khi $p' > \frac{4n}{n-1}$, tức là khi $p < \frac{4n}{3n+1}$. Với $n = 3$ đây là $p < \frac65$.
:::

Ví dụ này chỉ dùng sự kiện thứ nhất. Mục 11.4 dùng cả hai và được $p \le \frac43$ với $n = 3$.

::: check chk:hrs-tt-star
1. Viết $Eg$ với độ đo $\mu$ có các khối lượng $1$ tại $\xi_1, \dots, \xi_m$. Nó liên quan thế nào với ba bướu trong @fig:hrs-opening?
2. Vì sao $p = 1$ luôn được phép trong @lem:hrs-tt-star, và $A$ tốt nhất là gì?
3. Ở đâu trong @eq:hrs-tt-star ta dùng việc số mũ trên $\mu$ là $2$?
:::
