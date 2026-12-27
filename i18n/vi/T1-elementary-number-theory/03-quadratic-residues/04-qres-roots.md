---
title: Tìm căn bậc hai modulo p
source: content/T1-elementary-number-theory/03-quadratic-residues/04-qres-roots.md
source_hash: "b325d94a"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn Euler cho ta biết $x^2 \equiv a \pmod p$ có nghiệm, nhưng không cho biết nghiệm là gì. Thử $x = 1, 2, \dots$ tốn tới $p/2$ bước, vô dụng với một số nguyên tố có 100 chữ số. Mục này tìm căn với khoảng $(\log_2 p)^2$ phép nhân.

## Các số nguyên tố đồng dư 3 modulo 4

Với một nửa số các số nguyên tố, một lũy thừa là đủ.

::: proposition prop:qres-root-3-mod-4 (Căn modulo p đồng dư 3 mod 4)
Cho $p \equiv 3 \pmod 4$ là một số nguyên tố và $a$ là một thặng dư bậc hai modulo $p$. Khi đó $x = a^{(p+1)/4}$ thỏa $x^2 \equiv a \pmod p$.
:::

::: proof
Số mũ $(p + 1)/4$ là một số nguyên. Theo tiêu chuẩn Euler, $x^2 = a^{(p+1)/2} = a \cdot a^{(p-1)/2} \equiv a \cdot 1$.
:::

::: lean prop:qres-root-3-mod-4
:::

Modulo 23, $2$ là một thặng dư, vì $23 \equiv 7 \pmod 8$. Khi đó $x = 2^6 = 64 \equiv 18$, và $18^2 = 324 = 14 \cdot 23 + 2$. Căn còn lại là $-18 \equiv 5$.

Với $p \equiv 1 \pmod 4$, số mũ $(p + 1)/4$ không là số nguyên, và chưa biết lũy thừa đơn lẻ nào của $a$ dùng được cho mọi $p$ như vậy. Trở ngại là thừa số 2 trong $p - 1$. Viết
$$
p - 1 = 2^s q \quad \text{with } q \text{ odd}.
$$
Khi đó $p \equiv 3 \pmod 4$ là trường hợp $s = 1$. $s$ càng lớn thì càng cần nhiều công sức.

## Thuật toán Tonelli-Shanks

Ý tưởng là bắt đầu với một phỏng đoán $x$ mà bình phương của nó bằng $a$ nhân với một sai số $t$, rồi thu nhỏ sai số. Lấy $x = a^{(q+1)/2}$ và $t = a^q$. Khi đó $x^2 = a^{q+1} = a t$. Theo một nghĩa nào đó, sai số $t$ là một lũy thừa của 2: $t^{2^{s-1}} = a^{(p-1)/2} \equiv 1$, nên cấp của $t$ là một lũy thừa của 2. Nếu $t \equiv 1$, thì $x$ là một căn. Nếu không, ta nhân $x$ với một phần tử khả nghịch $b$ và nhân $t$ với $b^2$. Việc này giữ nguyên $x^2 \equiv a t$, và với một lựa chọn tốt của $b$, cấp của $t$ giảm xuống. Các phần tử khả nghịch $b$ được lấy từ một phi thặng dư bậc hai $z$. Phương pháp này là **thuật toán Tonelli-Shanks**.

::: algorithm alg:qres-sqrt (Tonelli-Shanks)
1. cho một số nguyên tố lẻ $p$, một thặng dư $a$, một phi thặng dư $z$, và $p - 1 = 2^s q$ với $q$ lẻ
2. đặt $m = s$, $c = z^q$, $t = a^q$ và $x = a^{(q+1)/2}$, tất cả modulo $p$
3. khi $t \not\equiv 1$
4. | tìm $i \geq 1$ nhỏ nhất với $t^{2^i} \equiv 1$, bằng cách bình phương lặp $t$
5. | đặt $b = c^{2^{m-i-1}}$
6. | thay $x$ bằng $x b$, $c$ bằng $b^2$, $t$ bằng $t b^2$, và $m$ bằng $i$
7. trả về $x$
:::

