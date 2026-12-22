---
title: "Lời giải"
source: content/A7-commutative-algebra/11-regular-local-rings/solutions.md
source_hash: "35241c89"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rlr-opening
1. Cả hai. Với $u = x - 4$ và $v = y - 8$, phương trình $(8 + v)^2 = (4 + u)^3$ trở thành $v(16 + v) = u(48 + 12u + u^2)$. Cả hai dấu ngoặc đều khả nghịch tại điểm này, vì $16$ và $48$ khác $0$ trong $\mathbb{Q}$. Vậy mỗi phần tử trong $u$, $v$ là một bội của phần tử kia.
2. Hai. Phương trình $xy = 0$ không có hạng tử tuyến tính, nên nó không cho hệ thức nào giữa $x$ và $y$ theo modulo $\mathfrak{m}^2$.
3. Phần tử $x - 1$. Trong đặc số $3$, phương trình là $v(2 + v) = u^3$, và $2 + v$ khả nghịch. Vậy $v = y - 1$ là một bội của $u$. Thật ra $v \in \mathfrak{m}^2$, nên $v$ không sinh ra $\mathfrak{m}$.
:::

::: answer chk:rlr-cotangent
1. Lớp của $p$ là một cơ sở trên $\mathbb{F}_p$. Vì $p(p + 1) = p + p^2$, lớp của nó có tọa độ $1$.
2. Chiều nhúng là $1$. Các phần tuyến tính là $x$ và $0$, nên $r = 1$ và $\operatorname{edim} = 2 - 1$. Vành này là $k[y]/(y^3)$ với $x = -y^2$.
3. Các trường. Nếu $\mathfrak{m} = \mathfrak{m}^2$, thì $\mathfrak{m} = 0$ theo bổ đề Nakayama, vì $\mathfrak{m}$ hữu hạn sinh.
:::

::: answer chk:rlr-regular
1. Vành $\mathbb{Z}/p^2$ thì không: chiều của nó là $0$ và iđêan tối đại $(p)$ của nó khác $0$. Vành $\mathbb{Z}/p$ là một trường, nên nó chính quy.
2. Các đa thức $x^2 - 2$ và $y - x$. Thương theo chúng là $\mathbb{Q}[x]/(x^2 - 2) \cong \mathbb{Q}(\sqrt 2)$.
3. Với mọi $n \ge 1$. Vành $k[x, y]/(y - x^n)$ là $k[x]$, và địa phương hóa của nó tại $(x)$ là một vành định giá rời rạc.
:::

::: answer chk:rlr-domain
1. Điều kiện $x \notin \mathfrak{m}^2$ cho $\operatorname{edim} B = d - 1$. Điều kiện $x \notin \mathfrak{p}$ được dùng hai lần. Với các iđêan nguyên tố $\mathfrak{p}$ có $\dim A/\mathfrak{p} = d$, nó cho $\dim B = d - 1$. Ở cuối, nó cho $b \in \mathfrak{p}$ từ $xb \in \mathfrak{p}$.
2. Phần tử lũy linh $x$ nằm trong mọi iđêan nguyên tố. Vậy chiều là chiều của $k[y]_{(y)}$, tức là $1$. Các phương trình không có phần tuyến tính, nên $\operatorname{edim} A = 2$. Lớp của $x$ khác $0$ do các phần tuyến tính, và $x^2 = 0$. Vậy $A$ không phải là một miền nguyên.
3. Không. Iđêan $(xz, yz)$ là $(z) \cap (x, y)$, nên có hai iđêan nguyên tố tối tiểu đi qua gốc tọa độ. Vành này không phải là miền nguyên.
:::

::: answer chk:rlr-graded
1. Số chiều là $\binom{2 + 2}{2} = 6$, số đơn thức bậc $2$ của ba biến.
2. Với $c \ne 0$. Khi đó dạng bậc thấp nhất là một bội của $x$, và vành phân bậc là $k[x, y]/(x) \cong k[y]$. Với $c = 0$ dạng bậc thấp nhất là $y^2$, và $k[x, y]/(y^2)$ không phải là miền nguyên.
3. Không. Với một vành địa phương chính quy có chiều $1$, các số này là $1$.
:::

::: answer chk:rlr-parameters
1. Hai cặp đầu. Các lớp của $x + y$ và $x - y$ độc lập, vì $2 \ne 0$. Lớp của $x + y^2$ là lớp của $x$. Lớp của $xy$ là $0$, nên cặp thứ ba không phải.
2. Các phần tử $p$ và $x$ tạo thành một hệ tham số chính quy. Lớp của $x^2 - p$ là $-\bar p \ne 0$, nên vành thứ nhất chính quy với mọi $p$. Phần tử $x^2 - p^2$ khác không và nằm trong $\mathfrak{m}^2$, nên vành thứ hai không chính quy với $p$ nào.
3. Đó là $0 \subset (p) \subset (p, x)$, với các vành thương $\mathbb{Z}[x]_{(p, x)}$, $\mathbb{F}_p[x]_{(x)}$ và $\mathbb{F}_p$.
:::

