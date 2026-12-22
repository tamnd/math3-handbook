---
title: Phân hoạch số nguyên
source: content/D1-discrete-mathematics/07-generating-functions/05-integer-partitions.md
source_hash: "1d0463bc"
translator: agent
reviewed_by: ""
---

Có bao nhiêu cách viết 5 thành tổng các số nguyên dương, khi thứ tự các số hạng không quan trọng? Có bảy cách: $5$, $4 + 1$, $3 + 2$, $3 + 1 + 1$, $2 + 2 + 1$, $2 + 1 + 1 + 1$ và $1 + 1 + 1 + 1 + 1$. Đây lại là bài toán đổi tiền, với một loại đồng xu cho mỗi mệnh giá $1, 2, 3, \dots$. Bảng mười hai cách đếm của Chương 2 đã gặp các tổng này ở các ô quả bóng giống nhau và hộp giống nhau (@fig:twelvefold-way).

::: definition def:integer-partition (Phân hoạch số nguyên)
Cho $n \ge 0$ là một số nguyên. Một **phân hoạch số nguyên** của $n$ là một danh sách hữu hạn $\lambda = (\lambda_1, \lambda_2, \dots, \lambda_\ell)$ các số nguyên dương với $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_\ell$ và $\lambda_1 + \dots + \lambda_\ell = n$. Các $\lambda_i$ là các phần của nó. Ta viết $p(n)$ cho số các phân hoạch số nguyên của $n$.
:::

::: lean def:integer-partition
:::

Các phần được liệt kê từ lớn nhất tới nhỏ nhất, nên mỗi cách viết $n$ thành tổng, không kể thứ tự, cho đúng một danh sách. Ta cũng viết một phân hoạch dưới dạng tổng, như $3 + 1 + 1$. Số 0 có một phân hoạch, là danh sách rỗng, nên $p(0) = 1$. Các giá trị đầu tiên là
$$ p(0), p(1), \dots, p(12) = 1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77 . $$
Đây không phải là các phân hoạch tập hợp của F1 Chương 6, vốn chia một tập thành các khối; Chương 8 so sánh hai loại này.

Một phân hoạch có một hình vẽ. Biểu đồ Ferrers của nó có một hàng $\lambda_i$ ô cho phần $\lambda_i$, các hàng xếp từ trên xuống và thẳng lề trái. @fig:gf-ferrers cho thấy bảy phân hoạch của 5. Chương 8 đọc các biểu đồ theo cột, và việc này cho một phân hoạch thứ hai của cùng số đó.

::: figure fig:gf-ferrers {fig=d1-ferrers width=0.95}
Biểu đồ Ferrers của bảy phân hoạch của 5. Một phân hoạch có một hàng ô cho mỗi phần, với phần lớn nhất ở trên cùng. Mỗi biểu đồ có 5 ô.
:::

## Tích Euler

