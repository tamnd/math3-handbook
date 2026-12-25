---
title: "Nhóm con Young và môđun hoán vị"
source: content/A8-representations-of-finite-groups/08-symmetric-group/02-symr-young-modules.md
source_hash: "6a2056db"
translator: agent
reviewed_by: ""
---

Nhóm $S_n$ có một biểu diễn hoán vị ứng với mỗi cách cắt $\{1, \dots, n\}$ thành các khối có cỡ cho trước. Các biểu diễn này dễ viết ra, và đặc trưng của chúng dễ tính. Mục này dựng chúng.

## Nhóm con Young

Cho $\lambda = (\lambda_1, \dots, \lambda_k)$ là một phân hoạch của $n$. Cắt $\{1, \dots, n\}$ thành các khối gồm các số liên tiếp
$$ R_1 = \{1, \dots, \lambda_1\}, \quad R_2 = \{\lambda_1 + 1, \dots, \lambda_1 + \lambda_2\}, \quad \dots, \quad R_k . $$

::: definition def:symr-young-subgroup (Nhóm con Young)
**Nhóm con Young** $S_\lambda$ là nhóm con gồm các hoán vị $\sigma \in S_n$ thỏa $\sigma(R_i) = R_i$ với $i = 1, \dots, k$.
:::

::: lean def:symr-young-subgroup
:::

