---
title: Bất đẳng thức
source: content/F4-formal-mathematics/07-automation/04-auto-inequalities.md
source_hash: "4c5a3dd2"
translator: agent
reviewed_by: ""
---

Bất đẳng thức tràn ngập các chứng minh của giải tích. Phần lớn các bước của chúng cộng các giả thiết, nhân với một số dương, hoặc nhận xét rằng một bình phương không âm. Mục này đưa ra `linarith` cho các bất đẳng thức tuyến tính và chứng minh định lý đứng sau nó. Rồi nó đưa ra `nlinarith`, `positivity` và `gcongr` cho các bước không tuyến tính.

## linarith

Tactic `linarith` chứng minh một mục tiêu suy ra từ các giả thiết bằng cách cộng chúng với các hệ số không âm. Đây là một hệ không có nghiệm: $x \ge 1$, $y \ge 1$ và $x + y \le 1$.

```lean
example (x y : ℝ) (h1 : 1 ≤ x) (h2 : 1 ≤ y) (h3 : x + y ≤ 1) : False := by linarith
```

Ba nửa mặt phẳng ở @fig:auto-linarith-certificate không có điểm chung nào. Tổng của ba bất đẳng thức cho thấy điều đó trong một dòng. Hãy viết chúng thành $1 - x \le 0$, $1 - y \le 0$ và $x + y - 1 \le 0$, rồi cộng lại: các biến triệt tiêu nhau, và tổng là $1 \le 0$, điều này sai. Tùy chọn `trace.linarith` cho thấy `linarith` đã tìm ra đúng điều này. Đây là các dòng đầu và các dòng cuối của vết dài của nó:

```text
[linarith] after preprocessing, linarith has 3 facts:
  [1 - x ≤ 0, 1 - y ≤ 0, x + y - 1 ≤ 0]
...
    [linarith] found a contradiction: [(0, 1), (1, 1), (2, 1), (3, 1)]
  [linarith] ✅️  Building final expression
    [linarith]
          -1 + (1 - x) + (1 - y) + (x + y - 1)
        should be both 0 and negative
```

Sự kiện số 0 là $-1 < 0$, sự kiện mà `linarith` thêm vào mọi bài toán. Các sự kiện 1, 2 và 3 là các giả thiết, và mỗi sự kiện nhận hệ số 1. Tổng $-1 + (1 - x) + (1 - y) + (x + y - 1)$ bằng $0$ theo `ring`, nhưng nó cũng âm, vì nó là tổng của một số hạng âm và ba số hạng nhiều nhất là $0$. Điều này cho `False`.

::: figure fig:auto-linarith-certificate {fig=f4-auto-linarith-certificate width=0.8}
Các nửa mặt phẳng $x \ge 1$, $y \ge 1$ và $x + y \le 1$. Hai nửa mặt phẳng đầu gặp nhau ở phần tư mặt phẳng được tô màu, phần này nằm phía trên đường thẳng $x + y = 2$, nên nó không chạm nửa mặt phẳng thứ ba. Tổng của ba bất đẳng thức với các hệ số $1, 1, 1$ là bất đẳng thức sai $1 \le 0$.
:::

Để chứng minh một mục tiêu $t \le c$, `linarith` thêm phủ định của nó $t > c$ vào các giả thiết và tìm một mâu thuẫn theo cùng cách. Các hệ số là đầu ra quan trọng của việc tìm kiếm.

::: definition def:auto-certificate (Chứng chỉ) {lean="none: a notion about the output of a search, used in many forms"}
Một **chứng chỉ** cho một phát biểu là dữ liệu mà một chương trình tìm ra, từ đó một chứng minh của phát biểu có thể được kiểm tra nhanh, không cần tìm kiếm. Với một hệ bất đẳng thức tuyến tính không có nghiệm, một chứng chỉ là một danh sách các hệ số không âm, mỗi hệ số cho một bất đẳng thức. Tổng của các bất đẳng thức với các hệ số này phải là một bất đẳng thức sai giữa các số.
:::

Việc tìm một chứng chỉ có thể dài và phức tạp, nhưng việc kiểm tra chỉ là một lời gọi `ring` và phép cộng các bất đẳng thức. Vậy `linarith` không cần phải đúng; chỉ có bước kiểm tra phải đúng, và nhân làm bước kiểm tra. Mathlib gọi việc tìm kiếm là một oracle. Tại phiên bản cố định, oracle mặc định dùng phương pháp đơn hình, còn `linarith (oracle := .fourierMotzkin)` dùng phương pháp dưới đây.

