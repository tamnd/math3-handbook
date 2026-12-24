---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/04-character-tables/solutions.md
source_hash: "26c0b0b4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ctab-opening
1. $\frac{1}{24}(1 \cdot 2 \cdot 3 + 6 \cdot 0 \cdot 1 + 3 \cdot 2 \cdot (-1) + 8 \cdot (-1) \cdot 0 + 6 \cdot 0 \cdot (-1)) = \frac{1}{24}(6 - 6) = 0$.
2. $\chi_2$ bằng $0$ tại hai lớp mà ở đó $\operatorname{sgn}$ bằng $-1$, và $\operatorname{sgn}$ bằng $1$ ở các lớp còn lại. Vậy tích này bằng $\chi_2$ tại mỗi lớp.
3. Các hàng $1$, $\operatorname{sgn}$ và $\chi_2$, với các giá trị $1, 1, 2$. Các hàng $\chi_3$ và $\chi_3'$ nhận giá trị $-1$ tại đó.
:::

::: answer chk:ctab-columns
1. $1 + 1 + 0 + 1 + 1 = 4$. Tâm hóa tử chứa $\langle (1\ 2\ 3\ 4) \rangle$, nhóm này có $4$ phần tử, nên tâm hóa tử chính là nhóm cyclic này.
2. Cột đầu tiên cho $|G| = \sum_\chi \chi(1)^2$, và có $r$ số hạng, mỗi số hạng ít nhất bằng $1$. Mọi bậc đều bằng $1$ khi và chỉ khi $|G| = r$, tức là khi mỗi lớp có đúng một phần tử, tức là khi $G$ abel.
3. Năm bình phương có tổng bằng $8$, trong đó có bậc tầm thường $1$. Nhóm không abel, vì nếu abel thì nó có $8$ lớp. Vậy không phải mọi bậc đều bằng $1$, và lựa chọn duy nhất là $1, 1, 1, 1, 2$.
:::

::: answer chk:ctab-kernels
1. $\operatorname{sgn} \cdot \chi_2 = \chi_2$, nên hạt nhân là $V_4$.
2. Các hàng có hạt nhân chứa $V_4$: $1$, $\operatorname{sgn}$ và $\chi_2$. Chúng cho bảng của $S_3$.
3. Cho $\rho$ trung thành và bất khả quy. Mỗi $g \in Z(G)$ tác động như một vô hướng $c(g)$ theo @cor:rgal-center-scalar, và $g \mapsto c(g)$ là một đồng cấu $Z(G) \to \mathbb{C}^\times$. Nó đơn ánh vì $\rho$ trung thành. Một nhóm con hữu hạn của $\mathbb{C}^\times$ là nhóm cyclic, nên $Z(G)$ là nhóm cyclic.
:::

::: answer chk:ctab-small
1. Với $n = 8$ có $8/2 + 3 = 7$ lớp, bốn đặc trưng tuyến tính, và $\psi_1, \psi_2, \psi_3$ bậc $2$. Thật vậy, $4 + 3 \cdot 4 = 16$.
2. Với $g = (u, v)$, trong đó $u$ có cấp $2$ và $v$ có cấp $3$, các đặc trưng $\lambda \times \mu$ của @prop:ctab-direct-product gửi $g$ tới một căn bậc sáu của đơn vị, và sáu lựa chọn cho sáu căn bậc sáu. Vậy chúng là các đặc trưng $\chi_j$ với $\zeta = e^{2\pi i/6}$, theo một thứ tự nào đó.
3. Các $3$-chu trình. Cột của $(1\ 2\ 3)$ là $1, \omega, \omega^2, 0$, không thực. Các cột khác là thực, và phần tử đơn vị cùng các tích của hai phép chuyển vị là nghịch đảo của chính chúng.
:::

::: answer chk:ctab-a5
1. $\frac{1}{60}(9 + 15 + 0 + 12\varphi(1 - \varphi) + 12(1 - \varphi)\varphi)$. Vì $\varphi(1 - \varphi) = \varphi - \varphi^2 = -1$, biểu thức này bằng $\frac{1}{60}(24 - 24) = 0$.
2. $1 + \varphi^2 + (1 - \varphi)^2 + 1 + 0 = 1 + 3 + 1 = 5$. Tâm hóa tử là $\langle (1\ 2\ 3\ 4\ 5) \rangle$.
3. $A_4$ là nhóm con ổn định của $5$. Các lớp $1$, $(1\ 2\ 3)$, $(1\ 2)(3\ 4)$, $(1\ 3\ 2)$ của nó nằm trong các lớp của $A_5$ có các giá trị $3, 0, -1, 0$. Đây là $\psi$.
:::

