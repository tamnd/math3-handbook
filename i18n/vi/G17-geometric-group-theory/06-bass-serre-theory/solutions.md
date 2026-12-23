---
title: "Lời giải"
source: content/G17-geometric-group-theory/06-bass-serre-theory/solutions.md
source_hash: "c00ebf66"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bsth-opening
1. Trước khi chia nhỏ, không có đỉnh nào được cố định, và phần tử sinh đảo cạnh này. Sau đó nó cố định đỉnh mới ở giữa và đổi chỗ hai nửa. Đồ thị thương là một cạnh.
2. Chỉ số của $H$ là $2$. Vậy $H \backslash T$ có $2$ đỉnh và $4$ cạnh, và hạng là $4 - 2 + 1 = 3$.
3. Không. Một phần tử $g$ cấp $3$ không đảo cạnh nào, vì nếu không thì $g = (g^2)^2$ sẽ cố định các đầu mút của cạnh này. Vậy một tác động tự do sẽ không đảo cạnh, và theo @thm:bsth-free, nhóm sẽ là tự do.
:::

::: answer chk:bsth-amalgam
1. Nhóm này là $B$. Đỉnh $B$ được nối với một đỉnh $bA$ cho mỗi lớp kề, và các đỉnh này có bậc $1$. Vậy cây là một hình sao có $[B : A]$ cạnh.
2. Các phần tử của nhóm liên hợp $s \langle u \rangle s^{-1} = \{ 1, sus, su^2s \}$.
3. Ta có $bab^{-1}a^{-1} = b \cdot a \cdot b^2z^{-1} \cdot az^{-1} = bab^2a \, z^{-2}$. Dạng chuẩn tắc là $(b, a, b^2, a; z^{-2})$.
:::

::: answer chk:bsth-hnn
1. Từ thứ nhất rút gọn, vì $a^2 \notin D = \langle a^3 \rangle$. Vậy nó khác $1$. Trong từ thứ hai, $ta^2t^{-1}$ là một chỗ kẹp, và nó được thay bằng $a^3$. Vậy từ này bằng $1$.
2. Tại mỗi đỉnh có một cạnh bắt đầu và một cạnh kết thúc. Vậy cây là một đường thẳng, $t$ di chuyển nó một bước, và $a$ cố định mọi điểm của nó.
3. Các nhóm $C$ và $D$ có chỉ số $2$ trong $B$. Vậy có hai cạnh bắt đầu và hai cạnh kết thúc tại mỗi đỉnh, và mọi đỉnh có bậc $4$.
:::

::: answer chk:bsth-graphs
1. Nhóm này là $\mathbb{Z}/2 * \mathbb{Z}/2 = D_\infty$, và mọi đỉnh có bậc $2$. Vậy cây là một đường thẳng.
2. Mọi chữ cái $t_e$ bằng $1$, và không có quan hệ nào khác. Vậy nhóm này là $G_{v_1} * G_{v_2} * G_{v_3}$.
3. Đó là tổng của mọi $[G_v : \alpha_e(G_e)]$ với các cạnh $e$ bắt đầu tại $v$ và của mọi $[G_v : \omega_e(G_e)]$ với các cạnh kết thúc tại $v$. Một khuyên tại $v$ cho hai số hạng.
:::

::: answer chk:bsth-structure
1. Đồ thị thương có một đỉnh và hai khuyên với các nhóm cạnh tầm thường. Vậy $G = G_v * F_2$.
2. Nhóm $H$ chỉ có phần tử chung $1$ với mỗi liên hợp của một nhân tử, nên $H$ là tự do. Gọi $T$ là cây trong chứng minh của @thm:bsth-kurosh. Chỉ số của $H$ là $2$. Vậy $H \backslash T$ có $6$ cạnh, $2$ đỉnh nằm trên tâm, và với mỗi nhân tử có thêm một đỉnh nữa, vì nhân tử này tác động bắc cầu lên hai lớp kề của $H$. Theo @eq:bsth-rank, hạng là $6 - 5 + 1 = 2$.
3. Không. Theo @thm:bsth-kurosh, một nhóm con như vậy là tích tự do của một nhóm tự do và các nhóm hữu hạn. Nhóm $\mathbb{Z}^2$ không xoắn, nên nó sẽ là tự do. Nhưng một nhóm tự do mà mọi phần tử giao hoán với nhau có hạng không quá $1$.
:::

