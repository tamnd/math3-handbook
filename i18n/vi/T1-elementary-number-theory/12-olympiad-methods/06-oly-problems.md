---
title: Một tuyển tập bài toán
source: content/T1-elementary-number-theory/12-olympiad-methods/06-oly-problems.md
source_hash: "92d71deb"
translator: agent
reviewed_by: ""
---

Mục này giải chín bài toán từ kỳ thi Olympic Toán học Quốc tế. Cùng với IMO 1988, Bài 6 của @sec:oly-vieta và IMO 1990, Bài 3 và IMO 2007, Bài 5 trong phần bài tập, chúng thành mười hai bài. @fig:oly-method-map cho thấy mỗi bài dùng những phương pháp nào. Hãy thử giải mỗi bài trước khi đọc lời giải.

::: figure fig:oly-method-map {fig=t1-oly-method-map width=0.9}
Mười hai bài toán olympic của chương (các hàng) đối chiếu với các phương pháp mà lời giải của chúng trong sách này dùng (các cột). Cấp được dùng nhiều nhất, trong năm bài. Mười trong mười hai bài cần từ hai phương pháp trở lên.
:::

::: example ex:oly-imo1964 (IMO 1964, Bài 1)
Tìm mọi số nguyên dương $n$ với $7 \mid 2^n - 1$, và chứng minh rằng $7 \nmid 2^n + 1$ với mọi $n$ [@imo1964].

Cấp của 2 modulo 7 là 3, nên $7 \mid 2^n - 1$ khi và chỉ khi $3 \mid n$ (@prop:ord-divides). Các lũy thừa $2^n$ modulo 7 lần lượt là $1, 2, 4$, và không lũy thừa nào là $-1$.
:::

::: example ex:oly-imo1978 (IMO 1978, Bài 1)
Ba chữ số cuối của $1978^m$ và $1978^n$ bằng nhau, với $1 \leq m < n$. Tìm $m$ và $n$ sao cho $m + n$ nhỏ nhất có thể [@imo1978].

Ta cần $1000 \mid 1978^m (1978^k - 1)$ với $k = n - m$. Thừa số thứ hai lẻ, nên $8 \mid 1978^m$, tức là $m \geq 3$. Và $125 \mid 1978^k - 1$. Modulo 5, $1978 \equiv 3$ có cấp 4, nên $4 \mid k$. Theo @thm:oly-lte, $v_5(1978^{4j} - 1) = v_5(1978^4 - 1) + v_5(j) = 1 + v_5(j)$. Vậy $25 \mid j$ và $100 \mid k$. Giá trị nhỏ nhất của $m + n = 2m + k$ là $6 + 100$, đạt tại $m = 3$ và $n = 103$.
:::

::: example ex:oly-imo1981 (IMO 1981, Bài 3)
Tìm giá trị lớn nhất của $m^3 + n^3$ với các số nguyên $m, n \in \{1, 2, \dots, 1981\}$ thỏa $(n^2 - mn - m^2)^2 = 1$ [@imo1981].

Nếu $n < m$, thì $|n^2 - mn - m^2| \geq m^2 > 1$, và $m = n$ buộc $m = n = 1$. Với $n > m$, ánh xạ $(m, n) \mapsto (n - m, m)$ đổi dấu của $n^2 - mn - m^2$ và làm cho cặp nhỏ đi. Vậy mọi nghiệm đều xuống thang tới $(1, 1)$, và các nghiệm là các cặp số Fibonacci liên tiếp. Cặp lớn nhất với $n \leq 1981$ là $(987, 1597)$, và giá trị lớn nhất là $987^3 + 1597^3 = 5034507976$.
:::

::: example ex:oly-imo1986 (IMO 1986, Bài 1)
Cho $d$ là một số nguyên dương khác 2, 5 và 13. Chứng minh rằng $ab - 1$ không là số chính phương với một cặp $a, b \in \{2, 5, 13, d\}$ phân biệt nào đó [@imo1986].

Giả sử $2d - 1$, $5d - 1$ và $13d - 1$ đều là số chính phương. Số chính phương lẻ $2d - 1$ là $1 \pmod 8$, nên $d$ lẻ. Khi đó $5d - 1$ và $13d - 1$ là các số chính phương chẵn $4u^2$ và $4w^2$. Hiệu $8d$ của chúng cho $w^2 - u^2 = 2d \equiv 2 \pmod 4$. Nhưng một hiệu của hai số chính phương không bao giờ là $2 \pmod 4$.
:::

::: example ex:oly-imo1999 (IMO 1999, Bài 4)
Tìm mọi cặp $(n, p)$ với $p$ nguyên tố, $1 \leq n \leq 2p$ và $n^{p-1} \mid (p - 1)^n + 1$ [@imo1999].