::: answer chk:ctab-class-algebra
1. Tổng của $\chi(t)^2\overline{\chi(1)}/\chi(1)$ trên ba hàng là $1 + 1 + 0 = 2$, nên $a_{tt1} = \frac{9}{6} \cdot 2 = 3$. Thật vậy, $xy = 1$ với các phép chuyển vị nghĩa là $y = x$, và có ba lựa chọn.
2. Tích của hai phép chuyển vị là hoán vị chẵn, còn $(1\ 2\ 3\ 4)$ là hoán vị lẻ. Công thức cũng cho $0$.
3. $A_4$ có $4$ lớp, nên có $4 \cdot 12 = 48$ cặp.
:::

::: answer chk:ctab-dixon
1. Phần 2 của danh sách trong Mục 4.7: $(M_iw^\chi)_j = w^\chi_iw^\chi_j$. Vậy $M_iw^\chi = w^\chi_iw^\chi$.
2. Cấp của các phần tử là $1, 2, 3, 5$, nên $e = 30$. Khi đó $31 \equiv 1 \pmod{30}$, $31$ là số nguyên tố, và $31^2 = 961 > 240$.
3. $s = 1 + \frac{4}{6} + \frac{1}{3} + 0 + \frac{4}{6} = \frac{8}{3}$, nên $\chi(1)^2 = 24 \cdot \frac{3}{8} = 9$ và $\chi(1) = 3$. Hàng này là $3, 1, -1, 0, -1$, chính là $\chi_3$.
:::

::: answer chk:ctab-limits
1. Hai, là các hàng bậc $1$. Vậy $|G : G'| = 2$, và $|G'| = 24$. Thực ra $G' = \mathrm{SL}_2(\mathbb{F}_3)$.
2. $1 \subset V_4 \subset A_4$, với các nhân tử có cấp $4$ và $3$.
3. Không. $D_4$ có $2$ phần tử cấp $4$ còn $Q_8$ có $6$, và hai bảng bằng nhau.
:::

## Bài tập

::: solution exr:ctab-klein
Đặt $C_2 \times C_2 = \{1, a, b, ab\}$. Các đặc trưng của $C_2$ là $1$ và $\varepsilon$ với $\varepsilon(\text{generator}) = -1$, nên các tích cho bảng sau.

| | $1$ | $a$ | $b$ | $ab$ |
|---|---|---|---|---|
| $1 \times 1$ | $1$ | $1$ | $1$ | $1$ |
| $\varepsilon \times 1$ | $1$ | $-1$ | $1$ | $-1$ |
| $1 \times \varepsilon$ | $1$ | $1$ | $-1$ | $-1$ |
| $\varepsilon \times \varepsilon$ | $1$ | $-1$ | $-1$ | $1$ |

Mỗi lớp có một phần tử. Hai hàng khác nhau trùng nhau ở hai chỗ và khác nhau ở hai chỗ, nên tích trong của chúng là $\frac{1}{4}(1 + 1 - 1 - 1) = 0$, và mỗi hàng có chuẩn $1$. Điều tương tự đúng cho các cột, và mỗi cột có tổng bình phương $4 = |C_G(g)|$. Các hạt nhân là $G$, $\{1, b\}$, $\{1, a\}$ và $\{1, ab\}$. Giao của chúng thêm vào $1$. Vậy các nhóm con chuẩn tắc là $1$, ba nhóm con cấp $2$ và $G$. Đây là mọi nhóm con, đúng như mong đợi với một nhóm abel.
:::

::: solution exr:ctab-centralizers
Với $D_5$, với $\varphi^2 = \varphi + 1$ và $(\varphi - 1)^2 = 2 - \varphi$: cột của $1$ cho $1 + 1 + 4 + 4 = 10$. Cột của $r$ cho $1 + 1 + (2 - \varphi) + (\varphi + 1) = 5$, và cột của $r^2$ cũng vậy. Cột của $s$ cho $1 + 1 = 2$. Các cỡ của lớp là $10/10, 10/5, 10/5, 10/2 = 1, 2, 2, 5$.

