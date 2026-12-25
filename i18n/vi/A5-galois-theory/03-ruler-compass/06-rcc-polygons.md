---
title: Đa giác đều
source: content/A5-galois-theory/03-ruler-compass/06-rcc-polygons.md
source_hash: "1605df0b"
translator: agent
reviewed_by: ""
---

$n$-giác đều nội tiếp đường tròn đơn vị có một đỉnh tại 1 có các đỉnh $1, \zeta, \zeta^2, \dots, \zeta^{n-1}$, trong đó $\zeta = \zeta_n = e^{2\pi i/n}$. Khi đã dựng được $\zeta$, các lũy thừa của nó dựng được theo @prop:rcc-field, và mọi đỉnh cũng vậy. Vậy $n$-giác đều dựng được đúng khi $\zeta_n$ là một số dựng được, hay khi $\cos(2\pi/n)$ dựng được (@sec:rcc-trisect). Người Hy Lạp đã dựng các $n$-giác với $n = 3, 4, 5, 6, 8, 10, 15$ và mọi phép nhân đôi số cạnh của chúng. Mục này chỉ ra vì sao thất giác vắng mặt trong danh sách.

## Ngũ giác

::: proposition prop:rcc-pentagon (Côsin của 72 độ)
$$ \cos 72^\circ = \frac{\sqrt 5 - 1}{4} . $$
Vậy ngũ giác đều là dựng được.
:::

::: proof
Cho $\zeta = e^{2\pi i/5}$. Vì $\zeta^5 = 1$ và $\zeta \neq 1$, chia $\zeta^5 - 1$ cho $\zeta - 1$ ta được $1 + \zeta + \zeta^2 + \zeta^3 + \zeta^4 = 0$. Đặt $\eta = \zeta + \zeta^4 = 2\cos 72^\circ$ và $\eta' = \zeta^2 + \zeta^3 = 2\cos 144^\circ$. Khi đó $\eta + \eta' = -1$, và
$$ \eta\eta' = \zeta^3 + \zeta^4 + \zeta^6 + \zeta^7 = \zeta^3 + \zeta^4 + \zeta + \zeta^2 = -1 . $$
Vậy $\eta$ và $\eta'$ là các nghiệm của $x^2 + x - 1$, tức là $\frac{-1 \pm \sqrt 5}{2}$. Vì $\cos 72^\circ > 0$, $\eta = \frac{\sqrt 5 - 1}{2}$, và $\cos 72^\circ = \eta/2$.
:::

::: lean prop:rcc-pentagon
:::

Chứng minh đã ghép các nghiệm $\zeta^k$ thành từng cặp và tìm một phương trình bậc hai cho các tổng. Gauss biến cách ghép này thành một phương pháp, và Chương 7 dùng nó cho đa giác đều 17 cạnh. @fig:rcc-pentagon biến công thức thành một phép dựng.

::: figure fig:rcc-pentagon {fig=a5-rcc-pentagon width=0.75}
Ngũ giác từ công thức. (1) Trung điểm $M = -\frac12$ của 0 và $-1$. (2) Đường tròn tâm $M$ đi qua $i$ có bán kính $\frac{\sqrt 5}{2}$, và nó cắt nửa dương của trục thực tại $\eta = \frac{\sqrt 5 - 1}{2}$. (3) Đường vuông góc với trục thực tại $\eta/2 = \cos 72^\circ$ cắt đường tròn đơn vị tại $\zeta$ và $\zeta^4$. (4) Các cung có độ dài $\lvert\zeta - 1\rvert$ cho các đỉnh còn lại.
:::

## Thất giác

::: proposition prop:rcc-heptagon (Thất giác đều không dựng được)
Số $2\cos(2\pi/7)$ là một nghiệm của $x^3 + x^2 - 2x - 1$, đa thức bất khả quy trên $\mathbb{Q}$. Vậy $\cos(2\pi/7)$ có bậc 3, và thất giác đều không dựng được.
:::