::: answer chk:bsth-modular
1. Vectơ thứ ba là $(1, 0) + (2, 1) = (3, 1)$ hoặc $(2, 1) - (1, 0) = (1, 1)$, sai khác dấu.
2. Một nhóm tự do không xoắn, nên theo @cor:bsth-sl2-free, chỉ số của nó chia hết cho $12$ hoặc vô hạn.
3. Đó là $R^2 = (-SU)^2 = SUSU$.
:::

::: answer chk:bsth-stallings
1. Trên $\{ \pm I \} \cong \mathbb{Z}/2$. Nhóm trong câu hỏi chứa $F_2$ như một nhóm con có chỉ số hữu hạn, nên nó có vô số đầu.
2. Nhóm $\mathbb{Z}^2$ có một đầu (@prop:gend-product), nên theo @thm:bsth-stallings, nó không tách trên một nhóm hữu hạn. Nó là một mở rộng HNN của $\langle a \rangle \cong \mathbb{Z}$ với $C = D = \langle a \rangle$. Vậy nó tách trên $\mathbb{Z}$.
3. Nhóm hữu hạn mà $G$ tách trên đó tầm thường chỉ vì $G$ không xoắn. Nhóm $SL(2, \mathbb{Z})$ tách trên $\{ \pm I \}$. Nó không phải là tích tự do của hai nhóm không tầm thường, vì một tích như vậy có tâm tầm thường theo @exr:bsth-centre, nhưng $-I$ nằm trong tâm. Vậy @thm:bsth-kurosh không áp dụng được.
:::

::: answer chk:bsth-fa
1. Nhóm $\mathbb{Q}$ không hữu hạn sinh. Nhóm $\mathbb{Z}^2$ có một đồng cấu toàn ánh đến $\mathbb{Z}$. Nhóm $SL(2, \mathbb{Z})$ là một tích hỗn hợp (@thm:bsth-sl2), nên điều kiện 3 không đúng.
2. Trên đường thẳng được chia nhỏ của @ex:bsth-three, đặt $a(x) = -x$ và $b(x) = 1 - x$. Chúng cố định các đỉnh $0$ và $\frac12$, nên $k = 1$. Tích $ab$ là $x \mapsto x - 1$, một phép tịnh tiến đi $\ell = 2$ cạnh.
3. Trên đường tròn có ba đỉnh, lấy ba cạnh cùng với các đầu mút của chúng. Hai cạnh bất kỳ có một đỉnh chung, và không có đỉnh nào nằm trên cả ba cạnh.
:::

::: answer chk:bsth-computing
1. Từ đã có là $t^{-1}a^3$ khi chữ cái $t$ đến. Vì $3$ chia hết cho $3$, ta thay $t^{-1}a^3t$ bằng $a^2$. Cùng với $a^2$ tiếp theo, ta được $a^4$, rồi $a^4t^{-1}$. Đây là đầu ra.
2. Cùng một từ, vì mỗi phần tử chỉ có một dạng chuẩn tắc (@thm:bsth-amalgam-normal).
:::

## Bài tập

::: solution exr:bsth-circle
Có ba quỹ đạo các đỉnh, là các quỹ đạo của $0$, $1$ và $2$, và ba quỹ đạo các cạnh. Đồ thị thương là một đường tròn có ba đỉnh và ba cạnh. Tác động này là tự do, và @eq:bsth-rank cho hạng $3 - 3 + 1 = 1$, đúng như phải có với $\mathbb{Z}$.
:::

