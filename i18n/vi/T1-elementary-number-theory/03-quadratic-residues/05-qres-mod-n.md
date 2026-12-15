---
title: Phương trình đồng dư bậc hai modulo n
source: content/T1-elementary-number-theory/03-quadratic-residues/05-qres-mod-n.md
source_hash: "aa8f4058"
translator: agent
reviewed_by: ""
---

Mục này giải $a x^2 + b x + c \equiv 0$ modulo một $n$ bất kỳ. Định lý phần dư Trung Hoa đưa bài toán về các lũy thừa nguyên tố, như trong @prop:zn-root-count, và phép bổ sung bình phương đưa nó về $x^2 \equiv d$.

## Bổ sung bình phương

Cho $p$ là một số nguyên tố lẻ và $p \nmid a$. Nhân phương trình đồng dư với phần tử khả nghịch $4a$:
$$
4a(a x^2 + b x + c) = (2 a x + b)^2 - (b^2 - 4ac).
$$
Vậy $a x^2 + b x + c \equiv 0 \pmod p$ khi và chỉ khi $y = 2ax + b$ thỏa $y^2 \equiv D$, với biệt thức $D = b^2 - 4ac$. Mỗi $y$ cho một $x$, vì $2a$ là phần tử khả nghịch. Vậy số nghiệm là $1 + \left(\frac{D}{p}\right)$, giống như với phương trình bậc hai thực và dấu của $D$.

Chẳng hạn, $x^2 + x + 1 \equiv 0 \pmod 7$ có $D = -3 \equiv 4 = 2^2$. Khi đó $2x + 1 \equiv \pm 2$, nên $x \equiv 4$ hoặc $x \equiv 2$, và thật vậy, $4^2 + 4 + 1 = 21$ và $2^2 + 2 + 1 = 7$. Phương trình đồng dư $3x^2 + 5x + 1 \equiv 0 \pmod 7$ có $D = 13 \equiv -1$, một phi thặng dư modulo 7, nên nó vô nghiệm.

Công thức cần $p$ lẻ, vì nó chia cho 2. Modulo 2, hãy thử $x = 0$ và $x = 1$.

## Lũy thừa của số nguyên tố lẻ

Cho $p$ là một số nguyên tố lẻ và $p \nmid d$. Một nghiệm của $x^2 \equiv d \pmod p$ nâng được lên $p^k$ theo bổ đề Hensel (@thm:zn-hensel), vì đạo hàm $2x$ không $\equiv 0$ modulo $p$. Vậy $x^2 \equiv d \pmod{p^k}$ có đúng hai nghiệm nếu $\left(\frac{d}{p}\right) = 1$ và vô nghiệm nếu $\left(\frac{d}{p}\right) = -1$.

Chẳng hạn, xét $x^2 \equiv -1 \pmod{25}$. Modulo 5, $x \equiv 2$. Đặt $x = 2 + 5t$: khi đó $x^2 = 4 + 20t + 25t^2 \equiv -1 \pmod{25}$ nghĩa là $5 + 20t \equiv 0$, tức là $1 + 4t \equiv 0 \pmod 5$, và $t \equiv 1$. Vậy $x = 7$, và $49 \equiv -1 \pmod{25}$. Căn còn lại là $-7 \equiv 18$.

## Lũy thừa của 2

Modulo các lũy thừa của 2, bổ đề Hensel không áp dụng được, vì đạo hàm $2x$ chẵn. Câu trả lời phụ thuộc vào lớp của $d$ modulo 8.

::: proposition prop:qres-mod-2k (Bình phương lẻ modulo lũy thừa của 2)
Cho $d$ lẻ và $k \geq 1$.

1. Với $k = 1$, $x^2 \equiv d \pmod 2$ luôn có một nghiệm $x \equiv 1$.
2. Với $k = 2$, nó có hai nghiệm nếu $d \equiv 1 \pmod 4$ và vô nghiệm trong trường hợp còn lại.
3. Với $k \geq 3$, nó có bốn nghiệm nếu $d \equiv 1 \pmod 8$ và vô nghiệm trong trường hợp còn lại.
:::

::: proof
Phần 1 và 2 được kiểm tra trực tiếp: modulo 4, các bình phương lẻ là $1^2 \equiv 3^2 \equiv 1$. Với phần 3, cho $x$ lẻ. Khi đó $x^2 - 1 = (x - 1)(x + 1)$ là tích của hai số chẵn liên tiếp, một trong hai số chia hết cho 4, nên $8 \mid x^2 - 1$. Do đó một nghiệm đòi hỏi $d \equiv 1 \pmod 8$.

