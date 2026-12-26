---
title: Các song ánh giữa các phân hoạch
source: content/D2-combinatorics/05-partition-identities/02-ptid-bijections.md
source_hash: "410e9131"
translator: agent
reviewed_by: ""
---

Hai lớp phân hoạch có cùng hàm sinh thì có cùng số phần tử ở mỗi kích thước. Một phép tính với chuỗi chứng minh điều này, nhưng nó không cho một ánh xạ nào từ lớp này sang lớp kia. Một song ánh cho nhiều hơn. Nó giải thích đẳng thức, nó thường theo dõi được các thống kê khác, và một chương trình có thể chạy nó. Mục này đưa ra ba song ánh: phép liên hợp, một ánh xạ của Glaisher với mỗi $k \ge 2$, và một ánh xạ của Sylvester cho các phần lẻ và các phần phân biệt.

## Phép liên hợp

Phép liên hợp là song ánh đầu tiên giữa các phân hoạch. Nó lấy đối xứng biểu đồ Ferrers qua đường chéo, và nó đổi chỗ số phần với phần lớn nhất (@thm:conjugate-partition). Ta đã dùng nó trong @prop:ptid-at-most-k-parts, và hình vuông Durfee của @def:ptid-durfee-square đối xứng qua nó. Một phân hoạch với $\lambda' = \lambda$ là tự liên hợp (@ex:ptn-self-conjugate). Hình vuông Durfee chia một phân hoạch tự liên hợp thành hình vuông và hai mảnh là liên hợp của nhau, và @exr:ptid-self-conjugate đếm các phân hoạch này theo hai cách.

## Song ánh của Glaisher với mỗi k

@thm:odd-equals-distinct nói rằng một số có bao nhiêu phân hoạch thành các phần lẻ thì có bấy nhiêu phân hoạch thành các phần phân biệt. Chứng minh của nó so sánh hai tích, và ánh xạ của Glaisher ở D1 Chương 7 cho một song ánh (@fig:gf-glaisher). Cả hai đều có một dạng với mỗi $k \ge 2$. Một phần chia hết cho $k$ hoặc không, và nó xuất hiện ít hơn $k$ lần hoặc không. Với $k = 2$, các phân hoạch không có phần chẵn nào là các phân hoạch thành các phần lẻ, và các phân hoạch không có phần nào xuất hiện hai lần là các phân hoạch thành các phần phân biệt.

