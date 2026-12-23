---
title: "Môđun Verma"
source: content/A9-lie-algebras/11-highest-weight-modules/04-hwm-verma.md
source_hash: "a7923397"
translator: agent
reviewed_by: ""
---

Cho $\lambda \in H^*$. Ta bắt đầu từ một đường thẳng mà trên đó $\mathfrak{b}$ tác động qua $\lambda$, và để phần còn lại của $\mathfrak{g}$ tác động tự do hết mức có thể.

## Cách dựng

Cho $\mathbb{C}_\lambda$ là không gian vectơ $\mathbb{C}$ mà trên đó $h \in H$ tác động như số $\lambda(h)$ và $\mathfrak{n}^+$ tác động bằng $0$. Đây là một môđun trên $\mathfrak{b}$. Hai số giao hoán với nhau, nên điều kiện là mọi móc $[x, y]$ với $x, y \in \mathfrak{b}$ tác động bằng $0$. Theo @lem:hwm-triangular móc này thuộc $\mathfrak{n}^+$, nên điều đó đúng.

Theo @prop:pbw-modules, $\mathbb{C}_\lambda$ là một môđun trái trên $U(\mathfrak{b})$. Theo @cor:pbw-injective, $U(\mathfrak{b})$ là một đại số con của $U(\mathfrak{g})$. Vậy $U(\mathfrak{g})$ là một môđun phải trên $U(\mathfrak{b})$ bằng phép nhân, và là một môđun trái trên chính nó.