## Bổ đề Farkas

Vì sao một chứng chỉ luôn tồn tại khi hệ không có nghiệm? Với các bất đẳng thức tuyến tính trên một trường sắp thứ tự, như `ℚ` hay `ℝ`, đây là một định lý. Hãy viết mỗi bất đẳng thức dưới dạng $a \cdot x \le b$ hoặc $a \cdot x < b$, trong đó $a \in K^n$, $b \in K$, và $a \cdot x$ là tổng các $a_j x_j$.

::: theorem thm:auto-farkas (Farkas)
Cho $K$ là một trường sắp thứ tự, và cho $a_i \cdot x \le b_i$ với $i \in I$ và $a_i \cdot x < b_i$ với $i \in J$ là một hệ hữu hạn các bất đẳng thức tuyến tính theo $x \in K^n$. Hệ không có nghiệm khi và chỉ khi có các $\lambda_i \ge 0$ với $i \in I \cup J$ sao cho $\sum_i \lambda_i a_i = 0$ và hoặc $\sum_i \lambda_i b_i < 0$, hoặc $\sum_i \lambda_i b_i = 0$ và $\lambda_i > 0$ với một $i \in J$ nào đó.
:::

::: lean thm:auto-farkas
:::

Các hệ số $\lambda_i$ là chứng chỉ: tổ hợp có dạng $0 \le c$ với $c < 0$, hoặc $0 < 0$. Tên của **bổ đề Farkas** đến từ Julius Farkas, người đã chứng minh một dạng của nó năm 1902 [@farkas1902]. Chứng minh dưới đây dùng phép khử từng biến một, phép khử mà Fourier đã mô tả năm 1826 [@fourier1826] và Motzkin nghiên cứu lại năm 1936 [@motzkin1936].

Phép khử $x_n$ làm như sau. Mỗi bất đẳng thức có hệ số của $x_n$ dương cho một cận trên của $x_n$, và mỗi bất đẳng thức có hệ số âm cho một cận dưới. Với mỗi cặp gồm một cận trên và một cận dưới, hãy nhân hai bất đẳng thức với các số dương sao cho các hệ số của $x_n$ trở thành đối nhau, rồi cộng lại. Bất đẳng thức mới không chứa $x_n$. Nó nói rằng cận dưới không vượt quá cận trên. Hãy giữ lại cả các bất đẳng thức không chứa $x_n$. @fig:auto-fourier-motzkin cho thấy bước này với $n = 2$: hệ mới mô tả hình chiếu của tập cũ lên trục $x_1$.

::: figure fig:auto-fourier-motzkin {fig=f4-auto-fourier-motzkin width=1.0}
Phép khử $y$ khỏi bốn bất đẳng thức. Bên trái: tập nghiệm trong mặt phẳng, với hai cận trên của $y$ (có màu) và hai cận dưới. Bên phải: mỗi cặp gồm một cận trên và một cận dưới cho một bất đẳng thức không có $y$, và bốn bất đẳng thức này mô tả hình chiếu của tập lên trục $x$.
:::

::: proof
Nếu các hệ số tồn tại, thì không có nghiệm: với một nghiệm $x$, hãy nhân mỗi bất đẳng thức với $\lambda_i \ge 0$ rồi cộng lại. Vế trái là $(\sum_i \lambda_i a_i) \cdot x = 0$, nên $0 \le \sum_i \lambda_i b_i$, và $0 < \sum_i \lambda_i b_i$ khi một $\lambda_i > 0$ nào đó thuộc về một bất đẳng thức ngặt. Cả hai trường hợp đều mâu thuẫn với cách chọn các $\lambda_i$.

Với chiều ngược lại, ta dùng quy nạp theo $n$, và ta chứng minh nhiều hơn một chút. Mỗi bất đẳng thức của các hệ dưới đây là một tổ hợp với hệ số không âm của các bất đẳng thức của hệ ban đầu. Nó ngặt khi và chỉ khi có một bất đẳng thức ngặt mang hệ số dương trong tổ hợp đó.

