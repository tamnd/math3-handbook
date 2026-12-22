---
title: "Tính các trị riêng"
source: content/N11-elliptic-equations/08-eigenvalue-problems/09-eei-computing.md
source_hash: "dc0b8d2a"
translator: agent
reviewed_by: ""
---

## Các cận từ hai phía

@ex:eei-barta lấy một hàm dương, áp dụng nghịch đảo của $L$, và được một cận dưới tốt hơn. Ta lặp lại điều này trên một lưới. Với $-u'' + bu'$ trên $(0, 1)$ và giá trị biên bằng không, $n$ bước có độ dài $h = \frac1n$ và sai phân trung tâm cho ta ma trận
$$ (Lw)_i = - \frac{w_{i+1} - 2 w_i + w_{i-1}}{h^2} + b \, \frac{w_{i+1} - w_{i-1}}{2h} , \qquad w_0 = w_n = 0 . $$ {#eq:eei-grid}
Nếu $|b| < 2n$ thì các hệ số của $w_{i+1}$ và $w_{i-1}$ âm, và trong mỗi hàng trừ hàng đầu và hàng cuối, tổng các phần tử bằng $0$. Giả sử $Lw \ge 0$. Tại một điểm mà $w$ nhỏ nhất, phương trình nói rằng $w_i$ ít nhất là một trung bình có trọng số của hai giá trị kề nó. Vậy một giá trị nhỏ nhất $\le 0$ lan tới các giá trị biên, và $w = 0$. Đây là nguyên lý cực đại trên lưới. Nó nói rằng $L^{-1}$ tồn tại và mọi phần tử của $L^{-1}$ đều dương.

Theo định lý Perron (@exr:eei-perron) áp dụng cho $L^{-1}$, ma trận $L$ có một trị riêng $\lambda_1 > 0$ với một vectơ riêng dương. Áp dụng định lý đó cho ma trận chuyển vị, ta được một vectơ $\ell$ có các phần tử dương với $\ell^{\mathsf T} L^{-1} = \lambda_1^{-1} \, \ell^{\mathsf T}$. (Trị riêng là như nhau: nhân với vectơ riêng dương của $L$.) Lấy $v$ là một vectơ bất kỳ có các phần tử dương, và đặt $w = L^{-1} v$. Khi đó
$$ \min_i \frac{v_i}{w_i} \le \lambda_1 \le \max_i \frac{v_i}{w_i} . $$ {#eq:eei-bounds}
Để chứng minh, gọi $q$ là giá trị nhỏ nhất. Từ $v \ge qw$ ta được $\ell \cdot v \ge q \, \ell \cdot w = \frac{q}{\lambda_1} \, \ell \cdot v$, và $\ell \cdot v > 0$. Cận trên được chứng minh theo cùng cách.

Bây giờ lấy $w$ làm $v$ mới. Các cận không thể xấu đi: $v \ge qw$ cho ta $w = L^{-1} v \ge q L^{-1} w$, tức là giá trị nhỏ nhất tiếp theo ít nhất là $q$. Việc chia $v$ cho phần tử lớn nhất của nó không thay đổi điều gì.

::: algorithm alg:eei-principal (Phép lặp nghịch đảo có cận)
Đầu vào: một ma trận $L$ có nghịch đảo gồm các phần tử dương, và một sai số cho phép. Đầu ra: các số $q_- \le \lambda_1 \le q_+$ và một vectơ dương $v$. Bắt đầu với $v = (1, \dots, 1)$. Lặp lại: giải $Lw = v$. Gọi $q_-$ và $q_+$ là số nhỏ nhất và số lớn nhất trong các thương $v_i / w_i$. Thay $v$ bằng $w / \max_i w_i$. Dừng khi $q_+ - q_-$ không vượt quá sai số cho phép, hoặc sau $1000$ bước.
:::

```go file=examples/N11/eigen/eigen.go region=principal
// Principal computes the principal eigenvalue of l by inverse iteration. The
// inverse of l must have positive entries. The eigenvalue lies between low and
// high in each step, and the loop ends when high - low <= tol, or after 1000
// steps.
func Principal(l Tridiagonal, tol float64) (low, high float64, v []float64, steps int) {
    v = make([]float64, len(l.Di))
    for i := range v {
        v[i] = 1
    }
    for {
        w := l.Solve(v)
        low, high = math.Inf(1), 0
        top := 0.0
        for i := range v {
            q := v[i] / w[i] // the quotient Lw / w at the point i
            low, high = math.Min(low, q), math.Max(high, q)
            top = math.Max(top, w[i])
        }
        for i := range v {
            v[i] = w[i] / top
        }
        steps++
        if high-low <= tol || steps == 1000 {
            return low, high, v, steps
        }
    }
}
```

Ma trận có ba đường chéo, nên mỗi bước cần số phép tính bằng một bội cố định của $n$. Với $b = 4$ và $n = 800$, chương trình cho các cận sau.

| Bước | $q_-$ | $q_+$ | Bước | $q_-$ | $q_+$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $9.5817$ | $3458.8$ | $6$ | $13.8403$ | $13.9011$ |
| $2$ | $12.3713$ | $23.9819$ | $8$ | $13.8665$ | $13.8727$ |
| $3$ | $13.2229$ | $15.3181$ | $10$ | $13.8693$ | $13.8699$ |
| $4$ | $13.6164$ | $14.2295$ | $12$ | $13.8695$ | $13.8696$ |

Giá trị chính xác của toán tử vi phân là $\pi^2 + 4 = 13.86960$. Về sau, mỗi bước nhân khoảng cách $q_+ - q_-$ với thừa số $\lambda_1 / \lambda_2 = \frac{\pi^2 + 4}{4 \pi^2 + 4} = 0.319$. Ta không cần tính đối xứng. Với một ma trận đối xứng, thương Rayleigh sẽ cho ta cận trên, nhưng ở đây nó không có ý nghĩa gì.

::: pitfall pit:eei-grid-bounds (Các cận bao quanh số nào)
Các cận @eq:eei-bounds đúng cho ma trận. Với $n = 800$, chúng tiến tới $13.86957$ chứ không phải $13.86960$. Hiệu này do lưới gây ra, và nó giảm như $h^2$. Một sai số cho phép nhỏ hơn không khử được nó. Để có các cận đúng cho toán tử vi phân, hãy dùng @cor:eei-min-max với một hàm, không phải với một vectơ.
:::

## Đếm các mảnh

Để đếm các miền nút, ta xem dấu trên một lưới. Hai điểm kề nhau có cùng dấu thì thuộc cùng một miền. Ta bắt đầu với mỗi điểm là một miền, rồi ghép các miền lại từng cặp một. Mỗi tập điểm là một cây, trong đó mỗi điểm biết điểm cha của nó, và gốc đại diện cho cả tập.

::: algorithm alg:eei-nodal (Số miền nút)
Đầu vào: các giá trị của $u$ tại các điểm trong của một lưới, và một số $\varepsilon \ge 0$. Đầu ra: số miền nút. Bỏ qua các điểm có $|u| \le \varepsilon$. Đi qua các điểm còn lại theo từng hàng. Với mỗi điểm, cộng $1$ vào số đếm, và lấy điểm đó làm gốc của một cây mới. So sánh nó với điểm kề ở phía trên và điểm kề ở bên trái. Nếu hai dấu giống nhau và hai gốc khác nhau, ghép hai cây và trừ $1$.
:::

```go file=examples/N11/eigen/eigen.go region=nodal
// NodalDomains counts the nodal domains of a function on a grid. Two neighbors
// in a row or a column belong together if their values have the same sign.
// Values of size at most eps count as zero.
func NodalDomains(u [][]float64, eps float64) int {
    m := len(u[0])
    parent := make([]int, len(u)*m)
    var root func(i int) int
    root = func(i int) int {
        if parent[i] != i {
            parent[i] = root(parent[i])
        }
        return parent[i]
    }
    count := 0
    for i, row := range u {
        for j, v := range row {
            k := i*m + j
            parent[k] = k
            if math.Abs(v) <= eps {
                continue
            }
            count++ // a new domain, until it meets an old one
            if i > 0 && v*u[i-1][j] > 0 && math.Abs(u[i-1][j]) > eps {
                if a, b := root(k), root(k-m); a != b {
                    parent[a] = b
                    count--
                }
            }
            if j > 0 && v*row[j-1] > 0 && math.Abs(row[j-1]) > eps {
                if a, b := root(k), root(k-1); a != b {
                    parent[a] = b
                    count--
                }
            }
        }
    }
    return count
}
```

Một lưới chỉ thấy những gì rộng hơn bước của nó. Hai miền cùng dấu chạm nhau tại một giao điểm của các đường nút vẫn tách rời, vì các điểm kề theo đường chéo không được tính. Nhưng một dải nối hẹp hơn $h$ thì bị mất, và khi đó số đếm quá lớn. Vì vậy ta thay đổi $n$ và xem số đếm có giữ nguyên không.

Với $n = 240$, chương trình tìm được các số ghi ở dưới các hình vuông trong @fig:eei-nodal. Chúng phù hợp với lý thuyết trong @ex:eei-square-ten. Với hình chữ nhật có các cạnh $1$ và $\sqrt2$, hàm riêng $\sin j \pi x \, \sin \frac{k \pi y}{\sqrt2}$ có $jk$ miền nút và trị riêng $\frac{\pi^2}{2} (2 j^2 + k^2)$. Các vị trí đầu tiên là

| Vị trí | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $(j, k)$ | $(1, 1)$ | $(1, 2)$ | $(2, 1)$ | $(1, 3)$ | $(2, 2)$ | $(2, 3)$ | $(1, 4)$ | $(3, 1)$ | $(3, 2)$ | $(2, 4)$ |
| số miền | $1$ | $2$ | $2$ | $3$ | $4$ | $6$ | $4$ | $3$ | $6$ | $8$ |

Cận Courant đạt được ở các vị trí $1$, $2$ và $6$. @exr:eei-compute-nodal đi tiếp tới vị trí $50$ và không tìm thấy vị trí nào khác. Có một lý do, và nó dùng hai định lý mà ta chỉ mới phát biểu. Cho $u$ là một hàm riêng ứng với $\lambda_k$ trong một miền phẳng $U$, với $m$ miền nút $G$. Mỗi miền có $\lambda_1(G) \le \lambda_k$, nên $|G| \ge 18.168 / \lambda_k$ theo @eq:eei-faber-krahn. Lấy tổng theo mọi $G$, ta được $m \le \lambda_k |U| / 18.168$. Theo luật Weyl, $\lambda_k |U| \approx 4 \pi k$ với $k$ lớn, và vì vậy
$$ \limsup_{k \to \infty} \frac{m}{k} \le \frac{4 \pi}{18.168} = \frac{4}{j_{0,1}^2} = 0.692 . $$ {#eq:eei-pleijel}
Vậy cận Courant chỉ đạt được một số hữu hạn lần. Đây là một định lý của Pleijel [@pleijel1956].

## Luật Weyl với phần dư {#sec:eei-n12-link link=N12}

Mục tùy chọn này nối chương này với N12 Lý thuyết phổ. Phần còn lại của cuốn sách không phụ thuộc vào mục này.

Còn lại hai câu hỏi, và N12 bàn tiếp về hai câu hỏi này.

*Luật Weyl chính xác đến đâu?* Gọi $N(\lambda)$ là số trị riêng $\lambda_k \le \lambda$ của $-\Delta$ trong một miền phẳng $U$. Với hình chữ nhật $(0, a) \times (0, b)$, đó là số cặp $j, k \ge 1$ với $\frac{j^2}{a^2} + \frac{k^2}{b^2} \le \frac{\lambda}{\pi^2}$. Đây là các điểm có tọa độ nguyên trong một phần tư của một hình elip. Diện tích của phần này là $\frac{ab}{4\pi} \lambda$. Các điểm trên hai trục bị bỏ ra ngoài, và điều này làm mất một nửa của các độ dài $\frac{a \sqrt\lambda}{\pi}$ và $\frac{b \sqrt\lambda}{\pi}$. Vậy ta dự đoán
$$ N(\lambda) \approx \frac{|U|}{4 \pi} \, \lambda - \frac{|\partial U|}{4 \pi} \, \sqrt\lambda , $$ {#eq:eei-weyl-two}
trong đó $|\partial U|$ là độ dài của biên. Với hình vuông đơn vị và $\lambda = 10000$, số hạng đầu là $795.8$, cả hai số hạng cho ta $763.9$, và số đếm là $764$. Năm 1913, Weyl nêu giả thuyết rằng nói chung có một số hạng thứ hai [@weyl1913b]. Ivrii chứng minh điều này năm 1980 [@ivrii1980], cho các miền trơn mà trong đó các đường đi tuần hoàn của một quả bi-a lập thành một tập có độ đo không. Trong chứng minh, người ta theo dõi các sóng trong một thời gian ngắn, và N12 chỉ ra sóng và trị riêng liên hệ với nhau thế nào.

*Nếu nghịch đảo không compact thì sao?* Trong toàn bộ $\mathbb{R}^n$, phương trình $-\Delta u = \lambda u$ có các nghiệm bị chặn $e^{i \xi \cdot x}$ trong đó $|\xi|^2 = \lambda$, với mỗi $\lambda \ge 0$, và không nghiệm nào thuộc $L^2$. Danh sách các trị riêng trở thành một phổ liên tục. Để nói về nó, người ta xem $-\Delta$ là một toán tử không bị chặn, chỉ được định nghĩa trên một không gian con trù mật của $L^2$. Một thế năng có thể đưa danh sách trở lại: $-u'' + x^2 u$ trên $\mathbb{R}$ có các trị riêng $1, 3, 5, \dots$ và một nghịch đảo compact.

::: check chk:eei-computing
1. Trong @eq:eei-grid, lấy $b = 4$ và $n = 2$. Hãy tính ma trận và $\lambda_1$. Vì sao @eq:eei-bounds cho giá trị chính xác ngay ở bước đầu tiên?
2. Vì sao @alg:eei-principal không thể tìm được $\lambda_2$?
3. @alg:eei-nodal dùng các điểm kề ở phía trên và bên trái, nhưng không dùng các điểm kề ở phía dưới và bên phải. Vì sao chúng không bị bỏ quên?
4. Lấy $b = 9$ và $n = 3$, khi đó điều kiện $|b| < 2n$ không được thỏa mãn. Hãy tính ma trận $2 \times 2$ của @eq:eei-grid. Các trị riêng của nó có thực không?
:::
