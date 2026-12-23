---
title: Tam giác hóa
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/05-inv-triangularization.md
source_hash: "960ec2ad"
translator: agent
reviewed_by: ""
---

Không phải toán tử nào cũng có một cơ sở gồm các vectơ riêng. Nhưng trên trường số phức, mọi toán tử đều có một ma trận tam giác trên, và các trị riêng xuất hiện trên đường chéo của nó. Một ma trận tam giác trên đến từ một xích các không gian con bất biến, mỗi số chiều một không gian.

::: definition def:inv-flag (Cờ) {lean="none: Mathlib chỉ có cờ như các xích cực đại của một thứ tự, không có điều kiện V_j có số chiều j"}
Cho $\dim V = n$. Một **cờ** trong $V$ là một xích các không gian con $\{0\} = V_0 \subset V_1 \subset \dots \subset V_n = V$ với $\dim V_j = j$ cho mỗi $j$.
:::

Một cơ sở $v_1, \dots, v_n$ cho cờ $V_j = \operatorname{span}(v_1, \dots, v_j)$. Mỗi cờ đều đến từ một cơ sở theo cách này: lấy $v_j$ thuộc $V_j$ nhưng không thuộc $V_{j-1}$. Khi đó $v_1, \dots, v_j$ độc lập theo A1, @prop:add-vector, nên chúng là một cơ sở của $V_j$. @fig:inv-flag cho thấy một cờ trong $\mathbb{R}^3$.

::: figure fig:inv-flag {fig=a2-inv-flag width=0.6}
Một cờ trong $\mathbb{R}^3$: điểm $0$, đường thẳng $V_1$ qua $v_1$, mặt phẳng $V_2$ qua $v_1$ và $v_2$, và không gian $V_3 = \mathbb{R}^3$. Khi mỗi $V_j$ bất biến dưới $T$, ma trận của $T$ trong cơ sở $v_1, v_2, v_3$ là tam giác trên.
:::

::: proposition prop:inv-triangular-flag (Ma trận tam giác và cờ) {lean="none: phát biểu dùng cờ với điều kiện V_j có số chiều j, mà Mathlib không có"}
Cho $\mathcal{B} = (v_1, \dots, v_n)$ là một cơ sở của $V$. Ma trận $[T]_{\mathcal{B}}$ là tam giác trên đúng khi mỗi không gian con $V_j = \operatorname{span}(v_1, \dots, v_j)$ bất biến dưới $T$.
:::

::: proof
Cột $j$ của $[T]_{\mathcal{B}}$ có các số không bên dưới đường chéo đúng khi $Tv_j$ thuộc $V_j$. Nếu mỗi $V_j$ bất biến thì $Tv_j$ thuộc $V_j$. Nếu mỗi $Tv_i$ thuộc $V_i$ thì với $i \leq j$ nó thuộc $V_i \subseteq V_j$, nên $V_j$ bất biến.
:::

::: definition def:inv-triangularizable (Tam giác hóa được) {lean="none: Mathlib không có toán tử tam giác hóa được theo nghĩa có một cơ sở cho ma trận tam giác trên"}
Một toán tử $T$ trên một không gian hữu hạn chiều là **tam giác hóa được** khi có một cơ sở cho nó một ma trận tam giác trên. Một ma trận vuông là tam giác hóa được khi nó đồng dạng với một ma trận tam giác trên.
:::

Một đa thức tách thành các nhân tử bậc nhất trên $F$ khi nó là tích của các nhân tử $x - \lambda$ với mọi $\lambda$ thuộc $F$. Một trường là đóng đại số khi mỗi đa thức bậc ít nhất $1$ trên nó có một nghiệm trong nó. Trên một trường như vậy, mỗi đa thức đều tách thành các nhân tử bậc nhất: tách ra một nhân tử $x - \lambda$ ứng với một nghiệm $\lambda$, rồi lặp lại. Trường $\mathbb{C}$ đóng đại số theo định lý cơ bản của đại số. Trường $\mathbb{R}$ thì không, vì $x^2 + 1$ không có nghiệm thực.

::: theorem thm:inv-triangularization (Tam giác hóa) {lean="none: Mathlib có các không gian riêng suy rộng sinh ra V khi đa thức đặc trưng tách, nhưng không có một cơ sở cho ma trận tam giác trên"}
Cho $T$ là một toán tử trên một không gian vectơ $V$ trên $F$ với $1 \leq \dim V < \infty$. Khi đó $T$ tam giác hóa được đúng khi đa thức đặc trưng của nó tách thành các nhân tử bậc nhất trên $F$. Đường chéo của một ma trận tam giác của $T$ chứa các trị riêng của $T$, mỗi trị riêng xuất hiện số lần bằng bội đại số của nó. Trên $\mathbb{C}$, hay trên mọi trường đóng đại số, mọi toán tử đều tam giác hóa được.
:::

