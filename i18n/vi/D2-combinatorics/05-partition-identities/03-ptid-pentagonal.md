---
title: Định lý số ngũ giác
source: content/D2-combinatorics/05-partition-identities/03-ptid-pentagonal.md
source_hash: "c060e340"
translator: agent
reviewed_by: ""
---

Tích $(q; q)_\infty = (1 - q)(1 - q^2)(1 - q^3) \cdots$ là nghịch đảo của hàm sinh của $p(n)$. Euler nhân các thừa số đầu tiên của nó và tìm được
$$ (q; q)_\infty = 1 - q - q^2 + q^5 + q^7 - q^{12} - q^{15} + q^{22} + q^{26} - \dots . $$
Phần lớn các hệ số bằng 0, các hệ số còn lại bằng $\pm 1$, và các dấu đi theo cặp. Mục này đặt tên cho các số mũ, chứng minh quy luật bằng một phép đối hợp của F. Franklin, và qua đó hoàn thành @exr:gf-pentagonal.

## Các số ngũ giác

::: definition def:ptid-pentagonal-number (Số ngũ giác)
Với số nguyên $k \ge 1$, **số ngũ giác** chỉ số $k$ là $k(3k - 1)/2$. Với mọi số nguyên $k$, các số $k(3k - 1)/2$ là các số ngũ giác mở rộng.
:::

::: lean def:ptid-pentagonal-number
:::

Các số ngũ giác là $1, 5, 12, 22, 35, \dots$. Chúng đếm các chấm trong các ngũ giác lồng nhau của @fig:ptid-pentagonal-numbers. Ngũ giác chỉ số $k$ có $k$ chấm trên mỗi cạnh, và nó thêm $3k - 2$ chấm mới vào ngũ giác trước nó, nên tổng là $1 + 4 + 7 + \dots + (3k - 2) = k(3k - 1)/2$. Với $k = -j$ và $j \ge 1$, công thức cho $j(3j + 1)/2$, nên các số ngũ giác mở rộng là
$$ 0, 1, 2, 5, 7, 12, 15, 22, 26, 35, 40, \dots , $$
các giá trị tại $k = 0, 1, -1, 2, -2, 3, -3, \dots$. Hai số nguyên khác nhau $k$ và $j$ không bao giờ cho cùng một giá trị: $k(3k - 1) = j(3j - 1)$ nghĩa là $(k - j)(3k + 3j - 1) = 0$, và $3k + 3j - 1 \ne 0$.

::: figure fig:ptid-pentagonal-numbers {fig=d2-ptid-pentagonal-numbers width=0.7}
Các số ngũ giác $1, 5, 12, 22$ dưới dạng các ngũ giác chấm lồng nhau. Mọi ngũ giác có chung một đỉnh và hai cạnh tại đỉnh đó. Ngũ giác chỉ số $k$ có $k$ chấm trên mỗi cạnh, và các chấm mới của nó được tô màu. Các lớp thêm $1, 4, 7$ và $10$ chấm.
:::

