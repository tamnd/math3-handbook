---
title: Đồng dư
source: content/F1-proofs/09-primes-congruences/04-congruences.md
source_hash: "13540287"
translator: agent
reviewed_by: ""
---

Hôm nay là thứ Ba. 100 ngày nữa là thứ mấy? Bạn không cần lịch. Cứ sau 7 ngày lại đến thứ Ba, và $100 = 14 \cdot 7 + 2$, nên 100 ngày nữa là 2 ngày sau thứ Ba: thứ Năm. Chỉ số dư của 100 khi chia cho 7 là quan trọng. Chương 6 đã đặt tên cho ý tưởng này, đồng dư theo môđun $n$, và chỉ ra rằng đó là một quan hệ tương đương (@ex:rel-congruence). Mục này biến nó thành một công cụ tính toán.

## Đồng dư và số dư

::: definition def:congruence (Đồng dư theo môđun n)
Cho $n \geq 1$. Hai số nguyên $a$ và $b$ **đồng dư** theo môđun $n$ nếu $n \mid a - b$. Ta viết $a \equiv b \pmod{n}$.
:::

::: lean def:congruence
:::

Vậy $100 \equiv 2 \pmod{7}$, vì $100 - 2 = 98 = 7 \cdot 14$. Cũng có $-1 \equiv 6 \pmod{7}$, và $10 \equiv 1 \pmod{9}$. Theo môđun 1, mọi số nguyên đều đồng dư với mọi số nguyên khác. Hai số đồng dư theo môđun 2 khi cả hai cùng chẵn hoặc cùng lẻ. Mệnh đề sau nói rằng đồng dư cũng chính là “cùng số dư”, dạng mà bạn đã dùng cho các ngày trong tuần.

::: proposition prop:pc-same-remainder (Đồng dư nghĩa là cùng số dư)
Cho $n \geq 1$. Khi đó $a \equiv b \pmod{n}$ khi và chỉ khi $a \bmod n = b \bmod n$. Nói riêng, mỗi số nguyên đồng dư với đúng một trong các số $0, 1, \dots, n - 1$, đó là số dư của nó.
:::

::: proof
Viết $a = qn + r$ và $b = q'n + r'$ với $0 \leq r, r' < n$ (@thm:division-algorithm). Khi đó $a - b = (q - q')n + (r - r')$. Nếu $r = r'$ thì $n \mid a - b$. Ngược lại, nếu $n \mid a - b$ thì $n \mid r - r'$. Nhưng $-n < r - r' < n$, và bội duy nhất của $n$ trong khoảng này là 0, nên $r = r'$.
:::

::: lean prop:pc-same-remainder
:::

::: definition def:residue-class (Lớp đồng dư)
Cho $n \geq 1$. **Lớp đồng dư** của một số nguyên $a$ theo môđun $n$ là tập
$$ [a] = \{ b \in \mathbb{Z} : b \equiv a \pmod{n} \} = \{ \dots, a - 2n, a - n, a, a + n, a + 2n, \dots \} . $$
:::

::: lean def:residue-class
:::

Các lớp đồng dư là các lớp tương đương của quan hệ đồng dư theo môđun $n$ (@def:equivalence-class). Theo @prop:pc-same-remainder, có đúng $n$ lớp như vậy, $[0], [1], \dots, [n - 1]$, và chúng tạo thành tập $\mathbb{Z}_n$ của @ex:rel-integers-mod-n. Theo môđun 7, lớp $[2]$ là $\{\dots, -12, -5, 2, 9, 16, \dots\}$: tất cả các ngày rơi vào thứ Năm khi ngày 0 là thứ Ba.

## Tính toán với đồng dư

Bạn có thể thay một số bằng một số đồng dư với nó trong các tổng, tích và lũy thừa. Chương 6 đã kiểm tra điều này cho tổng và tích (@ex:rel-addition-mod-n). Ở đây ta thêm lũy thừa.

::: proposition prop:pc-congruence-arithmetic (Các quy tắc của đồng dư)
Cho $a \equiv a' \pmod{n}$ và $b \equiv b' \pmod{n}$. Khi đó

1. $a + b \equiv a' + b' \pmod{n}$;
2. $ab \equiv a'b' \pmod{n}$;
3. $a^k \equiv a'^k \pmod{n}$ với mỗi $k \in \mathbb{N}$.
:::

::: proof
Viết $a - a' = ns$ và $b - b' = nt$.

1. $(a + b) - (a' + b') = n(s + t)$.
2. $ab - a'b' = a(b - b') + (a - a')b' = n(at + sb')$.
3. Quy nạp theo $k$. Với $k = 0$, cả hai vế đều bằng 1. Nếu $a^k \equiv a'^k$, thì phần 2, áp dụng cho đồng dư này và cho $a \equiv a'$, cho $a^{k+1} \equiv a'^{k+1}$.
:::

