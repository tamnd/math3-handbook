---
title: "Một vành Noether có sự phân tích duy nhất"
source: content/N15-several-complex-variables/07-weierstrass-preparation/05-wprp-noetherian.md
source_hash: "eee17d99"
translator: agent
reviewed_by: ""
---

Định lý chuẩn bị biến các câu hỏi về $\mathcal{O}_n$ thành các câu hỏi về các đa thức trên $\mathcal{O}_{n - 1}$. Vậy ta có thể chứng minh các định lý bằng quy nạp theo $n$. Vành $\mathcal{O}_0 = \mathbb{C}$ là một trường, và mỗi bước thêm một biến. @fig:wprp-induction cho thấy sơ đồ của mục này. Mục tiếp theo dùng cùng các bước đó.

::: figure fig:wprp-induction {fig=n15-wprp-induction width=1.0}
Phép quy nạp theo số biến. Hai định lý ở bên trái, cho $n - 1$ biến, chuyển sang các đa thức theo $z_n$, và phép chia cho một đa thức Weierstrass chuyển từ các đa thức sang $\mathcal{O}_n$.
:::

Trước hết ta so sánh các nhân tử của $W$ trong hai vành $\mathcal{O}_{n - 1}[z_n]$ và $\mathcal{O}_n$. Vành thứ hai lớn hơn. Vành này có nhiều phần tử khả nghịch hơn, và có thể có nhiều cách phân tích hơn.

::: lemma lem:wprp-factors (Các nhân tử của một đa thức Weierstrass) {lean="none: dựa trên thm:wprp-preparation"}
Cho $W$ là một đa thức Weierstrass theo $z_n$ có bậc $k \ge 1$.

1. Nếu $W = gh$ với các đa thức monic $g, h \in \mathcal{O}_{n - 1}[z_n]$, thì $g$ và $h$ là các đa thức Weierstrass.
2. Nếu $W = gh$ với $g, h \in \mathcal{O}_n$, thì $g = vW_1$ và $h = v^{-1}W_2$ với một phần tử khả nghịch $v$ và các đa thức Weierstrass $W_1, W_2$, và $W = W_1W_2$.
3. Đa thức $W$ bất khả quy trong $\mathcal{O}_n$ khi và chỉ khi $W$ bất khả quy trong $\mathcal{O}_{n - 1}[z_n]$.
4. Nếu $W$ là một phần tử nguyên tố của $\mathcal{O}_{n - 1}[z_n]$, thì $W$ là một phần tử nguyên tố của $\mathcal{O}_n$.
:::

::: proof
1. Với $z' = 0$, ta được $z_n^k = g(0, z_n)h(0, z_n)$ với các nhân tử monic trong $\mathbb{C}[z_n]$. Vậy các nhân tử này là các lũy thừa của $z_n$, và các hệ số còn lại của $g$ và $h$ bằng $0$ tại $z' = 0$.
2. Vì $W$ chính quy theo $z_n$, cả $g$ và $h$ cũng chính quy theo $z_n$. Theo @thm:wprp-preparation, $g = vW_1$ và $h = v_2W_2$ với các phần tử khả nghịch $v, v_2$. Vậy $W = (vv_2)(W_1W_2)$, và $W_1W_2$ là một đa thức Weierstrass. Tính duy nhất trong định lý chuẩn bị cho ta $vv_2 = 1$ và $W = W_1W_2$.
3. Giả sử $W = gh$ với hai phần tử không khả nghịch của $\mathcal{O}_n$. Khi đó các bậc của $W_1$ và $W_2$ trong phần 2 ít nhất là 1. Vậy $W = W_1W_2$ là một sự phân tích trong $\mathcal{O}_{n - 1}[z_n]$, và các nhân tử của nó không khả nghịch trong vành này. Theo chiều ngược lại, giả sử $W = gh$ trong $\mathcal{O}_{n - 1}[z_n]$ với các nhân tử không khả nghịch. Tích của các hệ số cao nhất là 1, nên ta có thể làm cho $g$ và $h$ trở thành monic. Không nhân tử nào bằng 1, nên cả hai có bậc ít nhất là 1. Theo phần 1, cả hai là các đa thức Weierstrass, và chúng không khả nghịch trong $\mathcal{O}_n$.
4. Giả sử $W$ chia hết $gh$ trong $\mathcal{O}_n$. Chia cho $W$: $g = q_1W + r_1$ và $h = q_2W + r_2$. Khi đó $W$ chia hết $r_1r_2$ trong $\mathcal{O}_n$, và theo @cor:wprp-polynomial-quotient, cũng chia hết trong $\mathcal{O}_{n - 1}[z_n]$. Vậy $W$ chia hết $r_1$ hoặc $r_2$, và khi đó $W$ chia hết $g$ hoặc $h$. Phần tử $W$ không khả nghịch, vì $W(0) = 0$.
:::

