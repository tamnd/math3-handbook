---
title: "Đếm nghiệm bằng dấu"
source: content/F8-model-theory/06-real-closed-fields/01-rcfm-opening.md
source_hash: "3c4d4f31"
translator: agent
reviewed_by: ""
---

Mục này làm hai phép tính trên các số thực. Phép tính thứ nhất đếm nghiệm mà không giải phương trình nào. Phép tính thứ hai bỏ lượng từ “với mọi $x$” khỏi một mệnh đề về một đa thức bậc bốn. Phần còn lại của chương chỉ ra rằng cả hai đều làm được trong trường hợp tổng quát.

## Một dãy đa thức

Cho $p(x) = x^3 - 3x + 1$. Ta lập một danh sách các đa thức. Đa thức thứ nhất là $p$, đa thức thứ hai là đạo hàm $p' = 3x^2 - 3$. Mỗi đa thức tiếp theo là đa thức đối của đa thức dư khi ta chia đa thức áp chót cho đa thức cuối cùng. Phép chia có dư cho ta
$$ x^3 - 3x + 1 = \tfrac{1}{3} x \, (3x^2 - 3) + (-2x + 1) , \qquad 3x^2 - 3 = \left(\tfrac{3}{2} x + \tfrac{3}{4}\right) (2x - 1) - \tfrac{9}{4} . $$
Vậy danh sách là
$$ p_0 = x^3 - 3x + 1 , \quad p_1 = 3x^2 - 3 , \quad p_2 = 2x - 1 , \quad p_3 = \tfrac{9}{4} . $$
Danh sách dừng ở đây, vì đa thức dư tiếp theo là $0$. Ta gọi danh sách này là *dãy Sturm* (Sturm chain) của $p$.

Với một số $a$, gọi $V(a)$ là số lần đổi dấu trong danh sách $p_0(a), p_1(a), p_2(a), p_3(a)$. Trước hết ta bỏ các đa thức có giá trị $0$, rồi ta đếm các cặp kề nhau có dấu khác nhau.

::: example ex:rcfm-chain (Bốn giá trị của dãy)
Bảng sau cho các giá trị tại bốn điểm.

| $a$ | $p_0(a)$ | $p_1(a)$ | $p_2(a)$ | $p_3(a)$ | $V(a)$ |
| --- | --- | --- | --- | --- | --- |
| $-2$ | $-1$ | $9$ | $-5$ | $9/4$ | $3$ |
| $0$ | $1$ | $-3$ | $-1$ | $9/4$ | $2$ |
| $1$ | $-1$ | $0$ | $1$ | $9/4$ | $1$ |
| $2$ | $3$ | $9$ | $3$ | $9/4$ | $0$ |

Tại $a = 1$, giá trị $0$ bị bỏ đi, và các dấu $-, +, +$ có một lần đổi dấu. Định lý Sturm ở Mục 6.4 nói rằng: nếu $a < b$ và $p(a)$, $p(b)$ khác $0$ thì $V(a) - V(b)$ là số nghiệm phân biệt của $p$ trong khoảng $(a, b)$. Bốn điểm trên không phải là nghiệm. Vậy $p$ có đúng một nghiệm trong mỗi khoảng $(-2, 0)$, $(0, 1)$ và $(1, 2)$, và không có nghiệm nào khác trong $(-2, 2)$.
:::

Khi $\lvert x \rvert$ lớn, dấu của mỗi $p_i(x)$ là dấu của hạng tử cao nhất. Với $x$ dương và lớn, các dấu là $+, +, +, +$, nên $V = 0$. Với $x$ âm và có giá trị tuyệt đối lớn, các dấu là $-, +, -, +$, nên $V = 3$. Do đó $p$ có tất cả ba nghiệm thực, và ta đã tìm được một khoảng cho mỗi nghiệm. Ta có thể kiểm tra nghiệm thứ nhất: $p(-2) = -1 < 0 < 1 = p(0)$.

Phương pháp cần phép chia có dư và dấu của một vài số. Phương pháp không cần hình vẽ, và không bao giờ tính gần đúng một nghiệm. Phương pháp dùng một tính chất của giải tích: giữa hai nghiệm kề nhau của một đa thức, dấu của đa thức ấy không đổi. Mục 6.3 lấy tính chất này làm tiên đề.

