---
title: "Một đồng xu không tròn"
source: content/G26-convex-geometry/02-convex-bodies/01-cbod-opening.md
source_hash: "96855140"
translator: agent
reviewed_by: ""
---

## Tam giác Reuleaux

Lấy một tam giác đều cạnh $1$ với các đỉnh $p_1, p_2, p_3$. Vẽ cung tròn bán kính $1$ tâm $p_1$ từ $p_2$ đến $p_3$, và vẽ hai cung kia theo cùng cách đó. Ba cung bao quanh một tập lồi $R$, gọi là *tam giác Reuleaux* có bề rộng $1$. Mỗi điểm của một cung cách đỉnh đối diện một khoảng bằng $1$.

Đặt $R$ giữa hai đường thẳng song song chạm vào nó (@fig:cbod-reuleaux). Một đường thẳng chạm vào một đỉnh, chẳng hạn $p_1$, và đường thẳng kia chạm vào cung tâm $p_1$. Một đường thẳng chạm vào một đường tròn thì vuông góc với bán kính tại tiếp điểm. Vậy bán kính từ $p_1$ đến điểm này vuông góc với cả hai đường thẳng, và hai đường thẳng cách nhau một khoảng bằng $1$. Điều này đúng với mọi hướng. Một hình tròn đường kính $1$ có cùng tính chất đó, và một đồng xu có một trong hai hình dạng này lọt qua một khe rộng $1$ ở mọi vị trí.

Hai vật thể khác nhau về diện tích. Tập $R$ là hợp của ba hình quạt bán kính $1$ và góc $\pi/3$ có tâm tại các đỉnh. Mỗi hình quạt có diện tích $\pi/6$. Ba hình quạt phủ tam giác ba lần và phủ phần còn lại của $R$ một lần. Tam giác có diện tích $\sqrt{3}/4$, nên
$$ \operatorname{vol}(R) = 3 \cdot \frac{\pi}{6} - 2 \cdot \frac{\sqrt{3}}{4} = \frac{\pi - \sqrt{3}}{2} \approx 0.7048 . $$ {#eq:cbod-reuleaux-area}
Hình tròn đường kính $1$ có diện tích $\pi/4 \approx 0.7854$. Vậy các bề rộng theo mọi hướng không xác định một vật thể. Hàm nào của hướng xác định được nó?

## Đường thẳng tựa và hàm tựa

Cố định một hướng, tức là một vectơ đơn vị $u$. Đẩy một đường thẳng vuông góc với $u$ từ rất xa, theo hướng $-u$, về phía vật thể $K$, và dừng lại khi nó chạm vào $K$. Khi đó đường thẳng là $\{x : \langle x, u \rangle = h_K(u)\}$ với
$$ h_K(u) = \max_{x \in K} \langle x, u \rangle . $$
Số $h_K(u)$ là khoảng cách có dấu từ đường thẳng đến gốc tọa độ. Bề rộng của $K$ theo hướng $u$ là $h_K(u) + h_K(-u)$, khoảng cách giữa hai đường thẳng vuông góc với $u$. Với tam giác Reuleaux, tổng này bằng $1$ với mọi $u$, nhưng từng giá trị $h_R(u)$ phụ thuộc vào $u$ theo một cách mà hình tròn không có. @sec:cbod-width tìm $h_R$, gồm sáu mảnh.

Ta sẽ thấy rằng $K$ là tập các điểm nằm phía sau mọi đường thẳng này, nên $h_K$ xác định $K$ (@thm:cbod-support).

## Vật thể và các ký hiệu của chương này

Mọi tập trong chương này nằm trong $\mathbb{R}^n$ với tích vô hướng $\langle x, y \rangle$ và chuẩn $|x|$. Ta lấy $n \ge 1$, và ta nói rõ ở chỗ nào một phát biểu cần $n \ge 2$.

::: definition def:cbod-convex-body (Vật thể lồi) {lean="none: Mathlib có khái niệm này dưới tên ConvexBody"}
Một **vật thể lồi** là một tập lồi compact khác rỗng $K \subseteq \mathbb{R}^n$. Vật thể có thể có điểm trong hoặc không. Một điểm và một đoạn thẳng là các vật thể lồi. Ta viết $\mathcal{K}^n$ cho tập mọi vật thể lồi trong $\mathbb{R}^n$.
:::

Mỗi phát biểu của tập sách này nói rõ nó có cần điểm trong hay không. Trong $\mathbb{R}^1$, các vật thể lồi là các khoảng đóng $[a, b]$ với $a \le b$.

Ta viết $B = \{x : |x| \le 1\}$ cho hình cầu đơn vị đóng và $S^{n-1} = \{x : |x| = 1\}$ cho mặt cầu đơn vị. Gọi $\kappa_n$ là thể tích của $B$ và $\omega_n = n \kappa_n$ là diện tích của $S^{n-1}$. Lưu ý rằng N6 viết $\omega_n$ cho thể tích của $B$, nên ở đó @prop:cvar-sphere-area của nó có dạng $\sigma(S^{n-1}) = n \omega_n$. Trong tập sách này, $\omega_n$ luôn là diện tích của mặt cầu. Ta viết $\operatorname{vol}(K)$ cho độ đo Lebesgue của $K$, và $B(x, r) = x + rB$ cho hình cầu đóng tâm $x$ bán kính $r$.

::: check chk:cbod-opening

1. Tìm chu vi của tam giác Reuleaux có bề rộng $1$, và so sánh nó với chu vi của hình tròn đường kính $1$.
2. Tìm $h_K(u)$ với hình tròn $K = B(0, 1/2)$ và với hình tròn $B(c, 1/2)$ tâm $c$.
3. Một hình vuông có cạnh $1$. Tìm bề rộng của nó theo hướng của một cạnh và theo hướng của một đường chéo.
:::