::: answer chk:rlr-jacobian
1. Chỉ có gốc tọa độ. Trong đặc số $2$, hàng là $J = (y, x, 0)$. Nó triệt tiêu khi $x = y = 0$, và khi đó $z = 0$.
2. Ta có $J = (2x, 2y)$. Trong đặc số $2$, nó bằng $0$ ở khắp nơi. Ở đó $x^2 + y^2 - 1 = (x + y + 1)^2$, nên đa thức này không sinh ra $I(X) = (x + y + 1)$. Định lý đòi hỏi các phần tử sinh của $I(X)$.
3. Các hạng $0$, $1$ và $2$, vì hạng không quá $n - d = 2$. Giá trị $3$ không thể xảy ra. Với đường cong $\{(t^3, t^4, t^5)\}$, có $I(X) = (xz - y^2, x^3 - yz, z^2 - x^2y)$, hạng là $0$ tại gốc tọa độ và $2$ tại các điểm khác.
:::

::: answer chk:rlr-regular-rings
1. Vành $\mathbb{Z}/6 \cong \mathbb{F}_2 \times \mathbb{F}_3$ chính quy, vì các địa phương hóa của nó là các trường $\mathbb{F}_2$ và $\mathbb{F}_3$. Vành $\mathbb{Z}/4$ là một vành địa phương không phải là trường, có chiều $0$. Nó là địa phương hóa của chính nó tại $(2)$, và nó không chính quy.
2. Trường hợp thứ hai. Ảnh của $\mathfrak{q}$ trong $\mathbb{F}_p[x]$ là $(x^2 + 1) \ne 0$. Địa phương hóa là chính quy với chiều $2$.
3. Khi đó vành thương $B = A/(x)$ là một vành định giá rời rạc, nên ảnh của $\mathfrak{p}$ trong $B$ là iđêan chính.
:::

## Bài tập

::: solution exr:rlr-cusp
Ở đây $A$ là địa phương hóa của $k[x, y]/(y^2 - x^3)$ tại $(x, y)$. Thương của $A$ theo $\mathfrak{m}^2 = (x^2, xy, y^2)$ là $k[x, y]/(x^2, xy, y^2, y^2 - x^3)$. Phần tử sinh cuối cùng nằm trong $(x^2, y^2)$, nên nó không làm thay đổi gì. Vành thương có cơ sở $1, x, y$. Iđêan tối đại $\mathfrak{m}/\mathfrak{m}^2$ của nó có cơ sở $x, y$, nên $\operatorname{edim} A = 2$.

Đa thức $y^2 - x^3$ bất khả quy: nó đơn khởi bậc $2$ theo $y$, và $x^3$ không phải là một bình phương trong $k(x)$. Vậy $A$ là một miền nguyên, và $0 \subset \mathfrak{m}$ là một xích có độ dài $1$. Theo định lý độ cao Krull, $\mathfrak{m}$ có độ cao không quá $2$ trong $k[x, y]$. Một xích có độ dài $2$ trong $A$ sẽ cho một xích các iđêan nguyên tố có độ dài $3$ trong $k[x, y]_{(x, y)}$, bắt đầu từ $0$ và tiếp tục với $(y^2 - x^3)$. Vậy $\dim A = 1$.
:::

::: solution exr:rlr-dvr-examples
Cả hai vành đều là miền iđêan chính địa phương và không phải là trường. Iđêan tối đại của $\mathbb{Z}_{(p)}$ là $(p)$, và của $k[[x]]$ là $(x)$. Các iđêan khác không là các lũy thừa của iđêan tối đại, nên các iđêan nguyên tố là $0$ và $\mathfrak{m}$, và chiều là $1$. Iđêan tối đại có một phần tử sinh, và nó khác $0$, nên ta cũng có $\operatorname{edim} = 1$.

Một hệ tham số chính quy là một phần tử sinh ra $\mathfrak{m}$, chẳng hạn $p$ và $p(p + 1)$ trong $\mathbb{Z}_{(p)}$, ở đó $p + 1$ khả nghịch. Trong $k[[x]]$ lấy $x$ và $x + x^2 = x(1 + x)$.
:::

::: solution exr:rlr-cone-vertex
Tại gốc tọa độ, $xz - y^2$ có phần tuyến tính $0$. Vậy $r = 0$ và $\operatorname{edim} = 3$ theo @lem:rlr-linear. Chiều là $2$, vì $xz - y^2$ là một phần tử khác không của miền nguyên $k[x, y, z]_{(x, y, z)}$ có chiều $3$ (@prop:hsam-hypersurface).

Tại $(1, 1, 1)$, đặt $x = 1 + u$, $y = 1 + v$ và $z = 1 + w$. Khi đó
$$ xz - y^2 = u + w - 2v + uw - v^2 . $$
Phần tuyến tính $u - 2v + w$ khác $0$ trong mọi đặc số. Vậy $\operatorname{edim} = 3 - 1 = 2$. Chiều vẫn là $2$, và vành này chính quy.
:::

::: solution exr:rlr-table
Với $\mathbb{Z}/8$, iđêan tối đại là $(2)$, và đó là iđêan nguyên tố duy nhất. Vậy $\dim = 0$. Không gian $(2)/(4)$ có hai phần tử, và $\operatorname{edim} = 1$. Vành này không chính quy.

