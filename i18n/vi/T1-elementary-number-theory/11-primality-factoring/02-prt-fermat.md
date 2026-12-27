---
title: Phép thử Fermat và những thất bại của nó
source: content/T1-elementary-number-theory/11-primality-factoring/02-prt-fermat.md
source_hash: "2ee3c2da"
translator: agent
reviewed_by: ""
---

Theo định lý Fermat (@thm:fermat-little), một số nguyên tố $n$ có $a^{n-1} \equiv 1 \pmod n$ với mọi $a$ thỏa $1 \leq a \leq n - 1$. Vậy chỉ một cơ sở $a$ với $a^{n-1} \not\equiv 1$ là đủ chứng minh $n$ là hợp số, mà không cần tìm một ước.

::: algorithm alg:prt-fermat (Phép thử Fermat)
1. cho $n \geq 5$ và một số vòng $t$
2. lặp lại $t$ lần
3. | chọn ngẫu nhiên $a$ với $2 \leq a \leq n - 2$
4. | nếu $a^{n-1} \bmod n \neq 1$, trả về “hợp số”
5. trả về “có lẽ nguyên tố”
:::

```go file=examples/T1/primality/primality.go region=fermat
// Fermat reports whether n >= 2 passes the Fermat test to the base a, that
// is, whether a^(n-1) ≡ 1 (mod n). A prime n passes for every a with
// gcd(a, n) = 1. A composite n that passes is a pseudoprime to the base a.
func Fermat(n, a uint64) bool {
    return modarith.PowMod(a, n-1, n) == 1
}
```

Câu trả lời “hợp số” luôn đúng. Câu trả lời “có lẽ nguyên tố” có thể sai, và phần còn lại của mục này cho thấy sai như thế nào.

## Số giả nguyên tố

::: definition def:prt-pseudoprime (Số giả nguyên tố)
Cho $a \geq 2$. Một hợp số $n$ với $a^{n-1} \equiv 1 \pmod n$ là một **số giả nguyên tố** cơ sở $a$.
:::

::: lean def:prt-pseudoprime
:::

Năm 1820, Sarrus nhận thấy rằng $341 = 11 \cdot 31$ là một số giả nguyên tố cơ sở 2 [@sarrus1820]. Thật vậy, $2^{10} = 1024 = 3 \cdot 341 + 1$, nên $2^{340} = (2^{10})^{34} \equiv 1 \pmod{341}$. Cơ sở 3 vạch trần nó, vì $3^{340} \equiv 56 \pmod{341}$. Các số giả nguyên tố rất hiếm. Dưới $10^6$ có 78498 số nguyên tố nhưng chỉ có 245 số giả nguyên tố cơ sở 2, như @fig:prt-pseudoprimes cho thấy.

::: figure fig:prt-pseudoprimes {fig=t1-prt-pseudoprimes width=0.85}
Số các số nguyên tố, các số giả nguyên tố cơ sở 2 và các số Carmichael đến $x$, với $10^2 \leq x \leq 10^6$, trên các thang lôgarit. Đến $10^6$, các số đếm là 78498, 245 và 43. Số giả nguyên tố cơ sở 2 đầu tiên là 341, và có 22 số như thế dưới $10^4$.
:::

Nếu $n$ trượt phép thử với một phần tử khả nghịch $b$, thì nó trượt với ít nhất một nửa số phần tử khả nghịch. Thật vậy, nếu $a$ là một cơ sở nói dối, với $a^{n-1} \equiv 1$, thì $(ab)^{n-1} \equiv b^{n-1} \not\equiv 1$. Vậy $a \mapsto ab$ ánh xạ một đối một các cơ sở nói dối vào các phần tử khả nghịch còn lại, và có nhiều nhất $\varphi(n)/2$ cơ sở nói dối. Khi đó mỗi vòng của @alg:prt-fermat sẽ giảm một nửa khả năng trả lời sai. Rắc rối là có những hợp số không có $b$ như thế.

