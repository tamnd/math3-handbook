---
title: Đại số ngoài
source: content/A2-advanced-linear-algebra/12-exterior-algebra/04-wedge-algebra.md
source_hash: "6fed040f"
translator: agent
reviewed_by: ""
---

Cho đến giờ ta đã lấy tích ngoài của các vectơ. Một $k$-vectơ và một $l$-vectơ cũng có thể nhân ngoài với nhau, và kết quả là một $(k + l)$-vectơ. Với tích này, các lũy thừa ngoài ở mọi bậc lập thành một đại số.

::: proposition prop:wedge-product-exists (Tích ngoài của một $k$-vectơ và một $l$-vectơ) {lean="none: Mathlib có ánh xạ tích ngoài của các lũy thừa ngoài, nhưng thư viện này chưa phát biểu tính duy nhất của nó cho lũy thừa ngoài của sách"}
Cho $k, l \ge 0$. Có đúng một ánh xạ song tuyến tính $\Lambda^k V \times \Lambda^l V \to \Lambda^{k+l} V$, viết là $(\alpha, \beta) \mapsto \alpha \wedge \beta$, với
$$ (v_1 \wedge \dots \wedge v_k) \wedge (w_1 \wedge \dots \wedge w_l) = v_1 \wedge \dots \wedge v_k \wedge w_1 \wedge \dots \wedge w_l $$
với mọi $v_1, \dots, v_k, w_1, \dots, w_l \in V$. Khi $k = 0$ hoặc $l = 0$, nó là phép nhân với một vô hướng.
:::

::: proof
Với $w_1, \dots, w_l$ cố định, ánh xạ $(v_1, \dots, v_k) \mapsto v_1 \wedge \dots \wedge v_k \wedge w_1 \wedge \dots \wedge w_l$ là $k$-tuyến tính và thay phiên, nên @def:wedge-exterior-power cho một ánh xạ tuyến tính $L_w$ trên $\Lambda^k V$. Với $\alpha$ cố định, ánh xạ $(w_1, \dots, w_l) \mapsto L_w(\alpha)$ là $l$-tuyến tính và thay phiên, và tính chất phổ dụng cho một ánh xạ tuyến tính $M_\alpha$ trên $\Lambda^l V$. Đặt $\alpha \wedge \beta = M_\alpha(\beta)$. Ánh xạ này là duy nhất vì các tích ngoài sinh ra $\Lambda^k V$ và $\Lambda^l V$.
:::

::: definition def:wedge-exterior-product (Tích ngoài) {lean="none: định nghĩa là ánh xạ của mệnh đề về tích ngoài của một k-vectơ và một l-vectơ, mà thư viện này chưa phát biểu"}
Ánh xạ của @prop:wedge-product-exists là **tích ngoài**, hay tích nêm, của một $k$-vectơ và một $l$-vectơ.
:::

::: proposition prop:wedge-product-rules (Các quy tắc của tích ngoài) {lean="none: phát biểu dùng tích ngoài của một k-vectơ và một l-vectơ, mà thư viện này chưa phát biểu"}
Cho $\alpha \in \Lambda^k V$, $\beta \in \Lambda^l V$ và $\gamma \in \Lambda^m V$.

1. Tích có tính kết hợp: $(\alpha \wedge \beta) \wedge \gamma = \alpha \wedge (\beta \wedge \gamma)$.
2. Tích giao hoán phân bậc: $\beta \wedge \alpha = (-1)^{kl} \, \alpha \wedge \beta$.
3. Nếu $k$ lẻ và $1 + 1 \ne 0$ trong $F$ thì $\alpha \wedge \alpha = 0$.
4. Với các tập con $S$ và $T$ của $\{1, \dots, n\}$, $e_S \wedge e_T = 0$ nếu $S$ và $T$ giao nhau. Trong trường hợp ngược lại, $e_S \wedge e_T = (-1)^m e_{S \cup T}$, trong đó $m$ là số cặp $(s, t)$ với $s \in S$, $t \in T$ và $s > t$.
:::

