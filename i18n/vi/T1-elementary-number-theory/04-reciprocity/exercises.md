---
title: Bài tập
source: content/T1-elementary-number-theory/04-reciprocity/exercises.md
source_hash: "2c0b39a2"
translator: agent
reviewed_by: ""
---

::: exercise exr:rcp-compute {level=1}
Dùng luật thuận nghịch bậc hai và các luật bổ sung để tính $\left(\frac{17}{101}\right)$, $\left(\frac{71}{73}\right)$ và $\left(\frac{-21}{31}\right)$. Cả ba môđun đều là số nguyên tố.
:::

::: exercise exr:rcp-minus-three {level=1}
Chứng minh rằng $\left(\frac{-3}{p}\right) = \left(\frac{p}{3}\right)$ với mọi số nguyên tố $p > 3$. Hãy liệt kê các số nguyên tố nhỏ hơn 50 mà modulo chúng $-3$ là số chính phương.
:::

::: exercise exr:rcp-gauss-five {level=1}
Cho $\zeta = e^{2\pi i/5}$. Chứng minh rằng $g = \zeta - \zeta^2 - \zeta^3 + \zeta^4 = 2\cos 72^\circ - 2\cos 144^\circ$, và dùng $\cos 72^\circ = (\sqrt 5 - 1)/4$ để chứng minh rằng $g = \sqrt 5$.
:::

::: exercise exr:rcp-eisenstein-compute {level=1}
Dùng bổ đề Eisenstein để tính $\left(\frac{5}{11}\right)$ và $\left(\frac{3}{13}\right)$. Kiểm tra mỗi kết quả bằng một căn bậc hai.
:::

::: exercise exr:rcp-seven {level=2}
Chứng minh rằng $\left(\frac{7}{p}\right) = 1$ với số nguyên tố lẻ $p \neq 7$ khi và chỉ khi $p \equiv \pm 1, \pm 3, \pm 9 \pmod{28}$.
:::

::: exercise exr:rcp-ten {level=2}
Tìm các lớp của $p$ modulo 40 mà với chúng 10 là số chính phương modulo số nguyên tố $p$.
:::

::: exercise exr:rcp-jacobi-compute {level=2}
Số 10007 là số nguyên tố. Hãy tính $\left(\frac{2024}{10007}\right)$ bằng @alg:rcp-jacobi, và liệt kê các cặp $(a, n)$ ở mỗi vòng. 2024 có phải là số chính phương modulo 10007 không?
:::

::: exercise exr:rcp-jacobi-21 {level=2}
Hãy liệt kê các phần tử khả nghịch $a$ modulo 21 có $\left(\frac{a}{21}\right) = 1$, và các phần tử khả nghịch là số chính phương modulo 21. Những phần tử khả nghịch nào nằm trong danh sách thứ nhất nhưng không nằm trong danh sách thứ hai?
:::

::: exercise exr:rcp-8k3 {level=2}
Cho $p_1, \dots, p_r$ là các số nguyên tố $\equiv 3 \pmod 8$ và đặt $N = (p_1 \cdots p_r)^2 + 2$. Chứng minh rằng mọi ước nguyên tố $q$ của $N$ đều có $\left(\frac{-2}{q}\right) = 1$, nên $q \equiv 1$ hoặc $3 \pmod 8$. Suy ra có vô hạn số nguyên tố $\equiv 3 \pmod 8$.
:::

::: exercise exr:rcp-5k4 {level=2}
Cho $n \geq 2$ và $N = 5 (n!)^2 - 1$. Chứng minh rằng mọi ước nguyên tố $q$ của $N$ đều có $\left(\frac{5}{q}\right) = 1$, nên $q \equiv \pm 1 \pmod 5$. Suy ra $N$ có một ước nguyên tố $\equiv 4 \pmod 5$ và lớn hơn $n$, và có vô hạn số nguyên tố $\equiv 4 \pmod 5$.
:::

::: exercise exr:rcp-test-pairs {level=2 compute=true}
Hãy viết một chương trình kiểm tra luật thuận nghịch bậc hai cho mọi cặp số nguyên tố lẻ phân biệt nhỏ hơn 1000, tính mỗi ký hiệu bằng tiêu chuẩn Euler. Có bao nhiêu cặp có $p \equiv q \equiv 3 \pmod 4$? Hãy so sánh chương trình của bạn với phép kiểm thử trong `examples/T1/qres/jacobi_test.go`.
:::

::: exercise exr:rcp-gauss-square-direct {level=3}
Bài tập này chứng minh $g^2 = \left(\frac{-1}{p}\right) p$ bằng số phức. Đặt $g_b = \sum_a \left(\frac{a}{p}\right) \zeta^{ab}$, nên $g_b = \left(\frac{b}{p}\right) g$ theo @prop:rcp-shift.