## Số Carmichael

::: definition def:prt-carmichael (Số Carmichael)
Một **số Carmichael** là một hợp số $n$ sao cho $a^{n-1} \equiv 1 \pmod n$ với mọi $a$ thỏa $\gcd(a, n) = 1$.
:::

::: lean def:prt-carmichael
:::

Theo @def:ord-carmichael, một hợp số $n$ là số Carmichael khi và chỉ khi $\lambda_C(n) \mid n - 1$. Korselt tìm ra phép kiểm tra sau, **tiêu chuẩn Korselt**, năm 1899, trước khi biết bất kỳ ví dụ nào [@korselt1899].

::: theorem thm:prt-korselt (Tiêu chuẩn Korselt)
Một hợp số $n$ là số Carmichael khi và chỉ khi $n$ không có ước chính phương và $p - 1 \mid n - 1$ với mọi số nguyên tố $p \mid n$.
:::

::: proof
Theo @prop:ord-carmichael-formula, $\lambda_C(n)$ là bội chung nhỏ nhất của các $\lambda_C(p^e)$ trên các lũy thừa nguyên tố $p^e$ chia hết đúng $n$. Vậy $\lambda_C(n) \mid n - 1$ khi và chỉ khi mỗi $\lambda_C(p^e)$ chia hết $n - 1$.

Cho $n$ chẵn. Một hợp số chẵn $n$ chia hết cho 4 hoặc cho một số nguyên tố lẻ $p$, và khi đó $\lambda_C(4) = 2$, $\lambda_C(2^e) = 2^{e-2}$ với $e \geq 3$, hoặc $\lambda_C(p^e) = p^{e-1}(p - 1)$ là số chẵn. Vậy $\lambda_C(n)$ chẵn và không chia hết số lẻ $n - 1$, và $n$ không phải là số Carmichael. Điều kiện Korselt cũng không thỏa, vì $n$ có ước chính phương lớn hơn 1, hoặc $p - 1$ chẵn và không chia hết $n - 1$.

Cho $n$ lẻ. Mỗi $\lambda_C(p^e) = p^{e-1}(p - 1)$ chia hết $n - 1$ khi và chỉ khi $e = 1$ và $p - 1 \mid n - 1$, vì $p \mid n$ không thể chia hết $n - 1$.
:::

::: lean thm:prt-korselt
:::

Số $561 = 3 \cdot 11 \cdot 17$ không có ước chính phương, và $2$, $10$ và $16$ chia hết $560$. Vậy 561 là một số Carmichael, và là số nhỏ nhất. Carmichael công bố nó năm 1910 [@carmichael1910], và các số tiếp theo là $1105 = 5 \cdot 13 \cdot 17$ và $1729 = 7 \cdot 13 \cdot 19$. Tiêu chuẩn Korselt cũng cho thấy một số Carmichael là số lẻ và có ít nhất ba ước nguyên tố (@exr:prt-carmichael-shape). Có 43 số như thế dưới $10^6$. Năm 1994, Alford, Granville và Pomerance chứng minh rằng có vô hạn số như thế, và thật ra có nhiều hơn $x^{2/7}$ số dưới $x$ với mọi $x$ đủ lớn [@alford1994].

Với một số Carmichael, phép thử Fermat trả lời “hợp số” chỉ với một cơ sở $a$ có $\gcd(a, n) > 1$. Nếu các ước nguyên tố của $n$ lớn, các cơ sở như thế rất hiếm, và phép thử gần như luôn trả lời “có lẽ nguyên tố”. Hai mục tiếp theo sửa chỗ này.

::: check chk:prt-fermat
1. 15 có phải là số giả nguyên tố cơ sở 4 không? Cơ sở 2 thì sao?
2. Dùng tiêu chuẩn Korselt để quyết định xem $2821 = 7 \cdot 13 \cdot 31$ có phải là số Carmichael không.
3. Tính $\lambda_C(561)$ và kiểm tra rằng nó chia hết 560.
:::
