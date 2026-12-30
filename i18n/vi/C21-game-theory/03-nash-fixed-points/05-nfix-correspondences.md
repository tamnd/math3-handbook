---
title: "Ánh xạ đa trị"
source: content/C21-game-theory/03-nash-fixed-points/05-nfix-correspondences.md
source_hash: "5277945a"
translator: agent
reviewed_by: ""
---

Trong trò khớp đồng xu, các phản ứng hỗn hợp tốt nhất của người chơi hàng đối với hỗn hợp $q$ của người chơi cột là $p = 1$ khi $q > \frac12$, mọi $p \in [0, 1]$ khi $q = \frac12$, và $p = 0$ khi $q < \frac12$. Tại $q = \frac12$ có cả một khoảng các phản ứng tốt nhất, và không hàm liên tục nào chọn được một phản ứng trong số đó với mỗi $q$. Chứng minh của chính Nash làm việc với toàn bộ tập các phản ứng tốt nhất. Mục này cho ngôn ngữ để nói về các ánh xạ như vậy.

::: definition def:nfix-correspondence (Ánh xạ đa trị) {lean="none: không dự định nối với Lean"}
Cho $X \subseteq \mathbb{R}^d$ và $Y \subseteq \mathbb{R}^e$. Một **ánh xạ đa trị** $F$ từ $X$ vào $Y$, viết là $F \colon X \rightrightarrows Y$, gán cho mỗi $x \in X$ một tập $F(x) \subseteq Y$. Đồ thị của nó là $\operatorname{Gr} F = \{ (x, y) \in X \times Y : y \in F(x) \}$. Một điểm bất động của $F \colon X \rightrightarrows X$ là một điểm $x$ với $x \in F(x)$.
:::

Một ánh xạ đa trị còn được gọi là một hàm đa trị. Một hàm $f$ cho ánh xạ đa trị $x \mapsto \{ f(x) \}$, và một điểm bất động của $f$ là một điểm bất động của ánh xạ đa trị này.

::: definition def:nfix-closed-graph (Đồ thị đóng) {lean="none: không dự định nối với Lean"}
Một ánh xạ đa trị $F \colon X \rightrightarrows Y$ có **đồ thị đóng** nếu với mọi dãy $x_k \to x$ trong $X$ và $y_k \to y$ trong $Y$ với $y_k \in F(x_k)$ với mọi $k$, ta có $y \in F(x)$.
:::

::: definition def:nfix-hemicontinuous (Tính nửa liên tục theo Berge) {lean="none: Mathlib định nghĩa UpperHemicontinuous bằng các tập mở"}
Cho $F \colon X \rightrightarrows Y$ và $x \in X$.

1. $F$ là **nửa liên tục trên theo Berge** tại $x$ nếu với mọi dãy $x_k \to x$ trong $X$ và mọi $y_k \in F(x_k)$, có một dãy con của $(y_k)$ hội tụ về một điểm của $F(x)$.
2. $F$ là **nửa liên tục dưới theo Berge** tại $x$ nếu với mọi $y \in F(x)$ và mọi dãy $x_k \to x$ trong $X$, có các điểm $y_k \in F(x_k)$, với mọi $k$ đủ lớn, sao cho $y_k \to y$.

$F$ là nửa liên tục trên hay dưới theo Berge nếu nó như vậy tại mọi điểm của $X$.
:::

Lấy dãy hằng $x_k = x$ trong phần 1. Khi đó mọi dãy trong $F(x)$ có một dãy con hội tụ trong $F(x)$. Vậy một $F$ nửa liên tục trên theo Berge có các giá trị compact, theo @thm:bolzano-weierstrass-rn và @thm:heine-borel. Với một hàm, cả hai loại nửa liên tục theo Berge đều có nghĩa là liên tục. Ví dụ, nếu $x \mapsto \{ f(x) \}$ nửa liên tục trên theo Berge và $x_k \to x$, thì mọi dãy con của $(f(x_k))$ có một dãy con nữa hội tụ về $f(x)$, nên $f(x_k) \to f(x)$.

