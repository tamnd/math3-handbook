---
title: "Định lý về tính hoành"
source: content/G9-differential-topology/02-transversality/04-trnv-theorem.md
source_hash: "c785d9f8"
translator: agent
reviewed_by: ""
---

Với một ánh xạ $f \colon M \to \mathbb{R}^K$, các ánh xạ tịnh tiến $f + \mathbf{s}$ tạo thành một họ hoành. Khi đích là một đa tạp $N$, ta tịnh tiến trong $\mathbb{R}^K$ rồi đẩy kết quả trở lại $N$. **Định lý đồng luân về tính hoành** thay đổi $f$ ở mọi nơi. **Định lý mở rộng về tính hoành** giữ nguyên $f$ ở những nơi nó đã tốt.

## Họ ánh xạ

Cho $N \subseteq \mathbb{R}^K$ là một tập con đóng, với phép co rút $\rho \colon U \to N$ của @lem:trnv-retraction. Cho $f \colon X \to N$ là một ánh xạ trơn và cho $\delta \colon X \to (0, \infty)$ là một hàm liên tục. Lấy hàm trơn $\eta > 0$ của @eq:trnv-eta: nếu $|u - f(x)| \leq \eta(x)$ thì $u \in U$ và $|\rho(u) - f(x)| < \delta(x)$. Gọi $B$ là quả cầu đơn vị mở của $\mathbb{R}^K$ và đặt
$$ F \colon X \times B \to N , \qquad F(x, \mathbf{s}) = \rho\bigl( f(x) + \eta(x) \mathbf{s} \bigr) . $$ {#eq:trnv-family}
Khi đó $F(x, \mathbf{0}) = f(x)$. Với $x$ cố định, ánh xạ $\mathbf{s} \mapsto F(x, \mathbf{s})$ là một phép ngập, vì nó là một phép đồng dạng, tiếp theo là $\rho$. Vậy $F$ và $\partial F$ là các phép ngập, và chúng hoành với mọi đa tạp con của $N$.

::: theorem thm:trnv-homotopy (Định lý đồng luân về tính hoành) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $f \colon X \to N$ là một ánh xạ trơn và cho $Z_1, Z_2, \dots$ là hữu hạn hoặc đếm được đa tạp con của $N$. Cho $\delta \colon X \to (0, \infty)$ là một hàm liên tục. Khi đó có một ánh xạ trơn $g \colon X \to N$, đồng luân trơn với $f$ qua một đồng luân $H$ với $|H(x, t) - f(x)| < \delta(x)$, sao cho $g$ và $\partial g$ hoành với mỗi $Z_i$.
:::

::: proof
Theo @thm:trnv-parametric, với hầu hết mọi $\mathbf{s} \in B$, các ánh xạ $F(\cdot, \mathbf{s})$ và $\partial F(\cdot, \mathbf{s})$ hoành với mỗi $Z_i$. Chọn một $\mathbf{s}$ như vậy và đặt $g = F(\cdot, \mathbf{s})$ và $H(x, t) = F(x, h(t) \mathbf{s})$, trong đó $h$ là hàm bậc thang trơn của @lem:pou-step.
:::

Một ánh xạ liên tục $f$ trước hết được làm trơn nhờ @thm:trnv-whitney-approximation. Các đa tạp con $Z_i$ không nhất thiết đóng và có thể gặp nhau.

## Giữ lại những gì đã tốt

Trong nhiều chứng minh, một ánh xạ đã tốt sẵn trên một tập đóng $C$, thường là trên biên, và không được thay đổi ở đó. Trước hết ta cần biết rằng ánh xạ này tốt ở gần $C$.

::: lemma lem:trnv-open-points (Các điểm tốt tạo thành một tập mở) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $Z \subseteq N$ là một đa tạp con và là một tập con đóng, và cho $f \colon X \to N$ là một ánh xạ trơn. Tập các điểm của $X$ mà tại đó $f$ hoành với $Z$ là tập mở trong $X$. Tập các điểm của $\partial X$ mà tại đó $\partial f$ hoành với $Z$ là tập mở trong $\partial X$.
:::

::: proof
Cho $f$ hoành với $Z$ tại $x$. Nếu $f(x) \notin Z$ thì $f$ không gặp $Z$ ở gần $x$, vì $Z$ đóng. Nếu $f(x) \in Z$, lấy một phép ngập $\Phi \colon V \to \mathbb{R}^k$ với $Z \cap V = \Phi^{-1}(\mathbf{0})$ như trong chứng minh của @thm:trnv-preimage-boundary. Ở đó, $f$ hoành với $Z$ tại một điểm $x'$ của $f^{-1}(Z \cap V)$ khi và chỉ khi $d(\Phi \circ f)_{x'}$ có hạng $k$. Một ánh xạ tuyến tính toàn ánh vẫn là toàn ánh sau một thay đổi nhỏ, nên điều này đúng với mọi $x'$ gần $x$. Khẳng định về $\partial f$ là chính khẳng định vừa chứng minh, áp dụng cho đa tạp $\partial X$.
:::