::: solution exr:bsth-five-letters
Ta có $u^5 = u^2$, $s^3 = s$, $u^{-2} = u$ và $u^3 = 1$. Vậy từ này là $su^2su \cdot s1s \cdot us = su^2s \cdot u \cdot us = su^2su^2s$, có năm chữ cái. Phần tử nghịch đảo là $su^{-2}su^{-2}s = susus$.
:::

::: solution exr:bsth-valences
Các bậc là các chỉ số $[\mathbb{Z}/4 : \mathbb{Z}/2] = 2$ và $[\mathbb{Z}/6 : \mathbb{Z}/2] = 3$. Cây của $A *_C B$ là một đường thẳng khi và chỉ khi mọi đỉnh có bậc $2$, tức là khi và chỉ khi $[A : C] = [B : C] = 2$.
:::

::: solution exr:bsth-fa-quotient
Cho $q \colon G \to Q$ là toàn ánh, và cho $Q$ tác động không đảo cạnh lên một cây. Khi đó $G$ tác động bởi $g \cdot x = q(g)x$, cũng không đảo cạnh. Vậy $G$ cố định một đỉnh, và $Q = q(G)$ cố định cùng đỉnh đó.
:::

::: solution exr:bsth-free-in-amalgam
Đặt $x = bab'^{-1}$ và $y = axa^{-1}$. Ta khẳng định rằng chúng là một cơ sở của một nhóm tự do.

Với $k \geq 1$, lũy thừa $x^k$ là tích
$$ b \, a \, (b'^{-1}b) \, a \, (b'^{-1}b) \cdots a \, b'^{-1} . $$
Vì $bC \neq b'C$, phần tử $b'^{-1}b$ không nằm trong $C$. Vậy đây là một tích rút gọn, và nó bắt đầu và kết thúc bằng một nhân tử thuộc $B \setminus C$. Nghịch đảo $x^{-k}$ của nó cũng là một tích rút gọn thuộc loại này. Bây giờ lấy một từ rút gọn khác rỗng theo $x$ và $y$. Nó là một tích luân phiên của các lũy thừa $x^k$ và $y^l = ax^la^{-1}$, với $k, l \neq 0$. Sau một $x^k$ là nhân tử $a$ hoặc là hết từ, và giữa hai lũy thừa của $x$ có $ax^la^{-1}$. Vậy ta được một tích rút gọn có độ dài dương, với các nhân tử $a^{\pm 1}$ thuộc $A \setminus C$. Theo @cor:bsth-amalgam-reduced, nó khác $1$.
:::

::: solution exr:bsth-centre
Cho $z$ nằm trong tâm và không nằm trong $C$. Viết $z = g_1 \cdots g_n$ thành một tích rút gọn. Do tính đối xứng, ta có thể giả sử $g_1 \in A \setminus C$.

- Giả sử $g_n \in A \setminus C$. Lấy $b \in B \setminus C$. Khi đó $bz$ là một tích rút gọn có độ dài $n + 1$ bắt đầu trong $B$, và $zb$ là một tích như vậy bắt đầu trong $A$. Theo @cor:bsth-amalgam-reduced, chúng khác nhau.
- Giả sử $g_n \in B \setminus C$. Khi đó $n \geq 2$. Lấy $a \in A \setminus C$. Tích $za$ rút gọn và có độ dài $n + 1$. Trong $az$, các nhân tử $a$ và $g_1$ nhập lại, nên $az$ là một tích rút gọn có độ dài $n$ hoặc $n - 1$. Vậy $az \neq za$.

Trong cả hai trường hợp, $z$ không nằm trong tâm, mâu thuẫn.
:::