Hai ánh xạ đa trị của @fig:nfix-hemicontinuity cho thấy hai khái niệm này khác nhau. Mọi giá trị của $F_1$ nằm trong $[0, 1] = F_1(0)$, nên $F_1$ nửa liên tục trên theo Berge tại $0$, và gần mỗi $x \ne 0$ nó là hằng. Nhưng $1 \in F_1(0)$, còn các điểm $x_k = 1/k$ chỉ có $0 \in F_1(x_k)$, nên $F_1$ không nửa liên tục dưới theo Berge tại $0$. Với $F_2$, điểm $0$ nằm trong mọi giá trị, điều này cho tính nửa liên tục dưới theo Berge tại các điểm $x \le 0$, và gần mỗi $x > 0$ nó là hằng. Nhưng $x_k = 1/k$ và $y_k = 1$ cho giới hạn $1 \notin F_2(0)$, nên $F_2$ không nửa liên tục trên theo Berge tại $0$.

::: figure fig:nfix-hemicontinuity {fig=c21-nfix-hemicontinuity width=0.85}
Hai ánh xạ đa trị từ $[-1, 1]$ vào $[0, 1]$, với đồ thị của chúng có màu nhấn. Bên trái: $F_1(x) = \{ 0 \}$ khi $x \ne 0$ và $F_1(0) = [0, 1]$. Giá trị nhảy lên tại $0$; $F_1$ nửa liên tục trên theo Berge và không nửa liên tục dưới theo Berge. Bên phải: $F_2(x) = \{ 0 \}$ khi $x \le 0$ và $F_2(x) = [0, 1]$ khi $x > 0$. Giá trị nhảy lên tại các điểm bên phải $0$; $F_2$ nửa liên tục dưới theo Berge và không nửa liên tục trên theo Berge.
:::

