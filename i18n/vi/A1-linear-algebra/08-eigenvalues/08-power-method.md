---
title: Phương pháp lũy thừa
source: content/A1-linear-algebra/08-eigenvalues/08-power-method.md
source_hash: "75594b9f"
translator: agent
reviewed_by: ""
---

Với một ma trận $2 \times 2$ hay $3 \times 3$, bạn có thể tìm đa thức đặc trưng và các nghiệm của nó bằng tay. Một ma trận từ ứng dụng có thể có hàng nghìn hay hàng triệu hàng, và @rem:eig-no-formula giải thích vì sao đa thức là công cụ không thích hợp cho nó. Nhưng @sec:diagonalization đã chỉ ra một sự kiện đơn giản hơn: khi bạn nhân một vectơ với $A$ nhiều lần, phương của nó quay dần về phía vectơ riêng của trị riêng có độ lớn lớn nhất. Máy tính nhân với $A$ rất nhanh. Vậy hãy nhân, và quan sát phương.

Bắt đầu với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ và $\mathbf{x}_0 = (1, 0)$:
$$ A\mathbf{x}_0 = (4, 2), \quad A^2\mathbf{x}_0 = (18, 14), \quad A^3\mathbf{x}_0 = (86, 78), \quad A^4\mathbf{x}_0 = (422, 406) . $$
Tỉ số giữa hai thành phần lần lượt là $0.5$, $0.78$, $0.91$, $0.96$, và nó tiến tới 1, tỉ số của vectơ riêng $(1, 1)$. Mỗi vectơ mới gấp khoảng 5 lần vectơ trước, và 5 là trị riêng. Mục này biến nhận xét đó thành một phương pháp và chứng minh khi nào nó hiệu quả.

## Phương pháp

Các thành phần của $A^k\mathbf{x}_0$ tăng như $5^k$, và khi $k$ lớn chúng vượt quá phạm vi số của máy tính. Chỉ có phương là quan trọng, nên ở mỗi bước ta chia cho một số. Một lựa chọn đơn giản là thành phần có giá trị tuyệt đối lớn nhất. Để đọc ra trị riêng, ta dùng một thương cho giá trị chính xác trên các vectơ riêng.

