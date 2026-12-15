---
title: Bài tập
source: content/T1-elementary-number-theory/03-quadratic-residues/exercises.md
source_hash: "226dd602"
translator: agent
reviewed_by: ""
---

::: exercise exr:qres-list {level=1}
Hãy liệt kê các thặng dư bậc hai modulo 11, 19 và 23, và kiểm tra rằng mỗi danh sách có $(p - 1)/2$ phần tử. Với số nguyên tố nào trong các số này thì $-1$ là thặng dư?
:::

::: exercise exr:qres-euler-compute {level=1}
Dùng tiêu chuẩn Euler để tính $\left(\frac{3}{17}\right)$, $\left(\frac{5}{19}\right)$, $\left(\frac{6}{23}\right)$ và $\left(\frac{-2}{13}\right)$. Tính mỗi lũy thừa bằng cách bình phương liên tiếp.
:::

::: exercise exr:qres-solve-11 {level=1}
Hãy giải $x^2 \equiv 5 \pmod{11}$ bằng @prop:qres-root-3-mod-4. Chứng minh rằng $x^2 \equiv 7 \pmod{11}$ vô nghiệm.
:::

::: exercise exr:qres-gauss-count {level=1}
Dùng bổ đề Gauss để tính $\left(\frac{3}{13}\right)$ và $\left(\frac{7}{13}\right)$. Cho biết số $\mu$ trong mỗi trường hợp.
:::

::: exercise exr:qres-three-table {level=2}
Từ @fig:qres-pattern hoặc từ một bảng, hãy tìm các số nguyên tố $5 \leq p < 50$ với $\left(\frac{3}{p}\right) = 1$. Hãy đoán một quy luật theo $p$ modulo 12. Chương 4 chứng minh quy luật này.
:::

::: exercise exr:qres-8k7 {level=2}
Cho $p_1, \dots, p_r$ là các số nguyên tố $\equiv 7 \pmod 8$, và đặt $N = (p_1 \cdots p_r)^2 - 2$. Chứng minh rằng mọi ước nguyên tố $q$ của $N$ đều có $q \equiv \pm 1 \pmod 8$, và có ít nhất một ước có $q \equiv 7 \pmod 8$. Suy ra có vô hạn số nguyên tố $\equiv 7 \pmod 8$.
:::

::: exercise exr:qres-product {level=2}
Cho $p$ là một số nguyên tố lẻ. Chứng minh rằng tích các thặng dư bậc hai trong $1, \dots, p - 1$ là $\equiv (-1)^{(p+1)/2} \pmod p$. Tích các phi thặng dư bằng bao nhiêu? Hãy kiểm tra cả hai với $p = 7$ và $p = 13$.
:::

::: exercise exr:qres-lift-7 {level=2}
Hãy giải $x^2 \equiv 2 \pmod 7$, rồi nâng các nghiệm lên $x^2 \equiv 2 \pmod{49}$ và $x^2 \equiv 2 \pmod{343}$ như trong @sec:qres-mod-n.
:::

::: exercise exr:qres-quadratic-congruence {level=2}
Hãy giải $2x^2 + 3x + 4 \equiv 0 \pmod{13}$ bằng cách đưa về bình phương đủ. Tìm số nghiệm của $x^2 \equiv 49 \pmod{120}$ bằng @prop:qres-mod-n-count.
:::

::: exercise exr:qres-three-by-gauss {level=3}
Cho $p > 3$ là một số nguyên tố. Chứng minh rằng số $\mu$ của bổ đề Gauss với $a = 3$ là $\lfloor p/3 \rfloor - \lfloor p/6 \rfloor$. Suy ra $\left(\frac{3}{p}\right) = 1$ khi và chỉ khi $p \equiv \pm 1 \pmod{12}$.
:::

::: exercise exr:qres-minus-three {level=3}
Cho $p > 3$ là một số nguyên tố.

1. Chứng minh rằng $\left(\frac{-3}{p}\right) = 1$ khi và chỉ khi có một phần tử khả nghịch $x$ cấp 3 modulo $p$. Dùng $(2x + 1)^2 = 4(x^2 + x + 1) - 3$.
2. Suy ra $\left(\frac{-3}{p}\right) = 1$ khi và chỉ khi $p \equiv 1 \pmod 6$.
3. Với $N = (2 p_1 \cdots p_r)^2 + 3$, chứng minh rằng có vô hạn số nguyên tố $\equiv 1 \pmod 6$.
:::

