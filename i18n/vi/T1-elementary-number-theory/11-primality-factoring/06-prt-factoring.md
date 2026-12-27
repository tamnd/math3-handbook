---
title: Phân tích thừa số
source: content/T1-elementary-number-theory/11-primality-factoring/06-prt-factoring.md
source_hash: "a7ecbf10"
translator: agent
reviewed_by: ""
---

Một phép thử Miller-Rabin trượt chứng minh $n$ là hợp số nhưng hiếm khi cho một ước. Tìm các ước là một bài toán khác và khó hơn nhiều. Phép chia thử tìm một ước nguyên tố $p$ sau khoảng $p$ phép chia, nên nó là bước đầu tiên đúng đắn cho các ước nhỏ. Mục này đưa ra ba phương pháp làm tốt hơn với các ước đặc biệt hoặc cỡ trung bình, và ý tưởng đằng sau các phương pháp đang giữ kỷ lục.

## Phương pháp Fermat

::: proposition prop:prt-fermat-factor (Các ước và hiệu hai bình phương)
Cho $n$ lẻ.

1. Các phân tích $n = ab$ với $a \geq b \geq 1$ tương ứng một đối một với các cách viết $n = x^2 - y^2$ với $x > y \geq 0$, qua $x = (a + b)/2$ và $y = (a - b)/2$.
2. Cho $b$ là ước lớn nhất của $n$ với $b \leq \sqrt n$, và $a = n/b$. Số $x \geq \sqrt n$ nhỏ nhất để $x^2 - n$ là số chính phương là $x = (a + b)/2$, và $x - \sqrt n = (\sqrt a - \sqrt b)^2/2$.
:::

::: proof
1. Vì $a$ và $b$ lẻ, $x$ và $y$ là các số nguyên, và $x^2 - y^2 = ab$. Ngược lại, $n = x^2 - y^2 = (x + y)(x - y)$ cho $a = x + y$ và $b = x - y$.
2. Theo phần 1, các $x$ đang xét là các $(b' + n/b')/2$ với các ước $b' \leq \sqrt n$, và $b' + n/b'$ giảm khi $b'$ tăng đến $\sqrt n$. Số nhỏ nhất là $(a + b)/2$, và $(a + b)/2 - \sqrt n = (a + b)/2 - \sqrt{ab} = (\sqrt a - \sqrt b)^2/2$.
:::

::: algorithm alg:prt-fermat-factor (Phương pháp Fermat)
1. cho một số lẻ $n \geq 3$, đặt $x = \lceil \sqrt n \rceil$
2. khi $x^2 - n$ chưa là số chính phương, thay $x$ bằng $x + 1$
3. đặt $y = \sqrt{x^2 - n}$, và trả về $x - y$ và $x + y$
:::

Với $n = 8051$, $\lceil \sqrt n \rceil = 90$ và $90^2 - 8051 = 49 = 7^2$, nên $8051 = 83 \cdot 97$ ngay ở bước đầu. Đây là **phương pháp Fermat**. Vì $(\sqrt a - \sqrt b)^2 = (a - b)^2/(\sqrt a + \sqrt b)^2 \leq (a - b)^2/(4\sqrt n)$, nó thành công ngay khi $a - b < 2 n^{1/4}$. Vậy hai số nguyên tố của một khóa RSA không được gần nhau.

## Phương pháp p - 1 của Pollard

Một số là **trơn**, hay $B$-trơn, nếu mọi ước nguyên tố của nó đều không vượt quá $B$. Nhiều số là trơn với một $B$ vừa phải, và **phương pháp p - 1 của Pollard** năm 1974 khai thác một ước nguyên tố $p$ của $n$ mà $p - 1$ trơn [@pollard1974].

::: proposition prop:prt-pollard-p-1 (Phương pháp p - 1 của Pollard)
Cho $B \geq 2$ và $L = \operatorname{lcm}(1, 2, \dots, B)$. Cho $p$ là một ước nguyên tố của $n$ sao cho mọi lũy thừa nguyên tố chia hết $p - 1$ đều không vượt quá $B$, và cho $p \nmid a$. Khi đó $p \mid \gcd(a^L - 1, n)$.
:::

