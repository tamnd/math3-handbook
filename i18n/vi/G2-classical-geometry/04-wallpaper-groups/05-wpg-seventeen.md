---
title: Mười bảy nhóm hình nền
source: content/G2-classical-geometry/04-wallpaper-groups/05-wpg-seventeen.md
source_hash: "52724707"
translator: agent
reviewed_by: ""
---

Các nhóm pm và pg có cùng nhóm điểm $D_1$ và cùng lưới chữ nhật, nhưng pm có gương còn pg thì không. Vậy nhóm điểm và lưới không xác định được nhóm. Trong mục này ta tìm mỗi nhóm hình nền từ nhóm điểm, lưới của nó và thêm một dữ kiện: các phần tịnh tiến của các phần tử. Ta viết $(A, \mathbf{b})$ cho phép đẳng cự $x \mapsto Ax + \mathbf{b}$, và $A$ cho $(A, 0)$. Khi đó $(A, \mathbf{b})(A', \mathbf{b}') = (AA', A\mathbf{b}' + \mathbf{b})$.

Ta đếm các nhóm sai khác một phép đổi tọa độ. Hai nhóm hình nền $G$ và $G'$ là [tương đương afin]{.idx} nếu $G' = \varphi G \varphi^{-1}$ với một song ánh afin $\varphi(x) = Mx + \mathbf{c}$, trong đó $M$ là một ma trận khả nghịch. Một phép đồng dạng là một ánh xạ như vậy, và nó chỉ thay đổi vị trí, kích thước và góc của một hoa văn.

Trước hết ta cần các lưới được giữ nguyên bởi một phép phản xạ.

::: lemma lem:wpg-reflection-lattice (Các lưới có một gương) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $S$ là một ma trận phản xạ với $S\Lambda = \Lambda$. Cho $\Lambda_+$ là tập các vectơ của $\Lambda$ với $S\mathbf{w} = \mathbf{w}$, và $\Lambda_-$ là tập các vectơ với $S\mathbf{w} = -\mathbf{w}$. Khi đó $\Lambda_+ = \mathbb{Z}\mathbf{a}$ và $\Lambda_- = \mathbb{Z}\mathbf{e}$ với các vectơ $\mathbf{a}, \mathbf{e} \ne 0$, và hoặc $\Lambda = \mathbb{Z}\mathbf{a} + \mathbb{Z}\mathbf{e}$ hoặc $\Lambda = \mathbb{Z}\mathbf{a} + \mathbb{Z}\mathbf{e} + \mathbb{Z}\frac{\mathbf{a} + \mathbf{e}}{2}$.
:::

::: proof
Với $\mathbf{w}$ thuộc $\Lambda$, vectơ $\mathbf{w} + S\mathbf{w}$ thuộc $\Lambda_+$ và $\mathbf{w} - S\mathbf{w}$ thuộc $\Lambda_-$. Với $\mathbf{w}$ không nằm trên đường thẳng nào trong hai đường, cả hai vectơ đều khác không. Vậy $\Lambda_+$ và $\Lambda_-$ là các nhóm con khác không của hai đường thẳng, và theo @lem:wpg-discrete-translations chúng là $\mathbb{Z}\mathbf{a}$ và $\mathbb{Z}\mathbf{e}$. Mỗi $\mathbf{w}$ thuộc $\Lambda$ là nửa tổng của hai vectơ này, nên $\mathbf{w} = (i\mathbf{a} + j\mathbf{e})/2$ với các số nguyên $i$ và $j$. Nếu $i$ lẻ và $j$ chẵn thì $\mathbf{w} - (j/2)\mathbf{e} = (i/2)\mathbf{a}$ thuộc $\Lambda_+$, điều này sai. Tương tự, $i$ chẵn và $j$ lẻ là không thể. Vậy $\Lambda$ là $\mathbb{Z}\mathbf{a} + \mathbb{Z}\mathbf{e}$, hoặc nó còn chứa thêm $(\mathbf{a} + \mathbf{e})/2$.
:::

