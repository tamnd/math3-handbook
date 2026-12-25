---
title: "Các cách điền một biểu đồ"
source: content/A8-representations-of-finite-groups/09-young-tableaux/01-ytab-opening.md
source_hash: "bf4accc3"
translator: agent
reviewed_by: ""
---

Chương 8 đã đặt tên cho các đặc trưng bất khả quy của $S_n$ nhưng chưa dựng môđun nào cho chúng. Đặc trưng tầm thường, đặc trưng dấu và đặc trưng chuẩn $\pi - 1$ đến từ những môđun mà ta đã biết. Với $\chi^{(2, 2)}$, @exr:symr-column-sums đã tìm được một môđun trong $M^{(2, 2)}$ từ các tổng có dấu lấy trên các cột của một cách điền. Chương này làm điều tương tự cho mọi phân hoạch. Bước đầu tiên là đặt tên cho các cách điền và cho các nhóm đi kèm với chúng.

## Các bảng

Cho $\lambda$ là một phân hoạch của $n$, đồng nhất với biểu đồ Young của nó (@def:symr-young-diagram).

::: definition def:ytab-tableau (Bảng Young)
Một **bảng Young** có hình dạng $\lambda$ là một cách điền vào biểu đồ của $\lambda$ các số $1, \dots, n$, mỗi ô một số. Ta viết $t(i, j)$ cho số nằm trong ô $(i, j)$.
:::

::: lean def:ytab-tableau
:::

Vậy một bảng Young là một song ánh từ tập các ô lên $\{1, \dots, n\}$, và với mỗi hình dạng có $n!$ bảng như vậy. Đây là các cách điền của @def:symr-tabloid. Nhóm $S_n$ tác động lên chúng: $\sigma t$ là bảng với $(\sigma t)(i, j) = \sigma(t(i, j))$. Tác động này tự do và bắc cầu, nên với hai bảng $t$ và $s$ cùng hình dạng có đúng một $\sigma$ với $s = \sigma t$.

::: definition def:ytab-standard (Bảng Young chuẩn)
Một bảng Young là một **bảng Young chuẩn** nếu các số của nó tăng dần từ trái sang phải dọc theo mỗi hàng và từ trên xuống dưới dọc theo mỗi cột.
:::

::: lean def:ytab-standard
:::

Trong một bảng chuẩn, số $1$ nằm ở ô $(1, 1)$, và số $n$ nằm ở một ô vừa kết thúc hàng của nó vừa kết thúc cột của nó. Các bảng chuẩn có hình dạng $\lambda$ là các cách điền mà @sec:symr-lattice đã ghép với các đường đi tới $\lambda$ trong dàn Young. Vậy số lượng của chúng là $f^\lambda$. Với $(3, 2)$, năm bảng chuẩn của @fig:ytab-opening có các hàng
$$ 123|45, \quad 124|35, \quad 125|34, \quad 134|25, \quad 135|24 , $$
trong đó một vạch đứng ngăn cách các hàng. Với $(n)$ và $(1^n)$ có một bảng chuẩn, và với $(n - 1, 1)$ có $n - 1$ bảng, mỗi bảng ứng với một cách chọn số $k \ge 2$ ở hàng thứ hai.

## Nhóm hàng và nhóm cột

Một bảng $t$ chia $\{1, \dots, n\}$ theo hai cách: thành các tập số của các hàng của nó và thành các tập số của các cột của nó.

::: definition def:ytab-row-column-groups (Nhóm hàng và nhóm cột)
Cho $t$ là một bảng Young. Nhóm hàng $R_t$ là nhóm các hoán vị $\sigma \in S_n$ biến tập số của mỗi hàng của $t$ lên chính nó. Nhóm cột $C_t$ là nhóm các hoán vị biến tập số của mỗi cột của $t$ lên chính nó.
:::

::: lean def:ytab-row-column-groups
:::

