---
title: Không gian con trên một trường hữu hạn
source: content/D2-combinatorics/04-q-analogues/04-qan-subspaces.md
source_hash: "5c44ba95"
translator: agent
reviewed_by: ""
---

Giá trị của $\binom{4}{2}_q$ tại $q = 2$ là 35, số mặt phẳng đi qua gốc trong $\mathbb{F}_2^4$. Mục này chứng minh sự kiện tổng quát: tại $q = p$, một hệ số nhị thức Gauss đếm các không gian con trên trường $\mathbb{F}_p$. Ta đưa ra hai chứng minh. Chứng minh thứ nhất đếm các cơ sở hai lần. Chứng minh thứ hai phân loại các không gian con theo dạng bậc thang rút gọn của chúng, và các phần tử tự do của các dạng này là các ô của các phân hoạch ở @sec:qan-partitions-in-box.

## Trường có p phần tử

Cho $p$ là một số nguyên tố. Các số nguyên modulo $p$, viết là $0, 1, \dots, p - 1$, với phép cộng và phép nhân modulo $p$, tạo thành một [trường]{.idx} $\mathbb{F}_p$ theo nghĩa của @def:field. Quy tắc duy nhất cần đến số nguyên tố là phần tử nghịch đảo: mỗi $a$ với $1 \le a \le p - 1$ có $\gcd(a, p) = 1$, nên nó có nghịch đảo modulo $p$ theo @prop:inverse-mod-n. A1 đã làm việc với $\mathbb{F}_2$, và chỉ ra rằng phép khử, hạng và cơ sở hoạt động trên mọi trường với cùng các chứng minh.