Với $A_4$: cột của $1$ cho $1 + 1 + 1 + 9 = 12$. Các cột của $(1\ 2\ 3)$ và $(1\ 3\ 2)$ cho $1 + |\omega|^2 + |\omega^2|^2 + 0 = 3$. Cột của $(1\ 2)(3\ 4)$ cho $1 + 1 + 1 + 1 = 4$. Theo thứ tự cột $1, (1\ 2\ 3), (1\ 2)(3\ 4), (1\ 3\ 2)$ của @fig:ctab-a4, các cỡ của lớp là $1, 4, 3, 4$.
:::

::: solution exr:ctab-s3-last-row
Bậc là $\psi(1)$ với $\psi(1)^2 = 6 - 1 - 1$, nên $\psi(1) = 2$. Tại một phép chuyển vị $t$, $\psi(t) = -\frac{1}{2}(1 \cdot 1 + 1 \cdot (-1)) = 0$. Tại một $3$-chu trình $c$, $\psi(c) = -\frac{1}{2}(1 + 1) = -1$. Vậy hàng cuối là $2, 0, -1$.
:::

::: solution exr:ctab-a4-kernels
Hàng $1$ có hạt nhân $A_4$. Các hàng $\chi_2$ và $\chi_3$ chỉ nhận giá trị $1$ tại $1$ và tại $(1\ 2)(3\ 4)$, vì $\omega \ne 1$. Vậy hạt nhân của chúng là $V_4$. Hàng $\psi = 3, 0, -1, 0$ chỉ nhận giá trị $3$ tại $1$, nên nó trung thành. Các giao cho $A_4$, $V_4$ và $1$, và đây là mọi nhóm con chuẩn tắc. Các đặc trưng tuyến tính là $1, \chi_2, \chi_3$, nên $A_4' = V_4$ với chỉ số $3$. Hàng $\psi$ có $|\psi(g)| = 3$ chỉ tại $g = 1$, nên $Z(A_4) = 1$ theo @prop:ctab-centre.
:::

::: solution exr:ctab-column-proof
1. $\langle \delta_C, \chi \rangle = \frac{1}{|G|}\sum_{x \in C}\overline{\chi(x)} = |C|\,\overline{\chi(h)}/|G|$.
2. Các đặc trưng bất khả quy là một cơ sở trực chuẩn của các hàm lớp, nên $\delta_C = \sum_\chi \langle \delta_C, \chi \rangle\chi$. Tại $g$, điều này cho
$$ \delta_C(g) = \frac{|C|}{|G|}\sum_\chi \overline{\chi(h)}\chi(g) . $$
Vậy $\sum_\chi \chi(g)\overline{\chi(h)}$ bằng $|G|/|C| = |C_G(h)|$ nếu $g \in C$, và bằng $0$ trong trường hợp còn lại. Nếu $g \in C$ thì $|C_G(h)| = |C_G(g)|$.
:::

::: solution exr:ctab-kernel-proof
1. Theo phần 4 của @prop:chor-basic, $|\chi(g)| = \chi(1)$ khi và chỉ khi $\rho(g)$ là một vô hướng. Tập các $g$ có $\rho(g)$ vô hướng đóng với phép nhân và phép lấy nghịch đảo, và nó đóng với phép liên hợp, vì $\rho(hgh^{-1}) = \rho(h)cI\rho(h)^{-1} = cI$. Nó chứa $\ker\chi = \ker\rho$, nơi vô hướng bằng $1$.
2. Viết $\rho(g) = c(g)I$ với $g \in Z(\chi)$. Khi đó $c: Z(\chi) \to \mathbb{C}^\times$ là một đồng cấu có hạt nhân $\ker\chi$. Vậy $Z(\chi)/\ker\chi$ đẳng cấu với một nhóm con hữu hạn của $\mathbb{C}^\times$, là nhóm cyclic.
3. Với $D_4$, $\psi = 2, -2, 0, 0, 0$, nên $Z(\psi) = \{1, r^2\}$ và $\ker\psi = 1$. Với $A_4$, $\psi = 3, 0, -1, 0$, nên $Z(\psi) = \ker\psi = 1$.
:::

