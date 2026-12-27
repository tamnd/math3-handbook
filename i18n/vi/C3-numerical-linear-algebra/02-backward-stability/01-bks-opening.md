---
title: Hai cách tính một phương sai
source: content/C3-numerical-linear-algebra/02-backward-stability/01-bks-opening.md
source_hash: "175a2b6c"
translator: agent
reviewed_by: ""
---

Bốn số $10^8 + 4$, $10^8 + 7$, $10^8 + 13$ và $10^8 + 16$ có trung bình $m = 10^8 + 10$ và các độ lệch $-6$, $-3$, $3$ và $6$. Vậy phương sai mẫu của chúng là $s^2 = (36 + 9 + 9 + 36)/3 = 30$. Hai công thức trong sách giáo khoa cho giá trị này:
$$ s^2 = \frac{1}{n - 1} \sum_{i = 1}^{n} (x_i - m)^2 = \frac{1}{n - 1} \Bigl( \sum_{i = 1}^{n} x_i^2 - n m^2 \Bigr) . $$ {#eq:bks-variance}
Công thức thứ nhất cần hai lượt qua dữ liệu, một lượt cho $m$ và một lượt cho các độ lệch. Công thức thứ hai cần một lượt, vì nó có thể cộng $x_i$ và $x_i^2$ cùng lúc. Trong độ chính xác kép, hai lượt cho 30. Một lượt cho $29.333\ldots$, và sau khi dời dữ liệu tới $10^9$ nó cho $-170.67$, một phương sai âm. C1 đã gặp ví dụ này ở @sec:flp-cancellation và quy lỗi cho sự triệt tiêu nghiêm trọng: $\sum x_i^2$ và $n m^2$ trùng nhau ở 15 chữ số đầu.

Công thức là một, nhưng thuật toán thì không. Chương này nói về sự khác nhau đó. Nó hỏi một thuật toán tạo ra những sai số nào, đo chúng ra sao, và dữ liệu có thể giải thích những sai số nào trong số đó. Câu trả lời của công thức thứ hai không phải là phương sai của bất kỳ dữ liệu nào gần $x$, vì không có dữ liệu nào có phương sai âm. Một câu trả lời là kết quả chính xác với dữ liệu gần dữ liệu đã cho được gọi là ổn định ngược, và ý tưởng này là công cụ chính của đại số tuyến tính số. Công thức thứ nhất không ổn định ngược theo nghĩa chặt chẽ này, nhưng sai số tương đối của nó nhỏ với dữ liệu này [@chan1983].

## Một thuật toán thứ ba

Một chương trình chỉ thấy dữ liệu một lần, như một dòng dữ liệu, không thể dùng hai lượt. B. Welford đã tìm ra một phép cập nhật trong một lượt mà sai số tương đối của nó vào khoảng $u$ nhân số điều kiện của @eq:bks-variance-kappa ở dưới [@welford1962]. Cho $m_k$ là trung bình của $x_1, \dots, x_k$ và $S_k = \sum_{i \le k} (x_i - m_k)^2$, sao cho $s^2 = S_n/(n - 1)$.

::: proposition prop:bks-welford (Phép cập nhật Welford)
Cho $m_1 = x_1$ và $S_1 = 0$. Với $k = 2, \dots, n$, cho $d_k = x_k - m_{k - 1}$. Khi đó
$$ m_k = m_{k - 1} + \frac{d_k}{k} , \qquad S_k = S_{k - 1} + d_k (x_k - m_k) = S_{k - 1} + \frac{k - 1}{k} d_k^2 . $$ {#eq:bks-welford}
:::

::: proof
Công thức cho $m_k$ suy ra từ $k m_k = (k - 1) m_{k - 1} + x_k$. Khi đó $x_k - m_k = d_k - d_k/k = \frac{k - 1}{k} d_k$, điều này cho dạng thứ hai của $S_k$. Với mọi số $a$ và mọi $k$ số có trung bình $m_k$, ta có $\sum_{i \le k} (x_i - a)^2 = S_k + k (m_k - a)^2$, vì số hạng chéo $2 (m_k - a) \sum_{i \le k} (x_i - m_k)$ bằng 0. Lấy $a = m_{k - 1}$. Vế trái là $S_{k - 1} + d_k^2$, vì $k - 1$ số hạng đầu có trung bình $m_{k - 1}$. Vậy $S_k = S_{k - 1} + d_k^2 - k (d_k/k)^2 = S_{k - 1} + \frac{k - 1}{k} d_k^2$.
:::

::: lean prop:bks-welford
:::

Phép cập nhật làm việc với các độ lệch $d_k$, chúng nhỏ khi dữ liệu gần trung bình của nó. Nó không bao giờ tạo ra các số lớn $x_i^2$. Ba thuật toán nằm trong gói `fpa`, và phép thử `TestVariance` của gói tái tạo các số ở trên: 30, $29.333\ldots$ và $-170.67$ cho một lượt, 30 cho hai lượt và cho phép cập nhật Welford.

::: algorithm alg:bks-variance (Phép cập nhật Welford cho phương sai)
1. $m \leftarrow 0$, $S \leftarrow 0$
2. với $k = 1, \dots, n$
3. | $d \leftarrow x_k - m$
4. | $m \leftarrow m + d/k$
5. | $S \leftarrow S + d (x_k - m)$
6. trả về $m$ và $s^2 = S/(n - 1)$
:::

```go file=examples/C3/fpa/fpa.go region=welford
m, s := 0.0, 0.0 // the mean and the sum of squared deviations so far
for k, xk := range x {
    d := xk - m
    m += d / float64(k+1)
    s += float64(d * (xk - m))
}
return m, s / float64(len(x)-1)
```

## Điều kiện của phương sai

Bản thân bài toán khó đến mức nào? T. Chan, G. Golub và R. LeVeque đo nó bằng số điều kiện
$$ \kappa = \frac{\lVert x \rVert_2}{\sqrt{S_n}} = \sqrt{1 + \frac{n m^2}{S_n}} , $$ {#eq:bks-variance-kappa}
[@chan1983]. Vì $\partial S_n / \partial x_i = 2 (x_i - m)$, bất đẳng thức Cauchy-Schwarz cho thấy một thay đổi tương đối $\varepsilon$ của dữ liệu làm $S_n$ thay đổi tương đối nhiều nhất $2 \kappa \varepsilon$, tới bậc nhất. Nó lớn khi trung bình lớn so với độ phân tán. Với bốn số ở trên, $\kappa \approx 2 \cdot 10^7$. Cùng các tác giả đó đã chặn sai số tương đối của ba thuật toán, sai khác các thừa số tăng theo $n$, bởi khoảng $\kappa^2 u$ cho một lượt, $\kappa u$ cho phép cập nhật Welford, và $u + \kappa^2 u^2$ cho hai lượt [@chan1983]. @fig:bks-variance so sánh chúng.

::: figure fig:bks-variance {fig=c3-bks-variance width=0.95}
Sai số tương đối của phương sai tính được của 1000 số $c + z_i$, trong đó các $z_i$ là các số ngẫu nhiên cố định và độ dời $c$ tăng từ 1 tới $10^9$. Số điều kiện $\kappa$ tăng từ khoảng 5 tới khoảng $3.5 \cdot 10^9$. Một lượt đi theo đường nét đứt $\kappa^2 u$ và mất mọi chữ số từ $c = 10^7$ trở đi. Phép cập nhật Welford ở gần đường chấm chấm $\kappa u$, và hai lượt ở gần $u$ cho tới $c = 10^7$.
:::

@fig:bks-variance cho thấy các tốc độ này. Cận cho một lượt là bình phương của cận mà số điều kiện cho phép. Vậy một lượt mất số chữ số gấp đôi so với một thuật toán có sai số ngược nhỏ. Phép cập nhật Welford mất đúng số chữ số mà số điều kiện nói, và không hơn. Hai lượt mất ít hơn, vì lượt thứ nhất tính $m$ với độ chính xác gần như đầy đủ và lượt thứ hai làm việc với các độ lệch nhỏ.

Phần còn lại của chương làm cho những lời này chính xác. @sec:bks-model cố định mô hình của số học và các định dạng của phần cứng. @sec:bks-products chặn sai số của tích trong và tích ma trận. @sec:bks-stability định nghĩa tính ổn định thuận, ngược và hỗn hợp, và @sec:bks-backward-error tính sai số ngược của một nghiệm xấp xỉ của $Ax = b$. Hai mục cuối bàn về hệ tam giác và độ chính xác thấp.

::: check chk:bks-opening
1. Áp dụng bằng tay phép cập nhật Welford cho các số $4$, $7$, $13$ và $16$, và kiểm tra rằng $S_4 = 90$.
2. Tính $\kappa$ của @eq:bks-variance-kappa cho các số $10^8 + 4$, $10^8 + 7$, $10^8 + 13$ và $10^8 + 16$.
3. Vì sao việc dời mọi dữ liệu đi cùng một số không làm đổi $s^2$, nhưng làm đổi $\kappa$?
:::