::: proof
Mỗi lũy thừa nguyên tố $q^e$ chia hết đúng $p - 1$ đều không vượt quá $B$, nên nó chia hết $L$. Do đó $p - 1 \mid L$, và $a^L \equiv 1 \pmod p$ theo @thm:fermat-little.
:::

::: lean prop:prt-pollard-p-1
:::

::: algorithm alg:prt-pollard-p-1 (Phương pháp p - 1 của Pollard)
1. cho $n$ và một cận $B$, đặt $x = 3$
2. với mỗi số nguyên tố $q \leq B$: cho $q^e$ là lũy thừa lớn nhất của $q$ với $q^e \leq B$, và thay $x$ bằng $x^{q^e} \bmod n$
3. đặt $g = \gcd(x - 1, n)$; trả về $g$ nếu $1 < g < n$, nếu không thì trả về “thất bại”
:::

Vòng lặp tính $x = 3^L \bmod n$. Với $F_5 = 4294967297 = 641 \cdot 6700417$, số nguyên tố $641$ có $640 = 2^7 \cdot 5$, còn $6700416 = 2^7 \cdot 3 \cdot 17449$. Với $B = 128$, phương pháp trả về 641, và với $B = 100$ nó thất bại, vì $2^7 > 100$. Phương pháp thất bại khi mọi $p - 1$ có một ước nguyên tố lớn, như với các số nguyên tố an toàn $p = 2q + 1$ với $q$ nguyên tố.

## Phương pháp rho của Pollard

**Phương pháp rho của Pollard** năm 1975 lặp $x \mapsto x^2 + c$ modulo $n$, từ $x_0 = 2$ [@pollard1975]. Modulo một ước nguyên tố chưa biết $p$ của $n$, dãy nhận nhiều nhất $p$ giá trị, nên nó phải lặp lại, và từ đó trở đi nó tuần hoàn. Hình của nó là chữ cái Hy Lạp rho, gồm một đuôi và một chu trình. Nếu $x_i \equiv x_j \pmod p$ nhưng $x_i \neq x_j$, thì $\gcd(x_i - x_j, n)$ là một ước thực sự của $n$.

::: proposition prop:prt-rho-birthday (Cận ngày sinh và chu trình Floyd)
1. Chọn $k$ giá trị độc lập và đều từ một tập có $p$ phần tử. Xác suất để chúng đôi một khác nhau nhiều nhất là $e^{-k(k-1)/(2p)}$.
2. Cho $x_{i+1} = f(x_i)$ trong một tập hữu hạn, và cho $x_t$ là số hạng đầu tiên lặp lại, với $x_{t+c} = x_t$ cho $c \geq 1$ nhỏ nhất. Khi đó $x_i = x_{2i}$ với một $i$ nào đó thỏa $1 \leq i \leq t + c$.
:::

::: proof
1. Giá trị thứ $j$ tránh được $j - 1$ giá trị trước nó với xác suất $1 - (j - 1)/p \leq e^{-(j-1)/p}$. Nhân lại trên $j = 2, \dots, k$, và cộng $1 + 2 + \dots + (k - 1) = k(k - 1)/2$.
2. Từ $x_t$ trở đi, dãy có chu kỳ $c$, nên $x_i = x_{2i}$ khi $i \geq t$ và $c \mid i$. Bội nhỏ nhất $i$ của $c$ với $i \geq \max(t, 1)$ có $i \leq t + c$.
:::

Vậy nếu ánh xạ hành xử như một ánh xạ ngẫu nhiên, một sự lặp lại modulo $p$ xuất hiện sau khoảng $\sqrt{2p}$ bước, với xác suất $1 - e^{-1}$. Với ước nguyên tố nhỏ nhất $p \leq \sqrt n$, phương pháp cần khoảng $n^{1/4}$ bước, so với $\sqrt n$ của phép chia thử. Ý tưởng của Floyd trong phần 2 so sánh $x_i$ với $x_{2i}$, và chỉ lưu hai số.

::: algorithm alg:prt-pollard-rho (Phương pháp rho của Pollard)
1. cho một hợp số $n$ và $c$, đặt $x = y = 2$ và $g = 1$
2. khi $g = 1$: thay $x$ bằng $f(x)$ và $y$ bằng $f(f(y))$, trong đó $f(z) = (z^2 + c) \bmod n$, và đặt $g = \gcd(|x - y|, n)$
3. trả về $g$ nếu $g < n$, nếu không thì trả về “thất bại”, rồi thử một $c$ khác
:::

