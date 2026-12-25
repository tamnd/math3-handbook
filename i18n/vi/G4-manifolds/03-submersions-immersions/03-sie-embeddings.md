---
title: Phép nhúng
source: content/G4-manifolds/03-submersions-immersions/03-sie-embeddings.md
source_hash: "44d1b5a9"
translator: agent
reviewed_by: ""
---

Một phép dìm đơn ánh đặt một bản sao của $M$ vào $N$, không có góc và không có điểm tự cắt. Bản sao đó vẫn có thể không tốt. Ảnh có thể quay lại gần chính nó, khiến tôpô của ảnh như một tập con của $N$ không phải là tôpô của $M$. Mục này đặt tên cho trường hợp tốt và cho hai ví dụ về trường hợp xấu.

## Phép nhúng trơn

::: definition def:sie-smooth-embedding (Phép nhúng trơn)
Một **phép nhúng trơn** là một ánh xạ trơn $F \colon M \to N$ vừa là một phép dìm vừa là một [[top-embedding|phép nhúng tôpô]], tức là một phép đồng phôi từ $M$ lên không gian con $F(M)$ của $N$ (@def:tmap-embedding).
:::

::: lean def:sie-smooth-embedding
:::

Hai điều kiện này độc lập với nhau. Điểm lùi $t \mapsto (t^2, t^3)$ của @sec:sie-rank là một phép nhúng tôpô từ $\mathbb{R}$ vào $\mathbb{R}^2$, với ánh xạ ngược liên tục $(x, y) \mapsto y^{1/3}$ trên ảnh của nó, nhưng nó không phải là phép dìm tại $0$. Hai ví dụ dưới đây là các phép dìm đơn ánh nhưng không phải là phép nhúng tôpô.

Hình số tám $\beta(t) = (\sin 2t, \sin t)$ của @ex:sie-figure-eight, trên khoảng $(-\pi, \pi)$, là một phép dìm đơn ánh. Ảnh $E$ của nó là cả đường cong, với gốc tọa độ $\beta(0) = (0, 0)$ là điểm tự cắt. Khi $t \to \pm\pi$, điểm $\beta(t)$ quay lại gốc tọa độ theo nhánh kia.

