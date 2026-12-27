---
title: "Xấp xỉ tế bào"
source: content/G5-algebraic-topology/08-cellular-homology/06-cell-approximation.md
source_hash: "452cf51f"
translator: agent
reviewed_by: ""
---

Một ánh xạ giữa các phức CW có thể cắt ngang các ô theo bất kỳ cách nào. Một đường cong lấp đầy không gian biến đoạn $[0, 1]$, một phức có số chiều $1$, lên một hình vuông, vốn là một ô $2$ chiều. Các ánh xạ tôn trọng các khung thì dễ xử lý hơn, và mỗi ánh xạ đều đồng luân với một ánh xạ như vậy.

::: definition def:cell-cellular-map (Ánh xạ tế bào)
Cho $X$ và $Y$ là các phức CW. Một ánh xạ $f \colon X \to Y$ là một **ánh xạ tế bào** nếu $f(X^n) \subseteq Y^n$ với mỗi $n \ge 0$.
:::

::: lean def:cell-cellular-map
:::

Phép nhúng $\mathbb{R}P^k \to \mathbb{R}P^n$ là ánh xạ tế bào, và ánh xạ thắt $M_g \to M_h$ của @sec:cell-computations cũng vậy. Một ánh xạ hằng nhận giá trị tại một đỉnh là ánh xạ tế bào. Phép quay của $S^1$ một góc khác $0$ không phải là ánh xạ tế bào đối với cấu trúc có một đỉnh, vì nó đẩy đỉnh vào trong ô mở $1$ chiều.

Một ánh xạ tế bào $f$ gửi mỗi cặp $(X^n, X^{n-1})$ vào $(Y^n, Y^{n-1})$. Vậy nó cảm sinh các đồng cấu $f_n \colon C^{\mathrm{CW}}_n(X) \to C^{\mathrm{CW}}_n(Y)$. Chúng giao hoán với các biên tế bào, vì $\partial_n$ và $j_{n-1}$ tự nhiên đối với các ánh xạ cặp. Vậy $(f_n)$ là một ánh xạ xích, và nó cảm sinh các ánh xạ $H^{\mathrm{CW}}_n(X) \to H^{\mathrm{CW}}_n(Y)$. Mỗi đẳng cấu trong chứng minh của @thm:cell-cellular-singular đến từ một ánh xạ cặp hoặc từ một ánh xạ biên. Vậy các ánh xạ này tương ứng với $f_* \colon H_n(X) \to H_n(Y)$.

Chẳng hạn, cho $f \colon S^n \to S^n$ là ánh xạ tế bào đối với cấu trúc có một đỉnh $v$ và một ô $n$ chiều. Khi đó $f_n \colon \mathbb{Z} \to \mathbb{Z}$ là phép nhân với $\deg f$. Nếu $f(x) = v$ với mọi $x$ gần biên của ô thì có thể đọc ra $f_n$ bằng các bậc địa phương bên trong ô mở.

::: theorem thm:cell-approximation (Xấp xỉ tế bào) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f \colon X \to Y$ là một ánh xạ giữa các phức CW. Khi đó $f$ đồng luân với một ánh xạ tế bào. Nếu $f$ đã là ánh xạ tế bào trên một phức con $A$ của $X$ thì có thể chọn đồng luân là hằng trên $A$.
:::

Ta gọi đây là **định lý xấp xỉ tế bào**, và ta không chứng minh nó ở đây [@hatcher2002, Theorem 4.8]. Chứng minh đi lên dần theo các khung của $X$. Giả sử $f$ là ánh xạ tế bào trên $X^{n-1}$, và cho $e$ là một ô $n$ chiều của $X$. Ảnh của ô đóng của nó là compact, nên nó chỉ gặp hữu hạn ô của $Y$ (@thm:cw-compact-finite). Lấy một ô có số chiều $k$ lớn nhất, và giả sử $k > n$. Một quả cầu có số chiều $n$ không thể lấp đầy một ô có số chiều $k$ theo một cách có kiểm soát. Sau một phép đồng luân của $f$ trên ô, giữ cố định mặt cầu biên, có một điểm $y$ nào đó của $e^k$ không nằm trong ảnh. Chứng minh của bước này dùng xấp xỉ đơn hình, chủ đề của Chương 12. Khi đó phép biến dạng theo bán kính của $e^k \setminus y$ lên biên của nó đẩy ảnh ra khỏi $e^k$. Sau hữu hạn bước, $f$ biến ô đóng vào $Y^n$. Tính chất mở rộng đồng luân của các cặp CW (@thm:cw-hep) mở rộng mỗi đồng luân ra toàn bộ $X$.