::: proof
Cho $\zeta = e^{2\pi i/7}$, nên $1 + \zeta + \dots + \zeta^6 = 0$. Đặt $\eta_1 = \zeta + \zeta^6$, $\eta_2 = \zeta^2 + \zeta^5$ và $\eta_3 = \zeta^3 + \zeta^4$. Khi đó $\eta_k = 2\cos(2\pi k/7)$ và $\eta_1 + \eta_2 + \eta_3 = -1$. Nhân ra và rút gọn các số mũ theo mod 7,
$$ \eta_1\eta_2 = \eta_1 + \eta_3, \qquad \eta_2\eta_3 = \eta_1 + \eta_2, \qquad \eta_1\eta_3 = \eta_2 + \eta_3 . $$
Chẳng hạn $\eta_1\eta_2 = \zeta^3 + \zeta^6 + \zeta^8 + \zeta^{11} = \zeta^3 + \zeta^6 + \zeta + \zeta^4$. Tổng của ba tích là $2(\eta_1 + \eta_2 + \eta_3) = -2$. Cuối cùng $\eta_1\eta_2\eta_3 = (\eta_1 + \eta_3)\eta_3 = \eta_2 + \eta_3 + \eta_3^2$, và $\eta_3^2 = \zeta^6 + 2 + \zeta^8 = \eta_1 + 2$. Vậy tích bằng $\eta_1 + \eta_2 + \eta_3 + 2 = 1$. Theo hệ thức Vi-ét (@eq:splf-vieta), các $\eta_k$ là các nghiệm của
$$ x^3 + x^2 - 2x - 1 . $$
Một nghiệm hữu tỉ phải là $\pm 1$, và chúng cho $-1$ và $1$. Vậy đa thức bậc ba này bất khả quy theo @thm:irrt-degree-three, và $\eta_1$ có bậc 3. Theo @thm:rcc-wantzel, $\cos(2\pi/7) = \eta_1/2$ không dựng được.
:::

::: lean prop:rcc-heptagon
:::

@fig:rcc-heptagon cho thấy ba số $\eta_k/2$ là chân của các dây cung thẳng đứng.

::: figure fig:rcc-heptagon {fig=a5-rcc-heptagon width=0.6}
Bảy đỉnh $\zeta^k$ của thất giác đều trên đường tròn đơn vị. Dây cung từ $\zeta^k$ tới $\zeta^{7-k}$ thẳng đứng và cắt trục thực tại $\cos(2\pi k/7) = \eta_k/2$. Ba số $\eta_1, \eta_2, \eta_3$ là các nghiệm của đa thức bậc ba bất khả quy $x^3 + x^2 - 2x - 1$.
:::

## Số nguyên tố Fermat và định lý Gauss

Với những $n$ nào thì $n$-giác đều dựng được? Bậc của $\zeta_n$ quyết định điều đó, và với một lũy thừa của số nguyên tố thì bậc này đã biết.

::: lemma lem:rcc-prime-power (Bậc của một căn của đơn vị có cấp là lũy thừa của số nguyên tố)
Cho $p$ là một số nguyên tố, $a \geq 1$, và $\zeta = e^{2\pi i/p^a}$. Khi đó $\zeta$ có bậc $p^{a-1}(p - 1)$ trên $\mathbb{Q}$.
:::

::: proof
Cho $y = x^{p^{a-1}}$ và
$$ \Phi(x) = \frac{x^{p^a} - 1}{x^{p^{a-1}} - 1} = 1 + y + y^2 + \dots + y^{p-1} , $$
một đa thức monic trong $\mathbb{Z}[x]$ có bậc $p^{a-1}(p - 1)$. Vì $\zeta^{p^a} = 1$ và $\zeta^{p^{a-1}} \neq 1$, $\zeta$ là một nghiệm của $\Phi$. Ta chứng minh $\Phi$ bất khả quy bằng tiêu chuẩn Eisenstein áp dụng cho $\Phi(x + 1)$, điều này là đủ theo @prop:irrt-shift. Modulo $p$, $(x - 1)^{p^b} \equiv x^{p^b} - 1$ với mọi $b$, vì các hệ số nhị thức ở giữa của một lũy thừa bậc $p$ chia hết cho $p$. Vậy modulo $p$,
$$ \Phi(x) \equiv \frac{(x - 1)^{p^a}}{(x - 1)^{p^{a-1}}} = (x - 1)^{p^{a-1}(p-1)}, \qquad \Phi(x + 1) \equiv x^{p^{a-1}(p-1)} . $$
Vậy mọi hệ số của $\Phi(x + 1)$ trừ hệ số đầu đều chia hết cho $p$. Hệ số tự do là $\Phi(1) = p$, vì $y = 1$ tại $x = 1$, và $p^2$ không chia hết nó. Theo @thm:irrt-eisenstein, $\Phi(x + 1)$ bất khả quy, và $\Phi$ cũng vậy. Vậy $\Phi$ là đa thức tối tiểu của $\zeta$.
:::

::: lean lem:rcc-prime-power
:::

Với $a = 1$, đây là tính bất khả quy của $1 + x + \dots + x^{p-1}$ từ A4 (@prop:irrt-cyclotomic-prime). Các số nguyên tố mà đa giác đều cho phép có một dạng đặc biệt.

::: definition def:rcc-fermat-prime (Số nguyên tố Fermat)
Một **số nguyên tố Fermat** là một số nguyên tố có dạng $2^{2^k} + 1$ với $k \geq 0$.
:::

::: lean def:rcc-fermat-prime
:::

