---
title: Phương pháp đa bước tuyến tính
source: content/C1-numerical-analysis/11-multistep-methods/02-lmm-general.md
source_hash: "b4e801c8"
translator: agent
reviewed_by: ""
---

Các phương pháp Adams kết hợp một giá trị trước đó của $y$ với nhiều giá trị của $f$. Các phương pháp khác cũng dùng nhiều giá trị của $y$, như phương pháp trong @fig:lmm-opening. Tất cả chúng có chung một dạng.

## Dạng tổng quát

::: definition def:lmm-method (Phương pháp đa bước tuyến tính)
Cho $k \ge 1$, và cho $\alpha_0, \dots, \alpha_k$ và $\beta_0, \dots, \beta_k$ là các số thực với $\alpha_k = 1$ và $\lvert \alpha_0 \rvert + \lvert \beta_0 \rvert > 0$. **Phương pháp đa bước tuyến tính** $k$ bước với các hệ số này tính $y_{n + k}$ từ $y_n, \dots, y_{n + k - 1}$ theo
$$ \sum_{j = 0}^{k} \alpha_j y_{n + j} = h \sum_{j = 0}^{k} \beta_j f_{n + j} , \qquad f_{n + j} = f(t_{n + j}, y_{n + j}) . $$ {#eq:lmm-method}
Nó là phương pháp hiện nếu $\beta_k = 0$ và là phương pháp ẩn trong trường hợp ngược lại. Nó cần $k$ giá trị khởi đầu $y_0, \dots, y_{k - 1}$. Với một hàm $y \in C^{1}$, đặt
$$ L[y, h](t) = \sum_{j = 0}^{k} \big( \alpha_j y(t + jh) - h \beta_j y'(t + jh) \big) . $$ {#eq:lmm-operator}
[[local-truncation-error|Sai số chặt cụt địa phương]] tại bước $n + k$ là $\tau_{n + k} = L[y, h](t_n)$, trong đó $y$ là nghiệm của @eq:osm-ivp.
:::

::: lean def:lmm-method
:::

Chữ tuyến tính chỉ các giá trị $f_{n + j}$, vốn xuất hiện một cách tuyến tính; bản thân $f$ có thể phi tuyến. Điều kiện trên $\alpha_0$ và $\beta_0$ nói rằng phương pháp có đúng $k$ bước. Như trong Chương 10, $\tau_{n + k}$ là lượng mà nghiệm không thỏa mãn phương pháp. Nếu các giá trị trước đó là đúng và phương pháp là hiện, nó là sai số $y(t_{n + k}) - y_{n + k}$ của giá trị mới, vì $\alpha_k = 1$. Ta nói phương pháp có bậc $p$ nếu $\lvert \tau_{n + k} \rvert \le C h^{p + 1}$ với mọi $f$ có đủ đạo hàm liên tục, như trong @def:osm-order.

Một số ví dụ, với $\alpha$ và $\beta$ liệt kê từ $j = 0$ đến $j = k$:

- Các phương pháp Adams có $\alpha = (0, \dots, 0, -1, 1)$. AB2 có $\beta = (-\frac{1}{2}, \frac{3}{2}, 0)$.
- [Công thức trung điểm hiện]{.idx}, $y_{n + 2} - y_n = 2 h f_{n + 1}$, có $\alpha = (-1, 0, 1)$ và $\beta = (0, 2, 0)$. Nó thay đạo hàm tại $t_{n + 1}$ bằng sai phân trung tâm.
- [Phương pháp Milne-Simpson]{.idx}, $y_{n + 2} - y_n = \frac{h}{3} (f_{n + 2} + 4 f_{n + 1} + f_n)$, áp dụng công thức Simpson cho tích phân của $y'$ trên hai bước.
- Phương pháp của @fig:lmm-opening có $\alpha = (-5, 4, 1)$ và $\beta = (2, 4, 0)$.

Chương trình thực hiện @eq:lmm-method với mọi hệ số. Nó gom phần đã biết, và với một phương pháp ẩn, nó giải $y_{n + k} = g + h \beta_k f(t_{n + k}, y_{n + k})$ bằng phương pháp Newton hoặc bằng phép lặp điểm bất động.

```go file=examples/C1/multistep/multistep.go region=lmm-step
g := make([]float64, len(start[0])) // the known part sum_{j<k} (h beta_j f_{n+j} - alpha_j y_{n+j})
for j := 0; j < k; j++ {
    for i := range g {
        g[i] += h*b[j]*fs[s+j][i] - a[j]*ys[s+j][i]
    }
}
y := g
if b[k] != 0 {
    y = implicit(f, jac, t, g, h*b[k], ys[s+k-1]) // y = g + h beta_k f(t_{n+k}, y)
}
```

::: definition def:lmm-characteristic (Các đa thức đặc trưng)
**Các đa thức đặc trưng của một phương pháp đa bước** @eq:lmm-method là **đa thức đặc trưng thứ nhất** và **đa thức đặc trưng thứ hai**
$$ \rho(\zeta) = \sum_{j = 0}^{k} \alpha_j \zeta^{j} , \qquad \sigma(\zeta) = \sum_{j = 0}^{k} \beta_j \zeta^{j} . $$ {#eq:lmm-rho-sigma}
:::

::: lean def:lmm-characteristic
:::

Cặp $\rho, \sigma$ xác định phương pháp, nên ta có thể nói về phương pháp $(\rho, \sigma)$. Các phương pháp Adams $k$ bước có $\rho(\zeta) = \zeta^{k} - \zeta^{k - 1}$. Công thức trung điểm hiện và phương pháp Milne-Simpson có $\rho(\zeta) = \zeta^{2} - 1$, và phương pháp của @fig:lmm-opening có $\rho(\zeta) = \zeta^{2} + 4 \zeta - 5 = (\zeta - 1)(\zeta + 5)$. Nghiệm thứ hai, $-5$, sẽ giải thích sự bùng nổ.

## Bậc từ các hệ số

Bậc của một phương pháp là một tính chất của các hệ số của nó. Khai triển $L[y, h](t)$ theo định lý Taylor thành các lũy thừa của $h$. Với $0^{0} = 1$, đặt
$$ C_0 = \sum_{j = 0}^{k} \alpha_j , \qquad C_q = \sum_{j = 0}^{k} \Big( \frac{j^{q}}{q!} \alpha_j - \frac{j^{q - 1}}{(q - 1)!} \beta_j \Big) \quad (q \ge 1) . $$ {#eq:lmm-constants}

::: theorem thm:lmm-order-conditions (Các điều kiện bậc) {lean="none: chứng minh cần các khai triển Taylor với phần dư của y và y' tại k + 1 điểm, và nó dài"}
Cho $y \in C^{p + 2}$. Khi đó
$$ L[y, h](t) = C_0 y(t) + C_1 h y'(t) + \dots + C_{p + 1} h^{p + 1} y^{(p + 1)}(t) + O(h^{p + 2}) . $$ {#eq:lmm-expansion}
Phương pháp @eq:lmm-method có bậc $p$ khi và chỉ khi $C_0 = C_1 = \dots = C_p = 0$. Khi đó $\tau_{n + k} = C_{p + 1} h^{p + 1} y^{(p + 1)}(t_n) + O(h^{p + 2})$.
:::

::: proof
Theo định lý Taylor, với mỗi thành phần,
$$ y(t + jh) = \sum_{q = 0}^{p + 1} \frac{(jh)^{q}}{q!} y^{(q)}(t) + O(h^{p + 2}) , \qquad h \, y'(t + jh) = \sum_{q = 1}^{p + 1} \frac{j^{q - 1} h^{q}}{(q - 1)!} y^{(q)}(t) + O(h^{p + 2}) . $$
Nhân với $\alpha_j$ và $\beta_j$, lấy hiệu và cộng theo $j$. Hệ số của $h^{q} y^{(q)}(t)$ là $C_q$, và đây là @eq:lmm-expansion. Nếu $C_0 = \dots = C_p = 0$, nó cho $\tau_{n + k} = C_{p + 1} h^{p + 1} y^{(p + 1)}(t_n) + O(h^{p + 2})$, nên bậc là $p$. Ngược lại, giả sử $C_q \ne 0$ với một $q \le p$ nào đó, và lấy $q$ nhỏ nhất như vậy. Hàm $y(t) = t^{q}/q!$ là nghiệm của $y' = t^{q - 1}/(q - 1)!$, và nó là một đa thức bậc $q$. Khai triển Taylor của nó tại $t = 0$ kết thúc ở số hạng $q$, nên khai triển là đúng, và $L[y, h](0) = C_q h^{q}$. Lượng này không phải là $O(h^{p + 1})$, nên phương pháp không có bậc $p$.
:::

Các điều kiện là tuyến tính theo các hệ số. Một phương pháp $k$ bước có $2k + 1$ hệ số tự do sau khi đặt $\alpha_k = 1$, và các điều kiện $C_0 = \dots = C_p = 0$ là $p + 1$ phương trình tuyến tính. Vậy ta có thể kỳ vọng bậc $2k$ cho một phương pháp ẩn và $2k - 1$ cho một phương pháp hiện. @sec:lmm-first-barrier chỉ ra rằng tính ổn định ngăn cản điều này.

Các hằng số là phân số chính xác, và chương trình tính chúng bằng `math/big`, để một số không là số không thật chứ không phải một sai số làm tròn. `Order` trả về $q$ nhỏ nhất với $C_q \ne 0$, trừ đi một, và $C_{p + 1}$.

```go file=examples/C1/multistep/multistep.go region=order-constants
C := make([]*big.Rat, qmax+1)
C[0] = new(big.Rat)
for _, a := range m.Alpha {
    C[0].Add(C[0], a)
}
for q := 1; q <= qmax; q++ {
    C[q] = new(big.Rat)
    for j := 0; j <= m.K(); j++ {
        jq := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(j)), big.NewInt(int64(q)), nil))
        jq1 := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(j)), big.NewInt(int64(q-1)), nil))
        fq := new(big.Rat).SetInt(new(big.Int).MulRange(1, int64(q)))            // q!
        fq1 := new(big.Rat).SetInt(new(big.Int).MulRange(1, int64(q-1)))         // (q-1)!, and 0! = 1
        t := new(big.Rat).Mul(jq.Quo(jq, fq), m.Alpha[j])                        // j^q / q! alpha_j
        C[q].Add(C[q], t.Sub(t, new(big.Rat).Mul(jq1.Quo(jq1, fq1), m.Beta[j]))) // - j^(q-1) / (q-1)! beta_j
    }
}
return C
```

Với phương pháp Milne-Simpson, $\alpha = (-1, 0, 1)$ và $\beta = (\frac{1}{3}, \frac{4}{3}, \frac{1}{3})$:
$$ \begin{gathered} C_0 = 0 , \quad C_1 = 2 - 2 = 0 , \quad C_2 = 2 - 2 = 0 , \\ C_3 = \tfrac{8}{6} - \tfrac{4}{3} = 0 , \quad C_4 = \tfrac{16}{24} - \tfrac{2}{3} = 0 , \quad C_5 = \tfrac{32}{120} - \tfrac{5}{18} = -\tfrac{1}{90} . \end{gathered} $$
Vậy nó có bậc 4 chỉ với hai bước. Với phương pháp của @fig:lmm-opening, $C_0 = C_1 = C_2 = C_3 = 0$ và $C_4 = \frac{1}{6}$, nên nó có bậc 3.

## Hằng số sai số

Hằng số $C_{p + 1}$ phụ thuộc vào tỉ lệ của các hệ số: phương pháp $2 \rho, 2 \sigma$ là cùng một phương pháp với các hằng số gấp đôi. Để so sánh các phương pháp, ta chia cho $\sigma(1)$, tổng các $\beta_j$.

::: definition def:lmm-error-constant (Hằng số sai số)
Cho phương pháp @eq:lmm-method có bậc $p \ge 1$. **Hằng số sai số** của nó là $C_{p + 1}/\sigma(1)$.
:::

::: lean def:lmm-error-constant
:::

Ta sẽ thấy trong @sec:lmm-consistency rằng $\sigma(1) \ne 0$ với mọi phương pháp bậc ít nhất 1 mà đa thức đặc trưng thứ nhất có nghiệm đơn tại 1. Với các phương pháp Adams, $\sigma(1) = 1$, và hằng số sai số là hằng số $\gamma_p$ hoặc $\gamma_p^{*}$ của @prop:lmm-adams-coefficients. Trong các phương pháp cùng bậc, phương pháp có hằng số sai số nhỏ hơn thường có sai số toàn cục nhỏ hơn [@hairer1993, Section III.2]. Bảng cho các hằng số sai số của các phương pháp đã gặp, như chương trình tính chúng.

| Phương pháp | $p$ | Hằng số sai số |
| --- | --- | --- |
| AB1, AB2, AB3, AB4 | 1, 2, 3, 4 | $\frac{1}{2}$, $\frac{5}{12}$, $\frac{3}{8}$, $\frac{251}{720}$ |
| AM1, AM2, AM3, AM4 | 1, 2, 3, 4 | $-\frac{1}{2}$, $-\frac{1}{12}$, $-\frac{1}{24}$, $-\frac{19}{720}$ |
| BDF2, BDF3, BDF4 | 2, 3, 4 | $-\frac{1}{3}$, $-\frac{1}{4}$, $-\frac{1}{5}$ |
| Milne-Simpson | 4 | $-\frac{1}{180}$ |
| phương pháp của @fig:lmm-opening | 3 | $\frac{1}{36}$ |

## Các công thức vi phân lùi

Các phương pháp Adams nội suy $f$. Cách chọn tự nhiên còn lại là nội suy $y$. Gọi $P$ là đa thức bậc không quá $k$ với $P(t_{n + j}) = y_{n + j}$ cho $j = 0, \dots, k$, và đòi hỏi nó thỏa mãn phương trình tại điểm mới: $P'(t_{n + k}) = f(t_{n + k}, y_{n + k})$. Với cơ sở Lagrange của các nút $0, \dots, k$, $P(t_n + sh) = \sum_j y_{n + j} \ell_j(s)$, nên điều kiện trở thành
$$ \sum_{j = 0}^{k} \ell_j'(k) \, y_{n + j} = h f_{n + k} . $$ {#eq:lmm-bdf}
Chia cho $\ell_k'(k)$, ta được **công thức vi phân lùi** $k$ bước, BDF$k$. Nó là phương pháp ẩn, và $\sigma(\zeta) = \beta_k \zeta^{k}$ chỉ có một số hạng. Với $k = 1$, nó là phương pháp Euler ẩn. Với $k = 2$, $\ell_0'(2) = \frac{1}{2}$, $\ell_1'(2) = -2$ và $\ell_2'(2) = \frac{3}{2}$, và điều này cho
$$ y_{n + 2} - \tfrac{4}{3} y_{n + 1} + \tfrac{1}{3} y_n = \tfrac{2}{3} h f_{n + 2} . $$
Nếu $y$ là một đa thức bậc không quá $k$, đa thức nội suy các giá trị của nó chính là $y$, và @eq:lmm-bdf đúng một cách chính xác. Vậy $L[y, h] = 0$ với $y = 1, t, \dots, t^{k}$, và điều này cho $C_0 = \dots = C_k = 0$ theo chứng minh của @thm:lmm-order-conditions: BDF$k$ có bậc $k$. Hằng số sai số của nó là $-1/(k + 1)$.

```go file=examples/C1/multistep/multistep.go region=bdf
nodes := make([]int, k+1)
for j := range nodes {
    nodes[j] = j
}
m := Method{Name: "BDF" + itoa(k)}
for j := 0; j <= k; j++ {
    m.Alpha = append(m.Alpha, derivative(lagrange(nodes, j), k)) // l_j'(k)
    m.Beta = append(m.Beta, new(big.Rat))
}
m.Beta[k].SetInt64(1)
return normalize(m)
```

Các phương pháp BDF được Curtiss và Hirschfelder đề xuất năm 1952 cho các bài toán cứng từ động học hóa học [@curtiss1952], và ngày nay chúng là nền tảng của phần lớn các bộ giải cho bài toán cứng. Chương 12 giải thích vì sao. Ở đây chúng đặt ra một câu hỏi: BDF$k$ có bậc $k$ với mọi $k$, vậy vì sao các chương trình dừng ở $k = 5$ hoặc $6$? Câu trả lời là tính ổn định không.

::: check chk:lmm-general
1. Viết $\rho$ và $\sigma$ cho AB3 và cho BDF2.
2. Tính $C_0, \dots, C_3$ cho AB2 và xác nhận hằng số sai số $\frac{5}{12}$.
3. Với những giá trị $a$ nào thì $y_{n + 2} + a y_{n + 1} - (1 + a) y_n = h (f_{n + 1} + f_n)$ thỏa mãn $C_0 = C_1 = 0$?
:::