::: lean prop:pc-congruence-arithmetic
:::

Với các quy tắc này, bạn có thể rút gọn ở mỗi bước và giữ cho các số luôn nhỏ.

::: example ex:pc-last-digit (Một chữ số tận cùng)
Chữ số tận cùng của $7^{100}$ là gì? Chữ số tận cùng là số dư theo môđun 10. Hãy tính các lũy thừa của 7 theo môđun 10: $7^1 \equiv 7$, $7^2 = 49 \equiv 9$, $7^3 \equiv 9 \cdot 7 = 63 \equiv 3$, và $7^4 \equiv 3 \cdot 7 = 21 \equiv 1$. Vậy $7^{100} = (7^4)^{25} \equiv 1^{25} = 1 \pmod{10}$, và chữ số tận cùng là 1. Số $7^{100}$ có 85 chữ số, và ta chưa bao giờ phải viết nó ra.
:::

::: example ex:pc-powers-of-three (Các lũy thừa của 3 theo môđun 7)
Các lũy thừa của 3 theo môđun 7 là $1, 3, 2, 6, 4, 5$, rồi $3^6 \equiv 1$, nên chúng lặp lại. @fig:clock-mod-7 vẽ chúng trên một mặt đồng hồ có 7 giờ. Vì $100 = 16 \cdot 6 + 4$, ta được $3^{100} = (3^6)^{16} \cdot 3^4 \equiv 3^4 \equiv 4 \pmod{7}$.
:::

::: figure fig:clock-mod-7 {fig=f1-clock-mod-7 width=0.45}
Các số nguyên theo môđun 7 trên một mặt đồng hồ. Các mũi tên nối các lũy thừa $3^0, 3^1, \dots, 3^5$, tức là 1, 3, 2, 6, 4 và 5. Bước tiếp theo đưa đường đi trở về 1, vì $3^6 \equiv 1 \pmod{7}$. Mọi giờ khác 0 đều nằm trên đường đi.
:::

::: example ex:pc-casting-out-nines (Dấu hiệu chia hết cho 9)
Vì $10 \equiv 1 \pmod{9}$, nên cũng có $10^k \equiv 1 \pmod{9}$ với mỗi $k$. Vậy một số có các chữ số thập phân $d_k \dots d_0$ (@def:base-representation) thỏa mãn
$$ d_k 10^k + \dots + d_1 10 + d_0 \equiv d_k + \dots + d_1 + d_0 \pmod{9} . $$
Theo môđun 9, một số đồng dư với tổng các chữ số của nó. Chẳng hạn, $2026 \equiv 2 + 0 + 2 + 6 = 10 \equiv 1 \pmod{9}$, và quả thật $2026 = 9 \cdot 225 + 1$. Nói riêng, $9 \mid n$ đúng khi 9 chia hết tổng các chữ số của $n$.
:::

::: pitfall pit:pc-no-division
Đồng dư có thể cộng và nhân, nhưng không thể chia. Từ $2 \cdot 3 \equiv 2 \cdot 0 \pmod{6}$, bạn không được giản ước 2: $3 \not\equiv 0 \pmod{6}$. @sec:fermat-euler cho thấy bạn được giản ước một thừa số nguyên tố cùng nhau với $n$. Các số mũ cũng không thể rút gọn theo môđun $n$: $2^{10} = 1024 \equiv 2 \pmod{7}$, nhưng $2^{3} = 8 \equiv 1 \pmod{7}$, dù $10 \equiv 3 \pmod{7}$. Theo môđun 7, các số mũ được rút gọn theo môđun 6, như @sec:fermat-euler giải thích.
:::

::: check chk:pc-congruences
1. Những đồng dư nào sau đây đúng: $39 \equiv 4 \pmod{7}$, $-3 \equiv 11 \pmod{7}$, $100 \equiv 1 \pmod{11}$?
2. Hãy tìm số dư của $2^{20}$ khi chia cho 7.
3. Hãy tìm chữ số tận cùng của $3^{2026}$.
4. Hãy chứng minh rằng $n^2 \equiv 0$ hoặc $n^2 \equiv 1 \pmod{4}$ với mỗi số nguyên $n$.
:::
