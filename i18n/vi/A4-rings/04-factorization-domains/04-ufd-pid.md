---
title: Miền iđêan chính
source: content/A4-rings/04-factorization-domains/04-ufd-pid.md
source_hash: "53591517"
translator: agent
reviewed_by: ""
---

Chương 1 đã chỉ ra rằng mọi iđêan của $\mathbb{Z}$ đều là iđêan chính (@thm:rng-ideals-of-z). Chứng minh lấy một phần tử khác không có giá trị tuyệt đối nhỏ nhất và chia cho nó. Cùng chứng minh đó chạy được trong mọi miền Euclid.

::: definition def:ufd-pid (Miền iđêan chính)
Một **miền iđêan chính**, viết tắt là PID, là một miền nguyên trong đó mọi iđêan đều là iđêan chính: mọi iđêan $I$ đều bằng $(d)$ với một $d$ nào đó thuộc $R$.
:::

::: lean def:ufd-pid
:::

::: theorem thm:ufd-euclidean-pid (Một miền Euclid là một PID)
Mọi miền Euclid đều là một miền iđêan chính.
:::

::: proof
Cho $I$ là một iđêan của miền Euclid $R$. Nếu $I = \{0\}$, thì $I = (0)$. Trong trường hợp ngược lại, chọn $d \neq 0$ thuộc $I$ có giá trị $\delta$ nhỏ nhất. Khi đó $(d) \subseteq I$. Với $a$ thuộc $I$, hãy chia: $a = qd + r$ với $r = 0$ hoặc $\delta(r) < \delta(d)$. Mà $r = a - qd$ thuộc $I$, nên $\delta(r) < \delta(d)$ sẽ mâu thuẫn với cách chọn $d$. Vậy $r = 0$ và $a \in (d)$. Do đó $I = (d)$.
:::

::: lean thm:ufd-euclidean-pid
:::

Vậy $\mathbb{Z}$, $F[x]$ và $\mathbb{Z}[i]$ là các miền iđêan chính. Mỗi iđêan được sinh bởi một phần tử khác không bất kỳ có cỡ nhỏ nhất của nó: số nguyên dương nhỏ nhất, một đa thức có bậc nhỏ nhất, một số nguyên Gauss có chuẩn nhỏ nhất.

::: example ex:ufd-not-pid (Ba miền nguyên không phải PID)
1. Trong $\mathbb{Z}[x]$ iđêan $(2, x)$ không phải iđêan chính (@exr:rquo-2x-not-principal).
2. Trong $F[x, y]$ trên một trường $F$, iđêan $(x, y)$ không phải iđêan chính. Một phần tử sinh sẽ chia hết $x$ và $y$, nên nó sẽ là một hằng số khác không, và khi đó iđêan sẽ chứa $1$. Nhưng mỗi phần tử của $(x, y)$ có hệ số tự do bằng $0$.
3. Trong $\mathbb{Z}[\sqrt{-5}]$ iđêan $P = (2, 1 + \sqrt{-5})$ không phải iđêan chính. Nếu $P = (d)$, thì $d$ chia hết $2$ và $1 + \sqrt{-5}$, nên $N(d)$ chia hết 4 và 6, và $N(d)$ bằng 1 hoặc 2. Không phần tử nào có chuẩn 2, nên $d = \pm 1$ và $P$ là toàn bộ vành. Nhưng ánh xạ $a + b\sqrt{-5} \mapsto \overline{a + b}$ là một đồng cấu vành lên $\mathbb{F}_2$ gửi $2$ và $1 + \sqrt{-5}$ tới $\bar 0$ và gửi $1$ tới $\bar 1$. Vậy $1 \notin P$.
:::

Ánh xạ trong phần 3 là một đồng cấu vì $\sqrt{-5}$ đi tới $\bar 1$ và $(\sqrt{-5})^2 = -5$ đi tới $\bar 1 = \bar 1^2$. @sec:ufd-failure quay lại iđêan $P$.

## Ước chung lớn nhất và đẳng thức Bézout trong một PID

Trong một PID, ước chung lớn nhất đến từ một iđêan, không cần thuật toán nào.

::: proposition prop:ufd-pid-bezout (Ước chung lớn nhất trong một PID)
Cho $R$ là một PID, và cho $a$ và $b$ là các phần tử của $R$. Gọi $d$ là một phần tử sinh của iđêan $(a, b) = \{sa + tb : s, t \in R\}$. Khi đó $d$ là một ước chung lớn nhất của $a$ và $b$, và $d = sa + tb$ với một $s$ và $t$ nào đó thuộc $R$.
:::

::: proof
Vì $d \in (a, b)$, nên $d = sa + tb$ với một $s$ và $t$ nào đó. Vì $a \in (d)$ và $b \in (d)$, nên $d$ chia hết $a$ và $b$. Nếu $c$ chia hết $a$ và $b$, thì $c$ chia hết $sa + tb = d$.
:::

