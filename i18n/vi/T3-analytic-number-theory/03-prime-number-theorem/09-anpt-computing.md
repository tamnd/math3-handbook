---
title: "Tính π(x)"
source: content/T3-analytic-number-theory/03-prime-number-theorem/09-anpt-computing.md
source_hash: "e6f5a2de"
translator: agent
reviewed_by: ""
---

Để tìm $\pi(10^{10})$, bạn có thể sàng mọi số tới $10^{10}$. Nhưng ta chỉ cần số các số nguyên tố, không cần danh sách của chúng. Legendre tìm ra một công thức đếm được mà không cần danh sách.

## Công thức của Legendre

Đặt $p_1 = 2$, $p_2 = 3$, và cứ như thế. Gọi $\phi(v, a)$ là số các số nguyên từ 1 đến $v$ không chia hết cho số nào trong các số nguyên tố $p_1, \dots, p_a$. Bắt đầu với các số còn lại sau khi bỏ các bội của $a - 1$ số nguyên tố đầu tiên. Trong các số đó, bỏ các bội của $p_a$. Đó là các số $p_a m$, trong đó $m \le \frac{v}{p_a}$ cũng là một số không chia hết cho số nào trong $a - 1$ số nguyên tố đầu tiên. Vậy
$$ \phi(v, a) = \phi(v, a - 1) - \phi\Big( \Big\lfloor \frac{v}{p_a} \Big\rfloor, a - 1 \Big) , \qquad \phi(v, 0) = v . $$ {#eq:anpt-legendre}
Nếu $a = \pi(\sqrt x)$ thì các số còn lại không vượt quá $x$ là 1 và các số nguyên tố lớn hơn $\sqrt x$. Vậy $\pi(x) = \phi(x, a) + a - 1$. @fig:anpt-legendre trình bày phép tính với $x = 100$: tổng có dấu là $\phi(100, 4) = 22$, và $\pi(100) = 22 + 4 - 1 = 25$.

::: figure fig:anpt-legendre {fig=t3-anpt-legendre width=1}
Đệ quy của Legendre cho $\phi(100, 4)$. Nhánh nét liền giữ nguyên số. Nhánh nét đứt chia số đó cho số nguyên tố của tầng, bỏ phần dư, và đổi dấu. Các số ở dưới cùng, kèm dấu của chúng, có tổng là 22.
:::

Cây có tới $2^a$ lá, và với $x = 10^6$ ta có $a = 168$. Nhưng hãy nhìn các số trong cây. Mỗi số có dạng $\big\lfloor \frac xk \big\rfloor$ với một $k$ nào đó, vì $\big\lfloor \frac{\lfloor x/k \rfloor}{p} \big\rfloor = \big\lfloor \frac{x}{kp} \big\rfloor$. Có không quá $2 \sqrt x$ số khác nhau có dạng này: không quá $\sqrt x$ số trong đó có $k \le \sqrt x$, và các số còn lại nhỏ hơn $\sqrt x$. Vì thế ta đi qua cây theo từng tầng và giữ một ô trong bảng cho mỗi số này.

Gọi $S(v)$ là số các $n$ với $2 \le n \le v$ mà $n$ là số nguyên tố hoặc $n$ không chia hết cho số nguyên tố nào đã dùng cho đến lúc này. Lúc đầu $S(v) = v - 1$. Một số nguyên tố $p$ loại các số $pm$, trong đó $m \ge p$ và $m$ không có thừa số nguyên tố nào nhỏ hơn $p$. Có $S(\lfloor \frac vp \rfloor) - S(p - 1)$ số như vậy, và không có số nào nếu $v < p^2$.

::: algorithm alg:anpt-prime-count (Số các số nguyên tố không vượt quá x)
**Đầu vào:** một số nguyên $x \ge 1$.

1. gọi $V$ là tập mọi $\lfloor \frac xk \rfloor$ với $1 \le k \le x$, và đặt $S(v) = v - 1$ với $v \in V$
2. với $p = 2, 3, \dots$ chừng nào $p^2 \le x$
   | nếu $S(p) = S(p - 1)$ thì $p$ không phải là số nguyên tố, và chuyển sang $p$ tiếp theo
   | với mọi $v \in V$ có $v \ge p^2$, từ số lớn nhất đến số nhỏ nhất
   | đặt $S(v) = S(v) - \big( S(\lfloor \frac vp \rfloor) - S(p - 1) \big)$

**Đầu ra:** $S(x) = \pi(x)$.
:::

Thứ tự từ lớn đến nhỏ là quan trọng: ở vế phải, $S(\lfloor \frac vp \rfloor)$ cần là giá trị cũ.

```go file=examples/T3/pnt/count.go region=count
// PrimeCount returns the number of primes up to x >= 1, and the number of
// subtractions that it needed. It uses about 2 sqrt(x) numbers of memory.
func PrimeCount(x int) (count, steps int) {
    r := isqrt(x)
    small := make([]int, r+1) // small[v] is the count for v
    large := make([]int, r+1) // large[k] is the count for x/k
    for i := 1; i <= r; i++ {
        small[i], large[i] = i-1, x/i-1
    }
    for p := 2; p <= r; p++ {
        if small[p] == small[p-1] {
            continue // p is not a prime
        }
        before := small[p-1] // the number of primes below p
        for k := 1; k <= r && x/k >= p*p; k++ {
            if k*p <= r {
                large[k] -= large[k*p] - before
            } else {
                large[k] -= small[x/(k*p)] - before
            }
            steps++
        }
        for v := r; v >= p*p; v-- {
            small[v] -= small[v/p] - before
            steps++
        }
    }
    return large[1], steps
}
```

Có bao nhiêu phép trừ? Tập $V$ có không quá $2 \sqrt x$ phần tử, nên các số nguyên tố $p \le x^{1/4}$ cho tổng cộng không quá $2 x^{3/4}$ bước. Với $p > x^{1/4}$, một giá trị $\lfloor \frac xk \rfloor \ge p^2$ có $k \le \frac{x}{p^2}$, nên có không quá $\frac{x}{p^2}$ bước. Tổng của $\frac{1}{n^2}$ trên $n > y$ không vượt quá $\frac{1}{\lfloor y \rfloor} \le \frac2y$, nên các số nguyên tố này cũng cho không quá $2x^{3/4}$ bước. Tổng cộng là $O(x^{3/4})$.

## Tính tích phân lôgarit bằng một chuỗi

Với $t = e^v$, tích phân $\operatorname{li}(x)$ trở thành $\int_{\log 2}^{\log x} \frac{e^v}{v}\, dv$. Chuỗi của $e^v$ hội tụ đều trên các khoảng bị chặn, nên ta có thể lấy tích phân từng số hạng:
$$ \operatorname{li}(x) = \log \log x - \log \log 2 + \sum_{k = 1}^\infty \frac{\log^k x - \log^k 2}{k \cdot k!} . $$ {#eq:anpt-li-series}
Khác với @eq:anpt-li-expansion, chuỗi này hội tụ với mọi $x \ge 2$, và mọi số hạng của nó đều $\ge 0$, nên không có chữ số nào bị mất do triệt tiêu.

::: algorithm alg:anpt-li (Tích phân lôgarit)
**Đầu vào:** một số thực $x \ge 2$ và số các số hạng $K$, chẳng hạn $K = \lceil 3 \log x \rceil + 50$.

1. đặt $u = \log x$, $a = \log 2$, $r = 1$, $q = 1$ và $s = \log \frac ua$
2. với $k = 1, \dots, K$
   | nhân $r$ với $\frac uk$ và $q$ với $\frac ak$, để $r = \frac{u^k}{k!}$ và $q = \frac{a^k}{k!}$
   | cộng $\frac{r - q}{k}$ vào $s$

**Đầu ra:** $s$, một giá trị của $\operatorname{li}(x)$.
:::

Các số hạng sau $k = K$ nhỏ, vì ở đó $\frac uk \le \frac13$. Với $x = 10^6$, chương trình cho $78\,626.504$.

## Cuộc đua

| $x$ | $\pi(x)$ | $\operatorname{li}(x) - \pi(x)$ | số bước | $x^{3/4}$ |
| --- | --- | --- | --- | --- |
| $10^6$ | 78 498 | 128.5 | 24 652 | 31 623 |
| $10^8$ | 5 761 455 | 753.3 | 614 552 | 1 000 000 |
| $10^9$ | 50 847 534 | 1 699.9 | 3 092 168 | 5 623 413 |
| $10^{10}$ | 455 052 511 | 3 102.5 | 15 697 618 | 31 622 777 |
| $10^{12}$ | 37 607 912 018 | 38 261.8 | 413 540 485 | 1 000 000 000 |

Với $x = 10^{12}$, số $\operatorname{li}(x)$ có sáu chữ số đầu trùng với $\pi(x)$. Trong bảng, hiệu luôn dương. Với hàm $\operatorname{li}$ của chúng ta, chương trình tìm được $\pi(x) < \operatorname{li}(x)$ với mọi $x$ có $8 \le x \le 10^6$.

Có đúng là $\pi(x) < \operatorname{li}(x)$ với mọi $x \ge 8$ không? Năm 1914, Littlewood chứng minh rằng hiệu $\pi(x) - \operatorname{li}(x)$ đổi dấu vô hạn lần [@littlewood1914]. Vậy một bảng trông rõ ràng tới $10^{12}$ vẫn cho một hình ảnh sai. Chương 7 nối sai số với các không điểm của $\zeta(s)$ và trở lại với định lý Littlewood.

::: check chk:anpt-computing
1. Tính $\pi(30)$ bằng @eq:anpt-legendre.
2. Trong thuật toán với $x = 100$, những số nào thuộc $V$? Những giá trị nào thay đổi với $p = 7$?
3. Vì sao phép thử $S(p) = S(p - 1)$ cho biết $p$ có phải là số nguyên tố hay không?
:::
