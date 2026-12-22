---
title: "Một đường cong không có điểm nào"
source: content/A7-commutative-algebra/06-nullstellensatz/01-nlst-opening.md
source_hash: "be3ebbbe"
translator: agent
reviewed_by: ""
---

Cho $k$ là một trường và cho $f_1, \dots, f_m \in k[x_1, \dots, x_n]$. Một không điểm chung của các đa thức này là một điểm $a \in k^n$ với $f_1(a) = \dots = f_m(a) = 0$. Theo ký hiệu của A4, @def:noeth-variety, các không điểm chung tạo thành đa tạp $V(J)$ của iđêan $J = (f_1, \dots, f_m)$. Khi nào đa tạp này rỗng?

## Chứng chỉ

Có một lý do thuần túy đại số. Giả sử có các đa thức $g_1, \dots, g_m$ với
$$ 1 = g_1 f_1 + g_2 f_2 + \dots + g_m f_m . $$ {#eq:nlst-certificate}
Tại một không điểm chung $a$, vế phải sẽ bằng $0$, còn vế trái bằng $1$. Vậy không có không điểm chung nào. Ta gọi @eq:nlst-certificate là một chứng chỉ cho thấy hệ vô nghiệm. Chứng chỉ tồn tại đúng khi $J$ là toàn bộ vành.

Chẳng hạn, $f_1 = xy - 1$ và $f_2 = x$ không có không điểm chung, và
$$ 1 = (-1) \cdot (xy - 1) + y \cdot x . $$ {#eq:nlst-first-certificate}

Có phải mọi hệ vô nghiệm đều có một chứng chỉ? Nói cách khác, có phải mọi iđêan thực sự $J$ đều có $V(J) \neq \emptyset$?

## Trên trường số thực, câu trả lời là không

Cho $f = x^2 + y^2 + 1$ trong $\mathbb{R}[x, y]$. Một bội khác không của $f$ có bậc toàn phần ít nhất là $2$, nên $1 \notin (f)$ và iđêan này là thực sự. Nhưng $f(a, b) \geq 1$ với mọi $a$ và $b$ thực, nên $V(f) = \emptyset$ (@fig:nlst-opening, bên trái).

Trên $\mathbb{C}$ có rất nhiều không điểm, vì với mỗi $a \in \mathbb{C}$ phương trình $y^2 = -1 - a^2$ có một nghiệm $y$.

Trường hợp một biến cho thấy cần có một điều kiện nào đó trên trường. Nếu $k$ không đóng đại số thì có một đa thức khác hằng $f \in k[x]$ không có nghiệm trong $k$ (A5, @def:aclo-closed). Khi đó $(f)$ là một iđêan thực sự của $k[x]$ không có không điểm trong $k$. Định lý không điểm nói rằng chỉ một điều kiện này là đủ, với số biến bất kỳ.

## Điểm và iđêan tối đại

Một điểm $a$ của $V(J)$ cho một iđêan chứa $J$, đó là iđêan gồm mọi đa thức triệt tiêu tại $a$. Nó là hạt nhân của phép tính giá trị $k[x_1, \dots, x_n] \to k$, $f \mapsto f(a)$, một toàn ánh. Vậy nó là một iđêan tối đại. Nếu $J$ là thực sự thì nó nằm trong một iđêan tối đại $\mathfrak{m}$ (A4, @prop:rquo-maximal-exists). Để tìm một không điểm của $J$, chỉ cần biết rằng $\mathfrak{m}$ đến từ một điểm. Thương $K = k[x_1, \dots, x_n]/\mathfrak{m}$ là một trường chứa $k$, và như một vành nó được sinh bởi $k$ cùng các ảnh $a_1, \dots, a_n$ của các biến. Điểm $(a_1, \dots, a_n) \in K^n$ là một không điểm chung của $J$, nhưng có tọa độ trong trường lớn hơn $K$. Mọi thứ phụ thuộc vào việc $K$ có thể lớn đến đâu.

Mục tiếp theo chứng minh rằng $K$ là một mở rộng hữu hạn của $k$.

::: check chk:nlst-opening
1. Tìm một chứng chỉ cho thấy $x^2 + y^2 - 1$ và $x^2 + y^2 - 4$ không có không điểm chung trên $\mathbb{Q}$.
2. Chứng minh rằng $x^2 + y^2 - 1$ và $x - 2$ không có không điểm chung thực. Có chứng chỉ nào với hệ số thực không?
3. Tìm một iđêan thực sự của $\mathbb{Q}[x]$ không có không điểm trong $\mathbb{Q}$, và một iđêan thực sự của $\mathbb{F}_2[x]$ không có không điểm trong $\mathbb{F}_2$.
:::