::: theorem thm:wprp-noetherian (Vành các mầm là vành Noether và là miền phân tích duy nhất) {lean="none: dựa trên thm:wprp-division"}
Với mỗi $n \ge 0$, vành $\mathcal{O}_n$ là vành Noether, và là một miền phân tích duy nhất.
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$, vành này là một trường. Cho $n \ge 1$, và giả sử định lý đúng cho $\mathcal{O}_{n - 1}$.

*Tính Noether.* Cho $I \ne 0$ là một iđêan của $\mathcal{O}_n$. Theo @lem:wprp-regular, ta có thể chọn các tọa độ tuyến tính sao cho $I$ chứa một mầm chính quy theo $z_n$. Theo @thm:wprp-preparation, $I$ chứa đa thức Weierstrass $W$ của mầm này, có một bậc $k$ nào đó. Các đa thức theo $z_n$ có bậc nhỏ hơn $k$ tạo thành một môđun trên $\mathcal{O}_{n - 1}$ đẳng cấu với $\mathcal{O}_{n - 1}^k$. Môđun này là Noether theo @cor:noeth-direct-sum. Vậy môđun con $M' = \{r \in I : r \text{ là một đa thức bậc nhỏ hơn } k\}$ của nó có hữu hạn phần tử sinh $R_1, \dots, R_s$ trên $\mathcal{O}_{n - 1}$. Cho $g \in I$, và chia: $g = qW + r$. Khi đó $r = g - qW \in I$, nên $r \in M'$. Do đó $W, R_1, \dots, R_s$ sinh ra $I$.

*Sự phân tích duy nhất.* Bây giờ $\mathcal{O}_n$ là một miền nguyên Noether. Theo @prop:noeth-factorization-exists, mỗi phần tử khác $0$ và không khả nghịch là một tích của các phần tử bất khả quy. Theo @prop:ufd-prime-criterion, ta phải chỉ ra rằng mỗi phần tử bất khả quy $f$ là một phần tử nguyên tố. Trong các tọa độ tuyến tính thích hợp, $f = uW$ với một phần tử khả nghịch $u$, và $W$ cũng bất khả quy. Theo @lem:wprp-factors, $W$ bất khả quy trong $\mathcal{O}_{n - 1}[z_n]$. Vành này là một miền phân tích duy nhất theo @thm:pring-ufd, nên $W$ là một phần tử nguyên tố của vành này. Theo @lem:wprp-factors, $W$ là một phần tử nguyên tố của $\mathcal{O}_n$, và $f$ cũng vậy.
:::

::: corollary cor:wprp-dimension (Chiều và tính chính quy) {lean="none: dựa trên thm:wprp-noetherian"}
Vành $\mathcal{O}_n$ là một [[regular-local-ring|vành địa phương chính quy]] có chiều $n$, với hệ tham số chính quy $z_1, \dots, z_n$. Vành này đóng nguyên trong trường các thương của nó.
:::

::: proof
Cho $0 \le j \le n$. Ánh xạ $f \mapsto f(0, \dots, 0, z_{j + 1}, \dots, z_n)$ từ $\mathcal{O}_n$ lên vành các mầm theo $n - j$ biến cuối có hạt nhân $(z_1, \dots, z_j)$. Thật vậy, mỗi số hạng của một chuỗi thuộc hạt nhân chứa một trong $j$ biến đầu tiên, và ta gom các số hạng như trong chứng minh của @prop:wprp-ring. Vậy $(z_1, \dots, z_j)$ là một iđêan nguyên tố, và
$$ 0 \subset (z_1) \subset (z_1, z_2) \subset \dots \subset (z_1, \dots, z_n) = \mathfrak{m}_n $$
là một dây chuyền gồm $n + 1$ iđêan nguyên tố khác nhau. Vậy $\dim \mathcal{O}_n \ge n$. Iđêan $\mathfrak{m}_n$ có $n$ phần tử sinh, nên $\dim \mathcal{O}_n \le n$ theo @thm:kpit-height. Đây là điều kiện trong @def:rlr-regular-local và @def:rlr-regular-parameters. Một miền phân tích duy nhất là đóng nguyên theo @prop:intx-ufd-normal.
:::

