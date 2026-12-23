---
title: Phép đồng dạng
source: content/G2-classical-geometry/02-plane-isometries/06-ipl-similarities.md
source_hash: "d9c0eee6"
translator: agent
reviewed_by: ""
---

Một bức ảnh và bản phóng to của nó có cùng hình dạng và khác kích thước. Các ánh xạ giữa chúng nhân mọi khoảng cách với cùng một số.

::: definition def:ipl-similarity (Phép đồng dạng)
Cho $k > 0$. Một **phép đồng dạng** với tỉ số $k$ là một ánh xạ $f \colon \mathbb{R}^2 \to \mathbb{R}^2$ sao cho $|f(P) f(Q)| = k |PQ|$ với mọi điểm $P$ và $Q$.
:::

::: lean def:ipl-similarity
:::

Các phép đẳng cự là các phép đồng dạng với tỉ số $1$. Các phép đồng dạng đơn giản nhất không phải là phép đẳng cự co giãn mặt phẳng từ một điểm.

::: definition def:ipl-dilation (Phép vị tự)
Cho $C$ là một điểm và $k \ne 0$ là một số. **Phép vị tự** tâm $C$ hệ số $k$ là ánh xạ $\delta_{C, k}(x) = C + k(x - C)$.
:::

::: lean def:ipl-dilation
:::

Phép vị tự $\delta_{C, k}$ là một phép đồng dạng với tỉ số $|k|$. Nó giữ nguyên $C$, và nó biến mỗi đường thẳng thành một đường thẳng song song. Hệ số $k = -1$ cho phép quay $\rho_{C, \pi}$, phép quay nửa vòng quanh $C$.

::: proposition prop:ipl-similarity-form (Phép đồng dạng là ánh xạ afin)
Một ánh xạ $f$ là một phép đồng dạng với tỉ số $k$ khi và chỉ khi $f(x) = kAx + b$ với một ma trận trực giao $A$ và một vectơ $b$.
:::

::: proof
Nếu $f$ là một phép đồng dạng với tỉ số $k$ thì $g = \delta_{O, 1/k} f$ là một phép đẳng cự, nên $g(x) = Ax + b'$ theo @thm:ipl-affine. Khi đó $f = \delta_{O, k} g$, và $f(x) = kAx + kb'$. Chiều ngược lại là một phép tính trực tiếp.
:::

::: lean prop:ipl-similarity-form
:::

Vậy một phép đồng dạng là thuận hoặc nghịch, theo dấu của $\det A$, và nó giữ nguyên góc. Một phép đồng dạng với tỉ số $k \ne 1$ có một tâm.

::: theorem thm:ipl-similarity-fixed-point (Tâm của một phép đồng dạng)
Một phép đồng dạng $f$ với tỉ số $k \ne 1$ có đúng một điểm bất động.
:::

::: proof
Viết $f(x) = kAx + b$. Một điểm bất động là một nghiệm của $(I - kA)x = b$. Nếu $(I - kA)x = 0$ thì $\lVert x \rVert = k \lVert Ax \rVert = k \lVert x \rVert$, nên $x = 0$. Vậy $I - kA$ khả nghịch, và nghiệm tồn tại và duy nhất.
:::

::: lean thm:ipl-similarity-fixed-point
:::

Cho $f$ là một phép đồng dạng thuận với tỉ số $k \ne 1$ và điểm bất động $c$. Khi đó $A = R_\theta$, và $f(x) = c + kR_\theta(x - c)$. Vậy $f = \delta_{c, k} \rho_{c, \theta}$, một phép quay và một phép vị tự có cùng tâm, và chúng giao hoán. Một ánh xạ như vậy là một **phép đồng dạng xoắn** với tâm $c$, góc $\theta$ và tỉ số $k$. @fig:ipl-spiral cho thấy cách nó dời một tam giác và một dãy điểm.

::: figure fig:ipl-spiral {fig=g2-ipl-spiral width=0.6}
Một phép đồng dạng xoắn $f$ với tâm $c$, góc $30^\circ$ và tỉ số $0.8$. Các tam giác $T$, $f(T)$, $f^2(T)$, và cứ thế, quay quanh $c$ và co dần về phía nó. Các điểm $x$, $f(x)$, $f^2(x)$ nằm trên một đường xoắn ốc đi qua $c$.
:::

Các phép đồng dạng có một dạng ngắn gọn bằng số phức. Đồng nhất điểm $(x, y)$ với $z = x + iy$. Phép quay $R_\theta$ là phép nhân với $e^{i\theta}$, và phép phản xạ qua trục $x$ là phép lấy liên hợp $z \mapsto \overline{z}$.

::: proposition prop:ipl-complex-form (Phép đồng dạng dưới dạng phức) {lean="none: thư viện này chưa phát biểu kết quả này"}
Các phép đồng dạng thuận là các ánh xạ $z \mapsto az + b$ với $a \ne 0$, và các phép đồng dạng nghịch là các ánh xạ $z \mapsto a\overline{z} + b$ với $a \ne 0$. Tỉ số là $|a|$, nên các phép đẳng cự là các ánh xạ với $|a| = 1$. Nếu $a \ne 1$, ánh xạ $z \mapsto az + b$ có điểm bất động $b/(1 - a)$.
:::

::: proof
Viết $a = ke^{i\theta}$ với $k = |a|$. Theo @prop:ipl-similarity-form, một phép đồng dạng thuận là $x \mapsto kR_\theta x + b$, và đây là $z \mapsto ke^{i\theta}z + b$. Một phép đồng dạng nghịch có $A = S_\varphi = R_{2\varphi} S_0$, trong đó $S_0$ là phép phản xạ qua trục $x$, nên nó là $z \mapsto ke^{2i\varphi}\overline{z} + b$. Điểm bất động là nghiệm của $z = az + b$.
:::

::: example ex:ipl-segment-similarity (Một phép đồng dạng từ hai điểm)
Với hai đoạn thẳng $AB$ và $A'B'$ có $A \ne B$ và $A' \ne B'$, có đúng một phép đồng dạng thuận với $A \mapsto A'$ và $B \mapsto B'$. Giải $aA + b = A'$ và $aB + b = B'$ trong số phức: $a = (B' - A')/(B - A)$ và $b = A' - aA$. Với $A = 0$, $B = 1$, $A' = 1$, $B' = 1 + i$, ta được $a = i$ và $b = 1$. Ánh xạ $z \mapsto iz + 1$ là phép quay một góc $\pi/2$ quanh $1/(1 - i) = (1 + i)/2$.
:::

::: check chk:ipl-similarities
1. Tìm tỉ số và điểm bất động của $z \mapsto 2z + 3$.
2. Viết phép vị tự $\delta_{C, 3}$ với $C = 1 + i$ dưới dạng phức.
3. $z \mapsto 2\overline{z}$ có phải là một phép đồng dạng xoắn không?
:::
