---
title: Số nguyên tố và bổ đề Euclid
source: content/F1-proofs/09-primes-congruences/01-primes.md
source_hash: "13ea0b22"
translator: agent
reviewed_by: ""
---

Lấy 12 viên sỏi và xếp chúng thành một hình chữ nhật. Bạn làm được theo vài cách: một hàng 12 viên, hai hàng 6 viên, hoặc ba hàng 4 viên. Bây giờ lấy 7 viên sỏi. Hình chữ nhật duy nhất là một hàng 7 viên. Một số như 7, không xếp được thành hình chữ nhật nào có từ hai hàng trở lên và mỗi hàng có từ hai viên trở lên, là một số nguyên tố.

## Số nguyên tố

::: definition def:prime (Số nguyên tố)
Số tự nhiên $p$ là một **số nguyên tố** nếu $p \geq 2$ và các ước dương duy nhất của $p$ là 1 và $p$. Một số tự nhiên $n \geq 2$ không phải là số nguyên tố là một **hợp số**.
:::

::: lean def:prime
:::

Vậy $n \geq 2$ là hợp số khi và chỉ khi $n = ab$ với các số tự nhiên $a$ và $b$ thỏa $1 < a < n$ và $1 < b < n$. Nếu $n$ có một ước dương $a$ khác 1 và khác $n$, thì $n = ab$, và $b = n / a$ cũng nằm hẳn giữa 1 và $n$.

::: example ex:pc-small-primes (Các số nguyên tố nhỏ)
- Các số nguyên tố nhỏ hơn 30 là 2, 3, 5, 7, 11, 13, 17, 19, 23 và 29.
- 2 là số nguyên tố chẵn duy nhất: mỗi số chẵn $n > 2$ có ước 2 với $1 < 2 < n$.
- $91 = 7 \cdot 13$ là hợp số, dù thoạt nhìn nó trông giống số nguyên tố.
- 1 không phải là số nguyên tố, cũng không phải là hợp số. Định nghĩa đòi hỏi $p \geq 2$.
:::

Làm thế nào để kiểm tra một số như 97 có phải là số nguyên tố không? Bạn có thể thử từng ước từ 2 đến 96. Mệnh đề sau cho thấy bạn có thể dừng sớm hơn nhiều.

::: proposition prop:pc-trial-division (Phép chia thử)
Nếu $n \geq 2$ là hợp số, thì $n$ có một ước nguyên tố $p$ với $p^2 \leq n$.
:::

::: proof
Viết $n = ab$ với $1 < a \leq b < n$. Khi đó $a^2 \leq ab = n$. Số $a \geq 2$ có một ước nguyên tố $p$ (@ex:ind-prime-divisor), và $p \leq a$, nên $p^2 \leq a^2 \leq n$. Vì $p \mid a$ và $a \mid n$, nên cũng có $p \mid n$.
:::

::: lean prop:pc-trial-division
:::

Với 97, các số nguyên tố thỏa $p^2 \leq 97$ là 2, 3, 5 và 7, vì $11^2 = 121$. Không số nào trong chúng chia hết 97, nên 97 là số nguyên tố. Với 91, phép thử tìm ra $7 \mid 91$ ở lần thử thứ tư.

## Sàng Eratosthenes

Để liệt kê mọi số nguyên tố không vượt quá $n$, gạch bỏ các hợp số thì nhanh hơn kiểm tra từng số. Đây là **sàng Eratosthenes**, mà bạn đã gặp ở phần mở đầu của chương.

::: algorithm alg:sieve (Sàng Eratosthenes)
1. cho $n \geq 2$
2. viết các số $2, 3, \dots, n$, chưa số nào bị gạch
3. với $p = 2, 3, \dots, n$
4. | nếu $p$ chưa bị gạch, thì $p$ là số nguyên tố; gạch bỏ $p^2, p^2 + p, p^2 + 2p, \dots$ cho đến $n$
5. trả về các số chưa bị gạch
:::

::: lean alg:sieve
:::

Vì sao việc gạch bỏ bắt đầu từ $p^2$? Một bội nhỏ hơn $kp$ với $2 \leq k < p$ có một thừa số nguyên tố nhỏ hơn $p$, nên một vòng trước đó đã gạch nó rồi. Cũng vì lý do đó, các vòng với $p^2 > n$ không gạch bỏ gì. Với $n = 100$, công việc kết thúc sau $p = 7$, như @fig:sieve-100 cho thấy. Thuật toán này đúng. Một số chỉ bị gạch khi nó là một bội $kp$ với $k \geq 2$, nên nó là hợp số. Mỗi hợp số $n$ bị gạch ở vòng của ước nguyên tố nhỏ nhất của nó. Viết bằng Go:

```go file=examples/F1/sieve/sieve.go region=sieve
// Primes returns the primes p with 2 <= p <= n, in increasing order.
func Primes(n int) []int {
    crossed := make([]bool, n+1)
    var primes []int
    for p := 2; p <= n; p++ {
        if crossed[p] {
            continue
        }
        primes = append(primes, p)
        for m := p * p; m <= n; m += p {
            crossed[m] = true
        }
    }
    return primes
}
```

