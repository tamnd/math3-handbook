---
title: Định lý phần dư Trung Hoa như một ánh xạ
source: content/T1-elementary-number-theory/01-integers-mod-n/04-zn-crt.md
source_hash: "827095f8"
translator: agent
reviewed_by: ""
---

F1 đã chứng minh rằng một hệ $x \equiv a \pmod m$, $x \equiv b \pmod n$ với $\gcd(m, n) = 1$ có đúng một nghiệm modulo $mn$ (@thm:chinese-remainder). Ở đây ta đọc định lý như một ánh xạ giữa hai tập các lớp, và ta thấy rằng ánh xạ giữ nguyên tổng, tích và các phần tử khả nghịch. Điều này biến mọi câu hỏi modulo $n$ thành các câu hỏi modulo các lũy thừa nguyên tố của $n$.

## Ánh xạ

Cho $m, n \geq 2$. Gửi một lớp $x$ modulo $mn$ tới cặp các lớp của nó modulo $m$ và modulo $n$:
$$ \rho(x) = (x \bmod m, \; x \bmod n) . $$
Ánh xạ được định nghĩa tốt: nếu $x \equiv x' \pmod{mn}$, thì $x \equiv x'$ modulo $m$ và modulo $n$. Ta cộng và nhân các cặp theo từng thành phần, nên $\mathbb{Z}/m\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}$ cũng là một vành.

::: theorem thm:zn-crt-map (Ánh xạ phần dư Trung Hoa)
Cho $m, n \geq 2$ với $\gcd(m, n) = 1$. Ánh xạ $\rho$ từ $\mathbb{Z}/mn\mathbb{Z}$ tới $\mathbb{Z}/m\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}$ là một song ánh, và $\rho(x + y) = \rho(x) + \rho(y)$, $\rho(xy) = \rho(x) \rho(y)$ và $\rho(1) = (1, 1)$. Một lớp $x$ là khả nghịch modulo $mn$ khi và chỉ khi cả hai thành phần của $\rho(x)$ đều khả nghịch.
:::

::: proof
Ánh xạ là toàn ánh, vì mỗi cặp $(a, b)$ là $\rho(x)$ với $x$ là một nghiệm của hệ trong @thm:chinese-remainder. Cả hai tập đều có $mn$ phần tử, nên một toàn ánh là một song ánh. Các quy tắc cho tổng và tích đúng vì phép rút gọn modulo $m$ và modulo $n$ giữ nguyên tổng và tích (@prop:pc-congruence-arithmetic).

Với các phần tử khả nghịch, cho $x y \equiv 1 \pmod{mn}$. Khi đó $\rho(x) \rho(y) = \rho(1) = (1, 1)$, nên cả hai thành phần của $\rho(x)$ đều khả nghịch. Ngược lại, cho $\rho(x) = (a, b)$ với $a$ và $b$ khả nghịch. Lấy $y$ với $\rho(y) = (a^{-1}, b^{-1})$, nó tồn tại vì $\rho$ là toàn ánh. Khi đó $\rho(xy) = (1, 1) = \rho(1)$, và $xy = 1$ vì $\rho$ là đơn ánh.
:::

::: lean thm:zn-crt-map
:::

@fig:zn-crt-units vẽ ánh xạ này với $15 = 3 \cdot 5$. Các lớp modulo 15 nằm trong một lưới 3 nhân 5, hàng cho bởi lớp modulo 3 và cột cho bởi lớp modulo 5. Các phần tử khả nghịch lấp đầy các hàng của các phần tử khả nghịch modulo 3 và các cột của các phần tử khả nghịch modulo 5, nên có $2 \cdot 4 = 8$ phần tử như vậy.

::: figure fig:zn-crt-units {fig=t1-zn-crt-units width=0.55}
Các lớp modulo 15 được đặt theo số dư của chúng modulo 3 (hàng) và modulo 5 (cột). Mỗi ô chứa một lớp, nên ánh xạ $\rho$ là một song ánh. Tám phần tử khả nghịch (màu xanh) là các ô có hàng là 1 hoặc 2 và có cột là 1, 2, 3 hoặc 4.
:::

Đếm các phần tử khả nghịch ở cả hai phía lại cho ta thấy hàm Euler có tính nhân (@prop:pc-phi-multiplicative): $\varphi(mn) = \varphi(m) \varphi(n)$ khi $\gcd(m, n) = 1$. Với hơn hai môđun, cùng chứng minh đó cho một song ánh từ $\mathbb{Z}/n\mathbb{Z}$ lên tích của các $\mathbb{Z}/p^k\mathbb{Z}$ theo các lũy thừa nguyên tố $p^k$ trong $n$ (@cor:pc-crt-many).

