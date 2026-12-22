---
title: "Dọc theo một đường cong"
source: content/G8-riemannian-geometry/02-levi-civita-connection/03-lcc-curves.md
source_hash: "0146d461"
translator: agent
reviewed_by: ""
---

Một liên thông cũng lấy được đạo hàm của một vectơ chỉ xác định tại các điểm của một đường cong. Phương trình “đạo hàm bằng $0$” là tuyến tính, và các nghiệm của nó mang các vectơ từ thớ này sang thớ khác, như trong @fig:lcc-transport.

## Đạo hàm dọc theo một đường cong

Cho $c \colon I \to M$ là một đường cong trơn. Một lát cắt của $E$ dọc theo $c$ là một ánh xạ trơn $s \colon I \to E$ với $s(t) \in E_{c(t)}$.

::: theorem thm:lcc-along-curve (Đạo hàm hiệp biến dọc theo một đường cong)
Cho $\nabla$ là một liên thông trên $E \to M$, và cho $c \colon I \to M$ là một đường cong trơn. Có đúng một ánh xạ $D_t$ từ các lát cắt dọc theo $c$ vào các lát cắt dọc theo $c$ mà cộng tính và có các tính chất sau:

1. $D_t(fs) = f' s + f D_t s$ với mỗi hàm trơn $f$ trên $I$, nhận giá trị thực hoặc, với một phân thớ phức, nhận giá trị phức;
2. nếu $s(t) = \tilde{s}(c(t))$ với một lát cắt $\tilde{s}$ của $E$ trên một tập mở của $M$, thì $D_t s = \nabla_{c'(t)} \tilde{s}$.
:::

Ánh xạ $D_t$ là **đạo hàm hiệp biến dọc theo một đường cong**.

::: proof
Tính duy nhất. Theo quy tắc 1 và một hàm bướu trên $I$, như trong @lem:lcc-local, giá trị $(D_t s)(t_0)$ chỉ phụ thuộc vào $s$ gần $t_0$. Lấy một khung $s_1, \dots, s_r$ của $E$ gần $c(t_0)$ với các dạng liên thông $\omega^i_j$, và viết $s(t) = y^j(t) \, s_j(c(t))$ với $t$ gần $t_0$. Đường cong có thể rời khỏi miền xác định của khung. Vì thế, nhân mỗi $s_j$ với một hàm bướu trên $M$ bằng $1$ gần $c(t_0)$, và dùng quy tắc 2 cho tích. Gần $t_0$, các quy tắc buộc
$$ D_t s = \big( \dot{y}^i + \omega^i_j(c'(t)) \, y^j \big) \, s_i(c(t)) . $$ {#eq:lcc-along-curve}

Sự tồn tại. Trên một khoảng mà $c$ biến vào miền xác định của một khung, định nghĩa $D_t s$ bằng @eq:lcc-along-curve. Ánh xạ này cộng tính, và quy tắc 1 là quy tắc tích. Quy tắc 2 là @eq:lcc-local-formula và quy tắc dây chuyền. Trên giao của hai khoảng như vậy, các định nghĩa trùng nhau, do tính duy nhất.
:::

Trong một bản đồ của $M$, đạo hàm của một trường vectơ $V = V^k \partial_k$ dọc theo $c$ là
$$ D_t V = \big( \dot{V}^k + \Gamma^k_{ij} \, \dot{c}^i V^j \big) \partial_k . $$ {#eq:lcc-along-chart}
Đường cong có thể đứng yên. Dọc theo một đường cong hằng, $s$ là một đường cong trong một không gian vectơ duy nhất, và $D_t s$ là đạo hàm thông thường của nó. Với liên thông cho bởi phép chiếu của @ex:lcc-projection, $D_t V$ là hình chiếu của $V'(t)$ lên $T_{c(t)}M$.

## Vận chuyển song song

::: definition def:lcc-parallel (Lát cắt song song)
Một **lát cắt song song** dọc theo $c$ là một lát cắt $s$ dọc theo $c$ với $D_t s = 0$. Dọc theo một đường cong trơn từng khúc, đó là một lát cắt liên tục và song song trên mỗi khúc trơn. Một lát cắt $s$ của $E$ trên một tập mở là song song khi $\nabla_X s = 0$ với mỗi trường vectơ $X$.
:::

::: figure fig:lcc-transport {fig=g8-lcc-transport width=1.0}
Phép vận chuyển trên ellipsoid với các bán trục $2$, $1.5$ và $1$. (a) Một đường cong đóng và một vectơ được mang đi một vòng theo hướng của mũi tên. (b) Mặt phẳng tiếp xúc tại điểm mà đường cong bắt đầu và kết thúc. Vectơ trở về sau khi đã quay $37.6^\circ$.
:::

::: theorem thm:lcc-parallel-transport (Vận chuyển song song)
Cho $\nabla$ là một liên thông trên $E$, cho $c \colon [a, b] \to M$ là một đường cong trơn từng khúc, và cho $v \in E_{c(a)}$. Có đúng một lát cắt song song $s$ dọc theo $c$ với $s(a) = v$. Ánh xạ $P_c \colon E_{c(a)} \to E_{c(b)}$ với $P_c(v) = s(b)$ là một đẳng cấu tuyến tính.
:::

::: proof
Vì $[a, b]$ compact, nó là hợp của hữu hạn khoảng $[t_{m-1}, t_m]$ sao cho trên mỗi khoảng, $c$ trơn và nằm trong miền xác định của một khung. Ở đó, $D_t s = 0$ nói rằng
$$ \dot{y}(t) = -\omega(c'(t)) \, y(t) . $$ {#eq:lcc-parallel-equation}
Ma trận này liên tục trên một khoảng compact, nên vế phải là Lipschitz theo $y$. Theo @thm:cmap-picard-lindelof, với mỗi giá trị ban đầu có đúng một nghiệm trên toàn bộ $[t_{m-1}, t_m]$. Giá trị ở cuối mỗi khoảng là giá trị ban đầu cho khoảng tiếp theo.

Một tổ hợp tuyến tính của các nghiệm là một nghiệm, nên $P_c$ tuyến tính. Phép vận chuyển dọc theo đường cong ngược là nghịch đảo của $P_c$, vì $s(a + b - t)$ song song dọc theo đường cong đó.
:::

Ánh xạ $P_c$ là phép vận chuyển song song dọc theo $c$, như với các mặt trong G3 (@def:geo-parallel-transport). Một phép đổi tham số nhân cả hai vế của @eq:lcc-parallel-equation với cùng một thừa số, nên $P_c$ chỉ phụ thuộc vào đường đi và chiều của nó. Nếu đi tiếp theo $c_1$ sau $c$, thì phép vận chuyển dọc theo cả hai đường là $P_{c_1} P_c$. Nghiệm phụ thuộc trơn vào các tham số có trong các hệ số. Để thấy điều này, thêm $t$ và các tham số làm ẩn, với các đạo hàm $1$ và $0$. Khi đó @eq:lcc-parallel-equation trở thành một trường vectơ, và dòng của nó trơn trên một miền mở (@thm:vff-fundamental-flows). Phương trình là tuyến tính, nên mỗi nghiệm đi tới được cuối khoảng, và miền đó chứa tất cả các thời điểm này.

::: proposition prop:lcc-from-transport (Liên thông suy ra từ phép vận chuyển)
Cho $c$ là một đường cong trơn với $c(0) = p$ và $c'(0) = v$, và gọi $P_t$ là phép vận chuyển dọc theo $c$ từ $E_p$ đến $E_{c(t)}$. Với mỗi lát cắt $s$ của $E$ gần $p$,
$$ \nabla_v s = \frac{d}{dt} \Big|_{t = 0} P_t^{-1} \big( s(c(t)) \big) . $$ {#eq:lcc-from-transport}
:::

::: proof
Mang một cơ sở của $E_p$ dọc theo $c$. Ta được các lát cắt song song $u_1(t), \dots, u_r(t)$ tạo thành một cơ sở của $E_{c(t)}$. Viết $s(c(t)) = y^i(t) \, u_i(t)$. Khi đó $D_t(s \circ c) = \dot{y}^i u_i$, vì $D_t u_i = 0$. Mặt khác, $P_t^{-1}(s(c(t))) = y^i(t) \, u_i(0)$, và đạo hàm của nó tại $0$ là $\dot{y}^i(0) \, u_i(0) = \nabla_v s$.
:::

## Quanh một vĩ tuyến

::: example ex:lcc-latitude (Các vĩ tuyến)
Lấy liên thông cho bởi phép chiếu trên mặt cầu đơn vị, và vĩ tuyến $\varphi = \text{const}$ với $\theta = t$. Theo @eq:lcc-sphere-forms, các thành phần của một trường song song trong khung $e_1, e_2$ thỏa mãn $\dot{y}^1 = \cos\varphi \, y^2$ và $\dot{y}^2 = -\cos\varphi \, y^1$. Vậy vectơ quay so với khung với tốc độ không đổi $\cos\varphi$, theo chiều từ $e_2$ sang $e_1$. Sau một vòng, nó đã quay một góc $-2\pi\cos\varphi$, và phép quay này trùng với phép quay góc
$$ 2\pi (1 - \cos\varphi) . $$ {#eq:lcc-latitude-angle}
Với $\varphi = 60^\circ$, góc này là $\pi$: mọi vectơ trở về thành vectơ đối của nó. Với $\varphi = 30^\circ$, góc là $0.8418$, tức là $48.2^\circ$. Trên xích đạo góc là $2\pi$, tức là không quay. Góc này là diện tích của chỏm cầu bên trong vĩ tuyến, đúng như @thm:lgb-holonomy nói cho $K = 1$. @fig:lcc-latitude cho thấy ba vĩ tuyến.
:::

::: figure fig:lcc-latitude {fig=g8-lcc-latitude width=1.0}
Phép vận chuyển quanh ba vĩ tuyến, cách cực $30^\circ$, $60^\circ$ và $90^\circ$. Vectơ bắt đầu ở phía trước, hướng về phía bắc, và đi về phía đông quanh vĩ tuyến. Mũi tên đậm là vectơ khi đã trở về, sau khi quay $48.2^\circ$, $180^\circ$ và $0$.
:::

Bạn có thể thấy góc này mà không cần phương trình nào. Mặt nón tiếp xúc với mặt cầu dọc theo vĩ tuyến có cùng các mặt phẳng tiếp xúc ở đó, nên nó cho cùng một phép vận chuyển. Một mặt nón bỏ đi đỉnh thì trải ra được trên mặt phẳng, và trong mặt phẳng một vectơ song song là hằng. Độ dài đường sinh của mặt nón là $\tan\varphi$ và độ dài của vĩ tuyến là $2\pi\sin\varphi$. Vậy mặt nón trải ra thành một hình quạt có góc $2\pi \sin\varphi / \tan\varphi = 2\pi\cos\varphi$ (@fig:lcc-cone).

::: figure fig:lcc-cone {fig=g8-lcc-cone width=1.0}
Cùng phép vận chuyển đó trên một tờ giấy phẳng. (a) Mặt nón tiếp xúc với mặt cầu dọc theo vĩ tuyến cách cực $60^\circ$. (b) Mặt nón được cắt dọc theo đường đậm và trải ra: một hình quạt có góc $2\pi\cos 60^\circ = \pi$. Các mũi tên song song với nhau trong mặt phẳng. Ở cạnh đầu, mũi tên hướng về phía đỉnh, còn ở cạnh cuối nó hướng ra xa đỉnh.
:::

::: check chk:lcc-curves
1. Cho $c$ là đường cong hằng, $c(t) = p$, và cho $s(t) = (\cos t) u + (\sin t) v$ với $u, v \in E_p$. Tính $D_t s$. Những lát cắt nào dọc theo $c$ là song song?
2. Ở những góc $\varphi$ nào tính từ cực thì mỗi vectơ trở về chính nó sau một vòng quanh vĩ tuyến? Còn sau hai vòng?
3. Cho $E = M \times \mathbb{R}$ với $\nabla_X s = Xs + \alpha(X) s$, trong đó $\alpha$ là một $1$-dạng. Tính $P_c$ cho một đường cong $c$.
:::
