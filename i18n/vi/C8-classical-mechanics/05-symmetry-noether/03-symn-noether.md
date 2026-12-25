---
title: "Định lý Noether"
source: content/C8-classical-mechanics/05-symmetry-noether/03-symn-noether.md
source_hash: "a9e2be71"
translator: agent
reviewed_by: ""
---

Một nhóm một tham số các đối xứng cho một tích phân, và có một công thức cho nó [@noether1918; @arnold1989, §20]. Không cần một bản đồ đặc biệt nào.

## Tích phân của một trường vectơ

Với một điểm $(p, v)$ của $TQ$ và một vectơ $w \in T_pQ$, viết
$$ \Bigl\langle\frac{\partial L}{\partial v}(p, v), w\Bigr\rangle = \frac{d}{ds}\Big|_{s=0} L(p, v + sw) = \sum_i \frac{\partial L}{\partial v^i}(q, v)\,w^i . $$ {#eq:symn-fiber}
Số hạng ở giữa không dùng bản đồ nào, nên vế phải là cùng một số trong mọi bản đồ tự nhiên. Đối vectơ $\partial L/\partial v$ có các động lượng suy rộng $p_i$ làm các thành phần.

::: definition def:symn-noether-integral (Tích phân Noether)
Cho $X$ là một trường vectơ trơn trên $Q$. Nó cho hàm
$$ I_X(p, v) = \Bigl\langle\frac{\partial L}{\partial v}(p, v), X(p)\Bigr\rangle $$ {#eq:symn-noether-integral}
trên $TQ$. Nếu dòng $h_s$ của $X$ giữ nguyên $L$, thì $I_X$ là tích phân Noether của $h_s$.
:::

::: lean def:symn-noether-integral
:::

::: theorem thm:symn-noether (Định lý Noether)
Cho $(Q, L)$ là một hệ Lagrangian và $h_s$ là một nhóm một tham số các đối xứng với phần tử sinh $X$. Khi đó
$$ I_X = \Bigl\langle\frac{\partial L}{\partial v}, \frac{d}{ds}\Big|_{s=0} h_s\Bigr\rangle $$
không đổi dọc theo mỗi chuyển động. Điều này cũng đúng nếu $h_s$ chỉ là dòng địa phương của một trường $X$ giữ nguyên $L$. Nếu $L$ không phụ thuộc vào $t$ và ma trận $W$ khả nghịch trên $TQ$, thì $I_X$ là một tích phân đầu của trường $Z$ của các chuyển động trên $TQ$.
:::

::: lean thm:symn-noether
:::

Đây là **định lý Noether** cho cơ học. Ta đưa ra hai chứng minh. Chứng minh thứ nhất là một phép tính ngắn. Chứng minh thứ hai cho thấy hằng số này từ đâu mà có.

::: proof
Kế hoạch: tính đạo hàm của $I_X$ dọc theo một đường cong bất kỳ, rồi dùng các phương trình.

Cho $q(t)$ là một đường cong trơn trong một bản đồ, và đặt $\mathcal{E}_i = \frac{d}{dt}\frac{\partial L}{\partial v^i} - \frac{\partial L}{\partial q^i}$ dọc theo nó. Quy tắc tích cho
$$ \frac{d}{dt}I_X(q, q') = \sum_i \mathcal{E}_iX^i + \Bigl( \sum_i X^i\frac{\partial L}{\partial q^i} + \sum_{i,j} \frac{\partial X^i}{\partial q^j}(q^j)'\frac{\partial L}{\partial v^i} \Bigr) . $$ {#eq:symn-identity}
Điều này đúng cho mọi đường cong. Nếu $X$ giữ nguyên $L$, thì ngoặc bằng $0$ theo @eq:symn-infinitesimal. Nếu đường cong là một chuyển động, thì mọi $\mathcal{E}_i$ bằng $0$. Vậy $I_X$ có đạo hàm bằng $0$ trong mỗi bản đồ, và nó không đổi dọc theo cả chuyển động. Khẳng định cuối cùng suy ra từ @prop:lagm-second-order-field, vì mỗi điểm của $TQ$ là điểm xuất phát của một chuyển động.
:::

Chứng minh chỉ dùng điều kiện tại các điểm của đường cong đã nâng. Nó không cần $h_s$ tồn tại với mọi $s$. Đồng nhất thức @eq:symn-identity cũng nói một điều về các đường cong không là chuyển động, và Noether đã phát biểu định lý của mình ở dạng này.

## Chứng minh bằng nguyên lý Hamilton

Tác dụng của một đường cong $\gamma \colon [a, b] \to Q$ là tích phân của $L$ dọc theo nâng của nó. Chương 3 chứng minh nguyên lý Hamilton: một chuyển động là một đường cong có tác dụng dừng khi hai đầu được giữ cố định. Các ánh xạ $h_s$ giữ nguyên tác dụng, nhưng chúng dời hai đầu. Vì vậy ta không thể đưa thẳng $h_s \circ \gamma$ vào nguyên lý. Chứng minh thứ hai bật rồi tắt đối xứng bên trong khoảng.

::: proof
Cho $\gamma$ là một chuyển động trên một khoảng, $t_0$ là một thời điểm bên trong khoảng đó, và $[a, b]$ là một khoảng nhỏ quanh $t_0$ có ảnh nằm trong một bản đồ. Cho $\eta$ là một hàm trơn trên $[a, b]$ bằng $0$ gần $a$ và gần $b$. Với $s$ nhỏ, định nghĩa các đường cong
$$ \gamma_s(t) = h_{s\eta(t)}(\gamma(t)) . $$ {#eq:symn-cutoff}
Chúng trùng với $\gamma$ gần hai đầu, nên đây là một biến phân được phép. Đặt $\delta q = \partial\gamma_s/\partial s$ tại $s = 0$. Khi đó $\delta q = \eta X$, và
$$ \frac{d}{ds}\Big|_{s=0}\int_a^b L(\gamma_s, \gamma_s', t)\,dt = \int_a^b \sum_i\Bigl( \frac{\partial L}{\partial q^i}\delta q^i + \frac{\partial L}{\partial v^i}(\delta q^i)' \Bigr)dt = -\int_a^b \sum_i \mathcal{E}_i\,\delta q^i\,dt = 0 . $$ {#eq:symn-stationary}
Phép lấy tích phân từng phần không có số hạng biên, vì $\delta q$ bằng $0$ gần $a$ và $b$. Đây là phần của nguyên lý Hamilton mà ta cần.

Bây giờ ta tính cùng đạo hàm đó bằng đối xứng. Theo quy tắc dây chuyền theo $t$, với $\sigma = s\eta(t)$,
$$ \gamma_s'(t) = d(h_\sigma)(\gamma'(t)) + s\eta'(t)\,X(\gamma_s(t)) . $$
Nếu không có số hạng cuối, $L$ sẽ là $L(Th_\sigma(\gamma, \gamma')) = L(\gamma, \gamma')$, không phụ thuộc vào $s$. Số hạng cuối làm $L$ thay đổi, đến bậc nhất theo $s$, một lượng $s\eta'(t)\,I_X(\gamma, \gamma')$, theo @eq:symn-fiber. Vậy @eq:symn-stationary nói rằng
$$ \int_a^b \eta'(t)\,I_X(\gamma(t), \gamma'(t))\,dt = 0 , \qquad \text{do đó} \qquad \int_a^b \eta\,\frac{d}{dt}I_X(\gamma, \gamma')\,dt = 0 $$ {#eq:symn-eta}
với mọi $\eta$ như vậy. Nếu đạo hàm của $I_X$ khác $0$ tại $t_0$, thì nó có một dấu cố định gần $t_0$. Khi đó một hàm $\eta \ge 0$ với $\eta(t_0) > 0$, bằng $0$ ngoài phần này, sẽ cho một tích phân khác không. Vậy đạo hàm bằng $0$ tại $t_0$, và $t_0$ là một thời điểm bất kỳ bên trong khoảng.
:::

Chứng minh thứ hai giải thích tích phân này. Đối xứng dời cả đường cong mà không tốn gì. Cái giá của một sự thay đổi của $s$ theo thời gian là $\eta' I_X$, và trên một chuyển động cái giá này phải triệt tiêu với mọi $\eta$. Vậy $I_X$ không thể thay đổi.

## Một trường đinh ốc

Một sợi dây được quấn quanh trục $z$ thành một đường đinh ốc lên cao $2\pi\beta$ trong mỗi vòng. Trường lực của nó không thay đổi dưới các ánh xạ đinh ốc
$$ h_s(\mathbf{x}) = R_s\mathbf{x} + \beta s\,\mathbf{e}_3 , \qquad X(\mathbf{x}) = \mathbf{e}_3 \times \mathbf{x} + \beta\mathbf{e}_3 , $$ {#eq:symn-screw}
trong đó $R_s$ là phép quay quanh trục $z$ một góc $s$. Nó thay đổi dưới các phép quay, và dưới các phép tịnh tiến.

::: example ex:symn-screw (Tích phân của một trường đinh ốc)
Cho $L = \frac12m\lvert\mathbf{v}\rvert^2 - U(\mathbf{x})$ với $U \circ h_s = U$. Các ánh xạ $h_s$ là các phép đẳng cự, nên chúng là các đối xứng theo @prop:symn-natural. Tích phân Noether là
$$ I = m\mathbf{x}' \cdot (\mathbf{e}_3 \times \mathbf{x}) + \beta mz' = M_z + \beta p_z , $$ {#eq:symn-screw-integral}
vì $\mathbf{x}' \cdot (\mathbf{e}_3 \times \mathbf{x}) = \mathbf{e}_3 \cdot (\mathbf{x} \times \mathbf{x}')$. Nói chung cả $M_z$ và $p_z$ đều thay đổi. Điểm mất bao nhiêu ở $M_z$ thì được bấy nhiêu ở $\beta p_z$.
:::

@fig:symn-noether cho thấy một điểm được giữ trên một mặt trụ bán kính $1$ trong một trường như vậy. Các tọa độ là góc $\varphi$ và độ cao $z$. Với $m = 1$, $\beta = \frac12$ và $U = \cos(\varphi - 2z)$ ta có $L = \frac12(\varphi'^2 + z'^2) - U$. Các quỹ đạo của nhóm là các đường thẳng có hệ số góc $\frac12$, là các đường đinh ốc trên mặt trụ, và $I = \varphi' + \frac12z'$.

::: figure fig:symn-noether {fig=c8-symn-noether width=0.95}
(a) Mặt trụ, được cắt ra và trải phẳng. Các đường xám là các quỹ đạo của các ánh xạ đinh ốc, và $U$ không đổi trên mỗi đường. Đường cong là chuyển động xuất phát từ $\varphi = 0$, $z = 0.2$ với $\varphi' = 1$, $z' = 0.8$. (b) Dọc theo chuyển động này $\varphi'$ và $\frac12z'$ thay đổi, và tổng của chúng giữ giá trị $1.4$.
:::

## Các điểm và các nhóm ánh xạ

::: example ex:symn-shift-rotation (Phép tịnh tiến và phép quay của $N$ điểm)
Cho $L = \frac12\sum_i m_i\lvert\mathbf{v}_i\rvert^2 - U(\mathbf{x}_1, \dots, \mathbf{x}_N)$. Nếu $U$ không thay đổi khi mọi điểm dời theo $s\mathbf{b}$, thì phần tử sinh là $X = (\mathbf{b}, \dots, \mathbf{b})$ và
$$ I_X = \sum_i m_i\mathbf{v}_i \cdot \mathbf{b} = \mathbf{P} \cdot \mathbf{b} . $$
Nếu $U$ không thay đổi khi mọi điểm quay quanh vectơ đơn vị $\mathbf{n}$, thì $X = (\mathbf{n} \times \mathbf{x}_i)_i$ và
$$ I_X = \sum_i m_i\mathbf{v}_i \cdot (\mathbf{n} \times \mathbf{x}_i) = \mathbf{n} \cdot \sum_i \mathbf{x}_i \times m_i\mathbf{v}_i = \mathbf{M} \cdot \mathbf{n} . $$
Ở đây $\mathbf{P}$ là [[linear-momentum|động lượng]] (@def:nwtn-linear-momentum) và $\mathbf{M}$ là [[angular-momentum|mômen động lượng]] toàn phần.
:::

Dòng thứ nhất lại là phần 2 của @prop:nwtn-momentum. Đối xứng cũng có thể chỉ đúng theo một hướng. Trong trọng trường, $U = \sum_i m_igz_i$, các tích phân là $P_x$, $P_y$ và $M_z$.

Với chuyển động tự do trên một đa tạp Riemann, $L = \frac12\lvert v\rvert_g^2$, mỗi trường Killing $X$ cho tích phân $\langle X, v\rangle_g$. Trên một mặt tròn xoay với khoảng cách $r$ đến trục, tích phân này là $r^2\varphi'$. Nó là tích của $r$ và vận tốc cắt ngang các kinh tuyến.

::: pitfall pit:symn-family (Một đối xứng không cho tích phân nào)
Thế năng $U = x^4 + y^4$ đối xứng dưới phép quay một phần tư vòng. Mômen động lượng không phải là hằng số, vì lực không xuyên tâm. Định lý cần các ánh xạ $h_s$ với mọi $s$ nhỏ, và một nhóm đối xứng hữu hạn không có phần tử sinh.
:::

::: check chk:symn-noether
1. Cho $L = \frac12(x'^2 + y'^2) - U(x - y)$. Hãy tìm một nhóm một tham số các đối xứng và tích phân của nó.
2. Một điểm chuyển động trong trọng trường trên một mặt nón nhẵn có trục thẳng đứng. Đối xứng cho tích phân nào?
3. Trong chứng minh thứ hai, lấy $\eta = 1$ trên cả $[a, b]$ và một đường cong có hai đầu di chuyển. Khi đó phép tính nói gì?
:::