::: proof
Cả ba tích trong các phần 1 và 2 đều song tuyến tính hoặc tam tuyến tính, và các tích ngoài sinh ra mỗi $\Lambda^j V$, nên chỉ cần lấy các tích ngoài $\alpha = v_1 \wedge \dots \wedge v_k$, $\beta = w_1 \wedge \dots \wedge w_l$ và $\gamma = x_1 \wedge \dots \wedge x_m$. Khi đó cả hai vế của phần 1 là tích ngoài của tất cả $k + l + m$ vectơ theo thứ tự của chúng. Với phần 2, đưa $w_1$ lên đầu $v_1 \wedge \dots \wedge v_k \wedge w_1 \wedge \dots \wedge w_l$ bằng $k$ lần đổi chỗ hai phần tử kề nhau, rồi đưa $w_2$ về vị trí thứ hai bằng $k$ lần đổi chỗ, và cứ thế. Mỗi lần đổi chỗ đổi dấu, và có $kl$ lần như vậy. Phần 3 suy ra từ phần 2 với $\beta = \alpha$: $\alpha \wedge \alpha = -\alpha \wedge \alpha$, nên $2\, \alpha \wedge \alpha = 0$. Với phần 4, một chỉ số chung cho một vectơ lặp lại, và tích ngoài bằng 0. Nếu $S$ và $T$ rời nhau, sắp xếp các chỉ số của $e_{s_1} \wedge \dots \wedge e_{s_k} \wedge e_{t_1} \wedge \dots \wedge e_{t_l}$ bằng cách đưa mỗi $e_t$ sang trái qua các $e_s$ với $s > t$. Mỗi cặp như vậy ứng với một lần đổi chỗ.
:::

Phần 4 là tất cả những gì một máy tính cần. Một $k$-vectơ là một danh sách $\binom{n}{k}$ số, và hàm `Wedge` của `examples/A2/exterior` nhân hai danh sách với các dấu của phần 4. Nó tìm $S \cup T$ bằng hàm `merge` dưới đây, hàm này trộn hai danh sách đã sắp xếp và đếm các cặp $s > t$ trong lúc trộn.

```go file=examples/A2/exterior/exterior.go region=merge
// merge sorts the concatenation of s and t. It returns the union, the
// sign of the sorting permutation, and false if s and t meet.
func merge(s, t []int) ([]int, float64, bool) {
    u := make([]int, 0, len(s)+len(t))
    sign := 1.0
    i, j := 0, 0
    for i < len(s) || j < len(t) {
        switch {
        case j == len(t) || (i < len(s) && s[i] < t[j]):
            u = append(u, s[i])
            i++
        case i == len(s) || t[j] < s[i]:
            // t[j] jumps over the len(s)-i elements of s still waiting.
            if (len(s)-i)%2 == 1 {
                sign = -sign
            }
            u = append(u, t[j])
            j++
        default:
            return nil, 0, false
        }
    }
    return u, sign, true
}
```

::: pitfall pit:wedge-square (Một 2-vectơ nhân với chính nó)
Phần 3 của @prop:wedge-product-rules chỉ dành cho $k$ lẻ. Một tích ngoài $u \wedge v$ có bình phương bằng 0, nhưng một tổng các tích ngoài có thể có bình phương khác không. Với $\omega = e_1 \wedge e_2 + e_3 \wedge e_4$ trong $\Lambda^2 F^4$,
$$ \omega \wedge \omega = e_1 \wedge e_2 \wedge e_3 \wedge e_4 + e_3 \wedge e_4 \wedge e_1 \wedge e_2 = 2\, e_1 \wedge e_2 \wedge e_3 \wedge e_4 , $$
theo phần 2. @sec:wedge-plucker dùng điều này để chứng tỏ $\omega$ không phải là tích ngoài của hai vectơ.
:::

## Một đại số cho mọi bậc

::: definition def:wedge-exterior-algebra (Đại số ngoài)
Cho $V$ là một không gian vectơ có số chiều $n$. **Đại số ngoài** của $V$ là tổng trực tiếp
$$ \Lambda V = \Lambda^0 V \oplus \Lambda^1 V \oplus \dots \oplus \Lambda^n V $$
với tích mở rộng tích ngoài của @def:wedge-exterior-product theo tính song tuyến tính: $(\sum_k \alpha_k) \wedge (\sum_l \beta_l) = \sum_{k, l} \alpha_k \wedge \beta_l$, trong đó $\alpha_k \wedge \beta_l = 0$ khi $k + l > n$. Một phần tử của $\Lambda^k V$ là thuần nhất bậc $k$.
:::

::: lean def:wedge-exterior-algebra
:::

