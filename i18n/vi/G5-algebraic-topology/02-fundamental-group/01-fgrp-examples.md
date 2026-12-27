---
title: "Các vòng trên xuyến"
source: content/G5-algebraic-topology/02-fundamental-group/01-fgrp-examples.md
source_hash: "06febf2c"
translator: agent
reviewed_by: ""
---

Trên xuyến của @fig:fgrp-opening, vòng nhỏ $c$ co lại về điểm gốc của nó, còn đường kinh tuyến $a$ và đường vĩ tuyến $b$ dường như không co lại được. Chương 1 không chứng minh được điều này. Mỗi vòng là một ánh xạ đi từ một khoảng co rút được, nên như các ánh xạ của $[0, 1]$, cả ba đều đồng luân với một ánh xạ hằng. Phép biến dạng mà ta muốn phải giữ hai đầu của vòng tại điểm gốc. Mục này nhắc lại các đường đi và các vòng, và chỉ ra vì sao hai đầu phải giữ cố định.

## Đường đi và vòng

Như trong Chương 1, một ánh xạ là một hàm liên tục, và $I = [0, 1]$. Một *đường đi* trong một không gian $X$ là một ánh xạ $f \colon I \to X$. Nó đi từ $f(0)$ tới $f(1)$. N3 định nghĩa các đường đi trong không gian mêtric (@def:mcon-path), và G1 dùng cùng định nghĩa đó cho các không gian: $X$ liên thông đường khi mỗi hai điểm được nối với nhau bởi một đường đi (@def:tcon-path-connected).

::: definition def:fgrp-loop (Vòng tại một điểm)
Cho $x_0 \in X$. Một **vòng tại một điểm** $x_0$ là một đường đi $f \colon I \to X$ với $f(0) = f(1) = x_0$. Điểm $x_0$ là điểm gốc của vòng. Vòng hằng $c_{x_0}$ nhận giá trị $x_0$ tại mỗi $s \in I$.
:::

::: lean def:fgrp-loop
:::

Một vòng tại $x_0$ cũng chính là một ánh xạ đi từ đường tròn. Ánh xạ thương $\omega_1 \colon I \to S^1$, $\omega_1(s) = (\cos 2\pi s, \sin 2\pi s)$, dán $0$ với $1$ và cảm sinh một phép đồng phôi $I/\{0 \sim 1\} \cong S^1$ (@prop:spq-circle). Một vòng $f$ có $f(0) = f(1)$, nên theo @thm:spq-quotient-universal có đúng một ánh xạ $\hat{f} \colon S^1 \to X$ với $\hat{f} \circ \omega_1 = f$, và $\hat{f}(1, 0) = x_0$. Ngược lại, mỗi ánh xạ $g \colon S^1 \to X$ với $g(1, 0) = x_0$ cho vòng $g \circ \omega_1$.