Nếu $n = 0$, mỗi bất đẳng thức có dạng $0 \le b_i$ hoặc $0 < b_i$. Hệ không có nghiệm, nên một trong số chúng sai: $b_i < 0$, hoặc $i \in J$ và $b_i \le 0$. Lấy $\lambda_i = 1$ và mọi hệ số khác bằng $0$.

Cho $n \ge 1$. Tách hệ thành tập $P$ các bất đẳng thức có $a_{i,n} > 0$, tập $N$ có $a_{i,n} < 0$, và tập $Z$ có $a_{i,n} = 0$. Với $p \in P$ và $q \in N$, bất đẳng thức $(-a_{q,n})$ nhân $p$ cộng $a_{p,n}$ nhân $q$ có hệ số $0$ tại $x_n$; nó ngặt khi $p$ hoặc $q$ ngặt. Cho $S'$ là hệ gồm các bất đẳng thức này với mọi cặp, cùng với $Z$. Nó chỉ có các biến $x_1, \dots, x_{n-1}$.

Ta chỉ ra rằng $S'$ không có nghiệm. Giả sử $y = (x_1, \dots, x_{n-1})$ thỏa mãn $S'$. Mỗi $p \in P$ cho một cận trên $x_n \le u_p$ hoặc $x_n < u_p$, trong đó $u_p$ được tính từ $y$. Mỗi $q \in N$ cho một cận dưới $\ell_q \le x_n$ hoặc $\ell_q < x_n$. Bất đẳng thức của $S'$ cho cặp $(p, q)$ nói rằng $\ell_q \le u_p$, và $\ell_q < u_p$ khi $p$ hoặc $q$ ngặt. Nếu $P$ và $N$ đều khác rỗng, cho $\ell$ là $\ell_q$ lớn nhất và $u$ là $u_p$ nhỏ nhất. Khi đó $\ell \le u$. Nếu $\ell < u$, lấy $x_n = (\ell + u)/2$, số này tồn tại vì $K$ là một trường. Nếu $\ell = u$, thì không cận nào đạt giá trị này là ngặt, và $x_n = \ell$ thỏa mãn. Nếu $N$ rỗng, lấy $x_n = u - 1$, và nếu $P$ rỗng, lấy $x_n = \ell + 1$ (hoặc $0$, nếu cả hai đều rỗng). Trong mỗi trường hợp, $(y, x_n)$ thỏa mãn hệ ban đầu, mâu thuẫn.

Theo giả thiết quy nạp, $S'$ có các hệ số $\mu_k \ge 0$ với tính chất của định lý. Mỗi bất đẳng thức $k$ của $S'$ là một tổ hợp của hệ ban đầu với các hệ số $c_{k,i} \ge 0$. Cho $\lambda_i = \sum_k \mu_k c_{k,i} \ge 0$. Tổ hợp với các $\lambda_i$ chính là tổ hợp của $S'$ với các $\mu_k$. Các hệ số của nó tại $x_1, \dots, x_{n-1}$ bằng $0$ theo cách chọn các $\mu_k$, và tại $x_n$ vì mỗi bất đẳng thức của $S'$ có hệ số $0$ ở đó. Vế phải của nó vẫn như cũ. Nếu vế phải bằng $0$, một bất đẳng thức ngặt $k$ nào đó của $S'$ có $\mu_k > 0$, và bất đẳng thức đó có hệ số dương tại một bất đẳng thức ngặt $i$ nào đó của hệ ban đầu, nên $\lambda_i > 0$.
:::

Chứng minh này là một thuật toán. Nó cũng cho thấy vì sao `linarith` đầy đủ trên các trường sắp thứ tự: nếu các giả thiết và phủ định của mục tiêu không có nghiệm chung, thì một chứng chỉ tồn tại, và oracle tìm ra một chứng chỉ. Trên `ℤ` và `ℕ`, điều này không còn đúng. Hệ $0 < 2x$ và $2x < 2$ có nghiệm hữu tỉ $x = 1/2$ nhưng không có nghiệm nguyên, nên `linarith` thất bại trên nó. `omega` của Mục 7.2 chứng minh được nó.