::: solution exr:bsth-trefoil
Nhóm này là tích hỗn hợp của $\langle a \rangle$ và $\langle b \rangle$ trên $C = \langle z \rangle$ với $z = a^2 = b^3$ (@ex:bsth-normal-forms). Nhóm $C$ khác cả hai nhân tử, nên theo @exr:bsth-centre, tâm nằm trong $C$. Ngược lại, $z$ là một lũy thừa của $a$ và của $b$, nên nó giao hoán với cả hai phần tử sinh. Vậy tâm là $\langle z \rangle$. Nó vô hạn, vì $\langle a \rangle \cong \mathbb{Z}$ là một nhóm con của tích hỗn hợp.
:::

::: solution exr:bsth-hnn-torsion
Cho $g$ có cấp hữu hạn trong $G = A *_\varphi$. Trong số mọi từ biểu diễn các liên hợp của $g$, lấy một từ có số chữ cái ổn định $n$ nhỏ nhất. Giả sử $n \geq 1$. Sau khi lấy liên hợp thêm một lần nữa bởi một phần tử của $A$, từ này là
$$ w = t^{\varepsilon_1}g_1t^{\varepsilon_2}g_2 \cdots t^{\varepsilon_n}g_n . $$
Nó không có chỗ kẹp, vì nếu có thì ta có thể bỏ chỗ kẹp đó. Với một $k \geq 1$ nào đó, ta có $w^k = 1$ trong $G$. Theo @thm:bsth-britton, từ $ww \cdots w$ có một chỗ kẹp. Nó phải nằm ở nơi hai bản sao của $w$ gặp nhau, nên nó là $t^{\varepsilon_n}g_nt^{\varepsilon_1}$. Hai dấu trong một chỗ kẹp khác nhau, nên $n \geq 2$. Phần tử liên hợp
$$ t^{-\varepsilon_1}wt^{\varepsilon_1} = g_1t^{\varepsilon_2}g_2 \cdots t^{\varepsilon_n}g_nt^{\varepsilon_1} $$
có cùng số chữ cái ổn định $n$ và có một chỗ kẹp ở cuối. Sau khi ta bỏ chỗ kẹp này, còn lại $n - 2$ chữ cái ổn định. Điều này mâu thuẫn với cách chọn $w$. Vậy $n = 0$, và $g$ liên hợp với một phần tử của $A$.
:::

::: solution exr:bsth-bs-finite
Giả sử $|m| \neq 1$, $|n| \neq 1$ và $|m| \neq |n|$. Khi đó $m$ không phải là ước của $n$, hoặc $n$ không phải là ước của $m$. Quan hệ $ta^mt^{-1} = a^n$ cũng chính là $t^{-1}a^nt = a^m$, nên ta có thể đổi chỗ $m$ và $n$ nếu thay $t$ bằng $t^{-1}$. Vậy ta có thể giả sử $m$ không phải là ước của $n$. Gọi $d$ là ước chung lớn nhất của $m$ và $n$. Khi đó $m$ không phải là ước của $d$. Ta xét
$$ w = [ta^dt^{-1}, a] = ta^dt^{-1} \, a \, ta^{-d}t^{-1} \, a^{-1} . $$

*Ta có $w \neq 1$ trong $BS(m, n)$.* Ta có $a^{\pm d} \notin \langle a^m \rangle$, và $a \notin \langle a^n \rangle$ vì $|n| \neq 1$. Vậy từ này không có chỗ kẹp, và @thm:bsth-britton áp dụng được ở đây.

*Ta có $w = 1$ trong mỗi thương hữu hạn.* Ta cũng viết $a$ và $t$ cho các ảnh. Các phần tử $a^m$ và $a^n$ liên hợp với nhau, nên chúng có cùng cấp. Một nhóm cyclic hữu hạn chỉ có một nhóm con với mỗi cấp có thể có. Vậy $\langle a^m \rangle = \langle a^n \rangle$. Nhóm này chứa $a^d$, vì $d$ là một tổ hợp của $m$ và $n$. Vậy $a^d = a^{mj}$ với một $j$ nào đó, và $ta^dt^{-1} = a^{nj}$ giao hoán với $a$.