Hai trục tại $(0, 0)$ có $\operatorname{edim} = 2$, vì $xy$ không có phần tuyến tính. Các iđêan nguyên tố của vành địa phương là $(x)$, $(y)$ và $(x, y)$, nên $\dim = 1$. Vành này không chính quy. Tại $(1, 0)$ phần tử $x$ khả nghịch, nên $xy = 0$ cho $y = 0$. Vành địa phương là $k[x]_{(x - 1)}$, một vành định giá rời rạc, với $\dim = \operatorname{edim} = 1$. Nó chính quy.

Với $k[x, y]/(x^2, xy)$ tại gốc tọa độ, các phần tuyến tính là $0$ và $\operatorname{edim} = 2$. Phần tử $x$ lũy linh, nên các iđêan nguyên tố là các iđêan nguyên tố của $k[y]_{(y)}$, và $\dim = 1$. Vành này không chính quy.
:::

::: solution exr:rlr-polynomial-local
1. Trường $K_1 = \mathbb{Q}[x]/(x^2 - 2)$ là $\mathbb{Q}(\sqrt 2)$, nên $h_1 = x^2 - 2$. Đa thức $y^2 - 3$ bất khả quy trên $\mathbb{Q}(\sqrt 2)$: nếu $(a + b\sqrt 2)^2 = 3$ với $a, b \in \mathbb{Q}$, thì $ab = 0$, và $a^2 = 3$ hoặc $2b^2 = 3$, cả hai đều không thể xảy ra trong $\mathbb{Q}$. Vậy $h_2 = y^2 - 3$ và $K_2 = \mathbb{Q}(\sqrt 2, \sqrt 3)$. Vì $\sqrt 6 = \sqrt 2\sqrt 3$ nằm trong $K_2$, ảnh của $\mathfrak{n}$ trong $K_2[z]$ là $(z - \sqrt 6)$. Nó nâng lên thành $h_3 = z - xy$, và $K_3 = K_2$. Vậy $\mathfrak{n} = (x^2 - 2, y^2 - 3, z - xy)$.
2. Thương của $P_i$ theo $\mathfrak{n}_{i-1}P_i$ là $K_{i-1}[x_i]$, và hạt nhân của ánh xạ từ nó lên $K_i$ là ảnh của $\mathfrak{n}_i$. Đây là phép tính giá trị của các đa thức tại lớp $\alpha_i$ của $x_i$. Hạt nhân của nó khác $0$, vì đó là một iđêan tối đại của $K_{i-1}[x_i]$, và vành này không phải là trường. Theo định nghĩa, phần tử sinh đơn khởi là đa thức tối tiểu của $\alpha_i$ trên $K_{i-1}$.
3. Vậy $K_i = K_{i-1}(\alpha_i)$ có bậc trên $K_{i-1}$ bằng bậc của đa thức tối tiểu này. Các bậc nhân với nhau trong tháp $k = K_0 \subseteq K_1 \subseteq \dots \subseteq K_n = P/\mathfrak{n}$. Trong phần 1, tích là $2 \cdot 2 \cdot 1 = 4$.
:::

::: solution exr:rlr-dimension-one
1. Cho $a \ne 0$. Theo @thm:acmp-krull-intersection, $\bigcap_n (\pi^n) = 0$. Vậy có một $r$ lớn nhất sao cho $a \in (\pi^r)$. Viết $a = u\pi^r$. Nếu $u \in \mathfrak{m}$, thì $a \in (\pi^{r+1})$, điều này sai. Vậy $u$ khả nghịch.
2. Theo phần 1, một iđêan khác không $I$ sinh bởi $\pi^r$ với $r$ nhỏ nhất xuất hiện trong các phần tử của nó. Vậy các iđêan là $(\pi^r)$ với $0 \le r \le n$. Chúng khác nhau: nếu $(\pi^r) = (\pi^{r+1})$ với $r < n$, thì $\pi^r = c\pi^{r+1}$ và $\pi^r(1 - c\pi) = 0$. Nhân tử thứ hai khả nghịch, nên $\pi^r = 0$, điều này sai. Một iđêan nguyên tố chứa phần tử lũy linh $\pi$, nên $\mathfrak{m}$ là iđêan nguyên tố duy nhất và $\dim A = 0$. Xích gồm $n + 1$ iđêan này không làm mịn thêm được, nên $\ell(A) = n$. Các ví dụ là $k[x]/(x^n)$ và $\mathbb{Z}/p^n$.
3. Cho $A$ là một vành địa phương Noether có chiều $1$. Nếu nó chính quy, thì nó là một miền nguyên theo @thm:rlr-domain, và $\mathfrak{m}$ là iđêan chính, vì $\operatorname{edim} A = 1$. Theo @thm:dede-dvr, nó là một vành định giá rời rạc. Chứng minh của @thm:rlr-domain không dùng @prop:rlr-dimension-one, nên lập luận không luẩn quẩn. Ngược lại, iđêan tối đại của một vành định giá rời rạc là iđêan chính, nên $\operatorname{edim} A \le 1$, và $A$ chính quy.
:::

