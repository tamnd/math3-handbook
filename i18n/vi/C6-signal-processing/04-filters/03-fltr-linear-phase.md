---
title: "Pha tuyến tính"
source: content/C6-signal-processing/04-filters/03-fltr-linear-phase.md
source_hash: "eb3d10ae"
translator: agent
reviewed_by: ""
---

Một bộ lọc có độ lợi và độ trễ. Nếu độ trễ không như nhau với mọi tần số, các âm của một giọng nói lệch dần khỏi nhau, và một tiếng lách cách gọn trở thành một tiếng chíp ngắn. Các hệ số đối xứng tránh được điều này.

::: definition def:fltr-linear-phase (Bộ lọc pha tuyến tính)
Cho $h$ là một tín hiệu thực với $h[n] = 0$ ngoài $0 \le n \le M$. Bộ lọc là một **bộ lọc pha tuyến tính** nếu $h$ đối xứng, $h[M - n] = h[n]$ với mọi $n$, hoặc phản đối xứng, $h[M - n] = -h[n]$ với mọi $n$. Nó có $M + 1$ hệ số. Ta nói đến [pha tuyến tính]{.idx}, và phân biệt bốn loại:

| | $M$ chẵn | $M$ lẻ |
| --- | --- | --- |
| đối xứng | loại I | loại II |
| phản đối xứng | loại III | loại IV |
:::

::: lean def:fltr-linear-phase
:::