::: exercise exr:qres-consecutive {level=3}
Cho $p$ là một số nguyên tố lẻ. Chứng minh rằng số các $a$ với $1 \leq a \leq p - 2$ sao cho $a$ và $a + 1$ đều là thặng dư bằng $\bigl(p - 4 - \left(\frac{-1}{p}\right)\bigr)/4$. Hãy bắt đầu từ tổng của $\bigl(1 + \left(\frac{a}{p}\right)\bigr)\bigl(1 + \left(\frac{a+1}{p}\right)\bigr)$, và dùng @prop:qres-quadratic-sum cho $\sum_a \left(\frac{a(a+1)}{p}\right)$.
:::

::: exercise exr:qres-five-mod-eight {level=3}
Cho $p \equiv 5 \pmod 8$ là một số nguyên tố và $a$ là một thặng dư modulo $p$. Chứng minh rằng $a^{(p-1)/4} \equiv \pm 1$. Nếu nó bằng $+1$, chứng minh rằng $x = a^{(p+3)/8}$ là nghiệm của $x^2 \equiv a$. Nếu nó bằng $-1$, chứng minh rằng $x = 2a (4a)^{(p-5)/8}$ là nghiệm, nhờ $\left(\frac{2}{p}\right) = -1$. Hãy giải $x^2 \equiv 10 \pmod{13}$ theo cách này.
:::

::: exercise exr:qres-mod-n-count {level=3}
Cho $n > 2$. Chứng minh rằng $x^2 \equiv 1 \pmod n$ có đúng hai nghiệm khi và chỉ khi $n$ là 4, $p^k$ hoặc $2 p^k$ với $p$ là một số nguyên tố lẻ. Hãy so sánh với danh sách các môđun có căn nguyên thủy ở Chương 2.
:::

::: exercise exr:qres-gauss-two {level=4 source=gauss1801}
Khi lần đầu chứng minh rằng 2 là phi thặng dư modulo các số nguyên tố $p \equiv \pm 3 \pmod 8$, Gauss chưa có bổ đề Gauss [@gauss1801]. Ông dùng một lập luận kiểu sau đây. Giả sử $p$ là số nguyên tố nhỏ nhất $\equiv \pm 3 \pmod 8$ sao cho 2 là thặng dư modulo số đó.

1. Chứng minh rằng $x^2 - 2 = pm$ với một số lẻ $x$ thỏa $0 < x < p$ và một số $0 < m < p$.
2. Chứng minh rằng $m \equiv \pm 3 \pmod 8$ và $m$ có một ước nguyên tố $q \equiv \pm 3 \pmod 8$ với $q < p$.
3. Kết luận rằng 2 là thặng dư modulo $q$, trái với cách chọn $p$.
:::

::: exercise exr:qres-burgess {level=4 source=burgess1957}
Bài tập này giải thích ý tưởng đằng sau các chặn của Vinogradov và Burgess.

1. Cho $y < n_p$. Chứng minh rằng mọi số nhỏ hơn $p$ có mọi ước nguyên tố đều không vượt quá $y$ là thặng dư.
2. Với $p = 366791$, mọi số nguyên tố không vượt quá 41 đều là thặng dư. Hãy đếm các số nhỏ hơn $p$ có mọi ước nguyên tố đều không vượt quá 41, và so sánh với $(p - 1)/2$ thặng dư.
3. Giả sử hai sự kiện: $\bigl| \sum_{n \leq x} \left(\frac{n}{p}\right) \bigr| < \sqrt{p} \ln p$ (bất đẳng thức Pólya-Vinogradov), và số các $n \leq x$ có một ước nguyên tố trong $(x^{1/u}, x]$ xấp xỉ $x \ln u$ với $1 \leq u \leq 2$. Cho $n_p > x^{1/u}$ với $u < \sqrt{e}$. Chứng minh rằng $\sum_{n \leq x} \left(\frac{n}{p}\right)$ ít nhất xấp xỉ $(1 - 2 \ln u) x$. Suy ra chặn của Vinogradov: $n_p < p^{c}$ với mọi $c > 1/(2\sqrt{e})$ và $p$ đủ lớn.
:::

::: exercise exr:qres-least-nonresidue-compute {level=2 compute=true}
Dùng hàm `LeastNonresidue` của `qres`, hãy tính $n_p$ với mỗi số nguyên tố lẻ $p < 10^6$. Số nguyên tố nào có $n_p$ lớn nhất? Hãy liệt kê các số nguyên tố tại đó $n_p$ lập kỷ lục mới. Tỉ lệ các số nguyên tố có $n_p = 2$ là bao nhiêu, và giá trị trung bình của $n_p$ là bao nhiêu? Hãy so sánh giá trị lớn nhất với $\sqrt{p} + 1$ và với $2 (\ln p)^2$.
:::
