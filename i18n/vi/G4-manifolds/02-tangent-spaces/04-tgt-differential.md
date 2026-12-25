---
title: Vi phân trong tọa độ
source: content/G4-manifolds/02-tangent-spaces/04-tgt-differential.md
source_hash: "dfdc75c5"
translator: agent
reviewed_by: ""
---

Một ánh xạ trơn biến đường cong thành đường cong, nên nó phải biến vectơ tiếp xúc thành vectơ tiếp xúc. Với đạo hàm tại một điểm, việc này chỉ mất một dòng. Mục này định nghĩa vi phân của một ánh xạ trơn, chứng minh quy tắc dây chuyền, rồi dùng bản đồ để đặt tọa độ lên mỗi không gian tiếp xúc. Kết quả là $\dim T_pM = n$, và trong các tọa độ này vi phân chính là ma trận Jacobi của N2.

## Vi phân

::: definition def:tgt-differential (Vi phân)
Cho $F \colon M \to N$ là một ánh xạ trơn và $p \in M$. **Vi phân** của $F$ tại $p$ là ánh xạ $dF_p \colon T_pM \to T_{F(p)}N$ cho bởi
$$ dF_p(v)(f) = v(f \circ F) \qquad \text{với } v \in T_pM , \ f \in C^\infty(N) . $$ {#eq:tgt-differential}
:::

::: lean def:tgt-differential
:::

Hàm $f \circ F$ trơn trên $M$ theo @prop:tgt-composition, nên vế phải có nghĩa. Ánh xạ $dF_p(v)$ tuyến tính theo $f$, và nó là một đạo hàm tại $F(p)$:
$$ dF_p(v)(fg) = v\big( (f \circ F)(g \circ F) \big) = f(F(p)) \, dF_p(v)(g) + g(F(p)) \, dF_p(v)(f) . $$
Ánh xạ $dF_p$ tuyến tính theo $v$, vì tổng và bội của các đạo hàm tại một điểm được lấy theo từng giá trị. Vậy $dF_p$ là một ánh xạ tuyến tính giữa các không gian tiếp xúc. Nhiều sách viết nó là $F_*$ và gọi nó là ánh xạ đẩy tới. @fig:tgt-differential cho thấy hình ảnh đằng sau định nghĩa, mà @prop:tgt-velocity-derivation dưới đây sẽ nói chính xác: $dF_p$ biến vận tốc của một đường cong qua $p$ thành vận tốc của ảnh của nó.

::: figure fig:tgt-differential {fig=g4-tgt-differential width=1.0}
Vi phân của bản đồ chiếu nổi $\varphi_N \colon S^2 \setminus \{ N \} \to \mathbb{R}^2$. (a) Một đường cong $\gamma$ trên $S^2$ qua một điểm $p$, với vận tốc $\gamma'(0)$ của nó trong mặt phẳng tiếp xúc tại $p$. (b) Đường cong ảnh $\varphi_N \circ \gamma$ trong mặt phẳng, với vận tốc $d(\varphi_N)_p\big( \gamma'(0) \big)$ của nó.
:::

