---
title: "Đo các tập mỏng"
source: content/N6-measure/13-hausdorff/01-haus-thin.md
source_hash: "39e00733"
translator: agent
reviewed_by: ""
---

Ta làm lại ba phép tính của @fig:haus-opening với $k$ mảnh thay cho các số trong hình. Với mỗi tập, ta phủ nó bằng các tập nhỏ $U_1, U_2, \dots$ có đường kính $d_j$, và xét tổng $\sum_j d_j^{\,s}$ với một số mũ $s \ge 0$.

Một phần tư đường tròn. Cắt nó thành $k$ cung có góc $\pi/(2k)$. Mỗi cung nằm trong hình tròn có đường kính là dây cung của nó, có độ dài $2 \sin(\pi/(4k))$. Vậy
$$ \sum_j d_j = 2k \sin\frac{\pi}{4k} \to \frac{\pi}{2}, \qquad \sum_j d_j^{\,2} = 4k \sin^2 \frac{\pi}{4k} \to 0 . $$
Với $s = 1$ các tổng dần tới độ dài của cung, và với $s = 2$ chúng dần tới $0$, diện tích của cung.

Hình vuông. Cắt hình vuông đơn vị thành $k^2$ hình vuông có cạnh $1/k$ và đường kính $\sqrt2/k$. Khi đó $\sum_j d_j^{\,2} = k^2 \cdot 2/k^2 = 2$ với mọi $k$, còn $\sum_j d_j = \sqrt2 \, k \to \infty$. Với $s > 2$ tổng $2^{s/2} k^{2 - s}$ dần tới $0$.

Tập Cantor. Bước $C_k$ của @def:cpt-cantor-set có $2^k$ khoảng có độ dài $3^{-k}$, và chúng phủ tập Cantor $C$. Vậy
$$ \sum_j d_j^{\,s} = 2^k \, 3^{-ks} = \big( 2 \cdot 3^{-s} \big)^k . $$
Tổng này dần tới $\infty$ nếu $2 \cdot 3^{-s} > 1$, và dần tới $0$ nếu $2 \cdot 3^{-s} < 1$. Hai trường hợp gặp nhau tại $3^s = 2$, tức là tại $s = \log 2/\log 3 \approx 0.6309$, nơi mọi tổng bằng $1$.

Vậy mỗi tập có một số mũ mà tại đó các tổng của nó không bùng nổ cũng không dần tới $0$: số mũ $1$ cho cung, $2$ cho hình vuông, và $\log 2/\log 3$ cho tập Cantor. Số chiều Hausdorff làm cho điều này chính xác. Lập luận còn một chỗ hở: ta dùng một phủ cho mỗi $k$, và một phủ khéo hơn có thể cho các tổng nhỏ hơn. Vậy các phủ chỉ cho cận trên. Một cận dưới cần một lập luận về mọi phủ, và @sec:haus-self-similar đưa ra một lập luận như vậy.

::: check chk:haus-thin
1. Với phủ của $C$ bằng $C_k$, tìm $\sum_j d_j$. Giới hạn của nó khớp với sự kiện nào của Chương 3?
2. Phủ $[0, 1]$ bằng $k$ khoảng có độ dài $1/k$. Tìm $\sum_j d_j^{\,s}$ với $s = \frac12$, $1$ và $2$, và các giới hạn của chúng.
3. Vì sao các phủ của mục này chỉ cho cận trên?
:::