::: definition def:eig-rayleigh (Thương Rayleigh)
[Thương Rayleigh]{.idx} của một ma trận $A$ cỡ $n \times n$ tại một vectơ khác không $\mathbf{x}$ là
$$ R(\mathbf{x}) = \frac{\mathbf{x} \cdot A\mathbf{x}}{\mathbf{x} \cdot \mathbf{x}} . $$ {#eq:eig-rayleigh}
Nếu $A\mathbf{x} = \lambda\mathbf{x}$ thì $R(\mathbf{x}) = \lambda(\mathbf{x} \cdot \mathbf{x})/(\mathbf{x} \cdot \mathbf{x}) = \lambda$. Ngoài ra $R(c\mathbf{x}) = R(\mathbf{x})$ với mọi số $c \neq 0$.
:::

::: lean def:eig-rayleigh
:::

Chương 12 nghiên cứu thương $R$ cho các ma trận đối xứng (@def:rayleigh-quotient), khi đó nó có nhiều cấu trúc hơn.

::: algorithm alg:power-method (Phương pháp lũy thừa)
1. chọn một vectơ ban đầu $\mathbf{x}_0 \neq \mathbf{0}$
2. với $k = 0, 1, 2, \dots$ cho đến khi các giá trị ước lượng không còn thay đổi:
3. $\quad \mathbf{y} \gets A\mathbf{x}_k$
4. $\quad \mathbf{x}_{k+1} \gets \mathbf{y} / m$, trong đó $m$ là giá trị tuyệt đối lớn nhất của các thành phần của $\mathbf{y}$
5. trả về $\mathbf{x}_k$ làm vectơ riêng và $R(\mathbf{x}_k)$ làm trị riêng
:::

Phép chia tỉ lệ không làm thay đổi phương, nên $\mathbf{x}_k$ là một bội dương của $A^k\mathbf{x}_0$. Trong Go:

```go file=examples/A1/eigen/power.go region=iterate
x = append([]float64(nil), x...)
for range k {
    x = scale(mulVec(a, x)) // x <- Ax, divided by its largest entry
}
return x, Rayleigh(a, x)
```

```go file=examples/A1/eigen/power.go region=rayleigh
ax := mulVec(a, x)
return dot(x, ax) / dot(x, x)
```

::: example ex:eig-power-table (Phương pháp lũy thừa với $A$)
Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ và $\mathbf{x}_0 = (1, 0)$, các vectơ $\mathbf{x}_k$ có thành phần thứ nhất bằng 1, còn thành phần thứ hai và thương Rayleigh của chúng là:

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| thành phần thứ hai của $\mathbf{x}_k$ | 0 | 0.5 | 0.7778 | 0.9070 | 0.9621 | 0.9847 | 0.9939 |
| $R(\mathbf{x}_k)$ | 4 | 5 | 5.0769 | 5.0415 | 5.0182 | 5.0075 | 5.0030 |

Sai số $1 - (\text{thành phần thứ hai})$ lần lượt là $0.5, 0.222, 0.093, 0.038, 0.015, 0.006$. Mỗi sai số bằng khoảng $0.4$ lần sai số trước, và $0.4 = 2/5$ là tỉ số của hai trị riêng. @fig:power-method vẽ các phương này.
:::

::: figure fig:power-method {fig=a1-power-method width=0.7}
Các vectơ lặp đầu tiên của phương pháp lũy thừa với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ từ $\mathbf{x}_0 = (1, 0)$, vẽ dưới dạng vectơ đơn vị. Chúng quay dần về đường thẳng riêng của trị riêng 5 (tô màu nhấn), và góc giữa chúng với đường thẳng đó giảm theo hệ số khoảng $2/5$ sau mỗi bước. Đường thẳng riêng của trị riêng 2 vẽ bằng nét đứt.
:::

## Vì sao phương pháp hiệu quả

::: proposition prop:power-method (Sự hội tụ của phương pháp lũy thừa)
Cho $A$ là ma trận cỡ $n \times n$ có một cơ sở gồm các vectơ riêng $\mathbf{v}_1, \dots, \mathbf{v}_n$ với các trị riêng thực $\lambda_1, \dots, \lambda_n$, sắp thứ tự sao cho
$$ |\lambda_1| > |\lambda_2| \ge |\lambda_3| \ge \dots \ge |\lambda_n| . $$
Cho $\mathbf{x}_0 = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$ với $c_1 \neq 0$. Khi đó
$$ \frac{A^k\mathbf{x}_0}{c_1\lambda_1^k} = \mathbf{v}_1 + \mathbf{e}_k , \qquad \|\mathbf{e}_k\| \le K \left|\frac{\lambda_2}{\lambda_1}\right|^k , $$ {#eq:eig-power-error}
trong đó $K = \sum_{i \ge 2} |c_i/c_1|\,\|\mathbf{v}_i\|$ không phụ thuộc vào $k$. Do đó phương của $A^k\mathbf{x}_0$ tiến tới phương của $\mathbf{v}_1$, và $R(A^k\mathbf{x}_0) \to \lambda_1$ khi $k \to \infty$.
:::

::: proof
Điều kiện $|\lambda_1| > |\lambda_2|$ cho $\lambda_1 \neq 0$. Theo @prop:eig-recurrence,
$$ A^k\mathbf{x}_0 = c_1\lambda_1^k\mathbf{v}_1 + \sum_{i \ge 2} c_i\lambda_i^k\mathbf{v}_i = c_1\lambda_1^k\Big(\mathbf{v}_1 + \sum_{i \ge 2} \frac{c_i}{c_1}\Big(\frac{\lambda_i}{\lambda_1}\Big)^k\mathbf{v}_i\Big) . $$
Đây là @eq:eig-power-error với $\mathbf{e}_k$ bằng tổng cuối cùng. Theo bất đẳng thức tam giác và $|\lambda_i| \le |\lambda_2|$ với $i \ge 2$,
$$ \|\mathbf{e}_k\| \le \sum_{i \ge 2} \Big|\frac{c_i}{c_1}\Big|\,\Big|\frac{\lambda_i}{\lambda_1}\Big|^k\|\mathbf{v}_i\| \le K\Big|\frac{\lambda_2}{\lambda_1}\Big|^k . $$
Vì $|\lambda_2/\lambda_1| < 1$, cận trên này dần tới 0, nên $\mathbf{e}_k \to \mathbf{0}$.

Với thương, $R$ không thay đổi khi đối số của nó được nhân với một số khác không, nên $R(A^k\mathbf{x}_0) = R(\mathbf{v}_1 + \mathbf{e}_k)$. Tử số và mẫu số của $R(\mathbf{v}_1 + \mathbf{e}_k)$ là tổng của các tích các thành phần của $\mathbf{v}_1 + \mathbf{e}_k$, nên chúng tiến tới $\mathbf{v}_1 \cdot A\mathbf{v}_1$ và $\mathbf{v}_1 \cdot \mathbf{v}_1 \neq 0$. Thương của chúng tiến tới $R(\mathbf{v}_1) = \lambda_1$.
:::

::: lean prop:power-method
:::

Chứng minh cũng cho biết tốc độ. Sau mỗi bước, sai số giảm theo hệ số $|\lambda_2/\lambda_1|$. Khi hai trị riêng lớn nhất có độ lớn gần nhau, phương pháp chạy chậm. @fig:power-convergence so sánh ba ma trận.

::: figure fig:power-convergence {fig=a1-power-convergence width=0.8}
Khoảng cách từ $\mathbf{x}_k/\|\mathbf{x}_k\|$ đến vectơ riêng đơn vị gần nhất ứng với trị riêng lớn nhất, trên thang lũy thừa của 10, với ba ma trận. Với ma trận $A$ của chương này, tỉ số là $|\lambda_2/\lambda_1| = 0.4$; với ma trận $B$ của @ex:eig-three-by-three, tỉ số là $0.5$; và với $G = \begin{bmatrix} 0.95 & 0.05 \\ 0.05 & 0.95 \end{bmatrix}$, có các trị riêng 1 và 0.9, tỉ số là $0.9$. Mỗi đường giảm với hệ số góc $\log_{10}|\lambda_2/\lambda_1|$.
:::

::: example ex:eig-power-fail (Một phản ví dụ)
Ma trận $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ có các trị riêng 1 và $-1$, cùng độ lớn. Từ $\mathbf{x}_0 = (1, 0)$, phương pháp cho $(0, 1), (1, 0), (0, 1), \dots$ và không bao giờ ổn định. Giả thiết $|\lambda_1| > |\lambda_2|$ không thỏa mãn. Với ma trận quay-co giãn của @ex:eig-real-form, hai trị riêng lớn nhất là một cặp liên hợp có cùng môđun, và các vectơ lặp quay mãi mãi.
:::

## Phép lặp nghịch đảo

Phương pháp lũy thừa chỉ tìm được trị riêng có độ lớn lớn nhất. Để tìm một trị riêng khác, hãy thay đổi ma trận. Nếu $A\mathbf{v} = \lambda\mathbf{v}$ và $\sigma$ không phải là trị riêng thì $(A - \sigma I)\mathbf{v} = (\lambda - \sigma)\mathbf{v}$, và theo @prop:eig-powers
$$ (A - \sigma I)^{-1}\mathbf{v} = \frac{1}{\lambda - \sigma}\mathbf{v} . $$
Trị riêng có độ lớn lớn nhất của $(A - \sigma I)^{-1}$ ứng với trị riêng $\lambda$ của $A$ gần [độ dịch]{.idx} $\sigma$ nhất. Vậy phương pháp lũy thừa áp dụng cho $(A - \sigma I)^{-1}$ tìm được $\lambda$ đó. Ta không bao giờ tính ma trận nghịch đảo. Mỗi bước giải một hệ bằng phép khử.

::: algorithm alg:inverse-iteration (Phép lặp nghịch đảo)
1. chọn một độ dịch $\sigma$ gần trị riêng cần tìm, và một vectơ ban đầu $\mathbf{x}_0 \neq \mathbf{0}$
2. với $k = 0, 1, 2, \dots$ cho đến khi các giá trị ước lượng không còn thay đổi:
3. $\quad$ giải $(A - \sigma I)\mathbf{y} = \mathbf{x}_k$
4. $\quad \mathbf{x}_{k+1} \gets \mathbf{y}/m$, trong đó $m$ là giá trị tuyệt đối lớn nhất của các thành phần của $\mathbf{y}$
5. trả về $\mathbf{x}_k$ và $R(\mathbf{x}_k)$
:::

```go file=examples/A1/eigen/power.go region=inverse
n := len(a)
m := make(Matrix, n) // the matrix A - sI
for i := range a {
    m[i] = append([]float64(nil), a[i]...)
    m[i][i] -= s
}
for range k {
    y, err := det.Solve(m, x) // solve (A - sI) y = x
    if err != nil {
        return nil, 0, err
    }
    x = scale(y)
}
return x, Rayleigh(a, x), nil
```

::: example ex:eig-inverse-iteration (Tìm trị riêng nhỏ hơn)
Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, lấy $\sigma = 1.5$. Các trị riêng của $(A - 1.5I)^{-1}$ là $1/(5 - 1.5) \approx 0.29$ và $1/(2 - 1.5) = 2$, nên phương pháp tìm được trị riêng 2 của $A$, với tốc độ $0.29/2 \approx 0.14$. Từ $\mathbf{x}_0 = (1, 0)$, thành phần thứ hai của $\mathbf{x}_k$ bằng $-1$ với $k \ge 1$, và:

| $k$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| thành phần thứ nhất của $\mathbf{x}_k$ | 0.75 | 0.53125 | 0.50439 | 0.50063 | 0.50009 |
| $R(\mathbf{x}_k)$ | 1.92 | 1.9772 | 1.9965 | 1.9995 | 1.9999 |

Các vectơ tiến tới $(0.5, -1)$, một bội của vectơ riêng $(1, -2)$.
:::

Độ dịch càng gần $\lambda$ thì tỉ số càng nhỏ và phương pháp càng nhanh. Độ dịch tốt nhất ở mỗi bước chính là giá trị ước lượng hiện thời $R(\mathbf{x}_k)$. Lựa chọn này là [phép lặp thương Rayleigh]{.idx}, và với các ma trận đối xứng, sau mỗi bước nó làm số chữ số đúng tăng lên khoảng ba lần [@trefethenbau1997, Lecture 27].

::: remark rem:eig-power-practice (Phương pháp lũy thừa được dùng ở đâu)
Chương 9 dùng phương pháp lũy thừa để xếp hạng các trang web: ma trận ở đó có hàng triệu hàng nhưng ít phần tử khác không, nên mỗi tích $A\mathbf{x}$ đều rẻ. Với các ma trận dày cỡ vừa phải, các chương trình dùng thuật toán QR, thuật toán này chạy một dạng của phương pháp lũy thừa trên mọi vectơ riêng cùng một lúc [@trefethenbau1997, Lecture 28].
:::

::: pitfall pit:eig-power-start
Nếu $c_1 = 0$ thì các vectơ lặp chính xác không bao giờ đến được $\mathbf{v}_1$. Với $A$ và $\mathbf{x}_0 = (1, -2)$, phương pháp dừng lại ở vectơ riêng ứng với 2. Với số dấu phẩy động, sai số làm tròn thường tạo ra một $c_1$ nhỏ, và số này sau đó lớn dần, nhưng bạn không nên trông cậy vào điều này. Một vectơ ban đầu ngẫu nhiên làm cho khả năng $c_1 = 0$ rất thấp.
:::

::: pitfall pit:eig-power-stop
“Các giá trị ước lượng không còn thay đổi” không phải là bằng chứng rằng chúng đúng. Khi $|\lambda_2/\lambda_1|$ gần 1, các giá trị ước lượng thay đổi chậm từ rất lâu trước khi chúng đến gần $\lambda_1$. Hãy kiểm tra kết quả bằng cách tính $\|A\mathbf{x} - R(\mathbf{x})\mathbf{x}\|$, đại lượng này bằng 0 với một cặp riêng chính xác.
:::

::: check chk:eig-power
1. Thực hiện bằng tay hai bước của phương pháp lũy thừa cho $\begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$ từ $\mathbf{x}_0 = (1, 1)$. Phương pháp tìm được trị riêng nào, và nhanh đến mức nào?
2. Với một ma trận có các trị riêng 10, 9 và 1, cần khoảng bao nhiêu bước để sai số giảm đi 1000 lần?
3. Bạn sẽ dùng độ dịch nào để tìm trị riêng 2 của $B = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$ bằng phép lặp nghịch đảo?
:::
