---
title: "Quy tắc Murnaghan-Nakayama"
source: content/A8-representations-of-finite-groups/09-young-tableaux/07-ytab-mn.md
source_hash: "d03b98e4"
translator: agent
reviewed_by: ""
---

Công thức độ dài móc cho $\chi^\lambda(1)$. Các giá trị của $\chi^\lambda$ tại các lớp khác đến từ một quy tắc bỏ đi từng chu trình một, và với mỗi chu trình thì bỏ đi một dải ô khỏi biểu đồ.

## Dải biên

Cho $\nu \subseteq \lambda$ là các phân hoạch, với biểu đồ của $\nu$ nằm trong biểu đồ của $\lambda$. Biểu đồ lệch $\lambda/\nu$ là tập các ô của $\lambda$ không nằm trong $\nu$. Hai ô kề nhau nếu chúng có chung một cạnh.

::: definition def:ytab-border-strip (Dải biên)
Một biểu đồ lệch $\gamma = \lambda/\nu$ là một **dải biên** của $\lambda$ nếu nó có các tính chất sau. Nó khác rỗng, hai ô bất kỳ của nó được nối bởi một chuỗi các ô kề nhau của $\gamma$, và nó không chứa hình vuông $2 \times 2$ nào gồm các ô. Cỡ $|\gamma|$ của nó là số ô của nó, và độ cao $\operatorname{ht}(\gamma)$ của nó là số hàng của nó trừ đi $1$.
:::

::: lean def:ytab-border-strip
:::

Một dải biên còn được gọi là một móc viền. Nó chạy dọc mép dưới bên phải của $\lambda$, và bỏ nó đi thì còn lại biểu đồ $\nu$. @fig:ytab-border-strips cho thấy ba dải biên cỡ $3$ của $(4, 3, 2, 1)$.

::: figure fig:ytab-border-strips {fig=a8-ytab-border-strips width=0.95}
Ba dải biên cỡ $3$ của $(4, 3, 2, 1)$, được tô đậm. Bỏ chúng đi thì còn lại $(2, 2, 2, 1)$, $(4, 1, 1, 1)$ và $(4, 3)$. Mỗi dải phủ hai hàng, nên mỗi dải có độ cao $1$.
:::

Các dải cỡ $1$ là các góc, có độ cao $0$. Bản thân một biểu đồ $\lambda$ là một dải biên đúng khi nó không có hình vuông $2 \times 2$ nào, tức là khi $\lambda = (n - k, 1^k)$ là một móc. Khi đó độ cao của nó là $k$.

## Quy tắc

