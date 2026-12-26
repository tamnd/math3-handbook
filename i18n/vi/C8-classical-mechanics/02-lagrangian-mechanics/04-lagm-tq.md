---
title: "Các hệ Lagrangian trên TQ"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/04-lagm-tq.md
source_hash: "3d0ab6fe"
translator: agent
reviewed_by: ""
---

Trong @sec:lagm-equations đa tạp $Q$ nằm trong $\mathbb{R}^d$, và $L$ đến từ các khối lượng và các lực. Các phương trình không dùng cái nào trong hai cái đó. Chúng cần một đa tạp $Q$ và một hàm của các vị trí và các vận tốc, tức là một hàm trên [[tangent-bundle|phân thớ tiếp xúc]] $TQ = \{(p, v) : p \in Q, \, v \in T_pQ\}$ của @def:tgt-tangent-bundle [@arnold1989, §19].

## Định nghĩa

::: definition def:lagm-lagrangian (Lagrangian)
Cho $Q$ là một đa tạp trơn. Một **Lagrangian** trên $Q$ là một hàm trơn $L \colon TQ \to \mathbb{R}$. Một Lagrangian phụ thuộc vào thời gian là một hàm trơn $L \colon TQ \times J \to \mathbb{R}$ với một khoảng mở $J$.
:::

::: lean def:lagm-lagrangian
:::

Một bản đồ $q = (q^i)$ của $Q$ cho bản đồ tự nhiên $(q, v) = (q^1, \dots, q^n, v^1, \dots, v^n)$ của $TQ$ (@eq:tgt-natural-chart). Trong đó $L$ là một hàm $L(q, v, t)$ của $2n + 1$ số. Một đường cong trơn $\gamma$ trong $Q$ có đường nâng $t \mapsto (\gamma(t), \gamma'(t))$ trong $TQ$, với các tọa độ $(q(t), q'(t))$.

::: definition def:lagm-lagrangian-system (Hệ Lagrangian)
Một **hệ Lagrangian** là một cặp $(Q, L)$ gồm một đa tạp $Q$ và một Lagrangian $L$ trên $Q$. Một chuyển động của hệ là một đường cong trơn trong $Q$ thỏa mãn các phương trình Lagrange @eq:lagm-lagrange trong mỗi bản đồ mà nó gặp.
:::

::: lean def:lagm-lagrangian-system
:::

::: pitfall pit:lagm-partial (Hai loại đạo hàm)
Trong $\partial L/\partial q^i$ và $\partial L/\partial v^i$ các chữ $q$ và $v$ là các tọa độ độc lập của $TQ$. Lấy các đạo hàm riêng trước. Rồi đặt $v = q'(t)$, và sau đó lấy $d/dt$ dọc theo đường cong. Với $L = q^2 v$ hai vế là $\frac{d}{dt}(q^2) = 2qq'$ và $2qq'$, nên mọi đường cong đều là một chuyển động.
:::