::: solution exr:rlr-quotient
1. Các lớp của $x + yz$ và $y$ là $\bar x$ và $\bar y$. Chúng độc lập, nên vành thứ nhất chính quy với chiều $1$. Lớp của $z - xy$ là $\bar z \ne 0$, nên vành thứ hai chính quy với chiều $2$. Vành thứ ba là vành địa phương của hai trục $xy = 0$ trong mặt phẳng $z = 0$. Nó không phải là miền nguyên, nên không chính quy. Lớp của $x - y^2$ và lớp của $x + y^2$ đều là $\bar x$. Vì $2 \ne 0$, iđêan này là $(x, y^2)$. Nếu vành cuối cùng chính quy, chiều của nó sẽ là $\operatorname{edim} = 3 - 1 = 2$ theo @lem:rlr-cut. Nhưng trong vành ấy $y$ lũy linh và khác $0$, nên nó không phải là miền nguyên, và nó không chính quy.
2. Theo phần 1 của @prop:rlr-quotient, vành $B/(x_1, \dots, x_i)$ chính quy, nên nó là một miền nguyên theo @thm:rlr-domain, và $\mathfrak{p}_i = (x_1, \dots, x_i)$ là nguyên tố. Theo định lý độ cao Krull (@thm:kpit-height), độ cao của nó không quá $i$. Các iđêan nguyên tố $\mathfrak{p}_0 \subset \dots \subset \mathfrak{p}_i$ khác nhau, vì $\bar x_j$ không thuộc không gian sinh bởi các lớp đứng trước nó. Vậy độ cao ít nhất là $i$.
3. Đặt $V = \mathfrak{m}/\mathfrak{m}^2$, và gọi $W_I$ và $W_J$ là ảnh của $I$ và $J$. Theo @lem:rlr-cut, $a = d - \dim W_I$ và $b = d - \dim W_J$. Từ $I + J = \mathfrak{m}$ ta được $W_I + W_J = V$, nên $\dim W_I + \dim W_J \ge d$. Do đó $a + b = 2d - \dim W_I - \dim W_J \le d$.
:::

::: solution exr:rlr-node
Ma trận là hàng $J = (-2x - 3x^2, \; 2y)$.

*Đặc số $2$.* Ở đây $J = (x^2, 0)$, vì $-3 = 1$. Nó triệt tiêu khi $x = 0$, và khi đó $f = 0$ cho $y = 0$.

*Đặc số $3$.* Ở đây $J = (-2x, 2y)$, chỉ triệt tiêu khi $x = y = 0$.

*Các đặc số khác.* Ta cần $y = 0$ và $x(2 + 3x) = 0$, nên $x = 0$ hoặc $x = -2/3$. Tại $(-2/3, 0)$,
$$ f = -x^2(1 + x) = -\frac{4}{9} \cdot \frac{1}{3} = -\frac{4}{27} \ne 0 . $$
Vậy điểm này không nằm trên đường cong.

Trong mọi đặc số, hạng là $0$ đúng tại gốc tọa độ. Đa thức $f$ bất khả quy, vì $x^2(1 + x)$ không phải là một bình phương trong $k(x)$. Vậy gốc tọa độ là điểm kỳ dị duy nhất.

Tại $(3, 6)$ ta có $36 = 9 + 27$ và $J = (-33, 12)$. Tiếp tuyến là $-33(x - 3) + 12(y - 6) = 0$, hay $y - 6 = \frac{11}{4}(x - 3)$.
:::

::: solution exr:rlr-twisted-cubic
1. Cho $\theta : k[x, y, z] \to k[t]$ gửi $x, y, z$ đến $t, t^2, t^3$. Theo modulo $(y - x^2, z - x^3)$, mọi đa thức đồng dư với một đa thức $g(x)$, và $\theta(g(x)) = g(t)$ chỉ bằng $0$ khi $g = 0$. Vậy hạt nhân là $(y - x^2, z - x^3)$. Một đa thức $f$ triệt tiêu trên $X$ đúng khi $\theta(f)(t) = 0$ với mọi $t \in k$. Vì $k$ vô hạn, điều này nói rằng $\theta(f) = 0$. Vậy $I(X)$ là hạt nhân. Ánh xạ $\theta$ là toàn ánh, nên $k[X] \cong k[t]$. Các vành địa phương của $X$ là các vành $k[t]_{(t - c)}$, chúng là vành định giá rời rạc, nên chúng chính quy.
2. Hàng thứ hai của ma trận là $2(z - x^3)$ nhân với gradient của $z - x^3$, và hàng này bằng $0$ trên $X$. Hàng thứ nhất là $(-2x, 1, 0)$. Vậy hạng là $1$ tại mọi điểm, nhỏ hơn $n - d = 2$. Không có mâu thuẫn, vì $z - x^3 \in I(X)$ không thuộc iđêan $(y - x^2, (z - x^3)^2)$. Theo modulo $y - x^2$, iđêan này là $((z - x^3)^2)$ trong $k[x, z]$, và nó không chứa $z - x^3$. Vậy hai đa thức này không sinh ra $I(X)$.
:::

::: solution exr:rlr-sqrt3
Đặt $\alpha = 1 + \sqrt{-3}$.