1. Chứng minh rằng $g_b g_{-b} = \left(\frac{-1}{p}\right) g^2$ với $1 \leq b \leq p - 1$.
2. Khai triển $\sum_{b=1}^{p-1} g_b g_{-b}$ thành một tổng theo $a$, $c$ và $b$, rồi lấy tổng theo $b$ trước.
3. Suy ra $(p - 1) \left(\frac{-1}{p}\right) g^2 = p (p - 1)$.
:::

::: exercise exr:rcp-squares-count {level=3}
Cho $p$ và $q$ là hai số nguyên tố lẻ phân biệt, và gọi $N$ là số nghiệm $(x_1, \dots, x_q)$ modulo $p$ của $x_1^2 + \dots + x_q^2 \equiv 1 \pmod p$. Thừa nhận rằng $N = p^{q-1} + p^{(q-1)/2} \left(\frac{(-1)^{(q-1)/2}}{p}\right)$.

1. Một phép dịch vòng các tọa độ biến nghiệm thành nghiệm. Chứng minh rằng $N \equiv 1 + \left(\frac{q}{p}\right) \pmod q$.
2. Rút gọn công thức của $N$ modulo $q$ bằng tiêu chuẩn Euler, và suy ra luật thuận nghịch bậc hai.
:::

::: exercise exr:rcp-fermat-divisors {level=3}
Cho $m \geq 2$ và gọi $q$ là một ước nguyên tố của $F_m = 2^{2^m} + 1$. Chứng minh rằng $q \equiv 1 \pmod{2^{m+2}}$. Hãy kiểm tra điều này với $641 \mid F_5$, và cho biết những ước thử nào của $F_5$ nhỏ hơn 700 còn lại.
:::

::: exercise exr:rcp-composite-test {level=3}
Cho $n > 1$ lẻ và không là số chính phương. Chứng minh rằng có một phần tử khả nghịch $a$ modulo $n$ với $\left(\frac{a}{n}\right) = -1$. Gợi ý: có một số nguyên tố $p$ chia hết $n$ với số mũ lẻ.
:::

::: exercise exr:rcp-eisenstein-even {level=4 source=eisenstein1844}
Ghi chú của Eisenstein dùng các số chẵn $u = 2, 4, \dots, p - 1$. Cho $p$ là một số nguyên tố lẻ và $p \nmid a$, trong đó $a$ có thể chẵn. Viết $au = p \lfloor au/p \rfloor + r_u$.

1. Chứng minh rằng các số $(-1)^{r_u} r_u$ đồng dư modulo $p$ với các số chẵn $2, 4, \dots, p - 1$ theo một thứ tự nào đó.
2. Suy ra $\left(\frac{a}{p}\right) = (-1)^{\sum_u r_u}$, rồi suy ra $\left(\frac{a}{p}\right) = (-1)^{\sum_u \lfloor au/p \rfloor}$.
3. Kiểm tra công thức với $a = 2$ và $p = 7$.
:::

::: exercise exr:rcp-rousseau {level=4 source=rousseau1991}
Chứng minh của Rousseau so sánh hai tập phần tử khả nghịch modulo $pq$, mỗi tập chứa đúng một trong hai số $x$ và $-x$ với mọi phần tử khả nghịch $x$. Theo định lý phần dư Trung Hoa, một phần tử khả nghịch modulo $pq$ là một cặp phần tử khả nghịch modulo $p$ và $q$.

1. Gọi $T$ là tập các cặp $(a, b)$ với $1 \leq a \leq p - 1$ và $1 \leq b \leq (q - 1)/2$. Chứng minh rằng tích các phần tử của $T$ là $\left((-1)^{(q-1)/2}, (-1)^{\frac{p-1}{2} \cdot \frac{q+1}{2}}\right)$.
2. Gọi $S$ là tập các phần tử khả nghịch $x$ modulo $pq$ với $1 \leq x \leq (pq - 1)/2$. Chứng minh rằng tích các phần tử của $S$ là $\equiv (-1)^{(q-1)/2} \left(\frac{q}{p}\right) \pmod p$ và $\equiv (-1)^{(p-1)/2} \left(\frac{p}{q}\right) \pmod q$.
3. Tích các phần tử của $S$ và của $T$ bằng nhau sai khác một dấu chung. Suy ra luật thuận nghịch bậc hai.
:::

::: exercise exr:rcp-lemmermeyer {level=4 source=lemmermeyer2000}
Sách của Lemmermeyer liệt kê các chứng minh đã biết của luật thuận nghịch bậc hai. Hãy phân loại tám chứng minh của Gauss theo phương pháp, và cho biết chương này theo những chứng minh nào.
:::