::: corollary cor:cell-spheres-homotopy (Ánh xạ từ một mặt cầu vào một mặt cầu lớn hơn) {lean="none: chứng minh cần xấp xỉ tế bào, mà thư viện này chưa phát biểu"}
Cho $0 \le k < n$. Mỗi ánh xạ $f \colon S^k \to S^n$ đồng luân với một ánh xạ hằng.
:::

::: proof
Cho $S^k$ và $S^n$ các cấu trúc có một đỉnh và một ô có số chiều cao nhất. Theo @thm:cell-approximation, $f$ đồng luân với một ánh xạ tế bào $g$. Khi đó $g(S^k) = g(X^k)$ nằm trong khung $k$ chiều của $S^n$, tức là đỉnh. Vậy $g$ là hằng.
:::

Điều này dựa vào @thm:cell-approximation, định lý mà ta mới chỉ phát biểu. Mục 12.3 chứng minh trực tiếp @cor:cell-spheres-homotopy bằng xấp xỉ đơn hình. Với $k \ge 1$, một chứng minh trực tiếp sẽ dễ dàng nếu $f$ bỏ sót một điểm, vì $S^n$ bỏ đi một điểm thì co rút được. Khó khăn là $f$ có thể là toàn ánh, như với các đường cong lấp đầy không gian. Xét theo bậc, hệ quả này không nói gì mới khi $k < n$, vì dù sao $H_k(S^n) = 0$. Với $k = 1$, nó nói rằng $S^n$ đơn liên khi $n \ge 2$, điều mà Chương 2 đã chứng minh trong @prop:fgrp-sphere.

Xấp xỉ tế bào cũng cho lại @thm:cw-two-skeleton. Cho $X$ là một phức CW liên thông với một đỉnh $x_0$. Một vòng tại $x_0$ là một ánh xạ $S^1 \to X$ là ánh xạ tế bào trên đỉnh của $S^1$. Vậy nó đồng luân, giữ cố định đỉnh, với một vòng trong $X^1$, và $\pi_1(X^2, x_0) \to \pi_1(X, x_0)$ là toàn ánh. Với tính đơn ánh, cho $\gamma_0$ và $\gamma_1$ là các vòng trong $X^2$ đồng luân với nhau trong $X$. Cùng bước đó, áp dụng bên trong phức $X^2$, biến dạng mỗi $\gamma_i$ trong $X^2$, giữ cố định đỉnh, thành một vòng trong $X^1$. Vậy ta có thể lấy $\gamma_0$ và $\gamma_1$ trong $X^1$. Cho hình vuông bốn đỉnh, bốn cạnh và một ô $2$ chiều. Khi đó một đồng luân từ $\gamma_0$ tới $\gamma_1$ trong $X$ là một ánh xạ của hình vuông, là ánh xạ tế bào trên biên của nó. Theo phần thứ hai của @thm:cell-approximation, nó đồng luân, giữ cố định biên, với một ánh xạ tế bào, mà ảnh nằm trong $X^2$. Vậy $\gamma_0$ và $\gamma_1$ đồng luân với nhau trong $X^2$, và ánh xạ trên $\pi_1$ là đơn ánh. Cũng như vậy, một ánh xạ $S^k \to X$ đồng luân với một ánh xạ vào $X^k$. Một ánh xạ $S^k \to X^k$ gửi một điểm gốc tới một đỉnh và đồng luân không trong $X$ thì đồng luân không trong $X^{k+1}$.

::: check chk:cell-approximation
1. Cho $S^1$ cấu trúc có một đỉnh. Với những góc $\theta$ nào thì phép quay một góc $\theta$ là ánh xạ tế bào? Với những số nguyên $k$ nào thì $z \mapsto z^k$ là ánh xạ tế bào?
2. Cho $f \colon \mathbb{R}P^2 \to \mathbb{R}P^2$ là ánh xạ tế bào. Hãy chứng tỏ rằng ánh xạ xích $f_1$ trên $C^{\mathrm{CW}}_1 = \mathbb{Z}$ xác định $f_*$ trên $H_1$.
3. Hãy dùng @thm:cell-approximation để chứng tỏ rằng mỗi ánh xạ $S^1 \to S^2$ đồng luân với một ánh xạ hằng.
:::
