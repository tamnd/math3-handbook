---
title: Trường vectơ và định lý Poincaré-Hopf
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/06-ggb-poincare-hopf.md
source_hash: "65f998f7"
translator: agent
reviewed_by: ""
---

Tại mỗi thời điểm, gió trên Trái Đất có một hướng và một tốc độ tại mỗi nơi. Có phải luôn có một nơi không có gió? Câu trả lời là có, và lý do là số $\chi(S^2) = 2$. Trên một hành tinh có hình mặt xuyến, gió có thể thổi ở mọi nơi cùng một lúc. Mục này giải thích vì sao. Công cụ là chỉ số của một không điểm của một trường vectơ, một số nguyên đếm xem trường quay thế nào quanh không điểm đó, và định lý nói rằng các số này cộng lại bằng $\chi(S)$.

## Các không điểm trong mặt phẳng

Trước hết hãy xem bốn trường trong mặt phẳng, vẽ trong @fig:ggb-indices. Đi một vòng quanh gốc tọa độ ngược chiều kim đồng hồ trên đường tròn $(r\cos t, r\sin t)$, và quan sát hướng của trường.

1. Trường $(x, y)$ hướng ra xa gốc tọa độ. Trên đường tròn nó bằng $r(\cos t, \sin t)$, và nó quay một vòng ngược chiều kim đồng hồ.
2. Trường $(-y, x)$ chạy vòng quanh gốc tọa độ. Trên đường tròn nó bằng $r(-\sin t, \cos t) = r(\cos(t + \frac{\pi}{2}), \sin(t + \frac{\pi}{2}))$, và nó cũng quay một vòng ngược chiều kim đồng hồ.
3. Trường $(x, -y)$ là một điểm yên ngựa. Trên đường tròn nó bằng $r(\cos t, -\sin t) = r(\cos(-t), \sin(-t))$, và nó quay một vòng theo chiều kim đồng hồ.
4. Trường $(x^2 - y^2, \ 2xy)$ là bình phương $z^2$ của $z = x + iy$. Trên đường tròn nó bằng $r^2(\cos 2t, \sin 2t)$, và nó quay hai vòng ngược chiều kim đồng hồ.

Số vòng quay là [[winding-number|số vòng quấn]] của đường cong đóng mà trường vạch ra, quanh $\mathbf{0}$ (@def:winding-number). Với đường cong $(\cos nt, \sin nt)$, $0 \le t \le 2\pi$, @eq:li-winding cho $\frac{1}{2\pi}\int_0^{2\pi} n\,dt = n$. Vậy bốn không điểm có các chỉ số $1$, $1$, $-1$ và $2$.

::: figure fig:ggb-indices {fig=g3-ggb-indices width=1.0}
Bốn trường vectơ trong mặt phẳng có một không điểm tại gốc tọa độ: $(x, y)$, $(-y, x)$, $(x, -y)$ và $(x^2 - y^2, 2xy)$. Trên đường tròn nét đứt, một vài mũi tên của trường được vẽ đậm hơn. Khi điểm đi một vòng quanh đường tròn ngược chiều kim đồng hồ, trường quay $1$, $1$, $-1$ và $2$ vòng. Đó là các chỉ số của các không điểm.
:::

## Chỉ số trên một mặt

Một [[vector-field|trường vectơ]] trên mặt định hướng $S$ là một ánh xạ trơn $\mathbf{w}$ từ $S$ vào $\mathbb{R}^3$ với $\mathbf{w}(\mathbf{p}) \in T_{\mathbf{p}}S$ với mỗi $\mathbf{p}$. Trơn nghĩa là $\mathbf{w} \circ \mathbf{x}$ trơn với mỗi bản đồ $\mathbf{x}$. Một không điểm $\mathbf{p}$ của $\mathbf{w}$ là cô lập nếu có một lân cận của $\mathbf{p}$ không chứa không điểm nào khác.

