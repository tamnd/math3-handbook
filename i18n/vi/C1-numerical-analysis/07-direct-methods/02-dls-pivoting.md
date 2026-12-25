---
title: Chọn trụ
source: content/C1-numerical-analysis/07-direct-methods/02-dls-pivoting.md
source_hash: "bfba709d"
translator: agent
reviewed_by: ""
---

Trong hệ của @fig:dls-opening, phần tử trụ $10^{-20}$ khác không, nên phép khử trong số học chính xác vẫn làm được. Trong dấu phẩy động, nhân tử $l_{21} = 10^{20}$ rất lớn, và phần tử $1 - 10^{20}$ của $U$ được làm tròn thành $-10^{20}$: phần tử $1$ của $A$ bị mất. Các nhân tử được tính là các nhân tử chính xác của $\begin{pmatrix} 10^{-20} & 1 \\ 1 & 0 \end{pmatrix}$, một ma trận ở xa $A$. Vậy vấn đề không nằm ở bản thân phần tử trụ nhỏ mà ở các phần tử lớn mà nó tạo ra.

## Chọn trụ một phần

[[partial-pivoting|Chọn trụ một phần]] đổi chỗ, trước bước $k$, hàng $k$ với hàng $r \ge k$ có $\lvert a_{rk}^{(k)} \rvert$ lớn nhất. Khi đó mọi nhân tử đều có $\lvert l_{ik} \rvert \le 1$. Các phép đổi chỗ được gom vào một ma trận hoán vị $P$, và phép phân tích là $PA = LU$. Chương trình Go lưu $P$ dưới dạng một danh sách số thứ tự hàng và thực hiện các phép đổi chỗ bằng cách đổi chỗ các hàng của mảng.

```go file=examples/C1/linsys/linsys.go region=lu-partial
for k := 0; k < n; k++ {
    r := k
    if pivot { // the row with the largest |a_ik| in column k
        for i := k + 1; i < n; i++ {
            if math.Abs(a[i][k]) > math.Abs(a[r][k]) {
                r = i
            }
        }
    }
    if a[r][k] == 0 {
        return nil, ErrSingular
    }
    a[k], a[r] = a[r], a[k]
    p[k], p[r] = p[r], p[k]
    for i := k + 1; i < n; i++ {
        l := a[i][k] / a[k][k] // the multiplier l_ik
        a[i][k] = l
        for j := k + 1; j < n; j++ {
            a[i][j] -= l * a[k][j]
        }
    }
}
```

Phần kiểm thử của gói Go in ra hai nghiệm của hệ ở trên.

```text
no pivoting:      [0 1]
partial pivoting: [1 1]
growth of W_10:   512
```

Ví dụ: với $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, chọn trụ một phần đổi chỗ hai hàng, và $PA = LU$ với $L = \begin{pmatrix} 1 & 0 \\ 1/3 & 1 \end{pmatrix}$ và $U = \begin{pmatrix} 3 & 4 \\ 0 & 2/3 \end{pmatrix}$.

Mọi ma trận khả nghịch đều có phân tích $PA = LU$ bằng chọn trụ một phần: ở bước $k$, cột đầu tiên của khối còn lại không thể bằng không, vì nếu thế thì $A$ suy biến. Chi phí là $\frac{1}{2} n^{2}$ phép so sánh, nhỏ so với $\frac{2}{3} n^{3}$ flop.

## Hệ số tăng trưởng

Các nhân tử nhỏ không ngăn được các phần tử tăng lên. Độ lớn của các phần tử là thứ đi vào cận sai số của @sec:dls-backward, nên ta đặt tên cho nó.

::: definition def:dls-growth-factor (Hệ số tăng trưởng trụ)
**Hệ số tăng trưởng trụ** của phép khử trên $A$ là
$$ \rho_n = \frac{\max_{i, j, k} \lvert a_{ij}^{(k)} \rvert}{\max_{i, j} \lvert a_{ij} \rvert} , $$
trong đó $A^{(1)} = A, A^{(2)}, \dots, A^{(n)} = U$ là các ma trận của phép khử.
:::

::: lean def:dls-growth-factor
:::

Hàm Go `Growth` chạy cùng các vòng lặp và giữ lại phần tử lớn nhất:

```go file=examples/C1/linsys/linsys.go region=growth
for j := k + 1; j < n; j++ {
    a[i][j] -= l * a[k][j]
    big = math.Max(big, math.Abs(a[i][j])) // the largest entry so far
}
```

Ví dụ: với hệ của @fig:dls-opening không chọn trụ, $\rho_2 = 10^{20}$. Với chọn trụ một phần, các ma trận là $A$ và $U = \begin{pmatrix} 1 & 1 \\ 0 & 1 - 10^{-20} \end{pmatrix}$, nên $\rho_2 = 1$.