::: theorem thm:tgt-chain-rule (Quy tắc dây chuyền)
Cho $F \colon M \to N$ và $G \colon N \to P$ là các ánh xạ trơn và $p \in M$. Khi đó
$$ d(G \circ F)_p = dG_{F(p)} \circ dF_p . $$ {#eq:tgt-chain-rule}
Ngoài ra $d(\mathrm{id}_M)_p = \mathrm{id}_{T_pM}$. Nếu $F$ là một vi phôi thì $dF_p$ là một đẳng cấu, với ánh xạ ngược $d(F^{-1})_{F(p)}$.
:::

::: proof
Với $v \in T_pM$ và $f \in C^\infty(P)$,
$$ d(G \circ F)_p(v)(f) = v(f \circ G \circ F) = dF_p(v)(f \circ G) = dG_{F(p)}\big( dF_p(v) \big)(f) . $$
Ánh xạ đồng nhất cho $d(\mathrm{id})_p(v)(f) = v(f)$. Nếu $F$ có ánh xạ ngược trơn $F^{-1}$, áp dụng @eq:tgt-chain-rule cho $F^{-1} \circ F = \mathrm{id}_M$ và cho $F \circ F^{-1} = \mathrm{id}_N$.
:::

::: lean thm:tgt-chain-rule
:::

Hãy so sánh với quy tắc dây chuyền của N2, nơi chứng minh cần các ước lượng phần dư. Ở đây toàn bộ phần giải tích nằm trong @thm:tgt-basis, và quy tắc dây chuyền là một hệ quả hình thức của định nghĩa. Giải tích quay lại khi ta tính $dF_p$ trong tọa độ.

Vi phân cũng tương thích với các tập con mở. Nếu $U \subseteq M$ mở thì $F|_U = F \circ \iota$, và $d(F|_U)_p = dF_p \circ d\iota_p$. Qua phép đồng nhất của @prop:tgt-open-subset, $d\iota_p$ là ánh xạ đồng nhất, nên $d(F|_U)_p = dF_p$. Ta có thể tính vi phân trên bất kỳ tập mở nào chứa $p$.

::: corollary cor:tgt-dimension (Số chiều của không gian tiếp xúc) {lean="none: chứng minh cần định lý về không gian tiếp xúc của không gian Euclid, mà thư viện này chưa phát biểu"}
Cho $M$ là một đa tạp trơn $n$ chiều và $p \in M$. Khi đó $\dim T_pM = n$.
:::

::: proof
Cho $(U, \varphi)$ là một bản đồ trơn tại $p$. Theo @prop:tgt-composition, $\varphi \colon U \to \varphi(U)$ là một vi phôi, nên $d\varphi_p \colon T_pU \to T_{\varphi(p)}\varphi(U)$ là một đẳng cấu theo @thm:tgt-chain-rule. Không gian thứ nhất là $T_pM$, theo @prop:tgt-open-subset, và không gian thứ hai có số chiều $n$, theo @thm:tgt-basis.
:::

## Vi phân giữa các không gian Euclid

Với một tập mở $U \subseteq \mathbb{R}^n$, ta đồng nhất $T_{\mathbf{a}}U$ với $\mathbb{R}^n$ theo @thm:tgt-basis: vectơ $\mathbf{v}$ đại diện cho đạo hàm $D_{\mathbf{v}}|_{\mathbf{a}}$. Qua phép đồng nhất này, $dF_{\mathbf{a}}$ là gì?

::: proposition prop:tgt-jacobian (Vi phân là ma trận Jacobi) {lean="none: thư viện này có không gian tiếp xúc như không gian các đạo hàm tại một điểm, nhưng không có kết quả này"}
Cho $U \subseteq \mathbb{R}^n$ và $V \subseteq \mathbb{R}^m$ mở, và cho $F \colon U \to V$ trơn. Khi đó
$$ dF_{\mathbf{a}}\Big( \frac{\partial}{\partial x^j}\Big|_{\mathbf{a}} \Big) = \sum_{i=1}^m \frac{\partial F^i}{\partial x^j}(\mathbf{a}) \, \frac{\partial}{\partial y^i}\Big|_{F(\mathbf{a})} . $$ {#eq:tgt-jacobian}
Vậy trong các cơ sở gồm các đạo hàm riêng theo tọa độ, $dF_{\mathbf{a}}$ có [[jacobian-matrix|ma trận Jacobi]] $\big( \partial F^i/\partial x^j(\mathbf{a}) \big)$, và $dF_{\mathbf{a}}(D_{\mathbf{v}}) = D_{\mathbf{w}}$ với $\mathbf{w} = DF(\mathbf{a})\mathbf{v}$ cho bởi [[total-derivative|đạo hàm toàn phần]] của N2.
:::

::: proof
Theo @eq:tgt-basis, hệ số của $\partial/\partial y^i$ trong $dF_{\mathbf{a}}(\partial/\partial x^j|_{\mathbf{a}})$ là giá trị của nó trên hàm tọa độ $y^i$. Giá trị này là $\partial/\partial x^j|_{\mathbf{a}} (y^i \circ F) = \partial F^i/\partial x^j(\mathbf{a})$.
:::

Vậy với các tập mở của không gian Euclid thì không có gì mới: vi phân là đạo hàm toàn phần. Điểm khác là bây giờ $dF_p$ có nghĩa trên mọi đa tạp.

## Vectơ tiếp xúc tọa độ

Một bản đồ biến điều này thành tọa độ trên $T_pM$. Cho $(U, \varphi)$ là một bản đồ trơn tại $p$, và viết $\varphi = (x^1, \dots, x^n)$, để các hàm tọa độ $x^i$ là các hàm trơn trên $U$.

::: definition def:tgt-coordinate-vectors (Vectơ tiếp xúc tọa độ)
**Các vectơ tiếp xúc tọa độ** của bản đồ $(U, \varphi)$ tại $p$ là
$$ \frac{\partial}{\partial x^i}\Big|_p = (d\varphi_p)^{-1}\Big( \frac{\partial}{\partial x^i}\Big|_{\varphi(p)} \Big) , \qquad i = 1, \dots, n . $$
Chúng tác động lên một hàm $f$ xác định gần $p$ bằng các đạo hàm riêng của biểu diễn địa phương của nó:
$$ \frac{\partial}{\partial x^i}\Big|_p f = \frac{\partial \hat{f}}{\partial x^i}\big( \varphi(p) \big) , \qquad \hat{f} = f \circ \varphi^{-1} . $$ {#eq:tgt-coordinate-vector}
:::

::: lean def:tgt-coordinate-vectors
:::

Công thức này suy ra từ @eq:tgt-differential với $F = \varphi^{-1}$, vì $(d\varphi_p)^{-1} = d(\varphi^{-1})_{\varphi(p)}$. Theo @cor:tgt-dimension và chứng minh của nó, các vectơ tiếp xúc tọa độ tại $p$ tạo thành một cơ sở của $T_pM$. Mỗi $v \in T_pM$ viết được là
$$ v = \sum_{i=1}^n v(x^i) \, \frac{\partial}{\partial x^i}\Big|_p , $$ {#eq:tgt-components}
như ta thấy khi áp dụng $d\varphi_p$ và @eq:tgt-basis. Các số $v^i = v(x^i)$ là các thành phần của $v$ trong bản đồ.

::: example ex:tgt-north-pole (Vectơ tọa độ tại cực bắc)
Lấy bản đồ $\varphi_S$ của $S^2$, với $\varphi_S(N) = \mathbf{0}$ và $\varphi_S^{-1}(\mathbf{u}) = (2\mathbf{u}, 1 - s)/(1 + s)$. Cho $f$ là một hàm trơn trên $\mathbb{R}^3$ và dùng thu hẹp của nó lên $S^2$. Theo @eq:tgt-coordinate-vector và quy tắc dây chuyền,
$$ \frac{\partial}{\partial u^1}\Big|_N f = \frac{\partial}{\partial u^1} f\big( \varphi_S^{-1}(\mathbf{u}) \big) \Big|_{\mathbf{u} = \mathbf{0}} = \nabla f(N) \cdot \frac{\partial \varphi_S^{-1}}{\partial u^1}(\mathbf{0}) = \nabla f(N) \cdot (2, 0, 0) , $$
vì $\partial s/\partial u^1 = 2u^1$ bằng không tại $\mathbf{0}$. Vậy $\partial/\partial u^1|_N$ tác động như đạo hàm theo hướng $2\mathbf{e}_1$, và $\partial/\partial u^2|_N$ như đạo hàm theo hướng $2\mathbf{e}_2$. Chúng sinh ra mặt phẳng $N^\perp$ của @sec:tgt-velocities. Thừa số $2$ cho biết bản đồ $\varphi_S$ thu ngắn độ dài đi $2$ lần ở gần $N$.
:::

## Vi phân trong tọa độ

Bây giờ cho $F \colon M \to N$ trơn, với các bản đồ $(U, \varphi) = (x^j)$ tại $p$ và $(V, \psi) = (y^i)$ tại $F(p)$, và $F(U) \subseteq V$. Đặt $\hat{F} = \psi \circ F \circ \varphi^{-1}$. Vì $F = \psi^{-1} \circ \hat{F} \circ \varphi$ trên $U$, quy tắc dây chuyền và @prop:tgt-jacobian cho
$$ dF_p\Big( \frac{\partial}{\partial x^j}\Big|_p \Big) = \sum_{i=1}^m \frac{\partial \hat{F}^i}{\partial x^j}\big( \varphi(p) \big) \, \frac{\partial}{\partial y^i}\Big|_{F(p)} . $$ {#eq:tgt-differential-coordinates}
Nói cách khác: trong các cơ sở gồm các vectơ tiếp xúc tọa độ, ma trận của $dF_p$ là ma trận Jacobi của biểu diễn địa phương. Đây là cách ta tính vi phân trong thực hành.

::: example ex:tgt-height-differential (Vi phân của hàm độ cao)
Theo @eq:tgt-height-north, hàm độ cao trong bản đồ $\varphi_N$ là $\hat{h} = (s - 1)/(s + 1)$. Các đạo hàm riêng của nó là
$$ \frac{\partial \hat{h}}{\partial u^i} = \frac{2u^i (s + 1) - 2u^i (s - 1)}{(s + 1)^2} = \frac{4u^i}{(s + 1)^2} . $$
Vậy $dh_p\big( \partial/\partial u^i|_p \big) = 4u^i/(s + 1)^2 \cdot d/dt$, trong đó $d/dt$ là vectơ tọa độ của $\mathbb{R}$. Nó chỉ bằng không tại $\mathbf{u} = \mathbf{0}$, tức là cực nam. Trong bản đồ $\varphi_S$, cùng phép tính đó với $\hat{h} = (1 - s)/(1 + s)$ cho thấy $dh$ bằng không tại cực bắc và không bằng không ở điểm nào khác trong bản đồ này.
:::

::: example ex:tgt-column-differential (Nhóm quay tại phần tử đơn vị)
Lấy $F(A) = A\mathbf{e}_3$ của @ex:tgt-column, bản đồ Cayley $c$ tại $I$ với $c(I) = \mathbf{0}$, và bản đồ $\varphi_S$ tại $F(I) = N$. Với $\mathbf{w}$ nhỏ, $c^{-1}(\mathbf{w}) = (I - \hat{\mathbf{w}})(I + \hat{\mathbf{w}})^{-1} = I - 2\hat{\mathbf{w}} + O(\lVert \mathbf{w} \rVert^2)$. Vì $\hat{\mathbf{w}}\mathbf{e}_3 = \mathbf{w} \times \mathbf{e}_3 = (w^2, -w^1, 0)$,
$$ F\big( c^{-1}(\mathbf{w}) \big) = (-2w^2, \, 2w^1, \, 1) + O(\lVert \mathbf{w} \rVert^2) , \qquad \hat{F}(\mathbf{w}) = \varphi_S\big( F(c^{-1}(\mathbf{w})) \big) = (-w^2, \, w^1) + O(\lVert \mathbf{w} \rVert^2) . $$
Vậy ma trận của $dF_I$ là $\begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \end{pmatrix}$. Nó có hạng $2$, và hạt nhân của nó được sinh bởi $\partial/\partial w^3|_I$. Các đường cong gồm các phép quay quanh trục $z$ giữ cố định $\mathbf{e}_3$, và vận tốc của chúng tạo thành hạt nhân này.
:::

## Đổi tọa độ

Hai bản đồ tại $p$ cho hai cơ sở của $T_pM$. Chúng liên hệ với nhau thế nào? Áp dụng @eq:tgt-differential-coordinates cho ánh xạ đồng nhất, với bản đồ $\varphi = (x^i)$ ở nguồn và $\tilde{\varphi} = (\tilde{x}^j)$ ở đích. Biểu diễn địa phương là ánh xạ chuyển $\tilde{\varphi} \circ \varphi^{-1}$.

::: proposition prop:tgt-change-of-coordinates (Quy tắc đổi tọa độ) {lean="none: thư viện này có không gian tiếp xúc như không gian các đạo hàm tại một điểm, nhưng không có kết quả này"}
Cho $(x^i)$ và $(\tilde{x}^j)$ là tọa độ của hai bản đồ trơn tại $p$. Khi đó
$$ \frac{\partial}{\partial x^i}\Big|_p = \sum_{j=1}^n \frac{\partial \tilde{x}^j}{\partial x^i}(p) \, \frac{\partial}{\partial \tilde{x}^j}\Big|_p , $$ {#eq:tgt-change-basis}
trong đó $\partial \tilde{x}^j/\partial x^i(p)$ là đạo hàm riêng của ánh xạ chuyển $\tilde{\varphi} \circ \varphi^{-1}$ tại $\varphi(p)$. Các thành phần của $v \in T_pM$ thay đổi theo
$$ \tilde{v}^j = \sum_{i=1}^n \frac{\partial \tilde{x}^j}{\partial x^i}(p) \, v^i . $$ {#eq:tgt-change-components}
:::

::: proof
Công thức thứ nhất là @eq:tgt-differential-coordinates cho ánh xạ đồng nhất của $M$. Với công thức thứ hai, $\tilde{v}^j = v(\tilde{x}^j)$ theo @eq:tgt-components. Viết $v = \sum_i v^i \, \partial/\partial x^i|_p$ và áp dụng @eq:tgt-coordinate-vector cho $f = \tilde{x}^j$.
:::

Quy tắc @eq:tgt-change-components là lối thứ hai của @sec:tgt-velocities: một vectơ tiếp xúc có một vectơ thành phần trong mỗi bản đồ, và các vectơ này thay đổi theo ma trận Jacobi của ánh xạ chuyển. Đây là định nghĩa cũ của vectơ phản biến trong vật lý.

::: example ex:tgt-polar (Tọa độ cực)
Trên $\mathbb{R}^2$ bỏ đi một tia, lấy bản đồ cực $(r, \theta)$, với $x = r\cos\theta$ và $y = r\sin\theta$. Theo @eq:tgt-change-basis với $(x^i) = (r, \theta)$ và $(\tilde{x}^j) = (x, y)$,
$$ \frac{\partial}{\partial r} = \cos\theta \, \frac{\partial}{\partial x} + \sin\theta \, \frac{\partial}{\partial y} , \qquad \frac{\partial}{\partial \theta} = -r\sin\theta \, \frac{\partial}{\partial x} + r\cos\theta \, \frac{\partial}{\partial y} . $$
Vectơ $\partial/\partial r$ là vectơ đơn vị hướng ra xa $\mathbf{0}$, còn $\partial/\partial \theta$ có độ dài $r$ và chỉ dọc theo đường tròn. Một vectơ tọa độ phụ thuộc vào cả bản đồ, không chỉ vào tọa độ của chính nó. Trong bản đồ $(r, \tilde{\theta})$ với $\tilde{\theta} = \theta - r$, vectơ tọa độ thứ nhất là $\partial/\partial r + \partial/\partial \theta$, vì dọc theo một đường cong với $\tilde{\theta}$ cố định, cả $r$ và $\theta$ đều tăng với tốc độ $1$.
:::

@fig:tgt-coordinate-change cho thấy hai bản đồ của $S^2$ tại một điểm. Bản đồ chiếu nổi $\varphi_N$ và bản đồ kinh độ và vĩ độ cho hai cơ sở của cùng một mặt phẳng.

::: figure fig:tgt-coordinate-change {fig=g4-tgt-coordinate-change width=0.9}
Hai cơ sở tọa độ của $T_pS^2$ tại điểm $p$ có kinh độ $\pi/4$ và vĩ độ $\pi/6$. Các vectơ $\partial/\partial u^1$ và $\partial/\partial u^2$ đến từ bản đồ chiếu nổi $\varphi_N$, còn các vectơ $\partial/\partial \theta$ và $\partial/\partial \phi$ đến từ bản đồ kinh độ $\theta$ và vĩ độ $\phi$. Các đường lưới của cả hai bản đồ đều đi qua $p$.
:::

## Vận tốc của đường cong

Một đường cong trơn trong $M$ là một ánh xạ trơn $\gamma \colon J \to M$ trên một khoảng mở $J$. Vận tốc của nó là ảnh của vectơ đơn vị của $\mathbb{R}$.

::: definition def:tgt-velocity (Vận tốc của đường cong)
Cho $\gamma \colon J \to M$ là một đường cong trơn và $t_0 \in J$. **Vận tốc của đường cong** $\gamma$ tại $t_0$ là
$$ \gamma'(t_0) = d\gamma_{t_0}\Big( \frac{d}{dt}\Big|_{t_0} \Big) \in T_{\gamma(t_0)}M . $$
Nó tác động lên các hàm theo $\gamma'(t_0) f = (f \circ \gamma)'(t_0)$.
:::

::: lean def:tgt-velocity
:::

Trong một bản đồ $(x^i)$, đường cong có các thành phần $\hat{\gamma}^i = x^i \circ \gamma$, và @eq:tgt-differential-coordinates cho $\gamma'(t_0) = \sum_i (\hat{\gamma}^i)'(t_0) \, \partial/\partial x^i|_{\gamma(t_0)}$. Nếu $M$ là một tập mở của $\mathbb{R}^n$, đây là vectơ vận tốc thông thường của N1 và N2.

::: proposition prop:tgt-velocity-derivation (Mỗi vectơ tiếp xúc là một vận tốc) {lean="none: thư viện này có không gian tiếp xúc như không gian các đạo hàm tại một điểm, nhưng không có kết quả này"}
Cho $v \in T_pM$. Tồn tại một đường cong trơn $\gamma \colon (-\delta, \delta) \to M$ với $\gamma(0) = p$ và $\gamma'(0) = v$. Nếu $F \colon M \to N$ trơn thì $(F \circ \gamma)'(0) = dF_p(v)$.
:::

::: proof
Cho $(U, \varphi)$ là một bản đồ tại $p$ và $\hat{\mathbf{v}} = (v(x^1), \dots, v(x^n))$ là các thành phần của $v$. Chọn $\delta > 0$ sao cho $\varphi(p) + t\hat{\mathbf{v}} \in \varphi(U)$ với $\lvert t \rvert < \delta$, và đặt $\gamma(t) = \varphi^{-1}\big( \varphi(p) + t\hat{\mathbf{v}} \big)$. Các thành phần của nó là $\hat{\gamma}^i(t) = x^i(p) + t v^i$, với đạo hàm $v^i$, nên $\gamma'(0) = v$ theo @eq:tgt-components. Khẳng định cuối là quy tắc dây chuyền: $(F \circ \gamma)'(0) = d(F \circ \gamma)_0(d/dt) = dF_p\big( \gamma'(0) \big)$.
:::

Vậy lối thứ nhất của @sec:tgt-velocities cũng cho $T_pM$. Hai đường cong qua $p$ xác định cùng một đạo hàm tại một điểm khi và chỉ khi các thành phần của chúng có cùng đạo hàm tại $0$ trong một bản đồ, và do đó trong mọi bản đồ.

## Tập mức

Bây giờ ta so sánh $T_pM$ với không gian tiếp xúc của N2 khi $M$ là một tập trong $\mathbb{R}^N$. Ánh xạ bao hàm $\iota \colon M \to \mathbb{R}^N$ có vi phân $d\iota_p \colon T_pM \to T_p\mathbb{R}^N = \mathbb{R}^N$.

::: proposition prop:tgt-level-set (Đạo hàm tại một điểm và vận tốc là một) {lean="none: thư viện này có không gian tiếp xúc như không gian các đạo hàm tại một điểm, nhưng không có kết quả này"}
Cho $M \subseteq \mathbb{R}^N$ là một đa tạp trơn $n$ chiều có các bản đồ thỏa mãn các điều kiện của @lem:smf-ambient-charts. Nghĩa là, mỗi bản đồ ngược trơn khi xem là ánh xạ vào $\mathbb{R}^N$, và mỗi bản đồ là thu hẹp của một ánh xạ trơn trên một tập mở của $\mathbb{R}^N$. Khi đó $d\iota_p$ là đơn ánh, và ảnh của nó là không gian tiếp xúc $T_pM$ của tập $M$ theo nghĩa của N2 (@def:tangent-space-level-set). Nếu $M$ là tập mức $\mathbf{G} = \mathbf{c}$ của một ánh xạ trơn $\mathbf{G}$, và $p$ là một điểm chính quy của $\mathbf{G}$, thì ảnh này là $\ker D\mathbf{G}(p)$.
:::

::: proof
Cho $(U, \varphi)$ là một bản đồ tại $p$, là thu hẹp của một ánh xạ trơn $\Phi$ trên một tập mở $O \supseteq U$. Trong bản đồ $\varphi$ và bản đồ đồng nhất của $\mathbb{R}^N$, biểu diễn địa phương của $\iota$ là $\varphi^{-1}$, nên $d\iota_p$ có ma trận $D(\varphi^{-1})(\varphi(p))$. Từ $\Phi \circ \varphi^{-1} = \mathrm{id}$ trên $\varphi(U)$ và quy tắc dây chuyền của N2, ta có $D\Phi(p) \, D(\varphi^{-1})(\varphi(p)) = I_n$. Vậy $D(\varphi^{-1})(\varphi(p))$ là đơn ánh, và $d\iota_p$ cũng vậy.

Cho $v \in T_pM$, và lấy $\gamma$ như trong @prop:tgt-velocity-derivation. Khi đó $d\iota_p(v) = (\iota \circ \gamma)'(0)$ là vận tốc trong $\mathbb{R}^N$ của một đường cong trơn trong $M$, nên nó nằm trong không gian của N2. Ngược lại, cho $\mathbf{w} = \mathbf{c}'(0)$ với một đường cong $\mathbf{c}$ thuộc lớp $C^1$ trong $M$ có $\mathbf{c}(0) = p$. Gần $0$, đường cong nằm trong $U$, và $\varphi \circ \mathbf{c} = \Phi \circ \mathbf{c}$ thuộc lớp $C^1$. Khi đó $\mathbf{c} = \varphi^{-1} \circ (\varphi \circ \mathbf{c})$, và $\mathbf{w} = D(\varphi^{-1})(\varphi(p)) \, (\varphi \circ \mathbf{c})'(0)$ nằm trong ảnh của $d\iota_p$. Khẳng định cuối là @prop:tangent-space-kernel của N2.
:::

Với $S^2$, các điều kiện được thỏa mãn theo chứng minh của @thm:smf-sphere, nên $d\iota_p(T_pS^2) = \mathbf{p}^\perp$. Từ đây ta đồng nhất $T_pS^2$ với mặt phẳng $\mathbf{p}^\perp$ theo cách này, và tương tự cho $S^n$ và cho các tập mức khác của Chương 3.

## Tính vi phân

Công thức @eq:tgt-differential-coordinates cho ta một thuật toán. Gói `examples/G4/tangent` tính một đạo hàm tại một điểm bằng sai phân trung tâm, và tính một vi phân từ ma trận Jacobi của một biểu diễn địa phương.

::: algorithm alg:tgt-derivation (Đạo hàm tại một điểm bằng sai phân trung tâm)
Đầu vào: một hàm trơn $f$ trên một tập mở của $\mathbb{R}^n$, một điểm $\mathbf{x}$, một vectơ $\mathbf{v}$ và một bước $h > 0$.

1. Tính $f(\mathbf{x} + h\mathbf{v})$ và $f(\mathbf{x} - h\mathbf{v})$.
2. Trả về $\big( f(\mathbf{x} + h\mathbf{v}) - f(\mathbf{x} - h\mathbf{v}) \big)/(2h)$.

Đầu ra: $D_{\mathbf{v}} f(\mathbf{x})$, với sai số cỡ $h^2$.
:::

```go file=examples/G4/tangent/tangent.go region=derivation
// Derivation returns the derivation at x along v of a function f on an open set of R^n, by the central difference
// (f(x + hv) - f(x - hv))/(2h). Its error is of order h^2 for a smooth f.
func Derivation(f func(x []float64) float64, x, v []float64, h float64) float64 {
    n := len(x)
    plus := make([]float64, n)
    minus := make([]float64, n)
    for i := 0; i < n; i++ {
        plus[i] = x[i] + h*v[i]
        minus[i] = x[i] - h*v[i]
    }
    return (f(plus) - f(minus)) / (2 * h)
}
```

Sai số có cỡ $h^2$ theo định lý Taylor: các số hạng cỡ $h^2$ trong $f(\mathbf{x} \pm h\mathbf{v})$ triệt tiêu nhau trong hiệu. Các phép kiểm thử kiểm tra điều này. Tại $\mathbf{x} = (0.3, 0.7)$ và $\mathbf{v} = (1, 2)$, với $f = e^x \cos y$, sai số với $h = 10^{-2}$ và $h = 5 \cdot 10^{-3}$ là $1.603 \cdot 10^{-4}$ và $4.007 \cdot 10^{-5}$, với tỉ số $3.9999$. Các phép kiểm thử cũng kiểm tra quy tắc Leibniz @eq:tgt-leibniz cho đạo hàm này tại $1000$ điểm ngẫu nhiên, với độ lệch lớn nhất $2.24 \cdot 10^{-9}$, và quy tắc tọa độ cực của @ex:tgt-polar tại $200$ điểm ngẫu nhiên.

::: algorithm alg:tgt-pushforward (Vi phân trong bản đồ)
Đầu vào: một bản đồ ngược $\varphi^{-1}$ của $M$, một ánh xạ $F \colon M \to N$, một bản đồ $\psi$ của $N$, một điểm $\mathbf{x} = \varphi(p)$, các thành phần $\mathbf{v}$ của một vectơ tiếp xúc tại $p$, và một bước $h$.

1. Lập biểu diễn địa phương $\hat{F} = \psi \circ F \circ \varphi^{-1}$.
2. Với $j = 1, \dots, n$, tính cột $j$ của ma trận Jacobi $J$ của $\hat{F}$ tại $\mathbf{x}$ bằng @alg:tgt-derivation theo $\mathbf{e}_j$.
3. Trả về $J\mathbf{v}$.

Đầu ra: các thành phần của $dF_p(v)$ trong bản đồ $\psi$, theo @eq:tgt-differential-coordinates.
:::

```go file=examples/G4/tangent/tangent.go region=pushforward
// Map is a map between open sets of R^n and R^m, such as the local representative psi o F o phi^{-1} of a smooth
// map F between manifolds in the charts phi and psi.
type Map func(x []float64) []float64

// Local returns the local representative psi o F o phi^{-1} of F, from the inverse of the chart phi of the source,
// the map F on the points of the source, and the chart psi of the target.
func Local[P, Q any](phiInv func(x []float64) P, f func(p P) Q, psi func(q Q) []float64) Map {
    return func(x []float64) []float64 { return psi(f(phiInv(x))) }
}

// Jacobian returns the m x n Jacobian matrix of f at x by central differences with the step h: its column j is the
// derivation of the m coordinates of f along the coordinate vector e_j.
func Jacobian(f Map, x []float64, h float64) [][]float64 {
    n := len(x)
    m := len(f(x))
    jac := make([][]float64, m)
    for i := range jac {
        jac[i] = make([]float64, n)
    }
    e := make([]float64, n)
    for j := 0; j < n; j++ {
        e[j] = 1
        for i := 0; i < m; i++ {
            fi := func(y []float64) float64 { return f(y)[i] }
            jac[i][j] = Derivation(fi, x, e, h)
        }
        e[j] = 0
    }
    return jac
}

// Pushforward returns the differential dF_p(v) in coordinates: the Jacobian matrix of the local representative at
// the point x = phi(p), times the coordinate vector v of a tangent vector at p.
func Pushforward(f Map, x, v []float64, h float64) []float64 {
    jac := Jacobian(f, x, h)
    out := make([]float64, len(jac))
    for i, row := range jac {
        for j, a := range row {
            out[i] += a * v[j]
        }
    }
    return out
}
```

Các phép kiểm thử chạy thuật toán trên các ví dụ của chương này. Với hàm độ cao tại $\mathbf{u} = (1, 0)$, tức là điểm $(1, 0, 0)$, vi phân là $(1, 0)$, đúng như $4\mathbf{u}/(s + 1)^2$ dự đoán. Với ánh xạ $A \mapsto A\mathbf{e}_3$ tại $I$, ma trận Jacobi là ma trận của @ex:tgt-column-differential, và ảnh đẩy tới của $\partial/\partial w^3$ là $\mathbf{0}$.

::: check chk:tgt-differential
1. Cho $F \colon \mathbb{R}^2 \to \mathbb{R}^2$, $F(x, y) = (x^2 - y^2, 2xy)$. Viết $dF_{(1, 1)}(\partial/\partial x)$ trong cơ sở $\partial/\partial x, \partial/\partial y$.
2. Trong tọa độ cực, biểu diễn $\partial/\partial x$ theo $\partial/\partial r$ và $\partial/\partial \theta$.
3. Vận tốc của đường cong $\gamma(t) = \varphi_N^{-1}(t, 0)$ tại $t = 0$ là gì, khi xem như một vectơ của $\mathbb{R}^3$?
:::