::: proposition prop:ptid-k-regular (Các phần không chia hết cho k)
Cho $k \ge 2$. Khi đó
$$ \prod_{j \ge 1} \frac{1 - q^{kj}}{1 - q^j} = \prod_{k \nmid j} \frac{1}{1 - q^j} . $$ {#eq:ptid-k-regular}
Vậy với mỗi $n$, các phân hoạch của $n$ trong đó không phần nào xuất hiện từ $k$ lần trở lên nhiều như các phân hoạch của $n$ không có phần nào chia hết cho $k$.
:::

::: proof
Tử số $(q^k; q^k)_\infty$ là tích của các thừa số $1 - q^m$ trên các bội $m$ của $k$. Chúng triệt tiêu các thừa số của $(q; q)_\infty$ với $k \mid j$, và các thừa số với $k \nmid j$ còn lại. Ở vế trái, mỗi thừa số là $(1 - q^{kj})/(1 - q^j) = 1 + q^j + \dots + q^{(k-1)j}$, cho phép phần $j$ xuất hiện $0, 1, \dots, k - 1$ lần. Ở vế phải, các phần là các số không chia hết cho $k$, không giới hạn số lần.
:::

::: lean prop:ptid-k-regular
:::

Ánh xạ của Glaisher viết số bản sao của một phần trong cơ số $k$. Mỗi số nguyên dương $b$ bằng $a k^i$ với đúng một $a$ thỏa $k \nmid a$ và một $i \ge 0$: chia $b$ cho $k$ chừng nào thương còn là số nguyên. Mỗi số $c \ge 0$ có đúng một khai triển $c = c_0 + c_1 k + c_2 k^2 + \dots$ với các chữ số $0 \le c_i < k$.

::: theorem thm:ptid-glaisher (Song ánh của Glaisher) {lean="none: Mathlib has the count, already tied as prop:ptid-k-regular. The map `G_k`, with base-`k` digits of the multiplicities, is long"}
Cho $k \ge 2$. Cho $\lambda$ là một phân hoạch của $n$ không có phần nào chia hết cho $k$, và cho phần $a$ xuất hiện $c = c_0 + c_1 k + c_2 k^2 + \dots$ lần, với các chữ số $0 \le c_i < k$. Thay $c$ phần này bằng $c_i$ phần $a k^i$ với mỗi $i$. Điều này cho một song ánh $G_k$ từ các phân hoạch của $n$ không có phần nào chia hết cho $k$ đến các phân hoạch của $n$ trong đó không phần nào xuất hiện từ $k$ lần trở lên.
:::

::: proof
Tổng các phần không đổi, vì $\sum_i c_i \, a k^i = a c$. Một phần $b$ của ảnh xác định $a$ và $i$ với $b = a k^i$ và $k \nmid a$. Vậy $b$ xuất hiện đúng $c_i$ lần trong ảnh, và $c_i < k$. Với ánh xạ ngược, thay mỗi phần $b = a k^i$ của một phân hoạch $\mu$ với $k \nmid a$ bằng $k^i$ phần $a$. Nếu phần $a k^i$ xuất hiện $c_i < k$ lần trong $\mu$, thì $a$ xuất hiện $c = \sum_i c_i k^i$ lần trong kết quả, và các chữ số của $c$ trong cơ số $k$ là các $c_i$. Vậy hai ánh xạ là ngược của nhau.
:::

@fig:ptid-glaisher cho thấy $G_2$ trên phân hoạch $5 + 5 + 3 + 3 + 3 + 1 + 1 + 1 + 1 + 1 + 1$ của 25. Phần 5 xuất hiện $2 = 2^1$ lần, phần 3 xuất hiện $3 = 2^0 + 2^1$ lần và phần 1 xuất hiện $6 = 2^1 + 2^2$ lần. Ảnh là $10 + 6 + 4 + 3 + 2$.

::: figure fig:ptid-glaisher {fig=d2-ptid-glaisher width=0.9}
Ánh xạ $G_2$ của Glaisher trên $5 + 5 + 3 + 3 + 3 + 1 + 1 + 1 + 1 + 1 + 1$, một phân hoạch của 25 thành các phần lẻ. Các phần bằng nhau được gộp thành các nhóm có kích thước là các lũy thừa của 2 trong số lượng của chúng. Mỗi phần của ảnh $10 + 6 + 4 + 3 + 2$ được vẽ thành các mảnh mà nó được gộp từ đó, tô màu theo phần lẻ.
:::

Hàm `Glaisher` của `examples/D2/partitions` đếm số bản sao của mỗi phần và viết các số đếm trong cơ số $k$:

```go file=examples/D2/partitions/partitions.go region=glaisher
mult := map[int]int{}
for _, a := range lam {
    mult[a]++
}
var out []int
for a, c := range mult {
    for b := a; c > 0; b, c = b*k, c/k {
        for range c % k {
            out = append(out, b)
        }
    }
}
```

Các phép kiểm thử chạy $G_k$ và ánh xạ ngược của nó trên mọi phân hoạch của $n \le 30$ không có phần nào chia hết cho $k$, với $k = 2, 3, 4$. Chúng kiểm tra rằng mỗi ảnh không có phần nào xuất hiện $k$ lần, rằng ánh xạ ngược trả lại phân hoạch ban đầu, và rằng hai lớp có cùng kích thước.

## Song ánh của Sylvester

Ánh xạ của Glaisher làm mất hình dạng của phân hoạch: ảnh của $1 + 1 + \dots + 1$ với $2^j$ phần là phần duy nhất $2^j$. J. J. Sylvester tìm ra một song ánh thứ hai từ các phần lẻ sang các phần phân biệt, song ánh này giữ lại nhiều thông tin hơn [@sylvester1882]. Ta mô tả nó bằng hình vẽ của @fig:ptid-sylvester. Vẽ mỗi phần lẻ $2m + 1$ thành một hàng ô căn giữa trên một cột, với $m$ ô ở mỗi bên của cột giữa.

::: figure fig:ptid-sylvester {fig=d2-ptid-sylvester width=0.9}
Ánh xạ của Sylvester trên $7 + 5 + 5 + 3 + 1 + 1$, một phân hoạch của 22 thành các phần lẻ. Mỗi phần là một hàng căn giữa trên một cột. Các ô được cắt thành các góc, mỗi góc một màu: một góc là một cột tính từ một hàng trở xuống, cùng với các ô của hàng đó ở một bên của cột. Các góc có $9, 6, 4, 2, 1$ ô, và $9 + 6 + 4 + 2 + 1$ là ảnh.
:::

Các ô được cắt thành các góc, lần lượt xen kẽ giữa hai bên của cột giữa. Góc thứ nhất là cột giữa cùng với nửa phải của hàng trên cùng. Góc thứ hai là cột bên trái cột giữa, tính từ hàng thứ hai trở xuống, cùng với nửa trái của hàng trên cùng. Phần còn lại của các hàng $2, 3, \dots$ lại là một hình vẽ căn giữa của các phần lẻ. Mỗi hàng như vậy mất hai ô, ô ở cột giữa và ô bên trái nó, và một hàng có một ô thì biến mất. Lặp lại với phần còn lại.

Bằng số, cho $\lambda = (\lambda_1, \dots, \lambda_\ell)$ có các phần lẻ, cho $\lambda_1 = 2m_1 + 1$, và cho $\ell_3$ là số phần ít nhất bằng 3. Góc thứ nhất có $d_1 = \ell + m_1$ ô. Nếu $\lambda_1 = 1$, không có góc thứ hai và ánh xạ dừng. Nếu không, góc thứ hai có $d_2 = (\ell_3 - 1) + m_1$ ô, và phần còn lại là phân hoạch
$$ \lambda^- = (\lambda_2 - 2, \lambda_3 - 2, \dots, \lambda_{\ell_3} - 2) $$ {#eq:ptid-sylvester-rest}
thành các phần lẻ. Ánh xạ $S$ gửi $\lambda$ thành $d_1, d_2$ tiếp theo là $S(\lambda^-)$. Với $7 + 5 + 5 + 3 + 1 + 1$, hai góc đầu tiên có $6 + 3 = 9$ và $3 + 3 = 6$ ô, và phần còn lại là $3 + 3 + 1$. Điều đó cho $4$ và $2$, phần còn lại là $1$, và nó cho $1$. Vậy $S(\lambda) = 9 + 6 + 4 + 2 + 1$.

Gọi một dãy liền của một phân hoạch thành các phần phân biệt là một khối tối đại các số nguyên liên tiếp trong các phần của nó. Ảnh $9 + 6 + 4 + 2 + 1$ có bốn dãy liền $9$, $6$, $4$ và $2 + 1$, và phân hoạch $7 + 5 + 5 + 3 + 1 + 1$ có bốn phần khác nhau $7, 5, 3, 1$. Đây không phải là sự trùng hợp.

::: theorem thm:ptid-sylvester (Song ánh của Sylvester) {lean="none: thư viện này chỉ có sự bằng nhau của hai số đếm, chưa có song ánh của Sylvester"}
Ánh xạ $S$ là một song ánh từ các phân hoạch của $n$ thành các phần lẻ đến các phân hoạch của $n$ thành các phần phân biệt. Số các phần khác nhau của $\lambda$ bằng số dãy liền của $S(\lambda)$.
:::

::: proof
Mỗi ô nằm trong đúng một góc, nên $S(\lambda)$ là một phân hoạch của $n$. Ta chứng minh rằng các phần của nó giảm ngặt. Trước hết, $d_1 - d_2 = \ell - \ell_3 + 1 \ge 1$. Nếu $\lambda^-$ rỗng, thì $d_2 = m_1 \ge 1$ là phần cuối cùng. Nếu không, $\lambda^-$ có $\ell_3 - 1$ phần và phần lớn nhất $\lambda_2 - 2 = 2(m_2 - 1) + 1$, với $\lambda_2 = 2m_2 + 1$. Vậy góc thứ nhất của nó có $d_3 = (\ell_3 - 1) + (m_2 - 1)$ ô, và $d_2 - d_3 = m_1 - m_2 + 1 \ge 1$. Theo quy nạp theo $n$, các phần của $S(\lambda^-)$ giảm ngặt, và do đó các phần của $S(\lambda)$ cũng vậy.

Tiếp theo, $S$ là đơn ánh. Nếu $S(\lambda)$ có một phần $d_1$, thì $\lambda = 1 + \dots + 1$ với $d_1$ phần. Nếu không, $(d_3, d_4, \dots) = S(\lambda^-)$ xác định $\lambda^-$, theo quy nạp. Khi đó $m_1 = d_2 - (\ell_3 - 1)$, trong đó $\ell_3 - 1$ là số phần của $\lambda^-$, và $\lambda$ có $d_1 - d_2 - 1 = \ell - \ell_3$ phần bằng 1. Các số này xác định $\lambda$. Theo @thm:odd-equals-distinct, hai lớp là các tập hữu hạn có cùng kích thước, nên đơn ánh $S$ là một song ánh.

Với các dãy liền, chú ý rằng $d_1 - d_2 - 1$ là số phần bằng 1 của $\lambda$, và $d_2 - d_3 - 1 = m_1 - m_2 = (\lambda_1 - \lambda_2)/2$. Vậy có một khoảng trống sau $d_1$ đúng khi 1 là một phần, và một khoảng trống sau $d_2$ đúng khi $\lambda_1 > \lambda_2$. Số dãy liền bằng 1 cộng số khoảng trống. Theo quy nạp, số dãy liền của $S(\lambda^-)$ bằng số phần khác nhau của $\lambda^-$, và các phần khác nhau của $\lambda^-$ là các phần khác nhau của $\lambda_2, \dots, \lambda_{\ell_3}$ trừ đi 2. Thêm hai khoảng trống thì đếm thêm phần 1 và phần $\lambda_1$ khi nó khác $\lambda_2$. Các trường hợp với $\ell_3 \le 1$ có nhiều nhất hai phần trong ảnh và được suy ra theo cùng cách.
:::

Chứng minh tính đơn ánh dùng số đếm của @thm:odd-equals-distinct để có một song ánh. @exr:ptid-sylvester-bijection dựng trực tiếp ánh xạ ngược, nên định lý cho một chứng minh thứ hai của số đếm đó. Hàm `Sylvester` theo đúng mô tả đệ quy:

```go file=examples/D2/partitions/partitions.go region=sylvester
var out []int
for len(lam) > 0 {
    m := (lam[0] - 1) / 2 // the right half of the top row
    l3 := 0               // the number of parts >= 3
    for l3 < len(lam) && lam[l3] >= 3 {
        l3++
    }
    out = append(out, len(lam)+m)
    if m == 0 {
        break
    }
    out = append(out, l3+m-1)
    rest := make([]int, 0, l3)
    for _, a := range lam[1:l3] {
        rest = append(rest, a-2)
    }
    lam = rest
}
```

Các phép kiểm thử áp dụng `Sylvester` và ánh xạ ngược của nó cho mọi phân hoạch của $n \le 40$ thành các phần lẻ. Chúng kiểm tra rằng ảnh có các phần phân biệt, rằng đi một vòng trả lại phân hoạch ban đầu, và rằng các dãy liền khớp với các phần khác nhau.

::: check chk:ptid-bijections
1. Áp dụng $G_2$ cho $3 + 3 + 3 + 3 + 1$, và $G_3$ cho $2 + 2 + 2 + 2$.
2. Áp dụng ánh xạ của Sylvester cho $3 + 3 + 3$, và đếm các dãy liền của ảnh.
3. Phân hoạch thành các phần lẻ nào được ánh xạ của Sylvester gửi thành $5 + 4 + 3$?
:::