## Đa thức bất khả quy và mầm bất khả quy

Một đa thức Weierstrass với các hệ số trong $\mathbb{C}[z]$ có thể bất khả quy trong $\mathbb{C}[z, w]$ mà vẫn tách thành nhân tử trong $\mathcal{O}_2$.

::: example ex:wprp-split (Đường cong $w^2 = z^2 + z^3$)
Số nhân tử của $W = w^2 - z^2 - z^3$ phụ thuộc vào vành. Trong $\mathbb{C}[z, w]$, đa thức này bất khả quy: một sự phân tích phải là $(w - a)(w + a)$ với một đa thức $a(z)$ và $a^2 = z^2(1 + z)$, nhưng $1 + z$ không phải là một bình phương. Trong $\mathcal{O}_2$, mầm $1 + z$ có căn bậc hai $\sqrt{1 + z} = 1 + \frac{z}{2} - \cdots$, và
$$ w^2 - z^2 - z^3 = \left( w - z\sqrt{1 + z} \right) \left( w + z\sqrt{1 + z} \right) . $$
Ở gần $0$, đường cong trong @fig:wprp-split có hai nhánh, $w = \pm(z + \frac{z^2}{2} - \cdots)$. Với $z < 0$, hai nhánh gặp lại nhau tại điểm $(-1, 0)$ và tạo thành một vòng kín. Một mầm chỉ thấy chỗ cắt nhau.
:::

::: figure fig:wprp-split {fig=n15-wprp-split width=0.9}
Các điểm thực của $w^2 = z^2 + z^3$. Bên trái: toàn bộ đường cong là một đường cong duy nhất tự cắt tại $0$. Bên phải: trong một hình vuông nhỏ quanh $0$ có hai nhánh trơn với các tiếp tuyến $w = z$ và $w = -z$.
:::

Mầm $w^2 - z^3$ bất khả quy. Một sự phân tích sẽ cho ta $a \in \mathcal{O}_1$ với $a^2 = z^3$, nhưng cấp của một bình phương là số chẵn.

## Nhân tử chung tại các điểm ở gần

Một hàm $f$ chỉnh hình ở gần $0$ có một mầm $f_c$ tại mỗi điểm $c$ gần $0$. Những tính chất nào của $f_0$ chuyển sang $f_c$? Tính chất không có nhân tử chung là một tính chất như vậy.

::: proposition prop:wprp-coprime (Các mầm nguyên tố cùng nhau vẫn nguyên tố cùng nhau) {lean="none: dựa trên thm:wprp-noetherian"}
Cho $f$ và $g$ chỉnh hình ở gần $0 \in \mathbb{C}^n$, và giả sử các mầm $f_0$ và $g_0$ không có nhân tử chung nào trong $\mathcal{O}_n$ ngoài các phần tử khả nghịch. Khi đó có một lân cận $V$ của $0$ sao cho với mỗi $c \in V$, các mầm $f_c$ và $g_c$ không có nhân tử chung nào trong $\mathcal{O}_{n, c}$ ngoài các phần tử khả nghịch.
:::

::: proof
Nếu $f_0 = 0$, thì $g_0$ khả nghịch, và $g_c$ khả nghịch với $c$ gần $0$. Lập luận tương tự áp dụng được nếu một trong hai mầm khả nghịch. Vậy giả sử cả hai mầm đều khác $0$ và không khả nghịch. Trong các tọa độ tuyến tính thích hợp, cả hai chính quy theo $z_n$, và sai khác các phần tử khả nghịch, chúng là các đa thức Weierstrass $W_1$ và $W_2$. Gọi $K$ là trường các thương của $R = \mathcal{O}_{n - 1}$.

