---
title: Nâng lũy thừa
source: content/T1-elementary-number-theory/12-olympiad-methods/02-oly-lte.md
source_hash: "1b1c4d2c"
translator: agent
reviewed_by: ""
---

$2^n + 1$ có bao nhiêu thừa số 3 khi $n$ lẻ? Viết $2^n + 1 = 2^n - (-1)^n$. Ở đây $3 = 2 - (-1)$, và đáp số hóa ra là $1 + v_3(n)$, trong đó $v_p(m)$ là số mũ của $p$ trong $m$ (@def:cheb-valuation). @fig:oly-lte kiểm tra điều này với $n \leq 40$. Quy tắc tổng quát là **bổ đề nâng lũy thừa**.

::: theorem thm:oly-lte (Bổ đề nâng lũy thừa)
Cho $p$ là một số nguyên tố lẻ, và cho $a$ và $b$ là các số nguyên với $p \mid a - b$ và $p \nmid ab$. Khi đó với mọi $n \geq 1$
$$
v_p(a^n - b^n) = v_p(a - b) + v_p(n) .
$$
:::

::: proof
Viết $a^n - b^n = (a - b) S_n$ với $S_n = a^{n-1} + a^{n-2} b + \cdots + b^{n-1}$. Ta tìm $v_p(S_n)$ trong hai trường hợp.

Nếu $p \nmid n$: vì $a \equiv b \pmod p$, mỗi số hạng trong $n$ số hạng của $S_n$ đều $\equiv b^{n-1}$, nên $S_n \equiv n b^{n-1} \not\equiv 0 \pmod p$, và $v_p(S_n) = 0$.

Nếu $n = p$: viết $a = b + t$ với $p \mid t$. Theo định lý nhị thức, $a^j \equiv b^j + j t b^{j-1} \pmod{p^2}$, vì các số hạng còn lại chứa $t^2$. Lấy tổng trên các số hạng $a^j b^{p-1-j}$ của $S_p$ ta được
$$
S_p \equiv p b^{p-1} + t b^{p-2} (0 + 1 + \cdots + (p - 1)) = p b^{p-1} + t b^{p-2} \cdot p \cdot \tfrac{p - 1}{2} \pmod{p^2} .
$$
Vì $p$ lẻ, $\frac{p-1}{2}$ là một số nguyên, nên số hạng cuối là một bội của $pt$ và của $p^2$. Do đó $S_p \equiv p b^{p-1} \pmod{p^2}$ và $v_p(S_p) = 1$.

Vậy $v_p(a^n - b^n) = v_p(a - b)$ nếu $p \nmid n$, và $v_p(a^p - b^p) = v_p(a - b) + 1$. Trong trường hợp tổng quát, viết $n = p^k m$ với $p \nmid m$. Cặp $a^{p^j}, b^{p^j}$ lại thỏa các giả thiết, nên áp dụng trường hợp $n = p$ với $j = 0, \dots, k - 1$ rồi trường hợp $p \nmid m$ sẽ cộng thêm $k = v_p(n)$ vào $v_p(a - b)$.
:::

::: lean thm:oly-lte
:::

::: figure fig:oly-lte {fig=t1-oly-lte width=0.85}
Các cột là $v_3(2^n - (-1)^n)$ với $n = 1, \dots, 40$, được tính từ các số nguyên. Các chấm là $1 + v_3(n)$, như bổ đề dự đoán với $a = 2$, $b = -1$ và $v_3(a - b) = 1$. Cột tại $n = 27$ đạt tới 4.
:::

Bước $n = p$ là @prop:ord-lift-step dưới một dạng khác. Với $p = 2$ nó sai, vì $3^2 - 1 = 8$ có ba thừa số 2, chứ không phải $v_2(3 - 1) + v_2(2) = 2$. Trường hợp chẵn có thêm một số hạng.

::: theorem thm:oly-lte-two (Bổ đề với $p = 2$)
Cho $a$ và $b$ là các số nguyên lẻ. Nếu $n$ lẻ, thì $v_2(a^n - b^n) = v_2(a - b)$. Nếu $n$ chẵn, thì
$$
v_2(a^n - b^n) = v_2(a - b) + v_2(a + b) + v_2(n) - 1 .
$$
:::