Với $k = 0, 1, 2, 3, 4$, các số $2^{2^k} + 1$ là 3, 5, 17, 257 và 65537, tất cả đều nguyên tố. Fermat đoán rằng mọi số như vậy đều nguyên tố. Euler tìm ra rằng $2^{32} + 1 = 641 \cdot 6700417$. Không có số nguyên tố Fermat nào khác được biết.

::: theorem thm:rcc-polygon-necessary (Những đa giác đều nào dựng được: điều kiện cần) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
Nếu $n$-giác đều là dựng được, thì
$$ n = 2^k p_1 p_2 \cdots p_r $$
với $k \geq 0$ và $p_1, \dots, p_r$ là các số nguyên tố Fermat phân biệt.
:::

::: proof
Cho $\zeta_n$ là dựng được, và cho $p^a$ là một lũy thừa của số nguyên tố chia hết $n$. Khi đó $\zeta_n^{n/p^a} = e^{2\pi i/p^a}$ là dựng được, nên theo @lem:rcc-prime-power và @thm:rcc-wantzel, $p^{a-1}(p - 1)$ là một lũy thừa của 2. Với một số nguyên tố lẻ $p$, điều này buộc $a = 1$ và $p - 1 = 2^m$. Vậy mỗi số nguyên tố lẻ chia hết $n$ nhiều nhất một lần, và có dạng $2^m + 1$.

Còn phải chỉ ra rằng $m$ là một lũy thừa của 2. Giả sử $m = st$ với $t > 1$ lẻ. Vì $u + 1$ chia hết $u^t + 1$ với $t$ lẻ, số $2^s + 1$ chia hết $2^{st} + 1$, và $1 < 2^s + 1 < 2^m + 1$. Khi đó $2^m + 1$ không nguyên tố. Vậy $m$ không có ước lẻ $t > 1$ nào, và $m$ là một lũy thừa của 2.
:::

Gauss chứng minh chiều ngược lại trong cuốn Disquisitiones năm 1801 [@gauss1801]: $n$-giác đều dựng được với mọi $n$ như vậy. Ngũ giác là trường hợp $p = 5$, và @ex:rcc-gauss-17 là trường hợp $p = 17$. Chương 7 chứng minh chiều ngược lại bằng nhóm Galois của $\mathbb{Q}(\zeta_n)$. @exr:rcc-phi-power-two chỉ ra rằng điều kiện trên $n$ nói rằng $\varphi(n)$ là một lũy thừa của 2, trong đó $\varphi$ là hàm phi Euler. @fig:rcc-polygons đánh dấu các $n \leq 100$ thỏa điều kiện.

::: figure fig:rcc-polygons {fig=a5-rcc-polygons width=0.95}
Các $n$ từ 3 tới 100 sao cho $n$-giác đều dựng được, là các ô tô đậm trong một lưới mười hàng mười cột. Có 24 số như vậy: 3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 20, 24, 30, 32, 34, 40, 48, 51, 60, 64, 68, 80, 85 và 96.
:::

Phép kiểm tra chạy nhanh trên máy tính.

::: algorithm alg:rcc-polygon-test (Phép kiểm tra của Gauss cho n-giác đều)
1. chia $n$ cho 2 trong khi nó còn chẵn
2. với mỗi số nguyên tố lẻ $p$ chia hết phần còn lại
3. | thất bại nếu $p^2$ chia hết nó hoặc $p - 1$ không phải là một lũy thừa của 2
4. đạt
:::

```go file=examples/A5/construct/construct.go region=polygon
// Constructible reports whether the regular n-gon passes the test of
// Gauss: n is a power of 2 times a product of distinct Fermat primes.
func Constructible(n int) bool {
    if n < 3 {
        return false
    }
    for n%2 == 0 {
        n /= 2
    }
    for p := 3; n > 1; p += 2 {
        if n%p != 0 {
            continue
        }
        n /= p
        if n%p == 0 || !FermatPrime(p) {
            return false
        }
    }
    return true
}

```

Phép thử `TestPhiAgrees` kiểm tra rằng nó khớp với “$\varphi(n)$ là một lũy thừa của 2” với mọi $n \leq 300$; 37 trong số các $n$ này đạt.

::: check chk:rcc-polygons
1. Trong các đa giác đều 12 cạnh, 14 cạnh, 20 cạnh và 51 cạnh, những đa giác nào dựng được?
2. Dùng @lem:rcc-prime-power để tìm bậc của $e^{2\pi i/9}$ và của $e^{2\pi i/25}$.
3. Chứng minh rằng $2^2 + 1$ chia hết $2^6 + 1$ và $2^4 + 1$ chia hết $2^{12} + 1$. Vì sao 65 và 4097 không phải là số nguyên tố Fermat?
:::
