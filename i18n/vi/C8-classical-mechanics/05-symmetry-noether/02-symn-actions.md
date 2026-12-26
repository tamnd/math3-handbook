---
title: "Các nhóm tác động lên Q"
source: content/C8-classical-mechanics/05-symmetry-noether/02-symn-actions.md
source_hash: "6c86010b"
translator: agent
reviewed_by: ""
---

Một đối xứng của một hình vuông là một ánh xạ từ hình vuông vào chính nó. Một đối xứng của một hệ cơ học là một ánh xạ của không gian cấu hình không làm thay đổi Lagrangian. Nhưng $L$ là một hàm trên $TQ$. Vì vậy trước hết ta cho các ánh xạ của $Q$ tác động lên các vận tốc [@arnold1989, §20; @marsdenratiu1999, Chapter 9].

## Nâng tiếp xúc

::: definition def:symn-tangent-lift (Nâng tiếp xúc)
Cho $h \colon Q \to Q$ là một ánh xạ trơn. Ánh xạ sau là **nâng tiếp xúc** của nó:
$$ Th \colon TQ \to TQ , \qquad Th(p, v) = \bigl( h(p), dh_p(v) \bigr) . $$ {#eq:symn-tangent-lift}
:::

::: lean def:symn-tangent-lift
:::

Trong một bản đồ, $Th(q, v) = (h(q), Dh(q)v)$ với ma trận Jacobi $Dh$. Định nghĩa này có một ý nghĩa đối với các chuyển động. Nếu $\gamma$ là một đường cong trong $Q$, thì theo quy tắc dây chuyền (@thm:tgt-chain-rule) đường cong $h \circ \gamma$ có vận tốc $dh_{\gamma(t)}(\gamma'(t))$. Vậy nâng của $h \circ \gamma$ là $Th$ áp dụng vào nâng của $\gamma$. Quy tắc dây chuyền cũng cho $T(h \circ k) = Th \circ Tk$. Trong @fig:symn-tangent-lift ánh xạ bẻ cong lưới, và nó mang vận tốc đi cùng với đường cong.

::: figure fig:symn-tangent-lift {fig=c8-symn-tangent-lift width=0.95}
Một ánh xạ $h$ của mặt phẳng và nâng tiếp xúc của nó. (a) Một đường cong với vận tốc $v$ của nó tại điểm $p$, trên một lưới ô vuông. (b) Ảnh của đường cong và của lưới qua $h$. Vận tốc của đường cong mới tại $h(p)$ là $dh_p(v)$.
:::

Với một phép tịnh tiến $h(\mathbf{x}) = \mathbf{x} + \mathbf{b}$, nâng là $(\mathbf{x} + \mathbf{b}, \mathbf{v})$. Với một phép quay $h(\mathbf{x}) = R\mathbf{x}$, nó là $(R\mathbf{x}, R\mathbf{v})$.

## Các đối xứng

::: definition def:symn-symmetry (Đối xứng của một hệ Lagrangian)
Một **đối xứng của hệ Lagrangian** $(Q, L)$ là một [[diffeomorphism|vi phôi]] $h \colon Q \to Q$ có nâng tiếp xúc giữ nguyên $L$:
$$ L\bigl( h(p), dh_p(v) \bigr) = L(p, v) \qquad \text{với mọi } (p, v) \in TQ . $$ {#eq:symn-symmetry}
Nếu $L$ phụ thuộc vào $t$, thì điều này phải đúng tại mỗi thời điểm $t$, với cùng một ánh xạ $h$.
:::

::: lean def:symn-symmetry
:::

Hợp thành của hai đối xứng là một đối xứng, và nghịch đảo của một đối xứng cũng vậy. Vậy các đối xứng lập thành một nhóm.

::: proposition prop:symn-maps-motions (Một đối xứng biến chuyển động thành chuyển động)
Cho $h$ là một đối xứng của $(Q, L)$ và $\gamma$ là một chuyển động. Khi đó $h \circ \gamma$ là một chuyển động.
:::

::: proof
Cho $(V, q)$ là một bản đồ mà $\gamma$ gặp. Khi đó $q \circ h^{-1}$ là một bản đồ trên $h(V)$. Trong hai bản đồ này $h$ có dạng tọa độ $q \mapsto q$, và nâng tiếp xúc của nó có dạng $(q, v) \mapsto (q, v)$ trong các bản đồ tự nhiên. Theo @eq:symn-symmetry, $L$ là cùng một hàm $L(q, v, t)$ trong cả hai. Vậy các tọa độ của $\gamma$ trong bản đồ thứ nhất và của $h \circ \gamma$ trong bản đồ thứ hai là cùng một đường cong, và chúng thỏa mãn cùng các phương trình. Theo @thm:lagm-coordinate-free, khi đó các phương trình đúng cho $h \circ \gamma$ trong mọi bản đồ.
:::

::: lean prop:symn-maps-motions
:::

Với các hệ của cơ học, điều kiện này tách thành hai phần mà bạn có thể kiểm tra bằng mắt.

::: proposition prop:symn-natural (Các đối xứng của một hệ tự nhiên)
Cho $L(p, v) = \frac12\lvert v\rvert_g^2 - U(p)$ là một [[natural-mechanical-system|hệ cơ học tự nhiên]] (@def:lagm-natural-system). Một vi phôi $h$ của $Q$ là một đối xứng khi và chỉ khi nó là một phép đẳng cự của mêtric $g$ và $U \circ h = U$.
:::

::: proof
Nếu $h$ là một phép đẳng cự và giữ nguyên $U$, thì nó giữ nguyên cả hai số hạng của $L$. Ngược lại, đặt $v = 0$ trong @eq:symn-symmetry. Điều này cho $U(h(p)) = U(p)$. Vậy $\lvert dh_p(v)\rvert_g = \lvert v\rvert_g$ với mọi $v$. Theo đồng nhất thức $4\langle v, w\rangle = \lvert v + w\rvert^2 - \lvert v - w\rvert^2$, ánh xạ $dh_p$ cũng giữ nguyên mọi tích trong.
:::

::: lean prop:symn-natural
:::

Các khối lượng là một phần của mêtric $g$. Với các điểm trong không gian có $T = \frac12\sum_i m_i\lvert\mathbf{x}_i'\rvert^2$, ánh xạ dời mọi điểm theo cùng một vectơ $\mathbf{b}$ là một phép đẳng cự. Ánh xạ quay mọi điểm theo cùng một $R \in SO(3)$ cũng vậy. Nếu $U$ chỉ phụ thuộc vào các khoảng cách giữa các điểm, thì cả hai là các đối xứng.

## Các nhóm một tham số

Một đối xứng đơn lẻ, chẳng hạn một phép phản xạ, cho một chuyển động mới từ một chuyển động cũ. Nó không cho một tích phân. Để có một tích phân, ta cần một họ các đối xứng bắt đầu từ ánh xạ đồng nhất.

Một nhóm một tham số các ánh xạ của $Q$ là một [[smooth-group-action|tác động trơn]] của nhóm $(\mathbb{R}, +)$ lên $Q$ (@def:lgp-smooth-action). Ta viết nó dưới dạng các ánh xạ $h_s$ với $h_0 = \mathrm{id}$ và $h_{s + r} = h_s \circ h_r$. Phần tử sinh vô cùng bé của nó là trường vectơ
$$ X(p) = \frac{d}{ds}\Big|_{s=0} h_s(p) , $$ {#eq:symn-generator}
và $h_s$ là dòng của $X$. Nếu một nhóm Lie $G$ tác động lên $Q$ và $\gamma$ là một nhóm con một tham số của $G$ (@def:lgp-one-parameter-subgroup), thì $h_s(p) = \gamma(s) \cdot p$ là một nhóm các ánh xạ như vậy. Phần tử sinh của nó là trường của @eq:lgp-generator. Đây là các ví dụ mà ta dùng.

| Các ánh xạ $h_s$ | Phần tử sinh $X$ |
| --- | --- |
| phép tịnh tiến, $\mathbf{x} \mapsto \mathbf{x} + s\mathbf{b}$ | $\mathbf{b}$ |
| phép quay quanh vectơ đơn vị $\mathbf{n}$ một góc $s$ | $\mathbf{n} \times \mathbf{x}$ |
| ánh xạ đinh ốc: phép quay quanh $\mathbf{e}_3$ một góc $s$ và phép tịnh tiến theo $\beta s\mathbf{e}_3$ | $\mathbf{e}_3 \times \mathbf{x} + \beta\mathbf{e}_3$ |
| phép tịnh tiến một tọa độ, $q^1 \mapsto q^1 + s$ | $\partial/\partial q^1$ |

Nhiều trường có một dòng chỉ xác định trong thời gian ngắn, hoặc chỉ trên một phần của $Q$. Với chúng ta cần dạng vô cùng bé của điều kiện. Trong một bản đồ, đặt $X = \sum_i X^i\,\partial/\partial q^i$.

::: lemma lem:symn-infinitesimal (Điều kiện vô cùng bé) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Cho $h_s$ là dòng của $X$, xác định với các điểm và các thời điểm mà nó tồn tại. Khi đó $L \circ Th_s = L$ ở mọi nơi $h_s$ xác định, khi và chỉ khi trong mỗi bản đồ tự nhiên
$$ \sum_i X^i\frac{\partial L}{\partial q^i} + \sum_{i,j}\frac{\partial X^i}{\partial q^j}v^j\frac{\partial L}{\partial v^i} = 0 . $$ {#eq:symn-infinitesimal}
:::

::: proof
Trong bản đồ, $Th_s(q, v) = (h_s(q), Dh_s(q)v)$. Đạo hàm tại $s = 0$ có các thành phần $X^i(q)$ và $\sum_j (\partial X^i/\partial q^j)v^j$, vì các đạo hàm theo $s$ và theo $q$ có thể đổi chỗ cho nhau. Vậy vế trái của @eq:symn-infinitesimal là đạo hàm của $s \mapsto L(Th_s(q, v))$ tại $s = 0$. Nếu $L \circ Th_s = L$, thì nó bằng $0$. Ngược lại, giả sử nó bằng $0$ tại mọi điểm. Vì $Th_{s + r} = Th_r \circ Th_s$, đạo hàm của $s \mapsto L(Th_s(q, v))$ tại một $s$ bất kỳ là vế trái của @eq:symn-infinitesimal tại điểm $Th_s(q, v)$. Nó bằng $0$, nên $L(Th_s(q, v))$ không phụ thuộc vào $s$.
:::

Ta nói rằng trường $X$ giữ nguyên $L$ nếu @eq:symn-infinitesimal đúng. Với $X = \partial/\partial q^1$, điều kiện là $\partial L/\partial q^1 = 0$. Vậy một tọa độ là cyclic khi và chỉ khi các phép tịnh tiến của tọa độ này giữ nguyên $L$. Với chuyển động tự do trên một [[riemannian-metric|đa tạp Riemann]], $L = \frac12\lvert v\rvert_g^2$, các trường giữ nguyên $L$ là các trường Killing của G4 (@def:tlie-killing), vì các dòng của chúng là các phép đẳng cự.

::: pitfall pit:symn-equations (Một đối xứng của các phương trình là chưa đủ)
Với dao động tử $L = \frac12x'^2 - \frac12x^2$ trên đường thẳng, các ánh xạ $h_s(x) = e^sx$ biến chuyển động thành chuyển động, vì phương trình $x'' = -x$ là tuyến tính. Nhưng $L \circ Th_s = e^{2s}L$. Các ánh xạ này không là các đối xứng của hệ, và chúng không cho một tích phân. Ta trở lại với các ánh xạ như vậy trong @sec:symn-similarity.
:::

::: check chk:symn-actions
1. Hãy tìm nâng tiếp xúc của $h(x, y) = (x + y^2, y)$ tại điểm $(0, 1)$ và vận tốc $(1, 1)$.
2. Với những số $a$ nào thì $h(x) = ax$ là một đối xứng của $L = \frac12x'^2 - \frac12x^2$ trên đường thẳng?
3. Dùng @eq:symn-infinitesimal để chứng tỏ rằng $X = -y\,\partial/\partial x + x\,\partial/\partial y$ giữ nguyên $L = \frac12(x'^2 + y'^2) - U(x^2 + y^2)$.
:::