::: algorithm alg:auto-fourier-motzkin (Phép khử Fourier và Motzkin, kèm chứng chỉ)
1. cho $m$ bất đẳng thức theo $n$ biến; gán cho bất đẳng thức $i$ vectơ hệ số $e_i$
2. với $j \leftarrow 1$ tới $n$
3. | tách các bất đẳng thức theo dấu của hệ số của $x_j$ thành $P$, $N$ và $Z$
4. | thay hệ bằng $Z$ và, với mỗi $p \in P$ và $q \in N$, tổng $(-a_{q,j})\,p + a_{p,j}\,q$, với tổng tương ứng của các vectơ hệ số
5. với mỗi bất đẳng thức có dạng $0 \le b$ với $b < 0$, hoặc $0 < b$ với $b \le 0$
6. | trả về vectơ hệ số của nó: hệ không có nghiệm
7. trả về “có một nghiệm”
:::

Chương trình `examples/F4/fm` cài đặt điều này trên các số hữu tỉ chính xác `big.Rat`, cùng với cách chọn $x_n$ từ chứng minh, cách này cho một nghiệm khi có nghiệm. Hàm `Check` của nó kiểm tra một chứng chỉ và không tin vào đoạn mã đã tìm ra chứng chỉ đó:

```go file=examples/F4/fm/fm.go region=check
// Check tests a certificate without trusting the code that found it: the
// multipliers are nonnegative, the combination of the left sides is zero,
// and the combination of the right sides is negative, or zero with a
// strict inequality in the combination.
func Check(sys []Ineq, n int, cert []*big.Rat) bool {
    if len(cert) != len(sys) {
        return false
    }
    sum := make([]*big.Rat, n)
    for k := range sum {
        sum[k] = rat(0)
    }
    b, strict := rat(0), false
    for i, q := range sys {
        if cert[i].Sign() < 0 {
            return false
        }
        for k := range n {
            sum[k].Add(sum[k], new(big.Rat).Mul(cert[i], q.A[k]))
        }
        b.Add(b, new(big.Rat).Mul(cert[i], q.B))
        strict = strict || q.Strict && cert[i].Sign() > 0
    }
    for k := range n {
        if sum[k].Sign() != 0 {
            return false
        }
    }
    return b.Sign() < 0 || b.Sign() == 0 && strict
}
```

Trên hệ của @fig:auto-linarith-certificate, chương trình trả về các hệ số $(1, 1, 1)$, như `linarith` đã làm. Với $x + y \le 3$ thay cho $x + y \le 1$, nó trả về nghiệm $(5/4, 3/2)$. Bài kiểm thử chạy 2000 hệ ngẫu nhiên với tối đa ba biến và năm bất đẳng thức; 510 hệ không có nghiệm, và mỗi câu trả lời đều qua được `Check`.

Phép khử có cái giá của nó. Với $m/2$ cận trên và $m/2$ cận dưới, một bước cho $m^2/4$ bất đẳng thức, và bước kế tiếp lại bình phương lần nữa. Trong một bài kiểm thử với ba biến, 16 bất đẳng thức trở thành 64, rồi 477, rồi 40 901. Sự tăng trưởng này là lý do Mathlib mặc định dùng phương pháp đơn hình, phương pháp của quy hoạch tuyến tính.

## nlinarith

Nhiều bất đẳng thức cần một tích của các giả thiết. Từ $0 \le a \le b$ suy ra $a^2 \le b^2$, nhưng `linarith` xem $a^2$ và $b^2$ là các nguyên tử và thất bại:

```text
example (a b : ℝ) (ha : 0 ≤ a) (hab : a ≤ b) : a ^ 2 ≤ b ^ 2 := by linarith
error: linarith failed to find a contradiction
a b : ℝ
ha : 0 ≤ a
hab : a ≤ b
a✝ : b ^ 2 < a ^ 2
⊢ False
failed
```

Tactic `nlinarith` trước hết nhân các giả thiết theo từng cặp và thêm các tích vào danh sách. Ở đây $(b - a) \cdot a \ge 0$ và $(b - a)(b - a) \ge 0$ cho, cùng với phủ định của mục tiêu, một chứng chỉ tuyến tính theo các nguyên tử $a^2$, $ab$ và $b^2$. Bạn thường phải đưa ra tích phù hợp làm gợi ý:

```lean
example (a b : ℝ) (ha : 0 ≤ a) (hab : a ≤ b) : a ^ 2 ≤ b ^ 2 := by nlinarith
example (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by nlinarith [sq_nonneg (a - b)]
```