Trong trường hợp thứ nhất, $\Lambda$ có một cơ sở nằm trên các đường thẳng gương của $S$. Trong trường hợp thứ hai, nó có cơ sở $\mathbf{u} = (\mathbf{a} + \mathbf{e})/2$, $S\mathbf{u} = (\mathbf{a} - \mathbf{e})/2$, và các vectơ trên các đường thẳng gương của $S$ sinh ra một nhóm con chỉ số $2$. Đây là sự khác nhau giữa lưới chữ nhật và lưới chữ nhật tâm của @thm:wpg-five-lattices.

Với $h > 0$, đặt $\Lambda_r = \mathbb{Z}(1, 0) + \mathbb{Z}(0, h)$, $\Lambda_c = \mathbb{Z}(1, 0) + \mathbb{Z}(1/2, h)$, $\Lambda_4 = \mathbb{Z}^2$ và $\Lambda_6 = \mathbb{Z}(1, 0) + \mathbb{Z}(1/2, \sqrt{3}/2)$, và cho $\Lambda_o$ là một lưới phẳng bất kỳ. Ma trận phản xạ $S_0$ giữ cố định trục $x$, và $S_{\pi/2}$ giữ cố định trục $y$.

::: theorem thm:wpg-seventeen (Mười bảy nhóm hình nền) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $T$ là nhóm các phép tịnh tiến theo các vectơ của lưới ở cột thứ hai. Mỗi hàng của bảng cho nhóm hình nền sinh bởi $T$ và các phần tử ở cột cuối.

| Nhóm | Lưới | $G_0$ | Phần tử sinh cùng với $T$ |
| --- | --- | --- | --- |
| p1 | $\Lambda_o$ | $C_1$ | không có |
| p2 | $\Lambda_o$ | $C_2$ | $-I$ |
| pm | $\Lambda_r$ | $D_1$ | $S_{\pi/2}$ |
| pg | $\Lambda_r$ | $D_1$ | $(S_{\pi/2}, (0, h/2))$ |
| cm | $\Lambda_c$ | $D_1$ | $S_{\pi/2}$ |
| pmm | $\Lambda_r$ | $D_2$ | $-I$, $S_{\pi/2}$ |
| pmg | $\Lambda_r$ | $D_2$ | $-I$, $(S_{\pi/2}, (1/2, 0))$ |
| pgg | $\Lambda_r$ | $D_2$ | $-I$, $(S_{\pi/2}, (1/2, h/2))$ |
| cmm | $\Lambda_c$ | $D_2$ | $-I$, $S_{\pi/2}$ |
| p4 | $\Lambda_4$ | $C_4$ | $R_{\pi/2}$ |
| p4m | $\Lambda_4$ | $D_4$ | $R_{\pi/2}$, $S_0$ |
| p4g | $\Lambda_4$ | $D_4$ | $R_{\pi/2}$, $(S_0, (1/2, 1/2))$ |
| p3 | $\Lambda_6$ | $C_3$ | $R_{2\pi/3}$ |
| p3m1 | $\Lambda_6$ | $D_3$ | $R_{2\pi/3}$, $S_{\pi/2}$ |
| p31m | $\Lambda_6$ | $D_3$ | $R_{2\pi/3}$, $S_0$ |
| p6 | $\Lambda_6$ | $C_6$ | $R_{\pi/3}$ |
| p6m | $\Lambda_6$ | $D_6$ | $R_{\pi/3}$, $S_0$ |

1. Mỗi nhóm hình nền liên hợp qua một phép đồng dạng với một nhóm của bảng.
2. Hai nhóm trong cùng một hàng là tương đương afin, và hai nhóm ở hai hàng khác nhau thì không.

Vậy có đúng mười bảy nhóm hình nền, sai khác một phép tương đương afin.
:::

::: proof
Mỗi phần tử sinh biến lưới của nó thành chính lưới đó, và hàm New của @sec:wpg-compute kiểm tra với mỗi hàng rằng các phần tử có mỗi ma trận $A$ của $G_0$ là các ánh xạ $(A, \mathbf{b}_A + \boldsymbol{\lambda})$ với $\boldsymbol{\lambda}$ thuộc lưới. Vậy mỗi hàng là một nhóm rời rạc với lưới và nhóm điểm đã cho.