::: lean prop:ufd-pid-bezout
:::

Vậy “$\gcd(a, b) = 1$” có nghĩa là $(a, b) = R$: một tổ hợp $sa + tb$ nào đó bằng $1$. Các phần tử $a$ và $b$ như vậy được gọi là [[coprime|nguyên tố cùng nhau]], như trong F1.

## Phần tử bất khả quy trong một PID

Trong một PID, các phần tử bất khả quy hoạt động giống các số nguyên tố trong $\mathbb{Z}$.

::: proposition prop:ufd-pid-irreducible-maximal (Phần tử bất khả quy trong một PID)
Cho $R$ là một PID và $p$ là một phần tử bất khả quy của $R$. Khi đó $(p)$ là một iđêan tối đại. Vậy $(p)$ là một iđêan nguyên tố, $p$ là một phần tử nguyên tố, và $R/(p)$ là một trường.
:::

::: proof
Vì $p$ không khả nghịch, nên $(p) \neq R$. Cho $J$ là một iđêan với $(p) \subseteq J \subseteq R$. Khi đó $J = (d)$ với một $d$ nào đó, và $p \in (d)$, nên $p = dc$. Vì $p$ bất khả quy, $d$ hoặc $c$ khả nghịch. Nếu $d$ khả nghịch, thì $J = R$. Nếu $c$ khả nghịch, thì $d = c^{-1}p$ và $J = (p)$. Vậy $(p)$ là tối đại. Theo @prop:rquo-maximal-is-prime nó là nguyên tố, nên $p$ nguyên tố theo @prop:ufd-prime-ideal, và $R/(p)$ là một trường theo @thm:rquo-prime-maximal.
:::

::: lean prop:ufd-pid-irreducible-maximal
:::

Vậy trong một PID, với các phần tử, các từ “bất khả quy” và “nguyên tố” có cùng nghĩa, và các iđêan $(p)$ với $p$ bất khả quy là tối đại. @exr:ufd-pid-prime-maximal chỉ ra rằng mọi iđêan nguyên tố khác không của một PID đều có dạng này. Với các đa thức, điều này cho kết quả sau.

::: corollary cor:ufd-polynomial-field (Các iđêan của F[x])
Cho $F$ là một trường. Khi đó $F[x]$ là một PID. Các iđêan nguyên tố khác không của nó là các iđêan $(f)$ với $f$ bất khả quy, chúng đều tối đại, và mỗi iđêan có đúng một phần tử sinh đơn khởi.
:::

::: proof
$F[x]$ là miền Euclid, nên nó là một PID theo @thm:ufd-euclidean-pid. Một iđêan khác không $(f)$ là nguyên tố khi và chỉ khi $f$ là một phần tử nguyên tố (@prop:ufd-prime-ideal), và điều này xảy ra khi và chỉ khi $f$ bất khả quy, theo @prop:ufd-prime-irreducible và @prop:ufd-pid-irreducible-maximal. Khi đó $(f)$ là tối đại. Các phần tử sinh của $(f)$ là các phần tử liên kết $cf$ với $c \neq 0$, và đúng một trong số chúng là đơn khởi.
:::

::: lean cor:ufd-polynomial-field
:::

Điều này khớp với @prop:rquo-irreducible-maximal, mệnh đề đã cho thấy $F[x]/(f)$ là một trường khi và chỉ khi $f$ bất khả quy.

## Một PID không có hàm Euclid

Không phải mọi PID đều là miền Euclid. Ví dụ chuẩn là vành
$$ \mathbb{Z}\Bigl[\tfrac{1 + \sqrt{-19}}{2}\Bigr] = \Bigl\{ a + b \, \tfrac{1 + \sqrt{-19}}{2} : a, b \in \mathbb{Z} \Bigr\} . $$
Năm 1949 Motzkin đã chứng minh rằng vành này hoàn toàn không có hàm Euclid nào [@motzkin1949]. Một chứng minh rằng mọi iđêan của nó là iđêan chính cần một tiêu chuẩn yếu hơn phép chia có dư. Campoli đưa ra một chứng minh ngắn cho cả hai sự kiện [@campoli1988], và @exr:ufd-motzkin đi theo lập luận của Motzkin. Ta phát biểu kết quả và không dùng nó.

::: check chk:ufd-pid
1. Tìm một phần tử sinh của iđêan $(4, 6)$ của $\mathbb{Z}$, và của iđêan $(x^2 - 1, x^2 - 3x + 2)$ của $\mathbb{Q}[x]$.
2. Tìm một phần tử sinh của iđêan $(5, 3 + i)$ của $\mathbb{Z}[i]$.
3. $\mathbb{Z}[i]/(3)$ có phải là một trường không? $\mathbb{Z}[i]/(5)$ thì sao?
4. Chứng minh rằng mọi trường đều là một PID. Những phần tử nào của một trường là bất khả quy?
:::