Cho $t_0$ là bảng có các số $1, \dots, n$ xếp theo thứ tự dọc theo các hàng. Khi đó $R_{t_0}$ là nhóm con Young $S_\lambda$ của @def:symr-young-subgroup. Tổng quát, $R_t \cong S_{\lambda_1} \times S_{\lambda_2} \times \cdots$ và $C_t \cong S_{\lambda'_1} \times S_{\lambda'_2} \times \cdots$. Ba sự kiện sau được dùng đi dùng lại.

1. $R_{\sigma t} = \sigma R_t \sigma^{-1}$ và $C_{\sigma t} = \sigma C_t \sigma^{-1}$ với $\sigma \in S_n$. Thật vậy, các hàng của $\sigma t$ là ảnh qua $\sigma$ của các hàng của $t$.
2. $R_t \cap C_t = 1$. Một hoán vị thuộc cả hai nhóm giữ mỗi số trong hàng của nó và trong cột của nó, nên giữ nó trong ô của nó.
3. Tabloid $\{t\}$ của @def:symr-tabloid có nhóm con ổn định $R_t$: $\sigma\{t\} = \{t\}$ đúng khi $\sigma \in R_t$.

Chẳng hạn, cho $t = 124|35$. Khi đó $R_t$ hoán vị $\{1, 2, 4\}$ và $\{3, 5\}$, nên $|R_t| = 3! \cdot 2! = 12$. Các cột của $t$ là $\{1, 3\}$, $\{2, 5\}$ và $\{4\}$, nên $C_t = \{1, (1\ 3), (2\ 5), (1\ 3)(2\ 5)\}$.

## Liệt kê các bảng chuẩn

Các đường đi trong dàn Young cho một chương trình liệt kê các bảng chuẩn. Đặt các số $1, 2, \dots, n$ theo thứ tự. Ở mỗi bước, các ô đã điền tạo thành một biểu đồ, và số tiếp theo được đặt vào một ô nối dài một hàng mà không vượt quá hàng phía trên.

::: algorithm alg:ytab-standard (Các bảng Young chuẩn của một hình dạng)
Đầu vào: một phân hoạch $\lambda$ của $n$. Đầu ra: mọi bảng Young chuẩn có hình dạng $\lambda$.

1. Bắt đầu với các hàng rỗng, và đặt $k = 1$.
2. Nếu $k > n$, ghi lại bảng. Ngược lại, với mỗi hàng $i$ có ít hơn $\lambda_i$ số, mà hoặc $i = 1$ hoặc hàng $i - 1$ dài hơn hàng $i$, nối $k$ vào cuối hàng $i$, tiếp tục với $k + 1$, rồi bỏ $k$ đi.
:::

```go file=examples/A8/young/young.go region=standard
var place func(k int)
place = func(k int) {
    if k > n {
        c := make(Tableau, len(t))
        for i := range t {
            c[i] = append([]int(nil), t[i]...)
        }
        out = append(out, c)
        return
    }
    for i := range lam {
        if len(t[i]) < lam[i] && (i == 0 || len(t[i-1]) > len(t[i])) {
            t[i] = append(t[i], k)
            place(k + 1)
            t[i] = t[i][:len(t[i])-1]
        }
    }
}
place(1)
```

Điều kiện trên hàng $i - 1$ giữ cho các ô đã điền là một biểu đồ, nên các cột tăng dần. Các hàng tăng dần vì các số được nối vào theo thứ tự tăng. Phép kiểm thử của gói xác nhận rằng số bảng bằng $f^\lambda$ với mọi $\lambda$ có $n \le 8$.

::: check chk:ytab-opening
1. Hãy liệt kê các bảng chuẩn có hình dạng $(2, 2, 1)$.
2. Cho $t = 13|24$. Hãy tìm $R_t$ và $C_t$.
3. Hãy chứng tỏ rằng $C_t = R_{t'}$, trong đó $t'$ là ảnh phản xạ của $t$ qua đường chéo, một bảng có hình dạng $\lambda'$.
:::
