---
title: "Liên kết: thời gian trộn"
source: content/D14-computational-complexity/05-randomized-classes/10-bppr-link-mixing.md
source_hash: "4f94abb6"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của P4 Quá trình ngẫu nhiên. Các chương sau không phụ thuộc vào mục này.

## Khe phổ chặn thời gian trộn {#sec:bppr-link-mixing-time link=P4}

Hành trình của @sec:bppr-walks là một xích Markov. Các trạng thái của xích là $n$ đỉnh của một đồ thị $d$-chính quy $G$, và ma trận chuyển của xích là $P = \frac1d A$. Ma trận này đối xứng, nên phân phối đều $\pi$ là phân phối dừng và xích là khả nghịch. Số mà P4 gọi là $\lambda_*$, tức là giá trị tuyệt đối lớn nhất của một trị riêng của $P$ khác với trị riêng thứ nhất, là độ giãn nở phổ $\lambda(G)/d$. Gọi $\Delta(t)$ là khoảng cách biến phân toàn phần lớn nhất giữa $\pi$ và phân phối sau $t$ bước, trên mọi điểm xuất phát. Thời gian trộn $t_{\mathrm{mix}}(\varepsilon)$ là số $t$ nhỏ nhất với $\Delta(t) \leq \varepsilon$ (@def:mixt-mixing-time).

::: proposition prop:bppr-mixing-time (Một cận cho mỗi đồ thị liên thông) {lean="none: dựa trên bổ đề về khe, chưa có trong Mathlib"}
Cho $G$ là một đồ thị $d$-chính quy liên thông có $n \geq 2$ đỉnh và ít nhất một khuyên, và cho $0 < \varepsilon < \frac12$. Khi đó
$$ t_{\mathrm{mix}}(\varepsilon) \leq \Bigl\lceil d n^2 \ln \frac{\sqrt n}{2 \varepsilon} \Bigr\rceil . $$
Nếu $\lambda(G) / d \leq \sigma < 1$, thì có thể thay $d n^2$ bằng $\frac{1}{1 - \sigma}$.
:::

::: proof
Như trong chứng minh của @lem:bppr-converge, phân phối sau $t$ bước từ $u$ là $\frac1n \mathbf{1} + W^t f$ với $\|W^t f\| \leq \sigma^t$. Khoảng cách biến phân toàn phần là một nửa tổng các giá trị tuyệt đối của các phần tử của $W^t f$. Theo bất đẳng thức Cauchy-Schwarz, khoảng cách này không vượt quá $\frac12 \sqrt n \, \sigma^t \leq \frac12 \sqrt n \, e^{-(1 - \sigma) t}$. Giá trị sau cùng không vượt quá $\varepsilon$ nếu $t \geq \frac{1}{1 - \sigma} \ln \frac{\sqrt n}{2 \varepsilon}$. Theo @lem:bppr-walk-gap, ta có thể lấy $\sigma = 1 - \frac{1}{d n^2}$.
:::

Với dãy $30$ phòng, ta có $d = 4$ và $\sigma = \frac12 \bigl( 1 + \cos \frac{\pi}{30} \bigr) = 0.99726$. Với $\varepsilon = \frac14$, cận thứ nhất là $8618$ bước. Cận thứ hai, với khe đúng, là $874$ bước. Các lũy thừa của ma trận cho giá trị đúng là $341$.

Trong một đồ thị giãn nở có $n$ đỉnh, thời gian trộn là $O(\log n)$. Về một cận dưới theo khe, xem @thm:mixt-spectral-bounds.

::: check chk:bppr-link-mixing
1. Đồ thị $G$ có hai đỉnh, một cạnh giữa hai đỉnh ấy, và một khuyên tại mỗi đỉnh. Số $t_{\mathrm{mix}}(\frac14)$ bằng bao nhiêu?
2. Vì sao mệnh đề cần một khuyên?
:::