::: theorem thm:ptid-pentagonal (Định lý số ngũ giác của Euler)
Dưới dạng chuỗi lũy thừa hình thức theo $q$,
$$ \prod_{j \ge 1} (1 - q^j) = \sum_{k = -\infty}^{\infty} (-1)^k q^{k(3k-1)/2} = 1 + \sum_{k \ge 1} (-1)^k \bigl( q^{k(3k-1)/2} + q^{k(3k+1)/2} \bigr) . $$ {#eq:ptid-pentagonal}
:::

::: lean thm:ptid-pentagonal
:::

Đây là **định lý số ngũ giác**. Hệ số của $q^n$ trong $(q; q)_\infty$ bằng $(-1)^k$ khi $n = k(3k - 1)/2$ với một số nguyên $k$, và bằng 0 với các $n$ khác. Chỉ có thể có một $k$, vì các số ngũ giác mở rộng phân biệt. Ở vế phải của @eq:ptid-pentagonal, chỉ các số hạng với $|k| \le n$ ảnh hưởng đến hệ số của $q^n$, nên tổng là một chuỗi lũy thừa hình thức.

## Tích dưới dạng một tổng có dấu

Khai triển tích. Một số hạng của $(1 - q)(1 - q^2) \cdots$ chọn $-q^j$ từ một tập hữu hạn các thừa số và 1 từ các thừa số còn lại. Các số mũ được chọn tạo thành một phân hoạch $\lambda$ thành các phần phân biệt, và số hạng là $(-1)^{\ell(\lambda)} q^{|\lambda|}$, trong đó $\ell(\lambda)$ là số phần. Vậy
$$ (q; q)_\infty = \sum_{\lambda \text{ có các phần phân biệt}} (-1)^{\ell(\lambda)} q^{|\lambda|} . $$ {#eq:ptid-signed-distinct}
Hệ số của $q^n$ là một tổng có dấu trên tập $D_n$ các phân hoạch của $n$ thành các phần phân biệt, với dấu $(-1)^{\ell(\lambda)}$. Nó bằng số phân hoạch của $n$ thành một số chẵn phần phân biệt trừ số phân hoạch thành một số lẻ phần. Theo @thm:invol-signed-sum, ta có thể tính một tổng như vậy bằng một phép đối hợp đổi dấu (@def:invol-sign-reversing): tổng bằng số đếm có dấu của các điểm bất động.

Với $n = 7$, tập $D_7$ có năm phần tử: $7$ và $6 + 1$, $5 + 2$ và $4 + 2 + 1$, và $4 + 3$. Bốn phân hoạch đầu đi theo cặp có số phần hơn kém nhau một. Phân hoạch cuối cùng còn lại, với dấu $+1$, và quả thật $7$ là một số ngũ giác mở rộng với $k = -2$. Ánh xạ của Franklin tạo ra các cặp này với mọi $n$.

## Phép đối hợp Franklin

Cho $\lambda = (\lambda_1 > \lambda_2 > \dots > \lambda_r)$ có các phần phân biệt, với $r \ge 1$. Đáy của nó là phần nhỏ nhất $s = \lambda_r$, hàng dưới cùng của biểu đồ Ferrers. Đường dốc của nó là dãy dài nhất các phần liên tiếp tính từ trên xuống: $t$ là số lớn nhất với $\lambda_i = \lambda_1 - i + 1$ với $i \le t$. Đường dốc là đường chéo đi qua các ô cuối cùng của $t$ hàng đầu tiên, như trong @fig:ptid-franklin. **Phép đối hợp Franklin** $\varphi$ chuyển một trong hai vào chỗ của cái kia.

- Bước A, khi $s \le t$: bỏ đáy, và thêm một ô vào mỗi phần trong $s$ phần lớn nhất.
- Bước B, khi $s > t$: bỏ ô cuối cùng của mỗi phần trong $t$ phần lớn nhất, và thêm một phần nhỏ nhất mới $t$.

Các bước thất bại trong hai trường hợp. Nếu $t = r$ và $s = r$, bước A cần $s$ hàng khác đáy, nhưng chỉ có $r - 1$ hàng. Nếu $t = r$ và $s = r + 1$, bước B tạo ra một phần nhỏ nhất mới $t$ bằng đáy cũ trừ một, tức lại là $r$, nên hai phần sẽ bằng nhau. Trong cả hai trường hợp ta đặt $\varphi(\lambda) = \lambda$, và ta đặt $\varphi(\varnothing) = \varnothing$.

::: figure fig:ptid-franklin {fig=d2-ptid-franklin width=0.9}
Phép đối hợp Franklin trên hai phân hoạch của 21. Bên trái, $7 + 6 + 5 + 3$ có đáy $s = 3$, được tô đầy, và đường dốc $t = 3$, được đánh dấu bằng một đường thẳng. Vì $s \le t$, bước A đặt đáy lên đường dốc và cho $8 + 7 + 6$. Bên phải, $8 + 7 + 6$ có $s = 6 > t = 3$, và bước B lấy đường dốc ra làm một đáy mới. Các ô di chuyển được tô màu.
:::

Hai ngoại lệ được vẽ trong @fig:ptid-franklin-exceptions. Trong ngoại lệ thứ nhất, $r$ phần là liên tiếp và phần nhỏ nhất bằng $r$, nên $\lambda = (2r - 1) + (2r - 2) + \dots + r$, một phân hoạch của $r(3r - 1)/2$. Trong ngoại lệ thứ hai, $\lambda = 2r + (2r - 1) + \dots + (r + 1)$, một phân hoạch của $r(3r + 1)/2$. Cả hai có dấu $(-1)^r$.

::: figure fig:ptid-franklin-exceptions {fig=d2-ptid-franklin-exceptions width=0.7}
Hai phân hoạch có ba phần mà cả hai bước đều thất bại: $5 + 4 + 3$ của 12 và $6 + 5 + 4$ của 15. Đường dốc chạy qua mọi hàng và gặp đáy, được tô màu, tại ô cuối cùng của nó. Trong phân hoạch thứ nhất $s = t = r$, và trong phân hoạch thứ hai $s = t + 1$ và $t = r$.
:::

::: proposition prop:ptid-franklin-involution (Phép đối hợp Franklin) {lean="none: a long case analysis on `Nat.Partition`"}
Với mỗi $n \ge 0$, ánh xạ $\varphi$ là một phép đối hợp đổi dấu trên $D_n$. Điểm bất động duy nhất của nó là $(2k - 1) + \dots + k$ khi $n = k(3k - 1)/2$ với $k \ge 1$, là phân hoạch $2k + \dots + (k + 1)$ khi $n = k(3k + 1)/2$ với $k \ge 1$, và là $\varnothing$ khi $n = 0$. Với các $n$ khác nó không có điểm bất động.
:::

::: proof
Cho $\lambda \in D_n$ với $s \le t$ và không có $s = t = r$, và cho $\mu$ là kết quả của bước A. Khi đó $s \le r - 1$: điều này đúng nếu $t < r$, và nếu $t = r$ thì nó đúng vì $s \ne r$. Vậy $s$ hàng được thêm ô không phải là đáy. Các phần của $\mu$ là $\lambda_1 + 1, \dots, \lambda_s + 1, \lambda_{s+1}, \dots, \lambda_{r-1}$. Chúng phân biệt, có tổng bằng $n$, và $\mu$ có ít hơn $\lambda$ một phần.

Đường dốc của $\mu$ là $s$. $s$ phần đầu tiên của nó liên tiếp vì $s \le t$. Nếu $s < r - 1$, phần tiếp theo là $\lambda_{s+1} \le \lambda_s - 1 = \mu_s - 2$, điều này kết thúc dãy. Đáy của $\mu$ ít nhất bằng $\lambda_{r-1} > \lambda_r = s$, nên bước B áp dụng được cho $\mu$ trừ khi $\mu$ là ngoại lệ thứ hai. Điều đó cần $s = r - 1$ và đáy bằng $r$, nhưng khi đó đáy là $\lambda_{r-1} + 1 \ge s + 2 = r + 1$. Bước B trên $\mu$ lấy một ô từ mỗi phần trong $s$ phần lớn nhất của nó và thêm phần $s$, cho lại $\lambda$. Vậy $\varphi(\varphi(\lambda)) = \lambda$ trong trường hợp này. @exr:ptid-franklin-full kiểm tra trường hợp của bước B theo cùng cách.

Mỗi bước thay đổi số phần đi một, nên $\varphi$ đổi dấu ngoài các điểm bất động của nó. Các điểm bất động là $\varnothing$ và hai ngoại lệ ở trên. Với $n$ cho trước, nhiều nhất một trong số chúng tồn tại, vì các số ngũ giác mở rộng phân biệt.
:::

::: proof (Chứng minh định lý số ngũ giác)
Theo @eq:ptid-signed-distinct, hệ số của $q^n$ trong $(q; q)_\infty$ là tổng có dấu trên $D_n$. Theo @prop:ptid-franklin-involution và @thm:invol-signed-sum, nó là số đếm có dấu các điểm bất động của $\varphi$. Số này bằng $(-1)^k$ khi $n = k(3k - 1)/2$ hoặc $n = k(3k + 1)/2$ với $k \ge 1$, và bằng 1 khi $n = 0$. Trong mọi trường hợp, nó là hệ số của $q^n$ ở vế phải của @eq:ptid-pentagonal.
:::

Hàm `Franklin` của `examples/D2/partitions` tính đáy và đường dốc rồi thực hiện một trong hai bước. Nó báo một điểm bất động bằng kết quả thứ hai `false`.

```go file=examples/D2/partitions/partitions.go region=franklin
r := len(lam)
if r == 0 {
    return lam, false
}
s := lam[r-1] // the smallest part
t := 1        // the slope: lam[0], ..., lam[t-1] are consecutive
for t < r && lam[t] == lam[t-1]-1 {
    t++
}
mu := slices.Clone(lam)
switch {
case s <= t && !(t == r && s == r):
    mu = mu[:r-1] // remove the smallest part
    for i := 0; i < s; i++ {
        mu[i]++ // and put one cell on each of the s largest parts
    }
case s > t && !(t == r && s == r+1):
    for i := 0; i < t; i++ {
        mu[i]-- // remove the slope
    }
    mu = append(mu, t) // and make it a new smallest part
default:
    return lam, false
}
```

Các phép kiểm thử áp dụng `Franklin` cho mọi phân hoạch thành các phần phân biệt của mỗi $n \le 40$. Chúng kiểm tra rằng $\varphi(\varphi(\lambda)) = \lambda$, rằng số phần thay đổi một ngoài các điểm bất động, và rằng các điểm bất động là các phân hoạch của mệnh đề. Chúng cũng so sánh các tổng có dấu với các hệ số của tích.

Phép đối hợp Franklin là hình mẫu cho @thm:invol-signed-sum. Một tích các thừa số có dấu trở thành một tổng có dấu trên một tập, một phép đối hợp triệt tiêu phần lớn các số hạng, và một vài điểm bất động cho một công thức thưa. Mục tiếp theo biến công thức này thành một cách nhanh để tính $p(n)$.

::: check chk:ptid-pentagonal
1. Liệt kê các số ngũ giác mở rộng đến 40, cùng dấu của mỗi số trong @eq:ptid-pentagonal.
2. Áp dụng $\varphi$ cho $9 + 8 + 7 + 2$, và áp dụng $\varphi$ cho kết quả.
3. Phân hoạch nào của 22 được $\varphi$ giữ cố định, và dấu của nó là gì?
:::