Không gian $\mathbb{F}_p^n$ gồm các cột $n$ phần tử của $\mathbb{F}_p$ có $p^n$ vectơ. Một không gian con $U$ có số chiều $k$ có một cơ sở $\mathbf{u}_1, \dots, \mathbf{u}_k$, và mỗi vectơ của $U$ bằng $c_1 \mathbf{u}_1 + \dots + c_k \mathbf{u}_k$ với đúng một cách chọn các hệ số (@prop:unique-combination). Mỗi hệ số có $p$ cách chọn, nên
$$ |U| = p^{\dim U} . $$ {#eq:qan-subspace-size}
Các không gian con số chiều 1 là các đường thẳng $\{c \mathbf{v} : c \in \mathbb{F}_p\}$ với $\mathbf{v} \ne \mathbf{0}$. Mỗi đường thẳng chứa $p - 1$ vectơ khác không, và mỗi vectơ khác không nằm trên đúng một đường thẳng, nên $\mathbb{F}_p^n$ có $(p^n - 1)/(p - 1) = [n]_p$ đường thẳng.

## Cơ sở có thứ tự

::: theorem thm:qan-gl-order (Cơ sở có thứ tự)
Cho $0 \le k \le n$. Số dãy $(\mathbf{v}_1, \dots, \mathbf{v}_k)$ gồm các vectơ độc lập tuyến tính của $\mathbb{F}_p^n$ là
$$ (p^n - 1)(p^n - p) \cdots (p^n - p^{k-1}) . $$ {#eq:qan-independent}
Với $k = n$ đây là các cơ sở có thứ tự của $\mathbb{F}_p^n$, và số của chúng bằng số ma trận khả nghịch $n \times n$ trên $\mathbb{F}_p$:
$$ |\mathrm{GL}_n(\mathbb{F}_p)| = \prod_{i=0}^{n-1} (p^n - p^i) = p^{\binom{n}{2}} (p - 1)^n \, [n]_p! . $$ {#eq:qan-gl-order}
:::

::: proof
Chọn từng vectơ một. Vectơ $\mathbf{v}_1$ có thể là bất kỳ vectơ khác không nào, có $p^n - 1$ cách. Giả sử $\mathbf{v}_1, \dots, \mathbf{v}_i$ độc lập. Bao tuyến tính của chúng có số chiều $i$, nên có $p^i$ vectơ theo @eq:qan-subspace-size. Dãy vẫn độc lập sau khi thêm $\mathbf{v}_{i+1}$ đúng khi $\mathbf{v}_{i+1}$ nằm ngoài bao tuyến tính: nếu nó nằm ngoài, dùng @prop:add-vector, còn nếu nó nằm trong, nó là một tổ hợp của các vectơ kia. Vậy có $p^n - p^i$ cách chọn $\mathbf{v}_{i+1}$, bất kể các lựa chọn trước đó. Nhân các số cách chọn với $i = 0, \dots, k - 1$.

Một ma trận vuông khả nghịch đúng khi các cột của nó tạo thành một cơ sở, nên các ma trận khả nghịch tương ứng với các cơ sở có thứ tự, theo từng cột. Với dạng cuối của @eq:qan-gl-order, viết $p^n - p^i = p^i (p - 1) [n - i]_p$ và nhân theo $i$: các lũy thừa $p^i$ cho $p^{0 + 1 + \dots + (n - 1)}$, và các thừa số $[n - i]_p$ cho $[n]_p!$.
:::

::: lean thm:qan-gl-order
:::

Với $n = 2$ định lý cho $(p^2 - 1)(p^2 - p)$ ma trận khả nghịch, tức là $6$ khi $p = 2$ và $48$ khi $p = 3$. Tập các ma trận khả nghịch $n \times n$ trên một trường $F$, với phép nhân ma trận, là [nhóm tuyến tính tổng quát]{.idx} $\mathrm{GL}_n(F)$ của A3.

## Đếm các không gian con

::: theorem thm:qan-subspace-count (Không gian con trên $\mathbb{F}_p$) {lean="none: needs the count of subspaces by ordered bases with `GL_k`, long"}
Với $0 \le k \le n$, số không gian con số chiều $k$ của $\mathbb{F}_p^n$ là $\binom{n}{k}_p$, giá trị của hệ số nhị thức Gauss tại $q = p$.
:::

::: proof
Đếm các cặp $(U, (\mathbf{v}_1, \dots, \mathbf{v}_k))$ gồm một không gian con $U$ số chiều $k$ và một cơ sở có thứ tự của $U$. Mỗi dãy $k$ vectơ độc lập là cơ sở có thứ tự của đúng một $U$, là bao tuyến tính của nó. Vậy số cặp là @eq:qan-independent. Mặt khác, mỗi $U$ có cùng số cơ sở có thứ tự với $\mathbb{F}_p^k$, vì tọa độ theo một cơ sở cố định đồng nhất $U$ với $\mathbb{F}_p^k$. Số này là $(p^k - 1)(p^k - p) \cdots (p^k - p^{k-1})$ theo @thm:qan-gl-order. Chia ra:
$$ \prod_{i=0}^{k-1} \frac{p^n - p^i}{p^k - p^i} = \prod_{i=0}^{k-1} \frac{p^{n-i} - 1}{p^{k-i} - 1} = \frac{[n]_p \, [n - 1]_p \cdots [n - k + 1]_p}{[k]_p \, [k - 1]_p \cdots [1]_p} = \binom{n}{k}_p . $$
Bước cuối nhân cả tử và mẫu với $[n - k]_p!$.
:::

Với $p = 2$ và $n = 3$ định lý cho $\binom{3}{1}_2 = 7$ đường thẳng và $\binom{3}{2}_2 = 7$ mặt phẳng. @fig:qan-fano vẽ chúng. Mỗi đường thẳng $\{\mathbf{0}, \mathbf{v}\}$ là một điểm, mang tên $\mathbf{v}$. Mỗi mặt phẳng chứa ba vectơ khác không, và được vẽ thành một đường thẳng hoặc một đường tròn đi qua ba điểm. Hình này là [mặt phẳng Fano]{.idx}. Hai điểm bất kỳ nằm trên đúng một đường, và hai đường bất kỳ gặp nhau tại đúng một điểm.

::: figure fig:qan-fano {fig=d2-qan-fano width=0.7}
7 không gian con số chiều 1 của $\mathbb{F}_2^3$ vẽ thành các điểm, và 7 không gian con số chiều 2 vẽ thành sáu đường thẳng và một đường tròn được tô màu. Một điểm nằm trên một đường khi không gian con số chiều 1 nằm trong không gian con số chiều 2. Đường tròn là mặt phẳng $x_1 + x_2 + x_3 = 0$.
:::

## Dạng bậc thang rút gọn và phân hoạch

Chứng minh thứ nhất dùng phép chia. Chứng minh thứ hai tìm ra các hệ số của $\binom{n}{k}_q$ ngay bên trong các không gian con, bằng cách gọi tên mỗi không gian con bằng một ma trận.

Cho $U$ là một không gian con số chiều $k$ của $\mathbb{F}_p^n$. Viết các vectơ của một cơ sở của $U$ thành các hàng của một ma trận $k \times n$ $A$. Không gian hàng của nó là $U$ và hạng của nó là $k$. Rút gọn hàng trên $\mathbb{F}_p$ biến $A$ thành một ma trận $R$ ở dạng bậc thang rút gọn (@thm:rref-exists). Các phép biến đổi hàng không thay đổi không gian hàng, nên $R$ là một ma trận $k \times n$ ở dạng bậc thang rút gọn với $k$ phần tử trụ và không gian hàng $U$.

Ma trận $R$ chỉ phụ thuộc vào $U$. Cho $R'$ là một ma trận thứ hai như vậy. Xếp $R$ lên trên $R'$ thành một ma trận $B$ có $2k$ hàng. Mỗi hàng của $R'$ nằm trong $U$, nên nó là một tổ hợp của các hàng của $R$, và các phép biến đổi hàng đưa nó về không. Vậy $B$ có dạng bậc thang rút gọn là $R$ đặt trên $k$ hàng không. Đổi chỗ hai khối và khử các hàng của $R$: cùng ma trận $B$ đó cũng có dạng bậc thang rút gọn là $R'$ đặt trên các hàng không. Dạng bậc thang rút gọn là duy nhất (@thm:rref-unique), nên $R' = R$. Ngược lại, mỗi ma trận $k \times n$ ở dạng bậc thang rút gọn với $k$ phần tử trụ là ma trận của không gian hàng của nó. Ta có một song ánh
$$ \begin{aligned} &\{\text{không gian con số chiều } k \text{ của } \mathbb{F}_p^n\} \\ &\longleftrightarrow \{k \times n \text{-ma trận trên } \mathbb{F}_p \text{ ở dạng bậc thang rút gọn với } k \text{ phần tử trụ}\} . \end{aligned} $$ {#eq:qan-rref-bijection}

Bây giờ phân loại các ma trận này theo các cột trụ $c_1 < c_2 < \dots < c_k$. Dạng bậc thang rút gọn cố định phần lớn các phần tử. Hàng $i$ có số 1 ở cột $c_i$, các số không ở bên trái nó, và các số không ở các cột trụ khác. Các phần tử còn lại của hàng $i$ nằm bên phải $c_i$, trong các cột không chứa phần tử trụ. Các phần tử này là tự do: mỗi cách chọn chúng cho một ma trận ở dạng bậc thang rút gọn với cùng các phần tử trụ.

::: proposition prop:qan-rref-cells (Các phần tử tự do tạo thành một phân hoạch) {lean="none: needs reduced echelon forms, not in Mathlib"}
Cho $1 \le c_1 < \dots < c_k \le n$, và gọi $\lambda_i$ là số phần tử tự do ở hàng $i$ của một ma trận $k \times n$ ở dạng bậc thang rút gọn với các cột trụ $c_1, \dots, c_k$. Khi đó
$$ \lambda_i = (n - k) - (c_i - i) , $$ {#eq:qan-free-row}
và $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_k \ge 0$ là một phân hoạch nằm vừa hộp $k \times (n - k)$. Ánh xạ từ các tập cột trụ đến các phân hoạch này là một song ánh.
:::

::: proof
Có $n - k$ cột không có phần tử trụ. Có $c_i - 1$ cột nằm bên trái $c_i$, và $i - 1$ cột trong số đó chứa các phần tử trụ $c_1, \dots, c_{i-1}$. Vậy có $c_i - i$ cột không có phần tử trụ nằm bên trái $c_i$, và $(n - k) - (c_i - i)$ cột còn lại nằm bên phải nó. Điều này chứng minh @eq:qan-free-row. Vì $c_{i+1} \ge c_i + 1$, số $c_i - i$ không giảm theo $i$, nên $\lambda_i$ không tăng. Mỗi $\lambda_i$ nằm giữa $0$ và $n - k$, nên $\lambda$ nằm vừa hộp. Ngược lại, $c_i = (n - k) - \lambda_i + i$ cho lại các phần tử trụ từ $\lambda$, và với mỗi phân hoạch trong hộp các số này tăng dần và nằm trong $[n]$.
:::

@fig:qan-rref cho thấy sáu dạng với $k = 2$ và $n = 4$. Các phần tử tự do của mỗi dạng, dời về cuối bên phải hàng của chúng, lấp đầy biểu đồ Ferrers của $\lambda$. Số phần tử tự do là $4, 3, 2, 2, 1, 0$, kích thước của sáu phân hoạch trong hộp $2 \times 2$ của @fig:qan-opening.

::: figure fig:qan-rref {fig=d2-qan-rref width=1.0}
Sáu ma trận $2 \times 4$ ở dạng bậc thang rút gọn với hai phần tử trụ, mỗi ma trận ứng với một cặp cột trụ. Các phần tử trụ bằng 1, các ô trống bằng 0, và các dấu sao được tô màu là các phần tử tự do. Dưới mỗi dạng là số ma trận có dạng đó trên $\mathbb{F}_q$.
:::

Mệnh đề cho một chứng minh thứ hai của @thm:qan-subspace-count. Theo @eq:qan-rref-bijection, số không gian con bằng số ma trận ở dạng bậc thang rút gọn với $k$ phần tử trụ. Một dạng với phân hoạch $\lambda$ có $|\lambda|$ phần tử tự do, mỗi phần tử có $p$ giá trị, nên
$$ \#\{\text{không gian con số chiều } k \text{ của } \mathbb{F}_p^n\} = \sum_{\lambda \text{ nằm vừa hộp } k \times (n - k)} p^{|\lambda|} = \binom{n}{k}_p , $$
theo @thm:qan-partitions-in-box. Chứng minh thứ hai nói nhiều hơn chứng minh thứ nhất. Hệ số của $p^m$ là số dạng có $m$ phần tử tự do. Vậy các không gian con chia thành các lớp, mỗi lớp ứng với một phân hoạch $\lambda$ trong hộp, và lớp của $\lambda$ có đúng $p^{|\lambda|}$ phần tử. Các lớp này là các ô Schubert của không gian của mọi không gian con số chiều $k$.

## Kiểm tra bằng máy tính

Phép đếm của @thm:qan-subspace-count có thể được kiểm tra mà không cần lý thuyết: liệt kê mọi tập $k$ vectơ, rút gọn hàng từng tập, và thu thập các dạng bậc thang rút gọn khác nhau có hạng $k$. Theo @eq:qan-rref-bijection mỗi không gian con xuất hiện đúng một lần trong tập thu được.

::: algorithm alg:qan-rref-enumerate (Đếm không gian con qua dạng bậc thang)
1. đầu vào: một số nguyên tố $p$ và các số nguyên $0 \le k \le n$
2. $\mathcal{R} \leftarrow \varnothing$, một tập các ma trận
3. với mỗi tập $\{\mathbf{v}_1, \dots, \mathbf{v}_k\}$ gồm $k$ vectơ khác không phân biệt của $\mathbb{F}_p^n$:
4. | $A \leftarrow$ ma trận $k \times n$ với các hàng $\mathbf{v}_1, \dots, \mathbf{v}_k$
5. | $R \leftarrow$ dạng bậc thang rút gọn của $A$ trên $\mathbb{F}_p$
6. | nếu $R$ có $k$ phần tử trụ: thêm $R$ vào $\mathcal{R}$
7. trả về $|\mathcal{R}|$
:::

Mỗi không gian con số chiều $k$ có một cơ sở gồm $k$ vectơ khác không phân biệt, nên nó được tìm thấy, và hai tập vectơ cho cùng một $R$ đúng khi chúng sinh ra cùng một không gian con. Chương trình `CountSubspaces` của `examples/D2/qbinom` chạy thuật toán. Phép rút gọn hàng của nó chia cho một phần tử trụ bằng cách nhân với $a^{p-2}$ modulo $p$, là nghịch đảo theo định lý Fermat nhỏ.

```go file=examples/D2/qbinom/qbinom.go region=rref
for c := 0; c < n && r < len(a); c++ {
    piv := -1
    for i := r; i < len(a); i++ {
        if a[i][c] != 0 {
            piv = i
            break
        }
    }
    if piv < 0 {
        continue // no pivot in column c
    }
    a[r], a[piv] = a[piv], a[r]
    inv := inverse(a[r][c], p)
    for j := range a[r] {
        a[r][j] = a[r][j] * inv % p // the pivot becomes 1
    }
    for i := range a {
        if i != r && a[i][c] != 0 {
            f := a[i][c]
            for j := range a[i] {
                a[i][j] = ((a[i][j]-f*a[r][j])%p + p) % p
            }
        }
    }
    r++
}
```

Các phép thử so sánh `CountSubspaces` với $\binom{n}{k}_p$ với $p = 2, 3$ và $n \le 4$. Với $p = 3$, $n = 4$ và $k = 2$ thuật toán rút gọn $\binom{80}{2} = 3160$ cặp vectơ và tìm ra 130 không gian con. Một phép thử thứ hai đếm các ma trận khả nghịch trên $\mathbb{F}_p$ bằng cách liệt kê mọi ma trận, và so sánh kết quả với @eq:qan-gl-order.

Các chứng minh của mục này chỉ dùng kích thước $p$ của trường và các quy tắc của trường. A5 chứng minh rằng với mỗi lũy thừa nguyên tố $q$ có một trường hữu hạn gồm $q$ phần tử, và mọi kết quả vẫn đúng khi thay $p$ bằng $q$. Theo nghĩa này, biến $q$ của một $q$-tương tự là kích thước của một trường hữu hạn.

::: check chk:qan-subspaces
1. Có bao nhiêu ma trận khả nghịch $3 \times 3$ trên $\mathbb{F}_2$?
2. Tìm dạng bậc thang rút gọn của mặt phẳng trong $\mathbb{F}_2^3$ sinh bởi $(1, 1, 0)$ và $(0, 1, 1)$, và phân hoạch của nó.
3. $\mathbb{F}_3^4$ có bao nhiêu không gian con số chiều 2 với các cột trụ 1 và 3?
:::
