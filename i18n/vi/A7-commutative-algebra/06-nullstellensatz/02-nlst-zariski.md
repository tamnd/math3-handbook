---
title: "Bổ đề Zariski"
source: content/A7-commutative-algebra/06-nullstellensatz/02-nlst-zariski.md
source_hash: "b3f59e35"
translator: agent
reviewed_by: ""
---

::: definition def:nlst-affine-algebra (Đại số afin)
Cho $k$ là một trường. Một **đại số afin** trên $k$ là một $k$-đại số giao hoán $A$ được sinh như một vành bởi $k$ và hữu hạn phần tử $a_1, \dots, a_n$. Ta viết $A = k[a_1, \dots, a_n]$. Một miền afin là một đại số afin đồng thời là một miền nguyên.
:::

::: lean def:nlst-affine-algebra
:::

Một tên gọi khác là $k$-đại số hữu hạn sinh. Phép tính giá trị $x_i \mapsto a_i$ là một đồng cấu từ $k[x_1, \dots, x_n]$ lên $A$, nên
$$ A \cong k[x_1, \dots, x_n]/I , $$
trong đó $I$ là iđêan gồm các đa thức $f$ với $f(a_1, \dots, a_n) = 0$. Ngược lại, mọi thương như vậy đều là một đại số afin. Theo định lý cơ sở Hilbert, các đại số afin là vành Noether (A4, @cor:noeth-polynomials và @prop:noeth-quotient). Nếu $A$ là afin và $f \in A$ thì địa phương hóa $A[1/f] = A_f \cong A[x]/(fx - 1)$ cũng là afin, theo @prop:lclz-away-quotient.

::: pitfall
Một đại số hữu hạn trên $k$ là hữu hạn sinh như một môđun, tức là như một không gian vectơ. Một đại số afin là hữu hạn sinh như một vành. Vành $k[x]$ là afin, nhưng không phải là một đại số hữu hạn, vì các lũy thừa của $x$ độc lập tuyến tính.
:::

## Định lý

Với các trường, hai khái niệm trong lời cảnh báo trên trùng nhau. Đó là **bổ đề Zariski**.

::: theorem thm:nlst-zariski (Bổ đề Zariski)
Cho $k$ là một trường, và cho $K$ là một trường chứa $k$ đồng thời là một đại số afin trên $k$. Khi đó $K$ là một mở rộng hữu hạn của $k$.
:::

::: proof
Viết $K = k[a_1, \dots, a_n]$. Theo A5, @thm:aclo-degree-invariant, một số phần tử sinh tạo thành một cơ sở siêu việt của $K$ trên $k$. Đánh số chúng là $a_1, \dots, a_r$. Ta chứng minh rằng $r = 0$.

Giả sử $r \geq 1$, và đặt $P = k[a_1, \dots, a_r]$. Đây là một vành đa thức, vì $a_1, \dots, a_r$ độc lập đại số. Các phần tử $a_{r+1}, \dots, a_n$ là đại số trên trường các thương của $P$. Theo @lem:intx-denominators, với mỗi phần tử ấy có một phần tử khác không của $P$ mà tích của nó với $a_j$ nguyên trên $P$. Cho $f \in P$ là tích của các phần tử này, với $f = 1$ khi $r = n$. Khi đó $f a_j$ nguyên trên $P$ với mỗi $j > r$, nên $a_j = (f a_j)/f$ nguyên trên vành $P[1/f]$. Theo phần 3 của @prop:intx-tower, $K$ nguyên trên $P[1/f]$. Vì $K$ là một trường nên $P[1/f]$ là một trường, theo @prop:intx-field.

Bây giờ xét $g = 1 + a_1 f \in P$. Đa thức này có bậc dương theo $a_1$, nên $g \neq 0$ và $g$ không khả nghịch trong $P$. Trong trường $P[1/f]$ nó có nghịch đảo $h/f^N$ với $h \in P$, nên $f^N = gh$. Mặt khác,
$$ 1 = (g - a_1 f)^N \in (g) + (f^N) = (g) $$
trong $P$. Vậy $g$ khả nghịch trong $P$, mâu thuẫn.

Do đó $r = 0$, và mỗi $a_i$ là đại số trên $k$. Trên một trường, đại số nghĩa là nguyên. Vậy $K = k[a_1, \dots, a_n]$ là một đại số hữu hạn trên $k$, theo phần 2 của @prop:intx-tower.
:::