Hãy đưa thừa số $e^{-i\omega M/2}$ ra ngoài đáp ứng. Với các hệ số đối xứng, các số hạng $n$ và $M - n$ ghép lại thành côsin, và với các hệ số phản đối xứng thì thành sin:
$$ \hat h(\omega) = e^{-i\omega M/2} A(\omega), \quad A(\omega) = \sum_{n=0}^{M} h[n] \cos \big( (n - \tfrac M2)\, \omega \big) \qquad \text{(đối xứng)}, $$ {#eq:fltr-symmetric}
$$ \hat h(\omega) = i\, e^{-i\omega M/2} A(\omega), \quad A(\omega) = \sum_{n=0}^{M} h[n] \sin \big( (\tfrac M2 - n)\, \omega \big) \qquad \text{(phản đối xứng)}. $$ {#eq:fltr-antisymmetric}
Hàm thực $A$ là [biên độ]{.idx} của bộ lọc. Độ lớn của nó là độ lợi, và nó có thể âm. Tại nơi $A(\omega) \ne 0$, ta có $\frac{\hat h'}{\hat h} = -\frac{iM}{2} + \frac{A'}{A}$. Vậy theo @def:ltis-group-delay, trễ nhóm là $\frac M2$ tại mọi tần số như vậy.

Cho $h$ thuộc loại I, cho $\hat x = 0$ ngoài dải thông, và cho $\lvert A - 1 \rvert \le \delta_p$ ở đó. Biến đổi của $h * x$ và của tín hiệu trễ $S^{M/2} x$ hơn kém nhau thừa số $A - 1$. Vậy đẳng thức Parseval cho
$$ \lVert h * x - S^{M/2} x \rVert_2 \le \delta_p\, \lVert x \rVert_2 . $$ {#eq:fltr-delay-error}
Đầu ra là đầu vào, muộn hơn $\frac M2$ bước, với sai số tương đối không quá $\delta_p$.

::: proposition prop:fltr-four-types (Bốn loại và các không điểm của chúng) {lean="none: the four types of linear-phase filters with their polynomials in cos and their forced zeros need trigonometric identities and the Chebyshev polynomials in a form that Mathlib does not give as a short proof"}
Cho $h$ là một bộ lọc pha tuyến tính với $M + 1$ hệ số và biên độ $A$. Có một đa thức thực $p$ với các tính chất sau.

(a) Loại I: $A(\omega) = p(\cos \omega)$ với $\deg p \le \frac M2$. Mọi $p$ như vậy đều xuất hiện.

(b) Loại II: $A(\omega) = \cos \frac{\omega}{2} \cdot p(\cos \omega)$, nên $A(\pi) = 0$.

(c) Loại III: $A(\omega) = \sin \omega \cdot p(\cos \omega)$, nên $A(0) = A(\pi) = 0$.

(d) Loại IV: $A(\omega) = \sin \frac{\omega}{2} \cdot p(\cos \omega)$, nên $A(0) = 0$.
:::

::: proof
(a) Cho $K = \frac M2$. Các số hạng $n = K \pm k$ của @eq:fltr-symmetric bằng nhau, nên
$$ A(\omega) = \sum_{k=0}^{K} a_k \cos k\omega , \qquad a_0 = h[K], \quad a_k = 2h[K - k] \ (k \ge 1). $$ {#eq:fltr-type-one}
Ở đây $\cos k\omega = T_k(\cos \omega)$ với đa thức Chebyshev $T_k$ bậc $k$. Các đa thức $T_0, \dots, T_K$ là một cơ sở của các đa thức bậc không quá $K$. Vậy mỗi $p$ có bậc này ứng với đúng một dãy $a_0, \dots, a_K$, và với đúng một $h$ đối xứng.

(c) Tương tự, $h[K] = 0$ và $A(\omega) = \sum_{k=1}^{K} 2h[K - k] \sin k\omega$. Thương $\frac{\sin k\omega}{\sin \omega}$ là một đa thức theo $\cos \omega$. Điều này đúng với $k = 1$ và $k = 2$, và $\sin (k+1)\omega = 2 \cos \omega \sin k\omega - \sin (k-1)\omega$ cho $k$ tiếp theo.

(d) Bây giờ các số $\frac M2 - n$ là $\pm(k + \frac12)$ với các số nguyên $k \ge 0$, và $A$ là một tổ hợp của các hàm $\sin (k + \frac12)\omega$. Từ
$$ \sin (k + \tfrac12)\omega - \sin (k - \tfrac12)\omega = 2 \cos k\omega \, \sin \tfrac{\omega}{2} $$
ta thấy bằng quy nạp rằng mỗi hàm đó là $\sin \frac{\omega}{2}$ nhân với một đa thức theo $\cos \omega$.

(b) Lập luận đó cũng dùng được với côsin, và đây là @exr:fltr-type-two.
:::

Các không điểm này không phụ thuộc vào giá trị của các hệ số. Một bộ lọc thông thấp phải có $A(0) \approx 1$, nên nó thuộc loại I hoặc II. Một bộ lọc thông cao cần $A(\pi) \approx 1$, nên nó thuộc loại I hoặc IV. Vì vậy bộ lọc cho cuộc điện thoại có một số lẻ hệ số, nếu ta muốn tính đối xứng. Loại III hợp với bộ lọc Hilbert của @prop:ltis-hilbert-filter, có đáp ứng đổi dấu tại $0$ và tại $\pi$.

::: example ex:fltr-types (Mỗi loại một bộ lọc)
@fig:fltr-types cho thấy bốn bộ lọc ngắn, tất cả đều có độ lợi lớn nhất bằng $1$.

| Loại | Hệ số | Biên độ | Không điểm bắt buộc |
| --- | --- | --- | --- |
| I | $\frac16 (1, 4, 1)$ | $\frac13 (2 + \cos \omega)$ | không có |
| II | $\frac18 (1, 3, 3, 1)$ | $\cos^3 \frac{\omega}{2}$ | $\pi$ |
| III | $\frac12 (1, 0, -1)$ | $\sin \omega$ | $0$ và $\pi$ |
| IV | $\frac18 (-1, 3, -3, 1)$ | $\sin^3 \frac{\omega}{2}$ | $0$ |

Với loại II, tổng @eq:fltr-symmetric là $\frac14 \cos \frac{3\omega}{2} + \frac34 \cos \frac{\omega}{2}$, và $\cos 3t = 4 \cos^3 t - 3 \cos t$ cho cột thứ ba.
:::

::: figure fig:fltr-types {fig=c6-fltr-types width=1}
Các hệ số (a) đến (d) của bốn bộ lọc trong @ex:fltr-types và biên độ (e) đến (h) của chúng. Các chấm lớn đánh dấu những không điểm mà loại của bộ lọc bắt buộc phải có.
:::

Một bộ lọc thông thấp $h$ loại I có một bộ lọc đi cặp. Bộ lọc $S^{M/2} \delta - h$ có biên độ $1 - A$, nên nó là một bộ lọc thông cao với hai sai số đổi chỗ cho nhau.

::: check chk:fltr-linear-phase
1. Bộ lọc $(1, -1)$ thuộc loại nào? Không điểm nào là bắt buộc?
2. Một bộ lọc loại I có 91 hệ số và chạy ở 8000 mẫu mỗi giây. Đầu ra muộn bao nhiêu miligiây?
3. Cho $h$ và $g$ đối xứng với $M + 1$ và $N + 1$ hệ số. Vì sao $h * g$ đối xứng? $h * h$ thuộc loại nào khi $h$ thuộc loại IV?
:::
