---
title: "Cơ sở nghiệm"
source: content/A9-lie-algebras/07-root-systems/05-rsys-bases.md
source_hash: "4fa4242f"
translator: agent
reviewed_by: ""
---

Một hệ nghiệm hạng $\ell$ có nhiều hơn $\ell$ nghiệm rất nhiều. Ta tìm $\ell$ nghiệm trong số đó sinh ra các nghiệm còn lại với hệ số nguyên.

## Các định nghĩa

::: definition def:rsys-base (Cơ sở nghiệm và nghiệm đơn)
Cho $\Phi$ là một hệ nghiệm trong $E$. Một tập con $\Delta \subseteq \Phi$ là một **cơ sở của hệ nghiệm** $\Phi$, gọi ngắn là một cơ sở nghiệm, nếu nó có hai tính chất sau.

- (B1) $\Delta$ là một cơ sở của không gian vectơ $E$.
- (B2) Mọi nghiệm là một tổ hợp $\beta = \sum_{\alpha \in \Delta} k_\alpha\alpha$ với các số nguyên $k_\alpha$ đều $\geq 0$ hoặc đều $\leq 0$.

Các phần tử của $\Delta$ là các **nghiệm đơn** của cơ sở nghiệm này.
:::

::: lean def:rsys-base
:::

Theo (B1) các hệ số $k_\alpha$ là duy nhất, và $\Delta$ có $\ell$ phần tử, trong đó $\ell$ là hạng. Một cơ sở nghiệm không giống một cơ sở của không gian vectơ: (B2) đòi hỏi nhiều hơn. Trong $A_2$ các nghiệm $\alpha$ và $\alpha + \beta$ của @fig:rsys-a2 là một cơ sở của mặt phẳng. Nhưng $\beta = (\alpha + \beta) - \alpha$ có các hệ số mang cả hai dấu.

::: definition def:rsys-positive (Nghiệm dương và nghiệm âm)
Cho $\Delta$ là một cơ sở nghiệm của $\Phi$. Một nghiệm là một **nghiệm dương** đối với $\Delta$ nếu các hệ số $k_\alpha$ của nó đều $\geq 0$. Nó là một nghiệm âm nếu chúng đều $\leq 0$. Ta viết $\Phi^+$ và $\Phi^-$ cho hai tập này.
:::

::: lean def:rsys-positive
:::

Vì $0 \notin \Phi$, không nghiệm nào nằm trong cả hai tập. Vậy $\Phi$ là hợp rời của $\Phi^+$ và $\Phi^- = -\Phi^+$, và mỗi tập có một nửa số nghiệm.

## Một vectơ không nằm trên gương