::: definition def:hwm-verma (Môđun Verma) {lean="none: Mathlib has no Verma modules"}
Cho $\lambda \in H^*$. Theo định nghĩa, **môđun Verma** với trọng cao nhất $\lambda$ là $\mathfrak{g}$-môđun
$$ M(\lambda) = U(\mathfrak{g}) \otimes_{U(\mathfrak{b})} \mathbb{C}_\lambda, \qquad x(u \otimes z) = xu \otimes z \quad \text{với } x \in \mathfrak{g} . $$ {#eq:hwm-verma}
Ta viết $v_\lambda = 1 \otimes 1$.
:::

Đây là một phép mở rộng vô hướng từ $U(\mathfrak{b})$ lên $U(\mathfrak{g})$. Trong @def:tnsm-extension-of-scalars các vành là giao hoán. Với các vành không giao hoán, @prop:tnsm-bimodule cho tác động của $U(\mathfrak{g})$ lên thừa số bên trái. Trong tích tensor một phần tử $w \in U(\mathfrak{b})$ có thể đổi bên:
$$ uw \otimes 1 = u \otimes w \cdot 1 . $$ {#eq:hwm-change-sides}

## Một cơ sở

Một tích tensor có thể bằng $0$ dù cả hai thừa số khác không. Định lý PBW chứng tỏ rằng điều đó không xảy ra ở đây.

::: proposition prop:hwm-verma-free (Một cơ sở của môđun Verma) {lean="none: Mathlib has no Verma modules and no PBW theorem"}
Cho $\lambda \in H^*$, và cho $y_1, \dots, y_N$ là cơ sở của $\mathfrak{n}^-$ từ @sec:hwm-highest.

1. $U(\mathfrak{g})$ là một $U(\mathfrak{b})$-môđun phải tự do, với các đơn thức có thứ tự $y^a = y_1^{a_1} \cdots y_N^{a_N}$ làm cơ sở.
2. $M(\lambda)$ là một $U(\mathfrak{n}^-)$-môđun tự do hạng $1$ với cơ sở $v_\lambda$. Vậy các vectơ $y^av_\lambda$ là một cơ sở của $M(\lambda)$ trên $\mathbb{C}$.
3. $M(\lambda)$ là một môđun trọng cao nhất với trọng cao nhất $\lambda$, sinh bởi vectơ trọng cao nhất $v_\lambda$.
:::

::: proof
1. Trong cơ sở @eq:hwm-pbw-order của $U(\mathfrak{g})$ mỗi phần tử là một tích $y^aw$, trong đó $w = h_1^{b_1} \cdots x_N^{c_N}$ chạy qua một cơ sở PBW của $U(\mathfrak{b})$. Vậy mọi phần tử của $U(\mathfrak{g})$ là một tổng $\sum_a y^aw_a$ với các $w_a \in U(\mathfrak{b})$ duy nhất, hầu hết bằng $0$. Đây là khẳng định.

2. Theo phần 1, $U(\mathfrak{g}) = \bigoplus_a y^aU(\mathfrak{b})$, và $w \mapsto y^aw$ là một đẳng cấu của các môđun phải $U(\mathfrak{b}) \to y^aU(\mathfrak{b})$. Theo @prop:tnsm-direct-sums và @prop:tnsm-unit,
$$ M(\lambda) \cong \bigoplus_a \bigl(U(\mathfrak{b}) \otimes_{U(\mathfrak{b})} \mathbb{C}_\lambda\bigr) \cong \bigoplus_a \mathbb{C}, $$
trong đó $y^a \otimes 1$ ứng với số $1$ trong hạng tử trực tiếp $a$. Vậy các vectơ $y^a \otimes 1 = y^av_\lambda$ là một cơ sở của $M(\lambda)$. Ánh xạ $U(\mathfrak{n}^-) \to M(\lambda)$, $u \mapsto uv_\lambda$, đưa cơ sở PBW $y^a$ đến cơ sở này, nên nó là song ánh.

3. Theo phần 2 với $a = 0$, $v_\lambda \neq 0$. Với $h \in H$ và $x \in \mathfrak{n}^+$, @eq:hwm-change-sides cho $hv_\lambda = 1 \otimes \lambda(h) = \lambda(h)v_\lambda$ và $xv_\lambda = 1 \otimes 0 = 0$. Ngoài ra $u \otimes z = zuv_\lambda$, nên $v_\lambda$ sinh ra $M(\lambda)$.
:::

Phần 2 nói rằng $M(\lambda)$ có số chiều vô hạn với mọi $\lambda$, kể cả với $\lambda = 0$.

## Tính chất phổ dụng

::: proposition prop:hwm-verma-universal (Các ánh xạ đi ra từ một môđun Verma) {lean="none: Mathlib has no Verma modules"}
Cho $V$ là một $\mathfrak{g}$-môđun, và cho $v \in V_\lambda$ với $\mathfrak{n}^+v = 0$. Có đúng một đồng cấu $\varphi : M(\lambda) \to V$ với $\varphi(v_\lambda) = v$, và ảnh của nó là $U(\mathfrak{g})v$. Vậy mọi môđun trọng cao nhất với trọng cao nhất $\lambda$ đẳng cấu với một thương của $M(\lambda)$.
:::

::: proof
Một đồng cấu thỏa mãn $\varphi(uv_\lambda) = u\varphi(v_\lambda) = uv$. Vậy có không quá một đồng cấu, và ảnh của nó là $U(\mathfrak{g})v$. Với sự tồn tại, hãy xét ánh xạ $U(\mathfrak{g}) \times \mathbb{C}_\lambda \to V$, $(u, z) \mapsto zuv$. Theo giả thiết về $v$, mỗi $w \in \mathfrak{b}$ tác động lên $v$ bằng cùng một số như lên $1 \in \mathbb{C}_\lambda$. Vậy điều này đúng với mỗi $w \in U(\mathfrak{b})$, và $(uw, z)$ và $(u, w \cdot z)$ có cùng ảnh. Theo @thm:tnsm-universal có một ánh xạ cộng tính $\varphi$ với $\varphi(u \otimes z) = zuv$. Nó thỏa mãn $\varphi(u'u \otimes z) = u'\varphi(u \otimes z)$ với $u' \in U(\mathfrak{g})$, nên nó là một đồng cấu. Ngoài ra $\varphi(v_\lambda) = v$.

Nếu $V$ là một môđun trọng cao nhất sinh bởi $v$, thì $\varphi$ là toàn ánh, và $V \cong M(\lambda)/\operatorname{Ker} \varphi$.
:::

Nói riêng, các đồng cấu khác không $M(\mu) \to V$ ứng với các vectơ trọng cao nhất có trọng $\mu$ trong $V$. Ta dùng điều này cho $V = M(\lambda)$ trong @sec:hwm-sl2 và @sec:hwm-limits.

## Phép đếm

Cơ sở $y^av_\lambda$ gồm các vectơ trọng. Để tìm bội của một trọng ta đếm các vectơ số mũ.

::: definition def:hwm-partition-function (Hàm phân hoạch Kostant)
Với $\gamma \in H^*$ gọi $p(\gamma)$ là số các họ $(a_\beta)_{\beta \in \Phi^+}$ các số nguyên $a_\beta \geq 0$ với $\sum_{\beta \in \Phi^+} a_\beta\beta = \gamma$. Hàm $p$ là **hàm phân hoạch Kostant** của $\Phi^+$.
:::

::: lean def:hwm-partition-function
:::

Vậy $p(0) = 1$, do họ các số không, và $p(\gamma) = 0$ nếu $\gamma \notin Q^+$.

::: corollary cor:hwm-verma-dims (Số chiều của các không gian trọng) {lean="none: Mathlib has no Verma modules and no PBW theorem"}
Với mọi $\lambda \in H^*$ và $\gamma \in Q^+$, $\dim M(\lambda)_{\lambda - \gamma} = p(\gamma)$. Trong một môđun trọng cao nhất $V$ với trọng cao nhất $\lambda$, $\dim V_{\lambda - \gamma} \leq p(\gamma)$.
:::

::: proof
Vectơ $y^av_\lambda$ có trọng $\lambda - \gamma$ với $\gamma = \sum_j a_j\beta_j$. Theo @prop:hwm-verma-free các vectơ này là một cơ sở của $M(\lambda)$, và $p(\gamma)$ vectơ trong số đó có trọng $\lambda - \gamma$. Trong $V$ cùng các đơn thức ấy sinh ra không gian, theo @thm:hwm-structure.
:::

::: example ex:hwm-partition-a2 (Hàm phân hoạch của $\mathfrak{sl}_3$)
Các nghiệm dương là $\alpha_1$, $\alpha_2$ và $\alpha_1 + \alpha_2$. Cho $\gamma = a\alpha_1 + b\alpha_2$ với các số nguyên $a, b \geq 0$. Nếu $\alpha_1 + \alpha_2$ xuất hiện $c$ lần, thì $\alpha_1$ xuất hiện $a - c$ lần và $\alpha_2$ xuất hiện $b - c$ lần. Vậy $c$ có thể là $0, 1, \dots, \min(a, b)$, và
$$ p(a\alpha_1 + b\alpha_2) = \min(a, b) + 1 . $$ {#eq:hwm-partition-a2}
Trên đường thẳng phía dưới $\lambda$ với $a = b$ các bội là $1, 2, 3, \dots$ (@fig:hwm-verma-sl3). Chúng tăng không bị chặn.
:::

::: figure fig:hwm-verma-sl3 {fig=a9-hwm-verma-sl3 width=0.85}
Các trọng của một môđun Verma của $\mathfrak{sl}_3$ ở gần trọng cao nhất $\lambda$, cùng các bội của chúng. Các trọng lấp đầy một hình nón có góc $120$ độ tại $\lambda$. Trên đường giữa, $\lambda - k(\alpha_1 + \alpha_2)$ có bội $k + 1$. Từ một điểm của đường giữa, bội giữ nguyên không đổi theo các hướng $-\alpha_1$ và $-\alpha_2$.
:::

Với các đại số khác ta tính $p$ bằng cách thêm từng nghiệm dương một. Cho $p_k$ đếm các họ chỉ dùng $\beta_1, \dots, \beta_k$. Một họ cho $\gamma$ dùng $\beta_k$ không lần nào, hoặc nó là một họ cho $\gamma - \beta_k$ với thêm một $\beta_k$. Vậy
$$ p_k(\gamma) = p_{k-1}(\gamma) + p_k(\gamma - \beta_k), \qquad p_N = p . $$ {#eq:hwm-recursion}

::: algorithm alg:hwm-verma-dims (Các số chiều trong một môđun Verma)
Đầu vào: các nghiệm dương dưới dạng vectơ các hệ số của chúng theo $\alpha_1, \dots, \alpha_\ell$, và một vectơ $m$ gồm các số nguyên $\geq 0$. Đầu ra: $p(\gamma)$ với mọi $\gamma \in Q^+$ có các hệ số không vượt quá các hệ số của $m$.

1. Đặt $p(0) = 1$ và $p(\gamma) = 0$ với các $\gamma$ khác trong hộp.
2. Với mỗi nghiệm dương $\beta$ đi qua hộp theo thứ tự từ điển. Nếu $\gamma - \beta$ không có hệ số âm, cộng $p(\gamma - \beta)$ vào $p(\gamma)$.
3. Trả về bảng $p$.
:::

Trong bước 2, $\gamma - \beta$ đứng trước $\gamma$. Vậy phần tử của nó đã có giá trị mới, đúng như @eq:hwm-recursion đòi hỏi. Trong đoạn mã `box` là danh sách các vectơ theo thứ tự từ điển, và `sub` trả về hiệu cùng với việc các phần tử của nó có $\geq 0$ hay không.

```go file=examples/A9/weights/weights.go region=vermadims
p, box := newTable(m)
p.values[0].SetInt64(1) // the family of zeros
for _, beta := range positive {
    for k, g := range box {
        if d, ok := sub(g, beta); ok { // one more copy of beta
            p.values[k].Add(p.values[k], p.At(d...))
        }
    }
}
return p
```

Với $B_2$ cho $\alpha_1$ là nghiệm đơn dài và $\alpha_2$ là nghiệm đơn ngắn. Các nghiệm dương là $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$ và $\alpha_1 + 2\alpha_2$. Thuật toán cho các giá trị của $p(a\alpha_1 + b\alpha_2)$ trong bảng.

| | $b = 0$ | $b = 1$ | $b = 2$ | $b = 3$ | $b = 4$ | $b = 5$ |
|---|---|---|---|---|---|---|
| $a = 0$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $a = 1$ | $1$ | $2$ | $3$ | $3$ | $3$ | $3$ |
| $a = 2$ | $1$ | $2$ | $4$ | $5$ | $6$ | $6$ |

## Các thương bất khả quy

Theo @thm:hwm-structure, $M(\lambda)$ có một môđun con tối đại $N(\lambda)$. Ta viết
$$ L(\lambda) = M(\lambda)/N(\lambda) . $$ {#eq:hwm-irreducible}

::: theorem thm:hwm-classification (Các môđun trọng cao nhất bất khả quy) {lean="none: Mathlib has no Verma modules and no irreducible highest weight modules"}
1. Với mọi $\lambda \in H^*$, $L(\lambda)$ là một môđun trọng cao nhất bất khả quy với trọng cao nhất $\lambda$.
2. Mọi môđun trọng cao nhất bất khả quy với trọng cao nhất $\lambda$ đẳng cấu với $L(\lambda)$.
3. Nếu $L(\lambda) \cong L(\mu)$, thì $\lambda = \mu$.
:::

::: proof
1. $N(\lambda)$ là một môđun con tối đại, nên $L(\lambda)$ bất khả quy. Nó sinh bởi ảnh $\overline{v}$ của $v_\lambda$. Ảnh này khác $0$, vì $v_\lambda \notin N(\lambda)$. Nó có trọng $\lambda$, và $\mathfrak{n}^+$ triệt tiêu nó.

2. Cho $V$ là một môđun như vậy. Theo @prop:hwm-verma-universal, $V \cong M(\lambda)/K$ với một môđun con $K$, và $K$ tối đại vì $V$ bất khả quy. Theo @thm:hwm-structure, $K = N(\lambda)$.

3. Cho $\psi : L(\lambda) \to L(\mu)$ là một đẳng cấu. Khi đó $\lambda$ là một trọng của $L(\mu)$, nên $\lambda \leq \mu$ theo @thm:hwm-structure. Với $\psi^{-1}$ ta được $\mu \leq \lambda$. Vậy $\lambda = \mu$.
:::

Điều này trả lời câu hỏi thứ nhất của @sec:hwm-opening cho các môđun trọng cao nhất: trọng cao nhất cố định môđun bất khả quy. Với $\mathfrak{sl}_2$ ta có thể mô tả $N(\lambda)$ đầy đủ.

::: check chk:hwm-verma
1. Với $\mathfrak{sl}_3$ tính $\dim M(\lambda)_{\lambda - \gamma}$ cho $\gamma = 4\alpha_1 + 2\alpha_2$, và liệt kê các đơn thức $y^av_\lambda$ cho $\gamma = \alpha_1 + \alpha_2$.
2. $L(0)$ là gì? $N(0)$ có những trọng nào?
:::