1. Mọi phần tử của $A$ có dạng $a + b\alpha$ với $a, b \in \mathbb{Z}$, và $\alpha^2 = -2 + 2\sqrt{-3} = 2\alpha - 4$. Vậy $A \cong \mathbb{Z}[X]/(X^2 - 2X + 4)$, và $A/\mathfrak{p} \cong \mathbb{F}_2[X]/(X, X^2) = \mathbb{F}_2$. Hơn nữa $\mathfrak{p}^2 = (4, 2\alpha, \alpha^2) = (4, 2\alpha)$, vì $\alpha^2 = 2\alpha - 4$. Đây là $2(2, \alpha) = 2\mathfrak{p}$.
2. Như một nhóm, $\mathfrak{p} = \mathbb{Z} \cdot 2 + \mathbb{Z}\alpha$: nhóm này đóng với phép nhân với $\alpha$, vì $2\alpha$ và $\alpha^2 = 2\alpha - 4$ nằm trong nó. Vậy $\mathfrak{p} \cong \mathbb{Z}^2$, và $\mathfrak{p}/2\mathfrak{p}$ có $4$ phần tử. Đó là một không gian vectơ $2$ chiều trên $\mathbb{F}_2$. Các phần tử ngoài $\mathfrak{p}$ tác động lên nó một cách khả nghịch, nên nó không thay đổi qua phép địa phương hóa, và $\operatorname{edim} A_{\mathfrak{p}} = 2$. Vành $A$ nguyên trên $\mathbb{Z}$, nên chiều của nó là $1$ (@cor:intx-dimension). Vì $A$ là một miền nguyên và $\mathfrak{p} \ne 0$, ta có $\dim A_{\mathfrak{p}} = 1$.
3. Đặt $\beta = 1 + \sqrt{-5}$. Khi đó $\beta^2 = -4 + 2\sqrt{-5} = 2\beta - 6$. Vậy $\mathfrak{q}^2 = (4, 2\beta, 2\beta - 6) = (4, 6, 2\beta) = (2)$, vì $6 - 4 = 2$. Thương theo $\mathfrak{q}$ là $\mathbb{F}_2$ như trong phần 1. Như một nhóm, $\mathfrak{q} = \mathbb{Z} \cdot 2 + \mathbb{Z}\beta$ có chỉ số $2$ trong vành, và $(2)$ có chỉ số $4$. Vậy $\mathfrak{q}/\mathfrak{q}^2$ có $2$ phần tử, và chiều nhúng là $1$. Chiều cũng là $1$, và địa phương hóa này chính quy.
:::

::: solution exr:rlr-domain
1. Theo @thm:acmp-krull-intersection, $\bigcap_r \mathfrak{m}^r = 0$. Vậy $a \ne 0$ không thuộc mọi $\mathfrak{m}^r$, và có một $r$ lớn nhất sao cho $a \in \mathfrak{m}^r$. Dạng đầu $a^*$ khác $0$.
2. Cho $a, b \in A$ khác không, có các dạng đầu $a^*$ bậc $r$ và $b^*$ bậc $s$. Tích $a^*b^*$ trong $G$ là lớp của $ab$ trong $\mathfrak{m}^{r+s}/\mathfrak{m}^{r+s+1}$. Nếu $G$ là một miền nguyên, lớp này khác $0$. Vậy $ab \notin \mathfrak{m}^{r+s+1}$, và $ab \ne 0$. Với một vành địa phương chính quy, $G \cong k[X_1, \dots, X_d]$ theo @thm:rlr-graded, và đây là một miền nguyên. Chứng minh của @thm:rlr-graded không dùng @thm:rlr-domain, nên lập luận không luẩn quẩn.
3. Vành địa phương của đường cong lùi tại gốc tọa độ là một miền nguyên, vì $y^2 - x^3$ bất khả quy. Dạng bậc thấp nhất của $y^2 - x^3$ là $y^2$. Vậy $G \cong k[x, y]/(y^2)$ theo @lem:hsam-lowest-form, và ở đây $y \ne 0$ và $y^2 = 0$.
:::

::: solution exr:rlr-graded
1. Hạt nhân của $\varphi$ chứa $gS$. Phần bậc $i$ của $gS$ là $g$ nhân với các dạng bậc $i - s$. Nó có số chiều $\binom{i-s+d-1}{d-1}$ với $i \ge s$ và bằng $0$ với $i < s$. Ánh xạ $\varphi$ là toàn ánh, nên $\mathfrak{m}^i/\mathfrak{m}^{i+1}$ có số chiều không quá $\binom{i+d-1}{d-1}$ trừ đi số này. Tổng của $\binom{i+d-1}{d-1}$ theo $0 \le i < n$ là $\binom{n+d-1}{d}$, và tổng của các số hạng thứ hai theo $s \le i < n$ là $\binom{n-s+d-1}{d}$. Đây là @eq:rlr-too-small. Đặt $q(n) = \binom{n+d-1}{d}$, một đa thức có số hạng bậc cao nhất $n^d/d!$. Các lũy thừa $n^d$ triệt tiêu nhau trong $q(n) - q(n - s)$, và phần còn lại có số hạng bậc cao nhất
$$ \frac{s\, n^{d-1}}{(d-1)!} . $$
2. Gọi $\bar F \in S$ là $F$ với các hệ số lấy theo modulo $\mathfrak{m}$, một dạng bậc $s$ hoặc $0$. Khi đó $\varphi(\bar F)$ là lớp của $F(x_1, \dots, x_d) = 0$ trong $\mathfrak{m}^s/\mathfrak{m}^{s+1}$, nên nó bằng $0$. Vành $A$ chính quy, vì chiều của nó là $d$ và $\mathfrak{m}$ có $d$ phần tử sinh. Vậy $\varphi$ là đơn ánh theo @thm:rlr-graded, và $\bar F = 0$.
3. Theo @prop:rlr-quotient, $A/(x_1)$ chính quy với chiều $1$, nên nó là một miền nguyên theo @thm:rlr-domain, và lớp của $x_2$ trong đó khác $0$. Từ $bx_2 = ax_1$ ta được $bx_2 = 0$ trong $A/(x_1)$, nên $b = cx_1$ với một $c \in A$. Khi đó $x_1(a - cx_2) = 0$. Vì $A$ là một miền nguyên và $x_1 \ne 0$, ta có $a = cx_2$. Điều này mạnh hơn phần 2, vốn chỉ nói rằng $a, b \in \mathfrak{m}$.
:::