Làm sao tìm được một cơ sở nghiệm? Ý tưởng là chọn một hướng. Ta gọi $\gamma \in E$ là chính quy nếu $(\gamma, \alpha) \neq 0$ với mọi $\alpha \in \Phi$. Với một $\gamma$ chính quy đặt
$$ \Phi^+(\gamma) = \{\beta \in \Phi : (\beta, \gamma) > 0\} . $$ {#eq:rsys-half}
Khi đó $\Phi$ là hợp rời của $\Phi^+(\gamma)$ và $-\Phi^+(\gamma)$ (@fig:rsys-regular-vector). Các vectơ chính quy tồn tại. Với một cơ sở trực chuẩn $u_1, \dots, u_\ell$ của $E$ và $t \in \mathbb{R}$ cho $\gamma(t) = u_1 + tu_2 + \dots + t^{\ell - 1}u_\ell$. Với mỗi nghiệm $\alpha$, $(\gamma(t), \alpha)$ là một đa thức theo $t$ khác đa thức $0$, vì $\alpha$ có một tọa độ khác không. Vậy nó có hữu hạn không điểm. Mọi giá trị của $t$ nằm ngoài một tập hữu hạn cho một vectơ chính quy.

::: figure fig:rsys-regular-vector {fig=a9-rsys-regular-vector width=0.55}
Một vectơ chính quy $\gamma$ trong hình của $A_2$. Các đường nét đứt là các gương, và $\gamma$ không nằm trên gương nào. Nửa mặt phẳng tô đậm chứa các vectơ $v$ có $(v, \gamma) > 0$, và ba nghiệm trong đó là $\Phi^+(\gamma)$.
:::

Một số phần tử của $\Phi^+(\gamma)$ là tổng của các phần tử khác. Ta gọi $\beta \in \Phi^+(\gamma)$ là phân tích được nếu $\beta = \beta_1 + \beta_2$ với $\beta_1, \beta_2 \in \Phi^+(\gamma)$, và không phân tích được trong trường hợp ngược lại. Cho $\Delta(\gamma)$ là tập các phần tử không phân tích được. Trong @fig:rsys-regular-vector đó là hai nghiệm ngoài cùng của nửa mặt phẳng.

## Góc tù

::: lemma lem:rsys-obtuse (Các nghiệm đơn tạo góc tù hoặc góc vuông)
Cho $\alpha \neq \beta$ là hai phần tử của một cơ sở nghiệm của $\Phi$, hoặc hai phần tử của $\Delta(\gamma)$ với một vectơ chính quy $\gamma$. Khi đó $(\alpha, \beta) \leq 0$.
:::

::: proof
Trong cả hai trường hợp $\alpha \neq -\beta$. Giả sử $(\alpha, \beta) > 0$. Theo @cor:rsys-difference, $\alpha - \beta$ là một nghiệm. Trong một cơ sở nghiệm điều này mâu thuẫn với (B2), vì các hệ số $1$ và $-1$ có dấu khác nhau. Bây giờ cho $\alpha, \beta \in \Delta(\gamma)$. Một trong các nghiệm $\alpha - \beta$ và $\beta - \alpha$ thuộc $\Phi^+(\gamma)$. Nếu đó là $\alpha - \beta$, thì $\alpha = (\alpha - \beta) + \beta$ phân tích được. Nếu đó là $\beta - \alpha$, thì $\beta = (\beta - \alpha) + \alpha$ phân tích được. Cả hai đều là mâu thuẫn.
:::

::: lean lem:rsys-obtuse
:::

Các vectơ nằm trong một nửa không gian mở và không tạo góc nhọn nào thì độc lập. Đây là một sự kiện của hình học euclid, và nó không cần tiên đề nào của hệ nghiệm.

::: lemma lem:rsys-independent (Các vectơ tạo góc tù trong một nửa không gian) {lean="none: a lemma on obtuse vectors in a Euclidean space; Mathlib does not state it"}
Cho $\gamma \in E$, và cho $S \subseteq E$ là một tập hữu hạn với $(\alpha, \gamma) > 0$ với mọi $\alpha \in S$ và $(\alpha, \beta) \leq 0$ với mọi $\alpha \neq \beta$ trong $S$. Khi đó $S$ độc lập tuyến tính.
:::

::: proof
Cho $\sum_{\alpha \in S} c_\alpha\alpha = 0$ với các $c_\alpha$ thực. Cho $P$ là tập các $\alpha$ có $c_\alpha > 0$, và $M$ là tập các $\alpha$ có $c_\alpha < 0$. Đặt
$$ v = \sum_{\alpha \in P} c_\alpha\alpha = \sum_{\beta \in M} (-c_\beta)\beta . $$
Khi đó $(v, v) = \sum_{\alpha \in P}\sum_{\beta \in M} c_\alpha(-c_\beta)(\alpha, \beta) \leq 0$, vì $P$ và $M$ không có phần tử chung. Vậy $v = 0$. Khi đó $0 = (v, \gamma) = \sum_{\alpha \in P} c_\alpha(\alpha, \gamma)$, và mỗi số hạng của tổng này là dương. Vậy $P$ rỗng. Theo cùng một cách $M$ rỗng, và mọi $c_\alpha$ là $0$.
:::

## Cơ sở nghiệm tồn tại

::: theorem thm:rsys-base-exists (Cơ sở nghiệm từ các vectơ chính quy) {lean="none: thư viện này chỉ có sự tồn tại của một cơ sở, chưa có việc các cơ sở là các tập Δ(γ) của các vectơ chính quy γ"}
Cho $\Phi$ là một hệ nghiệm trong $E$.

1. Nếu $\gamma \in E$ chính quy, thì $\Delta(\gamma)$ là một cơ sở nghiệm của $\Phi$, và tập các nghiệm dương của nó là $\Phi^+(\gamma)$.
2. Mọi cơ sở nghiệm của $\Phi$ là $\Delta(\gamma)$ với một $\gamma$ chính quy nào đó.

Đặc biệt $\Phi$ có một cơ sở nghiệm.
:::

::: proof
1. *Mọi $\beta \in \Phi^+(\gamma)$ là một tổng của các phần tử của $\Delta(\gamma)$, cho phép lặp lại.* Giả sử điều này sai. Trong các phần tử của $\Phi^+(\gamma)$ không có tính chất này, chọn $\beta$ có $(\beta, \gamma)$ nhỏ nhất. Khi đó $\beta \notin \Delta(\gamma)$, nên $\beta = \beta_1 + \beta_2$ với $\beta_1, \beta_2 \in \Phi^+(\gamma)$. Các số $(\beta_1, \gamma)$ và $(\beta_2, \gamma)$ dương và có tổng $(\beta, \gamma)$, nên cả hai nhỏ hơn $(\beta, \gamma)$. Theo cách chọn $\beta$, cả $\beta_1$ và $\beta_2$ là tổng của các phần tử của $\Delta(\gamma)$, và $\beta$ cũng vậy. Đây là một mâu thuẫn.

*$\Delta(\gamma)$ là một cơ sở nghiệm.* Theo @lem:rsys-obtuse và @lem:rsys-independent, $\Delta(\gamma)$ độc lập tuyến tính. Mọi nghiệm thuộc $\Phi^+(\gamma)$ hoặc thuộc $-\Phi^+(\gamma)$. Vậy theo bước thứ nhất nó là một tổ hợp của $\Delta(\gamma)$ với các hệ số nguyên đều $\geq 0$ hoặc đều $\leq 0$. Đây là (B2). Theo (R1) các nghiệm sinh ra $E$, nên $\Delta(\gamma)$ sinh ra $E$, và (B1) đúng. Các phần tử của $\Phi^+(\gamma)$ dương đối với $\Delta(\gamma)$, và các phần tử của $-\Phi^+(\gamma)$ âm. Vậy $\Phi^+(\gamma)$ là tập các nghiệm dương.

2. Cho $\Delta$ là một cơ sở nghiệm với các nghiệm dương $\Phi^+$. Vì $\Delta$ là một cơ sở của $E$, ánh xạ tuyến tính $E \to \mathbb{R}^\ell$, $v \mapsto ((v, \alpha))_{\alpha \in \Delta}$, là đơn ánh: một vectơ trực giao với một cơ sở là $0$. Các số chiều bằng nhau, nên nó là song ánh. Vậy có $\gamma \in E$ với $(\gamma, \alpha) = 1$ với mọi $\alpha \in \Delta$. Với một nghiệm $\beta = \sum k_\alpha\alpha$ ta được $(\beta, \gamma) = \sum k_\alpha$. Đây là một số nguyên dương nếu $\beta \in \Phi^+$ và một số nguyên âm nếu $\beta \in \Phi^-$. Vậy $\gamma$ chính quy, và $\Phi^+(\gamma) = \Phi^+$.

Cho $\alpha \in \Delta$. Nếu $\alpha = \beta_1 + \beta_2$ với $\beta_1, \beta_2 \in \Phi^+(\gamma)$, thì $1 = (\alpha, \gamma) = (\beta_1, \gamma) + (\beta_2, \gamma) \geq 2$, mâu thuẫn. Vậy $\alpha \in \Delta(\gamma)$, và $\Delta \subseteq \Delta(\gamma)$. Theo phần 1 cả hai tập là cơ sở nghiệm của $\Phi$, nên cả hai có $\ell$ phần tử. Vậy $\Delta = \Delta(\gamma)$.
:::

Chứng minh dùng (R4) trong @lem:rsys-obtuse, nơi hiệu của hai nghiệm phải là một nghiệm. (R2) tham gia ở cùng chỗ đó, qua @prop:rsys-pairs. (R3) tham gia hai lần: nó cho $-\alpha \in \Phi$, và nó được dùng trong chứng minh của @cor:rsys-difference. Điều kiện sinh trong (R1) cho (B1).

Phần 2 có một hệ quả có ích. Một cơ sở nghiệm $\Delta$ gồm các nghiệm dương không phải là tổng của hai nghiệm dương. Vậy $\Phi^+$ xác định $\Delta$, và $\Delta$ xác định $\Phi^+$ theo định nghĩa.

## Tính một cơ sở nghiệm

::: algorithm alg:rsys-positive (Các nghiệm dương của một vectơ chính quy)
Đầu vào: các nghiệm, và một vectơ $\gamma$. Đầu ra: $\Phi^+(\gamma)$, hoặc thông báo rằng $\gamma$ không chính quy.

1. Với mỗi nghiệm $\beta$ tính $(\beta, \gamma)$. Nếu số này là $0$, dừng lại với thông báo đó.
2. Trả về các nghiệm có $(\beta, \gamma) > 0$.
:::

::: algorithm alg:rsys-simple (Các nghiệm đơn)
Đầu vào: tập $\Phi^+(\gamma)$. Đầu ra: cơ sở nghiệm $\Delta(\gamma)$.

1. Lập mọi tổng $\beta_1 + \beta_2$ của hai phần tử của $\Phi^+(\gamma)$.
2. Trả về các phần tử của $\Phi^+(\gamma)$ không nằm trong các tổng này.
:::

Thuật toán thứ hai là định nghĩa của $\Delta(\gamma)$, và @thm:rsys-base-exists nói rằng kết quả là một cơ sở nghiệm. Trong đoạn mã, `pos` chứa các nghiệm dương.

```go file=examples/A9/rootsys/rootsys.go region=simple
sum := map[string]bool{}
for _, a := range pos {
    for _, b := range pos {
        sum[a.plus(b, one).key()] = true
    }
}
for _, b := range pos {
    if !sum[b.key()] {
        simple = append(simple, b)
    }
}
```

::: example ex:rsys-b2-base (Một cơ sở nghiệm của $B_2$)
Lấy $\gamma = (2, 1)$ và các nghiệm $\pm\varepsilon_1$, $\pm\varepsilon_2$, $\pm\varepsilon_1 \pm \varepsilon_2$. Các nghiệm dương là $\varepsilon_1$, $\varepsilon_2$, $\varepsilon_1 + \varepsilon_2$ và $\varepsilon_1 - \varepsilon_2$, với các giá trị $2, 1, 3, 1$. Ở đây $\varepsilon_1 = (\varepsilon_1 - \varepsilon_2) + \varepsilon_2$ và $\varepsilon_1 + \varepsilon_2$ là các tổng. Vậy cơ sở nghiệm là $\alpha_1 = \varepsilon_1 - \varepsilon_2$, $\alpha_2 = \varepsilon_2$, với góc $135^\circ$. Các nghiệm dương là $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$ và $\alpha_1 + 2\alpha_2$.
:::

::: example ex:rsys-g2-base (Một cơ sở nghiệm của $G_2$)
Lấy mười hai nghiệm của @ex:rsys-g2-coordinates và $\gamma = (4, -1, -3)$. Không nghiệm nào trực giao với $\gamma$, nên $\gamma$ chính quy. Bảng liệt kê các nghiệm dương theo các giá trị của chúng.

| $(\beta, \gamma)$ | $\beta$ | Tổng của hai nghiệm dương |
| --- | --- | --- |
| $2$ | $a = \varepsilon_2 - \varepsilon_3$ | không |
| $3$ | $b = \varepsilon_1 - 2\varepsilon_2 + \varepsilon_3$ | không |
| $5$ | $\varepsilon_1 - \varepsilon_2$ | $a + b$ |
| $7$ | $\varepsilon_1 - \varepsilon_3$ | $(a + b) + a$ |
| $9$ | $\varepsilon_1 + \varepsilon_2 - 2\varepsilon_3$ | $(2a + b) + a$ |
| $12$ | $2\varepsilon_1 - \varepsilon_2 - \varepsilon_3$ | $(3a + b) + b$ |

Giá trị nhỏ nhất là $2$, nên một tổng có giá trị ít nhất là $4$, và $a$ và $b$ không phải là tổng. Bốn nghiệm còn lại là tổng, nên cơ sở nghiệm là $\{a, b\}$, với $a$ ngắn và $b$ dài.
:::

::: check chk:rsys-bases
1. Trong $A_2$, với các nghiệm của @fig:rsys-a2, liệt kê mọi cơ sở nghiệm chứa $\alpha$.
2. $\gamma = (1, 1)$ có chính quy đối với $B_2$ không? Nó có chính quy đối với $A_1 \times A_1$ với các nghiệm $\pm\varepsilon_1$, $\pm\varepsilon_2$ không?
3. Cho $\Delta$ là một cơ sở nghiệm của $\Phi$. Chứng tỏ rằng $-\Delta$ là một cơ sở nghiệm, và tìm các nghiệm dương của nó.
:::