Một hoán vị trong $S_\lambda$ là một danh sách các hoán vị của các khối, mỗi khối một hoán vị. Vậy $S_\lambda \cong S_{\lambda_1} \times \dots \times S_{\lambda_k}$, và $|S_\lambda| = \lambda_1! \cdots \lambda_k!$. Chẳng hạn, $S_{(n)} = S_n$, $S_{(1^n)} = 1$, và $S_{(2, 2)} = \{1, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$. Nếu $B_1, \dots, B_k$ là các khối bất kỳ cắt $\{1, \dots, n\}$ với $|B_i| = \lambda_i$, hãy chọn $s \in S_n$ với $s(R_i) = B_i$. Khi đó nhóm con ổn định của mọi $B_i$ là $sS_\lambda s^{-1}$. Vậy thứ tự của các khối và việc chọn phần tử của chúng chỉ thay $S_\lambda$ bằng một liên hợp.

## Tabloid

Một cách điền biểu đồ của $\lambda$ đặt các số $1, \dots, n$ vào các ô của nó, mỗi ô một số. Nhóm $S_n$ tác động lên các cách điền: $\sigma t$ thay mỗi phần tử $a$ của $t$ bằng $\sigma(a)$.

::: definition def:symr-tabloid (Tabloid)
Hai cách điền của $\lambda$ là tương đương hàng nếu mỗi hàng của cách điền này chứa cùng một tập số như hàng tương ứng của cách điền kia. Một **tabloid** có dạng $\lambda$ là một lớp các cách điền tương đương hàng. Ta viết $\{t\}$ cho tabloid của một cách điền $t$.
:::

::: lean def:symr-tabloid
:::

Vậy một tabloid là một danh sách $(T_1, \dots, T_k)$ các tập rời nhau với $|T_i| = \lambda_i$ phủ $\{1, \dots, n\}$: đó là các hàng của một cách điền, không có thứ tự bên trong mỗi hàng. Ta vẽ nó như cách điền chỉ có các đường kẻ giữa các hàng. Quy tắc $\sigma\{t\} = \{\sigma t\}$ được định nghĩa tốt, vì $\sigma$ biến các hàng bằng nhau thành các hàng bằng nhau. Số tabloid có dạng $\lambda$ là hệ số đa thức
$$ \frac{n!}{\lambda_1!\, \lambda_2! \cdots \lambda_k!} , $$
vì $n!$ cách điền chia thành các lớp, mỗi lớp gồm $\lambda_1! \cdots \lambda_k!$ cách điền. @fig:symr-tabloids vẽ $6$ tabloid có dạng $(2, 2)$.

::: figure fig:symr-tabloids {fig=a8-symr-tabloids width=0.95}
Sáu tabloid có dạng $(2, 2)$. Mỗi tabloid là một cách chọn hai số của hàng trên, và hai số còn lại tạo thành hàng dưới. Tabloid $\{1, 2\}$ trên $\{3, 4\}$ bị $S_{(2, 2)}$ giữ cố định, và quỹ đạo của nó dưới $S_4$ gồm cả sáu tabloid.
:::

## Các môđun hoán vị

::: definition def:symr-permutation-module (Môđun hoán vị Young)
**Môđun hoán vị Young** $M^\lambda$ là biểu diễn hoán vị của $S_n$ trên các tabloid có dạng $\lambda$, trên $\mathbb{C}$ (@def:rgal-permutation). Đặc trưng của nó được viết là $\xi^\lambda$.
:::

::: lean def:symr-permutation-module
:::

Tác động lên các tabloid là bắc cầu, vì $S_n$ bắc cầu trên các cách điền. Tabloid $\{t_0\}$ có các hàng $R_1, \dots, R_k$ có nhóm con ổn định $S_\lambda$. Theo @prop:indr-induced-perm,
$$ M^\lambda \cong \operatorname{Ind}_{S_\lambda}^{S_n} 1, \qquad \xi^\lambda = \operatorname{Ind}_{S_\lambda}^{S_n} 1, \qquad \dim M^\lambda = \frac{n!}{\lambda_1! \cdots \lambda_k!} . $$
Theo @def:indr-permutation-character, $\xi^\lambda(\sigma)$ là số tabloid mà $\sigma$ giữ cố định. Một tabloid $(T_1, \dots, T_k)$ bất động đúng khi $\sigma(T_i) = T_i$ với mọi $i$, tức là khi mỗi $T_i$ là một hợp các chu trình của $\sigma$. Vậy $\xi^\lambda(\sigma)$ là số cách xếp các chu trình của $\sigma$ vào $k$ hàng, sao cho các chu trình ở hàng $i$ có tổng độ dài $\lambda_i$.

Ba trường hợp đã quen thuộc. Một tabloid có dạng $(n)$ có một hàng, nên $M^{(n)}$ là biểu diễn tầm thường. Một tabloid có dạng $(n - 1, 1)$ được xác định bởi phần tử ở hàng thứ hai của nó, nên $M^{(n - 1, 1)}$ là biểu diễn hoán vị $\mathbb{C}^n$, và $\xi^{(n - 1, 1)}$ là số điểm bất động. Một tabloid có dạng $(1^n)$ là một cách điền, nên $M^{(1^n)}$ là biểu diễn chính quy.

Lấy $\lambda = (2, 2)$ và các lớp của $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ và $(1\ 2\ 3\ 4)$ trong $S_4$. Các chu trình của $(1\ 2)$ là $\{1, 2\}$, $\{3\}$ và $\{4\}$. Chúng xếp vào hai hàng độ dài $2$ theo $2$ cách, với $\{1, 2\}$ ở trên hoặc ở dưới. Phần tử $(1\ 2)(3\ 4)$ cũng cho $2$, và các kiểu chu trình $(3, 1)$ và $(4)$ cho $0$. Vậy
$$ \xi^{(2, 2)} = 6, 2, 2, 0, 0 . $$
Với bảng của @sec:ctab-opening, $\langle \xi^{(2, 2)}, 1 \rangle = (6 + 12 + 6)/24 = 1$, $\langle \xi^{(2, 2)}, \chi_3 \rangle = (18 + 12 - 6)/24 = 1$, $\langle \xi^{(2, 2)}, \chi_2 \rangle = (12 + 12)/24 = 1$, và hai tích còn lại bằng $0$. Vậy $\xi^{(2, 2)} = 1 + \chi_3 + \chi_2$, và tổng các bậc bằng $6$.

::: algorithm alg:symr-young-character (Đặc trưng của một môđun hoán vị Young)
Đầu vào: các phân hoạch $\mu$ và $\rho$ của $n$. Đầu ra: giá trị của $\xi^\mu$ tại một hoán vị có kiểu chu trình $\rho$.

1. Cho hàng $r$ có chỗ trống $\mu_r$.
2. Lần lượt xếp từng chu trình có độ dài $\rho_1, \rho_2, \dots$ vào một hàng còn đủ chỗ trống, theo mọi cách có thể, và giảm chỗ trống của hàng đó.
3. Đếm số cách mà mọi chu trình đều tìm được một hàng.
:::

```go file=examples/A8/symmetric/symmetric.go region=young-character
room := append([]int(nil), mu...)
var count func(i int) int64
count = func(i int) int64 {
    if i == len(rho) {
        return 1
    }
    var s int64
    for r := range room {
        if room[r] >= rho[i] {
            room[r] -= rho[i]
            s += count(i + 1)
            room[r] += rho[i]
        }
    }
    return s
}
return count(0)
```

Tổng chỗ trống là $n$, bằng tổng các độ dài chu trình, nên ở cuối mọi hàng đều đầy. Phép kiểm thử của gói so sánh số đếm với số tabloid mà một hoán vị giữ cố định, với mọi $\mu$ và $\rho$ có $n \le 6$.

::: check chk:symr-young-modules
1. Tính $\dim M^{(3, 2)}$ và giá trị của $\xi^{(3, 2)}$ tại $(1\ 2)$.
2. Chứng minh rằng $\xi^{(n - 1, 1)} = 1 + \chi$ với một đặc trưng bất khả quy $\chi$ khi $n \ge 2$.
3. Vì sao $\xi^\lambda(\sigma) = 0$ khi $\sigma$ có một chu trình dài hơn $\lambda_1$?
:::