Vậy không có thương hữu hạn nào chứng tỏ rằng $w$ khác $1$, và nhóm này không hữu hạn thặng dư.
:::

::: solution exr:bsth-fa-amalgam
Nhóm $H$ tác động không đảo cạnh lên cây của $A *_C B$ (@thm:bsth-amalgam-tree). Vậy nó cố định một đỉnh $gA$ hoặc $gB$, và nó nằm trong nhóm con ổn định $gAg^{-1}$ hoặc $gBg^{-1}$.

Cho $f \colon SL(3, \mathbb{Z}) \to SL(2, \mathbb{Z})$ là một đồng cấu. Theo @thm:bsth-sl3 và @exr:bsth-fa-quotient, ảnh của nó có tính chất FA. Theo phần thứ nhất và @thm:bsth-sl2, ảnh này nằm trong một liên hợp của $\langle S \rangle$ hoặc $\langle U \rangle$. Vậy ảnh này giao hoán. Nhưng mỗi ma trận $e_{ij}$ là một hoán tử, nên $f(e_{ij}) = 1$. Chúng sinh ra $SL(3, \mathbb{Z})$, nên $f$ tầm thường.
:::

::: solution exr:bsth-area
Đặt $G = BS(1, 2) = \langle a, t \mid r \rangle$ với $r = tat^{-1}a^{-2}$, và đặt $w_n = [t^nat^{-n}, a]$. Các phần tử của vành nhóm $\mathbb{Z}[G]$ là các tổng hữu hạn $\sum k_g g$ với các số nguyên $k_g$, và nhóm nhân chúng từ cả hai phía.

*Sổ ghi.* Một từ $w$ theo $a$ và $t$ là một đường đi trong đồ thị Cayley bắt đầu tại $1$. Gọi $\alpha(w) \in \mathbb{Z}[G]$ là tổng gồm $+g$ cho mỗi lần đi theo chiều xuôi và $-g$ cho mỗi lần đi theo chiều ngược qua cạnh từ $g$ đến $ga$. Nếu các chữ cái trong từ triệt tiêu nhau, thì $\alpha(w)$ không thay đổi. Ta có $\alpha(vw) = \alpha(v) + v\alpha(w)$. Vậy $\alpha(uru^{-1}) = u\alpha(r)$, vì $uru^{-1}$ đi qua đường đi của $u$ theo chiều xuôi và theo chiều ngược. Đường đi của $r$ đi theo chiều xuôi qua cạnh tại $t$, rồi theo chiều ngược qua các cạnh tại $a$ và tại $1$. Vậy
$$ \alpha(r) = t - a - 1 . $$

*Sổ ghi nhận ra các đĩa.* Cho $w = \prod_{i=1}^N u_ir^{\varepsilon_i}u_i^{-1}$ trong nhóm tự do. Khi đó $\alpha(w) = c \, (t - a - 1)$ với $c = \sum_i \varepsilon_iu_i \in \mathbb{Z}[G]$. Với $c = \sum k_g g$, đặt $\|c\| = \sum |k_g|$. Vậy $\|c\| \leq N$. Ta khẳng định rằng $c$ chỉ phụ thuộc vào $\alpha(w)$. Nếu $c(t - a - 1) = c'(t - a - 1)$ và $c \neq c'$, thì gọi $h$ là độ cao lớn nhất của một phần tử trong $c - c'$. Ở đây *độ cao* của một phần tử của nhóm là tổng các số mũ của $t$. Trong $(c - c')(t - a - 1)$, chỉ các số hạng có $t$ mới có độ cao $h + 1$, và chúng không triệt tiêu nhau. Vậy tích này khác $0$, mâu thuẫn. Do đó $\operatorname{Area}(w) \geq \|c\|$ với phần tử duy nhất $c$ thỏa mãn $\alpha(w) = c(t - a - 1)$.