Theo @prop:wedge-product-rules, tích trên $\Lambda V$ có tính kết hợp và song tuyến tính, và $1 \in \Lambda^0 V$ là phần tử đơn vị. Vậy $\Lambda V$ là một đại số kết hợp có đơn vị. Số chiều của nó là $2^n$, với cơ sở $e_S$, mỗi phần tử ứng với một tập con của $\{1, \dots, n\}$ (@fig:wedge-subsets). Các phần tử bậc chẵn giao hoán với mọi phần tử, theo phần 2.

## Tính độc lập bằng một phép thử

Phần 4 của @prop:wedge-alternating-rules nói rằng tích ngoài của các vectơ phụ thuộc bằng 0. Điều ngược lại cũng đúng, và nó biến một câu hỏi về mọi tổ hợp của các vectơ thành một phép tính.

::: theorem thm:wedge-independence (Tính độc lập qua một tích ngoài) {lean="none: thư viện này chỉ có một chiều, chưa có việc các vectơ độc lập cho tích ngoài khác 0"}
Cho $V$ hữu hạn chiều. Các vectơ $v_1, \dots, v_k \in V$ độc lập tuyến tính khi và chỉ khi $v_1 \wedge \dots \wedge v_k \ne 0$.
:::

::: proof
Nếu các vectơ phụ thuộc thì tích ngoài của chúng bằng 0 theo phần 4 của @prop:wedge-alternating-rules. Nếu chúng độc lập, hãy bổ sung chúng thành một cơ sở $v_1, \dots, v_n$ của $V$. Theo @thm:wedge-basis cho cơ sở này, $v_1 \wedge \dots \wedge v_k = e_{\{1, \dots, k\}}$ là một phần tử cơ sở của $\Lambda^k V$, nên nó khác 0.
:::

Theo tọa độ, $[v_1 \; \cdots \; v_k]$ có hạng $k$ khi và chỉ khi một trong các định thức con $k \times k$ của nó khác 0.

::: corollary cor:wedge-span (Thuộc vào một bao tuyến tính) {lean="none: phát biểu dùng tích ngoài của một vectơ và một k-vectơ, mà thư viện này chưa phát biểu"}
Cho $v_1, \dots, v_k$ độc lập tuyến tính và $\omega = v_1 \wedge \dots \wedge v_k$. Một vectơ $v$ nằm trong bao tuyến tính của $v_1, \dots, v_k$ khi và chỉ khi $v \wedge \omega = 0$.
:::

::: proof
Vectơ $v$ nằm trong bao tuyến tính khi và chỉ khi $v, v_1, \dots, v_k$ phụ thuộc, vì $v_1, \dots, v_k$ độc lập. Theo @thm:wedge-independence, điều này xảy ra khi và chỉ khi $v \wedge v_1 \wedge \dots \wedge v_k = 0$.
:::

::: example ex:wedge-plane-equation (Phương trình của một mặt phẳng từ một tích ngoài)
Trong @ex:wedge-r3, $\omega = u \wedge v = e_1 \wedge e_2 + 3\, e_1 \wedge e_3 + 6\, e_2 \wedge e_3$ với $u = (1, 2, 0)$ và $v = (0, 1, 3)$. Với $w = (x, y, z)$, phần 4 của @prop:wedge-product-rules cho $w \wedge e_1 \wedge e_2 = z\, e_{123}$, $w \wedge e_1 \wedge e_3 = -y\, e_{123}$ và $w \wedge e_2 \wedge e_3 = x\, e_{123}$, trong đó $e_{123} = e_1 \wedge e_2 \wedge e_3$. Vậy
$$ w \wedge \omega = (6x - 3y + z)\, e_1 \wedge e_2 \wedge e_3 , $$
và theo @cor:wedge-span, mặt phẳng sinh bởi $u$ và $v$ là $6x - 3y + z = 0$. Vectơ $(6, -3, 1)$ là tích có hướng $u \times v$, điều mà @sec:wedge-volume giải thích.
:::

::: check chk:wedge-algebra
1. Viết $(e_1 + e_4) \wedge e_2 \wedge e_3$ theo cơ sở $e_S$ của $\Lambda^3 F^4$.
2. Tìm $e_{\{2, 4\}} \wedge e_{\{1, 3\}}$ trong $\Lambda F^4$.
3. Các vectơ $(1, 1, 0)$, $(0, 1, 1)$ và $(1, 0, -1)$ có độc lập tuyến tính không? Hãy trả lời bằng một tích ngoài.
4. Số chiều của $\Lambda F^5$ là bao nhiêu, và của phần bậc chẵn là bao nhiêu?
:::
