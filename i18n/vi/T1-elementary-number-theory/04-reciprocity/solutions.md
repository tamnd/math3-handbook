---
title: Lời giải
source: content/T1-elementary-number-theory/04-reciprocity/solutions.md
source_hash: "3e521f12"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rcp-statement
1. $\left(\frac{13}{17}\right) = \left(\frac{17}{13}\right) = \left(\frac{4}{13}\right) = 1$. Cả 7 và 19 đều $\equiv 3 \pmod 4$, nên $\left(\frac{7}{19}\right) = -\left(\frac{19}{7}\right) = -\left(\frac{5}{7}\right) = -\left(\frac{2}{5}\right) = 1$. Còn $-46 \equiv 5 \pmod{17}$, với $\left(\frac{5}{17}\right) = \left(\frac{2}{5}\right) = -1$.
2. Có. $\left(\frac{2}{71}\right) = 1$ vì $71 \equiv 7 \pmod 8$, $\left(\frac{3}{71}\right) = -\left(\frac{2}{3}\right) = 1$, và $\left(\frac{5}{71}\right) = \left(\frac{1}{5}\right) = 1$.
3. Với $p = 2$, với $p = 3$ (khi đó $-3 \equiv 0$), và với các số nguyên tố $p \equiv 1 \pmod 3$. Với $p > 3$, $\left(\frac{-3}{p}\right) = \left(\frac{p}{3}\right)$, như @exr:rcp-minus-three chỉ ra.
:::

::: answer chk:rcp-eisenstein
1. Các giá trị $\lfloor 3k/11 \rfloor$ với $k = 1, \dots, 5$ là $0, 0, 0, 1, 1$, nên $T = 2$ và $\left(\frac{3}{11}\right) = 1$. Thật vậy $5^2 = 25 \equiv 3$.
2. Các giá trị $\lfloor 11k/7 \rfloor$ với $k = 1, 2, 3$ là $1, 3, 4$, nên $T = 8$ và $\left(\frac{11}{7}\right) = 1$. Đây là 8 điểm nằm dưới đường chéo trong @fig:rcp-opening.
:::

::: answer chk:rcp-lattice
1. Hình chữ nhật có các điểm $(1, 1)$, $(1, 2)$, $(1, 3)$. Đường chéo $3y = 7x$ có độ cao $7/3$ tại $x = 1$, nên có 2 điểm nằm dưới nó và 1 điểm nằm trên. Tổng 3 là số lẻ, và thật vậy $\left(\frac{3}{7}\right) = -1$, $\left(\frac{7}{3}\right) = 1$.
2. $\sum_{k=1}^{5} \lfloor 13k/11 \rfloor = 1 + 2 + 3 + 4 + 5 = 15$ và $\sum_{l=1}^{6} \lfloor 11l/13 \rfloor = 0 + 1 + 2 + 3 + 4 + 5 = 15$. Tổng $30 = 5 \cdot 6$ khớp với mệnh đề, và tích của các ký hiệu là $(-1)^{30} = 1$.
:::

::: answer chk:rcp-gauss-sums
1. Các số chính phương modulo 7 là 1, 2, 4, nên $g = \zeta + \zeta^2 - \zeta^3 + \zeta^4 - \zeta^5 - \zeta^6$. Vì $7 \equiv 3 \pmod 4$ nên $g^2 = -7$.
2. Tổng là $\zeta^2 - \zeta^4 - \zeta^6 + \zeta^8 = \zeta^2 - \zeta^4 - \zeta + \zeta^3 = -g$, và $\left(\frac{2}{5}\right) = -1$.
3. Các số hạng $\left(\frac{a(1 - a)}{5}\right)$ với $a = 0, \dots, 4$ là $0, 0, -1, 1, -1$, vì $a(1 - a) \equiv 0, 0, 3, 4, 3$. Vậy $c_1 = -1 = -\varepsilon$.
:::

::: answer chk:rcp-gauss-proof
1. $(1 + x)^3 = 1 + 3x + 3x^2 + x^3 \equiv 1 + x^3 \pmod 3$.
2. $p^* = -3 \equiv 2 \pmod 5$ và $(p^*)^2 = 4 \equiv -1$. Chứng minh cho $\left(\frac{5}{3}\right) = \left(\frac{-3}{5}\right) = -1$, và thật vậy $5 \equiv 2$ không là số chính phương modulo 3.
:::

