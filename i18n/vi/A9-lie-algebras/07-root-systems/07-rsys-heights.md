---
title: "Nghiệm dương và chiều cao"
source: content/A9-lie-algebras/07-root-systems/07-rsys-heights.md
source_hash: "5e4bb852"
translator: agent
reviewed_by: ""
---

Cố định một cơ sở nghiệm $\Delta$ của $\Phi$ với các nghiệm dương $\Phi^+$. Bây giờ ta đi theo chiều ngược lại và dựng mọi nghiệm từ $\Delta$.

## Mỗi lần một nghiệm đơn

::: proposition prop:rsys-add-simple (Nghiệm dương từ các nghiệm đơn)
Cho $\beta \in \Phi^+$.

1. Nếu $\beta \notin \Delta$, thì có $\alpha \in \Delta$ với $(\beta, \alpha) > 0$. Với mỗi $\alpha$ như vậy, cả $\beta - \alpha$ và $s_\alpha(\beta)$ là các nghiệm dương.
2. Có các nghiệm đơn $\alpha_{i_1}, \dots, \alpha_{i_k}$, cho phép lặp lại, sao cho $\beta = \alpha_{i_1} + \dots + \alpha_{i_k}$ và mọi tổng riêng $\alpha_{i_1} + \dots + \alpha_{i_j}$ với $1 \leq j \leq k$ là một nghiệm.
3. Có các nghiệm đơn $\alpha, \alpha'_1, \dots, \alpha'_p$ với $p \geq 0$ và $\beta = s_{\alpha'_1} \cdots s_{\alpha'_p}(\alpha)$.
:::

::: proof
Viết $\beta = \sum_{\alpha \in \Delta} k_\alpha\alpha$ với các số nguyên $k_\alpha \geq 0$.

