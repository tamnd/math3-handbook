---
title: Định lý cấm gì và cho phép gì
source: content/G3-curves-and-surfaces/07-theorema-egregium/04-egr-consequences.md
source_hash: "ec6051a6"
translator: agent
reviewed_by: ""
---

Một phép đẳng cự địa phương giữ nguyên $K$. Vậy hai mặt có độ cong khác nhau tại các điểm tương ứng không thể uốn thành nhau, và một tờ giấy phẳng chỉ có thể nhận những hình dạng có $K = 0$. Mục này rút ra các hệ quả đó cho bản đồ địa lý, cho giấy và cho bánh pizza. Nó cũng cho thấy rằng chiều ngược lại sai: độ cong bằng nhau không làm cho hai mặt đẳng cự.

## Không bản đồ nào giữ nguyên độ dài

::: proposition prop:egr-no-map (Không bản đồ nào của Trái Đất giữ nguyên độ dài)
Không có tập mở nào của một mặt cầu đẳng cự địa phương với một tập mở của mặt phẳng. Vậy với mỗi ánh xạ $\boldsymbol{\varphi}$ từ một tập mở của mặt cầu vào mặt phẳng, có một điểm tại đó $\boldsymbol{\varphi}$ thay đổi độ dài của một vectơ tiếp xúc nào đó.
:::

::: proof
Mặt cầu bán kính $r$ có $K = 1/r^2$ tại mọi điểm, còn mặt phẳng có $K = 0$. Một phép đẳng cự địa phương sẽ giữ nguyên $K$ theo @thm:egr-theorema-egregium. Nếu $\boldsymbol{\varphi}$ giữ nguyên độ dài của mỗi vectơ tiếp xúc tại mỗi điểm, thì theo đồng nhất thức phân cực nó sẽ là một phép đẳng cự địa phương.
:::

Theo ngôn ngữ của @prop:ffm-tissot, một bản đồ của mặt cầu không thể có $\sigma_1 = \sigma_2 = 1$ tại mọi điểm của một tập mở. Nó có thể có $\sigma_1 = \sigma_2$, và khi đó nó bảo giác, hoặc $\sigma_1\sigma_2 = 1$, và khi đó nó bảo toàn diện tích. Nó cũng có thể giữ nguyên độ dài dọc theo một họ đường cong. @fig:egr-maps cho thấy ba bản đồ của một chỏm cực, mỗi loại một bản đồ. Người làm quả địa cầu phải cắt mặt cầu thành các múi thì giấy mới vừa, như khi ta bóc vỏ một quả cam (@fig:egr-orange).

::: figure fig:egr-maps {fig=g3-egr-maps width=1.0}
Ba bản đồ của chỏm mặt cầu đơn vị phía trên vĩ độ $15^\circ$, có tâm tại cực bắc. Mỗi bản đồ biến các đường tròn nhỏ cùng kích thước trên mặt cầu (vẽ tại năm vĩ độ) thành các ellipse như trong hình. Trái: phép chiếu nổi giữ nguyên góc, và các đường tròn của nó lớn dần về phía mép. Giữa: phép chiếu Lambert bảo toàn diện tích, và các ellipse của nó có cùng diện tích. Phải: bản đồ phương vị cách đều giữ nguyên độ dài dọc theo các kinh tuyến, và các ellipse của nó bị kéo dài dọc theo các vĩ tuyến.
:::

::: figure fig:egr-orange {fig=g3-egr-orange width=1.0}
Trái: một mặt cầu được cắt dọc theo tám kinh tuyến thành các múi gặp nhau tại xích đạo. Phải: các múi được trải phẳng sao cho độ dài dọc theo kinh tuyến giữa của mỗi múi và dọc theo mỗi vĩ tuyến được giữ nguyên. Chúng chỉ chạm nhau trên xích đạo, và các khe giữa chúng rộng dần về phía các cực. Một vỏ cam trải ra không có khe sẽ là một bản đồ phẳng giữ nguyên độ dài.
:::

## Uốn một tờ giấy phẳng

Một mặt đẳng cự địa phương với mặt phẳng có $K = 0$ tại mọi điểm. Vậy tại mỗi điểm có một độ cong chính bằng không. Mặt trụ, mặt nón và các mặt tiếp tuyến của đường cong có tính chất này, và chiều ngược lại cũng đúng: Chương 8 chứng minh rằng mỗi mặt có $K = 0$ đều đẳng cự địa phương với mặt phẳng.

::: example ex:egr-pizza (Cầm một miếng pizza)
Một miếng pizza thì phẳng, và nó hầu như không bị kéo giãn khi ta nhấc nó lên. Vậy nó chỉ có thể nhận những hình dạng có $K = 0$. Khi cầm ở phần vỏ bánh, nó uốn xuống theo chiều dài và đầu nhọn rủ xuống. Bây giờ hãy uốn cong vỏ bánh một chút, để miếng bánh uốn theo chiều ngang với một độ cong chính $k_1 \ne 0$. Vì $k_1k_2 = K = 0$, độ cong chính kia $k_2$ bằng không, và miếng bánh không thể uốn theo chiều dài. @fig:egr-pizza cho thấy hai hình dạng.
:::

::: figure fig:egr-pizza {fig=g3-egr-pizza width=1.0}
Hai cách uốn đẳng cự của một miếng bánh phẳng, một hình quạt góc $40^\circ$ được cầm ở phần vỏ bánh. Trái: miếng bánh uốn theo chiều dài và đầu nhọn rủ xuống. Phải: miếng bánh uốn theo chiều ngang, và $K = 0$ buộc nó phải thẳng theo chiều dài.
:::