*Một phương trình không chứa $z_n$.* Phân tích $W_1$ và $W_2$ thành các phần tử bất khả quy của $R[z_n]$. Tích của các hệ số cao nhất là 1, nên ta có thể lấy mọi nhân tử là monic. Theo @lem:wprp-factors, các nhân tử này là các đa thức Weierstrass, và theo @prop:pring-irreducible-over-fraction-field, chúng bất khả quy trong $K[z_n]$. Giả sử $W_1$ và $W_2$ có một nhân tử bất khả quy chung trong $K[z_n]$. Khi đó một nhân tử của $W_1$ và một nhân tử của $W_2$ trong $R[z_n]$ bằng nhau sai khác một phần tử của $K$, và vì cả hai đều monic, chúng bằng nhau. Vậy đa thức Weierstrass này, có bậc ít nhất là 1, là một nhân tử chung trong $\mathcal{O}_n$. Điều này mâu thuẫn với giả thiết. Vậy $W_1$ và $W_2$ nguyên tố cùng nhau trong $K[z_n]$, và $AW_1 + BW_2 = 1$ với $A, B \in K[z_n]$. Ta nhân với một mẫu số chung:
$$ A_1W_1 + B_1W_2 = h , \qquad A_1, B_1 \in R[z_n], \quad 0 \ne h \in \mathcal{O}_{n - 1} . $$ {#eq:wprp-bezout}

*Các điểm ở gần.* Chọn một đa đĩa $V = V' \times D$ sao cho trên đó mọi hàm đều chỉnh hình và @eq:wprp-bezout đúng, và sao cho trên đó $f$ và $g$ là $W_1$ và $W_2$ nhân với các hàm không có không điểm. Cho $c = (c', c_n) \in V$, và cho $p \in \mathcal{O}_{n, c}$ là một nhân tử chung của $f_c$ và $g_c$ với $p(c) = 0$. Theo @eq:wprp-bezout, $p$ chia hết $h$ trong $\mathcal{O}_{n, c}$. Mầm $p$ cũng chia hết $W_1$. Đa thức $W_1(c', \cdot)$ là monic, nên không đồng nhất bằng $0$, và $p$ chính quy theo $z_n$ tại $c$ với một cấp $\ge 1$. Theo @lem:wprp-good, với mỗi $z'$ gần $c'$, hàm $p(z', \cdot)$ có một không điểm gần $c_n$. Vậy $h(z') = 0$ với mỗi $z'$ gần $c'$. Theo @thm:hsev-identity, $h = 0$ trên $V'$, và ta gặp mâu thuẫn.
:::

Có thể lấy hàm $h$ là [[resultant|kết thức]] của $W_1$ và $W_2$. Với $w^2 - z$ và $w - z$, đó là $h = z^2 - z$. Hàm này bằng $0$ tại $z = 0$ và $z = 1$, nơi hai hàm có một không điểm chung.

Các mầm bất khả quy không có tính chất này.

::: example ex:wprp-umbrella (Một mầm bất khả quy tách thành nhân tử tại các điểm ở gần)
Cho $f = z^2 - wv^2$ với các tọa độ $(w, v, z)$ của $\mathbb{C}^3$. Đây là một đa thức Weierstrass theo $z$. Một sự phân tích tại $0$ phải là $(z - a)(z + a)$ với $a^2 = wv^2$, nhưng $wv^2$ có cấp lẻ là 3. Vậy $f_0$ bất khả quy. Tại điểm $c = (w_0, 0, 0)$ với $w_0 \ne 0$, có một căn bậc hai chỉnh hình $\sqrt{w}$, và $f_c = (z - v\sqrt{w})(z + v\sqrt{w})$ có hai nhân tử không khả nghịch. Mỗi lân cận của $0$ đều chứa những điểm như vậy. Hai nhân tử tại $c$ nguyên tố cùng nhau.
:::

## Vành các mầm hàm trơn

Định lý dùng đến tính chỉnh hình của các hàm. Gọi $\mathcal{E}$ là vành các mầm tại $0$ của các hàm thuộc lớp $C^\infty$ trên $\mathbb{R}$, nhận giá trị phức. Từ $f(x) - f(0) = x \int_0^1 f'(tx) \, dt$, ta thấy rằng $\mathcal{E}$ là một vành địa phương với iđêan tối đại $(x)$. Gọi $J$ là iđêan gồm các mầm có đạo hàm mọi cấp bằng $0$ tại $0$. Iđêan này chứa mầm của $e^{-1/x^2}$, với giá trị $0$ tại $x = 0$, nên $J \ne 0$. Nếu $f \in J$, thì $f = xg$ với $g \in \mathcal{E}$, và chuỗi Taylor của $g$ cũng bằng $0$. Vậy $J = xJ$. Nếu $J$ có hữu hạn phần tử sinh, thì $J = 0$ theo @thm:jrad-nakayama. Vậy $\mathcal{E}$ không phải là vành Noether.

::: check chk:wprp-noetherian
1. Mầm $w^2 - z^5$ có bất khả quy trong $\mathcal{O}_2$ không? Còn mầm $w^2 - z^4$ thì sao?
2. Vì sao một mầm thuộc $\mathcal{O}_1$ chỉ có thể có một nhân tử bất khả quy, sai khác các phần tử khả nghịch?
:::