Mathlib định nghĩa tính nửa liên tục trên theo Berge bằng các tập mở: với mỗi tập mở $U \supseteq F(x)$, các giá trị $F(x')$ nằm trong $U$ với mọi $x'$ gần $x$. Với các giá trị compact, hai định nghĩa trùng nhau (@exr:nfix-not-uhc, phần 2). Mathlib dùng tên `UpperHemicontinuous`, và `LowerHemicontinuous` cho khái niệm kia.

::: proposition prop:nfix-closed-graph (Đồ thị đóng và tính nửa liên tục trên theo Berge) {lean="none: không dự định nối với Lean"}
Cho $F \colon X \rightrightarrows Y$. Nếu $F$ nửa liên tục trên theo Berge, thì nó có đồ thị đóng. Nếu $Y$ compact và $F$ có đồ thị đóng, thì $F$ nửa liên tục trên theo Berge.
:::

::: proof
Cho $F$ nửa liên tục trên theo Berge, và cho $x_k \to x$, $y_k \to y$ với $y_k \in F(x_k)$. Một dãy con của $(y_k)$ hội tụ về một điểm của $F(x)$. Điểm này là giới hạn $y$, nên $y \in F(x)$.

Cho $Y$ compact, cho $F$ có đồ thị đóng, và cho $x_k \to x$ trong $X$ với $y_k \in F(x_k)$. Theo @thm:bolzano-weierstrass-rn, một dãy con của $(y_k)$ hội tụ, và giới hạn $y$ của nó nằm trong $Y$ vì $Y$ đóng. Đồ thị đóng cho $y \in F(x)$.
:::

Nếu $Y$ không compact thì chiều ngược lại sai (@exr:nfix-not-uhc).

## Định lý cực đại

Một người chơi làm cực đại một lợi ích trên một tập các lựa chọn, và cả hai có thể phụ thuộc vào một tham số. **Định lý cực đại** cho biết các lựa chọn tốt nhất phụ thuộc vào tham số như thế nào.

::: proposition prop:nfix-maximum (Định lý cực đại) {lean="none: không dự định nối với Lean"}
Cho $\Theta \subseteq \mathbb{R}^p$ và $X \subseteq \mathbb{R}^d$, cho $C \colon \Theta \rightrightarrows X$ nửa liên tục trên và nửa liên tục dưới theo Berge với các giá trị khác rỗng, và cho $f \colon \Theta \times X \to \mathbb{R}$ liên tục. Đặt
$$ m(\theta) = \max_{x \in C(\theta)} f(\theta, x) , \qquad M(\theta) = \{ x \in C(\theta) : f(\theta, x) = m(\theta) \} . $$
Khi đó $m$ liên tục, và $M \colon \Theta \rightrightarrows X$ nửa liên tục trên theo Berge với các giá trị compact khác rỗng.
:::

::: proof
Mỗi $C(\theta)$ compact và khác rỗng, nên giá trị lớn nhất tồn tại theo @thm:extreme-value-rn, và $M(\theta)$ khác rỗng. Nó là một tập con đóng của $C(\theta)$, nên nó compact.

$M$ nửa liên tục trên theo Berge. Cho $\theta_k \to \theta$ và $x_k \in M(\theta_k)$. Theo tính nửa liên tục trên theo Berge của $C$, một dãy con $x_{k_j}$ hội tụ về một $x \in C(\theta)$ nào đó. Cho $x' \in C(\theta)$. Theo tính nửa liên tục dưới theo Berge của $C$, có các $x'_k \in C(\theta_k)$ với mọi $k$ đủ lớn sao cho $x'_k \to x'$. Khi đó $f(\theta_{k_j}, x_{k_j}) \ge f(\theta_{k_j}, x'_{k_j})$, và qua giới hạn $f(\theta, x) \ge f(\theta, x')$. Vậy $x \in M(\theta)$.

$m$ liên tục. Nếu không, có $\varepsilon > 0$ và $\theta_k \to \theta$ với $| m(\theta_k) - m(\theta) | \ge \varepsilon$ với mọi $k$. Chọn $x_k \in M(\theta_k)$. Vì $M$ nửa liên tục trên theo Berge, một dãy con $x_{k_j}$ hội tụ về một $x \in M(\theta)$ nào đó. Khi đó $m(\theta_{k_j}) = f(\theta_{k_j}, x_{k_j}) \to f(\theta, x) = m(\theta)$, điều này sai.
:::

## Các phản ứng tốt nhất

Cho $G$ là một trò chơi hữu hạn. **Ánh xạ phản ứng tốt nhất** của người chơi $i$ là
$$ B_i(\sigma_{-i}) = \{ \sigma_i \in \Delta(S_i) : u_i(\sigma_i, \sigma_{-i}) \ge u_i(\tau_i, \sigma_{-i}) \text{ với mọi } \tau_i \in \Delta(S_i) \} . $$
Theo @prop:sgam-multilinear, phần 4, $B_i(\sigma_{-i})$ là tập các chiến lược hỗn hợp có giá nằm trong $\mathrm{BR}_i(\sigma_{-i})$ của @def:sgam-best-response. Nó là bao lồi của các chiến lược thuần này, nên nó khác rỗng, lồi và compact. Áp dụng @prop:nfix-maximum với $\Theta = \prod_{j \ne i} \Delta(S_j)$, với ánh xạ đa trị hằng $C(\sigma_{-i}) = \Delta(S_i)$, ánh xạ này nửa liên tục trên và nửa liên tục dưới theo Berge, và với $f = u_i$. Vậy $B_i$ nửa liên tục trên theo Berge, và theo @prop:nfix-closed-graph nó có đồ thị đóng.

Đặt $B(\sigma) = B_1(\sigma_{-1}) \times \dots \times B_n(\sigma_{-n})$. Khi đó $B \colon \Sigma \rightrightarrows \Sigma$ có các giá trị lồi compact khác rỗng và có đồ thị đóng, vì một giới hạn trong tích là một giới hạn trong mỗi thừa số. Theo @def:sgam-nash-equilibrium, một bộ chiến lược $\sigma$ là một cân bằng khi và chỉ khi $\sigma \in B(\sigma)$. Vậy các cân bằng là các điểm bất động của $B$. Trong trò khớp đồng xu, đồ thị của $B_1$ là bậc thang của đoạn văn đầu, với một đoạn thẳng đứng tại $q = \frac12$. Đồ thị này đóng, và $B_1$ không nửa liên tục dưới theo Berge tại $q = \frac12$.

::: check chk:nfix-correspondences
1. $F(x) = [0, |x|]$ trên $\mathbb{R}$ có nửa liên tục trên theo Berge không? Có nửa liên tục dưới theo Berge không?
2. Vì sao @prop:nfix-maximum cần tính nửa liên tục dưới theo Berge của $C$? Thử với $C = F_1$ của @fig:nfix-hemicontinuity và $f(\theta, x) = x$.
:::