::: theorem thm:trnv-extension (Định lý mở rộng về tính hoành) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $Z \subseteq N$ là một đa tạp con và là một tập con đóng, cho $C \subseteq X$ là một tập đóng, và cho $f \colon X \to N$ là một ánh xạ trơn. Giả sử $f$ hoành với $Z$ tại các điểm của $C$, và $\partial f$ hoành với $Z$ tại các điểm của $C \cap \partial X$. Cho $\delta \colon X \to (0, \infty)$ là một hàm liên tục. Khi đó có một ánh xạ trơn $g \colon X \to N$ và một đồng luân trơn $H$ từ $f$ đến $g$ với $|H(x, t) - f(x)| < \delta(x)$, sao cho

1. $g \pitchfork Z$ và $\partial g \pitchfork Z$;
2. $H(x, t) = f(x)$ với mọi $t$ và mọi $x$ trong một lân cận của $C$, nên ở đó $g = f$.
:::

@fig:trnv-extension minh họa phương pháp này trên một khoảng: phép đẩy được tắt ở gần $C$.

::: figure fig:trnv-extension {fig=g9-trnv-extension width=1.0}
Một hàm $f$ trên một khoảng $X$ với $Z = \{0\}$. (a) Trên $C$, đồ thị cắt mức $0$ theo một góc. Bên ngoài $C$, đồ thị tiếp xúc với mức này tại một điểm. (b) Nhân tử $\gamma$ bằng $0$ ở gần $C$ và bằng $1$ ở cách xa $C$. (c) Hàm $g = f + s\gamma^2$ bằng $f$ ở gần $C$ và hoành với $Z$ ở mọi nơi. Đường nét đứt là đồ thị của $f$.
:::

