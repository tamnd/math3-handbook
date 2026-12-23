---
title: Định lý
source: content/A4-rings/07-chinese-remainder-rings/02-rcrt-theorem.md
source_hash: "41b6815e"
translator: agent
reviewed_by: ""
---

Cho $I_1, \dots, I_k$ là các iđêan của một vành giao hoán $R$. Mỗi ánh xạ thương $R \to R/I_i$ là một đồng cấu. Đặt chúng cạnh nhau để được ánh xạ
$$ \varphi \colon R \to R/I_1 \times R/I_2 \times \dots \times R/I_k , \qquad r \mapsto (r + I_1, r + I_2, \dots, r + I_k) . $$ {#eq:rcrt-map}
Đích là tích của $k$ vành, với các phép toán tại từng vị trí, như với hai vành ở Chương 1. @sec:rcrt-products nghiên cứu nó chi tiết. Ánh xạ $\varphi$ là một đồng cấu vành, vì tại mỗi vị trí nó là một đồng cấu. Một phần tử $r$ đi đến $0$ khi và chỉ khi $r$ nằm trong mọi $I_i$. Vậy
$$ \ker \varphi = I_1 \cap I_2 \cap \dots \cap I_k . $$
Định lý đẳng cấu thứ nhất (@thm:rquo-first-isomorphism) làm cho $R/(I_1 \cap \dots \cap I_k)$ đẳng cấu với ảnh của $\varphi$. **Định lý phần dư Trung Hoa cho vành** cho biết khi nào ảnh là toàn bộ.

## Định lý phần dư Trung Hoa

::: theorem thm:rcrt-crt (Định lý phần dư Trung Hoa cho vành)
Cho $I_1, \dots, I_k$ là các iđêan đôi một nguyên tố cùng nhau của một vành giao hoán $R$. Khi đó ánh xạ $\varphi$ của @eq:rcrt-map là toàn ánh, và nó cảm sinh một đẳng cấu vành
$$ R / (I_1 I_2 \cdots I_k) \;\cong\; R/I_1 \times R/I_2 \times \dots \times R/I_k . $$
Ở đây $I_1 \cdots I_k = I_1 \cap \dots \cap I_k$.
:::

::: proof
Cố định $i$. Theo @lem:rcrt-coprime-product, $I_i$ nguyên tố cùng nhau với tích $P_i = \prod_{j \neq i} I_j$ của các iđêan còn lại. Vậy có $a_i \in I_i$ và $e_i \in P_i$ với $a_i + e_i = 1$. Khi đó
$$ e_i \equiv 1 \pmod{I_i}, \qquad e_i \equiv 0 \pmod{I_j} \text{ với } j \neq i , $$ {#eq:rcrt-ei}
vì $e_i = 1 - a_i$, và $e_i$ nằm trong $P_i \subseteq I_j$ với $j \neq i$. Vậy $\varphi(e_i)$ có $1$ ở vị trí $i$ và $0$ ở mọi vị trí khác.

Cho $(r_1 + I_1, \dots, r_k + I_k)$ là một phần tử bất kỳ của tích. Đặt
$$ r = r_1 e_1 + r_2 e_2 + \dots + r_k e_k . $$
Modulo $I_i$ mọi số hạng trừ $r_i e_i$ đều bằng $0$, và $r_i e_i \equiv r_i$. Vậy $\varphi(r) = (r_1 + I_1, \dots, r_k + I_k)$, và $\varphi$ là toàn ánh. Hạt nhân của nó là $I_1 \cap \dots \cap I_k$, bằng $I_1 \cdots I_k$ theo @prop:rcrt-product-inter. Định lý đẳng cấu thứ nhất cho đẳng cấu.
:::

::: lean thm:rcrt-crt
:::

Các phần tử $e_i$ làm toàn bộ công việc. Các lớp của chúng modulo $I = I_1 \cdots I_k$ thỏa
$$ e_i^2 = e_i, \qquad e_i e_j = 0 \text{ với } i \neq j, \qquad e_1 + e_2 + \dots + e_k = 1 $$ {#eq:rcrt-idempotents}
trong $R/I$. Mỗi phương trình đúng modulo mọi $I_j$ theo @eq:rcrt-ei, nên nó đúng modulo $I$, vì $\varphi$ cảm sinh một ánh xạ đơn ánh trên $R/I$. Vậy các $e_i$ là các phần tử lũy đẳng của $R/I$ (@def:rng-idempotent). Trong $\mathbb{Z}/15$ chúng là các số $10$ và $6$ của @fig:rcrt-opening.

Các phần tử $e_i$ là duy nhất modulo $I$, vì đẳng cấu xác định ảnh của chúng. Các phần tử $a_i$ và $e_i$ của $R$ không duy nhất, nhưng mọi cách chọn đều dùng được.

::: example ex:rcrt-x2-minus-1 (Một vành thương của vành đa thức hữu tỉ)
Trong $\mathbb{Q}[x]$ các iđêan $(x - 1)$ và $(x + 1)$ nguyên tố cùng nhau, vì
$$ \tfrac12 (x + 1) - \tfrac12 (x - 1) = 1 . $$
Tích của chúng là $(x^2 - 1)$. Phép lấy giá trị tại $1$ và tại $-1$ cho $\mathbb{Q}[x]/(x - 1) \cong \mathbb{Q}$ và $\mathbb{Q}[x]/(x + 1) \cong \mathbb{Q}$ (@prop:pring-factor-theorem). Vậy định lý cho
$$ \mathbb{Q}[x]/(x^2 - 1) \cong \mathbb{Q} \times \mathbb{Q}, \qquad f \mapsto (f(1), f(-1)) . $$
Các phần tử là $e_1 = \tfrac12 (x + 1)$, với các giá trị $(1, 0)$, và $e_2 = \tfrac12 (1 - x)$, với các giá trị $(0, 1)$. Lớp của $a + bx$ đi đến $(a + b, a - b)$, và $(s, t)$ đến từ $s e_1 + t e_2$.
:::

## Các số nguyên

Với $R = \mathbb{Z}$ định lý là định lý phần dư Trung Hoa của F1, giờ đây dưới dạng một đẳng cấu vành.

::: corollary cor:rcrt-f1 (Định lý phần dư Trung Hoa cho số nguyên)
Cho $m_1, \dots, m_k$ là các số nguyên dương đôi một nguyên tố cùng nhau, và cho $M = m_1 m_2 \cdots m_k$. Khi đó
$$ \mathbb{Z}/M \cong \mathbb{Z}/m_1 \times \mathbb{Z}/m_2 \times \dots \times \mathbb{Z}/m_k $$
như các vành, qua $x \mapsto (x \bmod m_1, \dots, x \bmod m_k)$. Với mọi số nguyên $a_1, \dots, a_k$ hệ
$$ x \equiv a_1 \pmod{m_1}, \quad \dots, \quad x \equiv a_k \pmod{m_k} $$
có nghiệm, và hai nghiệm bất kỳ sai khác nhau một bội của $M$.
:::

::: proof
Các iđêan $m_i \mathbb{Z}$ đôi một nguyên tố cùng nhau theo @ex:rcrt-coprime-z, và tích của chúng là $M\mathbb{Z}$. Áp dụng @thm:rcrt-crt. Một nghiệm của hệ là một $x$ với $\varphi(x) = (a_1, \dots, a_k)$. Nó tồn tại vì $\varphi$ là toàn ánh, và hai nghiệm sai khác nhau một phần tử của hạt nhân $M\mathbb{Z}$.
:::

::: lean cor:rcrt-f1
:::

Hệ quả này chứa @thm:chinese-remainder và @cor:pc-crt-many của F1. Nó cũng chứa đẳng cấu nhóm $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ của A3 (@thm:sdp-crt), vì một đẳng cấu vành bảo toàn phép cộng. Chứng minh cho một phương pháp. Vì $M_i = M / m_i$ nguyên tố cùng nhau với $m_i$, nó có một nghịch đảo $u_i$ modulo $m_i$, và $e_i = u_i M_i$ nằm trong $M_i \mathbb{Z}$, tích của các iđêan còn lại.

::: algorithm alg:rcrt-integers (Dựng lại một số nguyên từ các số dư của nó)
1. $M \gets m_1 m_2 \cdots m_k$, $x \gets 0$
2. với $i = 1, \dots, k$
3. | $M_i \gets M / m_i$
4. | $u_i \gets$ nghịch đảo của $M_i$ modulo $m_i$, bằng thuật toán Euclid mở rộng
5. | nếu không có nghịch đảo, dừng: các môđun không đôi một nguyên tố cùng nhau
6. | $e_i \gets u_i M_i$
7. | $x \gets x + a_i e_i$
8. trả về $x \bmod M$
:::

Gói `crt` tính toán bằng `math/big`, nên các tích không bao giờ tràn số. Một môđun bằng $1$ được bỏ qua, vì mọi số nguyên đều bằng $0$ modulo $1$:

```go file=examples/A4/crt/crt.go region=integers
M := big.NewInt(1)
for _, mi := range m {
    M.Mul(M, mi)
}
x := new(big.Int)
for i, mi := range m {
    if mi.Cmp(one) == 0 {
        continue // modulo 1 every number is 0
    }
    Mi := new(big.Int).Quo(M, mi)        // the product of the other moduli
    u := new(big.Int).ModInverse(Mi, mi) // u Mi = 1 mod m_i
    if u == nil {
        return nil, ErrNotCoprime // gcd(Mi, m_i) > 1
    }
    e := u.Mul(u, Mi) // e_i: 1 mod m_i and 0 mod m_j for j != i
    x.Add(x, e.Mul(e, a[i]))
}
return x.Mod(x, M), nil
```

::: example ex:rcrt-sunzi (Bài toán của Sunzi)
Tìm $x$ với $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$ và $x \equiv 2 \pmod 7$. Ở đây $M = 105$.

- $M_1 = 35 \equiv 2 \pmod 3$, với nghịch đảo $u_1 = 2$, nên $e_1 = 70$.
- $M_2 = 21 \equiv 1 \pmod 5$, nên $u_2 = 1$ và $e_2 = 21$.
- $M_3 = 15 \equiv 1 \pmod 7$, nên $u_3 = 1$ và $e_3 = 15$.

Khi đó $x = 2 \cdot 70 + 3 \cdot 21 + 2 \cdot 15 = 233$, và $233 - 210 = 23$. Các số $70$, $21$ và $15$ không phụ thuộc vào các số dư $2$, $3$, $2$, nên chúng giải được mọi hệ với các môđun $3$, $5$ và $7$.
:::

## Các môđun phải nguyên tố cùng nhau

Không có điều kiện $I + J = R$, ánh xạ có thể không là toàn ánh. @fig:rcrt-not-coprime cho thấy trường hợp nhỏ nhất, với $R = \mathbb{Z}$ và $I = J = 2\mathbb{Z}$. Khi đó $IJ = 4\mathbb{Z}$, trong khi $I \cap J = 2\mathbb{Z}$.

::: figure fig:rcrt-not-coprime {fig=a4-rcrt-not-coprime width=0.8}
Ánh xạ $\mathbb{Z}/4 \to \mathbb{Z}/2 \times \mathbb{Z}/2$, $k \mapsto (k \bmod 2, k \bmod 2)$, với các iđêan $I = J = 2\mathbb{Z}$, không nguyên tố cùng nhau. Các lớp $0$ và $2$ đi đến $(0, 0)$, và $1$ và $3$ đi đến $(1, 1)$. Các ô $(0, 1)$ và $(1, 0)$ không nhận được gì.
:::

Ánh xạ này không đơn ánh cũng không toàn ánh. Không ánh xạ nào khác giúp được: hai vành không đẳng cấu. Trong $\mathbb{Z}/2 \times \mathbb{Z}/2$ mọi phần tử $y$ có $y + y = 0$, trong khi trong $\mathbb{Z}/4$ phần tử $1$ có $1 + 1 = 2 \neq 0$. @exr:rcrt-needs-coprime chỉ ra rằng ánh xạ $R/(I \cap J) \to R/I \times R/J$ là toàn ánh chỉ khi $I + J = R$.

::: pitfall pit:rcrt-same-order (Cùng số phần tử là chưa đủ)
Các vành $\mathbb{Z}/4$ và $\mathbb{Z}/2 \times \mathbb{Z}/2$ đều có bốn phần tử, và chúng không đẳng cấu. Định lý cần các iđêan nguyên tố cùng nhau. Với các số nguyên, $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ đúng khi và chỉ khi $\gcd(m, n) = 1$. Nếu không, ngay cả các nhóm cộng cũng khác nhau, vì $\mathbb{Z}/mn$ là nhóm cyclic còn $\mathbb{Z}/m \times \mathbb{Z}/n$ thì không.
:::

::: check chk:rcrt-theorem
1. Tìm các phần tử $e_1$ và $e_2$ cho các môđun $4$ và $9$, và giải $x \equiv 3 \pmod 4$, $x \equiv 7 \pmod 9$.
2. Dùng các phần tử của @ex:rcrt-x2-minus-1 để tìm đa thức $f$ bậc không quá $1$ với $f(1) = 5$ và $f(-1) = 1$.
3. Chỉ ra rằng $6 \cdot 10 \cdot 15 = 0$ trong $\mathbb{Z}/30$, và giải thích điều đó bằng các iđêan $2\mathbb{Z}$, $3\mathbb{Z}$ và $5\mathbb{Z}$.
:::