*Từ $v_n = t^nat^{-n}a^{-2^n}$.* Đường đi của nó cho $\alpha(v_n) = t^n - \sum_{i=0}^{2^n-1} a^i$. Với $0 \leq j < n$, đặt
$$ q_j = \sum_{i=0}^{2^{n-1-j}-1} a^{i2^{j+1}} , \qquad c_n = \sum_{j=0}^{n-1} q_jt^j . $$
Trong $G$ ta có $t^ja = a^{2^j}t^j$. Vậy $q_jt^j(a + 1) = q_j(1 + a^{2^j})t^j$. Với $j \geq 1$, biểu thức này là $q_{j-1}t^j$, và với $j = 0$, nó là $\sum_{i=0}^{2^n-1} a^i$. Trong tổng $c_n(t - a - 1) = \sum_j q_jt^{j+1} - \sum_j q_jt^j(a + 1)$, phần lớn các số hạng triệt tiêu nhau, và còn lại $q_{n-1}t^n = t^n$ và $-\sum_i a^i$. Vậy $c_n(t - a - 1) = \alpha(v_n)$. Số các số hạng là $\|c_n\| = \sum_{j=0}^{n-1} 2^{n-1-j} = 2^n - 1$.

*Cận dưới.* Trong nhóm tự do, $w_n = v_n \cdot av_n^{-1}a^{-1}$, vì $a^{-2^n}$ và $a^{2^n}$ triệt tiêu nhau quanh chữ cái $a$. Vậy $\alpha(w_n) = (1 - a)\alpha(v_n)$, và phần tử ứng với $w_n$ là $(1 - a)c_n$. Các số hạng của $c_n$ là các $a^kt^j$ với $k$ chẵn, và các số hạng của $ac_n$ có $k$ lẻ. Các phần tử $a^kt^j$ đôi một khác nhau. Vậy không có gì triệt tiêu nhau, và $\operatorname{Area}(w_n) \geq 2(2^n - 1)$.

*Cận trên.* Ta chứng minh $\operatorname{Area}(v_n) \leq 2^n - 1$ bằng quy nạp theo $n$. Với $n = 1$, ta có $v_1 = r$. Trong nhóm tự do, ta có
$$ v_n = \bigl( tv_{n-1}t^{-1} \bigr) \bigl( ta^{2^{n-1}}t^{-1}a^{-2^n} \bigr) . $$
Nhân tử thứ hai là $f_k = (tat^{-1})^k a^{-2k}$ với $k = 2^{n-1}$. Ta có $f_1 = r$ và $f_k = \bigl( tat^{-1} \, f_{k-1} \, ta^{-1}t^{-1} \bigr) r$, nên $f_k$ là một tích của $k$ liên hợp của $r$. Vậy diện tích của $v_n$ không quá $2^{n-1} - 1 + 2^{n-1} = 2^n - 1$, và $\operatorname{Area}(w_n) \leq 2(2^n - 1) = 2^{n+1} - 2$.
:::

::: solution exr:bsth-two-generators
Cho $C$ là một nhóm đếm được, và cho $c_1, c_2, \dots$ là một danh sách các phần tử của nó, có lặp lại nếu $C$ hữu hạn. Gọi $F$ là nhóm tự do với cơ sở $x, y$, và đặt $A = C * F$. Ta đặt
$$ u_n = x^nyx^{-n} \quad (n \geq 0) , \qquad v_0 = x , \qquad v_n = c_n \, y^nxy^{-n} \quad (n \geq 1) . $$

*Các $u_n$ là một cơ sở của một nhóm con tự do.* Lấy một từ rút gọn khác rỗng theo các $u_n$. Nó là $x^{n_1}y^{\pm 1}x^{-n_1}x^{n_2}y^{\pm 1}x^{-n_2} \cdots$. Giữa hai chữ cái $y^{\pm 1}$ là một lũy thừa của $x$. Nếu số mũ của nó bằng $0$, thì $n_i = n_{i+1}$, và hai dấu bằng nhau, vì từ này rút gọn. Vậy không có chữ cái $y^{\pm 1}$ nào bị khử, và từ này khác $1$.