Trên một mặt không có hướng cố định nào để đếm số vòng quay so với nó, nên ta dùng hệ khung $\mathbf{e}_1$, $\mathbf{e}_2$ của một bản đồ dương (@eq:lgb-frame). Cho $\mathbf{x} \colon U \to S$ là một bản đồ dương. Trường cho ánh xạ trơn
$$ \mathbf{c}(u, v) = \big( \mathbf{w} \cdot \mathbf{e}_1, \ \mathbf{w} \cdot \mathbf{e}_2 \big) \quad \text{tại } \mathbf{x}(u, v) , $$ {#eq:ggb-components}
từ $U$ vào $\mathbb{R}^2$, bằng $\mathbf{0}$ đúng tại các không điểm của $\mathbf{w}$.

::: definition def:ggb-index (Chỉ số của một không điểm)
Cho $\mathbf{p}$ là một không điểm cô lập của một trường vectơ $\mathbf{w}$ trên một mặt định hướng, cho $\mathbf{x} \colon U \to S$ là một bản đồ dương với $\mathbf{x}(\mathbf{q}) = \mathbf{p}$, và cho $r > 0$ đủ nhỏ để hình tròn đóng bán kính $r$ quanh $\mathbf{q}$ nằm trong $U$ và không chứa không điểm nào khác. Cho $\boldsymbol{\beta}_r(t) = \mathbf{q} + r(\cos t, \sin t)$ với $0 \le t \le 2\pi$. **Chỉ số** của $\mathbf{w}$ tại $\mathbf{p}$ là số vòng quấn
$$ I_{\mathbf{p}}(\mathbf{w}) = w(\mathbf{c} \circ \boldsymbol{\beta}_r, \mathbf{0}) . $$ {#eq:ggb-index}
:::

Nó là một số nguyên theo @thm:winding-integer. Nó đếm số vòng quay của $\mathbf{w}$ so với hệ khung khi ta đi một vòng quanh $\mathbf{p}$ ngược chiều kim đồng hồ. Tại một điểm $\mathbf{p}$ với $\mathbf{w}(\mathbf{p}) \ne \mathbf{0}$, cùng số đó bằng $0$, vì với $r$ nhỏ đường cong $\mathbf{c} \circ \boldsymbol{\beta}_r$ ở gần $\mathbf{c}(\mathbf{q}) \ne \mathbf{0}$, trong một nửa mặt phẳng mở không chứa $\mathbf{0}$ (@prop:li-winding-rules). Định nghĩa dùng một bản đồ, một hệ khung và một bán kính. Các kết quả tiếp theo cho thấy chỉ số không phụ thuộc vào chúng.

Viết $\mathbf{c} = (c_1, c_2)$. Tại những nơi $\mathbf{c} \ne \mathbf{0}$, đặt
$$ P = \frac{c_1 \, \partial_u c_2 - c_2 \, \partial_u c_1}{c_1^2 + c_2^2} , \qquad Q = \frac{c_1 \, \partial_v c_2 - c_2 \, \partial_v c_1}{c_1^2 + c_2^2} . $$
Theo quy tắc dây chuyền, tích phân đường của $P\,du + Q\,dv$ dọc theo một đường cong đóng $\boldsymbol{\beta}$ trong $U$ là tích phân đường của dạng trong @eq:li-winding dọc theo $\mathbf{c} \circ \boldsymbol{\beta}$, nên nó bằng $2\pi\,w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0})$. Gần mỗi điểm với $\mathbf{c} \ne \mathbf{0}$, ánh xạ $\mathbf{c}/\lVert \mathbf{c} \rVert$ có một hàm góc trơn $\psi$, và $P = \psi_u$, $Q = \psi_v$. Vậy $Q_u - P_v = \psi_{vu} - \psi_{uv} = 0$.

::: lemma lem:ggb-index-region (Các không điểm bên trong một miền đơn)
Cho $\mathbf{x} \colon U \to S$ là một bản đồ dương, và cho $R = \mathbf{x}(D)$ là một miền đơn trong bản đồ này, với biên định hướng dương $\boldsymbol{\alpha} = \mathbf{x} \circ \boldsymbol{\beta}$. Cho $\mathbf{w}$ là một trường vectơ không có không điểm nào trên $\boldsymbol{\alpha}$ và có hữu hạn không điểm $\mathbf{p}_1, \dots, \mathbf{p}_k$ trong $R$, với $\mathbf{p}_j = \mathbf{x}(\mathbf{q}_j)$. Cho $\mathbf{u} = \mathbf{w}/\lVert \mathbf{w} \rVert$ dọc theo $\boldsymbol{\alpha}$, với độ dài cung $s$. Khi đó:

1. $w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0}) = \sum_{j=1}^{k} w(\mathbf{c} \circ \boldsymbol{\beta}_j, \mathbf{0})$, trong đó $\boldsymbol{\beta}_j$ là một đường tròn quanh $\mathbf{q}_j$, chạy ngược chiều kim đồng hồ, có hình tròn đóng nằm bên trong $\boldsymbol{\beta}$ và không chứa không điểm nào khác;
2. $2\pi\,w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0}) = \displaystyle\oint_{\boldsymbol{\alpha}} \Big[ \frac{D\mathbf{u}}{ds} \Big] ds + \iint_R K\,dA$.
:::

::: proof
1. Thu nhỏ các đường tròn cho tới khi các hình tròn đóng của chúng không gặp nhau. Cho $D'$ là $D$ bỏ đi phần trong của các đường tròn. Các hàm $P$ và $Q$ thuộc lớp $C^1$ trên một tập mở chứa $D'$, cụ thể là $U$ bỏ đi các không điểm. Định lý Green (@thm:green-general) cho
$$ \oint_{\boldsymbol{\beta}} P\,du + Q\,dv - \sum_{j=1}^{k} \oint_{\boldsymbol{\beta}_j} P\,du + Q\,dv = \iint_{D'} (Q_u - P_v)\,du\,dv = 0 , $$
vì các đường tròn được chạy theo chiều kim đồng hồ trong $\partial D'$. Chia cho $2\pi$. Với các đường tròn ta chọn lúc đầu, có thể lớn hơn, áp dụng cùng lập luận cho miền giữa đường tròn lớn hơn và đường tròn nhỏ hơn. Mỗi đường tròn cho cùng một số vòng quấn.
2. Cho $\psi$ là một góc của $\mathbf{u}$ so với $\mathbf{e}_1$ dọc theo toàn bộ đường cong đóng $\boldsymbol{\alpha}$. Nó cũng liên tục tại các đỉnh, vì $\mathbf{u}$ là một trường trên $S$, không phải tiếp tuyến của đường cong. Tổng thay đổi của nó là $2\pi\,w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0})$. Theo @eq:lgb-frame-derivative, trên mỗi cạnh $[D\mathbf{u}/ds] = \psi' + a\,u' + b\,v'$. Cộng các tích phân trên các cạnh. Các số hạng $\psi'$ cho $2\pi\,w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0})$. Các hàm $a$ và $b$ trơn trên $U$, vốn chứa $D$, nên định lý Green và @eq:lgb-frame-curvature cho
$$ \oint_{\boldsymbol{\beta}} a\,du + b\,dv = \iint_D (b_u - a_v)\,du\,dv = -\iint_R K\,dA , $$
như trong chứng minh của @thm:lgb-gauss-bonnet. Vậy $\oint [D\mathbf{u}/ds]\,ds = 2\pi\,w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0}) - \iint_R K\,dA$.
:::

::: proposition prop:ggb-index-independent (Chỉ số được định nghĩa tốt)
Chỉ số $I_{\mathbf{p}}(\mathbf{w})$ không phụ thuộc vào bán kính $r$ hay vào bản đồ dương $\mathbf{x}$.
:::

::: proof
Bán kính: mục 1 của @lem:ggb-index-region, với $D$ là hình tròn có bán kính lớn hơn và $k = 1$, nói rằng hai đường tròn cho cùng một số vòng quấn.

