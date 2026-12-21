---
title: "Lời giải"
source: content/F5-computability/12-kolmogorov-complexity/solutions.md
source_hash: "a4c48934"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kolm-descriptions
1. $11$ là $1011$ trong hệ nhị phân, nên $\mathrm{str}(10) = 011$. $\mathrm{num}(110) = 1110_2 - 1 = 13$. Mã là $\hat{s} = 111 \, 0 \, 110$.
2. Trong $0 \, 100 \, 1$, mã $100$ cho $s = 0$ và $\mathrm{num}(s) = 1$, nên $D$ in $1$ một lần. Trong $0 \, 10$, mã báo trước một bit của $s$ nhưng chương trình kết thúc trước, nên $D$ không có đầu ra.
3. Một máy $M$ in ra một xâu cố định $x$ với $C(x) > 0$ trên chương trình rỗng có $C_M(x) = 0 < C(x)$.
:::

::: answer chk:kolm-incompressible
1. Nhiều nhất là $2^{15} - 1 = 32767$, số các mô tả có độ dài nhỏ hơn $15$.
2. Với mỗi $n$, có một xâu có $C(x) \ge n$.
3. Một chương trình $0 \, \hat{s} \, u$ với $k = \mathrm{num}(s)$ bản sao có độ dài $2 + 2 \lfloor \log_2(k + 1) \rfloor + n/k$, bằng $4 + n/2$ khi $k = 2$, ít nhất là $6 + n/k$ khi $k \ge 3$, và ít nhất là $8 + n/k$ khi $k \ge 7$. Với mỗi $n \le 9$ và mỗi ước $k$ của $n$, độ dài này ít nhất là $n$.
:::

::: answer chk:kolm-uncomputable
1. Ở khẳng định rằng $B$ toàn phần: một giá trị $g(x)$ không xác định sẽ làm phép tìm kiếm bị kẹt mãi mãi.
2. Có. Nhiều nhất $31$ xâu có $C(x) < 5$, nên một bảng hữu hạn tính được hàm này. Hàm này bị chặn, nên không có mâu thuẫn.
3. Nó không quyết định được, và cũng không là c.e. Phần bù của nó là c.e. theo @prop:kolm-from-above, nên nếu nó là c.e. thì nó quyết định được (@thm:cenum-complement). Nếu nó quyết định được, nó sẽ là một tập c.e. vô hạn gồm các xâu không nén được, trái với @exr:kolm-immune.
:::

::: answer chk:kolm-chaitin
1. Ở đoạn đầu tiên: $T$ chứng minh được những gì $\mathsf{Q}$ chứng minh được.
2. Có thể. Định lý không nói gì về $L < L_T$.
3. Chứng minh cho thấy $M_T$ chạy mãi mãi trên $\mathrm{str}(L_T)$: không có định lý nào để nó tìm thấy.
:::

::: answer chk:kolm-prefix
1. Có. Tổng là $\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{8} = 1$.
2. Nếu $M_e(p) = p$ với mọi $p$, thì $U$ dừng trên $\hat{e} \, 0$ và trên $\hat{e} \, 00$.
3. Ý 1 cần $r = a < \Omega_M$. Nếu $\Omega_M = a$, các giai đoạn có thể nằm dưới $a$ mãi mãi.
:::

::: answer chk:kolm-uses
1. Khi đó mỗi $n$ có một mô tả khoảng $2k \log_2 \log_2 n$ bit, ngắn hơn nhiều so với $\mathrm{str}(n)$.
2. Khi đó vết cắt rơi vào khối các số $0$, nên từ được dán là $x \, 0^{2n} \, y^R$, từ này không phải là xâu đối xứng khi $y \ne x$.
3. Không. Các chữ số của $\pi$ đánh bại `compress/flate` nhưng có $C$ nhỏ.
:::

## Bài tập

::: solution exr:kolm-zeros
Máy $M(p) = 0^{\mathrm{num}(p)}$ in ra $0^n$ trên $\mathrm{str}(n)$, nên $C_M(0^n) = \lfloor \log_2(n + 1) \rfloor$. Hãy áp dụng @thm:kolm-invariance. `DescribeD` cho $C_D(0^{16}) = 10$, với chương trình $0 \, 1110001 \, 00$: tám bản sao của $00$.
:::