Không có gợi ý `sq_nonneg (a - b)`, mục tiêu thứ hai thất bại, vì không có giả thiết nào để nhân. Có gợi ý đó, mục tiêu tuyến tính theo các nguyên tử: $(a - b)^2 \ge 0$ là $a^2 - 2ab + b^2 \ge 0$.

## positivity

Tactic `positivity` chứng minh các mục tiêu có dạng `0 < e`, `0 ≤ e` và `e ≠ 0`. Nó duyệt cây cú pháp của $e$ từ các lá lên, như ở @fig:auto-positivity-tree, và gán cho mỗi nút một dấu từ dấu của các nút con. Chẳng hạn, một bình phương thì $\ge 0$, một hàm mũ thì $> 0$, một tổng của một số hạng dương và một số hạng không âm thì $> 0$, và cứ thế.

::: figure fig:auto-positivity-tree {fig=f4-auto-positivity-tree width=0.9}
Cây của $x^2 + |x| + e^y + 1$, với dấu mà `positivity` gán cho mỗi nút. Các lá là một biến (không có dấu), và hằng số $1 > 0$. Bình phương, giá trị tuyệt đối và hàm mũ nhận dấu từ dạng của chúng. Mỗi tổng nhận dấu mạnh hơn của các số hạng của nó khi số hạng kia $\ge 0$.
:::

```lean
example (x y : ℝ) : 0 < x ^ 2 + |x| + Real.exp y + 1 := by positivity
example (x : ℝ) (hx : 0 < x) : 0 < x ^ 2 + x / 3 + Real.sqrt x := by positivity
```

Một biến chỉ nhận dấu từ một giả thiết như `hx`. `positivity` không làm phép tính số học: trên `0 < x - 1 + 2` nó thất bại, vì `x - 1` không có dấu. (Ở đây mục tiêu sai với $x = -2$, nhưng `positivity` cũng thất bại trên những mục tiêu đúng thuộc loại này, như `0 < x - 1 + 2` với giả thiết `0 < x`.) Trên `0 < x ^ 2` nó thất bại với thông báo thật thà `failed to prove strict positivity, but it would be possible to prove nonnegativity if desired`. Với một giả thiết `x ≠ 0` thì nó thành công.

## gcongr

Để so sánh hai biểu thức có cùng hình dạng, hãy so sánh những phần mà chúng khác nhau. Tactic `gcongr` làm việc này: nó khớp hai vế, và để lại làm mục tiêu các phép so sánh giữa những phần khác nhau, cộng với các điều kiện phụ như dấu của một thừa số. Nó đóng các mục tiêu này từ các giả thiết khi nó làm được.

```lean
example (a b c : ℝ) (h : a ≤ b) (hc : 0 ≤ c) : a * c ≤ b * c := by gcongr
example (a b : ℝ) (h : a ≤ b) : Real.exp a + 1 ≤ Real.exp b + 1 := by gcongr
example (x : ℝ) (hx : 0 < x) (h1 : x < 1) : x ^ 2 < 1 := by
  calc x ^ 2 < 1 ^ 2 := by gcongr
    _ = 1 := one_pow 2
```

Không có `hc`, ví dụ đầu để lại mục tiêu `0 ≤ c`, mục tiêu mà `gcongr` không chứng minh được. Điều này đúng, vì $a \le b$ không cho $ac \le bc$ với $c$ âm. Tactic `bound` kết hợp `gcongr`, `positivity` và một phép tìm kiếm bằng `aesop` của Mục 7.5; chẳng hạn, nó chứng minh $x^n \le y^n$ từ $0 \le x \le y$.

::: check chk:auto-inequalities
1. Tìm bằng tay một chứng chỉ cho $x \le 2$, $y \le 3$, $x + y \ge 6$.
2. Trên `ℝ`, `linarith` chứng minh được `x ≤ 8 / 7` từ $x + 2y \le 4$ và $3x - y \le 2$, nhưng không chứng minh được `x ≤ 1`. Vì sao không thể có chứng chỉ nào cho `x ≤ 1`? Hãy đưa ra điểm cho thấy điều đó.
3. Vì sao `positivity` thất bại trên `0 < x ^ 2` nhưng thành công trên `0 < x ^ 2 + 1`?
:::