::: solution exr:ctab-direct-product-proof
Như trong chứng minh của @prop:ctab-direct-product, $\chi \times \psi$ là đặc trưng của $V \otimes W$, và tích trong tách thành $\langle \chi, \chi' \rangle\langle \psi, \psi' \rangle$. Vậy các $\chi \times \psi$ trực chuẩn, do đó bất khả quy và đôi một phân biệt. Bậc của chúng thỏa mãn
$$ \sum_{\chi, \psi}(\chi(1)\psi(1))^2 = \Big(\sum_\chi \chi(1)^2\Big)\Big(\sum_\psi \psi(1)^2\Big) = |G||H| . $$
Theo @cor:chor-sum-squares, bình phương các bậc của mọi đặc trưng bất khả quy của $G \times H$ có tổng bằng $|G||H|$. Một đặc trưng bất khả quy khác sẽ thêm vào một bình phương dương, nên không có đặc trưng nào như vậy.

Với $C_2 \times S_3$, các bậc là $1, 1, 2$ lặp lại hai lần, tức là $1, 1, 1, 1, 2, 2$. Với $S_3 \times S_3$, chúng là các tích của $1, 1, 2$ với $1, 1, 2$: $1, 1, 1, 1, 2, 2, 2, 2, 4$, và $4 + 16 + 16 = 36$.
:::

::: solution exr:ctab-d5
1. Với các cỡ $1, 2, 2, 5$: $\langle \psi_1, \psi_1 \rangle = \frac{1}{10}(4 + 2(2 - \varphi) + 2(\varphi + 1)) = \frac{1}{10} \cdot 10 = 1$, và với $\psi_2$ cũng vậy. Ngoài ra $\langle \psi_1, \psi_2 \rangle = \frac{1}{10}(4 + 2(\varphi - 1)(-\varphi) + 2(-\varphi)(\varphi - 1)) = \frac{1}{10}(4 - 4(\varphi^2 - \varphi)) = 0$.
2. $\psi_1^2 = 4, 2 - \varphi, \varphi + 1, 0$. Tổng $\chi_1 + \chi_2 + \psi_2$ bằng $1 + 1 + 2 = 4$ tại $1$, bằng $2 - \varphi$ tại $r$, bằng $1 + 1 + \varphi - 1 = \varphi + 1$ tại $r^2$, và bằng $1 - 1 + 0 = 0$ tại $s$.
3. Các hạt nhân là $D_5$ với $\chi_1$, $\langle r \rangle$ với $\chi_2$, và $1$ với $\psi_1$ và $\psi_2$, vì $\varphi - 1 \ne 2$ và $-\varphi \ne 2$. Vậy các nhóm con chuẩn tắc là $1$, $\langle r \rangle$ và $D_5$.
:::

::: solution exr:ctab-commuting-proof
1. Với tác động bằng phép liên hợp, các điểm bất động của $g$ là $C_G(g)$, và các quỹ đạo là các lớp. Bổ đề Burnside cho $k = \frac{1}{|G|}\sum_g |C_G(g)|$. Tổng này đếm các cặp $(g, x)$ với $gx = xg$, nên nó bằng $k|G|$.
2. Nếu $G/Z(G) = \langle xZ(G) \rangle$ thì mọi phần tử có dạng $x^az$ với $z$ thuộc tâm, và hai phần tử như vậy giao hoán với nhau. Khi đó $G$ sẽ abel. Do đó $G/Z(G)$ không cyclic. Tâm cho $|Z(G)|$ lớp cỡ $1$. Mọi lớp khác có cỡ ít nhất $2$, nên có nhiều nhất $(|G| - |Z(G)|)/2$ lớp như vậy, và $k \le (|G| + |Z(G)|)/2$.
3. Một nhóm cấp $1$, $2$ hoặc $3$ là nhóm cyclic, nên $|G/Z(G)| \ge 4$ và $|Z(G)| \le |G|/4$. Xác suất là $k|G|/|G|^2 = k/|G| \le \frac{1}{2}(1 + \frac{1}{4}) = \frac{5}{8}$. Với $D_4$, $k = 5$ và $|G| = 8$.
:::

