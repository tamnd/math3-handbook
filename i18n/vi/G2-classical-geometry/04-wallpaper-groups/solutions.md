---
title: Lời giải
source: content/G2-classical-geometry/04-wallpaper-groups/solutions.md
source_hash: "67169021"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wpg-discrete
1. Không. Các ảnh $(t, 0)$ của $O$ phủ kín trục $x$, nên có vô hạn ảnh nằm trong mỗi đĩa quanh $O$.
2. Theo @prop:ipl-conjugation, nó là $\tau_{-(2, 0)} = \tau_{(-2, 0)}$.
3. Có, cho cả hai. Phép quay nửa vòng biến viên gạch $[m, m + 1] \times [n, n + 1]$ thành $[-m - 1, -m] \times [-n - 1, -n]$, và $(-m - 1) + (-n - 1)$ cùng tính chẵn lẻ với $m + n$. Vectơ $(2, 0)$ có tổng chẵn.
:::

::: answer chk:wpg-frieze
1. Nhảy chụm p11m. Chữ D có một gương nằm ngang và không có đối xứng nào khác.
2. Nhảy lò cò xoay p2. Chữ N có một phép quay nửa vòng và không có gương.
3. Không. Bình phương của nó là $\tau_{(2/3, 0)}$, và $(2/3, 0) \notin \mathbb{Z}(1, 0)$.
:::

::: answer chk:wpg-lattices
1. Không, vì $\lVert (1, 2) \rVert < \lVert (3, 0) \rVert$. @alg:wpg-lattice-reduce cho $(1, 2)$, $(2, -2)$, với $\mathbf{u} \cdot \mathbf{v} = -2$. Khi đó $0 < 4 < 5$, và lưới là xiên.
2. $\lvert 2 \cdot 3 - 1 \cdot 1 \rvert = 5$.
3. Không. Theo @thm:wpg-five-lattices, $H(\Lambda) = D_6$, và nhóm này không có phép quay cấp $4$.
:::

::: answer chk:wpg-wallpaper
1. Không. Theo @thm:wpg-ten-point-groups, nó sẽ là $C_{10}$ hoặc $D_5$, với một phép quay cấp $10$ hoặc $5$.
2. Vuông, theo @thm:wpg-ten-point-groups.
3. Có. Điểm $O$ được giữ cố định bởi phép đồng nhất và bởi phép quay nửa vòng, một phần tử cho mỗi ma trận trong hai ma trận của $G_0$.
:::

::: answer chk:wpg-seventeen
1. p1, p2, p3, p4 và p6.
2. cm. Chứng minh của @thm:wpg-seventeen chỉ cho cm với $D_1$ và $\Lambda_c$.
3. Một. Các phần tử với ma trận phản xạ còn lại là các phép đối xứng trượt.
:::

::: answer chk:wpg-recognize
1. Không. Các nhóm với $n = 3$ là p3, nhóm này không có phép đối xứng trượt, và p3m1 và p31m, hai nhóm này có gương.
2. Ô của $\Lambda_6$ có diện tích $\sqrt{3}/2$, và $\lvert D_6 \rvert = 12$, nên diện tích là $\sqrt{3}/24$.
3. $\frac{1}{2} + 1 + \frac{1}{4} + \frac{1}{4} = 2$.
:::

::: answer chk:wpg-compute
1. Bước 2 cho $k = 7$ và $\mathbf{v} = (0, 1)$, và bước 3 trả về $(1, 0)$, $(0, 1)$.
2. $R_{\pi/2}(1, 0) = (0, 1)$ không thuộc $\Lambda_6$, nên phần tử sinh không giữ lưới.
:::

## Bài tập

::: solution exr:wpg-frieze-letters
1. Nhảy lò cò p1: L không có đối xứng nào.
2. Đi ngang p1m1: một đường thẳng đứng giữa b và d là một gương, và các phép tịnh tiến dời đi hai chữ cái.
3. Nhảy chụm xoay p2mm: H có một gương thẳng đứng, một gương nằm ngang và một phép quay nửa vòng.
4. Bước p11g: phép phản xạ qua đường giữa biến p thành b ở cùng chỗ, nên phép phản xạ theo sau bởi một phép trượt một chữ cái biến đường viền thành chính nó. Không có gương và không có phép quay nửa vòng.
:::