Bây giờ cho $G$ là một nhóm hình nền với lưới $\Lambda$. Với mỗi $A$ thuộc $G_0$, chọn $\mathbf{b}_A$ với $(A, \mathbf{b}_A) \in G$. Các phần tử của $G$ có ma trận $A$ là các ánh xạ $(A, \mathbf{b}_A + \boldsymbol{\lambda})$ với $\boldsymbol{\lambda} \in \Lambda$, nên chỉ $\mathbf{b}_A$ theo modulo $\Lambda$ là quan trọng. Hai loại phép liên hợp làm thay đổi các dữ kiện này:
$$\tau_{\mathbf{c}} (A, \mathbf{b}) \tau_{\mathbf{c}}^{-1} = (A, \mathbf{b} + (I - A)\mathbf{c}), \qquad M (A, \mathbf{b}) M^{-1} = (MAM^{-1}, M\mathbf{b}).$$
Loại thứ hai còn thay $\Lambda$ bởi $M\Lambda$. Nếu $A$ là một ma trận quay với $A \ne I$ thì $I - A$ khả nghịch, và $(A, \mathbf{b})$ là một phép quay quanh điểm $\mathbf{c} = (I - A)^{-1}\mathbf{b}$. Sau một phép liên hợp bởi $\tau_{-\mathbf{c}}$, chính ma trận $A$ thuộc $G$. Ta gọi việc này là "đặt gốc tọa độ tại tâm". Theo @thm:wpg-ten-point-groups có năm trường hợp.

Trường hợp $G_0 = C_n$. Nếu $n \ge 2$, đặt gốc tọa độ tại một tâm của một phép quay có ma trận $R = R_{2\pi/n}$. Khi đó $R \in G$, và mỗi phần tử $(R^k, \mathbf{b})$ bằng $\tau_{\mathbf{b}} R^k$, nên $G$ được sinh bởi $T$ và $R$. Với $n = 3$, $4$ và $6$, theo @thm:wpg-ten-point-groups lưới là lục giác hoặc vuông, và một phép quay quanh $O$ rồi một phép co giãn biến nó thành $\Lambda_6$ hoặc $\Lambda_4$. Các ánh xạ này giao hoán với $R$. Ta được p1, p2, p3, p4 và p6.

Trường hợp $G_0 = D_1 = \{I, S\}$. Quay để $S = S_{\pi/2}$, và co giãn để $\Lambda_- = \mathbb{Z}(1, 0)$. Theo @lem:wpg-reflection-lattice, $\Lambda$ là $\Lambda_r$ hoặc $\Lambda_c$ với một $h > 0$ nào đó. Cho $g = (S, \mathbf{b})$ với $\mathbf{b} = (b_1, b_2)$. Vì $(I - S)\mathbf{c} = (2c_1, 0)$, một phép liên hợp bởi một phép tịnh tiến làm cho $b_1 = 0$. Khi đó $g^2 = \tau_{(0, 2b_2)}$, nên $(0, 2b_2) \in \Lambda_+$. Với $\Lambda_r$ ta có $\Lambda_+ = \mathbb{Z}(0, h)$, nên $b_2$ là $0$ hoặc $h/2$ theo modulo $h$, và ta được pm và pg. Với $\Lambda_c$ ta có $\Lambda_+ = \mathbb{Z}(0, 2h)$, nên $b_2$ là $0$ hoặc $h$ theo modulo $2h$. Nếu $b_2 = h$ thì phần tử $(S, \mathbf{b} - (1/2, h)) = (S, (-1/2, 0))$ thuộc $G$, và thêm một phép liên hợp nữa làm cho phần tịnh tiến của nó bằng $0$. Trong cả hai trường hợp $S \in G$, và nhóm là cm.

