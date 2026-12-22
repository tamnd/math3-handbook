---
title: "Hạng 2"
source: content/A9-lie-algebras/07-root-systems/04-rsys-rank-two.md
source_hash: "1e39ca3f"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh rằng bốn hình này là mọi hình có hạng $2$. Ta bắt đầu từ hai nghiệm kề nhau và để các gương tạo ra phần còn lại.

## Định lý

Ta viết $A_1 \times A_1$, $A_2$, $B_2$ và $G_2$ cho các hệ nghiệm $R_2$, $R_3$, $R_4$ và $R_6$ của @ex:rsys-four, và cho mọi hệ nghiệm đẳng cấu với chúng.

::: theorem thm:rsys-rank-two (Các hệ nghiệm hạng 2) {lean="none: a classification of the root systems of rank 2; Mathlib does not state it"}
Mọi hệ nghiệm hạng $2$ đẳng cấu với đúng một trong các hệ $A_1 \times A_1$, $A_2$, $B_2$ và $G_2$. Chúng có $4$, $6$, $8$ và $12$ nghiệm.
:::

::: proof
Các số nghiệm khác nhau, nên không có hai hệ nào trong bốn hệ đẳng cấu với nhau. Cho $\Phi$ là một hệ nghiệm trong một mặt phẳng $E$.

*Góc nhỏ nhất.* Vì $\Phi$ sinh ra $E$, nó chứa hai nghiệm không tỉ lệ với nhau. Cho $\theta$ là góc nhỏ nhất giữa hai nghiệm như vậy. Nếu $\alpha$ và $\beta$ tạo một góc lớn hơn $90^\circ$, thì $\alpha$ và $-\beta$ tạo một góc nhỏ hơn. Vậy $\theta \leq 90^\circ$. Theo @prop:rsys-pairs, $\theta$ là $90^\circ$, $60^\circ$, $45^\circ$ hoặc $30^\circ$. Vậy $\theta = 180^\circ/m$ với $m \in \{2, 3, 4, 6\}$. Cho $\alpha$ và $\beta$ là các nghiệm có góc $\theta$, và cho $\alpha$ là nghiệm ngắn hơn nếu các độ dài khác nhau. Ta chọn các tọa độ trực chuẩn trong $E$ sao cho $\alpha$ có hướng $0$ và $\beta$ có hướng $\theta$.

*Mọi bội của $\theta$ đều xuất hiện.* Cho $\gamma$ và $\delta$ là các nghiệm theo các hướng $(k - 1)\theta$ và $k\theta$. Khi đó $-s_\delta(\gamma)$ là một nghiệm. Ánh xạ $-s_\delta$ là phép phản xạ qua đường thẳng của $\delta$. Vậy nghiệm mới có hướng $(k + 1)\theta$ và có độ dài của $\gamma$. Ta bắt đầu với $\alpha$ và $\beta$ và lặp lại bước này. Vậy có một nghiệm theo mỗi hướng $k\theta$. Với $k$ chẵn ta đã tìm được một nghiệm có độ dài của $\alpha$, và với $k$ lẻ một nghiệm có độ dài của $\beta$.

*Không có nghiệm nào khác.* Các hướng $k\theta$ với $0 \leq k < 2m$ chia đường tròn thành các cung có góc $\theta$. Một nghiệm có hướng nằm hẳn bên trong một cung sẽ tạo một góc nhỏ hơn $\theta$ với một nghiệm ở đầu mút của cung. Điều này mâu thuẫn với cách chọn $\theta$. Theo (R2) mỗi hướng chỉ chứa một nghiệm. Vậy $\Phi$ có $2m$ nghiệm, với các hướng và các độ dài mà ta đã tìm được.

