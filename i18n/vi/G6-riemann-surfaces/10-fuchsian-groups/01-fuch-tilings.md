---
title: "Các phép lát đĩa"
source: content/G6-riemann-surfaces/10-fuchsian-groups/01-fuch-tilings.md
source_hash: "5beb4b2c"
translator: agent
reviewed_by: ""
---

Theo Mục 9.6, mỗi mặt Riemann compact có giống $g \geq 2$ là $\mathbb{D}/\Gamma$ với một nhóm $\Gamma$ các tự đẳng cấu của $\mathbb{D}$. Chứng minh không chỉ ra một nhóm cụ thể nào. Mục này tìm các nhóm trong các hình vẽ. Một phép lát đĩa bằng các bản sao của một đa giác cho ta một mặt: giữ lại một bản sao và dán các cạnh của nó.

## Diện tích của một đa giác

Ta dùng đĩa và nửa mặt phẳng với các mêtric của @prop:unfm-hyperbolic-metric. Các *điểm ở vô cực* là các điểm của đường tròn đơn vị, hoặc của $\mathbb{R} \cup \{ \infty \}$ đối với $H$. Một tập là *lồi* nếu nó chứa đoạn trắc địa giữa hai điểm bất kỳ của nó. Một *đa giác trắc địa* với $n$ đỉnh là một tập lồi đóng được bao bởi $n$ cạnh trắc địa, các cạnh này gặp nhau theo thứ tự tại $n$ đỉnh. Một đỉnh có thể là một điểm ở vô cực, và khi đó góc tại đỉnh đó bằng $0$, vì cả hai cạnh đều trực giao với biên tại đó. Ta cũng cho phép một đỉnh có góc $\pi$ nằm bên trong một cạnh thẳng. Một *tam giác trắc địa* có ba đỉnh không cùng nằm trên một đường trắc địa.

::: proposition prop:fuch-triangle-area (Diện tích của một tam giác) {lean="none: Mathlib có khoảng cách hyperbolic trên nửa mặt phẳng trên nhưng không có diện tích hyperbolic và không có tam giác trắc địa"}
Một tam giác trắc địa với các góc $\alpha$, $\beta$, $\gamma$ có diện tích $\pi - \alpha - \beta - \gamma$. Cho phép các đỉnh ở vô cực, với góc $0$.
:::

::: proof
Trước hết, cho một đỉnh ở vô cực. Bằng một tự đẳng cấu của $H$, ta đưa nó về $\infty$. Khi đó hai đỉnh còn lại nằm trên một nửa đường tròn có tâm trên $\mathbb{R}$, và sau phép $z \mapsto \lambda z + b$, nửa đường tròn này là đường tròn đơn vị. Tam giác nằm phía trên đường tròn này, giữa các đường thẳng đứng đi qua $e^{i(\pi - \alpha)}$ và $e^{i \beta}$ (@fig:fuch-octagon (a)). Bán kính tới $e^{i\beta}$ tạo với $\mathbb{R}$ góc $\beta$, nên đường tròn tạo với đường thẳng đứng góc $\beta$, và tương tự với $\alpha$. Theo @prop:unfm-area, diện tích là
$$ \int_{- \cos \alpha}^{\cos \beta} \int_{\sqrt{1 - x^2}}^\infty \frac{dy \, dx}{y^2} = \int_{- \cos \alpha}^{\cos \beta} \frac{dx}{\sqrt{1 - x^2}} = (\pi - \alpha) - \beta . $$
Bây giờ cho $A$, $B$, $C$ nằm trong $H$. Kéo dài cạnh từ $A$ qua $B$ tới điểm ở vô cực $E$ của nó, và gọi $\delta$ là góc tại $C$ của tam giác $BEC$. Khi đó $AEC$ có các góc $\alpha$, $0$, $\gamma + \delta$, và $BEC$ có các góc $\pi - \beta$, $0$, $\delta$. Tam giác $ABC$ là hiệu của chúng, với diện tích
$$ (\pi - \alpha - \gamma - \delta) - (\pi - (\pi - \beta) - \delta) = \pi - \alpha - \beta - \gamma . $$
:::

::: corollary cor:fuch-polygon-area (Diện tích của một đa giác) {lean="none: chứng minh dùng diện tích của một tam giác hyperbolic, và Mathlib không có diện tích hyperbolic"}
Một đa giác trắc địa với $n \geq 3$ đỉnh và các góc $\alpha_1, \dots, \alpha_n$ có diện tích $(n - 2) \pi - (\alpha_1 + \dots + \alpha_n)$.
:::

::: proof
Một đỉnh có góc $\pi$ cộng thêm $\pi$ vào cả hai số hạng, nên ta có thể bỏ nó đi. Khi đó các đường chéo xuất phát từ một đỉnh cắt đa giác lồi thành $n - 2$ tam giác, và tổng các góc của chúng bằng tổng các góc của đa giác.
:::

Trong mặt phẳng, tổng các góc luôn bằng $(n - 2)\pi$ và không cho biết gì về diện tích. Ở đây, đa giác càng lớn thì các góc càng nhỏ.

## Một bát giác cho giống 2

Mặt $M_2$ có giống $2$ là một bát giác với các cạnh được dán theo từ $a b a^{-1} b^{-1} c d c^{-1} d^{-1}$, và cả tám đỉnh trở thành một điểm (@prop:svk-surfaces). Với một bát giác phẳng, điểm này là kỳ dị. Tổng các góc bằng $6 \pi$, nhưng quanh một điểm của một mặt chỉ có chỗ cho $2 \pi$. Trong đĩa, ta có thể chọn các góc.