::: answer chk:rcp-jacobi
1. Theo các quy tắc: $\left(\frac{21}{55}\right) = \left(\frac{55}{21}\right) = \left(\frac{13}{21}\right) = \left(\frac{21}{13}\right) = \left(\frac{8}{13}\right) = \left(\frac{2}{13}\right)^3 = -1$. Theo định nghĩa: $\left(\frac{21}{5}\right) \left(\frac{21}{11}\right) = \left(\frac{1}{5}\right) \left(\frac{10}{11}\right) = 1 \cdot (-1) = -1$.
2. $21 \equiv 5 \pmod 8$, nên $\left(\frac{2}{21}\right) = -1$. Vậy 2 không là số chính phương modulo 21; thực ra nó không là số chính phương modulo 3.
3. Định nghĩa nhân các ký hiệu Legendre theo các ước nguyên tố của $n$, và các ký hiệu này chỉ được định nghĩa cho số nguyên tố lẻ. Việc phân tích thừa số cần $n \geq 1$, và $n = 1$ cho tích rỗng bằng 1.
:::

::: answer chk:rcp-applications
1. 3, 7, 13, 19, 31 và 37: số nguyên tố 3 và các số nguyên tố $\equiv 1 \pmod 3$.
2. $37 = 5^2 + 3 \cdot 2^2$ và $43 = 4^2 + 3 \cdot 3^2$.
3. Với $F_1 = 5$: $3^2 = 9 \equiv -1 \pmod 5$. Với $F_2 = 17$: $3^4 = 81 \equiv -4$, nên $3^8 \equiv 16 \equiv -1 \pmod{17}$.
:::

## Bài tập

::: solution exr:rcp-compute
$\left(\frac{17}{101}\right) = \left(\frac{101}{17}\right) = \left(\frac{16}{17}\right) = 1$. $\left(\frac{71}{73}\right) = \left(\frac{73}{71}\right) = \left(\frac{2}{71}\right) = 1$, vì $71 \equiv 7 \pmod 8$. Với ký hiệu thứ ba, $\left(\frac{-1}{31}\right) = -1$, $\left(\frac{3}{31}\right) = -\left(\frac{31}{3}\right) = -1$ và $\left(\frac{7}{31}\right) = -\left(\frac{3}{7}\right) = \left(\frac{7}{3}\right) = 1$. Vậy $\left(\frac{-21}{31}\right) = 1$, và thật vậy $14^2 = 196 \equiv -21 \pmod{31}$.
:::

::: solution exr:rcp-minus-three
$\left(\frac{-3}{p}\right) = \left(\frac{-1}{p}\right) \left(\frac{3}{p}\right) = (-1)^{(p-1)/2} \cdot (-1)^{(p-1)/2} \left(\frac{p}{3}\right) = \left(\frac{p}{3}\right)$. Vậy $-3$ là số chính phương khi và chỉ khi $p \equiv 1 \pmod 3$. Các số nguyên tố như vậy nhỏ hơn 50 là 7, 13, 19, 31, 37 và 43.
:::

::: solution exr:rcp-gauss-five
Vì $\zeta^4 = \bar\zeta$ và $\zeta^3 = \overline{\zeta^2}$ nên ta có $\zeta + \zeta^4 = 2\cos 72^\circ$ và $\zeta^2 + \zeta^3 = 2\cos 144^\circ$. Mà $\cos 144^\circ = -\cos 36^\circ = -(\sqrt 5 + 1)/4$. Vậy $g = (\sqrt 5 - 1)/2 + (\sqrt 5 + 1)/2 = \sqrt 5$.
:::

::: solution exr:rcp-eisenstein-compute
Với $(5/11)$, các giá trị $\lfloor 5k/11 \rfloor$, $k = 1, \dots, 5$, là $0, 0, 1, 1, 2$. Vậy $T = 4$ và ký hiệu bằng 1; thật vậy $4^2 = 16 \equiv 5$. Với $(3/13)$, các giá trị $\lfloor 3k/13 \rfloor$, $k = 1, \dots, 6$, là $0, 0, 0, 0, 1, 1$. Vậy $T = 2$ và ký hiệu bằng 1; thật vậy $4^2 = 16 \equiv 3$.
:::

