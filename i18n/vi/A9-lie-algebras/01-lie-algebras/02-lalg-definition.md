---
title: "Định nghĩa"
source: content/A9-lie-algebras/01-lie-algebras/02-lalg-definition.md
source_hash: "5f0f39d0"
translator: agent
reviewed_by: ""
---

## Đại số Lie

Trong cuốn sách này $k$ là một trường. Từ Chương 4 trở đi nó là $\mathbb{C}$, trừ khi một mục nói khác.

::: definition def:lalg-lie-algebra (Đại số Lie)
Một **đại số Lie trên một trường** $k$ là một không gian vectơ $L$ trên $k$ với một ánh xạ song tuyến tính $L \times L \to L$, $(x, y) \mapsto [x, y]$, gọi là móc, sao cho với mọi $x, y, z \in L$:

1. $[x, x] = 0$;
2. $[x, [y, z]] + [y, [z, x]] + [z, [x, y]] = 0$.
:::

::: lean def:lalg-lie-algebra
:::

Quy tắc 2 là đồng nhất thức Jacobi. Ta nói gọn là đại số Lie, và số chiều của nó hữu hạn trừ khi ta nói khác. Quy tắc 1 cho tính phản giao hoán: khai triển $[x + y, x + y] = 0$ để được $[y, x] = -[x, y]$. Nếu đặc số của $k$ khác $2$, điều ngược lại cũng đúng, vì $[x, x] = -[x, x]$ cho $[x, x] = 0$. Với tính phản giao hoán, đồng nhất thức Jacobi có dạng
$$ [x, [y, z]] = [[x, y], z] + [y, [x, z]] . $$ {#eq:lalg-jacobi-leibniz}
Vậy ánh xạ $z \mapsto [x, z]$ tuân theo một quy tắc tích. Mục 1.6 gọi các ánh xạ như vậy là [[lie-derivation>|phép suy dẫn]].

::: pitfall
Trong đặc số $2$, tính phản giao hoán yếu hơn quy tắc 1. Phép nhân $[x, y] = xy$ trên trường $\mathbb{F}_2$ thỏa mãn $[y, x] = -[x, y]$, vì $-1 = 1$. Nhưng $[1, 1] = 1 \ne 0$, nên đây không phải là một đại số Lie. Quy tắc 1 là tiên đề trong mọi đặc số.
:::

$\mathbb{R}^3$ với tích có hướng là một đại số Lie thực, theo @prop:cross-rules và @eq:lalg-cross-jacobi. Các ma trận $n \times n$ với $[X, Y] = XY - YX$ tạo thành một đại số Lie trên mọi trường.

::: definition def:lalg-abelian (Đại số Lie abel)
Một đại số Lie $L$ là một **đại số Lie abel** nếu $[x, y] = 0$ với mọi $x, y \in L$.
:::

::: lean def:lalg-abelian
:::

Mọi đại số Lie có số chiều $1$ là abel, vì $[ax, bx] = ab[x, x] = 0$.

## Hằng số cấu trúc

::: definition def:lalg-structure-constants (Hằng số cấu trúc)
Cho $x_1, \dots, x_n$ là một cơ sở của một đại số Lie $L$. Các **hằng số cấu trúc** của $L$ trong cơ sở này là các vô hướng $c_{ij}^{k}$ với $[x_i, x_j] = \sum_{k=1}^{n} c_{ij}^{k} x_k$ khi $1 \le i, j \le n$.
:::

::: lean def:lalg-structure-constants
:::

Do tính song tuyến tính các hằng số này quyết định móc. Quy tắc 1 cho $c_{ii}^{k} = 0$ và $c_{ji}^{k} = -c_{ij}^{k}$, và quy tắc 2 là một hệ phương trình bậc $2$ theo chúng. Tích có hướng có $c_{12}^{3} = c_{23}^{1} = c_{31}^{2} = 1$, các số đối cho các cặp đổi chỗ, và $0$ cho phần còn lại.

::: proposition prop:lalg-jacobi-basis (Đồng nhất thức Jacobi trên một cơ sở) {lean="none: a check on structure constants in a chosen basis; Mathlib has no structure constants for Lie algebras"}
Cho $L$ là một không gian vectơ với cơ sở $x_1, \dots, x_n$, và với một ánh xạ song tuyến tính $[\,\cdot\,, \cdot\,]$ sao cho $[x, x] = 0$ với mọi $x \in L$. Nếu đồng nhất thức Jacobi đúng với $x_i$, $x_j$, $x_k$ mỗi khi $i < j < k$, thì nó đúng với mọi $x, y, z \in L$, và $L$ là một đại số Lie. Nói riêng, nếu $n \le 2$ thì $L$ là một đại số Lie.
:::

::: proof
Đặt $J(x, y, z) = [x, [y, z]] + [y, [z, x]] + [z, [x, y]]$. Nó tuyến tính theo từng biến trong ba biến, và $J(x, y, z) = J(y, z, x)$. Trong $J(x, x, z) = [x, [x, z]] + [x, [z, x]] + [z, [x, x]]$ hai số hạng đầu triệt tiêu và số hạng thứ ba bằng $0$. Nhờ phép dịch vòng, $J$ triệt tiêu mỗi khi hai chữ bằng nhau, nên nó đổi dấu khi hai chữ đổi chỗ. Viết $x = \sum a_i x_i$, $y = \sum b_j x_j$ và $z = \sum c_k x_k$. Khi đó $J(x, y, z) = \sum_{i, j, k} a_i b_j c_k J(x_i, x_j, x_k)$. Mọi số hạng là $0$ hoặc $\pm J(x_p, x_q, x_r)$ với $p < q < r$, và cái sau bằng $0$ theo giả thiết. Nếu $n \le 2$, không có bộ ba nào như vậy.
:::

Vậy số chiều $3$ cần một phép thử, và các ma trận $3 \times 3$ có vết $0$, với số chiều $8$, cần $\binom{8}{3} = 56$ phép thử. Mục 1.3 gọi đại số này là $\mathfrak{sl}_3$.

::: algorithm alg:lalg-structure-constants (Các hằng số cấu trúc của một đại số Lie các ma trận)
Đầu vào: các ma trận $n \times n$ độc lập tuyến tính $B_1, \dots, B_m$ có phần tử hữu tỉ. Đầu ra: các hằng số cấu trúc $c_{ij}^{k}$ của không gian sinh $L$ của chúng, hoặc câu trả lời rằng $L$ không đóng với móc.

1. viết mỗi $B_k$ thành một cột $n^2$ phần tử, và gọi $M$ là ma trận $n^2 \times m$ gồm các cột này.
2. với mỗi cặp $i, j$, tính $[B_i, B_j] = B_i B_j - B_j B_i$ và viết nó thành một cột $b$ có $n^2$ phần tử.
3. giải $M c = b$ bằng rút gọn theo hàng trên $\mathbb{Q}$. Nếu không có nghiệm, báo rằng $L$ không đóng, và dừng lại.
4. ghi lại nghiệm thành $c_{ij}^{1}, \dots, c_{ij}^{m}$.
:::

Với không gian sinh bởi $E_{12}$ và $E_{21}$ nó dừng ở bước 3, vì $E_{11} - E_{22}$ không nằm trong đó.

::: algorithm alg:lalg-jacobi (Đồng nhất thức Jacobi trên mọi bộ ba vectơ cơ sở)
Đầu vào: các hằng số cấu trúc $c_{ij}^{k}$ với $1 \le i, j, k \le n$. Đầu ra: số các bộ ba có thứ tự gồm các vectơ cơ sở đã thử, và số bộ ba mà trên đó đồng nhất thức Jacobi sai.

1. với mỗi bộ ba $(i, j, k)$, tính $[x_i, [x_j, x_k]]$, $[x_j, [x_k, x_i]]$ và $[x_k, [x_i, x_j]]$ theo quy tắc $[u, v] = \sum_{a, b, l} u_a v_b c_{ab}^{l} x_l$.
2. cộng ba vectơ ấy, và đếm bộ ba là sai nếu một tọa độ nào đó của tổng khác $0$.
:::

Lấy cơ sở của $\mathfrak{sl}_3$ gồm sáu đơn vị $E_{ij}$ với $i \ne j$ và hai hiệu $E_{11} - E_{22}$ và $E_{22} - E_{33}$. Bảng của nó đạt trên cả $512$ bộ ba. Bây giờ thay đổi một hằng số: đặt $[E_{12}, E_{21}] = 2(E_{11} - E_{22})$ thay cho $E_{11} - E_{22}$, và sửa $[E_{21}, E_{12}]$ cho khớp. Bảng mới vẫn phản giao hoán, nhưng đồng nhất thức Jacobi sai trên $36$ trong số $512$ bộ ba.

```go file=examples/A9/brackets/brackets.go region=jacobi
n := len(t)
for i := range n {
    for j := range n {
        for k := range n {
            x, y, z := unitVec(n, i), unitVec(n, j), unitVec(n, k)
            a := bracketVec(t, x, bracketVec(t, y, z)) // [x, [y, z]]
            b := bracketVec(t, y, bracketVec(t, z, x)) // [y, [z, x]]
            c := bracketVec(t, z, bracketVec(t, x, y)) // [z, [x, y]]
            checked++
            for l := range n {
                s := new(big.Rat).Add(a[l], b[l])
                if s.Add(s, c[l]).Sign() != 0 {
                    failed++
                    break
                }
            }
        }
    }
}
return checked, failed
```

## Hai nguồn đại số Lie

Nhớ lại từ A6 rằng một đại số $A$ trên $k$ là một vành với một cấu trúc không gian vectơ tương thích (@def:tnsm-algebra).

::: proposition prop:lalg-associative (Đại số kết hợp là đại số Lie)
Cho $A$ là một đại số kết hợp trên $k$. Khi đó $A$ với móc $[a, b] = ab - ba$ là một đại số Lie trên $k$. Nó là abel khi và chỉ khi $A$ giao hoán.
:::

::: proof
Móc là song tuyến tính, và $[a, a] = 0$. Đồng nhất thức Jacobi là phép khai triển của Mục 1.1, vốn chỉ dùng tính song tuyến tính và tính kết hợp. Cuối cùng, $[a, b] = 0$ có nghĩa là $ab = ba$.
:::

::: lean prop:lalg-associative
:::

Đại số Weyl $A_1(k)$ của @def:lmod-weyl-algebra cho một đại số Lie vô hạn chiều, với $[\partial, X] = 1$ theo @eq:lmod-weyl. Một không gian con đóng với $ab - ba$ cũng là một đại số Lie, ngay cả khi nó không đóng với $ab$, như các ma trận có vết $0$ cho thấy.

## Số chiều hai

::: proposition prop:lalg-dim-two (Các đại số Lie có số chiều 2) {lean="none: a classification up to isomorphism; Mathlib has no classification of Lie algebras of small dimension"}
Cho $L$ là một đại số Lie có số chiều $2$ trên $k$. Hoặc $L$ là abel, hoặc $L$ có một cơ sở $x, y$ với $[x, y] = y$. Hai đại số Lie thuộc loại thứ hai thì [[lie-algebra-homomorphism>|đẳng cấu]], và không đại số nào trong chúng đẳng cấu với đại số abel.
:::

::: proof
Cho $u, v$ là một cơ sở của $L$, và viết $[u, v] = \alpha u + \beta v$. Mọi móc trong $L$ là một bội của $[u, v]$, nên $L$ là abel nếu $\alpha = \beta = 0$.

Giả sử $\beta \ne 0$. Đặt $x = \beta^{-1} u$ và $y = \alpha u + \beta v = [u, v]$. Ma trận tọa độ của $x$, $y$ có định thức $1$, nên $x, y$ là một cơ sở, và $[x, y] = \beta^{-1}[u, \alpha u + \beta v] = \beta^{-1} \beta [u, v] = y$.

Giả sử $\beta = 0$ và $\alpha \ne 0$. Đặt $x = -\alpha^{-1} v$ và $y = u$. Chúng tạo thành một cơ sở, và $[x, y] = -\alpha^{-1}[v, u] = \alpha^{-1}[u, v] = \alpha^{-1} \alpha u = y$.

Nếu $[x, y] = y$ và $[x', y'] = y'$, ánh xạ tuyến tính với $x \mapsto x'$ và $y \mapsto y'$ giữ nguyên móc. Một song ánh tuyến tính giữ nguyên móc thì giữ các móc bằng không, nên đại số abel không đẳng cấu với đại số kia.
:::

Đại số với $[x, y] = y$ tồn tại trên mọi trường, theo @prop:lalg-jacobi-basis, và nằm trong các ma trận với $x = E_{11}$, $y = E_{12}$. Ánh xạ $z \mapsto [x, z]$ là phép chiếu lên đường thẳng $ky$ dọc theo đường thẳng $kx$ (@fig:lalg-dim-two).

::: figure fig:lalg-dim-two {fig=a9-lalg-dim-two width=0.85}
Ánh xạ $z \mapsto [x, z]$ trên mặt phẳng với cơ sở $x$, $y$. Trong đại số abel (trái) nó đưa mọi vectơ về $0$. Trong đại số với $[x, y] = y$ (phải) nó đưa $ax + by$ đến $by$.
:::

::: check chk:lalg-definition
1. Trên một trường có đặc số khác $2$, chứng minh rằng một móc phản giao hoán có $[x, x] = 0$.
2. Bạn phải thử bao nhiêu bộ ba để kiểm tra đồng nhất thức Jacobi trong một đại số Lie có số chiều $4$?
3. Trong đại số với $[x, y] = y$, tính $[2x + y, x - y]$.
:::