*Các độ dài.* Với $m = 2$ ánh xạ tuyến tính có $\alpha \mapsto \varepsilon_1$ và $\beta \mapsto \varepsilon_2$ đưa $\Phi = \{\pm\alpha, \pm\beta\}$ đến $R_2$, và mọi phép ghép cặp là $0$ hoặc $\pm2$ ở cả hai bên. Vậy nó là một đẳng cấu. Với $m = 3, 4, 6$ bảng của @prop:rsys-pairs cho tỉ số $1$, $\sqrt2$, $\sqrt3$ của độ dài của $\beta$ với độ dài của $\alpha$. Ta nhân với một số dương để $\alpha$ có độ dài $1$. Khi đó $\Phi$ là $R_m$. Phép co giãn giữ nguyên các phép ghép cặp, nên $\Phi$ đẳng cấu với $R_m$.
:::

::: example ex:rsys-square-run (Bước thứ hai với $m = 4$)
Bắt đầu với $\alpha = \varepsilon_1$ và $\beta = \varepsilon_1 + \varepsilon_2$, nên $\theta = 45^\circ$. Vì $\langle\varepsilon_1, \beta\rangle = 1$, ta có $s_\beta(\varepsilon_1) = \varepsilon_1 - \beta = -\varepsilon_2$. Nghiệm mới là $-s_\beta(\varepsilon_1) = \varepsilon_2$, với hướng $90^\circ$. Theo cùng một cách $\beta$ và $\varepsilon_2$ cho $-s_{\varepsilon_2}(\beta) = -\varepsilon_1 + \varepsilon_2$. Bốn bước tiếp theo cho
$$ -\varepsilon_1, \quad -\varepsilon_1 - \varepsilon_2, \quad -\varepsilon_2, \quad \varepsilon_1 - \varepsilon_2 . $$
Thêm một bước nữa lại cho $\varepsilon_1$, và vòng tròn khép lại. Các nghiệm ngắn và dài xen kẽ nhau, và ta đã tìm được tám nghiệm của @fig:rsys-b2.
:::

Chứng minh đã dùng các tiên đề ở đâu? (R1) cho hai nghiệm không tỉ lệ với nhau và một góc nhỏ nhất. (R2) làm cho nghiệm theo mỗi hướng là duy nhất. (R3) cho các nghiệm mới. (R4) chỉ tham gia qua bảng, và nó giới hạn $m$ trong bốn giá trị.

Điều gì còn lại khi không có (R4)? Các phép phản xạ vẫn cho một nghiệm theo mỗi hướng $k\theta$, và theo cách chọn $\theta$ không có nghiệm nào ở giữa chúng. Vì $-\alpha$ có hướng $180^\circ$, ta được $\theta = 180^\circ/m$ với một số nguyên $m \geq 2$ nào đó. Mọi $m$ như vậy đều xuất hiện. Lấy $2m$ vectơ có độ dài $1$ với các hướng $k \cdot 180^\circ/m$. Chúng thỏa mãn (R1) và (R2), và cả (R3) theo phép tính trong @ex:rsys-four, vì mọi độ dài bằng nhau. Với $m = 5$ chúng chỉ đến các đỉnh của một ngũ giác đều và đến các điểm đối diện. Hai vectơ kề nhau tạo góc $36^\circ$, và $2\cos36^\circ = 1.618\ldots$ không phải là một số nguyên. Vậy (R4) loại tập này ra.

@fig:rsys-g2 cho thấy hệ lớn nhất. Sáu nghiệm ngắn lập thành một lục giác như trong $A_2$, và sáu nghiệm dài cũng vậy. Lục giác thứ hai lớn hơn với thừa số $\sqrt3$ và quay đi $30^\circ$.

::: figure fig:rsys-g2 {fig=a9-rsys-g2 width=0.62}
Mười hai nghiệm của $G_2$ trên hai lục giác, với các nghiệm $\alpha_1$ (ngắn) và $\alpha_2$ (dài) của @ex:rsys-g2-coordinates, là các nghiệm đơn theo nghĩa của Mục 7.5. Các đỉnh của lục giác ngoài là các nghiệm dài, và các đỉnh của lục giác trong là các nghiệm ngắn.
:::