::: solution exr:rcp-seven
Theo luật thuận nghịch $\left(\frac{7}{p}\right) = (-1)^{(p-1)/2} \left(\frac{p}{7}\right)$, và các số chính phương modulo 7 là 1, 2, 4. Nếu $p \equiv 1 \pmod 4$, ta cần $p \equiv 1, 2, 4 \pmod 7$, điều này cho $p \equiv 1, 9, 25 \pmod{28}$. Nếu $p \equiv 3 \pmod 4$, ta cần $p \equiv 3, 5, 6 \pmod 7$, điều này cho $p \equiv 3, 19, 27 \pmod{28}$. Sáu lớp đó là $\pm 1$, $\pm 3$, $\pm 9$ modulo 28.
:::

::: solution exr:rcp-ten
$\left(\frac{10}{p}\right) = \left(\frac{2}{p}\right) \left(\frac{5}{p}\right)$, với $\left(\frac{2}{p}\right) = 1$ khi $p \equiv \pm 1 \pmod 8$ và $\left(\frac{5}{p}\right) = 1$ khi $p \equiv \pm 1 \pmod 5$. Tích bằng 1 khi cả hai thừa số bằng 1, điều này cho $p \equiv 1, 9, 31, 39 \pmod{40}$, hoặc cả hai bằng $-1$, điều này cho $p \equiv 3, 13, 27, 37 \pmod{40}$. Vậy 10 là số chính phương khi $p \equiv \pm 1, \pm 3, \pm 9, \pm 13 \pmod{40}$.
:::

::: solution exr:rcp-jacobi-compute
$2024 = 8 \cdot 253$ và $10007 \equiv 7 \pmod 8$, nên ba lần chia đôi giữ nguyên $t = 1$. Các cặp là $(253, 10007)$; rồi $(140, 253)$ sau phép đảo, vì $253 \equiv 1 \pmod 4$; rồi $(35, 253)$ sau hai lần chia đôi; rồi $(8, 35)$ sau phép đảo. Vì $35 \equiv 3 \pmod 8$ nên ba lần chia đôi cho $t = -1$ và cặp $(1, 35)$. Kết quả là $-1$. Vì 10007 là số nguyên tố, đây là một ký hiệu Legendre, và 2024 không là số chính phương modulo 10007.
:::

::: solution exr:rcp-jacobi-21
$\left(\frac{a}{21}\right) = \left(\frac{a}{3}\right) \left(\frac{a}{7}\right)$ bằng 1 với $a = 1, 4, 5, 16, 17, 20$. Bình phương của mười hai phần tử khả nghịch là 1, 4 và 16. Các phần tử khả nghịch 5, 17 và 20 chỉ nằm trong danh sách thứ nhất: với chúng cả hai thừa số đều bằng $-1$.
:::

::: solution exr:rcp-8k3
$P = p_1 \cdots p_r$ lẻ, nên $P^2 \equiv 1$ và $N \equiv 3 \pmod 8$. Một số nguyên tố $q \mid N$ là số lẻ và có $P^2 \equiv -2 \pmod q$, nên $\left(\frac{-2}{q}\right) = \left(\frac{-1}{q}\right) \left(\frac{2}{q}\right) = 1$. Hai thừa số bằng nhau khi và chỉ khi $q \equiv 1, 3 \pmod 8$. Nếu mọi ước nguyên tố đều $\equiv 1 \pmod 8$ thì $N \equiv 1$. Vậy có một $q \equiv 3 \pmod 8$ chia hết $N$, và $q$ không phải là một $p_i$, vì khi đó $q \mid 2$. Bắt đầu với $p_1 = 3$ và lặp lại.
:::

::: solution exr:rcp-5k4
$N$ lẻ và $N \equiv -1 \pmod 5$. Một số nguyên tố $q \mid N$ là số lẻ, $q \neq 5$, và $q > n$, vì $q \leq n$ sẽ cho $q \mid n!$ và $q \mid 1$. Từ $5 (n!)^2 \equiv 1 \pmod q$ ta có $\left(\frac{5}{q}\right) = \left(\frac{5 (n!)^2}{q}\right) = 1$. Theo luật thuận nghịch $\left(\frac{q}{5}\right) = 1$, nên $q \equiv \pm 1 \pmod 5$. Nếu mọi ước nguyên tố đều $\equiv 1$ thì $N \equiv 1 \pmod 5$. Vậy có một ước nguyên tố $\equiv 4 \pmod 5$, và nó lớn hơn $n$. Vì $n$ tùy ý nên có vô hạn số nguyên tố như vậy.
:::