::: solution exr:ctab-s4-products
1. Với $|C_t| = 6$, hệ số là $36/24 = 3/2$. Các tổng $\sum_\chi \chi(t)^2\overline{\chi(g)}/\chi(1)$ trên năm hàng là: tại $g = 1$, $1 + 1 + 0 + 1 + 1 = 4$; tại $(1\ 2)(3\ 4)$, $1 + 1 + 0 - \frac{1}{3} - \frac{1}{3} = \frac{4}{3}$; tại $(1\ 2\ 3)$, $1 + 1 + 0 + 0 + 0 = 2$; tại $(1\ 2)$ và tại $(1\ 2\ 3\ 4)$, $0$, vì các số hạng triệt tiêu theo từng cặp. Vậy $z_tz_t = 6z_1 + 2z_{(1\,2)(3\,4)} + 3z_{(1\,2\,3)}$.
2. Trong $36$ tích, có $6$ tích là $x^2 = 1$. Hai phép chuyển vị có đúng một điểm chung cho một $3$-chu trình, và có $24$ cặp có thứ tự như vậy, $3$ cặp cho mỗi chu trình trong $8$ $3$-chu trình. Hai phép chuyển vị rời nhau cho một trong $3$ tích của hai phép chuyển vị, với $6$ cặp có thứ tự, $2$ cặp cho mỗi tích. Thật vậy, $6 + 24 + 6 = 36$.
3. Hệ số là $6 \cdot 8/24 = 2$, và tổng là $1 + (-1)(1)(-1) + 0 + 0 + 0 = 2$ trên $\chi(t)\chi(c)\overline{\chi((1\,2\,3\,4))}/\chi(1)$. Vậy có $4$ cặp. Với $x = (a\ b)$, $y = x(1\ 2\ 3\ 4)$ phải là một $3$-chu trình, điều này xảy ra khi $a, b$ kề nhau trong chu trình: $x = (1\ 2), (2\ 3), (3\ 4), (1\ 4)$.
:::

::: solution exr:ctab-gl2f3-compute
Tệp kiểm thử dựng nhóm từ `groups.Book()`, và `characters.ClassesOf` tính các lớp của nó. Sắp các lớp theo thứ tự $1$; $8$ phần tử cấp $3$; $12$ phần tử cấp $2$; $6$ phần tử cấp $8$; $6$ phần tử cấp $4$; $6$ phần tử cấp $8$ khác; $8$ phần tử cấp $6$; và $-I$. `Table` trả về các hàng sau, ở đây được sắp lại để đặt năm đặc trưng được nâng lên trước, và `Check` thành công.

| | $1$ | $3$ | $2$ | $8$ | $4$ | $8'$ | $6$ | $-I$ |
|---|---|---|---|---|---|---|---|---|
| cỡ | $1$ | $8$ | $12$ | $6$ | $6$ | $6$ | $8$ | $1$ |
| | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| | $1$ | $1$ | $-1$ | $-1$ | $1$ | $-1$ | $1$ | $1$ |
| | $2$ | $-1$ | $0$ | $0$ | $2$ | $0$ | $-1$ | $2$ |
| | $3$ | $0$ | $1$ | $-1$ | $-1$ | $-1$ | $0$ | $3$ |
| | $3$ | $0$ | $-1$ | $1$ | $-1$ | $1$ | $0$ | $3$ |
| | $2$ | $-1$ | $0$ | $-i\sqrt{2}$ | $0$ | $i\sqrt{2}$ | $1$ | $-2$ |
| | $2$ | $-1$ | $0$ | $i\sqrt{2}$ | $0$ | $-i\sqrt{2}$ | $1$ | $-2$ |
| | $4$ | $1$ | $0$ | $0$ | $0$ | $0$ | $-1$ | $-4$ |

Năm hàng đầu nhận giá trị bằng bậc của chúng tại $-I$, nên chúng là các đặc trưng được nâng từ $S_4$. Qua $\mathrm{GL}_2(\mathbb{F}_3) \to S_4$, các lớp cấp $3$ và cấp $6$ đi tới các $3$-chu trình, và $12$ phần tử cấp $2$ đi tới các phép chuyển vị. Các phần tử cấp $4$ đi tới $(1\ 2)(3\ 4)$, và cả hai lớp cấp $8$ đi tới các $4$-chu trình. Với điều này, năm hàng đó là $1$, $\operatorname{sgn}$, $\chi_2$, $\chi_3$ và $\chi_3'$. Giá trị $i\sqrt{2} = \zeta_8 + \zeta_8^3$ xuất hiện trong hai hàng trung thành bậc $2$, tại các phần tử cấp $8$. Với $e = 24$, chương trình cho nó dưới dạng $\zeta_{24}^3 + \zeta_{24}^9$.
:::