## Đếm nghiệm

Cho $f$ là một đa thức với hệ số nguyên. Khi đó $f(x) \equiv 0 \pmod{mn}$ khi và chỉ khi $f(x) \equiv 0$ modulo $m$ và modulo $n$, vì $\rho$ giữ nguyên tổng và tích. Vậy song ánh $\rho$ ghép các nghiệm của $f$ modulo $mn$ với các cặp nghiệm modulo $m$ và modulo $n$.

::: proposition prop:zn-root-count (Đếm nghiệm bằng định lý phần dư Trung Hoa)
Cho $f$ là một đa thức với hệ số nguyên, và cho $N(n)$ là số các $x$ trong $\mathbb{Z}/n\mathbb{Z}$ với $f(x) = 0$. Nếu $\gcd(m, n) = 1$, thì $N(mn) = N(m) N(n)$. Vậy với $n = p_1^{k_1} \cdots p_r^{k_r}$,
$$ N(n) = N(p_1^{k_1}) \cdots N(p_r^{k_r}) . $$
:::

Ví dụ, $x^2 \equiv 1$ có hai nghiệm $\pm 1$ modulo 3 và modulo 5. Vậy nó có bốn nghiệm modulo 15, cụ thể là 1, 4, 11 và 14. @fig:zn-root-counts cho thấy $N(n)$ của phương trình đồng dư này với $n \leq 100$. Hai mục tiếp theo tìm $N(p^k)$.

## Các môđun không nguyên tố cùng nhau

Nếu $\gcd(m, n) > 1$, ánh xạ $\rho$ không là đơn ánh. Từ $\mathbb{Z}/12\mathbb{Z}$ tới $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ nó gửi cả 0 và 6 tới $(0, 0)$. Khi đó một hệ có thể vô nghiệm, như @pit:pc-crt-coprime đã cảnh báo, nhưng điều đó dễ phát hiện.

::: proposition prop:zn-crt-general (Hệ với các môđun bất kỳ)
Cho $m, n \geq 1$, $g = \gcd(m, n)$ và $L = \operatorname{lcm}(m, n)$. Hệ $x \equiv a \pmod m$, $x \equiv b \pmod n$ có nghiệm khi và chỉ khi $a \equiv b \pmod g$. Khi đó các nghiệm của nó tạo thành một lớp modulo $L$.
:::

::: proof
Nếu $x$ là một nghiệm, thì $g$ chia hết $x - a$ và $x - b$, nên $g \mid a - b$. Ngược lại, cho $g \mid a - b$. Ta cần $x = a + mt$ với $a + mt \equiv b \pmod n$, tức là $mt \equiv b - a \pmod n$. Theo @thm:zn-linear-congruence phương trình này có một nghiệm $t$, vì $g \mid b - a$. Nếu $x$ và $x'$ là hai nghiệm, thì $m$ và $n$ chia hết $x - x'$. Một bội chung của $m$ và $n$ có, với mỗi số nguyên tố, số mũ ít nhất bằng số mũ lớn hơn trong hai số mũ (@prop:pc-divisors), nên $L$ chia hết $x - x'$. Và mỗi $x'$ với $L \mid x - x'$ lại là một nghiệm.
:::

::: example ex:zn-crt-nonprime (Các môđun 4 và 6)
Với $x \equiv 3 \pmod 4$ và $x \equiv 5 \pmod 6$, $g = 2$ chia hết $5 - 3$. Viết $x = 3 + 4t$; khi đó $4t \equiv 2 \pmod 6$, nên $2t \equiv 1 \pmod 3$ và $t \equiv 2$. Vậy $x = 11$, và các nghiệm là lớp của 11 modulo $L = 12$. Hệ $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 6$ vô nghiệm: $x$ sẽ vừa lẻ vừa chẵn.
:::

::: check chk:zn-crt
1. Hãy tìm $\rho(7)$ và $\rho^{-1}(2, 3)$ với $\rho$ từ $\mathbb{Z}/15\mathbb{Z}$ tới $\mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z}$.
2. $x^2 \equiv 1 \pmod{105}$ có bao nhiêu nghiệm?
3. Hãy giải $x \equiv 2 \pmod 9$, $x \equiv 5 \pmod{12}$.
:::