::: proposition prop:sie-figure-eight (Hình số tám không phải là phép nhúng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Phép dìm đơn ánh $\beta \colon (-\pi, \pi) \to \mathbb{R}^2$, $\beta(t) = (\sin 2t, \sin t)$, không phải là một phép nhúng trơn.
:::

::: proof
Ảnh $E = \beta\big( (-\pi, \pi) \big)$ cũng là ảnh $\beta\big( [-\pi, \pi] \big)$ của một khoảng compact, vì $\beta(\pm\pi) = (0, 0) = \beta(0)$. Vậy $E$ compact. Khoảng $(-\pi, \pi)$ không compact. Vậy $\beta$ không phải là một phép đồng phôi lên $E$.

Chứng minh thứ hai chỉ ra chỗ hỏng, và @fig:sie-figure-eight vẽ nó. Tập $I = (-0.2, 0.2)$ mở trong $(-\pi, \pi)$. Nếu $\beta$ là một phép đồng phôi lên $E$ thì tập $\beta(I)$ sẽ mở trong $E$, nên sẽ có một đĩa $D$ quanh gốc tọa độ với $D \cap E \subseteq \beta(I)$. Nhưng $\beta(t) \to (0, 0)$ khi $t \to \pi$, nên $D$ chứa các điểm $\beta(t)$ với $t$ gần $\pi$, và các điểm này không nằm trong $\beta(I)$ vì $\beta$ là đơn ánh.
:::

::: figure fig:sie-figure-eight {fig=g4-sie-figure-eight width=1.0}
Hình số tám không phải là phép nhúng. (a) Ảnh $E$ của $\beta(t) = (\sin 2t, \sin t)$ và một đĩa quanh gốc tọa độ. Đĩa cắt $E$ theo một cung ngắn qua $\beta(0)$, và còn theo hai cung đến từ hai đầu của khoảng. (b) Nghịch ảnh của đĩa trong $(-\pi, \pi)$: ba khoảng, một ở giữa và hai ở hai đầu.
:::

Trong hình, nghịch ảnh của mỗi đĩa quanh gốc tọa độ gồm ba mảnh của $(-\pi, \pi)$, hai trong số đó ở hai đầu. Vậy tôpô của $E$ gần gốc tọa độ không phải là tôpô của khoảng.

## Đường thẳng trù mật trên mặt xuyến

Mặt xuyến $T^2 = S^1 \times S^1 \subseteq \mathbb{C}^2$ là một đa tạp có số chiều $2$. Một đường thẳng có hệ số góc vô tỉ quấn quanh nó và không bao giờ khép lại, như @fig:sie-dense-line cho thấy.

::: proposition prop:sie-dense-line (Đường thẳng trù mật) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $\alpha$ là một số vô tỉ và cho $\gamma \colon \mathbb{R} \to T^2$, $\gamma(t) = \big( e^{2\pi i t}, e^{2\pi i \alpha t} \big)$. Khi đó $\gamma$ là một phép dìm đơn ánh, ảnh của nó trù mật trong $T^2$, và $\gamma$ không phải là một phép nhúng trơn.
:::

::: proof
*Phép dìm.* Vận tốc $\gamma'(t) = \big( 2\pi i e^{2\pi i t}, 2\pi i\alpha e^{2\pi i \alpha t} \big)$ khác không.

*Đơn ánh.* Nếu $\gamma(s) = \gamma(t)$ thì $s - t$ và $\alpha(s - t)$ là các số nguyên. Nếu $s \neq t$ thì $\alpha = \alpha(s - t)/(s - t)$ là số hữu tỉ, vô lý. Vậy $s = t$.

*Trù mật.* Với một số nguyên $k$, gọi $\{k\alpha\}$ là phần lẻ của $k\alpha$. Các số $\{k\alpha\}$ với $k \in \mathbb{Z}$ đôi một khác nhau, theo cùng lập luận đó. Cố định $N \ge 1$. Trong $N + 1$ số $\{k\alpha\}$ với $0 \le k \le N$, có hai số nằm trong cùng một khoảng $[j/N, (j+1)/N)$, theo nguyên lý chuồng bồ câu. Hiệu của chúng cho một số nguyên $q$ với $0 < |q| \le N$ và $\{q\alpha\}$ nằm trong $(0, 1/N)$ hoặc $(1 - 1/N, 1)$. Vậy các bội của $q\alpha$ theo môđun $1$ có bước ngắn hơn $1/N$, và chúng gặp mọi khoảng có độ dài $1/N$. Bây giờ lấy một điểm $(e^{2\pi i a}, e^{2\pi i b})$ của $T^2$. Các điểm $\gamma(a + k)$ với $k \in \mathbb{Z}$ là $(e^{2\pi i a}, e^{2\pi i (\alpha a + \alpha k)})$, và các góc thứ hai $\alpha a + \alpha k$ đến gần $b$ trong phạm vi $1/N$ theo môđun $1$. Vì $N$ tùy ý, điểm đó là giới hạn của các điểm của $\gamma(\mathbb{R})$.

*Không phải phép nhúng.* Cho $I = (-1/2, 1/2)$. Khi đó $\gamma(I)$ không mở trong ảnh $\gamma(\mathbb{R})$. Mỗi lân cận của $\gamma(0)$ trong $T^2$ chứa các điểm $\gamma(t)$ với $|t| \ge 1/2$. Theo lập luận trù mật áp dụng với $a = 0$, $b = 0$, có các số nguyên $k \ne 0$ sao cho $\alpha k$ gần một số nguyên tùy ý, và khi đó $\gamma(k)$ gần $\gamma(0)$.
:::

::: figure fig:sie-dense-line {fig=g4-sie-dense-line width=1.0}
Đường thẳng $\gamma(t)$ có hệ số góc $\alpha = \sqrt{2}$ trên mặt xuyến, vẽ trong hình vuông $[0, 1)^2$ của các góc chia cho $2\pi$, với $0 \le t \le 3$, $10$ và $40$. Các đoạn thẳng xích lại gần nhau hơn khi $t$ tăng, và ảnh gặp mọi ô nhỏ của hình vuông.
:::

Ảnh của $\gamma$ có cùng các điểm với một tập con trù mật của $T^2$, nhưng như một đa tạp thì nó là một đường thẳng. Tôpô của $T^2$ không thấy được điều này, vì mỗi tập mở của $T^2$ cắt ảnh theo vô hạn cung ngắn.

## Phép dìm đơn ánh riêng

Tính compact, hay tổng quát hơn là tính riêng, loại trừ cả hai ví dụ. Nhắc lại rằng một ánh xạ liên tục là [[proper-map|ánh xạ riêng]] khi nghịch ảnh của mỗi tập compact là compact (@def:tcpt-proper).

::: theorem thm:sie-proper-embedding (Phép dìm đơn ánh riêng là phép nhúng)
Cho $F \colon M \to N$ là một phép dìm đơn ánh. Nếu $F$ riêng thì $F$ là một phép nhúng trơn và $F(M)$ đóng trong $N$. Nói riêng, mọi phép dìm đơn ánh của một đa tạp compact là một phép nhúng trơn.
:::

::: proof
Một đa tạp là Hausdorff và compact địa phương. Một ánh xạ riêng vào một không gian Hausdorff compact địa phương là ánh xạ đóng, theo @prop:tcpt-proper-closed. Vậy $F$ biến tập đóng thành tập đóng, và $F(M)$ đóng. Ánh xạ $F \colon M \to F(M)$ là một song ánh liên tục, và nó biến các tập đóng của $M$ thành các tập đóng trong $N$, do đó đóng trong $F(M)$. Vậy ánh xạ ngược của nó liên tục, và $F$ là một phép đồng phôi lên $F(M)$. Nếu $M$ compact thì nghịch ảnh của một tập compact $K$ là một tập con đóng của $M$, vì $K$ đóng trong không gian Hausdorff $N$, nên nó compact và $F$ riêng.
:::

::: lean thm:sie-proper-embedding
:::

Tính đơn ánh là cần thiết. Ánh xạ $S^1 \to \mathbb{R}^2$, $e^{it} \mapsto (\sin 2t, \sin t)$, là một phép dìm của một đa tạp compact, nhưng nó không đơn ánh, vì $e^{i0}$ và $e^{i\pi}$ đều đi tới gốc tọa độ. Ánh xạ $(e^{iu}, e^{iv}) \mapsto X(u, v)$ từ $S^1 \times S^1$ vào $\mathbb{R}^3$, với $X$ là mặt xuyến của @eq:sie-upright-torus, là đơn ánh, và nó là một phép dìm vì $\partial X/\partial u$ và $\partial X/\partial v$ độc lập tuyến tính. Theo @thm:sie-proper-embedding, nó là một phép nhúng trơn.

Tính riêng là điều kiện đủ, không phải điều kiện cần. Phép bao hàm khoảng mở $(0, 1)$ vào $\mathbb{R}$ là một phép nhúng trơn, vì $(0, 1)$ có tôpô con. Nó không riêng: nghịch ảnh của $[0, 1]$ là $(0, 1)$, không compact.

::: check chk:sie-embeddings
1. $t \mapsto (t, |t|)$ có phải là một phép nhúng trơn từ $\mathbb{R}$ vào $\mathbb{R}^2$ không?
2. Ánh xạ $t \mapsto (\cos t, \sin t)$ từ $(0, 2\pi)$ vào $\mathbb{R}^2$ có phải là một phép nhúng trơn không? Nó có riêng không?
3. Trong @prop:sie-dense-line, điều gì hỏng nếu $\alpha = 1/2$?
:::