::: solution exr:ctab-lean-commuting
```lean
import Mathlib

example (G : Type*) [Group G] [Finite G] :
    Nat.card {p : G × G // Commute p.1 p.2} = Nat.card (ConjClasses G) * Nat.card G :=
  card_comm_eq_card_conjClasses_mul_card G
```
Bổ đề Mathlib này chính là phát biểu. Chứng minh của nó là chứng minh của @exr:ctab-commuting-proof: nó đếm các cặp như tổng các cấp của tâm hóa tử, và áp dụng bổ đề Burnside cho tác động bằng phép liên hợp, mà các quỹ đạo là các lớp.
:::

::: solution exr:ctab-normal-proof
1. Theo @prop:ctab-lift, $\operatorname{Irr}(G \mid N)$ song ánh với $\operatorname{Irr}(G/N)$, với cùng các bậc. Theo @cor:chor-sum-squares cho $G/N$, các bình phương có tổng bằng $|G/N|$.
2. Qua cùng song ánh đó, $\theta_N$ là nâng của $\sum_{\psi}\psi(1)\psi$ trên $\operatorname{Irr}(G/N)$. Theo @cor:chor-regular, đây là đặc trưng chính quy của $G/N$. Nó bằng $|G/N|$ tại lớp kề $N$ và bằng $0$ ở những chỗ khác. Vậy $\theta_N(g)$ bằng $|G : N|$ với $g \in N$ và bằng $0$ trong trường hợp còn lại.
3. Theo phần 2, $\ker\theta_N = \{g : \theta_N(g) = \theta_N(1)\} = N$. Theo phần 2 của @prop:ctab-kernel, $\ker\theta_N$ là giao của các hạt nhân của các $\chi \in \operatorname{Irr}(G \mid N)$.
:::

::: solution exr:ctab-class-constants-proof
1. Cho $z_t$ là tổng lớp của $C_t$. Hệ số của $g$ trong $z_1z_2\cdots z_m$ là $N(g)$. Tích này thuộc tâm, nên $N$ hằng trên các lớp, và $z_1\cdots z_m = \sum_k N(g_k)z_k$. Áp dụng đặc trưng trung tâm $\omega_\chi$:
$$ \prod_{t=1}^{m}\frac{|C_t|\chi(h_t)}{\chi(1)} = \sum_k N(g_k)\frac{|C_k|\chi(g_k)}{\chi(1)} . $$
Nhân với $\chi(1)\overline{\chi(g)}$ và lấy tổng theo $\chi$. Theo @thm:ctab-column-orthogonality, vế phải trở thành $N(g)|G|$. Chia cho $|G|$ ta được công thức.
2. Với $m = 1$, $N(g)$ bằng $1$ nếu $g \in C_1$ và bằng $0$ trong trường hợp còn lại. Công thức nói rằng $N(g) = \frac{|C_1|}{|G|}\sum_\chi \chi(h_1)\overline{\chi(g)}$, đó chính là trực giao theo cột.
3. Lấy $m = 3$, $g = 1$ và các lớp có cỡ $15$, $20$, $12$. Tổng $\sum_\chi \chi(h_1)\chi(h_2)\chi(h_3)/\chi(1)$ bằng $1$, đến từ hàng tầm thường. Với $\chi_3$ và $\chi_3'$, nhân tử $\chi(h_2) = 0$, với $\chi_4$, nhân tử $\chi(h_1) = 0$, và với $\chi_5$, nhân tử $\chi(h_3) = 0$. Vậy có $\frac{15 \cdot 20 \cdot 12}{60} \cdot 1 = 60$ bộ ba.
:::