1. Ta có $0 < (\beta, \beta) = \sum k_\alpha(\beta, \alpha)$. Vậy một $\alpha \in \Delta$ nào đó có $(\beta, \alpha) > 0$. Cho $\alpha$ là một nghiệm đơn như vậy. Vì $\beta$ dương và không đơn, $\beta \neq \pm\alpha$. Theo @cor:rsys-difference, $\beta - \alpha$ là một nghiệm, và $s_\alpha(\beta) = \beta - \langle\beta, \alpha\rangle\alpha$ là một nghiệm theo (R3). Theo (R2), $\beta$ không phải là một bội của $\alpha$. Vậy có $\alpha' \in \Delta$ với $\alpha' \neq \alpha$ và $k_{\alpha'} > 0$. Trong cả hai nghiệm hệ số của $\alpha'$ vẫn là $k_{\alpha'} > 0$. Theo (B2) chúng là nghiệm dương.

2. Ta quy nạp theo số nguyên $n = \sum k_\alpha \geq 1$. Nếu $\beta \in \Delta$, tổng có một số hạng. Điều này bao gồm trường hợp $n = 1$. Nếu không thì phần 1 cho một nghiệm dương $\beta - \alpha$ có tổng các hệ số là $n - 1$. Theo giả thiết quy nạp nó là một tổng của các nghiệm đơn với mọi tổng riêng thuộc $\Phi$. Ta thêm $\alpha$ làm số hạng cuối.

3. Ta dùng cùng phép quy nạp đó. Nếu $\beta \in \Delta$, lấy $p = 0$. Nếu không thì chọn $\alpha$ như trong phần 1. Nghiệm dương $s_\alpha(\beta)$ có tổng các hệ số nhỏ hơn, vì $\langle\beta, \alpha\rangle > 0$. Theo giả thiết quy nạp nó là $s_{\alpha'_1} \cdots s_{\alpha'_p}(\alpha'')$ với các nghiệm đơn. Áp dụng $s_\alpha$ vào cả hai vế.
:::

::: lean prop:rsys-add-simple
:::

Phần 1 cần (R2) hai lần: cho hiệu và cho hệ số dương thứ hai.

Theo phần 3 các nghiệm đơn và các phép phản xạ của chúng xác định $\Phi$. Một nghiệm âm cũng đạt được, vì $-\beta = s_{\alpha'_1} \cdots s_{\alpha'_p}s_\alpha(\alpha)$. Vậy ta có thể tính $\Phi$ từ $\Delta$.

::: algorithm alg:rsys-closure (Một hệ nghiệm từ các nghiệm đơn của nó)
Đầu vào: một cơ sở nghiệm $\Delta$ của một hệ nghiệm $\Phi$. Đầu ra: $\Phi$.

1. Đặt các nghiệm đơn vào một danh sách.
2. Với mỗi $\beta$ trong danh sách và mỗi $\alpha \in \Delta$ tính $s_\alpha(\beta)$. Thêm nó vào cuối danh sách nếu nó mới.
3. Dừng khi mọi phần tử của danh sách đã được xử lý, và trả về danh sách.
:::

Mọi vectơ trong danh sách là nghiệm, theo (R3), nên danh sách hữu hạn và thuật toán dừng. Danh sách cuối cùng chứa $\Delta$ và được bảo toàn bởi mỗi $s_\alpha$ với $\alpha \in \Delta$. Vậy theo phần 3 nó chứa mọi nghiệm dương, và cả các nghiệm âm.

```go file=examples/A9/rootsys/rootsys.go region=closure
for i := 0; i < len(roots); i++ {
    for _, a := range simple {
        r := Reflect(roots[i], a) // s_a applied to the root
        if !found[r.key()] {
            found[r.key()] = true
            roots = append(roots, r)
        }
    }
}
```

## Chiều cao

::: definition def:rsys-height (Chiều cao)
Cho $\beta = \sum_{\alpha \in \Delta} k_\alpha\alpha$ là một nghiệm. Đại lượng **chiều cao của nghiệm** $\beta$ đối với $\Delta$ là $\operatorname{ht}(\beta) = \sum_{\alpha \in \Delta} k_\alpha$.
:::

::: lean def:rsys-height
:::

Chiều cao là một số nguyên khác không. Nó dương khi và chỉ khi nghiệm dương. Các nghiệm đơn có chiều cao $1$, và không nghiệm nào khác có chiều cao này: một nghiệm dương có tổng các hệ số là $1$ là nghiệm đơn. Theo phần 2 của @prop:rsys-add-simple, một nghiệm có chiều cao $k$ có được từ một nghiệm có chiều cao $k - 1$ bằng cách cộng một nghiệm đơn. Vậy mỗi chiều cao từ $1$ đến chiều cao lớn nhất đều xuất hiện.

::: definition def:rsys-root-lattice (Dàn nghiệm)
Ta gọi **dàn nghiệm** $Q$ của $\Phi$ là tập mọi tổng $\sum_{\beta \in \Phi} n_\beta\beta$ với các số nguyên $n_\beta$.
:::

::: lean def:rsys-root-lattice
:::

Nó là một nhóm con của $E$. Theo (B2) mọi phần tử của $Q$ là một tổ hợp của $\Delta$ với hệ số nguyên, và theo (B1) các hệ số này là duy nhất. Vậy $Q$ gồm các điểm nguyên trong các tọa độ của một cơ sở nghiệm bất kỳ. Chiều cao mở rộng thành một đồng cấu $Q \to \mathbb{Z}$. Với $\mu \in Q$ và $\alpha \in \Phi$ ta có $\langle\mu, \alpha\rangle \in \mathbb{Z}$, vì nó tuyến tính theo $\mu$. Vậy $s_\alpha(Q) = Q$. Với một đại số Lie, $Q$ chứa các trọng của môđun phụ hợp.

## Các nghiệm dương của $G_2$

Trước hết ta chứng tỏ rằng các nghiệm $\alpha_1$ và $\alpha_2$ của @ex:rsys-g2-coordinates lập thành một cơ sở nghiệm. Lấy $\gamma = \tfrac13(-1, -4, 5)$.

| $\beta$ | $\alpha_1$ | $\alpha_2$ | $-\varepsilon_1 + \varepsilon_3$ | $-\varepsilon_2 + \varepsilon_3$ | $\varepsilon_1 - 2\varepsilon_2 + \varepsilon_3$ | $-\varepsilon_1 - \varepsilon_2 + 2\varepsilon_3$ |
| --- | --- | --- | --- | --- | --- | --- |
| $(\beta, \gamma)$ | $1$ | $1$ | $2$ | $3$ | $4$ | $5$ |

Mọi giá trị là số nguyên dương, nên một tổng của hai nghiệm dương có giá trị ít nhất là $2$. Vậy cả $\alpha_1$ lẫn $\alpha_2$ đều không phải là một tổng như vậy, và cả hai thuộc $\Delta(\gamma)$. Cơ sở nghiệm này có hai phần tử, nên nó là $\{\alpha_1, \alpha_2\}$. Vì $(\alpha_1, \gamma) = (\alpha_2, \gamma) = 1$, các giá trị là các chiều cao.

::: example ex:rsys-g2-positive (Mọi nghiệm dương của $G_2$ từ hai số nguyên)
Cho $\alpha_1$ và $\alpha_2$ là các nghiệm đơn với $\langle\alpha_1, \alpha_2\rangle = -1$ và $\langle\alpha_2, \alpha_1\rangle = -3$, như trong @ex:rsys-g2-coordinates. Theo phần 2 của @prop:rsys-add-simple ta tìm được các nghiệm có chiều cao $k + 1$ khi cộng $\alpha_1$ và $\alpha_2$ vào các nghiệm có chiều cao $k$. Với một nghiệm $\beta \neq \alpha_i$ có chiều cao $k$, cho $r$ và $q$ là các số của dây của nó dọc theo $\alpha_i$. Ta biết $r$ từ các chiều cao nhỏ hơn, và $q = r - \langle\beta, \alpha_i\rangle$ theo @prop:rsys-strings. Vậy $\beta + \alpha_i$ là một nghiệm khi và chỉ khi $r > \langle\beta, \alpha_i\rangle$.

| $\beta$ | Chiều cao | $r$, $\langle\beta, \alpha_1\rangle$ | $\beta + \alpha_1$ | $r$, $\langle\beta, \alpha_2\rangle$ | $\beta + \alpha_2$ |
| --- | --- | --- | --- | --- | --- |
| $\alpha_1$ | $1$ | | không, theo (R2) | $0$, $-1$ | nghiệm |
| $\alpha_2$ | $1$ | $0$, $-3$ | nghiệm | | không, theo (R2) |
| $\alpha_1 + \alpha_2$ | $2$ | $1$, $-1$ | nghiệm | $1$, $1$ | không |
| $2\alpha_1 + \alpha_2$ | $3$ | $2$, $1$ | nghiệm | $0$, $0$ | không |
| $3\alpha_1 + \alpha_2$ | $4$ | $3$, $3$ | không | $0$, $-1$ | nghiệm |
| $3\alpha_1 + 2\alpha_2$ | $5$ | $0$, $0$ | không | $1$, $1$ | không |

Không có nghiệm nào có chiều cao $6$, nên không có chiều cao nào lớn hơn. Sáu nghiệm dương có các chiều cao $1, 1, 2, 3, 4, 5$, và cùng với các nghiệm đối của chúng ta được mười hai nghiệm.
:::

Phép tính chỉ dùng hai số nguyên. Các bước đó cũng dùng được cho mọi hệ nghiệm. Vậy các số nguyên $\langle\alpha_i, \alpha_j\rangle$ của một cơ sở nghiệm xác định mọi nghiệm như các tổ hợp của các nghiệm đơn. Chương 9 gom các số nguyên này vào một ma trận và phân loại các hệ nghiệm bằng ma trận đó.

## Thứ tự của các nghiệm dương

Với $\beta, \beta' \in \Phi^+$ ta viết $\beta \preceq \beta'$ nếu ta có thể đi đến $\beta'$ từ $\beta$ bằng cách cộng các nghiệm đơn, mỗi lần một nghiệm, với một nghiệm ở mỗi bước. Số bước được phép bằng không. Đây là một [[partial-order|thứ tự bộ phận]] trên $\Phi^+$. Nó phản xạ và bắc cầu theo định nghĩa, và nó phản đối xứng vì mỗi bước làm chiều cao tăng thêm $1$. Vì cùng lý do đó $\beta'$ phủ $\beta$ khi và chỉ khi $\beta' - \beta \in \Delta$. Vậy biểu đồ Hasse (@def:hasse-diagram) có các chiều cao làm các tầng, và phần 2 của @prop:rsys-add-simple nói rằng mọi nghiệm nằm trên một nghiệm đơn. @fig:rsys-heights-g2 vẽ biểu đồ này cho $G_2$.

::: figure fig:rsys-heights-g2 {fig=a9-rsys-heights-g2 width=0.5}
Biểu đồ Hasse của các nghiệm dương của $G_2$, với chiều cao ở bên trái. Mỗi đường được ghi nghiệm đơn được cộng vào.
:::

::: check chk:rsys-heights
1. Tìm các nghiệm dương của $A_2$ và $B_2$ cùng các chiều cao của chúng.
2. Hệ nghiệm của $\mathfrak{sl}_{n+1}$ có cơ sở nghiệm $\alpha_i = \varepsilon_i - \varepsilon_{i+1}$ (Mục 7.9 chứng minh điều này). Chiều cao của $\varepsilon_i - \varepsilon_j$ với $i < j$ là bao nhiêu?
3. $2\alpha_1 + 2\alpha_2$ có thuộc dàn nghiệm của $G_2$ không? Nó có là một nghiệm không?
:::