::: solution exr:rlr-completion
Đặt $\hat{\mathfrak{m}} = \mathfrak{m}\hat A$. Vành $\hat A$ chứa ảnh của $K$, và $K \to \hat A/\hat{\mathfrak{m}} = k$ là một đẳng cấu.

1. Viết một chuỗi $F$ thành $\sum_j F_j$ với $F_j$ là một dạng bậc $j$ trên $K$. Khi đó $F_j(x) = F_j(x_1, \dots, x_d) \in \hat{\mathfrak{m}}^j$. Vậy các tổng riêng tạo thành một dãy Cauchy, và dãy này có một giới hạn $\psi(F)$ trong vành đầy đủ $\hat A$. Các hạng tử bậc nhỏ hơn $r$ của một tổng và của một tích chỉ phụ thuộc vào các hạng tử bậc nhỏ hơn $r$ của các thành phần. Vậy $\psi$ tương thích với tổng và tích theo modulo mỗi $\hat{\mathfrak{m}}^r$, và các lũy thừa này có giao bằng $0$. Vậy $\psi$ là một đồng cấu.
2. Cho $b \in \hat A$. Ta tìm các dạng $F_0, F_1, \dots$ sao cho $b - \sum_{j<r} F_j(x) \in \hat{\mathfrak{m}}^r$ với mọi $r$. Với $r = 0$ không có gì phải chứng minh. Khi đã có các dạng với $j < r$, gọi hiệu là $c \in \hat{\mathfrak{m}}^r$. Iđêan $\hat{\mathfrak{m}}^r$ sinh bởi các đơn thức bậc $r$ theo các $x_i$, nên $c$ là một tổ hợp của chúng với hệ số trong $\hat A$. Mỗi hệ số là một phần tử của $K$ cộng với một phần tử của $\hat{\mathfrak{m}}$. Các phần tử của $K$ cho dạng $F_r$, và $c - F_r(x) \in \hat{\mathfrak{m}}^{r+1}$. Bây giờ $\psi(\sum_j F_j) = b$.
3. Cho $F \ne 0$ có dạng bậc thấp nhất $F_s \ne 0$. Khi đó $\psi(F)$ đồng dư với $F_s(x)$ theo modulo $\hat{\mathfrak{m}}^{s+1}$. Theo @prop:rlr-completion, $\hat A$ chính quy với hệ tham số chính quy $x_1, \dots, x_d$. Theo @thm:rlr-graded, lớp của $F_s(x)$ trong $\hat{\mathfrak{m}}^s/\hat{\mathfrak{m}}^{s+1}$ khác $0$. Vậy $\psi(F) \ne 0$. Do đó $\hat A \cong K[[X_1, \dots, X_d]]$. Hạt nhân của $A \to \hat A$ là $\bigcap_r \mathfrak{m}^r = 0$, nên $A$ nhúng được vào vành này.
4. Phương trình là $x^2 + y^2 - 2y = 0$, hay $y = \frac12(x^2 + y^2)$. Phần tuyến tính của nó là $-2y$, nên $x$ là một hệ tham số chính quy, và $y$ là một chuỗi theo $x$. Vì $y \in (x^2)$, ta có $y^2 \in (x^4)$. Vậy $y = \frac12 x^2$ sai khác các hạng tử từ bậc $4$ trở lên, và hạng tử bậc $3$ là $0$.
:::