Trường hợp $G_0 = D_2 = \{\pm I, \pm S\}$. Lại cho $S = S_{\pi/2}$, nên $\Lambda$ là $\Lambda_r$ hoặc $\Lambda_c$. Đặt gốc tọa độ tại một tâm của một phép quay nửa vòng, để $-I \in G$. Cho $g = (S, \mathbf{b})$. Khi đó $g^2 = \tau_{(0, 2b_2)}$ và $((-I)g)^2 = (-S, -\mathbf{b})^2 = \tau_{(-2b_1, 0)}$, nên $(2b_1, 0) \in \Lambda_-$ và $(0, 2b_2) \in \Lambda_+$. Với $\Lambda_r$, theo modulo $\Lambda$, $\mathbf{b}$ là một trong $0$, $(1/2, 0)$, $(0, h/2)$, $(1/2, h/2)$. Vectơ thứ nhất cho pmm, thứ hai cho pmg và thứ tư cho pgg. Với vectơ thứ ba, $(S, (0, h/2))$ là một phép đối xứng trượt và $(-S, (0, h/2))$ là phép phản xạ qua đường thẳng $y = h/4$. Một phép quay một góc $\pi/2$ và một phép co giãn theo tỉ số $1/h$ đổi vai trò của hai trục và biến nhóm thành pmg, với lưới $\Lambda_r$ có $1/h$ thay cho $h$. Với $\Lambda_c$, vectơ $\mathbf{b}$ là $(i/2, jh)$ với các số nguyên $i$ và $j$. Theo modulo $\Lambda_c$ nó là $0$ hoặc $(1/2, 0)$, vì $(1/2, h) \in \Lambda_c$. Phép liên hợp bởi $\tau_{\mathbf{c}}$ với $\mathbf{c} = (1/4, h/2)$ giữ $-I$ trong $G$, vì $2\mathbf{c} \in \Lambda_c$, và nó cộng $(1/2, 0)$ vào $\mathbf{b}$. Vậy ta có thể làm cho $\mathbf{b} = 0$, và nhóm là cmm.

Trường hợp $G_0 = D_n$ với $n \ge 3$. Đặt gốc tọa độ tại một tâm của một phép quay có ma trận $R = R_{2\pi/n}$, và biến $\Lambda$ thành $\Lambda_6$ hoặc $\Lambda_4$ bởi một phép quay và một phép co giãn. Bây giờ $G_0 \subseteq H(\Lambda)$. Với $n = 4$ và $n = 6$, hai nhóm này bằng nhau và $S_0 \in G_0$. Với $n = 3$, $G_0$ là một trong hai nhóm con $D_3$ của $D_6$, và nó chứa $S_0$ hoặc $S_{\pi/2}$. Cho $S$ là ma trận phản xạ này và $g = (S, \mathbf{b}) \in G$. Vì $SRS^{-1} = R^{-1}$,
$$g R g^{-1} = (R^{-1}, (I - R^{-1})\mathbf{b}),$$
đây là một phép quay quanh điểm $\mathbf{b}$. Các phép quay của $G$ có ma trận $R^{-1}$ là các ánh xạ $(R^{-1}, \boldsymbol{\lambda})$ với $\boldsymbol{\lambda} \in \Lambda$, nên $\mathbf{b} \in (I - R^{-1})^{-1}\Lambda$. Tập này chứa $\Lambda$ với chỉ số $\lvert\det(I - R^{-1})\rvert = 2 - 2\cos(2\pi/n)$, bằng $1$, $2$ và $3$ với $n = 6$, $4$ và $3$.

Với $n = 6$, $\mathbf{b} \in \Lambda$, nên $S_0 \in G$ và nhóm là p6m. Với $n = 4$, $\mathbf{b}$ là $0$ hoặc $(1/2, 1/2)$ theo modulo $\Lambda_4$. Ta được p4m và p4g. Với $n = 3$, $\mathbf{b}$ là $0$, $C$ hoặc $2C$ theo modulo $\Lambda_6$, trong đó $C = (1/2, \sqrt{3}/6)$ là tâm của tam giác có các đỉnh $0$, $(1, 0)$ và $(1/2, \sqrt{3}/2)$, và $3C \in \Lambda_6$. Nếu $S = S_{\pi/2}$ thì $SC = C - (1, 0)$, nên $S\mathbf{b} \equiv \mathbf{b}$ và $g^2 = \tau_{\mathbf{b} + S\mathbf{b}}$ với $\mathbf{b} + S\mathbf{b} \equiv 2\mathbf{b}$. Vectơ này thuộc $\Lambda_6$ chỉ khi $\mathbf{b} \equiv 0$. Vậy $S_{\pi/2} \in G$ và nhóm là p3m1. Nếu $S = S_0$ thì $SC = (1, 0) - C$, nên $S\mathbf{b} \equiv -\mathbf{b}$. Tập $(I - R^{-1})^{-1}\Lambda$ bằng $(I - R)^{-1}\Lambda$, vì $I - R^{-1} = -R^{-1}(I - R)$ và $R\Lambda = \Lambda$. Vậy $(I - R)\mathbf{b} \in \Lambda$, và phép liên hợp bởi $\tau_{\mathbf{b}}$ giữ $R$ trong $G$. Nó thay $\mathbf{b}$ bởi $\mathbf{b} + (I - S)\mathbf{b} \equiv 3\mathbf{b} \equiv 0$. Vậy $S_0 \in G$ và nhóm là p31m. Điều này chứng minh (1).