::: definition def:lagm-natural-system (Hệ cơ học tự nhiên)
Cho $g$ là một [[riemannian-metric|mêtric Riemann]] trên $Q$ (@def:tlie-riemannian-metric) và $U \colon Q \to \mathbb{R}$ trơn. Hệ Lagrangian với
$$ L(p, v) = T - U = \tfrac12 \langle v, v \rangle_g - U(p) , \qquad L(q, v) = \tfrac12\sum_{i,j} g_{ij}(q)v^i v^j - U(q) , $$ {#eq:lagm-natural}
là một **hệ cơ học tự nhiên** với động năng $T = \frac12\lvert v\rvert_g^2$ và thế năng $U$.
:::

::: lean def:lagm-natural-system
:::

Một hệ điểm với một ràng buộc holonom không chuyển động, và các lực có một thế năng $U(\mathbf{x})$, thuộc loại này. Với $\mathbf{v}, \mathbf{w} \in T_{\mathbf{x}}Q$ lấy $\langle\mathbf{v}, \mathbf{w}\rangle_g = \mathbf{v} \cdot m\mathbf{w}$. Tích này xác định dương vì mọi khối lượng đều dương, và $g_{ij} = \partial\mathbf{X}/\partial q^i \cdot m \, \partial\mathbf{X}/\partial q^j$. Vậy động năng là một mêtric trên không gian cấu hình, và các khối lượng là một phần của hình học. Với con lắc cầu, @eq:lagm-spherical-l cho $m\ell^2$ nhân với mêtric của mặt cầu đơn vị. Các phương trình Lagrange của một hệ tự nhiên là
$$ \sum_j g_{ij}\,(q^j)'' + \sum_{j,k}\Bigl( \frac{\partial g_{ij}}{\partial q^k} - \frac12\frac{\partial g_{jk}}{\partial q^i} \Bigr)(q^j)'(q^k)' = -\frac{\partial U}{\partial q^i} . $$ {#eq:lagm-natural-equations}

## Bản đồ không quan trọng

Định nghĩa của một chuyển động đòi hỏi các phương trình trong mỗi bản đồ. Định lý tiếp theo cho thấy một bản đồ gần mỗi điểm là đủ.

::: theorem thm:lagm-coordinate-free (Các phương trình Lagrange trong hai bản đồ)
Cho $q$ và $\tilde{q} = \tau(q)$ là các tọa độ của hai bản đồ của $Q$ với ánh xạ chuyển $\tau$, và cho $L(q, v, t)$ và $\tilde{L}(\tilde{q}, \tilde{v}, t)$ là cùng một Lagrangian trong hai bản đồ tự nhiên. Với một đường cong trơn trong miền chung cho
$$ \mathcal{E}_i = \frac{d}{dt}\frac{\partial L}{\partial v^i} - \frac{\partial L}{\partial q^i} , \qquad \tilde{\mathcal{E}}_j = \frac{d}{dt}\frac{\partial\tilde{L}}{\partial\tilde{v}^j} - \frac{\partial\tilde{L}}{\partial\tilde{q}^j} $$
dọc theo đường cong. Khi đó
$$ \mathcal{E}_i = \sum_{j=1}^n \frac{\partial\tilde{q}^j}{\partial q^i} \, \tilde{\mathcal{E}}_j , \qquad i = 1, \dots, n . $$ {#eq:lagm-covector}
Vậy đường cong thỏa mãn các phương trình Lagrange trong một bản đồ khi và chỉ khi nó thỏa mãn chúng trong bản đồ kia.
:::

::: lean thm:lagm-coordinate-free
:::

Theo quy tắc dây chuyền (@thm:tgt-chain-rule), $L(q, v, t) = \tilde{L}(\tau(q), D\tau(q)v, t)$. Chứng minh lấy đạo hàm công thức này, và bạn làm điều đó trong @exr:lagm-coordinate-free. Câu cuối suy ra từ @eq:lagm-covector, vì ma trận $D\tau$ khả nghịch. Quy tắc @eq:lagm-covector là quy tắc @eq:tgt-covector-change của một đối vectơ. Vậy dọc theo mỗi đường cong các số $\mathcal{E}_i$ là các thành phần của một đối vectơ trên $Q$, bằng trừ tổng của các lực đã biết và lực quán tính.

Các phương trình Newton không có tính chất này. Trong tọa độ cực $r'' = 0$ không phải là phương trình của một điểm tự do. Lagrangian tự do $\frac12 m(r'^2 + r^2\theta'^2)$ cho $r'' = r\theta'^2$, với đúng số hạng thêm.

## Các phương trình như một trường vectơ

Thực hiện phép lấy đạo hàm $d/dt$ trong các phương trình Lagrange của một $L$ không phụ thuộc vào $t$:
$$ \sum_{j=1}^n \frac{\partial^2 L}{\partial v^i \partial v^j}(q^j)'' = \frac{\partial L}{\partial q^i} - \sum_{j=1}^n \frac{\partial^2 L}{\partial v^i \partial q^j}(q^j)' . $$ {#eq:lagm-expanded}
Ta giải được các gia tốc khi ma trận $W(q, v) = (\partial^2 L/\partial v^i \partial v^j)$ khả nghịch.

::: proposition prop:lagm-second-order-field (Một trường vectơ trên $TQ$) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Cho $L$ là một Lagrangian trên $Q$ không phụ thuộc vào $t$, và cho $W$ khả nghịch tại mọi điểm của $TQ$, trong một bản đồ tự nhiên tại điểm đó. Có đúng một trường vectơ trơn $Z$ trên $TQ$ mà các đường cong tích phân của nó là các đường nâng của các chuyển động của $(Q, L)$. Trong một bản đồ tự nhiên
$$ Z = \sum_{i=1}^n v^i\frac{\partial}{\partial q^i} + \sum_{i=1}^n a^i(q, v)\frac{\partial}{\partial v^i} , $$ {#eq:lagm-second-order}
trong đó $a = (a^i)$ là nghiệm của $\sum_j W_{ij}a^j = \partial L/\partial q^i - \sum_j (\partial^2 L/\partial v^i\partial q^j)v^j$. Với mỗi $(p, v) \in TQ$ có đúng một chuyển động tối đại với $\gamma(0) = p$ và $\gamma'(0) = v$.
:::

::: proof
Trong hai bản đồ tự nhiên $L(q, v) = \tilde{L}(\tau(q), D\tau(q)v)$, nên $W = D\tau^{\mathsf T}\,\tilde{W}\,D\tau$, và giả thiết không phụ thuộc vào bản đồ. Theo quy tắc Cramer $a(q, v)$ trơn. Vậy @eq:lagm-second-order định nghĩa một trường trơn trên miền của mỗi bản đồ tự nhiên. Các đường cong tích phân của nó thỏa mãn $(q^i)' = v^i$ và $(v^i)' = a^i(q, v)$. Các phương trình thứ nhất nói rằng đường cong là đường nâng của $q(t)$, và các phương trình thứ hai là @eq:lagm-expanded. Vậy các đường cong tích phân trong bản đồ là các đường nâng của các chuyển động trong bản đồ.

Cho hai bản đồ tự nhiên chứa $(p, v)$. Cho $\gamma$ là chuyển động qua $(p, v)$ trong bản đồ thứ nhất. Theo @thm:lagm-coordinate-free nó là một chuyển động trong bản đồ thứ hai. Vậy đường nâng của nó là một đường cong tích phân của cả hai trường, và cả hai có giá trị $\frac{d}{dt}(\gamma, \gamma')$ tại $(p, v)$. Các trường trùng nhau trên miền chung, và chúng tạo thành một trường $Z$ trên $TQ$. Nó là duy nhất, vì đường cong tích phân của nó qua mỗi điểm đã được cho. Khẳng định cuối là @thm:vff-integral-curves cho $Z$.
:::

Một trường có dạng @eq:lagm-second-order là một trường vectơ cấp hai: hình chiếu của nó xuống $Q$ tại $(p, v)$ là $v$. Với một hệ tự nhiên $W = (g_{ij})$ xác định dương, nên mệnh đề đúng. Khi đó vị trí và vận tốc ban đầu xác định chuyển động. Với con lắc kép
$$ W = \begin{pmatrix} 2 & \cos\Delta \\ \cos\Delta & 1 \end{pmatrix} , \qquad \det W = 2 - \cos^2\Delta \ge 1 . $$ {#eq:lagm-double-matrix}
Với $L = q^2 v$ của @pit:lagm-partial, $W = 0$, và các giá trị ban đầu không xác định gì cả. Khi $L$ phụ thuộc vào $t$, cùng bước đó cho một hệ có $t$ ở vế phải, và @thm:exu-picard-lindelof cho chuyển động duy nhất.

::: check chk:lagm-tq
1. Tìm mêtric $g$ của động năng của con lắc kép trong các tọa độ $\theta_1, \theta_2$, với $m\ell^2 = 1$.
2. Với $Q = \mathbb{R}$ và $L = \frac14 v^4$, $W$ khả nghịch ở đâu? Tìm các chuyển động.
3. Một điểm chuyển động tự do trên đường thẳng. Viết Lagrangian của nó trong tọa độ $s$ với $x = e^s$, và so phương trình cho $s$ với $x'' = 0$.
:::