::: solution exr:rlr-hypersurface
1. Theo định lý không điểm, $I(X)$ là căn của $(f)$, và $(f)$ là một iđêan nguyên tố vì $P$ là một miền phân tích duy nhất. Vậy $I(X) = (f)$. Cho $a \in X$. Vành $P_{\mathfrak{m}_a}$ chính quy với chiều $n$ theo @prop:rlr-polynomial-local, nên nó là một miền nguyên. Theo @prop:hsam-hypersurface, $\dim (P/(f))_{\mathfrak{m}_a} = n - 1$, và $\dim k[X] = n - 1$ theo cùng mệnh đề ấy tại mọi điểm. Theo @cor:rlr-hypersurface, vành địa phương của $X$ tại $a$ chính quy đúng khi $f \notin \mathfrak{m}_a^2P_{\mathfrak{m}_a}$. Iđêan $\mathfrak{m}_a^2$ là tập các đa thức không có hạng tử bậc $0$ và $1$ theo các $y_j = x_j - a_j$. Một phần tử của $P$ nằm trong $\mathfrak{m}_a^2P_{\mathfrak{m}_a}$ thì nằm trong $\mathfrak{m}_a^2$, vì $P/\mathfrak{m}_a^2$ là một vành địa phương, ở đó các phần tử ngoài $\mathfrak{m}_a$ vốn đã khả nghịch. Theo @eq:rlr-taylor, $f \notin \mathfrak{m}_a^2$ nói rằng có một $(\partial f/\partial x_j)(a)$ khác $0$, nên $\operatorname{rank} J(a) = 1 = n - d$. Bây giờ cho $f_1, \dots, f_m$ là các phần tử sinh bất kỳ của $(f)$. Viết $f_i = g_if$ và $f = \sum_i h_if_i$. Khi đó $\sum_i h_ig_i = 1$, nên có một $g_i(a) \ne 0$. Vì $f(a) = 0$, hàng $i$ của ma trận của chúng là $g_i(a)$ nhân với hàng của $f$, theo quy tắc tích. Vậy cả hai ma trận có cùng hạng tại $a$.
2. Khi đó $\partial f/\partial x_j \in I(X) = (f)$. Nếu nó khác $0$, bậc của nó theo $x_j$ nhỏ hơn bậc của $f$, nhưng một bội khác không của $f$ có bậc theo $x_j$ ít nhất bằng bậc của $f$. Vậy $\partial f/\partial x_j = 0$.
3. Cho $\operatorname{char} k = 0$. Nếu mọi đạo hàm đều bằng $0$, thì không biến nào xuất hiện trong $f$, nên $f$ là hằng số, điều này sai. Vậy $\operatorname{char} k = p > 0$, và mỗi số mũ của mỗi biến trong $f$ là một bội của $p$. Vậy $f = \sum_e c_e x^{pe}$ với các vectơ số mũ $e$. Vì $k$ đóng đại số, $c_e = b_e^p$, và $f = (\sum_e b_e x^e)^p$. Đa thức này không bất khả quy. Vậy có một đạo hàm khác $0$ tại một điểm nào đó của $X$, và $X$ chính quy ở đó.
:::

::: solution exr:rlr-zariski
1. Đa thức $x^p - t$ bất khả quy trên $k$. Cho $\tau$ là một nghiệm trong một bao đóng đại số, nên $x^p - t = (x - \tau)^p$. Một nhân tử đơn khởi bậc $j$ với $0 < j < p$ là $(x - \tau)^j$, có hệ số của $x^{j-1}$ là $-j\tau$. Vì $j \ne 0$ trong $k$, điều này sẽ cho $\tau \in k$, và điều đó sai. Vậy $P/\mathfrak{n} \cong k[x]/(x^p - t)$ là một trường. Ta có $f = y^2 - (x^p - t) \in \mathfrak{n}$. Trong $P/(f)$ có hệ thức $x^p - t = y^2$. Vậy iđêan tối đại của $A = (P/(f))_{\mathfrak{n}}$ là $(y, x^p - t) = (y)$. Vành $P_{\mathfrak{n}}$ chính quy với chiều $2$ theo @prop:rlr-polynomial-local. Vì nó là một miền nguyên và $f \ne 0$, ta có $\dim A = 1$. Vậy $A$ chính quy với chiều $1$, và theo @prop:rlr-dimension-one nó là một vành định giá rời rạc với phần tử đơn trị hóa $y$. Lập luận này đúng với mọi $p$, kể cả với $p = 2$.
2. Ta có $\partial f/\partial x = -px^{p-1} = 0$ và $\partial f/\partial y = 2y \in \mathfrak{n}$. Vậy cả hai phần tử của ma trận đều bằng $0$ trong $P/\mathfrak{n}$.
3. Trên $K$ ta có $f = y^2 - (x - \tau)^p$. Với $u = x - \tau$, đó là $y^2 - u^p$, và $p \ge 2$. Vậy $f$ là một phần tử khác không của bình phương của iđêan tối đại $(u, y)$. Theo @cor:rlr-hypersurface, vành địa phương này không chính quy.
4. Vành $P_{\mathfrak{n}}$ chính quy với chiều $n$, nên $\dim_\kappa \mathfrak{n}/\mathfrak{n}^2 = n$. (Phép địa phương hóa không làm thay đổi $\mathfrak{n}/\mathfrak{n}^2$, vì các phần tử ngoài $\mathfrak{n}$ tác động lên nó một cách khả nghịch.) Gọi $W$ là ảnh của $I$ trong $\mathfrak{n}/\mathfrak{n}^2$. Theo @lem:rlr-cut, $\operatorname{edim} A = n - \dim_\kappa W$. Định nghĩa $D : \mathfrak{n} \to \kappa^n$ bằng cách gửi $f$ đến các lớp của các đạo hàm riêng của nó. Theo quy tắc tích, $D(gf) = \bar gD(f)$ với $f \in \mathfrak{n}$, vì các số hạng chứa $f$ triệt tiêu trong $\kappa$. Tương tự, $D$ bằng $0$ trên $\mathfrak{n}^2$. Vậy $D$ cho một ánh xạ $\kappa$-tuyến tính $\mathfrak{n}/\mathfrak{n}^2 \to \kappa^n$. Nó đưa $W$ lên toàn bộ không gian sinh bởi các hàng của ma trận, vì các lớp của các $f_i$ sinh ra $W$. Vậy $\dim_\kappa W \ge r$ và $\operatorname{edim} A \le n - r$. Nếu $r = n - \dim A$, thì $\operatorname{edim} A \le \dim A$, và $A$ chính quy. Trong phần 2, ánh xạ $D$ không đơn ánh, và điều ngược lại không đúng.
:::