Các cặp $(1, p)$ thỏa mãn. Với $p = 2$ ta có thêm $n = 2$. Cho $p$ lẻ và $n > 1$. Khi đó $(p - 1)^n + 1$ lẻ, nên $n$ lẻ. Gọi $q$ là ước nguyên tố nhỏ nhất của $n$. Cấp của $p - 1$ modulo $q$ chia hết $2n$ và $q - 1$, nên nó chia hết $\gcd(2n, q - 1) = 2$. Khi đó $(p - 1)^n \equiv p - 1$, nên $p \equiv 0 \pmod q$ và $q = p$. Vậy $p \mid n$, và $n = p$ vì $n \leq 2p$ lẻ. Theo @thm:oly-lte, $v_p((p - 1)^p + 1) = 2$, nên $p - 1 \leq 2$. Đáp số là $(1, p)$, $(2, 2)$ và $(3, 3)$.
:::

::: example ex:oly-imo2000 (IMO 2000, Bài 5)
Có tồn tại một số $N$ có đúng 2000 ước nguyên tố phân biệt và $N \mid 2^N + 1$ không [@imo2000]?

Có. Theo @thm:oly-lte, $v_3(2^{3^k} + 1) = 1 + k$, nên $n = 9$ có $n \mid 2^n + 1$. Cho $n \geq 9$ lẻ với $n \mid 2^n + 1$. Theo @thm:oly-zsigmondy, $2^{2n} - 1$ có một ước nguyên tố nguyên thủy $p$. Nó không chia hết $2^n - 1$, nên $p \mid 2^n + 1$, và $p \equiv 1 \pmod{2n}$, nên $p \nmid n$. Cả $n$ và $p$ đều chia hết $2^n + 1$, mà số này chia hết $2^{np} + 1$. Vậy $np$ có thêm một ước nguyên tố và $np \mid 2^{np} + 1$. Bắt đầu từ $9$ và lặp lại 1999 lần. Bước đầu tiên cho $p = 19$ và $171 \mid 2^{171} + 1$.
:::

::: example ex:oly-imo2003 (IMO 2003, Bài 6)
Chứng minh rằng với mỗi số nguyên tố $p$ có một số nguyên tố $q$ sao cho $q \nmid n^p - p$ với mọi số nguyên $n$ [@imo2003].

Số $S = 1 + p + \dots + p^{p-1} = (p^p - 1)/(p - 1)$ là $1 + p \pmod{p^2}$. Vậy có một ước nguyên tố $q$ của $S$ với $q \not\equiv 1 \pmod{p^2}$. Giả sử $n^p \equiv p \pmod q$. Khi đó $n^{p^2} \equiv p^p \equiv 1 \pmod q$, và $n^{q-1} \equiv 1$ theo định lý Fermat. Cấp của $n$ chia hết $\gcd(p^2, q - 1)$, mà số này chia hết $p$. Vậy $p \equiv n^p \equiv 1 \pmod q$, và khi đó $S \equiv p \equiv 1 \pmod q$, mâu thuẫn.
:::

::: example ex:oly-imo2005 (IMO 2005, Bài 4)
Tìm mọi số nguyên dương nguyên tố cùng nhau với mọi số hạng của $a_n = 2^n + 3^n + 6^n - 1$, $n \geq 1$ [@imo2005].

Chỉ có 1. Số hạng $a_2 = 48$ chia hết cho 2 và 3. Với một số nguyên tố $p \geq 5$, định lý Fermat cho
$$
6 a_{p-2} = 3 \cdot 2^{p-1} + 2 \cdot 3^{p-1} + 6^{p-1} - 6 \equiv 3 + 2 + 1 - 6 = 0 \pmod p ,
$$
nên $p \mid a_{p-2}$. Mọi số nguyên tố đều chia hết một số hạng nào đó.
:::

::: example ex:oly-imo2006 (IMO 2006, Bài 4)
Tìm mọi cặp số nguyên $(x, y)$ với $1 + 2^x + 2^{2x+1} = y^2$ [@imo2006].

Với $x < 0$, vế trái không là một số chính phương nguyên, và $x = 0$ cho $y = \pm 2$. Các trường hợp $x = 1, 2$ cho 11 và 37. Cho $x \geq 3$ và $y > 0$. Khi đó $(y - 1)(y + 1) = 2^x(1 + 2^{x+1})$, và một trong hai thừa số chẵn là $2 \pmod 4$. Vậy $y = 2^{x-1} m + \epsilon$ với $m$ lẻ và $\epsilon = \pm 1$. Thay vào và chia cho $2^x$:
$$
1 - \epsilon m = 2^{x-2} (m^2 - 8) .
$$
Với $\epsilon = 1$, hai vế trái dấu. Với $\epsilon = -1$, $1 + m \geq 2(m^2 - 8)$ buộc $m = 3$, khi đó $x = 4$ và $y = 23$. Đáp số là $(0, \pm 2)$ và $(4, \pm 23)$.
:::
