---
title: "Các tam giác mảnh"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/04-chad-thin.md
source_hash: "f0a232eb"
translator: agent
reviewed_by: ""
---

Bất đẳng thức cosin so sánh một cạnh với mặt phẳng. Định lý tiếp theo so sánh mọi dây cung của một tam giác. Với ba điểm $x, y, z$ của đa tạp Hadamard $H$, một *tam giác so sánh* là một tam giác $\bar{x}, \bar{y}, \bar{z}$ trong mặt phẳng có cùng ba cạnh. Nó là duy nhất, sai khác một phép đẳng cự của mặt phẳng. Một điểm $a$ trên cạnh $xy$ có *điểm so sánh* $\bar{a}$ trên đoạn $\bar{x}\bar{y}$ với $|\bar{x} - \bar{a}| = d(x, a)$.

::: theorem thm:chad-cat0 (Các tam giác là mảnh)
1. Cho $p \in H$, và cho $c \colon [0, 1] \to H$ là một đường trắc địa có độ dài $L$. Khi đó với $t \in [0, 1]$,
$$ d(p, c(t))^2 \le (1 - t) \, d(p, c(0))^2 + t \, d(p, c(1))^2 - t(1 - t) L^2 . $$ {#eq:chad-cat0}
2. Cho $a, b$ là các điểm trên các cạnh của tam giác $x, y, z$, với các điểm so sánh $\bar{a}, \bar{b}$. Khi đó $d(a, b) \le |\bar{a} - \bar{b}|$.
:::

::: proof
Với phần 1, đặt $h(t) = d(p, c(t))^2 - L^2 t^2$. Theo phần 1 của @prop:chad-convex, $h'' \ge 2L^2 - 2L^2 = 0$. Vậy $h(t) \le (1 - t)h(0) + t h(1)$, và đây là điều cần chứng minh. Trong mặt phẳng, $h'' = 0$, và dấu bằng xảy ra.

Với phần 2, nếu $a$ và $b$ nằm trên một cạnh, thì hai khoảng cách bằng nhau. Nếu không, cho $a$ nằm trên $xy$ và $b$ nằm trên $xz$, ở vị trí ứng với phần $t$ của đoạn đường từ $x$ đến $z$. Trước hết lấy $p = z$ và cạnh $xy$ trong phần 1. Trong mặt phẳng, dấu bằng xảy ra với cùng các số ở vế phải, nên $d(z, a) \le |\bar{z} - \bar{a}|$. Bây giờ lấy $p = a$ và cạnh $xz$:
$$ d(a, b)^2 \le (1 - t) \, d(a, x)^2 + t \, d(a, z)^2 - t(1 - t) \, d(x, z)^2 . $$
Ở đây $d(a, x) = |\bar{a} - \bar{x}|$ và $d(a, z) \le |\bar{a} - \bar{z}|$. Vậy vế phải không lớn hơn $|\bar{a} - \bar{b}|^2$.
:::

Hai dây cung của @fig:chad-triangle cho thấy hiệu ứng này lớn đến mức nào.

::: figure fig:chad-triangle {fig=g8-chad-triangle width=1.0}
(a) Một tam giác trong $\mathbb{H}^2$ có các cạnh $d(x, y) = 3$, $d(x, z) = 2.8$ và $d(y, z) = 3.2$. Điểm $a$ là trung điểm của $xy$, và $b$ nằm ở $\frac{3}{5}$ đoạn đường từ $x$ đến $z$. Dây cung có $d(a, b) = 1.175$. (b) Tam giác so sánh, trong đó dây cung có độ dài $1.759$. Các tổng góc là $74.6°$ và $180°$.
:::

Phát biểu 2 chỉ nói về các khoảng cách, không nói về tensor hay đạo hàm. Vậy nó có nghĩa trong cả các không gian không phải là đa tạp, và mục cuối của chương này trở lại điều này. Trên mặt cầu, bất đẳng thức không đúng. Trong một tam giác có ba góc vuông, mọi cạnh đều là $\frac{\pi}{2}$. Khoảng cách từ một đỉnh đến trung điểm của cạnh đối là $\frac{\pi}{2}$, còn giá trị so sánh là $\frac{\sqrt{3}}{2} \cdot \frac{\pi}{2}$.

## Điểm gần nhất của một tập lồi

::: proposition prop:chad-projection (Phép chiếu)
Cho $C \subseteq H$ là một tập lồi đóng, khác rỗng. Mỗi $x \in H$ có đúng một điểm gần nhất $\pi_C(x)$ trong $C$. Với mọi $y \in C$,
$$ d(x, y)^2 \ge d(x, \pi_C(x))^2 + d(\pi_C(x), y)^2 , $$ {#eq:chad-projection}
và ánh xạ $\pi_C \colon H \to C$ là liên tục.
:::

::: proof
Các hình cầu đóng của $H$ là compact (@thm:hori-hopf-rinow), nên $x$ có một điểm gần nhất $q$ trong $C$. Cho $y \in C$, và cho $c$ là đường trắc địa từ $q$ đến $y$. Nó nằm trong $C$, nên theo @eq:chad-cat0,
$$ d(x, q)^2 \le d(x, c(t))^2 \le (1 - t) \, d(x, q)^2 + t \, d(x, y)^2 - t(1 - t) \, d(q, y)^2 . $$
Trừ đi $(1 - t) d(x, q)^2$, chia cho $t$, rồi cho $t \to 0$. Đây là @eq:chad-projection với $q$. Nếu $y$ cũng là một điểm gần nhất, thì bất đẳng thức này cho $d(q, y) = 0$.

Để chứng minh tính liên tục, cho $x_i \to x$ và $q_i = \pi_C(x_i)$. Khi đó $d(x_i, q_i) \le d(x_i, q)$, nên dãy $q_i$ bị chặn. Giới hạn $q'$ của một dãy con hội tụ nằm trong $C$ và thỏa mãn $d(x, q') \le d(x, q)$, nên $q' = q$. Do đó $q_i \to q$.
:::

Trên mặt cầu, tính duy nhất không đúng: mỗi điểm của xích đạo là một điểm gần nhất với cực bắc. Trong $H$, @exr:chad-projection cho một kết quả mạnh hơn: ánh xạ $\pi_C$ không làm tăng khoảng cách.

::: check chk:chad-thin
1. Chứng minh của phần 2 trong @thm:chad-cat0 dùng phát biểu 1 hai lần, ở những chỗ nào?
2. Những tam giác nào của $\mathbb{R}^n$ có dấu bằng trong phần 2 của @thm:chad-cat0?
3. Cho $C$ là ảnh của một đường trắc địa của $\mathbb{H}^2$. Góc tại $\pi_C(x)$ giữa $C$ và đường trắc địa đến $x \notin C$ là bao nhiêu?
:::