::: solution exr:rlr-ufd
1. Vì $d \ge 2$, $\mathfrak{m}$ có độ cao $d \ne 1$, nên $\mathfrak{p} \ne \mathfrak{m}$. Ta cũng có $\operatorname{edim} A = d \ne 0$, nên $\mathfrak{m} \ne \mathfrak{m}^2$. Theo @lem:rlr-avoid, có $x \in \mathfrak{m}$ nằm ngoài $\mathfrak{m}^2$ và $\mathfrak{p}$. Theo @prop:rlr-quotient, $B = A/(x)$ chính quy với chiều $d - 1$.
2. Cho ảnh của $\mathfrak{p}$ trong $B$ sinh bởi lớp của $f \in \mathfrak{p}$. Cho $a \in \mathfrak{p}$. Khi đó $a = cf + xb$ với $b, c \in A$. Vậy $xb \in \mathfrak{p}$, và vì $x \notin \mathfrak{p}$, ta có $b \in \mathfrak{p}$. Do đó $\mathfrak{p} = (f) + x\mathfrak{p}$. Môđun $M = \mathfrak{p}/(f)$ hữu hạn sinh và $M = xM$. Vậy $M = 0$ theo bổ đề Nakayama, và $\mathfrak{p} = (f)$.
3. Với $d = 2$, vành $B$ chính quy với chiều $1$. Theo @prop:rlr-dimension-one, nó là một vành định giá rời rạc, và mọi iđêan của nó là iđêan chính. Vậy phần 2 áp dụng được cho mọi iđêan nguyên tố $\mathfrak{p}$ có độ cao $1$, và mỗi iđêan ấy là iđêan chính. Vành $A$ là một miền nguyên Noether theo @thm:rlr-domain. Theo @prop:kpit-ufd, nó là một miền phân tích duy nhất.
4. Khi đó vành $B$ chính quy với chiều $2$, và các iđêan của nó không nhất thiết là iđêan chính: iđêan tối đại của nó cần hai phần tử sinh. Theo phần 3, $B$ là một miền phân tích duy nhất, nên mỗi iđêan nguyên tố có độ cao $1$ trong $B$ là iđêan chính. Nhưng ảnh của $\mathfrak{p}$ trong $B$ không nhất thiết là một iđêan nguyên tố, và phần 3 không nói gì về các iđêan khác. Định lý Auslander và Buchsbaum kéo theo rằng ảnh này là iđêan chính, nhưng chứng minh của nó đi theo một con đường khác.
:::

::: solution exr:rlr-compute
1. Phép kiểm thử `TestSingular` trong `examples/A7/regular`, chạy bằng `go test -v`, tìm ra $6$ điểm trên $y^2 = x^3 + x^2$ và $7$ điểm trên $y^2 = x^3$. Trên mỗi đường cong này, hạng bằng $0$ chỉ tại $(0, 0)$ và bằng $1$ tại các điểm khác. Trên $y^2 = x^3 - x$ nó tìm ra $3$ điểm, và hạng là $1$ tại cả ba. Đó là $(0, 0)$, $(1, 0)$ và $(-1, 0)$.
2. Làm việc trên một bao đóng đại số $K$ của $\mathbb{Q}$. Ba phương trình đều bất khả quy, vì các vế phải không phải là bình phương trong $K(x)$. Vậy mỗi $f$ sinh ra iđêan của đường cong của nó, và @thm:rlr-jacobian áp dụng được với $n - d = 1$. Một điểm kỳ dị có $\partial f/\partial y = 2y = 0$, nên $y = 0$. Khi đó $f = 0$ nói rằng $x$ là một nghiệm của vế phải $g(x)$, và $\partial f/\partial x = 0$ nói rằng $g'(x) = 0$. Vậy $x$ là một nghiệm bội của $g$. Nghiệm bội của $x^3 + x^2$ là $0$, và nghiệm bội của $x^3$ cũng vậy. Đa thức $x^3 - x = x(x - 1)(x + 1)$ không có nghiệm bội. Vậy phép tìm kiếm không bỏ sót điểm kỳ dị nào.
3. Nếu đặc số khác $2$, lập luận của phần 2 vẫn đúng, và $0, 1, -1$ khác nhau. Vậy không có điểm kỳ dị nào, kể cả trong đặc số $3$. Trong đặc số $2$, hàng là $(-3x^2 + 1, 2y) = (x^2 + 1, 0)$, và nó triệt tiêu khi $x = 1$. Phương trình cho $y^2 = 0$. Vậy $(1, 0)$ là điểm kỳ dị duy nhất. Ở đó $x^3 - x = x(x + 1)^2$.
:::

::: solution exr:rlr-lean
Mathlib có phát biểu này cho mọi vành địa phương Noether.

```lean
import Mathlib

open IsLocalRing

example (R : Type*) [CommRing R] [IsLocalRing R] [IsNoetherianRing R] :
    Module.finrank (ResidueField R) (CotangentSpace R) = 0 ↔ IsField R := by
  exact finrank_cotangentSpace_eq_zero_iff
```

Chứng minh trên giấy là phần 1 của @prop:rlr-dim-edim. Số phần tử sinh của $\mathfrak{m}$ là $0$ đúng khi $\mathfrak{m} = 0$, và điều này nói rằng $R$ là một trường.
:::
