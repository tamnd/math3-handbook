---
title: Nhóm nhân
source: content/A5-galois-theory/05-finite-fields/03-ffld-cyclic.md
source_hash: "34c026f7"
translator: agent
reviewed_by: ""
---

Trong mỗi ví dụ của @sec:ffld-order, có một phần tử mà các lũy thừa của nó là mọi phần tử khác không. A3 đã chứng minh lý do: một nhóm con hữu hạn của nhóm nhân của một trường là nhóm cyclic (@prop:fab-field-cyclic). Mục này biến sự kiện đó thành một cách tính toán.

## Nhóm là cyclic

::: definition def:ffld-generator (Phần tử sinh và lôgarit rời rạc)
Cho $\mathbb{F}_q$ là một trường hữu hạn. Một **phần tử sinh của nhóm nhân** là một phần tử $g$ mà các lũy thừa $g^0, g^1, \dots, g^{q-2}$ của nó là mọi phần tử của $\mathbb{F}_q^\times$. Với một $g$ như vậy và $a \in \mathbb{F}_q^\times$, **lôgarit rời rạc trong trường hữu hạn** của $a$ theo cơ số $g$ là số $k$ duy nhất với $0 \leq k < q - 1$ và $g^k = a$. Ta viết nó là $\operatorname{ind}_g(a)$, như T1 làm với modulo một số nguyên tố.
:::

::: lean def:ffld-generator
:::

::: proposition prop:ffld-generators (Các phần tử sinh của nhóm nhân)
Cho $q$ là một lũy thừa của số nguyên tố.

1. Nhóm $\mathbb{F}_q^\times$ là nhóm cyclic cấp $q - 1$.
2. Nếu $g$ là một phần tử sinh thì $g^k$ là một phần tử sinh đúng khi $\gcd(k, q - 1) = 1$. Vậy có $\varphi(q - 1)$ phần tử sinh, với $\varphi$ là hàm phi Euler.
3. Một phần tử $a \neq 0$ là một phần tử sinh đúng khi $a^{(q-1)/\ell} \neq 1$ với mọi số nguyên tố $\ell$ chia hết $q - 1$.
:::

::: proof
1. $\mathbb{F}_q^\times$ là một nhóm con hữu hạn của chính nó, nên nó là nhóm cyclic theo @prop:fab-field-cyclic. Nó có $q - 1$ phần tử.
2. Trong một nhóm cyclic cấp $m$ với phần tử sinh $g$, phần tử $g^k$ có cấp $m/\gcd(k, m)$. Vậy $g^k$ có cấp $m$ đúng khi $\gcd(k, m) = 1$, và có $\varphi(m)$ số $k$ như vậy với $0 \leq k < m$.
3. Đặt $m = q - 1$ và gọi $d$ là cấp của $a$, một ước của $m$. Nếu $d < m$ thì $m/d > 1$ có một ước nguyên tố $\ell$, và $d$ chia hết $m/\ell$. Khi đó $a^{m/\ell} = 1$. Ngược lại, nếu $a^{m/\ell} = 1$ với một $\ell$ nào đó thì $d \leq m/\ell < m$.
:::

::: lean prop:ffld-generators
:::

Phép thử ở phần 3 chỉ cần các số nguyên tố chia hết $q - 1$, và một lũy thừa cho mỗi số. Một phần tử ngẫu nhiên là một phần tử sinh với xác suất $\varphi(q - 1)/(q - 1)$, ít nhất là $1/3$ với mọi trường của chương này. Vậy một phép tìm kiếm qua các phần tử kết thúc sau vài lần thử.

::: algorithm alg:ffld-generator (Một phần tử sinh của nhóm nhân)
1. phân tích $m = q - 1$ và liệt kê các ước nguyên tố phân biệt $\ell_1, \dots, \ell_r$ của nó
2. với mỗi phần tử khác không $a$ lần lượt:
3. | nếu $a^{m/\ell_i} \neq 1$ với $i = 1, \dots, r$: trả về $a$
:::

```go file=examples/A5/gf/gf.go region=generator
for _, l := range PrimeFactors(m) {
    if q.Pow(a, m/l).Equal(one) {
        return false // the order of a divides m/l
    }
}
return true
```

Với $\mathbb{F}_{11}$, $m = 10 = 2 \cdot 5$. Phần tử 2 có $2^5 = 32 = -1$ và $2^2 = 4$, không cái nào bằng 1, nên 2 là một phần tử sinh. Với $\mathbb{F}_{16}$, $m = 15 = 3 \cdot 5$, và ví dụ tiếp theo kiểm tra $\alpha$.

## Trường có mười sáu phần tử