::: example ex:rsys-g2-coordinates ($G_2$ trong ba tọa độ)
Trong mặt phẳng $x_1 + x_2 + x_3 = 0$ của $\mathbb{R}^3$ lấy sáu vectơ $\varepsilon_i - \varepsilon_j$ với $i \neq j$, và sáu vectơ $\pm(2\varepsilon_i - \varepsilon_j - \varepsilon_k)$ với $\{i, j, k\} = \{1, 2, 3\}$. Sáu vectơ đầu có $(\alpha, \alpha) = 2$, và các vectơ còn lại có $4 + 1 + 1 = 6$. Vậy tỉ số độ dài là $\sqrt3$.

Vì sao đây là hệ $R_6$? Sáu vectơ đầu là lục giác của $A_2$. Với các vectơ còn lại ta viết
$$ 2\varepsilon_i - \varepsilon_j - \varepsilon_k = (\varepsilon_i - \varepsilon_j) + (\varepsilon_i - \varepsilon_k) . $$
Hai số hạng có tích trong $1$, nên góc của chúng là $60^\circ$ và chúng kề nhau trong lục giác. Tổng của chúng nằm chính giữa chúng, và nó dài hơn với thừa số $\sqrt3$. Cùng với các vectơ đối, điều này lấp đầy cả sáu khoảng trống, nên tập này là $R_6$ sai khác một phép quay và một phép co giãn.

Với $\alpha_1 = \varepsilon_1 - \varepsilon_2$ và $\alpha_2 = -2\varepsilon_1 + \varepsilon_2 + \varepsilon_3$ ta được
$$ \langle\alpha_1, \alpha_2\rangle = \frac{2 \cdot (-3)}{6} = -1, \qquad \langle\alpha_2, \alpha_1\rangle = \frac{2 \cdot (-3)}{2} = -3 . $$
Vậy $\alpha_1$ ngắn, $\alpha_2$ dài, và góc là $150^\circ$. Mọi tọa độ là số nguyên, và điều này có ích cho máy tính.
:::

::: pitfall pit:rsys-g2-two-hexagons
Các nghiệm ngắn của $G_2$ lập thành một hệ nghiệm $A_2$, và các nghiệm dài cũng vậy. Nhưng $G_2$ không được tạo từ hai phần độc lập. Một nghiệm ngắn và một nghiệm dài có góc $30^\circ$, $90^\circ$ hoặc $150^\circ$, nên nhiều cặp trong số đó không trực giao.
:::

## Cùng một hình từ các đại số khác nhau

Với định lý này ta có thể so sánh các hệ nghiệm bằng cách đếm. Các nghiệm của $\mathfrak{so}_5$ và của $\mathfrak{sp}_4$ đều lập thành một hệ nghiệm hạng $2$ với tám nghiệm. Vậy chúng đẳng cấu, mà không cần chọn một ánh xạ nào. Chương 9 chỉ ra rằng hai đại số nửa đơn trên $\mathbb{C}$ có các hệ nghiệm đẳng cấu thì đẳng cấu với nhau. Chứng minh ở đó dùng định lý Serre, mà Chương 9 phát biểu không chứng minh.

Đối ngẫu của một hệ nghiệm hạng $2$ có cùng số nghiệm. Vậy mỗi hệ trong bốn hệ đẳng cấu với đối ngẫu của nó. Trong $B_2$ và $G_2$ các nghiệm dài có các đối nghiệm ngắn.

::: check chk:rsys-rank-two
1. Một hệ nghiệm hạng $2$ chứa hai nghiệm có góc $135^\circ$. Nó là hệ nào?
2. Trong những hệ nghiệm hạng $2$ nào có hai nghiệm trực giao?
3. Một đại số Lie nửa đơn trên $\mathbb{C}$ có một đại số con xuyến tối đại có số chiều $2$. Đại số này có thể có những số chiều nào?
:::