::: solution exr:kolm-count-short
Có $2^k$ xâu độ dài $k$, nên có $1 + 2 + \dots + 2^{n - 1} = 2^n - 1$ xâu có độ dài nhỏ hơn $n$, và $2^{n + 1} - 1$ xâu có độ dài không quá $n$.
:::

::: solution exr:kolm-go-program
```go file=examples/F5/kolm/pattern/main.go region=program
package main

import (
    "fmt"
    "strings"
)

func main() { fmt.Print(strings.Repeat("01", 4096)) }
```

Tệp này có $98$ byte, tức $784$ bit, so với $C_D = 28$ và $8 \cdot 14 = 112$ bit từ `compress/flate`. Bộ công cụ Go, $D$ và bộ giải nén đều là các máy, nên @thm:kolm-invariance biến mỗi độ dài thành một chặn của $C$, với hằng số riêng của nó.
:::

::: solution exr:kolm-reverse
Hãy áp dụng ý 2 của @prop:kolm-upper cho $f(x) = x^R$. Vì $(x^R)^R = x$, cùng chặn đó đúng theo chiều ngược lại.
:::

::: solution exr:kolm-double
Hãy áp dụng ý 2 của @prop:kolm-upper cho $f(x) = xx$.
:::

::: solution exr:kolm-half
Với $n \ge 1$, lấy $c = 1$ trong @thm:kolm-incompressible: ít nhất $2^n - 2^{n - 1} + 1 = 2^{n - 1} + 1$ xâu có $C(x) \ge n - 1$. Với $n = 0$, xâu duy nhất $\varepsilon$ thỏa mãn.
:::

::: solution exr:kolm-not-monotone
Cho $x$ là một xâu không nén được độ dài $m$ và $y = 0^{m + 1}$. Khi đó $C(y) \le \log_2(m + 2) + c$ theo @exr:kolm-zeros, và số này nhỏ hơn $m \le C(x)$ khi $m$ lớn.
:::