::: solution exr:ctab-sl2f3
1. $|\mathrm{GL}_2(\mathbb{F}_3)| = (9 - 1)(9 - 3) = 48$, và định thức ánh xạ nhóm này lên $\mathbb{F}_3^\times$ cấp $2$, nên $|G| = 24$. Nếu $A^2 = I$ thì $A$ chéo hóa được với các trị riêng $\pm 1$, vì $x^2 - 1$ có hai nghiệm phân biệt. Định thức bằng $1$ buộc hai trị riêng bằng nhau, nên $A = \pm I$. Nhóm tác động trên bốn đường thẳng qua $0$. Hạt nhân là các ma trận vô hướng có định thức $1$, tức là $\{\pm I\}$. Vậy ảnh có cấp $12$. Một nhóm con $H$ chỉ số $2$ của $S_4$ là nhóm con chuẩn tắc và chứa mọi bình phương. Mỗi $3$-chu trình là bình phương của một $3$-chu trình, và các $3$-chu trình sinh ra $A_4$. Vậy $H = A_4$.
2. $ab = \begin{pmatrix} -1 & 1 \\ 1 & 1 \end{pmatrix}$, $a^{-1} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ và $b^2 = -I$, nên $b^{-1} = -b$. Khi đó $aba^{-1} = \begin{pmatrix} -1 & -1 \\ -1 & 1 \end{pmatrix} = -b$, và $aba^{-1}b^{-1} = (-b)(-b) = b^2 = -I$.
3. Bốn đặc trưng của $A_4$ nâng lên thành các đặc trưng bậc $1, 1, 1, 3$, có $-I$ trong hạt nhân. Mọi đặc trưng tuyến tính đều có $G'$ trong hạt nhân, và $-I \in G'$ theo phần 2. Vậy mọi đặc trưng tuyến tính là một trong các đặc trưng được nâng này. Ba đặc trưng còn lại có bậc ít nhất bằng $2$, và bình phương các bậc của chúng có tổng bằng $24 - 12 = 12$. Nếu một bậc bằng $3$ hoặc lớn hơn, thì hai bình phương còn lại có tổng nhiều nhất bằng $3$, nhưng mỗi bình phương đó ít nhất bằng $4$. Vậy các bậc là $2, 2, 2$.
:::

::: solution exr:ctab-three-classes
1. Theo @prop:act-class-size, các lớp có cỡ $1$, $|G|/c_2$ và $|G|/c_3$. Chúng có tổng bằng $|G|$. Chia cho $|G|$.
2. Đặt $n = |G|$ và $c_2 \le c_3$. Trường hợp $c_2 = 1$ không thể xảy ra, vì khi đó $1/n + 1/c_3 = 0$. Nếu $c_2 \ge 4$ thì $1/n \ge 1/2$, nên $n \le 2 < c_2$, điều này không thể xảy ra. Nếu $c_2 = 3$ thì $1/n + 1/c_3 = 2/3$ với $c_3 \ge 3$, nên $1/n \ge 1/3$, và $n = c_3 = 3$. Nếu $c_2 = 2$ thì $1/c_3 = 1/2 - 1/n$, nên $c_3 = 2n/(n - 2)$. Khi đó $n - 2$ chia hết $2n$ nên chia hết $4$, và $n = 3, 4, 6$. Ở đây $n = 3$ cho $c_3 = 6 > n$. Vậy các nghiệm là $(n; c_2, c_3) = (3; 3, 3), (4; 2, 4), (6; 2, 3)$.
3. Một nhóm cấp $4$ là nhóm abel và có $4$ lớp, nên loại $n = 4$. Một nhóm cấp $3$ là $C_3$. Với $n = 6$, các cỡ của lớp là $1, 3, 2$, nên $G$ không abel. Theo định lý Cauchy, tồn tại một phần tử $s$ cấp $2$. Tâm hóa tử của nó chứa $\langle s \rangle$, nên cấp của tâm hóa tử là số chẵn, và bằng $2$. Vậy lớp của $s$ có $3$ phần tử, và $\langle s \rangle$ không chuẩn tắc. Tác động của $G$ trên $3$ lớp kề của $\langle s \rangle$ có hạt nhân nằm trong $\langle s \rangle$ và chuẩn tắc, nên hạt nhân đó là $1$. Vậy $G$ nhúng vào $S_3$, và $G \cong S_3$.
:::

