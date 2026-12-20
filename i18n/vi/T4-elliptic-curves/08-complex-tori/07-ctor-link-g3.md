---
title: "Liên kết: mặt xuyến như một mặt giống một"
source: content/T4-elliptic-curves/08-complex-tori/07-ctor-link-g3.md
source_hash: "d9477678"
translator: agent
reviewed_by: ""
---

G3 phân loại các mặt compact theo giống của chúng. Mục này đặt tập các điểm phức của một đường bậc ba vào danh sách đó; các chương sau không dùng đến mục này.

## Mặt xuyến như một mặt giống một {#sec:ctor-genus-surface link=G3}

G3, Chương 10, định nghĩa một quai của một mặt compact liên thông và nói rằng một mặt có giống $g$ khi nó là một mặt cầu có $g$ quai (@def:ggb-genus). Đặc trưng Euler của nó là $2 - 2g$ (@prop:ggb-genus-chi), và hai mặt như vậy trong $\mathbb{R}^3$ vi phôi với nhau khi và chỉ khi chúng có cùng giống (@thm:ggb-classification). Mặt xuyến tròn xoay của N2 (@eq:surf-torus, @fig:surf-torus) có giống 1.

Viết $z = s\omega_1 + t\omega_2$ với $s, t$ thực. Ánh xạ gửi $z + \Lambda$ tới điểm của @eq:surf-torus với $u = 2\pi s$ và $v = 2\pi t$ được định nghĩa tốt và trơn, với nghịch đảo trơn. Vậy $\mathbb{C}/\Lambda$ chính là mặt xuyến tròn xoay (@fig:ctor-torus). Theo @thm:ell-uniformization và @prop:ell-torus-curve, tập các điểm phức của mọi đường cong eliptic trên $\mathbb{C}$ tạo thành một mặt đồng phôi với mặt xuyến, nên có giống 1. Song ánh liên tục $\Phi$ từ mặt xuyến compact lên $E(\mathbb{C})$ là một phép đồng phôi. Giống được định nghĩa cho mọi đường cong xạ ảnh không kỳ dị trên $\mathbb{C}$. Một công thức cổ điển, mà ta không chứng minh, cho giống $(d - 1)(d - 2)/2$ của một đường cong phẳng không kỳ dị bậc $d$. Vậy một đường thẳng hay một đường conic cho một mặt cầu, còn một đường bậc ba cho một mặt xuyến.

::: definition def:ctor-genus-one (Đường cong giống một)
Cho $K$ là một trường con của $\mathbb{C}$. Một **đường cong giống một** trên $K$ là một đường bậc ba phẳng không kỳ dị $C$ xác định trên $K$.
:::

Trên $\mathbb{C}$, một đường cong như vậy có một điểm uốn, vì đường cong Hesse của nó cắt nó (@exr:cubc-nine-flexes). Theo @thm:glaw-cubic-to-weierstrass trên $\mathbb{C}$, khi đó nó có một phương trình Weierstrass, nên $C(\mathbb{C})$ là một mặt xuyến, và cái tên này là xứng đáng. Câu hỏi số học là câu hỏi về $K$. Nếu $C$ có một điểm thuộc $C(K)$ thì $C$ là một đường cong eliptic trên $K$. Khi điểm đó là một điểm uốn, đây là @thm:glaw-cubic-to-weierstrass. Với một điểm bất kỳ, đây là một định lý mà ta phát biểu không chứng minh [@silverman2009, Proposition III.3.1].

Khi không có điểm nào, đường cong không nhất thiết là eliptic trên $K$. Đường bậc ba của Selmer $3x^3 + 4y^3 + 5z^3 = 0$ là một đường cong giống một trên $\mathbb{Q}$, và nó không có điểm hữu tỉ nào (@prop:tdsc-selmer-cubic). Trên $\mathbb{C}$ nó vẫn là một mặt xuyến, và nó có điểm trên $\mathbb{R}$ và trên mọi $\mathbb{Q}_p$.

::: check chk:ctor-link-g3
1. Đặc trưng Euler của $\mathbb{C}/\Lambda$ là bao nhiêu?
2. Đường bậc ba Fermat $x^3 + y^3 = z^3$ có phải là một đường cong eliptic trên $\mathbb{Q}$ không? Hãy nêu một điểm hữu tỉ.
:::