Bây giờ cho $d \equiv 1 \pmod 8$. Ta chứng minh bằng quy nạp theo $k \geq 3$ rằng có nghiệm. Với $k = 3$, lấy $x = 1$. Giả sử $x^2 = d + 2^k m$ với $x$ lẻ. Nếu $m$ chẵn, $x$ là một nghiệm modulo $2^{k+1}$. Nếu $m$ lẻ, đặt $y = x + 2^{k-1}$:
$$
y^2 = x^2 + 2^k x + 2^{2k-2} \equiv d + 2^k (m + x) \pmod{2^{k+1}},
$$
vì $2k - 2 \geq k + 1$. Ở đây $m + x$ chẵn, nên $y^2 \equiv d \pmod{2^{k+1}}$.

Để đếm số nghiệm, lưu ý rằng các số lẻ $d \equiv 1 \pmod 8$ là $2^{k-3}$ trong số $2^{k-1}$ phần tử khả nghịch modulo $2^k$, và mỗi số đều là số chính phương. Nếu $y^2 \equiv d$, các nghiệm của $x^2 \equiv d$ là các $x = y u$ với $u^2 \equiv 1$. Vậy mọi số chính phương có cùng số căn, và số này là $2^{k-1}/2^{k-3} = 4$.
:::

Bốn căn bậc hai của 1 modulo $2^k$, $k \geq 3$, là $\pm 1$ và $\pm 1 + 2^{k-1}$. Điều này khớp với @prop:ord-two-power: các phần tử khả nghịch là $\pm 5^j$, và các số chính phương là các $5^{2j}$. @fig:qres-mod-2k minh họa trường hợp $2^5 = 32$.

::: figure fig:qres-mod-2k {fig=t1-qres-mod-2k width=0.95}
Bình phương của các số lẻ modulo 32. Cả mười sáu mũi tên đều kết thúc tại 1, 9, 17 hoặc 25, các lớp $\equiv 1 \pmod 8$, và mỗi lớp này nhận bốn mũi tên.
:::

## Môđun bất kỳ

Định lý phần dư Trung Hoa ghép các lũy thừa nguyên tố lại.

::: proposition prop:qres-mod-n-count (Căn bậc hai modulo n)
Cho $n = 2^e p_1^{e_1} \cdots p_r^{e_r}$ với $p_1, \dots, p_r$ là các số nguyên tố lẻ khác nhau và $e_i \geq 1$, và cho $d$ là một phần tử khả nghịch modulo $n$. Số nghiệm của $x^2 \equiv d \pmod n$ là
$$
N_2 \cdot \prod_{i=1}^{r} \Bigl( 1 + \left(\frac{d}{p_i}\right) \Bigr),
$$
trong đó $N_2 = 1$ với $e \leq 1$, $N_2 = 2$ hoặc $0$ với $e = 2$, và $N_2 = 4$ hoặc $0$ với $e \geq 3$, như trong @prop:qres-mod-2k.
:::

::: proof
Theo @prop:zn-root-count, số nghiệm modulo $n$ là tích của số nghiệm modulo $2^e$ và modulo mỗi $p_i^{e_i}$. Modulo $p_i^{e_i}$, số này là $1 + \left(\frac{d}{p_i}\right)$, như đã chỉ ra ở trên bằng bổ đề Hensel.
:::

Vậy $x^2 \equiv d \pmod n$ giải được khi và chỉ khi $d$ là một thặng dư modulo mỗi ước nguyên tố lẻ của $n$ và $d$ thuộc lớp đúng modulo 4 hoặc 8. Khi đó số căn là một lũy thừa của 2. Với $n = 77$ và $d = 15$: $15 \equiv 1 \pmod 7$ và $15 \equiv 4 \pmod{11}$ là các thặng dư, nên có bốn căn. Chúng thỏa $x \equiv \pm 1 \pmod 7$ và $x \equiv \pm 2 \pmod{11}$, cho ra $x = 13, 20, 57, 64$. Thật vậy, $13^2 = 169 = 2 \cdot 77 + 15$.

Modulo $n = pq$ với hai số nguyên tố lớn, một chương trình biết $p$ và $q$ tìm được bốn căn bằng thuật toán Tonelli-Shanks và định lý phần dư Trung Hoa. Không có các thừa số, chưa biết phương pháp nhanh nào. Thực ra, hai căn $x$ và $y$ với $y \not\equiv \pm x$ cho thừa số $\gcd(x - y, n)$, vì $n \mid (x - y)(x + y)$. Với $n = 77$, $\gcd(57 - 13, 77) = 11$. Vậy tính căn bậc hai modulo $n$ khó ngang với phân tích $n$ ra thừa số. Hệ mật mã Rabin dựa trên điều này, và Chương 11 sử dụng nó.

::: check chk:qres-mod-n
1. Phương trình $x^2 + 3x + 1 \equiv 0 \pmod{11}$ có bao nhiêu nghiệm?
2. Những số nào trong 17, 21, 25 là số chính phương modulo 32?
3. Phương trình $x^2 \equiv 1 \pmod{120}$ có bao nhiêu nghiệm?
:::