::: theorem thm:qres-tonelli-shanks (Thuật toán Tonelli-Shanks là đúng)
Cho $p$ là một số nguyên tố lẻ với $p - 1 = 2^s q$, $q$ lẻ, cho $a$ là một thặng dư và $z$ là một phi thặng dư modulo $p$. Khi đó @alg:qres-sqrt dừng sau nhiều nhất $s - 1$ vòng lặp, và trả về $x$ với $x^2 \equiv a \pmod p$. Nó dùng nhiều nhất $s^2 + 6 \log_2 p$ phép nhân modulo $p$.
:::

::: proof
Ta chỉ ra rằng ở đầu mỗi vòng, ba sự kiện sau đúng: (a) $x^2 \equiv a t$; (b) $c$ có cấp $2^m$; (c) cấp của $t$ chia hết $2^{m-1}$.

Lúc bắt đầu, (a) đã được chỉ ra ở trên. Với (b), $c^{2^{s-1}} = z^{(p-1)/2} \equiv -1$ theo tiêu chuẩn Euler, và $c^{2^s} = z^{p-1} \equiv 1$, nên $c$ có cấp đúng bằng $2^s$. Với (c), $t^{2^{s-1}} = a^{(p-1)/2} \equiv 1$.

Bây giờ xét một vòng với $t \not\equiv 1$. Theo (c), $t$ có cấp $2^i$ với $1 \leq i \leq m - 1$, nên bước 4 tìm được $i$ này, và $m - i - 1 \geq 0$. Theo (b) và @prop:ord-order-of-power, $b$ có cấp $2^{i+1}$, nên $c = b^2$ mới có cấp $2^i$, chính là (b) với $m = i$ mới. Tiếp theo, (a) lại đúng, vì $(x b)^2 = x^2 b^2 \equiv a \cdot t b^2$. Với (c), các phần tử khả nghịch $t^{2^{i-1}}$ và $(b^2)^{2^{i-1}}$ đều có cấp 2, nên cả hai đều $\equiv -1$, vì $-1$ là nghiệm duy nhất khác 1 của $x^2 \equiv 1$. Vậy $(t b^2)^{2^{i-1}} \equiv (-1)(-1) = 1$, và cấp của $t$ mới chia hết $2^{i-1}$.

Giá trị của $m$ giảm ít nhất 1 sau mỗi vòng, bắt đầu từ $s$. Một vòng cần $m \geq 2$, nên có nhiều nhất $s - 1$ vòng, và khi vòng lặp dừng, $t \equiv 1$ và (a) cho $x^2 \equiv a$. Một vòng tốn $i$ phép bình phương ở bước 4, $m - i - 1$ ở bước 5 và ba phép nhân, tổng cộng $m + 2$. Các giá trị của $m$ trong các vòng là những số khác nhau từ $s$ xuống 2, nên các vòng tốn nhiều nhất $\sum_{m=2}^{s} (m + 2) = (s - 1)(s + 6)/2 \leq s^2$. Ba lũy thừa ở bước 2 mỗi cái tốn nhiều nhất $2 \log_2 p$ phép nhân, với bình phương lặp.
:::

::: example ex:qres-tonelli-41 (Một căn bậc hai của 5 modulo 41)
Ở đây $p - 1 = 40 = 2^3 \cdot 5$, nên $s = 3$ và $q = 5$. Phi thặng dư nhỏ nhất là $z = 3$, vì $3^{20} = (3^4)^5 \equiv (-1)^5$. Bắt đầu với $c = 3^5 = 243 \equiv 38$, $t = 5^5 \equiv 9$ và $x = 5^3 = 125 \equiv 2$. Thật vậy, $x^2 = 4 \equiv 5 \cdot 9 = 45$. Các vòng được cho trong @fig:qres-tonelli. Ở vòng 1, $t = 9$ có cấp 4, nên $i = 2$, $b = c = 38$, và $x = 2 \cdot 38 \equiv 35$, $c = 38^2 \equiv 9$, $t = 9 \cdot 9 \equiv 40$. Ở vòng 2, $t \equiv -1$ có cấp 2, nên $i = 1$, $b = c = 9$, $x = 35 \cdot 9 = 315 \equiv 28$ và $t = 40 \cdot 81 \equiv 1$. Vậy $x = 28$, và thật vậy, $28^2 = 784 = 19 \cdot 41 + 5$.
:::