Một phân hoạch của $n$ được xác định bởi các số $m_k$ các phần bằng $k$ của nó, với $k = 1, 2, \dots$, và các số này thỏa mãn $1 \cdot m_1 + 2 \cdot m_2 + 3 \cdot m_3 + \dots = n$. Với các phân hoạch có các phần không quá $K$, @prop:gf-change với các mệnh giá $1, \dots, K$ cho
$$ \sum_{n \ge 0} p_{\le K}(n) \, x^n = \prod_{k=1}^{K} \frac{1}{1 - x^k} , $$ {#eq:gf-partitions-at-most}
trong đó $p_{\le K}(n)$ là số các phân hoạch của $n$ có mọi phần không quá $K$. Một phân hoạch của $n$ không có phần nào lớn hơn $n$. Vậy $p_{\le K}(n) = p(n)$ với mỗi $K \ge n$, và hệ số của $x^n$ trong @eq:gf-partitions-at-most không đổi nữa một khi $K \ge n$.

Ta dùng điều này để định nghĩa một tích vô hạn các chuỗi. Cho $B_1(x), B_2(x), \dots$ là các chuỗi, và giả sử với mỗi $n$, hệ số của $x^n$ trong $B_1(x) \cdots B_K(x)$ như nhau với mọi $K$ đủ lớn. Khi đó $\prod_{k \ge 1} B_k(x)$ là chuỗi có hệ số của $x^n$ bằng giá trị chung này. Với nghĩa này, ta đã chứng minh định lý của Euler.

::: theorem thm:euler-partition-product (Tích Euler cho phân hoạch)
Hàm sinh của các số phân hoạch là
$$ \sum_{n \ge 0} p(n) \, x^n = \prod_{k \ge 1} \frac{1}{1 - x^k} = \frac{1}{(1 - x)(1 - x^2)(1 - x^3) \cdots} . $$ {#eq:gf-euler-product}
:::

::: lean thm:euler-partition-product
:::

Cùng lập luận đó đếm các phân hoạch với các điều kiện khác trên các phần. Nếu các phần phải nằm trong một tập $S$ các số nguyên dương, chỉ giữ các nhân tử $\frac{1}{1 - x^k}$ với $k \in S$. Nếu mỗi phần xuất hiện nhiều nhất một lần, một phần $k$ được dùng $m_k = 0$ hoặc $1$ lần. Khi đó nhân tử cho $k$ là $1 + x^k$, và
$$ \sum_{n \ge 0} q(n) \, x^n = \prod_{k \ge 1} (1 + x^k) , $$ {#eq:gf-distinct-product}
trong đó $q(n)$ đếm các phân hoạch của $n$ thành các phần phân biệt. Hệ số của $x^n$ trong $\prod_{k=1}^{K} (1 + x^k)$ cũng thôi thay đổi khi $K \ge n$.

## Phần lẻ và phần phân biệt

Các phân hoạch của 6 thành các phần lẻ là $5 + 1$, $3 + 3$, $3 + 1 + 1 + 1$ và $1 + 1 + 1 + 1 + 1 + 1$. Các phân hoạch của 6 thành các phần phân biệt là $6$, $5 + 1$, $4 + 2$ và $3 + 2 + 1$. Mỗi loại có bốn phân hoạch, và đây không phải là sự trùng hợp.

::: theorem thm:odd-equals-distinct (Phần lẻ và phần phân biệt)
Với mỗi $n \ge 0$, số các phân hoạch của $n$ thành các phần lẻ bằng số các phân hoạch của $n$ thành các phần phân biệt.
:::

::: proof
Với mỗi $k \ge 1$, $1 + x^k = \frac{1 - x^{2k}}{1 - x^k}$, vì $(1 + x^k)(1 - x^k) = 1 - x^{2k}$. Cố định $K \ge 1$ và nhân trên $k = 1, \dots, K$:
$$ \prod_{k=1}^{K} (1 + x^k) = \frac{(1 - x^2)(1 - x^4) \cdots (1 - x^{2K})}{(1 - x)(1 - x^2) \cdots (1 - x^K)} . $$
Mỗi nhân tử $1 - x^{j}$ của mẫu số với $j$ chẵn giản ước với nhân tử $1 - x^{j}$ của tử số, vì $j \le K \le 2K$. Phần còn lại là
$$ \prod_{k=1}^{K} (1 + x^k) = \prod_{\substack{j \le K \\ j \text{ lẻ}}} \frac{1}{1 - x^j} \cdot \prod_{K < 2k \le 2K} (1 - x^{2k}) . $$
Tích cuối bằng 1 cộng các số hạng bậc lớn hơn $K$. So sánh các hệ số của $x^n$ ở hai vế với $n \le K$. Số các phân hoạch của $n$ thành các phần phân biệt không quá $K$ bằng số các phân hoạch của $n$ thành các phần lẻ không quá $K$. Vì $n \le K$, cận $K$ trên các phần không phải là điều kiện gì, và định lý được chứng minh.
:::

::: lean thm:odd-equals-distinct
:::

Chứng minh là một phép tính với chuỗi, và nó không gợi ý cách biến một phân hoạch loại này thành một phân hoạch loại kia. J. W. L. Glaisher tìm ra một song ánh như vậy năm 1883 [@glaisher1883]. Nó dùng hai sự kiện. Mỗi số nguyên dương viết được theo đúng một cách dưới dạng $m \cdot 2^j$ với $m$ lẻ và $j \ge 0$, và theo đúng một cách dưới dạng tổng các lũy thừa phân biệt của 2, tức dạng nhị phân của nó.

::: proof (Chứng minh của Glaisher)
Cho $\lambda$ là một phân hoạch của $n$ thành các phần lẻ, và cho phần lẻ $m$ xuất hiện $r_m$ lần. Viết $r_m$ ở dạng nhị phân, thành tổng các lũy thừa phân biệt $2^{j}$. Thay $r_m$ phần $m$ bằng các phần $m \cdot 2^{j}$, mỗi phần ứng với một lũy thừa $2^j$ trong $r_m$. Tổng các phần không đổi, vì $\sum_j m 2^j = m r_m$. Các phần mới phân biệt: hai trong số chúng là $m 2^j$ và $m' 2^{j'}$ với $m$ và $m'$ lẻ, và nếu chúng bằng nhau thì $m = m'$ và $j = j'$. Ngược lại, cho $\mu$ là một phân hoạch của $n$ thành các phần phân biệt. Viết mỗi phần dưới dạng $m 2^j$ với $m$ lẻ, và thay nó bằng $2^j$ phần $m$. Việc này cho một phân hoạch thành các phần lẻ. Với mỗi $m$ lẻ, các phần $m 2^j$ của $\mu$ có các $j$ phân biệt, nên chúng cho $r_m = \sum 2^j$ phần $m$, và dạng nhị phân của $r_m$ cho lại đúng các phần đó. Vậy hai ánh xạ là ngược của nhau, và chúng là các song ánh.
:::

@fig:gf-glaisher cho thấy ánh xạ trên phân hoạch $5 + 3 + 3 + 1 + 1 + 1 + 1$ của 15. Phần 5 xuất hiện một lần và giữ nguyên. Phần 3 xuất hiện $2 = 2^1$ lần và trở thành $3 \cdot 2 = 6$. Phần 1 xuất hiện $4 = 2^2$ lần và trở thành $1 \cdot 4 = 4$. Ảnh là $6 + 5 + 4$.

::: figure fig:gf-glaisher {fig=d1-odd-distinct width=0.9}
Song ánh Glaisher trên phân hoạch $5 + 3 + 3 + 1 + 1 + 1 + 1$ của 15 thành các phần lẻ. Các phần bằng nhau được gộp thành các nhóm có cỡ là các lũy thừa của 2 trong số lượng của chúng: hai phần 3 tạo thành một phần 6, và bốn phần 1 tạo thành một phần 4. Ảnh $6 + 5 + 4$ có các phần phân biệt.
:::

## Tính các số phân hoạch

Tích Euler cũng cho một thuật toán. Bắt đầu với chuỗi 1 và nhân với $\frac{1}{1 - x^k}$ lần lượt với $k = 1, 2, \dots, n$, giữ các hệ số tới $x^n$. Phép nhân với $\frac{1}{1 - x^k}$ là ngược của phép nhân với $1 - x^k$. Nếu $B(x) = \frac{A(x)}{1 - x^k}$ thì $B(x) = A(x) + x^k B(x)$, tức là $b_m = a_m + b_{m-k}$. Đi qua $m = k, k + 1, \dots, n$ theo thứ tự tăng dần, giá trị $b_{m-k}$ đã biết khi ta cần nó. Vậy phép cập nhật có thể ghi đè các hệ số tại chỗ.

::: algorithm alg:partition-numbers (Số phân hoạch)
1. cho $n \ge 0$
2. đặt $r_0 = 1$ và $r_m = 0$ với $1 \le m \le n$
3. với $k$ từ 1 tới $n$
4. | với $m$ từ $k$ tới $n$
5. | | đặt $r_m = r_m + r_{m-k}$
6. trả về $r_0, \dots, r_n$, chính là $p(0), \dots, p(n)$
:::

::: lean alg:partition-numbers
:::

Sau lượt với $k$, số $r_m$ là $p_{\le k}(m)$, số các phân hoạch của $m$ có các phần không quá $k$, theo @eq:gf-partitions-at-most. Thuật toán thực hiện khoảng $n^2/2$ phép cộng. Các số tăng nhanh, nên phiên bản Go trong `examples/D1/partitions` dùng các số nguyên lớn của gói `math/big`:

```go file=examples/D1/partitions/partitions.go region=dp
row := make([]*big.Int, n+1)
for m := range row {
    row[m] = big.NewInt(0)
}
row[0].SetInt64(1) // the empty partition

// multiply by 1/(1 - x^k) for k = 1, ..., n
for k := 1; k <= n; k++ {
    for m := k; m <= n; m++ {
        row[m].Add(row[m], row[m-k]) // use the part k once more
    }
}
return row
```

Cùng gói đó tính $p(n)$ theo cách thứ hai, bằng hệ thức truy hồi ngũ giác của Euler trong @exr:gf-pentagonal, và các bài kiểm thử kiểm tra rằng hai cách cho cùng kết quả với $n \le 1000$. Chúng cũng kiểm tra @thm:odd-equals-distinct với $n \le 200$, bằng cùng vòng lặp với các nhân tử của @eq:gf-distinct-product và của các phần lẻ. Ví dụ trong gói in ra $p(100)$ và $p(200)$, rồi $p(1000)$ và số chữ số của nó:

```text
190569292 3972999029388
24061467864032622473692149727991 32
```

Vậy $p(n)$ tăng chậm hơn nhiều so với $2^n$, nhưng nhanh hơn mọi lũy thừa của $n$. G. H. Hardy và S. Ramanujan tìm ra tốc độ tăng của nó năm 1918 [@hardyramanujan1918]:
$$ p(n) \approx \frac{1}{4n\sqrt{3}} \, e^{\pi \sqrt{2n/3}} , $$
theo nghĩa thương của hai vế tiến tới 1. @fig:gf-partition-growth so sánh hai vế. Với $n = 1000$, thương xấp xỉ $0.986$.

::: figure fig:gf-partition-growth {fig=d1-partition-growth width=0.85}
Các số phân hoạch $p(n)$ với $n \le 200$, trên thang lôgarit, dưới dạng các chấm. Đường cong là ước lượng của Hardy và Ramanujan. Thương của $p(n)$ với ước lượng nằm giữa 0.9 và 1 khi $100 \le n \le 200$ và tiến tới 1.
:::

::: check chk:gf-partitions
1. Liệt kê các phân hoạch của 7 thành các phần phân biệt và các phân hoạch của 7 thành các phần lẻ.
2. Áp dụng ánh xạ Glaisher cho $3 + 3 + 3 + 1 + 1$, và ánh xạ ngược của nó cho $12 + 5$.
3. Dùng @alg:partition-numbers bằng tay để tìm $p_{\le 2}(m)$ với $m \le 6$.
:::
