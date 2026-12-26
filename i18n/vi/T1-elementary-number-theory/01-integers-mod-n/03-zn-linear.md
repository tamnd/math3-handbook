---
title: Phương trình đồng dư bậc nhất
source: content/T1-elementary-number-theory/01-integers-mod-n/03-zn-linear.md
source_hash: "fbb8e269"
translator: agent
reviewed_by: ""
---

Ta có thể chia cho một phần tử khả nghịch $a$, nên $ax \equiv b \pmod n$ có một nghiệm duy nhất $x \equiv a^{-1} b$. Mục này xử lý mọi $a$, cả phần tử khả nghịch lẫn ước của không.

::: definition def:zn-linear-congruence (Phương trình đồng dư bậc nhất)
Cho $n \geq 2$ và cho $a$, $b$ là các số nguyên. Một **phương trình đồng dư bậc nhất** là một đồng dư thức $ax \equiv b \pmod n$ với ẩn $x$. Các nghiệm modulo $n$ của nó là các lớp $x$ của $\mathbb{Z}/n\mathbb{Z}$ với $ax = b$.
:::

::: lean def:zn-linear-congruence
:::

Xét $6x \equiv 4 \pmod{10}$. Phép nhân với 6 đưa $0, 1, \dots, 9$ tới $0, 6, 2, 8, 4, 0, 6, 2, 8, 4$. Các giá trị là các lớp chẵn, mỗi lớp xuất hiện hai lần, và @fig:zn-linear cho thấy hai mũi tên kết thúc tại 4. Vậy phương trình đồng dư có hai nghiệm 4 và 9, còn $6x \equiv 5 \pmod{10}$ không có nghiệm nào.

::: figure fig:zn-linear {fig=t1-zn-linear width=0.5}
Ánh xạ $x \mapsto 6x$ trên $\mathbb{Z}/10\mathbb{Z}$. Mỗi mũi tên đi từ $x$ trên vòng ngoài tới $6x$ trên vòng trong. Chỉ năm lớp chẵn được chạm tới, mỗi lớp bởi hai mũi tên. Các mũi tên màu xanh từ 4 và 9 kết thúc tại 4, chúng là các nghiệm của $6x \equiv 4 \pmod{10}$.
:::

::: theorem thm:zn-linear-congruence (Giải một phương trình đồng dư bậc nhất)
Cho $n \geq 2$, và cho $d = \gcd(a, n)$. Phương trình đồng dư $ax \equiv b \pmod n$ có nghiệm khi và chỉ khi $d \mid b$. Khi đó nó có đúng $d$ nghiệm modulo $n$. Nếu $x_0$ là một nghiệm, thì các nghiệm là
$$ x_0, \quad x_0 + \frac{n}{d}, \quad x_0 + 2 \frac{n}{d}, \quad \dots, \quad x_0 + (d - 1) \frac{n}{d} . $$
:::

::: proof
Nếu $ax - b = ny$ với các số nguyên $x$ và $y$, thì $d$ chia hết $ax - ny = b$. Ngược lại, cho $d \mid b$. Theo đẳng thức Bézout (@thm:bezout) có $u$ và $v$ với $au + nv = d$. Nhân với $b/d$: khi đó $x_0 = u b/d$ thỏa mãn $a x_0 \equiv b \pmod n$.

Bây giờ cho $x$ là một số nguyên bất kỳ. Khi đó $ax \equiv b$ khi và chỉ khi $a(x - x_0) \equiv 0 \pmod n$, tức là khi và chỉ khi $n \mid a(x - x_0)$. Chia cho $d$: điều này nói rằng $\frac{n}{d} \mid \frac{a}{d}(x - x_0)$. Vì $\gcd(a/d, n/d) = 1$, @lem:div-coprime-divides biến điều này thành $\frac{n}{d} \mid x - x_0$. Vậy các nghiệm là các số $x_0 + k n/d$. Với $k = 0, 1, \dots, d - 1$ chúng khác nhau modulo $n$, và mọi $k$ khác lại cho một trong các lớp này.
:::

Chứng minh là một thuật toán. Chia $a$, $b$ và $n$ cho $d$, giải phương trình đồng dư mới modulo $n/d$, có hệ số khả nghịch, rồi liệt kê $d$ lớp modulo $n$ nằm trên nghiệm đó. F1 đã chứng minh cùng sự kiện này cho phương trình $ax + ny = b$ (@prop:div-linear-solvable). Định lý chính là sự kiện đó, đọc theo modulo $n$.

::: example ex:zn-linear-91 (Một phương trình đồng dư có bảy nghiệm)
Giải $91x \equiv 35 \pmod{133}$. Thuật toán Euclid cho $133 = 91 + 42$, $91 = 2 \cdot 42 + 7$ và $42 = 6 \cdot 7$, nên $d = 7$. Vì $7 \mid 35$, có bảy nghiệm. Chia cho 7: $13x \equiv 5 \pmod{19}$. Nghịch đảo của 13 modulo 19 là 3, vì $39 = 2 \cdot 19 + 1$, nên $x \equiv 15 \pmod{19}$. Các nghiệm modulo 133 là 15, 34, 53, 72, 91, 110 và 129.
:::

## Hệ với cùng một môđun

Hai phương trình đồng dư bậc nhất hai ẩn với cùng một môđun có thể giải như ở trường phổ thông, bằng phép khử, nhưng chỉ phép nhân với các phần tử khả nghịch là an toàn. Ví dụ, xét
$$ x + 2y \equiv 5, \qquad 3x + 4y \equiv 1 \pmod{11} . $$
Trừ ba lần phương trình thứ nhất khỏi phương trình thứ hai: $-2y \equiv -14$, nên $2y \equiv 14$ và $y \equiv 7$, vì 2 là khả nghịch. Khi đó $x \equiv 5 - 14 = -9 \equiv 2$. Kiểm tra: $3 \cdot 2 + 4 \cdot 7 = 34 = 3 \cdot 11 + 1$. A1 giải các hệ như vậy trên mọi trường bằng phép khử Gauss. Trên $\mathbb{Z}/n\mathbb{Z}$ với $n$ là hợp số, một phần tử trụ phải khả nghịch, và điều đó có thể không xảy ra.

::: pitfall pit:zn-divide-modulus (Hãy chia cả môđun)
Từ $12x \equiv 18 \pmod{30}$ ta có thể muốn chia cho 6 và viết $2x \equiv 3 \pmod{30}$. Phương trình đồng dư đó vô nghiệm, vì $2x - 3$ là số lẻ. Bước đúng là chia cả môđun: $2x \equiv 3 \pmod 5$, nên $x \equiv 4 \pmod 5$. Modulo 30 điều này cho sáu nghiệm 4, 9, 14, 19, 24 và 29, đúng như @thm:zn-linear-congruence nói với $d = 6$.
:::

::: check chk:zn-linear
1. $15x \equiv 25 \pmod{35}$ có bao nhiêu nghiệm? Hãy tìm chúng.
2. Với những $b$ nào thì $8x \equiv b \pmod{12}$ có nghiệm?
3. Hãy giải $x + y \equiv 3$, $x - y \equiv 1 \pmod 7$.
:::