## Một đa thức bậc bốn không bao giờ âm

Với những số thực $a$ và $b$ nào thì $x^4 + ax + b \geq 0$ với mọi $x$ thực? Câu hỏi này là một công thức $\forall x \, (x^4 + ax + b \geq 0)$ có hai biến tự do.

::: example ex:rcfm-quartic (Điều kiện cho một đa thức bậc bốn)
Với $a$ và $b$ thực, các điều kiện sau tương đương.

1. Ta có $x^4 + ax + b \geq 0$ với mọi $x$ thực.
2. Ta có $b \geq 0$ và $256 b^3 \geq 27 a^4$.

Ta dùng giải tích trên $\mathbb{R}$. Đặt $q(x) = x^4 + ax + b$. Khi đó $q'(x) = 4x^3 + a$ tăng ngặt, và có đúng một nghiệm $x_0$, là số thực với $4 x_0^3 = -a$. Vậy $q$ giảm trên $(-\infty, x_0]$ và tăng trên $[x_0, \infty)$, và giá trị nhỏ nhất của $q$ là
$$ q(x_0) = x_0 (x_0^3 + a) + b = \tfrac{3}{4} a x_0 + b . $$
Các số $x_0$ và $a$ trái dấu nhau, nên $\tfrac{3}{4} a x_0 = -\tfrac{3}{4} \lvert a \rvert \lvert x_0 \rvert$. Do đó 1 đúng khi và chỉ khi $b \geq \tfrac{3}{4} \lvert a \rvert \lvert x_0 \rvert$. Khi bất đẳng thức này đúng, cả hai vế đều $\geq 0$, và phép lũy thừa bậc ba giữ nguyên thứ tự của các số $\geq 0$. Vì $\lvert x_0 \rvert^3 = \lvert a \rvert / 4$, lập phương của vế phải là $\tfrac{27}{64} \lvert a \rvert^3 \cdot \tfrac{\lvert a \rvert}{4} = \tfrac{27}{256} a^4$. Vậy 1 đúng khi và chỉ khi $b \geq 0$ và $b^3 \geq \tfrac{27}{256} a^4$.
:::

Số $256 b^3 - 27 a^4$ là biệt thức của $x^4 + ax + b$. Trên biên của miền, đa thức có một nghiệm bội. Chẳng hạn $x^4 - 4x + 3 = (x - 1)^2 (x^2 + 2x + 3)$, và đúng là $256 \cdot 3^3 = 27 \cdot 4^4$. @fig:rcfm-quartic cho thấy miền này.

::: figure fig:rcfm-quartic {fig=f8-rcfm-quartic width=0.62}
Các điểm $(a, b)$ với $-4 \leq a \leq 4$ sao cho $x^4 + ax + b \geq 0$ với mọi $x$ thực. Biên là đường cong $256 b^3 = 27 a^4$ với $b \geq 0$. Tại điểm được đánh dấu $(-4, 3)$, đa thức có nghiệm kép $1$. Miền còn tiếp tục lên trên và sang hai bên ở ngoài hình vẽ.
:::

Công thức $\forall x \, (x^4 + ax + b \geq 0)$ có một lượng từ. Điều kiện ở phần 2 không có lượng từ nào. Ta đã tìm ra điều kiện ấy bằng đạo hàm và căn bậc ba, là những thứ không thuộc ngôn ngữ của các trường sắp thứ tự. Định lý Tarski ở Mục 6.6 nói rằng mỗi công thức đều có một điều kiện như thế, và chứng minh của định lý chỉ dùng đại số. Khi đó cùng một điều kiện dùng được cho mỗi trường đóng thực, và một chương trình có thể tìm ra điều kiện ấy.

::: check chk:rcfm-opening

1. Tính dãy Sturm của $x^2 - 2$, và dùng dãy này để đếm các nghiệm trong $(0, 2)$.
2. Có phải $x^4 - 3x + 1 \geq 0$ với mọi $x$ thực không? Dùng @ex:rcfm-quartic, rồi tìm một điểm tại đó đa thức âm.
3. Tính $V(1/2)$ cho dãy của @ex:rcfm-chain. Khoảng nào trong hai khoảng $(0, 1/2)$ và $(1/2, 1)$ chứa nghiệm ở giữa?
:::