## Độ cong trung bình không nội tại

Mặt phẳng và mặt trụ bán kính $r$ đẳng cự địa phương (@sec:ffm-isometries). Mặt phẳng có $H = 0$, còn mặt trụ có $H = -1/(2r)$ với pháp tuyến hướng ra ngoài. Vậy $\lvert H \rvert$ thay đổi dưới một phép đẳng cự địa phương, và $H$ không phải là một hàm của $E$, $F$, $G$ và các đạo hàm của chúng. Điều tương tự đúng với $k_1$ và $k_2$. Trong hai bất biến của toán tử hình dạng, chỉ có định thức là nội tại.

## Cùng độ cong, không đẳng cự

Chiều ngược lại của @thm:egr-theorema-egregium sai. Một ánh xạ giữ nguyên $K$ không nhất thiết giữ nguyên độ dài, và hai mặt có thể có cùng độ cong tại các điểm tương ứng mà không đẳng cự.

::: proposition prop:egr-same-k-not-isometric (Cùng độ cong mà không đẳng cự)
Cho $S_1$ là mặt $z = \log r$ với bản đồ $\mathbf{x}(u, v) = (u\cos v, u\sin v, \log u)$, và cho $S_2$ là mặt đinh ốc với bản đồ $\mathbf{y}(u, v) = (u\cos v, u\sin v, v)$, cả hai với $u > 0$. Khi đó $K(\mathbf{x}(u, v)) = K(\mathbf{y}(u, v)) = -1/(1 + u^2)^2$. Nhưng không có tập mở nào của $S_1$ đẳng cự địa phương với một tập mở của $S_2$.
:::

::: proof
Với $\mathbf{x}$, $\mathbf{x}_u = (\cos v, \sin v, 1/u)$ và $\mathbf{x}_v = (-u\sin v, u\cos v, 0)$, nên $E_1 = 1 + 1/u^2$, $F_1 = 0$, $G_1 = u^2$. Với $\mathbf{y}$, $\mathbf{y}_u = (\cos v, \sin v, 0)$ và $\mathbf{y}_v = (-u\sin v, u\cos v, 1)$, nên $E_2 = 1$, $F_2 = 0$, $G_2 = 1 + u^2$. Trong cả hai bản đồ $\sqrt{EG} = \sqrt{1 + u^2}$, $G_u = 2u$ và $E_v = 0$. Vậy @eq:egr-orthogonal cho trong cả hai trường hợp
$$ K = -\frac{1}{2\sqrt{1 + u^2}} \left( \frac{2u}{\sqrt{1 + u^2}} \right)_u = -\frac{1}{2\sqrt{1 + u^2}} \cdot \frac{2}{(1 + u^2)^{3/2}} = -\frac{1}{(1 + u^2)^2} . $$
Bây giờ giả sử $\boldsymbol{\varphi}$ là một phép đẳng cự địa phương từ một tập mở $V \subseteq S_1$ vào $S_2$. Gần một điểm của $V$ ta có thể viết $\boldsymbol{\varphi}(\mathbf{x}(u, v)) = \mathbf{y}(a(u, v), b(u, v))$ với các hàm trơn $a > 0$ và $b$. Theo @eq:egr-keeps-k, $(1 + a^2)^{-2} = (1 + u^2)^{-2}$, nên $a(u, v) = u$. Khi đó quy tắc dây chuyền cho $d\boldsymbol{\varphi}(\mathbf{x}_u) = \mathbf{y}_u + b_u\,\mathbf{y}_v$ và $d\boldsymbol{\varphi}(\mathbf{x}_v) = b_v\,\mathbf{y}_v$. Vì $\boldsymbol{\varphi}$ giữ nguyên tích vô hướng,
$$ 0 = F_1 = \langle \mathbf{y}_u + b_u\mathbf{y}_v, \ b_v\mathbf{y}_v \rangle = b_u b_v G_2 . $$
Ở đây $b_v \ne 0$, vì $d\boldsymbol{\varphi}(\mathbf{x}_v) \ne \mathbf{0}$, nên $b_u = 0$. Khi đó $\lvert d\boldsymbol{\varphi}(\mathbf{x}_u) \rvert^2 = E_2 = 1$, nhưng $\lvert \mathbf{x}_u \rvert^2 = E_1 = 1 + 1/u^2$. Đây là một mâu thuẫn.
:::

Chứng minh dùng các đường mức của $K$. Trên cả hai mặt chúng là các đường $u = c$, và một phép đẳng cự địa phương phải biến chúng thành nhau. Các đường cong trực giao với chúng phải đi tới các đường cong trực giao với chúng, và những đường này có độ dài khác nhau trên hai mặt. @fig:egr-same-k cho thấy hai mặt.

::: figure fig:egr-same-k {fig=g3-egr-same-k width=1.0}
Mặt $z = \log r$ (trái) và mặt đinh ốc (phải) với $0.3 \le u \le 2$, tô màu theo $K = -1/(1 + u^2)^2$. Các màu khớp nhau dọc theo các đường tròn $u = c$. Đường cong $v = 0$ từ $u = 0.3$ tới $u = 2$ có độ dài $1.7$ trên mặt đinh ốc và khoảng $2.63$ trên mặt bên trái.
:::

::: check chk:egr-consequences
1. Có thể uốn một mảnh mặt xuyến lên một mảnh mặt trụ mà không kéo giãn không? Dùng @eq:gcv-torus.
2. Một mặt có $K = 0$ và $H \ne 0$ tại một điểm. Các độ cong chính của nó tại đó là gì?
:::