::: proof
Gọi $\chi_T$ là đa thức đặc trưng. Giả sử $[T]_{\mathcal{B}}$ là tam giác trên với đường chéo $t_{11}, \dots, t_{nn}$. Khi đó $xI - [T]_{\mathcal{B}}$ là tam giác trên, và định thức của nó là tích các phần tử trên đường chéo (A1, @prop:triangular-det). Vậy $\chi_T = (x - t_{11}) \cdots (x - t_{nn})$, tách thành các nhân tử bậc nhất, và các $t_{jj}$ là các nghiệm của $\chi_T$ tính cả bội.

Với chiều ngược lại, ta quy nạp theo $n = \dim V$. Với $n = 1$, mọi ma trận đều là tam giác. Cho $n > 1$ và $\chi_T = (x - \lambda_1) \cdots (x - \lambda_n)$. Nghiệm $\lambda_1$ là một trị riêng, nên $T$ có một vectơ riêng $v_1$, và $U = \operatorname{span}(v_1)$ bất biến. Theo @cor:inv-charpoly-factors, $\chi_T = (x - \lambda_1) \chi_{T/U}$. Ta giản ước nhân tử $x - \lambda_1$ ở hai vế, và được $\chi_{T/U} = (x - \lambda_2) \cdots (x - \lambda_n)$, tách thành các nhân tử bậc nhất. Không gian $V/U$ có số chiều $n - 1$. Theo giả thiết quy nạp, nó có một cơ sở $c_2, \dots, c_n$ trong đó ma trận của $T/U$ là tam giác trên. Chọn $v_j$ thuộc $V$ với $v_j + U = c_j$.

Các vectơ $v_1, \dots, v_n$ là một cơ sở của $V$. Nếu $a_1 v_1 + \dots + a_n v_n = 0$ thì $a_2 c_2 + \dots + a_n c_n = 0 + U$, nên $a_2 = \dots = a_n = 0$, và khi đó $a_1 = 0$. Chúng là $n$ vectơ độc lập trong một không gian số chiều $n$. Với $j \geq 2$, $Tv_j + U = (T/U)(c_j)$ là một tổ hợp của $c_2, \dots, c_j$, nên $Tv_j$ là một tổ hợp của $v_2, \dots, v_j$ cộng với một vectơ của $U$. Vậy $Tv_j$ thuộc $\operatorname{span}(v_1, \dots, v_j)$, và ma trận là tam giác trên.
:::

Dưới dạng ma trận: với mỗi ma trận phức $A$ cỡ $n \times n$ có một $Q$ khả nghịch với $A = QTQ^{-1}$ và $T$ tam giác trên. Chương 9 chỉ ra rằng có thể chọn $Q$ là unita. Đó là dạng Schur, đầu ra chuẩn của các chương trình tính trị riêng.

::: example ex:inv-triangularize-2 (Một ma trận cỡ hai nhân hai)
Cho $A = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$. Khi đó $\chi_A = x^2 - 4x + 4 = (x - 2)^2$, và $A - 2I = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ có hạng $1$. Vậy các vectơ riêng chỉ là các bội của $v_1 = (1, -1)$, và $A$ không chéo hóa được. Lấy $v_2 = (1, 0)$. Khi đó $Av_2 = (3, -1) = v_1 + 2v_2$, và
$$ Q = \begin{bmatrix} 1 & 1 \\ -1 & 0 \end{bmatrix}, \qquad Q^{-1} A Q = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix} . $$
:::

Chứng minh này là một thuật toán, gọi là hạ bậc: tìm một vectơ riêng, đặt nó đầu tiên trong cơ sở, rồi tiếp tục với khối dưới bên phải. Trong số học dấu phẩy động, vectơ riêng của mỗi bước đến từ một phép lặp. Mã của chúng ta dùng phép lặp thương Rayleigh từ các điểm xuất phát ngẫu nhiên, và Chương 14 sẽ quay lại các phương pháp như vậy. Thuật toán đặt vectơ riêng $v$ đầu tiên, và lấp phần còn lại của cơ sở bằng các vectơ chính tắc $e_i$ với $i \neq j$, trong đó $v_j$ là phần tử lớn nhất của $v$. Vậy ma trận cơ sở mới $P$ có định thức $\pm v_j \neq 0$.