::: figure fig:qres-tonelli {fig=t1-qres-tonelli width=0.95}
Các vòng của thuật toán Tonelli-Shanks với $x^2 \equiv 5 \pmod{41}$. Mỗi vòng nhân $x$ với $b$ và nhân $t$ với $b^2$, và cấp của sai số $t$ giảm từ 4 xuống 2 rồi xuống 1.
:::

Gói `qres` cài đặt thuật toán, với lối tắt của @prop:qres-root-3-mod-4 cho $p \equiv 3 \pmod 4$ và lấy phi thặng dư nhỏ nhất làm $z$. Các phép kiểm thử kiểm tra căn với mọi thặng dư modulo mọi số nguyên tố dưới 2000.

```go file=examples/T1/qres/qres.go region=sqrt
    if p%4 == 3 {
        return modarith.PowMod(a, (p+1)/4, p), true
    }
    q, m := p-1, 0
    for q%2 == 0 {
        q /= 2
        m++ // p - 1 = 2^m q with q odd
    }
    c := modarith.PowMod(LeastNonresidue(p), q, p) // order 2^m
    t := modarith.PowMod(a, q, p)                  // the error
    x := modarith.PowMod(a, (q+1)/2, p)            // x^2 ≡ a t
    for t != 1 {
        i, u := 0, t
        for u != 1 {
            u = modarith.MulMod(u, u, p)
            i++ // t has order 2^i, and i < m
        }
        b := c
        for j := 0; j < m-i-1; j++ {
            b = modarith.MulMod(b, b, p) // b has order 2^(i+1)
        }
        x = modarith.MulMod(x, b, p)
        c = modarith.MulMod(b, b, p) // order 2^i
        t = modarith.MulMod(t, c, p) // order below 2^i
        m = i
    }
    return x, true
```

## Phi thặng dư

Thuật toán cần một phi thặng dư $z$. Một nửa số phần tử khả nghịch là phi thặng dư, nên một $z$ ngẫu nhiên là phi thặng dư với xác suất $1/2$, và tiêu chuẩn Euler kiểm tra được điều đó. Trung bình hai lần thử là đủ. Nhưng tính đến tháng 12 năm 2026, chưa có chứng minh nào đã được bình duyệt cho một phương pháp tìm phi thặng dư trong thời gian đa thức theo $\log p$ với mọi số nguyên tố mà không dùng may rủi. Một bản thảo của OpenAI, đề ngày 4 tháng 10 năm 2026, tuyên bố một phương pháp như vậy để tìm các nhân tử của đa thức modulo $p$ [@openai2026s]. Nó cũng sẽ cho một phi thặng dư: lấy một căn bậc hai của $-1$, rồi một căn bậc hai của căn đó, và cứ thế, cho đến khi không còn căn nào. Chương này không dùng đến bản thảo đó. Phép tìm $z = 2, 3, \dots$ dừng trước $\sqrt p + 1$ theo @prop:qres-least-nonresidue, quá chậm khi $p$ lớn. Nếu giả thuyết Riemann tổng quát đúng, phi thặng dư nhỏ nhất nhỏ hơn $2 (\ln p)^2$ [@bach1990], và phép tìm là nhanh. Với $p \equiv 3$ hoặc $5 \pmod 8$, $z = 2$ dùng được, theo @thm:qres-supplements.

Michele Cipolla đưa ra một phương pháp khác năm 1903. Chọn $t$ sao cho $t^2 - a$ là một phi thặng dư, và tính toán với các cặp $u + v\omega$, trong đó $\omega^2 = t^2 - a$, giống như với số phức. Khi đó $(t + \omega)^{(p+1)/2} \equiv x$ là một căn của $a$. Chi phí của nó không tăng theo $s$, nhưng nó cũng cần một phi thặng dư.

::: check chk:qres-roots
1. Hãy tìm một căn bậc hai của 3 modulo 23 bằng @prop:qres-root-3-mod-4.
2. Với $p = 17$, hãy tìm $s$ và $q$. Thuật toán Tonelli-Shanks có thể cần bao nhiêu vòng?
3. Vì sao thuật toán thất bại nếu $z$ là một thặng dư? Hãy xem xét cấp của $c$.
:::