::: solution exr:wpg-lattice-type
1. Rút gọn thành $(0, 2)$, $(3, 0)$ với $\mathbf{u} \cdot \mathbf{v} = 0$ và độ dài khác nhau: chữ nhật.
2. $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert = 2$ và $2\mathbf{u} \cdot \mathbf{v} = 4 = \lVert \mathbf{u} \rVert^2$: lục giác.
3. Độ dài bằng nhau và $\mathbf{u} \cdot \mathbf{v} = 0$: vuông.
4. @alg:wpg-lattice-reduce cho cơ sở rút gọn $(-1, 1)$, $(1, 2)$. Khi đó $\lVert \mathbf{u} \rVert^2 = 2 < 5$ và $2\lvert\mathbf{u} \cdot \mathbf{v}\rvert = 2$: chữ nhật tâm.
:::

::: solution exr:wpg-hex-orders
Với $n = 2$, $3$ và $6$. Theo @thm:wpg-five-lattices, $H(\Lambda_6) = D_6$, và các phép quay của nó có cấp $1$, $2$, $3$ và $6$. Cấp $4$ bị loại trừ bởi bảng, và cấp $5$ bởi @thm:wpg-crystallographic.
:::

::: solution exr:wpg-reduce-hand
Ở đây $\mathbf{u} \cdot \mathbf{v} / \lVert \mathbf{u} \rVert^2 = 63/37$, nên $k = 2$ và $\mathbf{v} - 2\mathbf{u} = (-2, 1)$, vectơ này ngắn hơn. Đổi chỗ: $\mathbf{u} = (-2, 1)$, $\mathbf{v} = (6, 1)$. Bây giờ tỉ số là $-11/5$, $k = -2$ và $\mathbf{v} + 2\mathbf{u} = (2, 3)$, với $13 \ge 5$. Cơ sở rút gọn là $(-2, 1)$, $(2, 3)$. Vì $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$ và $2\lvert\mathbf{u} \cdot \mathbf{v}\rvert = 2$ không bằng $0$ cũng không bằng $5$, lưới là xiên. Diện tích của nó là $\lvert 6 \cdot 3 - 1 \cdot 10 \rvert = 8$.
:::

::: solution exr:wpg-p4g-point-group
$G_0 = D_4 = \{I, R_{\pi/2}, R_\pi, R_{3\pi/2}, S_0, S_{\pi/4}, S_{\pi/2}, S_{3\pi/4}\}$. Theo chứng minh của @thm:wpg-seventeen, các phần tử với các ma trận $S_0$ và $S_{\pi/2}$ là các phép đối xứng trượt với phép trượt khác không, còn các phần tử với $S_{\pi/4}$ và $S_{3\pi/4}$ bao gồm các phép phản xạ qua các đường thẳng $y = x + 1/2 + k$ và $x + y = k + 1/2$. Vậy câu trả lời là $S_{\pi/4}$ và $S_{3\pi/4}$.
:::

::: solution exr:wpg-frieze-generators
Đặt $\tau = \tau_{(1, 0)}$ và $g = (S_0, (1/2, 0))$, với bảng của @thm:wpg-seven-friezes. Nhảy lò cò là $\langle \tau \rangle$, bước là $\langle g \rangle$ (vì $g^2 = \tau$), đi ngang là $\langle \tau, S_{\pi/2} \rangle$, nhảy lò cò xoay là $\langle \tau, -I \rangle$, nhảy chụm là $\langle \tau, S_0 \rangle$, đi ngang xoay là $\langle g, S_{\pi/2} \rangle$ và nhảy chụm xoay là $\langle \tau, S_0, S_{\pi/2} \rangle$. Một nhóm có một phần tử sinh là nhóm cyclic. Nhảy chụm có phần tử $S_0$ cấp $2$, còn một nhóm cyclic vô hạn thì không có phần tử như vậy. Trong bốn nhóm còn lại, một phép phản xạ hoặc một phép quay nửa vòng liên hợp $\tau$ thành $\tau^{-1}$, nên chúng không giao hoán. Vậy chỉ nhảy lò cò và bước cần một phần tử sinh.
:::

::: solution exr:wpg-symmorphic-four
Trong mười ba hàng kia, mọi phần tử sinh đều giữ cố định $O$, nên $O$ được giữ cố định bởi một phần tử với mỗi ma trận của $G_0$. Với pg, xem @ex:wpg-symmorphic. Trong pmg và pgg, các phần tử với ma trận $S_0$ là $(x, y) \mapsto (x + 1/2 + m, -y + c)$ với một $c$ nào đó, có phép trượt khác không, nên không phần tử nào có điểm bất động. Trong p4g, điều tương tự đúng với $S_0$ theo chứng minh của @thm:wpg-seventeen. Phép liên hợp bởi một song ánh afin biến điểm bất động thành điểm bất động, nên câu trả lời không phụ thuộc vào tọa độ.
:::