::: solution exr:ctab-burnside-method
1. Trong cơ sở $1, r^2, r, s, rs$ của các lớp,
$$ M_r = \begin{pmatrix} 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 2 & 2 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 2 \\ 0 & 0 & 0 & 2 & 0 \end{pmatrix}, \qquad M_s = \begin{pmatrix} 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 2 \\ 2 & 2 & 0 & 0 & 0 \\ 0 & 0 & 2 & 0 & 0 \end{pmatrix} . $$
Chẳng hạn, hàng của $r$ trong $M_r$ nói rằng $z_rz_r = 2z_1 + 2z_{r^2}$, vì $r^2 = (r^3)^2$ và $rr^3 = r^3r = 1$.
2. Các vectơ $w = (1, 1, 2\alpha, 2\beta, 2\alpha\beta)$ với $\alpha, \beta = \pm 1$ và $w = (1, -1, 0, 0, 0)$ thỏa mãn $M_rw = w_3w$ và $M_sw = w_4w$, như kiểm tra trực tiếp cho thấy. Chúng độc lập tuyến tính, nên chúng lập thành một cơ sở gồm các vectơ riêng chung, và $M_r$ có các trị riêng $2\alpha$, tức là $2, 2, -2, -2$, và $0$.
3. Trên không gian riêng của $M_r$ ứng với $2$, $M_s$ có các trị riêng $2\beta = \pm 2$, và điều tương tự đúng với $-2$. Vậy $M_r$ và $M_s$ cùng nhau cho năm đường thẳng. Quy tắc $\chi(g_k) = \chi(1)w_k/|C_k|$ với các cỡ $1, 1, 2, 2, 2$ cho bốn hàng $1, 1, \alpha, \beta, \alpha\beta$ với $\chi(1) = 1$. Vectơ cuối có $s = 1 + 1 = 2$, nên $\chi(1)^2 = 4$, và hàng đó là $2, -2, 0, 0, 0$.
4. Trên $w^\chi$, ma trận $M_c = \sum_i c_iM_i$ có trị riêng $\sum_i c_iw^\chi_i$. Với $\chi \ne \chi'$, các vectơ $w^\chi$ và $w^{\chi'}$ khác nhau, nên $c \mapsto \sum_i c_i(w^\chi_i - w^{\chi'}_i)$ là một dạng tuyến tính khác không. Hạt nhân của nó là một siêu phẳng. Hữu hạn siêu phẳng không phủ được $\mathbb{C}^r$, nên có một $c$ không nằm trên siêu phẳng nào trong số đó. Khi đó $r$ trị riêng đôi một khác nhau.
:::

::: solution exr:ctab-dixon-mod-p
1. Cấp của các phần tử là $1, 2, 3$, nên $e = 6$. Các số nguyên tố $p \equiv 1 \pmod 6$ bắt đầu từ $7$, và $49 > 48$.
2. Hàng $j$ của $M_a$ liệt kê các hệ số của $z_az_j$. Ta có $z_az_1 = z_a$, $z_az_a = 4z_{a'}$, $z_az_b = 3z_a$ và $z_az_{a'} = 4z_1 + 4z_b$. Chẳng hạn, $16$ tích của hai phần tử thuộc $a$ cho mỗi phần tử của $a'$ đúng $4$ lần.
3. Theo modulo $7$, các trị riêng là $4, 1, 2, 0$, với các vectơ riêng $(1, 4, 3, 4)$, $(1, 1, 3, 2)$, $(1, 2, 3, 1)$ và $(1, 0, 6, 0)$. Chẳng hạn, $M_a(1, 1, 3, 2) = (1, 8, 3, 16) \equiv (1, 1, 3, 2)$.
4. Với các cỡ $1, 4, 3, 4$ và $k^*$ đổi chỗ $a$ và $a'$: ba vectơ đầu cho $s \equiv 5$ và $d^2 \equiv 12 \cdot 5^{-1} \equiv 1$, nên $d = 1$. Vectơ cuối cho $s = 1 + 36/3 \equiv 6$ và $d^2 \equiv 2$, nên $d = 3$, nghiệm nhỏ hơn $7/2$. Các giá trị $dw_k/|C_k|$ là $(1, 1, 1, 1)$, $(1, 2, 1, 4)$, $(1, 4, 1, 2)$ và $(3, 0, 6, 0)$. Vì $z = 3$ có cấp $6$, $\theta(\omega) = z^2 = 2$, và đây là các hàng $1$, $\chi_2$, $\chi_3$ và $\psi$ theo modulo $7$.
5. Với hàng $(1, 2, 1, 4)$, các lũy thừa $g^l$ với $l = 0, \dots, 5$ nằm trong các lớp $1, a, a', 1, a, a'$, với các giá trị $1, 2, 4, 1, 2, 4$. Khi đó $m_t = 6^{-1}\sum_l x_lz^{-tl}$ theo modulo $7$ cho $m_2 = 1$ và $m_t = 0$ với $t \ne 2$. Vậy giá trị tại $g$ là $\zeta_6^2 = \omega$.
:::