*Các $v_n$ là một cơ sở của một nhóm con tự do.* Đồng cấu $A \to F$ tầm thường trên $C$ và là ánh xạ đồng nhất trên $F$ đưa $v_n$ đến $y^nxy^{-n}$. Theo bước thứ nhất, với $x$ và $y$ đổi chỗ cho nhau, các phần tử này là một cơ sở của một nhóm tự do. Một quan hệ giữa các $v_n$ sẽ cho cùng quan hệ đó giữa các ảnh của chúng. Vậy không có quan hệ nào.

Vậy $u_n \mapsto v_n$ xác định một đẳng cấu $\varphi$ giữa hai nhóm con. Đặt $G = A *_\varphi$, trong đó $tu_nt^{-1} = v_n$ với mọi $n$. Theo @thm:bsth-britton, nhóm $A$ là một nhóm con của $G$, nên $C$ cũng vậy.

*Các phần tử $y$ và $t$ sinh ra $G$.* Đặt $K = \langle y, t \rangle$. Với $n = 0$, ta được $x = tyt^{-1} \in K$. Vậy mọi $u_n$ nằm trong $K$, và mọi $v_n = tu_nt^{-1}$ cũng vậy. Do đó $c_n = v_n \cdot (y^nxy^{-n})^{-1} \in K$ với mỗi $n \geq 1$. Vậy $K$ chứa $C$, $x$, $y$ và $t$, và $K = G$.
:::

::: solution exr:bsth-random-matrices
Hàm `Factor` trong `examples/G17/trees` là @alg:bsth-sl2, và phép thử `TestLengths` thực hiện bài tập này. Với mỗi ma trận, nó chọn hai số ngẫu nhiên từ $1$ đến $10^6$ không có ước chung làm cột thứ nhất. Thuật toán Euclid mở rộng cho một cột thứ hai sao cho định thức bằng $1$. Sau đó phép thử viết ma trận thành một từ và nhân từ đó trở lại. Tất cả $200$ tích đều đúng.

Từ ngắn nhất có $64$ chữ cái, từ ở giữa danh sách đã sắp xếp có $114$, và từ dài nhất có $2131$. Mỗi ma trận $R$ và $L$ có hai chữ cái. Vậy độ dài vào khoảng hai lần tổng các thương trong thuật toán Euclid cho cột thứ nhất. Chỉ một thương lớn là đủ để có một từ dài, như trong $R^q$, từ này có $2q$ chữ cái.
:::

::: solution exr:bsth-lean-orders
Các ma trận này là các phần tử của `SpecialLinearGroup (Fin 2) ℤ`, và các đẳng thức giữa chúng có thể được quyết định bằng cách tính.

```lean
import Mathlib
open Matrix

def S : SpecialLinearGroup (Fin 2) ℤ := ⟨!![0, -1; 1, 0], by decide⟩
def U : SpecialLinearGroup (Fin 2) ℤ := ⟨!![0, -1; 1, 1], by decide⟩

theorem S_sq : S ^ 2 = -1 := by decide
theorem U_cube : U ^ 3 = -1 := by decide

theorem orderOf_S : orderOf S = 4 := by
  refine orderOf_eq_prime_pow (p := 2) (n := 1) ?_ ?_ <;> decide

theorem orderOf_U : orderOf U = 6 := by
  rw [orderOf_eq_iff (by norm_num)]
  refine ⟨by decide, fun m hm hm0 => ?_⟩
  interval_cases m <;> decide
```

Với $S$, bổ đề cần $S^2 \neq 1$ và $S^4 = 1$, vì $4$ là một lũy thừa của số nguyên tố $2$. Với $U$, ta kiểm tra $U^6 = 1$ và $U^m \neq 1$ với $0 < m < 6$.
:::