::: algorithm alg:inv-triangularize (Tam giác hóa bằng hạ bậc)
1. đặt $T = A$ và $Q = I$
2. với $k = 1, \dots, n - 1$
3. | gọi $C$ là khối dưới bên phải của $T$, có cỡ $n - k + 1$
4. | tìm một trị riêng $\lambda$ và một vectơ riêng $v$ của $C$
5. | gọi $j$ là chỉ số của phần tử của $v$ có giá trị tuyệt đối lớn nhất
6. | cho $P$ có các cột $v$ và $e_i$ với $i \neq j$, và $\hat{P} = \operatorname{diag}(I_{k-1}, P)$
7. | thay $T$ bằng $\hat{P}^{-1} T \hat{P}$ và $Q$ bằng $Q\hat{P}$
8. | đặt các phần tử của cột $k$ bên dưới đường chéo bằng $0$
9. trả về $T$ và $Q$, với $AQ = QT$
:::

Bước lặp của đoạn mã thay đổi các hàng và các cột $k, \dots, n$ của $T$. Tích $\hat{P}^{-1} T \hat{P}$ không cần tính nghịch đảo, vì $P$ chỉ khác $I$ ở một cột. Mỗi bước giữ nguyên $Q^{-1} A Q = T$, và cột $k$ mới là $\lambda e_k$ sai khác một sai số làm tròn, vì $P^{-1} C P e_1 = P^{-1} C v = \lambda e_1$.

```go file=examples/A2/proj/triangular.go region=deflate
// b is the lower right block of t, and b v = lambda v.
_, v, err := Eigenpair(block(t, k))
if err != nil {
    return nil, nil, err
}
j := largest(v) // v_j is not zero, so P is invertible
// left multiplication by P^-1 changes the rows k to n-1
for c := 0; c < n; c++ {
    col := make([]complex128, n-k)
    for i := range col {
        col[i] = t[k+i][c]
    }
    col = solveExchange(v, j, col)
    for i := range col {
        t[k+i][c] = col[i]
    }
}
for _, m := range []CMatrix{t, q} { // right multiplication by P
    for r := range m {
        m[r] = mulExchange(m[r], k, v, j)
    }
}
for i := k + 1; i < n; i++ { // P^-1 b P has the first column lambda e_1
    t[i][k] = 0
}
```

Các phép thử chạy thuật toán trên các ma trận thực và phức ngẫu nhiên cỡ từ $2$ đến $6$, trên một phép quay, và trên một ma trận có một trị riêng và quá ít vectơ riêng. Chúng kiểm tra rằng $T$ là tam giác trên, rằng $AQ = QT$, và rằng vết và định thức của $A$ là tổng và tích các phần tử trên đường chéo của $T$ (A1, @thm:trace-det-eigenvalues).

Trên $\mathbb{R}$, định lý nói rằng một ma trận thực tam giác hóa được trên $\mathbb{R}$ đúng khi mọi trị riêng của nó đều thực. Một phép quay của mặt phẳng thì không. Nhưng mỗi toán tử thực vẫn có một không gian con bất biến nhỏ.

::: proposition prop:inv-real-invariant (Toán tử thực) {lean="none: chứng minh cần một trị riêng phức của phức hóa của T cùng phần thực và phần ảo của nó, và nó dài"}
Mỗi toán tử $T$ trên một không gian vectơ thực $V$ với $1 \leq \dim V < \infty$ có một không gian con bất biến số chiều $1$ hoặc $2$.
:::

::: proof
Gọi $A$ là ma trận của $T$ trong một cơ sở. Đa thức đặc trưng của nó có một nghiệm phức $\lambda = a + bi$, theo định lý cơ bản của đại số. Nếu $b = 0$ thì $\lambda$ là một trị riêng thực, và một vectơ riêng sinh ra một đường thẳng bất biến. Nếu $b \neq 0$, lấy một vectơ riêng phức $z = x + iy$ với $x, y$ thuộc $\mathbb{R}^n$. Phần thực và phần ảo của $Az = (a + bi)(x + iy)$ cho
$$ Ax = ax - by, \qquad Ay = bx + ay . $$
Vậy $\operatorname{span}(x, y)$ bất biến dưới $A$. Nó không phải $\{0\}$, vì $z \neq 0$, và nó có số chiều $1$ hoặc $2$. Các vectơ của $V$ có tọa độ thuộc $\operatorname{span}(x, y)$ tạo thành không gian con bất biến của $T$.
:::

Với ma trận mở đầu, $\lambda = 1 + i$ có vectơ riêng $(1, -i, 0)$, nên $x = (1, 0, 0)$ và $y = (0, -1, 0)$. Chúng sinh ra mặt phẳng bất biến $z = 0$. Lặp lại chứng minh của @thm:inv-triangularization với mệnh đề này thay cho một vectơ riêng. Kết quả là một cơ sở trong đó ma trận của $T$ là tam giác trên khối, với các khối chéo cỡ $1$ hoặc $2$.

::: check chk:inv-triangularization
Ma trận quay $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ có tam giác hóa được trên $\mathbb{R}$ không? Trên $\mathbb{C}$ thì sao? Nếu có, những số nào nằm trên đường chéo?
:::