::: proposition prop:dls-growth-bound (Sự tăng trưởng khi chọn trụ một phần)
Phép khử với chọn trụ một phần trên một ma trận khả nghịch $n \times n$ có $\rho_n \le 2^{n - 1}$. Cận này đạt được tại ma trận $W_n$ có $1$ trên đường chéo và ở cột cuối, $-1$ dưới đường chéo và $0$ ở những chỗ khác.
:::

::: proof
Đây là @prop:nla-growth của A2, và chứng minh ngắn. Một bước thay $a_{ij}$ bởi $a_{ij} - l_{ik} a_{kj}$ với $\lvert l_{ik} \rvert \le 1$, nên phần tử lớn nhất tăng nhiều nhất gấp đôi, và có $n - 1$ bước. Với $W_n$, mọi ứng viên cho phần tử trụ đều có độ lớn 1, nên không hàng nào bị đổi chỗ, và bước $k$ nhân đôi cột cuối bên dưới hàng $k$. Cột cuối của $U$ là $(1, 2, 4, \dots, 2^{n - 1})^{\mathsf T}$.
:::

::: lean prop:dls-growth-bound
:::

Với $n = 60$, cận $2^{59} \approx 5.8 \cdot 10^{17}$ nhân với $u$ lớn hơn 1, nên nó không hứa hẹn gì cả. Thế nhưng chọn trụ một phần là phương pháp của mọi thư viện. @fig:dls-growth cho thấy lý do: với các ma trận ngẫu nhiên, sự tăng trưởng nhỏ, và nó tăng chậm theo $n$. Các ma trận có tăng trưởng lớn có tồn tại, và một số xuất hiện trong thực tế, nhưng chúng hiếm [@trefethenbau1997, Lecture 22].

::: figure fig:dls-growth {fig=c1-dls-growth width=0.9}
Hệ số tăng trưởng của chọn trụ một phần theo $n$, trên thang lũy thừa của mười ở cả hai trục. Các chấm là 1,000 ma trận ngẫu nhiên với các phần tử chuẩn tắc độc lập, 100 ma trận cho mỗi $n = 10, 20, \dots, 100$; đường thẳng qua các giá trị trung bình của chúng có hệ số góc gần $\frac{1}{2}$ trên các trục này. Đường màu nhấn là ma trận Wilkinson $W_n$, với $\rho_n = 2^{n - 1}$, đường này ra khỏi hình tại $n = 34$.
:::

## Chọn trụ toàn phần

**Chọn trụ toàn phần** chọn làm phần tử trụ của bước $k$ phần tử lớn nhất của toàn bộ khối còn lại, và đổi chỗ cả hàng lẫn cột để đưa nó về vị trí $(k, k)$. Kết quả là $PAQ = LU$ với hai phép hoán vị. Sự tăng trưởng của nó nhỏ hơn nhiều trong trường hợp xấu nhất: Wilkinson đã chứng minh [@wilkinson1961]
$$ \rho_n \le n^{1/2} \bigl( 2 \cdot 3^{1/2} \cdot 4^{1/3} \cdots n^{1/(n - 1)} \bigr)^{1/2} , $$
cận này vào khoảng $19$ với $n = 10$ và $3.6 \cdot 10^{3}$ với $n = 100$, và nó tăng chậm hơn mọi lũy thừa $2^{cn}$. Việc tìm phần tử trụ tốn khoảng $\frac{1}{3} n^{3}$ phép so sánh, bằng một nửa số flop, và nó di chuyển dữ liệu khắp toàn bộ ma trận. Vì chọn trụ một phần ổn định với các ma trận gặp trong thực tế, chọn trụ toàn phần chỉ được dùng khi cần một cận được bảo đảm.

::: pitfall pit:dls-scaling
Chọn trụ một phần so sánh độ lớn của các phần tử, nên nó phụ thuộc vào cách co giãn các hàng. Nhân phương trình thứ nhất của hệ trong @fig:dls-opening với $10^{30}$: nó trở thành $10^{10} x_1 + 10^{30} x_2 = 10^{30}$, chọn trụ một phần giờ giữ hàng thứ nhất làm hàng trụ, và $x_1$ được tính lại bằng 0. Hãy co giãn các hàng của một hệ có tỉ lệ xấu về các độ lớn tương đương trước khi dựa vào cách chọn trụ.
:::

::: check chk:dls-pivoting
1. Tìm $P$, $L$ và $U$ cho $A = \begin{pmatrix} 2 & 1 \\ 4 & 1 \end{pmatrix}$ với chọn trụ một phần.
2. Tính hệ số tăng trưởng của $W_3$ khi chọn trụ một phần.
3. Vì sao chọn trụ một phần cho $\lvert l_{ik} \rvert \le 1$, và vì sao điều đó không chặn $\rho_n$ bởi 1?
:::