Với (2), ánh xạ tuyến tính $M(x, y) = (x, yh'/h)$ biến $\Lambda_r$ và $\Lambda_c$ với $h$ thành chính các lưới đó với $h'$. Nó giao hoán với $-I$, $S_0$ và $S_{\pi/2}$, nên nó liên hợp mỗi hàng với $h$ thành cùng hàng đó với $h'$. Với p1 và p2, một ánh xạ tuyến tính đưa một cơ sở của lưới này đến một cơ sở của lưới kia thì giao hoán với $-I$. Các hàng khác chỉ có một lưới.

Bây giờ cho $G' = \varphi G \varphi^{-1}$ với $\varphi(x) = Mx + \mathbf{c}$. Khi đó $\varphi\tau_{\mathbf{v}}\varphi^{-1} = \tau_{M\mathbf{v}}$, nên $\varphi$ biến phép tịnh tiến thành phép tịnh tiến. Một phần tử cấp $n \ge 2$ có đúng một điểm bất động $P$, tức một phép quay cấp $n$ quanh $P$, được biến thành một phần tử như vậy với điểm bất động $\varphi(P)$. Một phép phản xạ là một phần tử cấp $2$ giữ cố định từng điểm của một đường thẳng, và nó được biến thành một phép phản xạ, với đường thẳng ảnh là gương. Một phép đối xứng trượt là một phần tử $g$ sao cho $g^2$ là một phép tịnh tiến khác $1$ và $g$ không phải là phép tịnh tiến, và trục của nó là đường thẳng duy nhất mà $g$ biến thành chính nó. Vậy các phép đối xứng trượt và trục của chúng được biến thành các phép đối xứng trượt và trục của chúng. Ánh xạ $\varphi$ cũng giữ các đường thẳng song song là song song. Do đó các câu trả lời sau là như nhau với $G$ và $G'$. Cấp lớn nhất $n$ của một phép quay là bao nhiêu? Có gương không? Có phép phản xạ hoặc phép đối xứng trượt không? Có trục trượt nào không phải là gương không? Có gương theo hai hướng không? Mỗi tâm của một phép quay cấp $n$ có nằm trên một gương không?

Ta chứng tỏ rằng các câu trả lời này phân biệt các hàng. Các nhóm p1, p2, p3, p4 và p6 không có phép phản xạ hay phép đối xứng trượt nào, còn các hàng khác thì có. Trong pm, các phần tử có ma trận $S_{\pi/2}$ là $(x, y) \mapsto (-x + m, y + kh)$ với các số nguyên $m$ và $k$, nên mỗi trục trượt là một gương $x = m/2$. Trong pg chúng là $(-x + m, y + (k + 1/2)h)$, nên không có gương. Trong cm, phép đối xứng trượt $(-x + 1/2, y + h)$ có trục $x = 1/4$, không phải là gương. Trong pgg không có gương, và trong pmg các phần tử $(x + 1/2 + m, -y + kh)$ có ma trận $S_0$ không phải là phép phản xạ, nên mọi gương đều thẳng đứng. Trong pmm và cmm, các gương là các đường thẳng $x = m/2$ cùng với $y = kh/2$ và $y = kh$. Tâm $\boldsymbol{\lambda}/2$ của phép quay nửa vòng $(-I, \boldsymbol{\lambda})$ nằm trên chúng trong pmm, nhưng trong cmm tâm $(1/4, h/2)$ thì không.

Trong p3m1, các gương bao gồm các đường thẳng $x = k/2$. Mỗi tâm của một phép quay cấp $3$ là một điểm $0$, $C$ hoặc $2C$ cộng một vectơ của $\Lambda_6$, nên nó nằm trên một trong các đường thẳng này. Trong p31m, các phần tử $(S_0, \boldsymbol{\lambda})$ là phép phản xạ khi $\lambda_1 = 0$, cho các gương $y = k\sqrt{3}/2$. Phép liên hợp bởi $R$ và $R^2$ cho các gương khác. Vậy các gương là các đường thẳng của lưới tam giác đều có các đỉnh trong $\Lambda_6$, và tâm $C$ của một tam giác không nằm trên gương nào. Trong p4m, các đường thẳng $y = k/2$ là gương, và chúng đi qua mọi tâm $\Lambda_4$ và $(1/2, 1/2) + \Lambda_4$ của các phép quay một phần tư vòng. Trong p4g, các phần tử có ma trận $\pm S_0$ là các phép đối xứng trượt với độ trượt khác không. Các phần tử có ma trận $S_{\pi/4} = R_{\pi/2}S_0$ là $(x, y) \mapsto (y - 1/2 - k, x + 1/2 + m)$, chỉ là phép phản xạ khi $m = k$, qua các đường thẳng $y = x + 1/2 + k$. Các đường thẳng này không đi qua $0$, và cùng phép tính đó với $S_{3\pi/4}$ cho các đường thẳng $x + y = k + 1/2$, cũng không đi qua $0$. Cuối cùng p6m có gương còn p6 thì không.
:::

@fig:wpg-seventeen-a và @fig:wpg-seventeen-b cho thấy một hoa văn cho mỗi nhóm. Các tên là [ký hiệu quốc tế]{.idx} của tinh thể học. Chữ p hoặc c cho biết loại ô, nguyên thủy hoặc có tâm. Chữ số là cấp lớn nhất của một phép quay. Các chữ tiếp theo cho biết có gương (m) hay có trục trượt không phải là gương (g) theo các hướng cho trước so với ô hay không, và 1 nghĩa là không có cả hai [@schattschneider1978].

::: figure fig:wpg-seventeen-a {fig=g2-wpg-seventeen-a width=0.9}
Chín nhóm hình nền có các phép quay cấp nhiều nhất là $2$. Mỗi hoa văn là quỹ đạo của một lá cờ. Các bản sao bị lật bởi một phép phản xạ hoặc một phép đối xứng trượt có màu xám, và hình bình hành nét đứt là một ô của lưới.
:::

::: figure fig:wpg-seventeen-b {fig=g2-wpg-seventeen-b width=1}
Tám nhóm hình nền có một phép quay cấp $3$, $4$ hoặc $6$, được vẽ như trong @fig:wpg-seventeen-a.
:::

::: example ex:wpg-find-p4g (Tìm hàng của một nhóm)
Cho $G$ được sinh bởi các phép tịnh tiến của $\mathbb{Z}^2$, phép quay một phần tư vòng $R = R_{\pi/2}$ và $h(x, y) = (y + 1/2, x + 1/2)$. Nhóm điểm là $D_4$, và $R \in G$. Phần tử $R^{-1}h$ có ma trận $R^{-1}S_{\pi/4} = S_0$ và phần tịnh tiến $R^{-1}(1/2, 1/2) = (1/2, -1/2)$. Theo modulo $\mathbb{Z}^2$ đây là $(1/2, 1/2)$, nên chứng minh cho p4g. Thật ra $h$ là một phép đối xứng trượt, và $\tau_{(-1, 0)}h$ là phép phản xạ qua đường thẳng $y = x + 1/2$.
:::

::: pitfall pit:wpg-p3m1-p31m
Các tên p3m1 và p31m rất dễ nhầm với nhau. Cả hai đều có nhóm điểm $D_3$ và một lưới lục giác. Trong p3m1, các gương vuông góc với các vectơ ngắn nhất của lưới, và mọi tâm của một phép quay cấp $3$ đều nằm trên một gương. Trong p31m, các gương chạy dọc theo các vectơ ngắn nhất, và có những tâm không nằm trên gương nào.
:::

::: check chk:wpg-seventeen
1. Những nhóm nào trong mười bảy nhóm không có phép phản xạ và không có phép đối xứng trượt?
2. Một nhóm có nhóm điểm $D_1$ và lưới $\Lambda_c$. Đó là nhóm nào?
3. Trong pmg, các gương có bao nhiêu hướng?
:::