::: solution exr:rcp-test-pairs
Có 167 số nguyên tố lẻ nhỏ hơn 1000 và $\binom{167}{2} = 13861$ cặp. Trong các số nguyên tố đó, 87 số $\equiv 3 \pmod 4$, điều này cho $\binom{87}{2} = 3741$ cặp có hai ký hiệu trái dấu. Một chương trình liệt kê các số nguyên tố bằng một cái sàng, tính mỗi ký hiệu dưới dạng $a^{(p-1)/2} \bmod p$ bằng bình phương liên tiếp, và so sánh $\left(\frac{p}{q}\right) \left(\frac{q}{p}\right)$ với $(-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}$. `TestReciprocity` trong `jacobi_test.go` làm điều tương tự với hàm `Legendre` của Chương 3.
:::

::: solution exr:rcp-gauss-square-direct
1. $g_b g_{-b} = \left(\frac{b}{p}\right) \left(\frac{-b}{p}\right) g^2 = \left(\frac{-1}{p}\right) g^2$, vì $\left(\frac{b}{p}\right)^2 = 1$.
2. $\sum_b g_b g_{-b} = \sum_{a, c} \left(\frac{ac}{p}\right) \sum_{b=1}^{p-1} \zeta^{b(a-c)}$. Tổng bên trong bằng $p - 1$ nếu $a = c$ và bằng $-1$ trong trường hợp còn lại, vì tổng các căn bậc $p$ của đơn vị bằng 0.
3. Các số hạng với $a = c$ cho $(p - 1)(p - 1)$. Các số hạng với $a \neq c$ cho $-\sum_{a \neq c} \left(\frac{ac}{p}\right) = -\bigl(\sum_a \left(\frac{a}{p}\right)\bigr)^2 + (p - 1) = p - 1$. Tổng cộng là $p(p - 1)$. Kết hợp với phần 1, $(p - 1) \left(\frac{-1}{p}\right) g^2 = p(p - 1)$, nên $g^2 = \left(\frac{-1}{p}\right) p$.
:::

::: solution exr:rcp-squares-count
1. Các phép dịch lập thành một nhóm cyclic cấp $q$, nên mỗi quỹ đạo nghiệm có 1 hoặc $q$ phần tử. Các quỹ đạo có một phần tử là các nghiệm hằng $(x, \dots, x)$ với $q x^2 \equiv 1 \pmod p$. Có $1 + \left(\frac{q^{-1}}{p}\right) = 1 + \left(\frac{q}{p}\right)$ nghiệm như vậy. Vậy $N \equiv 1 + \left(\frac{q}{p}\right) \pmod q$.
2. Theo định lý Fermat $p^{q-1} \equiv 1$, và theo tiêu chuẩn Euler $p^{(q-1)/2} \equiv \left(\frac{p}{q}\right) \pmod q$. Ngoài ra $\left(\frac{(-1)^{(q-1)/2}}{p}\right) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}$. Vậy $1 + \left(\frac{q}{p}\right) \equiv 1 + \left(\frac{p}{q}\right) (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}} \pmod q$. Cả hai vế đều bằng 0 hoặc 2 và $q \geq 3$, nên chúng bằng nhau. Đây chính là luật thuận nghịch.
:::

::: solution exr:rcp-fermat-divisors
Từ $2^{2^m} \equiv -1 \pmod q$, cấp của 2 modulo $q$ là $2^{m+1}$, nên $2^{m+1} \mid q - 1$. Vì $m \geq 2$ nên $q \equiv 1 \pmod 8$, do đó 2 là số chính phương và $2^{(q-1)/2} \equiv 1$. Khi đó cấp $2^{m+1}$ chia hết $(q - 1)/2$, và ta được điều cần chứng minh. Với $F_5$, các ước $\equiv 1 \pmod{128}$, và $641 = 5 \cdot 128 + 1$. Dưới 700, các ứng viên là 129, 257, 385, 513 và 641, và chỉ 257 và 641 là số nguyên tố. Vậy Euler chỉ cần hai phép chia thử.
:::

::: solution exr:rcp-composite-test
Viết $n = p^k m$ với $k$ lẻ và $p \nmid m$. Chọn một phi thặng dư $b$ modulo $p$, và theo định lý phần dư Trung Hoa chọn $a$ với $a \equiv b \pmod p$ và $a \equiv 1 \pmod m$. Khi đó $a$ là phần tử khả nghịch modulo $n$, và $\left(\frac{a}{n}\right) = \left(\frac{b}{p}\right)^k \left(\frac{1}{m}\right) = (-1)^k = -1$.
:::