::: example ex:fgrp-circle-loops (Các vòng trong đường tròn)
Với mỗi số nguyên $n$ đặt
$$ \omega_n(s) = (\cos 2\pi n s, \sin 2\pi n s) \qquad (s \in I) . $$ {#eq:fgrp-omega}
Nó là một vòng trong $S^1$ tại $(1, 0)$. Với $n > 0$ nó đi $n$ lần quanh đường tròn ngược chiều kim đồng hồ, với $n < 0$ nó đi $|n|$ lần theo chiều kim đồng hồ, và $\omega_0$ là vòng hằng. Nếu ta xem $\mathbb{R}^2$ là $\mathbb{C}$, thì $\omega_n(s) = e^{2\pi i n s} = \omega_1(s)^n$. Mục 2.5 chứng minh rằng không có hai vòng nào trong số này biến dạng được thành nhau với điểm gốc cố định.
:::

::: example ex:fgrp-torus-loops (Các vòng trên xuyến)
Theo G1, xuyến $T^2$, tức hình vuông với từ $a b a^{-1} b^{-1}$, đồng phôi với $S^1 \times S^1$ (@prop:spq-circle và đoạn văn sau nó). Lấy điểm gốc $x_0 = ((1, 0), (1, 0))$. Các vòng
$$ a(s) = (\omega_1(s), (1, 0)) , \qquad b(s) = ((1, 0), \omega_1(s)) $$
liên tục theo @thm:spq-product-universal. Trong hình vuông, $a$ chạy dọc cạnh dưới và $b$ chạy dọc cạnh trái, và mỗi góc của hình vuông là $x_0$. Với các số nguyên $m$ và $n$, vòng $s \mapsto (\omega_m(s), \omega_n(s))$ đi $m$ lần quanh thừa số thứ nhất và $n$ lần quanh thừa số thứ hai. Trong hình vuông nó là đoạn thẳng từ $(0, 0)$ tới $(m, n)$, đọc theo modulo $1$ ở mỗi tọa độ.
:::

Chai Klein $K$ của Chương 1 là hình vuông với từ $a b a b^{-1}$ (@sec:htpy-examples). Hình vuông của nó chỉ khác hình vuông của xuyến ở hướng của một cạnh $a$. Cả bốn góc lại trở thành một điểm, và hai chữ cái cho hai vòng $a$ và $b$ tại điểm đó. Chương 3 tính nhóm của $K$. Ở đó từ này cho hệ thức $a b a b^{-1} = 1$, tức là $b^{-1} a b = a^{-1}$. Chương 3 chứng minh rằng $a$ và $b$ không giao hoán, nên $K$ và $T^2$ có các nhóm khác nhau.

Trái lại, trên mặt cầu $S^2$, một vòng tại cực bắc hẳn phải co lại được về cực qua mặt cầu, như một sợi dây chun trượt khỏi một quả bóng. Mục 2.6 chứng minh điều này khi vòng tránh một điểm. Trường hợp tổng quát cần cẩn thận, vì một vòng có thể đi qua mọi điểm của $S^2$.

## Vì sao hai đầu giữ cố định

Cho $f$ là một đường đi từ $x_0$ tới $x_1$. Công thức
$$ H(s, t) = f((1 - t) s) $$
là một đồng luân từ $f$ tới đường đi hằng tại $x_0$. Nó liên tục, vì nó là hợp của $f$ với một ánh xạ liên tục $I \times I \to I$. Tại thời điểm $t$, đường đi là $f$ trên $[0, 1 - t]$, chạy với tốc độ $1 - t$. Vậy như các ánh xạ $I \to X$, mọi đường đi trong $X$ xuất phát từ $x_0$ đều đồng luân với nhau, và quan hệ $\simeq$ của Chương 1 không thấy gì về các vòng trên xuyến. Đồng luân $H$ dời điểm cuối dọc theo $f$ về lại $x_0$. Nếu ta cấm điều này và giữ cả hai đầu cố định với mọi $t$, thì câu hỏi của @fig:fgrp-opening trở thành một câu hỏi thực sự.

Việc cố định hai đầu còn có một công dụng thứ hai. Hai vòng tại $x_0$ có thể được chạy nối tiếp nhau, và kết quả lại là một vòng tại $x_0$. Mục 2.2 biến điều này thành một phép nhân, và Mục 2.3 chứng minh rằng các lớp vòng tạo thành một nhóm với phép nhân đó.

Ta cũng có thể cho điểm gốc di chuyển, và biến dạng một vòng như một ánh xạ $S^1 \to X$, bằng đồng luân của Chương 1. Quan hệ này thô hơn. Mục 2.4 chứng minh rằng nó chỉ thay đổi lớp của một vòng bởi một phép liên hợp trong nhóm (@thm:fgrp-homotopy-invariance). Trên xuyến nhóm là abel, nên ở đó hai quan hệ trùng nhau, và đường kinh tuyến không co lại được ngay cả khi điểm gốc của nó được phép di chuyển.

::: check chk:fgrp-examples
1. Hãy viết vòng $\omega_3$ của @eq:fgrp-omega dưới dạng một lũy thừa của $\omega_1$ trong $\mathbb{C}$. Vòng $\omega_{-2}$ đi qua điểm $(-1, 0)$ bao nhiêu lần?
2. Cho $f$ là một vòng tại $x_0$. Đồng luân $H(s, t) = f((1 - t) s)$ có phải là một đồng luân của các vòng tại $x_0$ không, tức là có $H(1, t) = x_0$ với mọi $t$ không?
3. Trong hình vuông của xuyến, vòng nào của @ex:fgrp-torus-loops là đường chéo từ $(0, 0)$ tới $(1, 1)$?
:::