::: solution exr:wpg-brick-wall
Các phép tịnh tiến theo $(2, 0)$ và $(1, 1)$ biến bức tường thành chính nó, nên $\Lambda = \mathbb{Z}(2, 0) + \mathbb{Z}(1, 1)$. Các gương là các đường thẳng đứng $x = m$ và các đường nằm ngang $y = k + 1/2$ đi qua giữa các hàng. Các đường vữa giữa các hàng không là gương, vì các mạch nối ở trên và ở dưới lệch nhau. Vậy $n = 2$ với gương theo hai hướng, và phép quay nửa vòng quanh $(3/2, 1)$ có tâm không nằm trên gương nào. Theo sơ đồ, nhóm là cmm. Hàm `Identify` cho cùng câu trả lời.
:::

::: hint exr:wpg-no-translations
Ánh xạ $p$ là đơn ánh trên $G$, nên chỉ cần chứng tỏ rằng $G_0$ hữu hạn. Nếu không, $G$ có vô hạn phép quay. Nếu tất cả có chung một tâm, các ảnh của một điểm khác tâm nằm trên một đường tròn và có vô hạn ảnh. Nếu không, hoán tử của hai phép quay có tâm khác nhau là một phép tịnh tiến khác phép đồng nhất.
:::

::: hint exr:wpg-crystallographic-cyclotomic
Đa thức là $x^2 - 2\cos(2\pi/n)\, x + 1$, và nó có nghiệm $e^{2\pi i/n}$. Bậc của $e^{2\pi i/n}$ trên $\mathbb{Q}$ là $\varphi(n)$, và $\varphi(n) \le 2$ chỉ khi $n = 1, 2, 3, 4, 6$.
:::

::: hint exr:wpg-forced-lattice
Lấy $\mathbf{u} \ne 0$ trong $\Lambda$. Khi đó $R\mathbf{u} \in \Lambda$ theo @prop:wpg-point-group-acts, và nó không nằm trên đường thẳng $\mathbb{R}\mathbf{u}$.
:::

::: hint exr:wpg-pm-pg
Các phần tử của pg là các phép tịnh tiến và các phép đối xứng trượt với phép trượt khác không, nên pg không có phần tử cấp $2$. Các phép phản xạ của pm có cấp $2$.
:::

::: hint exr:wpg-domain-p4g
Trong các tọa độ của @thm:wpg-seventeen, các gương $x + y = 1/2$, $x - y = 1/2$ và các ảnh của chúng bao quanh một hình vuông có tâm $O$. Lấy một phần tư của nó, tam giác với các đỉnh $O$, $(1/2, 0)$ và $(0, 1/2)$. Diện tích của nó là $1/8$.
:::

::: hint exr:wpg-compute-name
Các câu trả lời là p4g với cơ sở rút gọn $(-1, 0)$, $(0, 1)$ của một lưới vuông, và p31m với cơ sở rút gọn $(1, 0)$, $(-1/2, \sqrt{3}/2)$ của một lưới lục giác. Trong trường hợp cuối, $(S_0, (0, 1/2))$ liên hợp $R_{\pi/2}$ thành một phép quay quanh $(0, 1/2)$, và $R_{\pi/2}$ nhân với phép quay này là phép tịnh tiến theo $(-1/2, -1/2)$, vectơ này không thuộc $\mathbb{Z}^2$.
:::

::: hint exr:wpg-fedorov
Bài báo viết bằng tiếng Nga. [@schattschneider1978] cho lịch sử và một bảng các tên trong nhiều hệ ký hiệu.
:::

::: hint exr:wpg-polya-motif
Các điểm có nhóm con ổn định không tầm thường nằm trên hữu hạn gương và tâm quay trong mỗi ô, nên hầu hết các điểm có nhóm con ổn định tầm thường. Một đối xứng của hoa văn biến họa tiết tại $P$ thành một họa tiết $g(\text{motif})$, và họa tiết không có đối xứng nào.
:::

::: hint exr:wpg-full-symbols
Ký hiệu đầy đủ của pmg là p2mg. Mỗi vị trí sau chữ số ứng với một hướng của ô.
:::

::: hint exr:wpg-cost-list
Một dấu sao có giá $1$ và mỗi chữ số có giá ít nhất $1/4$, nên một từ có nhiều nhất hai dấu sao và dấu chéo gộp lại, hoặc một $\mathrm{o}$. Sau đó liệt kê các chữ số có thể bù cho giá bằng $2$: với từ không có dấu sao, các giá $(n - 1)/n$ phải cộng lại bằng $2$.
:::