Cùng gói đó phân tích một số ra thừa số bằng phép chia thử:

```go file=examples/F1/sieve/sieve.go region=factor
// Factor returns the prime factors of n >= 2, in increasing order and with
// repeats: Factor(360) is [2 2 2 3 3 5]. It tries the divisors d with
// d*d <= n, since a number with no such divisor is prime.
func Factor(n int) []int {
    var fs []int
    for d := 2; d*d <= n; d++ {
        for n%d == 0 {
            fs = append(fs, d)
            n /= d
        }
    }
    if n > 1 {
        fs = append(fs, n)
    }
    return fs
}
```

## Bổ đề Euclid

Sau đây là tính chất của số nguyên tố mà cả phần còn lại của chương dựa vào. Hãy bắt đầu với một số không phải là số nguyên tố. Số 6 chia hết $4 \cdot 9 = 36$, nhưng 6 không chia hết 4 và cũng không chia hết 9: thừa số 2 của 6 nằm trong 4, còn thừa số 3 nằm trong 9. Một số nguyên tố không thể tách ra như vậy.

::: theorem thm:euclid-lemma (Bổ đề Euclid)
Cho $p$ là một số nguyên tố, và cho $a$ và $b$ là các số nguyên. Nếu $p \mid ab$ thì $p \mid a$ hoặc $p \mid b$.
:::

::: proof
Giả sử $p \mid ab$ và $p \nmid a$. Số $\gcd(p, a)$ là một ước dương của $p$, nên nó bằng 1 hoặc $p$. Nó không bằng $p$, vì $p \nmid a$. Vậy $\gcd(p, a) = 1$, và @lem:div-coprime-divides cho $p \mid b$.
:::

::: lean thm:euclid-lemma
:::

Đây là **bổ đề Euclid**, Mệnh đề 30 của Quyển VII trong bộ Cơ sở. Chứng minh ngắn vì đẳng thức Bézout đã làm phần việc chính ở Chương 8. Một phép thử: $7 \mid 8 \cdot 35$, và 7 chia hết 35. Bổ đề nói rằng một trong hai thừa số phải là bội của 7, và quả đúng như vậy.

Bổ đề Euclid đặc trưng cho các số nguyên tố: một số $n \geq 2$ không phải là số nguyên tố thì không thỏa bổ đề. Viết $n = ab$ với $1 < a, b < n$. Khi đó $n \mid ab$, nhưng $n \nmid a$ và $n \nmid b$, vì $0 < a, b < n$. Đây là ví dụ về 6, 4 và 9 ở dạng tổng quát.

Bổ đề mở rộng được cho tích của nhiều hơn hai thừa số.

::: corollary cor:pc-euclid-many (Số nguyên tố và tích dài)
Cho $p$ là một số nguyên tố. Nếu $p \mid a_1 a_2 \cdots a_k$ thì $p \mid a_i$ với một $i$ nào đó. Nói riêng, nếu $p$ chia hết một tích các số nguyên tố $q_1 q_2 \cdots q_k$ thì $p = q_i$ với một $i$ nào đó.
:::

::: proof
Quy nạp theo $k$. Với $k = 1$ thì không có gì phải chứng minh. Cho $k \geq 1$, và giả sử $p \mid (a_1 \cdots a_k) a_{k+1}$. Theo @thm:euclid-lemma, $p \mid a_1 \cdots a_k$ hoặc $p \mid a_{k+1}$. Trong trường hợp thứ nhất, giả thiết quy nạp cho một $i \leq k$ với $p \mid a_i$. Với phần thứ hai, $p \mid q_i$ với $q_i$ là số nguyên tố, và $p \geq 2$, nên $p = q_i$.
:::

::: lean cor:pc-euclid-many
:::

::: pitfall pit:pc-one-not-prime
Đừng coi 1 là số nguyên tố. Lý do không phải là một ý thích tùy tiện. Nếu 1 là số nguyên tố, thì $6 = 2 \cdot 3 = 1 \cdot 2 \cdot 3 = 1 \cdot 1 \cdot 2 \cdot 3$ sẽ là ba cách phân tích ra thừa số nguyên tố khác nhau, và tính duy nhất ở @sec:unique-factorization sẽ không còn đúng. Cũng lưu ý rằng các số nguyên tố trong cuốn sách này đều dương. Số $-7$ có tính chất của bổ đề Euclid, nhưng ta gọi nó là số đối của một số nguyên tố.
:::

::: check chk:pc-primes
1. Những số nào trong 51, 53, 57 và 59 là số nguyên tố?
2. Bạn phải thử những số nguyên tố nào để chứng minh 199 là số nguyên tố?
3. Hãy tìm các số nguyên $a$ và $b$ với $10 \mid ab$, $10 \nmid a$ và $10 \nmid b$. Vì sao điều này không mâu thuẫn với @thm:euclid-lemma?
4. Cho $p$ là số nguyên tố. Hãy chứng minh rằng nếu $p \mid a^2$ thì $p \mid a$.
:::
