---
title: Định lý Abel
source: content/N1-calculus/15-power-series/06-ps-abel.md
source_hash: "b46c2930"
translator: agent
reviewed_by: ""
---

Chuỗi $L(x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots$ của @eq:ps-log-series có bán kính hội tụ 1, và tại $x = 1$ nó là chuỗi điều hòa đan dấu $1 - \frac12 + \frac13 - \cdots$, hội tụ theo @thm:alternating-series-test. Bên trong $(-1, 1)$, tổng là $\ln(1 + x)$ (Chương 16), dần tới $\ln 2$ khi $x \to 1$. Tổng tại $x = 1$ có bằng $\ln 2$ không? @thm:ps-uniform không trả lời được, nhưng định lý Abel thì trả lời được: nếu chuỗi hội tụ tại một đầu mút thì tổng của nó tại đó là giới hạn từ bên trong.

::: theorem thm:abel (Định lý Abel)
Cho $\sum_{n=0}^\infty c_n$ hội tụ với tổng $s$. Khi đó $\sum c_n x^n$ hội tụ với $|x| < 1$, và tổng $f$ của nó thỏa mãn
$$ \lim_{x \to 1^-} f(x) = s . $$
:::

::: proof
Chuỗi hội tụ tại $x = 1$, nên nó hội tụ tuyệt đối với $|x| < 1$ theo @lem:ps-domination. Đặt $s_n = c_0 + \dots + c_n$ và $s_{-1} = 0$, để $c_n = s_n - s_{n-1}$ với $n \ge 0$.

Trước hết ta lấy tổng từng phần. Với $|x| < 1$ và $N \ge 1$,
$$ \sum_{n=0}^N c_n x^n = \sum_{n=0}^N s_n x^n - x \sum_{n=0}^{N-1} s_n x^n = (1 - x) \sum_{n=0}^{N-1} s_n x^n + s_N x^N . $$
Dãy $(s_n)$ hội tụ, nên nó bị chặn, $|s_n| \le B$. Vậy $\sum s_n x^n$ hội tụ tuyệt đối theo so sánh với $\sum B |x|^n$, và $s_N x^N \to 0$. Cho $N \to \infty$:
$$ f(x) = (1 - x) \sum_{n=0}^\infty s_n x^n . $$
Vì $(1 - x) \sum_{n=0}^\infty x^n = 1$, ta có thể viết $s = (1 - x) \sum s x^n$ và trừ đi:
$$ f(x) - s = (1 - x) \sum_{n=0}^\infty (s_n - s) x^n . $$ {#eq:ps-abel-identity}
Cho $\varepsilon > 0$. Chọn $N$ sao cho $|s_n - s| < \varepsilon/2$ với $n > N$, và đặt $C = \sum_{n=0}^N |s_n - s|$. Với $0 < x < 1$, tách chuỗi tại $N$:
$$ |f(x) - s| \le (1 - x) C + (1 - x) \sum_{n > N} \frac{\varepsilon}{2} x^n \le (1 - x) C + \frac{\varepsilon}{2} , $$
vì $(1 - x) \sum_{n > N} x^n \le (1 - x) \sum_{n \ge 0} x^n = 1$. Đặt $\delta = \varepsilon/(2C + 1)$. Với $1 - \delta < x < 1$ ta có $(1 - x) C < \varepsilon/2$, nên $|f(x) - s| < \varepsilon$. Đây là giới hạn một phía của @def:one-sided-limit.
:::

::: lean thm:abel
:::

Thay $x$ bằng $x/R$ hoặc $-x/R$, định lý đúng tại cả hai đầu mút với mọi bán kính $R$: tổng liên tục trên khoảng hội tụ, kể cả các đầu mút.

::: example ex:ps-log2-leibniz (Hai tổng cổ điển)
1. Chuỗi $L(1) = \sum (-1)^{n+1}/n$ hội tụ. Theo @thm:abel và tính liên tục của $\ln$ (Chương 16),
$$ 1 - \frac12 + \frac13 - \frac14 + \cdots = \lim_{x \to 1^-} \ln(1 + x) = \ln 2 . $$
2. Chuỗi $A(1) = \sum (-1)^n/(2n + 1)$ của @eq:ps-arctan-series hội tụ theo @thm:alternating-series-test. Theo @thm:abel và $\arctan 1 = \pi/4$ (Chương 16),
$$ 1 - \frac13 + \frac15 - \frac17 + \cdots = \frac{\pi}{4} . $$
:::

::: example ex:ps-abel-converse (Mệnh đề đảo sai)
Chuỗi $\sum (-1)^n x^n$ có tổng $1/(1 + x) \to \frac12$ khi $x \to 1^-$. Tại $x = 1$ nó là $1 - 1 + 1 - \cdots$, phân kỳ. @fig:ps-abel so sánh trường hợp này với trường hợp hội tụ.
:::

::: figure fig:ps-abel {fig=n1-abel-limit width=1}
Hai tổng khi $x \to 1^-$. (a) $L(x) = \ln(1 + x)$ dần tới $\ln 2$, và các tổng riêng $s_1, \dots, s_8$ của $1 - \frac12 + \frac13 - \cdots$, ở bên phải $x = 1$, dồn về cùng giá trị đó. (b) $1/(1 + x)$ dần tới $\frac12$, nhưng các tổng riêng của $1 - 1 + 1 - \cdots$ nhảy qua lại giữa 1 và 0 và không có giới hạn.
:::

Năm 1897, Alfred Tauber chứng minh rằng mệnh đề đảo đúng nếu $n c_n \to 0$ [@tauber1897], xem @exr:ps-tauber.

### Các chuỗi hội tụ nhanh cho $\pi$

Chuỗi của @ex:ps-log2-leibniz cho $\pi/4$ hội tụ chậm: để có sáu chữ số đúng cần khoảng nửa triệu số hạng. Với $x$ nhỏ, các số hạng của $A(x)$ giảm theo thừa số $x^2$, như @fig:ps-arctan cho thấy. Vì vậy ta viết $\pi/4$ qua các giá trị của $A$ tại các điểm nhỏ, bằng công thức Machin, được chứng minh trong Chương 16:
$$ \frac{\pi}{4} = 4 \arctan \frac15 - \arctan \frac{1}{239} . $$ {#eq:ps-machin}

::: figure fig:ps-arctan {fig=n1-arctan-series width=1}
Các tổng riêng bậc 1, 3, 9 và 21 của $x - x^3/3 + x^5/5 - \cdots$, và tổng $A(x) = \arctan x$. Tại $x = \frac15$, nhìn bằng mắt thì tất cả đều trùng với $A$. Tại $x = 1$ chúng tiến chậm tới $\pi/4$, và với $|x| > 1$ chúng lệch ra xa hàm số.
:::

Với $\arctan(1/m) = \sum_{k \ge 0} (-1)^k / \bigl((2k + 1) m^{2k+1}\bigr)$, mỗi số hạng với $m = 5$ nhỏ hơn số hạng trước khoảng $25$ lần, và với $m = 239$ thì khoảng $57000$ lần. Máy tính làm việc với số nguyên: nó nhân mọi thứ với $S = 10^{n + g}$, trong đó $n$ là số chữ số cần tìm và $g$ là số chữ số bảo vệ. Nó làm tròn xuống mỗi số hạng.

::: algorithm alg:machin (Các chữ số của $\pi$ bằng công thức Machin)
1. cho số chữ số $n$, đặt $g = 10$ và $S = 10^{n + g}$
2. với $m = 5$ và với $m = 239$
3. | đặt $t = \lfloor S/m \rfloor$, $a_m = 0$ và $k = 0$
4. | trong khi $t > 0$
5. | | cộng $(-1)^k \lfloor t/(2k + 1) \rfloor$ vào $a_m$
6. | | đặt $t = \lfloor t/m^2 \rfloor$ và $k = k + 1$
7. | đặt $K_m = k$
8. đặt $P = 16 a_5 - 4 a_{239}$ và $E = 16(K_5 + 1) + 4(K_{239} + 1)$
9. nếu $\lfloor (P - E)/10^g \rfloor = \lfloor (P + E)/10^g \rfloor$ thì trả về số nguyên này; nếu không thì chạy lại với $g$ lớn hơn
:::

::: lean alg:machin
:::

::: proposition prop:ps-machin-correct (Các chữ số là đúng)
Nếu @alg:machin trả về một số nguyên $D$ thì $D = \lfloor 10^n \pi \rfloor$, nên $D$ là chữ số 3 theo sau là $n$ chữ số thập phân đầu tiên của $\pi$.
:::

::: proof
Với các số nguyên $u \ge 0$ và $b, c \ge 1$, ta có $\lfloor \lfloor u/b \rfloor / c \rfloor = \lfloor u/(bc) \rfloor$. Vậy trong vòng lặp $t = \lfloor S/m^{2k+1} \rfloor$, và số được cộng ở bước 5 là $\lfloor S/((2k + 1) m^{2k+1}) \rfloor$, tức là số hạng chính xác $S/((2k + 1) m^{2k+1})$ của $S \arctan(1/m)$ được làm tròn xuống, với sai số trong $[0, 1)$. Vòng lặp dừng khi $t = 0$, tức là khi $S/m^{2k+1} < 1$ với $k = K_m$. Các số hạng của chuỗi đan dấu và giảm, nên theo @eq:ser-alternating-bound, phần đuôi kể từ số hạng $K_m$ nhỏ hơn chính số hạng $K_m$, mà số hạng này nhỏ hơn 1. Gộp lại, $|a_m - S \arctan(1/m)| < K_m + 1$. Theo @eq:ps-machin, $S\pi = 16 S \arctan \frac15 - 4 S \arctan \frac{1}{239}$, nên $|P - S\pi| < E$. Chia cho $10^g$: số $10^n \pi$ nằm thực sự giữa $(P - E)/10^g$ và $(P + E)/10^g$. Vậy $\lfloor 10^n \pi \rfloor$ nằm giữa hai phần nguyên bằng nhau của bước 9.
:::

::: lean prop:ps-machin-correct
:::

Hàm Go `ArctanInv` là vòng lặp của các bước 3 đến 6 với các số nguyên của `math/big`.

```go file=examples/N1/machin/machin.go region=arctan
m2 := big.NewInt(m * m)
t := new(big.Int).Quo(scale, big.NewInt(m)) // t = floor(S/m)
a = new(big.Int)
term := new(big.Int)
for k = 0; t.Sign() > 0; k++ {
    term.Quo(t, big.NewInt(2*k+1)) // floor(S/((2k+1) m^(2k+1)))
    if k%2 == 0 {
        a.Add(a, term)
    } else {
        a.Sub(a, term)
    }
    t.Quo(t, m2) // t = floor(S/m^(2k+3))
}
```

Với $n = 1000$, chương trình dùng $K_5 = 722$ và $K_{239} = 212$ số hạng, nên $E = 12420$, và $|P/S - \pi| < 1.25 \times 10^{-1006}$. Bước 9 thành công với $g = 10$. Ví dụ `ExamplePi` in ra số số hạng, cận, cùng 50 chữ số đầu và 50 chữ số cuối:

```text
terms: 722 212 bound: 12420
first: 3.14159265358979323846264338327950288419716939937510
last:  18577805321712268066130019278766111959092164201989
```

Phép kiểm thử kiểm tra 50 chữ số đầu, sáu chữ số 9 bắt đầu từ chữ số thập phân thứ 762, và việc 1100 chữ số kéo dài đúng 1000 chữ số.

::: pitfall pit:ps-abel-converse
Định lý Abel cần giả thiết $\sum c_n$ hội tụ. Một giới hạn của $f(x)$ khi $x \to 1^-$ không chứng minh được điều đó, như @ex:ps-abel-converse cho thấy.
:::

::: check chk:ps-abel
1. Với $\sum_{n=0}^\infty x^n$, giả thiết nào của @thm:abel không thỏa mãn tại $x = 1$? Tổng làm gì khi $x \to 1^-$?
2. Tìm $\lim_{x \to 1^-} \sum_{n=0}^\infty (-1)^n x^{2n}$. Chuỗi $\sum (-1)^n$ có hội tụ không?
3. @alg:machin dùng bao nhiêu số hạng của chuỗi cho $\arctan \frac15$ khi $n = 100$ chữ số? Dùng $S/5^{2k+1} < 1$ với $S = 10^{110}$.
:::