::: theorem thm:ytab-murnaghan-nakayama (Quy tắc Murnaghan-Nakayama) {lean="none: Mathlib chưa có quy tắc Murnaghan-Nakayama, và chứng minh của nó dài nên được để lại cho một lượt sau"}
Cho $\lambda$ là một phân hoạch của $n$, và cho $\sigma \in S_n$ có các chu trình với độ dài $\rho_1, \dots, \rho_l$, theo thứ tự bất kỳ. Cho $\sigma'$ là một hoán vị của $n - \rho_1$ số có các chu trình với độ dài $\rho_2, \dots, \rho_l$. Khi đó
$$ \chi^\lambda(\sigma) = \sum_\gamma (-1)^{\operatorname{ht}(\gamma)}\,\chi^{\lambda \setminus \gamma}(\sigma') , $$ {#eq:ytab-murnaghan-nakayama}
trong đó $\gamma$ chạy trên các dải biên của $\lambda$ có cỡ $\rho_1$, $\lambda \setminus \gamma$ là biểu đồ còn lại, và $\chi^\emptyset = 1$.
:::

Ta phát biểu quy tắc này mà không chứng minh. @exr:ytab-mn-proof phác thảo một chứng minh từ công thức Frobenius, và @exr:ytab-n-cycle-mn chứng minh trường hợp một chu trình từ quy tắc này. Đây là **quy tắc Murnaghan-Nakayama**. Với $\rho_1 = 1$, các dải là các góc, và quy tắc này chính là quy tắc rẽ nhánh của @thm:ytab-branching tại $\sigma \in S_{n - 1}$.

Dùng quy tắc nhiều lần cho ta một tổng trên các chuỗi dải, mà @fig:ytab-mn vẽ thành một cây. Mỗi đường đi từ gốc tới biểu đồ rỗng đóng góp tích các dấu của nó. Lấy $\lambda = (3, 3)$ và kiểu chu trình $(2, 2, 2)$. Hai dải cỡ $2$ của $(3, 3)$ để lại $(3, 1)$ với độ cao $0$ và $(2, 2)$ với độ cao $1$. Khi đó $\chi^{(3, 1)}$ tại $(2, 2)$ bằng $-1$, và $\chi^{(2, 2)}$ tại $(2, 2)$ bằng $1 + 1 = 2$. Vậy
$$ \chi^{(3, 3)}\big((1\ 2)(3\ 4)(5\ 6)\big) = -1 - 2 = -3 , $$
là giá trị trong bảng của $S_6$ mà @alg:symr-gram-schmidt tính trong @exr:symr-s6-table.

::: figure fig:ytab-mn {fig=a8-ytab-mn width=0.95}
Cây của quy tắc Murnaghan-Nakayama cho $\chi^{(3, 3)}$ tại kiểu chu trình $(2, 2, 2)$. Mỗi cạnh bỏ đi một dải biên cỡ $2$ và mang dấu $(-1)^{\operatorname{ht}}$ của dải đó. Ba đường đi tới biểu đồ rỗng cho $-1$, $-1$ và $-1$, nên giá trị là $-3$.
:::

## Giá trị tại một n-chu trình

::: proposition prop:ytab-n-cycle (Các đặc trưng tại một $n$-chu trình) {lean="none: chứng minh dựa vào quy tắc Murnaghan-Nakayama, quy tắc này được để lại cho một lượt sau"}
Cho $c \in S_n$ là một $n$-chu trình. Khi đó $\chi^\lambda(c) = (-1)^k$ nếu $\lambda = (n - k, 1^k)$ với một $k$ nào đó, và $\chi^\lambda(c) = 0$ trong các trường hợp khác.
:::

::: proof
Một tabloid có hình dạng $\mu$ được $c$ giữ cố định chỉ khi mỗi hàng là hợp của các chu trình của $c$, nên $\xi^\mu(c) = 1$ nếu $\mu = (n)$, và bằng $0$ trong các trường hợp khác. Theo @thm:ytab-young-rule,
$$ \sum_\lambda K_{\lambda\mu}\,\chi^\lambda(c) = \xi^\mu(c) \qquad (\mu \vdash n) . $$
Ma trận Kostka là tam giác đơn vị, nên nó khả nghịch, và các phương trình này xác định các $\chi^\lambda(c)$. Vậy chỉ cần kiểm tra rằng các giá trị đã nêu là nghiệm của chúng. Cho $\mu$ có $l$ phần. Trong một cách điền $(n - k, 1^k)$ với nội dung $\mu$ được $K$ đếm, các số $1$ lấp đầy phần đầu của hàng thứ nhất. Cột thứ nhất bên dưới chúng chứa $k$ số phân biệt của $\{2, \dots, l\}$ theo thứ tự tăng dần, và các số còn lại lấp đầy hàng thứ nhất theo thứ tự tăng dần. Mỗi cách chọn $k$ số cho một cách điền, nên $K_{(n - k, 1^k)\mu} = \binom{l - 1}{k}$. Khi đó
$$ \sum_k (-1)^k\binom{l - 1}{k} = (1 - 1)^{l - 1} , $$
bằng $1$ nếu $l = 1$, tức là $\mu = (n)$, và bằng $0$ trong các trường hợp khác.
:::

Chẳng hạn, $\chi^{(3, 2)}$ triệt tiêu tại một $5$-chu trình. Quy tắc cũng nói như vậy, vì $(3, 2)$ chứa một hình vuông $2 \times 2$ nên không có dải biên nào cỡ $5$.

## Tính bảng

Trong chương trình, ta lưu một phân hoạch có $k$ phần dưới dạng tập $k$ số $\lambda_i + k - i$. Các số này phân biệt, và có thể dựng lại biểu đồ từ chúng. Bỏ đi một dải biên cỡ $r$ làm giảm một trong các số đi $r$, tới một vị trí không nằm trong tập và không nhỏ hơn $0$. Độ cao của dải là số phần tử của tập nằm ngặt giữa vị trí cũ và vị trí mới. @exr:ytab-mn-proof yêu cầu chứng minh các sự kiện này.

::: algorithm alg:ytab-mn (Các đặc trưng theo quy tắc Murnaghan-Nakayama)
Đầu vào: một phân hoạch $\lambda$ và một kiểu chu trình $\rho$ có cùng cỡ. Đầu ra: giá trị của $\chi^\lambda$ tại lớp $\rho$.

1. Nếu $\rho$ rỗng, trả về $1$ nếu $\lambda$ rỗng và $0$ nếu không. Nếu giá trị cho $\lambda$ và $\rho$ đã có trong bộ nhớ, trả về giá trị đó.
2. Với mỗi số $b$ trong tập của $\lambda$ sao cho $b - \rho_1 \ge 0$ không nằm trong tập, thay $b$ bằng $b - \rho_1$, đếm độ cao, và cộng giá trị có dấu của biểu đồ mới tại $(\rho_2, \dots)$.
3. Lưu tổng vào bộ nhớ và trả về nó.
:::

```go file=examples/A8/young/young.go region=mn
r := rho[0]
var chi int64
for i, b := range beta {
    if b-r < 0 || used[b-r] {
        continue
    }
    height := 0
    for _, c := range beta {
        if b-r < c && c < b {
            height++
        }
    }
    nb := append([]int(nil), beta...)
    nb[i] = b - r
    sort.Sort(sort.Reverse(sort.IntSlice(nb)))
    var nu Partition
    for j, c := range nb {
        if p := c - (k - 1 - j); p > 0 {
            nu = append(nu, p)
        }
    }
    term := Char(nu, rho[1:])
    if height%2 == 1 {
        term = -term
    }
    chi += term
}
```

Bộ nhớ giữ các giá trị cho các biểu đồ nhỏ hơn, mà nhiều nhánh của cây dùng chung. Phép kiểm thử kiểm tra rằng quy tắc cho đúng bảng của @alg:symr-gram-schmidt với mọi $n \le 7$, trong đó có bảng của $S_6$ ở @exr:symr-s6-table. Nó cũng kiểm tra @prop:ytab-n-cycle với $n \le 9$.

::: check chk:ytab-mn
1. Hãy tìm các dải biên cỡ $2$ của $(3, 2)$ và độ cao của chúng.
2. Hãy tính $\chi^{(3, 2)}$ tại kiểu chu trình $(2, 2, 1)$ bằng quy tắc này.
3. Hãy dùng @prop:ytab-n-cycle để tìm $\chi^{(2, 1, 1)}$ và $\chi^{(2, 2)}$ tại một $4$-chu trình.
:::
