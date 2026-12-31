---
title: "Phép plethysm"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/08-symf-plethysm.md
source_hash: "d3a4dc0f"
translator: agent
reviewed_by: ""
---

Hàm $h_2$ cộng mọi tích của hai biến. Ta được gì nếu chính các biến là các đơn thức của $h_2$? Mục này định nghĩa một phép hợp như vậy của hai hàm đối xứng. Chương 3 và các chương sau dẫn lại các quy tắc của nó.

Ta lấy mười đơn thức $x_i x_j$ với $i \le j \le 4$ làm các biến mới $y_1, \dots, y_{10}$. Khi đó $h_2(y_1, \dots, y_{10})$ là tổng của mọi tích $y_a y_b$ với $a \le b$. Mỗi tích như vậy là một đơn thức bậc $4$ theo các $x_i$. Ví dụ, $x_1 x_2 x_3 x_4$ xuất hiện theo ba cách, được cho trong @fig:symf-plethysm.

::: figure fig:symf-plethysm {fig=d6-symf-plethysm width=0.7}
Mười đơn thức $x_i x_j$ với $i \le j \le 4$. Bốn bình phương nằm ở hàng trên cùng. Sáu tích của hai biến khác nhau nằm bên dưới, và ba đoạn thẳng đứng nối ba cặp có tích $x_1 x_2 x_3 x_4$: $x_1 x_2 \cdot x_3 x_4$, $x_1 x_3 \cdot x_2 x_4$ và $x_1 x_4 \cdot x_2 x_3$.
:::

## Định nghĩa

Với $g \in \Lambda_{\mathbb{Q}}$ và $k \ge 1$, đặt $p_k[g] = g(x_1^k, x_2^k, \dots)$, tức là chuỗi mà ta được khi thay mỗi biến $x_i$ bằng $x_i^k$. Chuỗi này đối xứng và có bậc không quá $k$ lần bậc của $g$, nên $p_k[g] \in \Lambda_{\mathbb{Q}}$.

::: definition def:symf-plethysm (Phép plethysm) {lean="none: Mathlib không có vành các hàm đối xứng"}
Cho $g \in \Lambda_{\mathbb{Q}}$. **Phép plethysm** $f \mapsto f[g]$ là đồng cấu vành duy nhất $\Lambda_{\mathbb{Q}} \to \Lambda_{\mathbb{Q}}$ sao cho $c[g] = c$ với $c \in \mathbb{Q}$ và $p_k[g] = g(x_1^k, x_2^k, \dots)$ với $k \ge 1$.
:::

Đồng cấu này tồn tại và duy nhất vì các $p_k$ là các phần tử sinh tự do của $\Lambda_{\mathbb{Q}}$ (@prop:symf-power-expansions). Trong cơ sở $p_\lambda$, ta tính $f[g]$ như sau: viết $f = \sum_\lambda a_\lambda p_\lambda$, và thay mỗi $p_k$ bằng $p_k[g]$.

Quy tắc $p_k[g] = g(x_1^k, x_2^k, \dots)$ nâng các biến lên lũy thừa $k$, nhưng không nâng các hệ số. Vậy $p_k[c] = c$ với một hằng số $c$, và $p_k[-g] = -p_k[g]$. Ví dụ, $p_k[3] = 3$ và $p_k[p_m] = p_{km}$. Ngoài ra, $f[p_1] = f$ với mọi $f$.

::: example ex:symf-minus-p1 (Một dấu trừ) {lean="none: một ví dụ tính cụ thể"}
Theo @eq:symf-power-expansions, $h_2 = (p_1^2 + p_2)/2$. Khi đó $h_2[-p_1] = ((-p_1)^2 + (-p_2))/2 = (p_1^2 - p_2)/2 = e_2$. Ngược lại, phép thế $x_i \mapsto -x_i$ cho $h_2(-x_1, -x_2, \dots) = h_2$, vì $h_2$ thuần nhất bậc $2$. Vậy $f[-p_1]$ không phải là $f(-x_1, -x_2, \dots)$. Mặt khác, $h_3[4] = \tfrac16 (4^3 + 3 \cdot 4 \cdot 4 + 2 \cdot 4) = 20$, và $20$ là số đơn thức bậc $3$ theo bốn biến.
:::

## Các quy tắc