::: solution exr:rcp-eisenstein-even
1. Nếu $r_u$ chẵn thì $(-1)^{r_u} r_u = r_u$ là số chẵn nằm giữa 2 và $p - 1$. Nếu $r_u$ lẻ thì $-r_u \equiv p - r_u$, là số chẵn nằm giữa 2 và $p - 1$. Nếu hai trong các số này trùng nhau thì $au \equiv \pm av$ và $p \mid u \mp v$. Nhưng $u - v$ có giá trị tuyệt đối nhỏ hơn $p$, và $u + v$ chẵn, nên $u + v \neq p$. Do đó $u = v$, và $(p - 1)/2$ số này lấp đầy các số chẵn.
2. Tích các $r_u$ là $\equiv \prod au = a^{(p-1)/2} \prod u$, và theo phần 1, tích các $(-1)^{r_u} r_u$ là $\equiv \prod u$. Vậy $a^{(p-1)/2} (-1)^{\sum r_u} \equiv 1$, và tiêu chuẩn Euler cho công thức thứ nhất. Vì $au$ chẵn và $p$ lẻ nên $r_u \equiv \lfloor au/p \rfloor \pmod 2$, điều này cho công thức thứ hai.
3. Với $u = 2, 4, 6$, các giá trị $\lfloor 2u/7 \rfloor$ là $0, 1, 1$, có tổng bằng 2. Vậy $\left(\frac{2}{7}\right) = 1$, và thật vậy $3^2 \equiv 2 \pmod 7$.
:::

::: solution exr:rcp-rousseau
1. Các tọa độ thứ nhất cho $((p - 1)!)^{(q-1)/2} \equiv (-1)^{(q-1)/2}$ theo định lý Wilson. Định lý Wilson modulo $q$ cũng cho $\bigl(\frac{q-1}{2}\bigr)!^2 \equiv (-1)^{(q+1)/2}$, nên các tọa độ thứ hai cho $\bigl(\frac{q-1}{2}\bigr)!^{p-1} \equiv (-1)^{\frac{p-1}{2} \cdot \frac{q+1}{2}}$.
2. Modulo $p$, các số $1 \leq x \leq (pq - 1)/2$ nguyên tố cùng nhau với $p$ gồm $(q - 1)/2$ dãy đầy đủ $1, \dots, p - 1$ và sau đó là $1, \dots, (p - 1)/2$. Tích của chúng là $\equiv (-1)^{(q-1)/2} \bigl(\frac{p-1}{2}\bigr)!$. Phải bỏ đi các bội $q, 2q, \dots, \frac{p-1}{2} q$ của $q$, có tích $q^{(p-1)/2} \bigl(\frac{p-1}{2}\bigr)! \equiv \left(\frac{q}{p}\right) \bigl(\frac{p-1}{2}\bigr)!$. Chia cho tích này ta được khẳng định modulo $p$, và khẳng định modulo $q$ cũng vậy khi đổi vai trò của $p$ và $q$.
3. Mỗi phần tử của $S$ bằng $\pm$ một phần tử của $T$, nên hai tích sai khác một dấu $\varepsilon = \pm 1$, như nhau ở cả hai tọa độ. Modulo $p$ điều này cho $\left(\frac{q}{p}\right) = \varepsilon$. Modulo $q$ nó cho $\left(\frac{p}{q}\right) = \varepsilon (-1)^{\frac{p-1}{2} \cdot \frac{q+1}{2} - \frac{p-1}{2}} = \varepsilon (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}$. Nhân hai đẳng thức lại.
:::

::: solution exr:rcp-lemmermeyer
Chứng minh thứ nhất (1801) là một phép quy nạp trên các số nguyên tố. Chứng minh thứ hai (1801) dùng các giống của dạng toàn phương nhị phân. Chứng minh thứ ba (1808) và thứ năm (1818) đếm bằng bổ đề Gauss. Chứng minh thứ tư (1811) và thứ sáu (1818) dùng tổng Gauss. Chứng minh thứ bảy và thứ tám được tìm thấy trong các bản thảo của ông và được in sau khi ông mất; chúng làm việc với đa thức modulo $p$, gần với trường hữu hạn. @sec:rcp-lattice theo chứng minh thứ ba dưới dạng của Eisenstein, và @sec:rcp-gauss-proof theo chứng minh thứ sáu.
:::