::: example ex:ffld-f16 (Các lũy thừa của một phần tử sinh của trường có mười sáu phần tử)
Đa thức bậc bốn $x^4 + x + 1$ bất khả quy trên $\mathbb{F}_2$: nó không có nghiệm, và nó không phải là $(x^2 + x + 1)^2 = x^4 + x^2 + 1$, bình phương của đa thức bậc hai bất khả quy duy nhất. Trong $\mathbb{F}_{16} = \mathbb{F}_2[x]/(x^4 + x + 1)$, lớp $\alpha$ của $x$ có $\alpha^4 = \alpha + 1$. Khi đó $\alpha^3 \neq 1$ và $\alpha^5 = \alpha^2 + \alpha \neq 1$, nên $\alpha$ là một phần tử sinh theo @prop:ffld-generators. Các lũy thừa của nó là
$$ \begin{array}{c|l|c|l|c|l} k & \alpha^k & k & \alpha^k & k & \alpha^k \\ \hline 0 & 1 & 5 & \alpha^2 + \alpha & 10 & \alpha^2 + \alpha + 1 \\ 1 & \alpha & 6 & \alpha^3 + \alpha^2 & 11 & \alpha^3 + \alpha^2 + \alpha \\ 2 & \alpha^2 & 7 & \alpha^3 + \alpha + 1 & 12 & \alpha^3 + \alpha^2 + \alpha + 1 \\ 3 & \alpha^3 & 8 & \alpha^2 + 1 & 13 & \alpha^3 + \alpha^2 + 1 \\ 4 & \alpha + 1 & 9 & \alpha^3 + \alpha & 14 & \alpha^3 + 1 \end{array} $$
Mỗi hàng suy ra từ hàng trước bằng cách nhân với $\alpha$ và thay $\alpha^4$ bởi $\alpha + 1$. Các phần tử sinh là $\alpha^k$ với $\gcd(k, 15) = 1$, tức là $k = 1, 2, 4, 7, 8, 11, 13, 14$, và có $\varphi(15) = 8$ phần tử như vậy.
:::

Bảng này là một bảng lôgarit rời rạc. Để nhân $\alpha^2 + 1$ với $\alpha^3 + \alpha$, đọc các lôgarit 8 và 9 của chúng, cộng lại được $17 \equiv 2 \pmod{15}$, và đọc kết quả $\alpha^2$. Nhân ra xác nhận điều này: $(\alpha^2 + 1)(\alpha^3 + \alpha) = \alpha^5 + \alpha = \alpha^2$. @fig:ffld-cyclic vẽ mười lăm lũy thừa quanh một đường tròn.

::: figure fig:ffld-cyclic {fig=a5-ffld-cyclic width=0.75}
Mười lăm phần tử $\alpha^k$ của $\mathbb{F}_{16}^\times$ quanh một đường tròn, với các hệ số của mỗi phần tử viết thành một vectơ 4 bit, hệ số tự do trước, đánh số theo chiều kim đồng hồ từ đỉnh. Nhân với $\alpha$ quay đường tròn đi một bước. Tam giác nối $1$, $\alpha^5$ và $\alpha^{10}$, nhóm con cấp 3, nhóm này cùng với 0 là trường con $\mathbb{F}_4$.
:::

Tìm $\operatorname{ind}_g(a)$ với một $a$ cho trước là bài toán lôgarit rời rạc. Với $\mathbb{F}_{16}$, bảng trả lời ngay. Với một trường nguyên tố có $p$ khoảng 600 chữ số, không bảng nào vừa trong một máy tính nào, và không có phương pháp nhanh nào được biết. Các trường $\mathbb{F}_{2^n}$ có đặc số nhỏ yếu hơn nhiều, nên giao thức trao đổi khóa Diffie-Hellman của T1 dùng các trường nguyên tố lớn.

::: pitfall pit:ffld-generator-words (Một phần tử sinh của trường không phải lúc nào cũng là một phần tử sinh của nhóm)
Lớp $\beta$ của $x$ trong $\mathbb{F}_2[x]/(x^4 + x^3 + x^2 + x + 1)$ sinh ra $\mathbb{F}_{16}$ như một trường trên $\mathbb{F}_2$, vì đa thức này bất khả quy bậc 4. Nhưng $\beta^5 = 1$, vì $x^5 - 1 = (x - 1)(x^4 + x^3 + x^2 + x + 1)$. Vậy $\beta$ có cấp 5, và nó không sinh ra $\mathbb{F}_{16}^\times$. Các sách về mã gọi một phần tử sinh của $\mathbb{F}_q^\times$ là một phần tử nguyên thủy. Một phần tử như vậy cũng là một phần tử nguyên thủy theo nghĩa của Chương 4, nhưng chiều ngược lại sai, như $\beta$ cho thấy.
:::

::: check chk:ffld-cyclic
1. $\mathbb{F}_{9}^\times$ có bao nhiêu phần tử sinh? Liệt kê chúng, dùng @ex:ffld-f9.
2. Trong $\mathbb{F}_{16}$ của @ex:ffld-f16, tìm $\operatorname{ind}_\alpha(\alpha^3 + \alpha^2 + 1)$ và tính $(\alpha^3 + 1)^{-1}$.
3. $\alpha^6$ có phải là một phần tử sinh của $\mathbb{F}_{16}^\times$ không? Cấp của nó là bao nhiêu?
:::