Bản đồ: cho $\mathbf{x}$ và $\mathbf{y}$ là các bản đồ dương với $\mathbf{x}(\mathbf{q}) = \mathbf{y}(\mathbf{q}') = \mathbf{p}$. Chọn $r$ đủ nhỏ để $R = \mathbf{y}(\bar{B})$, với hình tròn đóng $\bar{B}$ bán kính $r$ quanh $\mathbf{q}'$, nằm trong ảnh của $\mathbf{x}$ và không chứa không điểm nào khác $\mathbf{p}$. Ánh xạ $\mathbf{x}^{-1} \circ \mathbf{y}$ là một vi phôi. Nó ánh xạ đường tròn lên một đường cong đóng đơn $\boldsymbol{\beta}$, và nó ánh xạ hình tròn mở lên một tập mở liên thông có biên là $\boldsymbol{\beta}$, tức là phần trong của $\boldsymbol{\beta}$ (@thm:jordan-curve). Vậy $R$ là một miền đơn trong cả hai bản đồ. Biên định hướng dương $\boldsymbol{\alpha}$ của nó như nhau với cả hai bản đồ, vì nó là đường cong có $\mathbf{N} \times \boldsymbol{\alpha}'$ hướng vào trong $R$ (@sec:ggb-triangulations). Với bản đồ $\mathbf{x}$, mục 1 của @lem:ggb-index-region nói rằng số vòng quấn dọc theo $\boldsymbol{\beta}$ là chỉ số tính trong $\mathbf{x}$, và mục 2 nói rằng $2\pi$ nhân số đó bằng
$$ \oint_{\boldsymbol{\alpha}} \Big[ \frac{D\mathbf{u}}{ds} \Big] ds + \iint_R K\,dA . $$
Với bản đồ $\mathbf{y}$ và đường tròn, mục 2 cho $2\pi$ nhân chỉ số tính trong $\mathbf{y}$ bằng cùng biểu thức đó. Biểu thức này không nhắc tới bản đồ nào. Vậy hai chỉ số bằng nhau.
:::

## Định lý

Tổng các chỉ số của một trường không phụ thuộc vào trường. Đây là **định lý Poincaré-Hopf**.

::: theorem thm:ggb-poincare-hopf (Định lý Poincaré-Hopf)
Cho $S$ là một mặt định hướng compact, và cho $\mathbf{w}$ là một trường vectơ trên $S$ có các không điểm cô lập. Khi đó $\mathbf{w}$ có hữu hạn không điểm $\mathbf{p}_1, \dots, \mathbf{p}_k$, và
$$ \sum_{j=1}^{k} I_{\mathbf{p}_j}(\mathbf{w}) = \chi(S) . $$ {#eq:ggb-poincare-hopf}
:::

::: proof
Nếu có vô hạn không điểm, chúng sẽ có một điểm giới hạn trong tập compact $S$. Điểm này là một không điểm, vì $\mathbf{w}$ liên tục, và nó không cô lập. Vậy có hữu hạn không điểm.

Theo @thm:ggb-triangulations-exist có một phép tam giác phân $T_1, \dots, T_F$ của $S$ trong đó mỗi không điểm nằm bên trong một tam giác, không nằm trên một cạnh. Mỗi tam giác là một miền đơn trong một bản đồ dương, và $\mathbf{w}$ không có không điểm nào trên biên của nó. Theo @lem:ggb-index-region và @prop:ggb-index-independent,
$$ 2\pi \sum_{\mathbf{p}_j \in T_i} I_{\mathbf{p}_j}(\mathbf{w}) = \oint_{\partial T_i} \Big[ \frac{D\mathbf{u}}{ds} \Big] ds + \iint_{T_i} K\,dA $$
với mỗi $i$, với $\mathbf{u} = \mathbf{w}/\lVert \mathbf{w} \rVert$. Cộng $F$ phương trình này. Mỗi không điểm nằm trong đúng một tam giác, nên các vế trái cộng lại bằng $2\pi$ nhân tổng của mọi chỉ số. Mỗi cạnh nằm trong hai tam giác, chạy qua nó theo hai hướng ngược nhau. Nếu $\tilde{\boldsymbol{\alpha}}(s) = \boldsymbol{\alpha}(\ell - s)$ và $\tilde{\mathbf{u}}(s) = \mathbf{u}(\ell - s)$, thì $\tilde{\mathbf{u}}' = -\mathbf{u}'$ và @eq:lgb-algebraic cho $[D\tilde{\mathbf{u}}/ds] = -[D\mathbf{u}/ds]$. Vậy các tích phân đường triệt tiêu nhau từng cặp. Các tích phân của $K$ cộng lại bằng $\iint_S K\,dA$, bằng $2\pi\chi(S)$ theo @thm:ggb-gauss-bonnet.
:::

Chứng minh cho thấy hai vế của định lý Gauss-Bonnet gặp nhau thế nào. Một trường vectơ không có không điểm trên một tam giác quay so với hệ khung theo đúng mức mà độ cong bên trong quy định. Các không điểm là những nơi mà trường buộc phải bù phần chênh lệch. Với mặt phẳng, hệ khung là hằng, $K = 0$, và mục 1 của @lem:ggb-index-region là quy tắc quen thuộc rằng số vòng quấn dọc theo một đường cong lớn bằng tổng các chỉ số bên trong.

Định lý tiếp theo được gọi là **định lý quả cầu lông**: bạn không thể chải phẳng lông trên một quả cầu mà không có một xoáy, một điểm mà tại đó lông dựng đứng.

::: theorem thm:ggb-hairy-ball (Định lý quả cầu lông)
Cho $S$ là một mặt định hướng compact với $\chi(S) \ne 0$, chẳng hạn một mặt vi phôi với mặt cầu. Khi đó mọi trường vectơ trên $S$ đều có một không điểm.
:::

::: proof
Nếu $\mathbf{w}$ không có không điểm nào, các không điểm của nó là cô lập, vì không có không điểm nào, và @eq:ggb-poincare-hopf sẽ trở thành $0 = \chi(S)$.
:::

Vậy luôn có một nơi trên Trái Đất không có gió, và một quả cầu phủ lông được chải phẳng có một xoáy ở đâu đó. Trên một mặt compact giống $g \ge 2$ ta có $\chi(S) < 0$. Mọi trường trên nó cũng có không điểm, và nếu chúng cô lập, ít nhất một trong số chúng có chỉ số âm.

## Các ví dụ

::: example ex:ggb-sphere-field (Một trường trên mặt cầu có một không điểm)
Cho $\mathbf{x}(u, v) = (2u, \ 2v, \ 1 - u^2 - v^2)/(1 + u^2 + v^2)$ là bản đồ chiếu nổi của mặt cầu đơn vị từ cực nam, với $\mathbf{x}(0, 0) = \mathbf{n} = (0, 0, 1)$, và cho $\mathbf{y}(s, t) = (2s, \ 2t, \ s^2 + t^2 - 1)/(1 + s^2 + t^2)$ là bản đồ từ cực bắc $\mathbf{n}$. Khi đó $\mathbf{y}(s, t) = \mathbf{x}(u, v)$ khi $(u, v) = (s, t)/(s^2 + t^2)$. Cho $\mathbf{w} = \mathbf{y}_s$ trên $S^2 \setminus \{\mathbf{n}\}$ và $\mathbf{w}(\mathbf{n}) = \mathbf{0}$. Trường này không có không điểm nào khác $\mathbf{n}$, và @fig:ggb-sphere-field cho thấy nó.

Theo quy tắc dây chuyền $\mathbf{y}_s = \mathbf{x}_u \, \partial_s u + \mathbf{x}_v \, \partial_s v$, và với $\rho^2 = s^2 + t^2$ ta được $\partial_s u = (t^2 - s^2)/\rho^4$ và $\partial_s v = -2st/\rho^4$. Theo các biến $u$, $v$, với $s = u/(u^2 + v^2)$ và $t = v/(u^2 + v^2)$, các đại lượng này là $v^2 - u^2$ và $-2uv$. Vậy trong bản đồ $\mathbf{x}$,
$$ \mathbf{w} = (v^2 - u^2)\,\mathbf{x}_u - 2uv\,\mathbf{x}_v , $$
trơn gần $(0, 0)$, kể cả tại $\mathbf{n}$. Bản đồ $\mathbf{x}$ dương đối với pháp tuyến hướng ra ngoài và đẳng nhiệt, với $\lVert \mathbf{x}_u \rVert = \lVert \mathbf{x}_v \rVert = \lambda = 2/(1 + u^2 + v^2)$ và $\mathbf{x}_u \cdot \mathbf{x}_v = 0$ (@prop:lgb-hemisphere). Vậy $\mathbf{e}_1 = \mathbf{x}_u/\lambda$, $\mathbf{e}_2 = \mathbf{x}_v/\lambda$, và
$$ \mathbf{c} = -\lambda\,(u^2 - v^2, \ 2uv) . $$
Trên đường tròn $(r\cos\tau, r\sin\tau)$, đại lượng này là $-\lambda r^2(\cos 2\tau, \sin 2\tau) = \lambda r^2(\cos(2\tau + \pi), \sin(2\tau + \pi))$, quay hai vòng. Vậy $I_{\mathbf{n}}(\mathbf{w}) = 2 = \chi(S^2)$, như @thm:ggb-poincare-hopf khẳng định.
:::

::: figure fig:ggb-sphere-field {fig=g3-ggb-sphere-field width=0.9}
Trường $\mathbf{w}$ của @ex:ggb-sphere-field trên mặt cầu đơn vị. Các đường dòng của nó là các đường tròn đi qua cực bắc $\mathbf{n}$, tất cả đều tiếp xúc tại đó với một hướng. Không điểm duy nhất nằm tại $\mathbf{n}$, với chỉ số $2$. Bên trái: mặt cầu nhìn từ bên cạnh. Bên phải: trường gần $\mathbf{n}$ trong bản đồ $\mathbf{x}$, tại đó nó bằng $-(u^2 - v^2, 2uv)$ nhân một thừa số dương.
:::

::: example ex:ggb-torus-field (Các trường trên mặt xuyến không có không điểm)
Trên mặt xuyến tròn xoay $\mathbf{x}(u, v) = ((a + r\cos v)\cos u, \ (a + r\cos v)\sin u, \ r\sin v)$, trường $\mathbf{w} = \mathbf{x}_u$ tiếp xúc với các vĩ tuyến, và $\lVert \mathbf{x}_u \rVert = a + r\cos v > 0$. Vậy nó không có không điểm nào, như @fig:ggb-torus-field cho thấy. Trường $\mathbf{x}_v$ dọc theo các kinh tuyến, với $\lVert \mathbf{x}_v \rVert = r$, cũng không có không điểm nào. Điều này phù hợp với $\chi = 0$: tổng trên tập rỗng các không điểm bằng $0$.
:::

::: figure fig:ggb-torus-field {fig=g3-ggb-torus-field width=0.9}
Hai trường trên mặt xuyến tròn xoay không có không điểm: trường $\mathbf{x}_u$ dọc theo các vĩ tuyến (bên trái) và trường $\mathbf{x}_v$ dọc theo các kinh tuyến (bên phải).
:::

::: example ex:ggb-height-gradient (Gradient của độ cao trên mặt cầu)
Trên mặt cầu đơn vị cho $\mathbf{w}$ là phần tiếp xúc với $S^2$ của $\mathbf{e}_3 = (0, 0, 1)$, tức là $\mathbf{w}(\mathbf{p}) = \mathbf{e}_3 - p_3\,\mathbf{p}$. Nó hướng lên trên mặt cầu, về phía cực bắc, và các không điểm của nó là hai cực. Trong bản đồ $\mathbf{x}$ của @ex:ggb-sphere-field, độ cao là $z = (1 - u^2 - v^2)/(1 + u^2 + v^2)$, và $\mathbf{w} \cdot \mathbf{x}_u = \mathbf{e}_3 \cdot \mathbf{x}_u = z_u = -4u/(1 + u^2 + v^2)^2$, và tương tự với $v$. Vậy $\mathbf{c}$ là một bội âm của $(u, v)$, quay một vòng trên một đường tròn: chỉ số tại cực bắc là $1$. Tại cực nam, trường hướng ra xa cực theo mọi hướng, và cùng phép tính trong bản đồ $\mathbf{y}$ với $s$ và $t$ được hoán đổi, để nó trở thành dương, lại cho $1$. Tổng là $2 = \chi(S^2)$.
:::

::: pitfall pit:ggb-index-sink
Chỉ số cho biết trường quay thế nào, không cho biết nó hướng vào hay hướng ra. Nguồn $(x, y)$ và giếng $(-x, -y)$ đều có chỉ số $1$: trên đường tròn, giếng bằng $r(\cos(t + \pi), \sin(t + \pi))$, cũng quay một vòng ngược chiều kim đồng hồ. Chỉ số $-1$ thuộc về điểm yên ngựa. Trong @ex:ggb-height-gradient trường hướng vào cực bắc và hướng ra khỏi cực nam, và cả hai chỉ số đều bằng $1$.
:::

::: check chk:ggb-poincare-hopf
1. Tìm chỉ số tại $\mathbf{0}$ của các trường phẳng $(y, x)$ và $(-y, -x)$.
2. Một trường trên một mặt giống $2$ chỉ có các không điểm chỉ số $-1$. Có bao nhiêu không điểm như vậy?
3. Vì sao @thm:ggb-hairy-ball không áp dụng được cho mặt xuyến?
:::