Cho $y_1, y_2, \dots$ là một danh sách hữu hạn hoặc vô hạn các đơn thức theo các $x_i$, có hệ số $1$, và một đơn thức được phép lặp lại trong danh sách. Giả sử mỗi đơn thức, kể cả $1$, chỉ xuất hiện hữu hạn lần trong danh sách, và các bậc bị chặn. Khi đó $g = y_1 + y_2 + \cdots$ là một chuỗi trong $P$. Với $f \in \Lambda_{\mathbb{Q}}$ có bậc không quá $d$, phép thế $f(y_1, y_2, \dots)$ có nghĩa. Một đơn thức $x^\gamma$ là một tích $y^\alpha$ với $\lvert \alpha \rvert \le d$ chỉ theo hữu hạn cách, vì chỉ có hữu hạn $y_j$ chia hết $x^\gamma$.

::: proposition prop:symf-plethysm (Các quy tắc của phép plethysm) {lean="none: Mathlib không có vành các hàm đối xứng"}
Cho $f, g, h, g_1, g_2 \in \Lambda_{\mathbb{Q}}$.

1. $(f[g])[h] = f[g[h]]$.
2. Nếu $g = y_1 + y_2 + \cdots$ là một danh sách các đơn thức như trên, thì $f[g] = f(y_1, y_2, \dots)$.
3. $h_n[g_1 + g_2] = \sum_{i=0}^{n} h_i[g_1] \, h_{n-i}[g_2]$ với mọi $n \ge 0$.
4. Nếu $f$ thuần nhất bậc $d$, thì $f[-g] = (-1)^d (\omega f)[g]$.
5. Nếu $f, g \in \Lambda$, thì $f[g] \in \Lambda$.
:::

::: proof
Kế hoạch của chứng minh có bốn bước:

1. Chỉ ra rằng các tổng lũy thừa giao hoán với mọi phần tử, và suy ra phần 1.
2. So sánh hai đồng cấu vành trên các $p_k$ để được phần 2.
3. Dùng hằng đẳng thức Newton cho phần 3 và $\omega$ cho phần 4.
4. Kết hợp các phần 2 đến 4 với cơ sở $h_\lambda$ để được phần 5.

Bước 1. Ánh xạ $u \mapsto u(x_1^k, x_2^k, \dots)$ là một đồng cấu vành của $\Lambda_{\mathbb{Q}}$, và ánh xạ $u \mapsto u[p_k]$ cũng vậy. Cả hai biến $p_m$ thành $p_{mk}$, nên chúng bằng nhau: $u[p_k] = u(x_1^k, \dots) = p_k[u]$. Bây giờ ta cố định $k$ và $h$, và so sánh $g \mapsto (p_k[g])[h]$ với $g \mapsto p_k[g[h]]$. Ánh xạ thứ nhất là $g \mapsto p_k[g]$ rồi đến $u \mapsto u[h]$. Ánh xạ thứ hai là $g \mapsto g[h]$ rồi đến $u \mapsto p_k[u]$. Các ánh xạ này là các phép plethysm với vế phải cố định hoặc các phép thế $x_i \mapsto x_i^k$. Vậy tất cả chúng là các đồng cấu vành. Với một $f$ tổng quát, ánh xạ $g \mapsto f[g]$ thậm chí không cộng tính. Tại $g = p_m$, ánh xạ thứ nhất cho $p_{mk}[h] = h(x_1^{mk}, \dots)$. Ánh xạ thứ hai cho $p_k[h(x_1^m, \dots)] = h(x_1^{mk}, \dots)$. Vậy $(p_k[g])[h] = p_k[g[h]]$ với mọi $g$. Cuối cùng, hai vế của phần 1 là các đồng cấu vành theo $f$ bằng nhau tại mỗi $p_k$.

Bước 2. Phép thế các $y_j$ vào chỗ các biến là một đồng cấu vành từ $\Lambda_{\mathbb{Q}}$ vào $P_{\mathbb{Q}}$, vì mỗi hệ số của một tích là một tổng hữu hạn. Phép thế này biến $p_k$ thành $\sum_j y_j^k$. Vì mỗi $y_j$ là một đơn thức có hệ số $1$, $y_j^k$ là $y_j$ sau khi thay mỗi $x_i$ bằng $x_i^k$. Vậy $\sum_j y_j^k = g(x_1^k, \dots) = p_k[g]$. Hai đồng cấu bằng nhau trên các phần tử sinh, nên chúng bằng nhau.

Bước 3. Áp dụng đồng cấu $u \mapsto u[g]$ vào đẳng thức thứ nhất của @eq:symf-newton: $n h_n[g] = \sum_{k=1}^{n} p_k[g] h_{n-k}[g]$. Đặt $a_k = p_k[g_1]$ và $b_k = p_k[g_2]$, sao cho $p_k[g_1 + g_2] = a_k + b_k$. Gọi $C_n$ là vế phải của phần 3. Khi đó

