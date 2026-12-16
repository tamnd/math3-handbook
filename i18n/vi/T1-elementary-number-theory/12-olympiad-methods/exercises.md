---
title: Bài tập
source: content/T1-elementary-number-theory/12-olympiad-methods/exercises.md
source_hash: "5e689a7c"
translator: agent
reviewed_by: ""
---

::: exercise exr:oly-valuations {level=1}
Dùng @thm:oly-lte và @thm:oly-lte-two để tìm $v_3(10^{27} - 1)$, $v_7(2^{42} - 1)$ và $v_2(5^{1024} - 1)$.
:::

::: exercise exr:oly-power-residues {level=1}
Liệt kê các lập phương modulo 13 và các lũy thừa bậc bốn modulo 5. Môđun nào trong danh sách này cho thấy $x^4 + y^4 = 5z + 3$ không có nghiệm nguyên?
:::

::: exercise exr:oly-order-13 {level=1}
Chứng minh rằng $13 \nmid 3^n + 1$ với mọi $n \geq 1$. Tìm mọi $n$ sao cho $13 \mid 2^n + 1$.
:::

::: exercise exr:oly-markov-descend {level=1}
Bắt đầu từ bộ ba Markov $(13, 34, 1325)$, thay phần tử lớn nhất bằng bước nhảy Vi-ét của nó cho đến khi bạn đạt tới $(1, 1, 1)$. Liệt kê các bộ ba trên đường đi.
:::

::: exercise exr:oly-2n-3n {level=2}
Tìm mọi $n \geq 1$ sao cho $2^n \mid 3^n - 1$.
:::

::: exercise exr:oly-n2n1 {level=2}
Chứng minh rằng mọi ước nguyên tố của $n^2 + n + 1$ hoặc bằng 3 hoặc $\equiv 1 \pmod 3$. Suy ra rằng có vô hạn số nguyên tố $\equiv 1 \pmod 3$.
:::

::: exercise exr:oly-n-divides-2n-plus-2 {level=2}
Kiểm tra rằng $n = 6$ và $n = 66$ thỏa $n \mid 2^n + 2$. Sau đó chứng minh rằng không có số lẻ $n > 1$ nào thỏa điều đó. Với phần thứ hai, đặt $s = v_2(n - 1)$ và so sánh $v_2$ của cấp của 2 modulo mỗi ước nguyên tố của $n$ với $s$.
:::

::: exercise exr:oly-2n-plus-1 {level=2}
Dùng @thm:oly-zsigmondy để tìm mọi $n, k \geq 1$ sao cho $2^n + 1 = 3^k$.
:::

::: exercise exr:oly-fifth-powers {level=2}
Chứng minh rằng $y^2 = x^5 - 4$ không có nghiệm nguyên. Chọn môđun theo quy tắc của @sec:oly-moduli.
:::

::: exercise exr:oly-vieta-fib {level=2}
Tìm mọi số nguyên dương $x, y$ sao cho $x^2 + y^2 + 1 = 3xy$. Chứng minh rằng chúng là các số hạng liên tiếp của $F_1, F_3, F_5, \dots$, và khi đó $5y^2 - 4$ là một số chính phương.
:::

::: exercise exr:oly-vieta-k4 {level=2}
Liệt kê các cặp $x \geq y \geq 0$ sao cho $x^2 + y^2 = 4(xy + 1)$ và $x \leq 2000$. Chứng minh rằng chúng tạo thành một chuỗi, và cho biết cặp tiếp theo sau $(x, y)$.
:::

::: exercise exr:oly-markov-primes {level=2}
Cho $(x, y, z)$ là một bộ ba Markov. Chứng minh rằng các phần tử đôi một nguyên tố cùng nhau, và mọi ước nguyên tố lẻ của $z$ đều $\equiv 1 \pmod 4$.
:::

::: exercise exr:oly-lte-two {level=3}
Chứng minh trường hợp chẵn của @thm:oly-lte-two. Viết $n = 2^s m$ với $m$ lẻ, và phân tích $a^n - b^n$ thành $a^m - b^m$ nhân với $s$ thừa số $a^{2^j m} + b^{2^j m}$.
:::

::: exercise exr:oly-imo1990 {level=3}
Hoàn thành IMO 1990, Bài 3 [@imo1990]: tìm mọi $n > 1$ sao cho $n^2 \mid 2^n + 1$. Dùng @sec:oly-orders cho $p = 3$, rồi @thm:oly-lte cho $v_3(n)$, rồi lại dùng lập luận về cấp cho ước nguyên tố nhỏ nhất của $n/3^k$.
:::

::: exercise exr:oly-imo2007 {level=3}
Cho $a$ và $b$ là các số nguyên dương với $4ab - 1 \mid (4a^2 - 1)^2$. Chứng minh rằng $a = b$ [@imo2007]. Trước hết chứng minh rằng $4ab - 1 \mid (a - b)^2$, rồi áp dụng bước nhảy Vi-ét.
:::

::: exercise exr:oly-pq {level=3}
Tìm mọi số nguyên tố $p, q$ sao cho $pq \mid 2^p + 2^q$.
:::

::: exercise exr:oly-zsigmondy-source {level=4 source=zsigmondy1892}
Chứng minh @thm:oly-zsigmondy với $b = 1$ và $a = 2$. Theo @prop:oly-zsigmondy-weak, chỉ cần chứng minh rằng $\Phi_n(2) > P$ với $n \geq 7$, trong đó $P$ là ước nguyên tố lớn nhất của $n$. Dùng $\Phi_n(2) = \prod_{d \mid n} (2^d - 1)^{\mu(n/d)}$.
:::

::: exercise exr:oly-markov-source {level=4 source=markov1880}
Markov đã chứng minh rằng các hằng số trong định lý Hurwitz (@prop:cfr-hurwitz) đứng sau $\sqrt 5$ là $\sqrt{9m^2 - 4}/m$ với các số Markov $m$ [@aigner2013]. Với $m = 2$, chứng minh rằng mọi phân số $p/q$ thỏa $|\sqrt 2 - p/q| > 1/((\sqrt 8 + \epsilon) q^2)$ khi $q$ đủ lớn, với mỗi $\epsilon > 0$. Chứng minh rằng các hằng số này tăng dần tới 3.
:::

::: exercise exr:oly-booker-source {level=4 source=booker2019}
Booker đã tìm ra $33$ dưới dạng tổng của ba lập phương $x^3 + y^3 + z^3$ bằng một phép tìm kiếm theo $z$ và theo các ước $d$ của $33 - z^3$. Giải thích vì sao $d = x + y$ chia hết $33 - z^3$, và vì sao $x$ và $y$ được suy ra từ $d$ và $z$ qua một phương trình bậc hai.
:::

::: exercise exr:oly-compute-primitive {level=2 compute=true}
Dùng hàm Go của @alg:oly-zsigmondy để liệt kê các ước nguyên tố nguyên thủy của $2^n - 1$ với $n \leq 60$. Với những $n$ nào thì có đúng một ước như vậy? Kiểm tra rằng mỗi ước đều $\equiv 1 \pmod n$, và nó $\equiv 1 \pmod{2n}$ khi $n$ lẻ.
:::
