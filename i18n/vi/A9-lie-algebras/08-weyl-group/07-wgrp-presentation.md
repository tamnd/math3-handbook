---
title: "Một phép trình bày"
source: content/A9-lie-algebras/08-weyl-group/07-wgrp-presentation.md
source_hash: "11ce29e2"
translator: agent
reviewed_by: ""
---

Các phép phản xạ đơn sinh ra $W$. Ta cần biết những hệ thức nào giữa chúng, để mọi hệ thức khác suy ra được?

## Hai phép phản xạ đơn

Với $i \neq j$ cho $m_{ij}$ là cấp của $s_is_j$ trong $W$, và cho $m_{ii} = 1$. Cấp của $s_js_i = (s_is_j)^{-1}$ cũng như thế, nên $m_{ij} = m_{ji}$. Ta tìm nó từ các số nguyên $\langle\alpha_i, \alpha_j\rangle$.

Cho $\theta$ là góc giữa $\alpha_i$ và $\alpha_j$. Cả hai phép phản xạ cố định mọi vectơ trực giao với $\alpha_i$ và $\alpha_j$. Trong mặt phẳng của $\alpha_i$ và $\alpha_j$ chúng là các phép phản xạ qua hai đường thẳng, và hai đường thẳng này cũng tạo góc $\theta$. Vậy $s_is_j$ là một phép quay của mặt phẳng này góc $2\theta$, theo một trong hai chiều. Theo @lem:rsys-obtuse góc này không nhọn. Theo @prop:rsys-pairs, $\langle\alpha_i, \alpha_j\rangle\langle\alpha_j, \alpha_i\rangle = 4\cos^2\theta$ là $0$, $1$, $2$ hoặc $3$. Điều này cho bảng sau.

| $\langle\alpha_i, \alpha_j\rangle\langle\alpha_j, \alpha_i\rangle$ | $\theta$ | $2\theta$ | $m_{ij}$ |
| --- | --- | --- | --- |
| $0$ | $90^\circ$ | $180^\circ$ | $2$ |
| $1$ | $120^\circ$ | $240^\circ$ | $3$ |
| $2$ | $135^\circ$ | $270^\circ$ | $4$ |
| $3$ | $150^\circ$ | $300^\circ$ | $6$ |