$$ \begin{aligned} n C_n &= \sum_{i} i \, h_i[g_1] h_{n-i}[g_2] + \sum_{i} h_i[g_1] (n-i) h_{n-i}[g_2] \\ &= \sum_{k \ge 1} a_k C_{n-k} + \sum_{k \ge 1} b_k C_{n-k} . \end{aligned} $$

Vậy $C_n$ và $h_n[g_1 + g_2]$ thỏa mãn cùng một hệ thức truy hồi, với cùng giá trị ban đầu $1$ tại $n = 0$. Do đó chúng bằng nhau; ta chia cho $n$, và phép chia này được phép trên $\mathbb{Q}$. Với phần 4, đặt $\theta(f) = (-1)^d \omega(f)$ trên $\Lambda_{\mathbb{Q}}^d$, rồi mở rộng theo tính cộng. Ánh xạ này là một đồng cấu vành, vì $\omega$ giữ nguyên bậc. Theo @prop:symf-power-expansions, $\theta(p_k) = (-1)^k (-1)^{k-1} p_k = -p_k$. Cả $f \mapsto f[-g]$ và $f \mapsto (\theta f)[g]$ đều là đồng cấu vành biến $p_k$ thành $-p_k[g]$.

Bước 4. Viết $g = \sum_\lambda c_\lambda m_\lambda$ với các số nguyên $c_\lambda$. Gọi $g^+$ là tổng các số hạng có $c_\lambda > 0$, và $g^-$ là tổng các số đối của các số hạng có $c_\lambda < 0$. Khi đó $g = g^+ - g^-$. Mỗi chuỗi $g^+$ và $g^-$ là một danh sách các đơn thức như trên: $m_\lambda$ được lặp lại $\lvert c_\lambda \rvert$ lần, với hữu hạn $\lambda$. Theo @cor:symf-complete-generators, $f$ là một đa thức hệ số nguyên theo các $h_n$, nên ta chỉ cần $h_n[g] \in \Lambda$. Các phần 3 và 4, cùng với $\omega(h_j) = e_j$, cho

$$ h_n[g] = \sum_{i=0}^{n} (-1)^{n-i} \, h_i[g^+] \, e_{n-i}[g^-] . $$

Theo phần 2, $h_i[g^+]$ và $e_j[g^-]$ là các phép thế đơn thức vào các chuỗi có hệ số nguyên. Vậy các hệ số của chúng là số nguyên, và $h_n[g] \in \Lambda$.
:::

::: example ex:symf-h2h2 (Mười đơn thức, lấy hai đơn thức một lần) {lean="none: một ví dụ tính cụ thể"}
Theo phần 2, $h_2[h_2]$ là tổng của mọi tích $y_a y_b$ với $a \le b$ của hai đơn thức của $h_2$. Theo @prop:symf-truncation, chỉ cần làm việc trong bốn biến. Hệ số của $m_\mu$ là số cách viết $x^\mu$ thành một tích như vậy. Đơn thức $x_1^4$ là $x_1^2 \cdot x_1^2$, và $x_1^3 x_2$ là $x_1^2 \cdot x_1 x_2$. Tiếp theo, $x_1^2 x_2^2$ là $x_1^2 \cdot x_2^2$ hoặc $x_1 x_2 \cdot x_1 x_2$, và $x_1^2 x_2 x_3$ là $x_1^2 \cdot x_2 x_3$ hoặc $x_1 x_2 \cdot x_1 x_3$. Cuối cùng, @fig:symf-plethysm cho thấy ba cách cho $x_1 x_2 x_3 x_4$. Vậy

$$ h_2[h_2] = m_4 + m_{31} + 2 m_{22} + 2 m_{211} + 3 m_{1111} . $$

Gói `symfun` được cùng kết quả trong cơ sở $p_\lambda$. Phép plethysm của gói thay mỗi $p_k$ trong $f$ bằng $p_k[g]$. Để tính $p_k[g]$ từ $g$, gói nhân mỗi phần của mỗi $p_\mu$ với $k$:

```go file=examples/D6/symfun/symfun.go region=pleth
var r Func
for _, u := range g.t {
    ku := make(Partition, len(u.part))
    for i, a := range u.part {
        ku[i] = k * a
    }
    r.add(ku, u.coeff)
}
```
:::

::: check chk:symf-plethysm
1. Tính $p_2[h_2]$ và $h_2[p_2]$ trong cơ sở $p_\lambda$. Hai hàm này có bằng nhau không?
2. Tính $e_2[2]$ và $e_2[-2]$.
3. Dùng phần 3 của @prop:symf-plethysm để viết $h_2[p_1 + p_1]$ theo các $h_k$, và so sánh với $h_2(x_1, x_1, x_2, x_2, \dots)$.
:::