::: proof
Theo @lem:trnv-open-points, tập $T$ các điểm mà tại đó $f$ hoành với $Z$ là tập mở. Tập $L$ các điểm của $\partial X$ mà tại đó $\partial f$ không hoành với $Z$ là tập đóng trong $\partial X$, nên nó đóng trong $X$. Do đó $O = T \setminus L$ là tập mở, và $C \subseteq O$. Chọn một hàm trơn $\gamma \colon X \to [0, 1]$ bằng $0$ trên một lân cận của $C$ và bằng $1$ trên tập đóng $X \setminus O$. Với $F$ của @eq:trnv-family, đặt
$$ G(x, \mathbf{s}) = F(x, \gamma(x)^2 \mathbf{s}) . $$ {#eq:trnv-family-fixed}
Ta chứng tỏ $G$ và $\partial G$ hoành với $Z$ trên $X \times B$. Nếu $\gamma(x) \neq 0$ thì $\mathbf{s} \mapsto G(x, \mathbf{s})$ là một phép ngập, nên tại $(x, \mathbf{s})$, $G$ và $\partial G$ hoành với mọi đa tạp con. Nếu $\gamma(x) = 0$ thì đạo hàm của $\gamma^2$ tại $x$ bằng $0$, nên $dG$ tại $(x, \mathbf{s})$ đưa $(v, \mathbf{w})$ tới $df_x(v)$. Một điểm $x$ như vậy nằm trong $O$. Vậy $f$ hoành với $Z$ tại $x$, và $\partial f$ cũng vậy nếu $x \in \partial X$. Do đó tại $(x, \mathbf{s})$ ánh xạ $G$ hoành với $Z$, và trong trường hợp $x \in \partial X$ thì $\partial G$ cũng hoành với $Z$.

Theo @thm:trnv-parametric, có một $\mathbf{s} \in B$ cho ta ánh xạ $g = G(\cdot, \mathbf{s})$ với $g \pitchfork Z$ và $\partial g \pitchfork Z$. Đồng luân là $H(x, t) = G(x, h(t) \mathbf{s})$. Ở nơi $\gamma = 0$, đồng luân này là hằng.
:::

::: corollary cor:trnv-fixed-boundary (Biên được giữ cố định) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $Z \subseteq N$ là một đa tạp con và là một tập con đóng, và cho $f \colon X \to N$ là một ánh xạ trơn với $\partial f \pitchfork Z$. Khi đó $f$ đồng luân trơn với một ánh xạ $g$ có $g \pitchfork Z$, qua một đồng luân là hằng ở gần $\partial X$.
:::

::: proof
Tại một điểm của $\partial X$, ánh xạ $f$ hoành với $Z$ vì $\partial f$ hoành với $Z$. Vậy @thm:trnv-extension áp dụng được với $C = \partial X$.
:::

::: example ex:trnv-not-closed (Vì sao $Z$ phải đóng)
Hàm $f(x) = e^{-1/x^2} \sin(1/x)$, với $f(0) = 0$, là hàm trơn trên $\mathbb{R}$. Hàm này có các cực đại địa phương với giá trị dương ở gần $0$ tùy ý, và các giá trị đó tiến tới $0$. Gọi $Z \subset \mathbb{R}$ là tập các giá trị này. Điểm giới hạn duy nhất $0$ của $Z$ không thuộc $Z$, nên $Z$ là một đa tạp con có số chiều $0$, nhưng nó không đóng. Cho $C = \{0\}$. Vì $f(0) \notin Z$, ánh xạ $f$ hoành với $Z$ tại các điểm của $C$. Nhưng $f$ không hoành với $Z$ tại những điểm gần $0$ tùy ý. Vậy không có ánh xạ nào trùng với $f$ ở gần $C$ mà hoành với $Z$. Định lý đầu tiên của mục này vẫn áp dụng được: có một ánh xạ gần $f$ hoành với $Z$, và nó khác $f$ tại những điểm gần $0$ tùy ý.
:::

::: pitfall pit:trnv-homotopy-members (Một đồng luân hoành có thể đi qua các ánh xạ xấu)
Một đồng luân $H$ có thể hoành với $Z$ khi xem như một ánh xạ trên $X \times [0, 1]$, mặc dù có một ánh xạ $H(\cdot, t)$ không hoành với $Z$. Lấy $H(x, t) = x^2 - \tfrac12 + t$ trên $\mathbb{R}$ và $Z = \{0\}$. Đạo hàm theo $t$ là $1$, nên $H \pitchfork Z$. Nhưng $H(x, \tfrac12) = x^2$ không hoành với $Z$. Đây là đường thẳng của @fig:trnv-opening di chuyển qua đỉnh của parabol. Số điểm có thể thay đổi dọc theo một đồng luân như vậy, ở đây từ $2$ xuống $0$.
:::

::: check chk:trnv-theorem
1. Cho $f \colon S^1 \to N$ là một ánh xạ trơn và cho $Z \subset N$ có đối chiều $2$. Khi đó @thm:trnv-homotopy cho ta điều gì?
2. Vì sao chứng minh của @thm:trnv-extension dùng $\gamma^2$ mà không dùng $\gamma$?
3. Cho $f, g \colon M \to N$ là các ánh xạ trơn đồng luân với nhau và cùng hoành với $Z$, và cho $Z$ đóng. Hãy tìm một đồng luân hoành với $Z$ khi xem như một ánh xạ trên $M \times [0, 1]$.
:::