::: example ex:fuch-octagon (Bát giác đều với các góc π/4)
Lấy tám đường tròn có tâm $c \, e^{i k \pi/4}$, $0 \leq k \leq 7$, và bán kính $s = \sqrt{c^2 - 1}$, với một số $c > 1$ nào đó. Chúng trực giao với đường tròn đơn vị, nên chúng là các đường trắc địa. Các điểm của $\mathbb{D}$ nằm ngoài cả tám đường tròn tạo thành một bát giác đều nếu các đường tròn kề nhau cắt nhau. Gọi $v$ là giao điểm trong $\mathbb{D}$ của hai đường tròn kề nhau. Các bán kính tới $v$ tạo thành góc $\pi - \alpha$, trong đó $\alpha$ là góc của bát giác. Một nửa của tam giác tạo bởi $v$ và hai tâm cho
$$ c \sin \frac{\pi}{8} = s \cos \frac{\alpha}{2} . $$
Với $\alpha = \frac{\pi}{4}$, ta được $c^2 \sin^2 \frac{\pi}{8} = (c^2 - 1) \cos^2 \frac{\pi}{8}$, nên $c^2 = \cos^2 \frac{\pi}{8} / \cos \frac{\pi}{4} = \frac{1 + \sqrt{2}}{2}$, và $c = 1.0987$, $s = 0.4551$. Diện tích là $6 \pi - 8 \cdot \frac{\pi}{4} = 4 \pi = 2 \pi (2 \cdot 2 - 2)$.
:::

::: figure fig:fuch-octagon {fig=g6-fuch-octagon width=1.0}
(a) Một tam giác có một đỉnh tại $\infty$ và các góc $\alpha$ và $\beta$. (b) Bát giác đều với các góc $\frac{\pi}{4}$. Các cạnh mang cùng một chữ cái được dán với nhau sao cho các mũi tên khớp nhau. (c) Kết quả là một mặt có giống $2$, và các cạnh trở thành bốn vòng đi qua một điểm.
:::

Bây giờ tổng tám góc bằng $2 \pi$. Với hai cạnh mang cùng một chữ cái, có đúng một tự đẳng cấu của $\mathbb{D}$ đưa cạnh thứ nhất tới cạnh thứ hai theo chiều các mũi tên. Tự đẳng cấu đó đặt bát giác sang phía bên kia của cạnh thứ hai. Bốn tự đẳng cấu $g_a, g_b, g_c, g_d$ sinh ra một nhóm $\Gamma$, và ta chờ đợi rằng các ảnh của bát giác qua $\Gamma$ lấp đầy đĩa mà không chồng lên nhau, như trong @fig:fuch-opening. Tám bát giác gặp nhau tại mỗi góc. Mục 10.4 chứng minh điều này, và chứng minh rằng $\mathbb{D}/\Gamma$ là một mặt Riemann có giống $2$. @fig:fuch-octagon (b) vẽ phép dán.

## Một phép lát bằng các thất giác

Ba thất giác vừa khít tại một góc nếu các góc của chúng bằng $\frac{2 \pi}{3}$. Một thất giác đều như vậy tồn tại theo phép tính của ví dụ trên, với $\frac{\pi}{7}$ thay cho $\frac{\pi}{8}$ và $\alpha = \frac{2 \pi}{3}$. Diện tích của nó là $5 \pi - 7 \cdot \frac{2 \pi}{3} = \frac{\pi}{3}$. Phép lát của @fig:fuch-klein bằng các thất giác này được ký hiệu là $\{ 7, 3 \}$. Hai mươi bốn thất giác như vậy có diện tích
$$ 24 \cdot \frac{\pi}{3} = 8 \pi = 2 \pi (2 \cdot 3 - 2) , $$
đúng bằng diện tích của một mặt có giống $3$. Đường bậc bốn Klein có giống $3$, và nó được dán từ $24$ thất giác [@klein1879; @levy1999]. Mục 10.5 dựng một mặt có giống $3$ từ các thất giác đó.

::: figure fig:fuch-klein {fig=g6-fuch-klein width=0.75}
Phép lát $\{ 7, 3 \}$ của đĩa. Phần được tô đậm gồm $24$ thất giác. Đó là một thất giác ở giữa, $7$ thất giác kề nó, $14$ trong số $21$ thất giác ở vòng tiếp theo, và $2$ thất giác ở vòng sau đó. Mỗi thất giác của phép lát có thể được nhóm của mặt đưa tới đúng một thất giác được tô đậm.
:::

Vậy ta hỏi những nhóm tự đẳng cấu nào ứng với các phép lát, làm thế nào tìm một viên lát cho một nhóm cho trước, và những đa giác nào là viên lát. Ba mục tiếp theo trả lời các câu hỏi này.

::: check chk:fuch-tilings
1. Tìm diện tích của tam giác có các đỉnh $0$, $1$ và $\infty$ trong $H$.
2. Một đa giác đều có $4g$ cạnh cần được dán thành một mặt có giống $g \geq 2$ với một đỉnh. Các góc và diện tích của nó bằng bao nhiêu?
3. Vì sao không có tứ giác trắc địa nào có bốn góc vuông?
:::