```go file=examples/T1/factor/factor.go region=pollard-rho
// Rho runs Pollard's rho method on a composite n with 4 <= n < 2^63, with
// the map x -> x^2 + c (mod n). Floyd's method moves x one step and y two
// steps at a time, until gcd(x - y, n) > 1. It returns that gcd and whether
// it is a proper factor; if not, try another c.
func Rho(n, c uint64) (uint64, bool) {
    f := func(x uint64) uint64 { return (modarith.MulMod(x, x, n) + c) % n }
    x, y, d := uint64(2), uint64(2), uint64(1)
    for d == 1 {
        x = f(x)
        y = f(f(y))
        d = gcd(max(x, y)-min(x, y), n)
    }
    return d, d != n
}
```

Với $n = 8051$ và $c = 1$, các cặp $(x_i, x_{2i})$ là $(5, 26)$, $(26, 7474)$ và $(677, 871)$. Hai ước chung lớn nhất đầu tiên bằng 1, và $\gcd(677 - 871, 8051) = \gcd(194, 8051) = 97$. @fig:prt-rho vẽ dãy modulo hai ước nguyên tố.

::: figure fig:prt-rho {fig=t1-prt-rho width=0.9}
Dãy $x_{i+1} = x_i^2 + 1$ từ $x_0 = 2$, modulo hai ước nguyên tố của $8051 = 83 \cdot 97$. Modulo 83, nó có đuôi $2, 5, 26, 13$ và chu trình $4, 17, 41, 22, 70$. Modulo 97, nó có đuôi $2$ và chu trình $5, 26, 95$, nên $x_3 \equiv x_6 \pmod{97}$, và phương pháp Floyd tìm ra 97 tại $i = 3$.
:::

## Các phương pháp sàng

Các phương pháp nhanh nhất tìm $x^2 \equiv y^2 \pmod n$ với $x \not\equiv \pm y$. Khi đó $n$ chia hết $(x - y)(x + y)$ nhưng không chia hết thừa số nào, và $\gcd(x - y, n)$ là một ước thực sự. Với $n = 1649$, $41^2 \equiv 32$ và $43^2 \equiv 200$, và không số nào là số chính phương, nhưng $32 \cdot 200 = 80^2$. Vậy $(41 \cdot 43)^2 \equiv 80^2$, và $41 \cdot 43 \equiv 114$ cho $\gcd(114 - 80, 1649) = 17$ [@pomerance1996]. Sàng bậc hai thu thập nhiều $x$ gần $\sqrt{kn}$ mà $x^2 \bmod n$ trơn, và tìm một tích của chúng là số chính phương bằng đại số tuyến tính modulo 2 trên các số mũ. Sàng trường số làm tương tự trong một vành các số nguyên đại số.

@fig:prt-factoring-records cho thấy các số thử thách của RSA Laboratories lần lượt bị phân tích. RSA-250, có 250 chữ số, được phân tích bằng sàng trường số vào tháng 2 năm 2020 bởi Boudot, Gaudry, Guillevic, Heninger, Thomé và Zimmermann [@boudot2020].

::: figure fig:prt-factoring-records {fig=t1-prt-factoring-records width=0.85}
Các số thử thách RSA theo năm chúng được phân tích, từ RSA-100 năm 1991 đến RSA-250 năm 2020. Mỗi kỷ lục về số chữ số được nối với kỷ lục tiếp theo bằng một bậc thang. Các số còn lại được vẽ nhạt hơn.
:::

::: check chk:prt-factoring
1. Phân tích 5959 bằng phương pháp Fermat. Nó thử bao nhiêu giá trị của $x$?
2. Giải thích vì sao @alg:prt-pollard-p-1 với $B = 10$ trả về 61 cho $n = 4087 = 61 \cdot 67$.
3. Tiếp tục dãy của @fig:prt-rho modulo 83, và tìm $i \geq 1$ nhỏ nhất với $x_i \equiv x_{2i} \pmod{83}$.
:::