::: lean thm:oly-lte-two
:::

Trường hợp lẻ suy ra như trong chứng minh ở trên, vì khi đó $S_n$ là tổng của $n$ số hạng lẻ. @exr:oly-lte-two chứng minh trường hợp chẵn từ phân tích $a^{2m} - b^{2m} = (a^m - b^m)(a^m + b^m)$. Chẳng hạn, $v_2(3^n - 1) = 1$ với $n$ lẻ và $v_2(3^n - 1) = v_2(n) + 2$ với $n$ chẵn.

## Dùng bổ đề

Bổ đề biến một câu hỏi về tính chia hết thành một phép so sánh các số mũ. Số $R_n = 11\ldots1$ với $n$ chữ số 1 bằng $(10^n - 1)/9$. Với $a = 10$, $b = 1$ và $v_3(10 - 1) = 2$, bổ đề cho $v_3(10^n - 1) = 2 + v_3(n)$, nên $v_3(R_n) = v_3(n)$. Do đó $3^k \mid R_n$ khi và chỉ khi $3^k \mid n$. Chẳng hạn $R_9 = 111111111 = 3^2 \cdot 37 \cdot 333667$.

Bổ đề cũng cho cấp modulo các lũy thừa nguyên tố. Cho $p$ lẻ, $p \nmid a$, cho $d$ là cấp của $a$ modulo $p$, và đặt $s = v_p(a^d - 1)$. Một lũy thừa $a^n$ với $p^k \mid a^n - 1$ cần $d \mid n$, và khi đó $v_p(a^n - 1) = s + v_p(n/d)$. Vậy với $k \geq s$, cấp của $a$ modulo $p^k$ là $d p^{k-s}$. Với $a = 2$ và $p = 3$, ta có $d = 2$ và $s = v_3(3) = 1$, nên 2 có cấp $2 \cdot 3^{k-1} = \varphi(3^k)$ và là một căn nguyên thủy modulo mọi lũy thừa của 3.

Hàm Go dưới đây so sánh hai vế của bổ đề với mọi trường hợp nhỏ, như trong @alg:oly-lte-check. Phép kiểm thử chạy nó với $p \leq 11$, $|a|, |b| \leq 20$ và $n \leq 30$, tức là 26280 trường hợp, và với $p = 2$ theo dạng của @thm:oly-lte-two.

::: algorithm alg:oly-lte-check (Kiểm tra bổ đề)
1. cho các khoảng của $a$, $b$, $n$ và số nguyên tố lẻ $p$
2. với mỗi $a$, $b$ có $p \mid a - b$ và $p \nmid ab$, và mỗi $n$
3. | tính $v_p(a^n - b^n)$ bằng cách chia cho $p$ khi còn chia được
4. | nếu nó khác $v_p(a - b) + v_p(n)$, báo cáo $(a, b, n, p)$
:::

```go file=examples/T1/olympiad/olympiad.go region=lte-check
// LTE compares the two sides of the lifting the exponent lemma for an odd
// prime p with p | a - b and p ∤ ab: it returns v_p(a^n - b^n) and
// v_p(a - b) + v_p(n). The lemma says that they are equal.
func LTE(a, b int64, n int, p int64) (left, right int) {
    left = V(diff(a, b, n), p)
    right = V(big.NewInt(a-b), p) + V(big.NewInt(int64(n)), p)
    return left, right
}

// LTETwo does the same for p = 2, with a and b odd and n even: the right
// side is v_2(a - b) + v_2(a + b) + v_2(n) - 1.
func LTETwo(a, b int64, n int) (left, right int) {
    left = V(diff(a, b, n), 2)
    right = V(big.NewInt(a-b), 2) + V(big.NewInt(a+b), 2) + V(big.NewInt(int64(n)), 2) - 1
    return left, right
}
```

::: check chk:oly-lte
1. Tìm $v_7(8^{49} - 1)$ và $v_5(6^{100} - 1)$.
2. Tìm $v_2(5^{12} - 1)$ bằng @thm:oly-lte-two, và kiểm tra bằng cách phân tích $5^{12} - 1 = 244140624$.
3. Vì sao @thm:oly-lte cần $p \nmid ab$? Hãy thử $p = 3$, $a = 6$, $b = 3$, $n = 3$.
:::