Với $m_{ij} = 2$ hai phép phản xạ giao hoán. Trong trường hợp tổng quát hệ thức $(s_is_j)^m = e$ với $m = m_{ij}$ nói rằng
$$ \underbrace{s_is_js_i\cdots}_{m \text{ chữ cái}} = \underbrace{s_js_is_j\cdots}_{m \text{ chữ cái}} . $$ {#eq:wgrp-braid}
Thật vậy $(s_is_j)^m$ là một từ luân phiên với $2m$ chữ cái. Nhân với các nghịch đảo của $m$ chữ cái cuối của nó, lần lượt từng cái một. Vì $s_i^2 = s_j^2 = e$, điều này cho vế phải của @eq:wgrp-braid. Phép tính không dùng hệ thức nào khác, nên nó đúng trong mọi nhóm được sinh bởi các phần tử với những hệ thức này.

Giá trị $m_{ij} = 6$ chỉ xuất hiện khi $\alpha_i$ và $\alpha_j$ là cơ sở nghiệm của một phần $G_2$ của $\Phi$. Để thấy điều này, cho $a$ và $b$ là các vectơ đơn vị dọc theo $\alpha_i$ và $\alpha_j$, với $(a, b) = -\tfrac12\sqrt3$. Giả sử một nghiệm đơn thứ ba không trực giao với cả hai. Ta có thể giả thiết rằng nó không trực giao với $\alpha_j$, và ta cho $c$ là vectơ đơn vị của nó. Khi đó $(b, c) \leq -\tfrac12$ và $(a, c) \leq 0$. Cho $v = \sqrt3a + 2b + c$. Khi đó $(v, v) = 8 + 4\sqrt3(a, b) + 4(b, c) + 2\sqrt3(a, c) \leq 8 - 6 - 2 = 0$, nên $v = 0$. Điều này không thể xảy ra, vì các nghiệm đơn độc lập. Cùng phép tính đó với $a$ và $b$ đổi chỗ cho nhau loại trừ một nghiệm đơn không trực giao với $\alpha_i$. Vậy mọi nghiệm đơn khác trực giao với $\alpha_i$ và $\alpha_j$. Nếu có nghiệm nào như vậy, thì theo chứng minh của @prop:rsys-irreducible-base $\Phi$ là một hợp trực giao, và một phần có cơ sở nghiệm $\alpha_i, \alpha_j$. Theo góc của nó phần này là $G_2$.

## Định lý

::: theorem thm:wgrp-presentation (Một phép trình bày của nhóm Weyl) {lean="none: Mathlib does not show that the Weyl group of a root system is a Coxeter group"}
Cho $s_1, \dots, s_\ell$ là các phép phản xạ đơn của một cơ sở nghiệm của $\Phi$. Khi đó $W$ có phép trình bày
$$ W \cong \langle x_1, \dots, x_\ell \mid (x_ix_j)^{m_{ij}} \text{ với } 1 \leq i \leq j \leq \ell \rangle , $$ {#eq:wgrp-presentation}
và $x_i$ tương ứng với $s_i$. Các số là $m_{ii} = 1$, và với $i \neq j$ số $m_{ij}$ là $2$, $3$, $4$ hoặc $6$ khi $\langle\alpha_i, \alpha_j\rangle\langle\alpha_j, \alpha_i\rangle$ là $0$, $1$, $2$ hoặc $3$.
:::

Cho $G$ là nhóm với phép trình bày này (@def:pres-presentation), và cũng viết $x_i$ cho các phần tử sinh của $G$. Từ quan hệ với $i = j$ là $x_i^2$, nên $x_i^{-1} = x_i$, và mọi phần tử của $G$ là tích của một từ theo các $x_i$. Với một từ $a = (i_1, \dots, i_k)$ cho $X(a) = x_{i_1}\cdots x_{i_k} \in G$. Các hệ thức đúng trong $W$ cho các $s_i$. Vậy theo định lý von Dyck (@thm:pres-dyck), vốn dựa trên @thm:pres-universal, có một đồng cấu $\varphi : G \to W$ với $\varphi(x_i) = s_i$. Nó là toàn ánh theo @thm:wgrp-generated. Ta phải chứng tỏ rằng nó là đơn ánh.

::: proof
*Bước 1. Nếu $a$ và $b$ là các từ ngắn nhất của cùng một phần tử của $W$, thì $X(a) = X(b)$.* Giả sử điều này sai. Chọn một phản ví dụ $a, b$ có số chữ cái $k$ nhỏ nhất có thể, và cho $w$ là tích. Khi đó $k \geq 1$. Hai từ ngắn nhất của $w$ có cùng chữ cái cuối thì có cùng $X$. Để thấy điều này, bỏ chữ cái cuối $i$. Phần còn lại là một cặp từ ngắn nhất của $ws_i$ với $k - 1$ chữ cái, và theo cách chọn $k$ các $X$ của chúng trùng nhau. Điều tương tự đúng cho hai từ ngắn nhất có cùng chữ cái đầu.

Cho $a = (i_1, \dots, i_k)$, và cho $j$ là chữ cái cuối của $b$. Ta chứng tỏ:
$$ a' = (i_2, \dots, i_k, j) \text{ là một từ ngắn nhất của } w, \text{ và } X(a') = X(b) \neq X(a) . $$ {#eq:wgrp-rotate}
Vì $j$ là chữ cái cuối của một từ ngắn nhất của $w$, ta có $\ell(ws_j) < \ell(w)$, nên $w\alpha_j$ âm. Theo phần 1 của @lem:wgrp-deletion, $ws_j$ là tích của $a$ sau khi bỏ đi một chữ cái. Thêm $j$ vào cuối: đây là một từ của $w$ với $k$ chữ cái, nên nó là một từ ngắn nhất. Nó có cùng chữ cái cuối với $b$, nên $X$ của nó là $X(b)$. Nếu chữ cái bị bỏ không phải là chữ cái đầu, thì từ mới sẽ có cùng chữ cái đầu với $a$, và $X$ của nó sẽ là $X(a)$. Điều này mâu thuẫn với $X(a) \neq X(b)$. Vậy chữ cái bị bỏ là $i_1$, và từ mới là $a'$.

Đặt $i = i_k$. Bây giờ $a', a$ cũng là một phản ví dụ với $k$ chữ cái, và chữ cái cuối của $a$ là $i$. Vậy ta có thể áp dụng @eq:wgrp-rotate cho nó và được $a'' = (i_3, \dots, i_k, j, i)$ với $X(a'') = X(a)$. Cặp tiếp theo là $a'', a'$, và nó cho $(i_4, \dots, i_k, j, i, j)$. Sau $k$ và $k + 1$ bước các chữ cái của $a$ không còn nữa. Ta có hai từ luân phiên theo $i$ và $j$ với $k$ chữ cái. Một từ kết thúc bằng $i$ và từ kia bằng $j$. Cả hai là từ ngắn nhất của $w$, và các $X$ của chúng khác nhau. Ở đây $i \neq j$, vì $a$ và $b$ không có cùng chữ cái cuối.

Hai từ luân phiên này có cùng tích trong $W$. Từ thứ nhất nối với từ thứ hai theo thứ tự ngược lại là một từ luân phiên với $2k$ chữ cái và với tích $e$. Vậy $(s_is_j)^k = e$, và $m_{ij}$ chia hết $k$. Nếu $k > m_{ij}$, thì $k \geq 2m_{ij}$, và mỗi từ luân phiên chứa $2m_{ij}$ chữ cái liền nhau với tích $e$. Vậy nó không phải là một từ ngắn nhất. Do đó $k = m_{ij}$. Khi đó hai từ này là hai vế của @eq:wgrp-braid, hoặc hai vế này theo thứ tự ngược lại. Theo các hệ thức của $G$ các $X$ của chúng trùng nhau, một mâu thuẫn.

*Bước 2. Với mọi từ $b$ có một từ ngắn nhất $a$ với cùng tích trong $W$ và $X(a) = X(b)$.* Ta quy nạp theo số chữ cái $k$. Với $k = 0$ lấy $a = b$. Cho $b = (b', i)$ với chữ cái cuối $i$. Theo giả thiết quy nạp có một từ ngắn nhất $a'$ với cùng tích $w'$ như $b'$ và $X(a') = X(b')$. Nếu $\ell(w's_i) = \ell(w') + 1$, thì $(a', i)$ là một từ ngắn nhất, và $X(a', i) = X(b)$. Nếu không thì cho $a$ là một từ ngắn nhất của $w's_i$. Nó có $\ell(w') - 1$ chữ cái. Vậy $(a, i)$ là một từ ngắn nhất của $w'$, và $X(a)x_i = X(a')$ theo bước 1. Do đó $X(b) = X(a')x_i = X(a)x_i^2 = X(a)$.

*Bước 3.* Cho $g = X(b)$ thuộc hạt nhân của $\varphi$. Khi đó từ $b$ có tích $e$ trong $W$. Từ ngắn nhất duy nhất của $e$ là từ rỗng. Theo bước 2, $g = X(b)$ là tích rỗng $e$. Vậy $\varphi$ là đơn ánh.
:::

Chứng minh chỉ dùng hệ nghiệm ở một chỗ: tính chất trao đổi. Bước 2 cũng chứng tỏ rằng mọi từ có thể được rút ngắn chỉ bằng các hệ thức và không cần gì khác.

## Các ví dụ

::: example ex:wgrp-rotate (Bước 1 trên hai cặp từ)
Ta theo dõi nước đi đầu của bước 1, dẫn từ $a$ và $b$ đến một từ mới.

Trong $A_2$ lấy $a = (1, 2, 1)$ và $b = (2, 1, 2)$, nên $j = 2$. Khi đó $ws_2 = s_1s_2s_1s_2 = s_2s_1$ là tích của $a$ sau khi bỏ chữ cái đầu. Ta thêm $2$ vào cuối và được $a' = (2, 1, 2)$, dạng của @eq:wgrp-rotate. Cả hai từ đã là luân phiên với $k = m_{12} = 3$ chữ cái. Vậy các $X$ của chúng trùng nhau theo hệ thức $x_1x_2x_1 = x_2x_1x_2$.

Trong $A_3$ lấy $a = (2, 1, 3)$ và $b = (2, 3, 1)$, nên $j = 1$. Khi đó $ws_1 = s_2s_1s_3s_1 = s_2s_3$ là tích của $a$ sau khi bỏ chữ cái thứ hai. Ta thêm $1$ vào cuối và được từ $(2, 3, 1)$. Nó có cùng chữ cái đầu với $a$ và cùng chữ cái cuối với $b$. Với các từ ngắn hơn bước 1 đúng, nên $X$ của nó bằng cả $X(a)$ và $X(b)$. Đây là trường hợp mà chứng minh loại trừ cho một phản ví dụ. Trong cặp này một hệ thức là đủ: $x_1x_3 = x_3x_1$.
:::

::: example ex:wgrp-presentation-a2 ($A_2$ và mặt phẳng)
Với $A_2$ phép trình bày là $\langle x_1, x_2 \mid x_1^2, x_2^2, (x_1x_2)^3\rangle$. Với $r = x_1x_2$ và $s = x_2$ nó trở thành phép trình bày $\langle r, s \mid r^3, s^2, (sr)^2\rangle$ của nhóm nhị diện trong @prop:pres-dihedral. Ở đây $x_1 = rs$, và $x_1^2 = (rs)^2$ liên hợp với $(sr)^2$. Trong @fig:wgrp-cayley-a2 hệ thức $(x_1x_2)^3$ là một vòng quanh hình lục giác. Với $B_2$ và $G_2$ số mũ $3$ trở thành $4$ và $6$, và ta được các nhóm nhị diện cấp $8$ và $12$ (@exr:pres-two-reflections).
:::

::: example ex:wgrp-presentation-an (Nhóm đối xứng)
Với $A_n$ các hệ thức là $x_i^2$, $(x_ix_{i+1})^3$, và $(x_ix_j)^2$ với $j \geq i + 2$. Theo định lý đây là một phép trình bày của $S_{n+1}$, trong đó $x_i$ là phép đổi chỗ hai số kề nhau $i$ và $i + 1$. Loại hệ thức thứ hai nói rằng $x_ix_{i+1}x_i = x_{i+1}x_ix_{i+1}$, và loại thứ ba nói rằng các phép đổi chỗ ở xa nhau thì giao hoán.
:::

Một phép trình bày làm cho việc định nghĩa đồng cấu trở nên dễ dàng. Một ánh xạ từ các phần tử sinh $s_i$ đến một nhóm $H$ mở rộng được thành một đồng cấu $W \to H$ khi và chỉ khi các ảnh thỏa mãn các hệ thức (@thm:pres-dyck). Chẳng hạn, lấy $H = \{1, -1\}$ và gửi mọi $s_i$ đến $-1$. Mọi số mũ $m_{ij}$ xuất hiện với một số chẵn chữ cái, nên các hệ thức đúng. Đồng cấu này là $w \mapsto (-1)^{\ell(w)} = \det w$.

Các nhóm với một phép trình bày có dạng này có nghĩa với mọi số $m_{ij} \geq 2$ thỏa mãn $m_{ij} = m_{ji}$, và một số hệ thức cũng có thể vắng mặt. Chúng không nhất thiết hữu hạn, và nói chung chúng không có hệ nghiệm theo nghĩa của ta. Tập về lý thuyết nhóm hình học, G25, nghiên cứu chúng. Trong các nhóm được sinh bởi các phần tử cấp $2$, tính chất trao đổi đặc trưng cho chúng.

::: check chk:wgrp-presentation
1. Viết ra mọi $m_{ij}$ cho $B_3$ và cho $D_4$.
2. Có những đồng cấu $W(B_2) \to \{1, -1\}$ nào? Có những đồng cấu nào với $A_2$?
3. Dùng các hệ thức của $S_4$ để rút ngắn từ $x_1x_3x_2x_3x_2$.
:::