::: solution exr:kolm-prefix-code
Một bộ đọc giải mã $\widehat{\ell}$, mã này kết thúc ở một chỗ mà bộ đọc tìm được, rồi đọc $\ell$ bit. Nếu $d(n)$ là tiền tố của $d(n')$ thì hai mã của các độ dài trùng nhau, vì các mã không tiền tố, nên $\ell = \ell'$ và $\mathrm{str}(n) = \mathrm{str}(n')$. Độ dài là $2 \lfloor \log_2(\ell + 1) \rfloor + 1 + \ell$ với $\ell \le \log_2(n + 1)$.
:::

::: solution exr:kolm-pair
Cho $M$ đọc $\widehat{m}$, rồi $m$ bit $p$, và lấy phần còn lại làm $q$. Nó in ra $U(p) \, U(q)$. Với $p$ và $q$ là các mô tả ngắn nhất của $x$ và $y$, chương trình có độ dài $C(x) + C(y) + 2 \lfloor \log_2(C(x) + 1) \rfloor + 1$. Hãy áp dụng @thm:kolm-invariance.
:::

::: solution exr:kolm-k-upper
Cho $M$ đọc $\widehat{\ell}$ rồi $\ell$ bit $u$, in ra $u$, và không có đầu ra trên mọi xâu khác. Theo @exr:kolm-prefix-code, miền xác định của nó không tiền tố, và $K_M(x) = |x| + 2 \lfloor \log_2(|x| + 1) \rfloor + 1$. Hãy áp dụng tính bất biến của $K$ trong @sec:kolm-prefix.
:::

::: solution exr:kolm-immune
Giả sử $A$ là một tập c.e. vô hạn gồm các xâu không nén được. Cho $B$ trên $p$ đặt $L = \mathrm{num}(p)$, liệt kê $A$, và in ra phần tử đầu tiên $x$ với $|x| > L$. Khi đó $B$ toàn phần, và $L < |x| \le C(x) \le \log_2(L + 1) + c_B$, điều này sai khi $L$ lớn. Tập $\{ x : C(x) < |x| \}$ là c.e. theo @prop:kolm-from-above, và phần bù của nó vô hạn theo @thm:kolm-incompressible.
:::

::: solution exr:kolm-partial
Giả sử $g$ không bị chặn trên miền xác định của nó. Cho $B$ trên $p$ đặt $L = \mathrm{num}(p)$, chạy $g$ trên mọi xâu bằng phép đan xen (@alg:halt-dovetail), và in ra $x$ đầu tiên tìm được với $g(x) > L$. Khi đó $B$ toàn phần, và chứng minh của @thm:kolm-uncomputable cho một mâu thuẫn.
:::

::: solution exr:kolm-kraft-converse
Đặt $c_i = \sum_{j < i} 2^{-\ell_j}$ và cho $p_i$ là $\ell_i$ chữ số nhị phân đầu tiên của $c_i$. Như trong @prop:grd-kraft, không $p_i$ nào là tiền tố của một phần tử khác. Các $\ell_i$ không bị chặn, vì tổng hữu hạn. Vậy $M$ trên $p$ tính $p_0, p_1, \dots$ cho tới khi $\ell_i > |p|$, in ra $\mathrm{str}(i)$ nếu $p = p_i$, và chạy mãi mãi trong trường hợp ngược lại.
:::

::: solution exr:kolm-omega-degree
$K \le_T A$: với $g$ của @sec:kolm-prefix, $e \in K$ khi và chỉ khi $V$ dừng trên $\widehat{g(e)}$, và ý 3 của @thm:kolm-omega-halting quyết định điều này từ $|\widehat{g(e)}|$ bit đầu tiên của $\Omega$. $A \le_T K$: vì $\Omega$ vô tỉ và $\Omega_{V, s}$ tăng tới $\Omega$, $i$ bit đầu tiên của $\Omega_{V, s}$ bằng các bit tương ứng của $\Omega$ với mọi $s$ đủ lớn. Vậy $A$ tính được theo giới hạn, và $A \le_T \emptyset' \equiv_T K$ theo @thm:ahier-limit và @prop:ahier-empty-jump.
:::

::: solution exr:kolm-kolmogorov1965
Tổ hợp: một phần tử của một tập hữu hạn $A$ mang $\log_2 |A|$ bit. Xác suất: entropy Shannon của một biến ngẫu nhiên. Thuật toán: độ dài của một chương trình ngắn nhất cho đối tượng, với một phương pháp tối ưu. Kolmogorov chọn cách thứ ba vì nó đo một đối tượng đơn lẻ và không cần phân phối xác suất nào.
:::

::: solution exr:kolm-chaitin1974
Chaitin đo một hệ hình thức bằng kích thước của một chương trình liệt kê các định lý của nó. Một hệ có kích thước $n$ chỉ chứng minh “$C(x) > L$” khi $L < n + c$, với $c$ không phụ thuộc vào hệ. Trong bài, $L_T$ vượt quá $c_T = |\hat{e}|$, với $e$ là một chỉ số của $M_T$, khoảng $\log_2 c_T$.
:::

::: solution exr:kolm-compute
1. Các cặp $(C_D, 8 \cdot \text{flate})$ cho mẫu lặp, $\pi$ và các lần tung đồng xu là $(14, 72)$, $(65, 120)$, $(65, 112)$ với $n = 64$, và $(28, 112)$, $(8193, 8272)$, $(8193, 8272)$ với $n = 8192$. $D$ thắng mọi lần: chương trình in nguyên văn của nó chỉ tốn thêm một bit, còn `compress/flate` thêm các phần đầu.
2. Mọi số đếm đều nằm dưới chặn của nó. `Count(n, 0)` bằng không với $n \le 9$, theo @chk:kolm-incompressible.
3. $\Omega_{H, s}$ lần đầu đạt $3/4$ tại $s = 3$ và $7/8$ tại $s = 7$.
:::

::: solution exr:kolm-lean
```lean
example (n : ℕ) : ∑ k ∈ Finset.range n, 2 ^ k < 2 ^ n := by
  rw [Nat.geomSum_eq (le_refl 2) n]
  have h : 1 ≤ 2 ^ n := Nat.one_le_two_pow
  omega
```

`Nat.geomSum_eq` biến tổng thành $(2^n - 1)/(2 - 1)$, và `omega` kết thúc với $1 \le 2^n$. Đây là phép đếm ở đầu @sec:kolm-incompressible: số chương trình ngắn hơn $n$ ít hơn số xâu có độ dài $n$.
:::