::: lean thm:nlst-zariski
:::

Chứng minh dựa trên một sự kiện duy nhất. Vành đa thức $P$ không trở thành một trường khi ta nghịch đảo một phần tử $f$, vì $1 + a_1 f$ không khả nghịch và không có nhân tử chung với $f$. @exr:nlst-zariski cho một chứng minh thứ hai.

Vậy trong các trường mở rộng của $k$, các đại số afin chính là các mở rộng hữu hạn. Chẳng hạn, $k(x)$ không hữu hạn sinh như một $k$-đại số, dù như một trường nó được sinh bởi một phần tử.

## Trường thặng dư

Cho $\mathfrak{m}$ là một iđêan tối đại của một vành $A$. Trường thặng dư của nó là $A/\mathfrak{m}$.

::: proposition prop:nlst-residue-fields (Các iđêan tối đại của đại số afin)
Cho $B$ là một đại số afin trên một trường $k$.

1. Với mọi iđêan tối đại $\mathfrak{n}$ của $B$, trường thặng dư $B/\mathfrak{n}$ là một mở rộng hữu hạn của $k$. Nếu $k$ đóng đại số thì ánh xạ $k \to B/\mathfrak{n}$ là một đẳng cấu.
2. Cho $\varphi : A \to B$ là một đồng cấu $k$-đại số. Nếu $\mathfrak{n}$ là một iđêan tối đại của $B$ thì $\varphi^{-1}(\mathfrak{n})$ là một iđêan tối đại của $A$.
:::

::: proof
1. Trường $B/\mathfrak{n}$ được sinh trên $k$ bởi ảnh của các phần tử sinh của $B$. Vậy nó là một mở rộng hữu hạn của $k$, theo @thm:nlst-zariski. Một trường đóng đại số không có mở rộng hữu hạn nào ngoài chính nó, theo A5, @thm:aclo-closed-equiv.
2. Đặt $\mathfrak{p} = \varphi^{-1}(\mathfrak{n})$. Ánh xạ $\varphi$ cảm sinh các đơn ánh $k \to A/\mathfrak{p} \to B/\mathfrak{n}$. Theo phần 1, miền nguyên $A/\mathfrak{p}$ nằm trong một mở rộng hữu hạn của $k$, nên nó nguyên trên $k$. Theo @prop:intx-field, nó là một trường.
:::

::: lean prop:nlst-residue-fields
:::

Phần 2 sai với các vành nói chung. Phép nhúng $\mathbb{Z} \to \mathbb{Q}$ kéo lùi iđêan tối đại $(0)$ thành $(0)$, một iđêan không tối đại. Đó là lý do Chương 1 làm việc với mọi iđêan nguyên tố.

::: example ex:nlst-residue
Trong $\mathbb{Q}[x, y]$ cho $\mathfrak{m} = (x^2 - 2, y^2 - 3)$. Các đơn thức $1, x, y, xy$ sinh ra thương này trên $\mathbb{Q}$. Thương này ánh xạ lên trường $\mathbb{Q}(\sqrt 2, \sqrt 3)$, có bậc $4$ trên $\mathbb{Q}$. Vậy ánh xạ đó là một đẳng cấu, và $\mathfrak{m}$ là tối đại với một trường thặng dư bậc $4$. Iđêan $(x^2 - 2, y^2 - 2)$ không tối đại. Nó chứa $(x - y)(x + y)$. Nó không chứa $x - y$, đa thức này khác không tại không điểm chung $(\sqrt 2, -\sqrt 2)$, và cũng không chứa $x + y$, đa thức này khác không tại $(\sqrt 2, \sqrt 2)$.
:::

::: check chk:nlst-zariski
1. Tìm trường thặng dư của $\mathbb{Q}[x, y]$ tại $(x^2 + 1, y - x)$, và bậc của nó trên $\mathbb{Q}$.
2. Chứng minh rằng vành địa phương $k[x]_{(x)}$ không phải là một đại số afin trên $k$. Điều gì xảy ra khi ta nghịch đảo $x$?
3. Chứng minh của @thm:nlst-zariski dùng giả thiết $K$ là một trường ở đâu?
:::
