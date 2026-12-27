---
title: Chọn một môđun
source: content/T1-elementary-number-theory/12-olympiad-methods/05-oly-moduli.md
source_hash: "664da82a"
translator: agent
reviewed_by: ""
---

Nhiều phương trình olympic vô nghiệm vì hai vế không bao giờ bằng nhau modulo một số $m$ nào đó. Công việc nằm ở chỗ tìm $m$. Một môđun tốt làm cho các lũy thừa trong phương trình chỉ nhận một vài giá trị.

## Các bảng nhỏ

Các số chính phương modulo 3, 4, 8 và 16 là
$$
\{0, 1\}, \quad \{0, 1\}, \quad \{0, 1, 4\}, \quad \{0, 1, 4, 9\} ,
$$
và các lũy thừa bậc bốn modulo 16 chỉ là 0 và 1. Vậy một tổng của hai số chính phương không bao giờ là $3 \pmod 4$, một tổng của ba số chính phương không bao giờ là $7 \pmod 8$, và một tổng của nhiều nhất mười bốn lũy thừa bậc bốn không bao giờ là $15 \pmod{16}$. Với lập phương, các môđun nhỏ tốt nhất là 7 và 9.

::: proposition prop:oly-cubes-mod-9 (Lập phương modulo 7 và 9)
Với mọi số nguyên $x$, lập phương $x^3$ là $0$, $1$ hoặc $-1$ modulo 7, và cũng vậy modulo 9.
:::

::: proof
Cho $m = 7$ hoặc $m = 9$. Cả hai môđun đều có căn nguyên thủy, và $\varphi(m) = 6$ trong cả hai trường hợp. Nếu $\gcd(x, m) = 1$, thì $(x^3)^2 = x^6 \equiv 1 \pmod m$ theo định lý Euler. Trong một nhóm cyclic, các phần tử duy nhất có bình phương bằng 1 là $1$ và $-1$, nên $x^3 \equiv \pm 1$. Nếu $7 \mid x$, thì $x^3 \equiv 0 \pmod 7$. Nếu $3 \mid x$, thì $27 \mid x^3$, nên $x^3 \equiv 0 \pmod 9$.
:::

::: lean prop:oly-cubes-mod-9
:::

@fig:oly-cubes-mod-9 cho thấy hai ánh xạ $x \mapsto x^3$.

::: figure fig:oly-cubes-mod-9 {fig=t1-oly-cubes-mod-9 width=0.85}
Ánh xạ $x \mapsto x^3$ modulo 7 (bên trái) và modulo 9 (bên phải). Mỗi mũi tên đi từ một thặng dư $x$ ở hàng trên tới $x^3$ ở hàng dưới. Mọi mũi tên đều rơi vào $0$, $1$ hoặc $-1$.
:::

Lý do trong chứng minh là tổng quát. Nếu các phần tử khả nghịch modulo $m$ tạo thành một nhóm cyclic cấp $\varphi(m)$, thì các lũy thừa bậc $k$ của các phần tử khả nghịch tạo thành một nhóm con có chỉ số $\gcd(k, \varphi(m))$. Vậy ta muốn $k$ có chung một thừa số lớn với $\varphi(m)$. Nếu nhóm không cyclic, thì số mũ $\lambda_C(m)$ của @def:ord-carmichael mới là điều quan trọng: một lũy thừa bậc $k$ của một phần tử khả nghịch có cấp chia hết $\lambda_C(m)/\gcd(k, \lambda_C(m))$. Với số chính phương, $\lambda_C(8) = 2$ làm cho mọi số chính phương lẻ đều là $1 \pmod 8$. Với lũy thừa bậc bốn, $\lambda_C(16) = 4$ làm cho mọi lũy thừa bậc bốn lẻ đều là $1 \pmod{16}$. Với lũy thừa bậc năm, số nguyên tố 11 có $\varphi(11) = 10$, và các lũy thừa bậc năm modulo 11 chỉ là $0$ và $\pm 1$. Tóm lại, với các lũy thừa bậc $k$, hãy thử một số nguyên tố $p \equiv 1 \pmod k$ hoặc một lũy thừa nguyên tố có $\lambda_C(m)$ là một bội nhỏ của $k$.

::: example ex:oly-three-cubes (Tổng của ba lập phương)
Theo @prop:oly-cubes-mod-9, một tổng $x^3 + y^3 + z^3$ modulo 9 là tổng của ba số trong $\{0, 1, -1\}$, nên nó nằm trong $\{0, \pm 1, \pm 2, \pm 3\}$. Do đó không số nguyên $n \equiv \pm 4 \pmod 9$ nào là tổng của ba lập phương. Không đồng dư nào loại trừ được $n$ nào khác, và người ta đặt giả thuyết rằng mọi $n$ khác đều là tổng của ba lập phương. Hai trường hợp cuối cùng dưới 100 được tìm ra bằng máy tính: năm 2019 Booker tìm ra
$$
33 = 8866128975287528^3 + (-8778405442862239)^3 + (-2736111468807040)^3
$$
[@booker2019], và năm 2021 Booker và Sutherland tìm ra 42 [@booker2021].
:::

## Khi không môđun nào dùng được

Một đồng dư chỉ có thể chứng tỏ rằng một phương trình vô nghiệm. Nếu phương trình có nghiệm, thì không môđun nào loại trừ được nó, và đồng dư phải được kết hợp với một lập luận về độ lớn hoặc một phép phân tích thừa số. Tìm mọi số nguyên dương $x$, $y$ với
$$
3^x - 2^y = 1 .
$$
Các nghiệm $(1, 1)$ và $(2, 3)$ cho thấy rằng một đồng dư không thể hoàn tất chứng minh. Nếu $y = 1$, thì $x = 1$. Nếu $y \geq 2$, thì $3^x \equiv 1 \pmod 4$, nên $x$ chẵn, $x = 2t$. Khi đó
$$
(3^t - 1)(3^t + 1) = 2^y ,
$$
nên cả hai thừa số đều là lũy thừa của 2 và hơn kém nhau 2. Chúng phải là 2 và 4, nên $t = 1$ và $(x, y) = (2, 3)$.

Ở đây đồng dư modulo 4 tìm ra phép phân tích thừa số, và độ lớn của các thừa số hoàn tất chứng minh. Năm 1844 Catalan phát biểu rằng 8 và 9 là hai lũy thừa liên tiếp duy nhất [@catalan1844]. Mihăilescu chứng minh điều này năm 2002, bằng một lập luận từ các trường chia đường tròn [@mihailescu2004].

::: check chk:oly-moduli
1. Chứng minh rằng $x^3 + y^3 = 7z + 3$ không có nghiệm nguyên.
2. Chứng minh rằng $x^2 + y^2 + z^2 = 8w + 7$ không có nghiệm nguyên.
3. Tìm mọi số nguyên $x \geq 1$ và $y \geq 0$ với $2^x - 3^y = 1$.
:::
