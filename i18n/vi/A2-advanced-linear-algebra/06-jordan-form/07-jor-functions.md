---
title: Lũy thừa, hàm mũ và tính ổn định
source: content/A2-advanced-linear-algebra/06-jordan-form/07-jor-functions.md
source_hash: "91198f9d"
translator: agent
reviewed_by: ""
---

A1 đã giải $\mathbf{x}' = A\mathbf{x}$ và $\mathbf{u}_{k+1} = A\mathbf{u}_k$ với $A$ chéo hóa được, và báo trước rằng một ma trận khiếm khuyết sinh ra các số hạng như $t e^{\lambda t}$ (@rem:eig-jordan). Dạng Jordan cho các số hạng này trong trường hợp tổng quát. Nếu $A = S J S^{-1}$, thì $A^m = S J^m S^{-1}$ và $e^{tA} = S e^{tJ} S^{-1}$, theo cùng lập luận như trong @thm:exp-diagonal. Lũy thừa hay hàm mũ của một ma trận chéo khối là ma trận chéo khối gồm các lũy thừa hay hàm mũ của các khối. Vậy chỉ cần biết chúng cho một khối $J_k(\lambda) = \lambda I + N$, với $N = N_k$.

Các ma trận $\lambda I$ và $N$ giao hoán, và $N^j$ có các số một ở các phần tử $(i, i + j)$ và các số không ở mọi chỗ khác, với $N^k = 0$. Vậy công thức nhị thức áp dụng được, và tổng của nó dừng sau $k$ số hạng.

::: proposition prop:jor-power (Lũy thừa của một khối Jordan)
Với $m \geq 0$,
$$ J_k(\lambda)^m = \sum_{j=0}^{k-1} \binom{m}{j} \lambda^{m-j} N^j . $$
Vậy phần tử $(i, i + j)$ của $J_k(\lambda)^m$ là $\binom{m}{j} \lambda^{m-j}$, với $\binom{m}{j} = 0$ khi $j > m$, và các phần tử phía dưới đường chéo bằng $0$.
:::

Chẳng hạn,
$$ J_3(\lambda)^m = \begin{bmatrix} \lambda^m & m \lambda^{m-1} & \binom{m}{2} \lambda^{m-2} \\ 0 & \lambda^m & m \lambda^{m-1} \\ 0 & 0 & \lambda^m \end{bmatrix}. $$

::: theorem thm:jor-exp-block (Hàm mũ của một khối Jordan)
Với mọi số thực $t$,
$$ e^{t J_k(\lambda)} = e^{\lambda t} \sum_{j=0}^{k-1} \frac{t^j}{j!} N^j = e^{\lambda t} \begin{bmatrix} 1 & t & \frac{t^2}{2!} & \cdots & \frac{t^{k-1}}{(k-1)!} \\ & 1 & t & \ddots & \vdots \\ & & \ddots & \ddots & \frac{t^2}{2!} \\ & & & 1 & t \\ & & & & 1 \end{bmatrix}. $$
:::

::: proof
Các ma trận $t\lambda I$ và $tN$ giao hoán, nên $e^{t\lambda I + tN} = e^{t\lambda I} e^{tN}$ (@pit:dyn-exp-sum). Nhân tử thứ nhất là $e^{\lambda t} I$. Trong chuỗi của $e^{tN}$ mỗi số hạng với $j \geq k$ bằng $0$, vì $N^k = 0$. Phần còn lại là tổng hữu hạn.
:::

Mỗi phần tử của $e^{tJ}$ trên đường chéo thứ $j$ phía trên đường chéo chính là $t^j e^{\lambda t} / j!$. Vậy chương trình tính $e^{tJ_k(\lambda)}$ tính $k$ số này, mỗi số từ số trước nó, rồi chép chúng dọc theo các đường chéo.

::: algorithm alg:jor-exp-block (Hàm mũ của một khối Jordan)
1. đặt $c_0 = e^{\lambda t}$
2. với $j = 1, \dots, k - 1$, đặt $c_j = c_{j-1} \cdot t / j$
3. với mỗi $i \leq j'$, đặt phần tử $(i, j')$ bằng $c_{j' - i}$, và đặt các phần tử khác bằng $0$
:::

```go file=examples/A2/jordan/jordan.go region=expblock
c := make([]float64, n) // c[k] = t^k e^(λt) / k!
c[0] = math.Exp(lambda * t)
for k := 1; k < n; k++ {
    c[k] = c[k-1] * t / float64(k)
}
e := make([][]float64, n)
for i := range n {
    e[i] = make([]float64, n)
    for j := i; j < n; j++ {
        e[i][j] = c[j-i]
    }
}
```

Phép thử trong `examples/A2/jordan` so sánh kết quả với các tổng riêng của chuỗi @eq:dyn-exp. @fig:jor-exp-entries vẽ các phần tử với $\lambda = -1$. Mỗi phần tử lúc đầu tăng, vì nhân tử $t^j$ lớn lên, rồi giảm về $0$, vì $e^{-t}$ thắng thế.

::: figure fig:jor-exp-entries {fig=a2-jor-exp-entries width=0.8}
Các phần tử $t^j e^{-t} / j!$ của $e^{t J_4(-1)}$, với $j = 0, 1, 2, 3$. Phần tử ứng với $j$ đạt cực đại tại $t = j$. Cả bốn đều dần tới $0$.
:::

::: example ex:jor-degenerate-node (Nút suy biến)
Với $\mathbf{x}' = J_2(\lambda) \mathbf{x}$, tức là $x_1' = \lambda x_1 + x_2$ và $x_2' = \lambda x_2$, định lý cho
$$ \mathbf{x}(t) = e^{\lambda t} \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix} \mathbf{x}(0), \qquad x_1(t) = e^{\lambda t} (x_1(0) + t\, x_2(0)), \quad x_2(t) = e^{\lambda t} x_2(0). $$
Với $\lambda < 0$, mọi nghiệm đều dần tới $\mathbf{0}$, và mọi nghiệm nằm ngoài trục $x_1$ đi vào tiếp xúc với trục đó, đường thẳng duy nhất gồm các vectơ riêng. Đây là nút suy biến của @fig:jor-degenerate-node. Một ma trận chéo hóa được với trị riêng kép $\lambda < 0$ có $e^{tA} = e^{\lambda t} I$, và các nghiệm của nó đi thẳng vào.
:::

::: figure fig:jor-degenerate-node {fig=a2-jor-degenerate-node width=0.6}
Các nghiệm của $\mathbf{x}' = J_2(-1)\mathbf{x}$. Có một đường thẳng duy nhất gồm các vectơ riêng, là trục $x_1$. Mỗi nghiệm nằm ngoài trục đó đều rẽ hướng, và đi vào $\mathbf{0}$ tiếp xúc với trục.
:::

Các phần tử của $J^m$ và $e^{tJ}$ cho phép kiểm tra tính ổn định với mọi ma trận. A1 chỉ chứng minh nó cho các ma trận chéo hóa được (@prop:stability).

::: corollary cor:jor-stability (Tính ổn định với mọi ma trận)
Cho $A$ là một ma trận thực hoặc phức cỡ $n \times n$.

1. Hệ $\mathbf{x}' = A\mathbf{x}$ ổn định đúng khi mọi trị riêng của $A$ có phần thực âm.
2. Phép lặp $\mathbf{u}_{k+1} = A\mathbf{u}_k$ ổn định đúng khi mọi trị riêng của $A$ có $|\lambda| < 1$. Khi đó $A^m \to 0$.
:::

::: proof
Viết $A = S J S^{-1}$ trên $\mathbb{C}$ (@cor:jor-complex). Khi đó $e^{tA} \to 0$ đúng khi $e^{tJ} \to 0$, và $A^m \to 0$ đúng khi $J^m \to 0$.

Phần 1. Giả sử mọi trị riêng có $\operatorname{Re} \lambda < 0$. Các phần tử của $e^{tJ}$ là $0$ hoặc $t^j e^{\lambda t} / j!$, với $|t^j e^{\lambda t}| = t^j e^{t \operatorname{Re} \lambda} \to 0$ khi $t \to \infty$. Vậy $e^{tA} \to 0$, và mọi nghiệm $e^{tA} \mathbf{x}_0$ dần tới $\mathbf{0}$ (@thm:linear-ode). Ngược lại, giả sử $A \mathbf{v} = \lambda \mathbf{v}$ với $\mathbf{v} \neq \mathbf{0}$ và $\operatorname{Re} \lambda \geq 0$. Khi đó $e^{\lambda t} \mathbf{v}$ là một nghiệm với $|e^{\lambda t}| \geq 1$, nên nó không dần tới $\mathbf{0}$. Nếu $A$ thực còn $\mathbf{v}$ không thực, phần thực và phần ảo của $e^{\lambda t} \mathbf{v}$ là các nghiệm thực, và chúng không cùng dần tới $\mathbf{0}$.

Phần 2. Giả sử mọi $|\lambda| < 1$. Một phần tử của $J^m$ là $0$ hoặc $\binom{m}{j} \lambda^{m-j}$ với $j < n$, và $\binom{m}{j} |\lambda|^{m-j} \leq m^j |\lambda|^{m-j} \to 0$, vì một cấp số nhân có công bội nhỏ hơn $1$ thắng mọi lũy thừa của $m$. Vậy $A^m \to 0$. Ngược lại, nếu $A\mathbf{v} = \lambda \mathbf{v}$ với $|\lambda| \geq 1$, thì $\mathbf{u}_m = \lambda^m \mathbf{v}$ không dần tới $\mathbf{0}$.
:::

Dạng Jordan làm thay đổi tốc độ, không làm thay đổi giới hạn. Các nghiệm tắt dần như $t^{k-1} e^{t \operatorname{Re} \lambda}$, trong đó $k$ là cỡ của khối lớn nhất, và một khối lớn có thể làm một nghiệm tăng trong một thời gian dài trước khi tắt dần (@fig:jor-exp-entries). Với một trị riêng có $\operatorname{Re} \lambda = 0$, một khối cỡ $1$ cho các nghiệm bị chặn, còn một khối cỡ $2$ trở lên cho các nghiệm tăng như $t^{k-1}$.

::: proposition prop:jor-det-exp (Định thức của một hàm mũ)
Với mọi ma trận phức $A$ cỡ $n \times n$, $\det e^A = e^{\operatorname{tr} A}$. Nói riêng $e^A$ khả nghịch.
:::

::: proof
Viết $A = S J S^{-1}$. Khi đó $e^A = S e^J S^{-1}$, nên $\det e^A = \det e^J$. Theo @thm:jor-exp-block với $t = 1$, $e^J$ là ma trận tam giác trên với các phần tử trên đường chéo $e^{\lambda_1}, \dots, e^{\lambda_n}$, trong đó các $\lambda_i$ là các trị riêng của $A$ tính cả bội. Vậy $\det e^J = e^{\lambda_1 + \dots + \lambda_n} = e^{\operatorname{tr} J} = e^{\operatorname{tr} A}$, vì các ma trận đồng dạng có cùng vết.
:::

## Dạng Jordan thực

Một ma trận thực có trị riêng không thực thì không có dạng Jordan thực theo nghĩa của @def:jor-form, vì dạng của nó có các phần tử không thực. A1 đã giải quyết điều này cho các ma trận cỡ $2 \times 2$ bằng khối quay-co giãn $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ (@prop:eig-real-form). Cùng ý tưởng đó áp dụng được cho mọi khối.

::: definition def:jor-real-form (Khối Jordan thực, dạng Jordan thực)
Cho $a, b$ thực với $b \neq 0$, đặt $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, và cho $k \geq 1$. **Khối Jordan thực** $C_k(a, b)$ là ma trận cỡ $2k \times 2k$ có $k$ bản sao của $C$ trên đường chéo khối, $I_2$ ở mỗi vị trí khối $(i, i+1)$, và $0$ ở mọi chỗ khác. Một **dạng Jordan thực** là một ma trận chéo khối có các khối là các khối Jordan $J_k(\lambda)$ với $\lambda$ thực và các khối Jordan thực $C_k(a, b)$.
:::

::: theorem thm:jor-real (Dạng Jordan thực)
Mọi ma trận vuông thực $A$ đều đồng dạng, qua một ma trận thực khả nghịch, với một dạng Jordan thực. Mỗi cặp khối $J_k(a - bi)$ và $J_k(a + bi)$ trong dạng Jordan phức của $A$ trở thành một khối $C_k(a, b)$.
:::

::: proof
Vì $A$ thực, phép liên hợp đưa một xích $\mathbf{v}_1, \dots, \mathbf{v}_k$ của $A - \lambda I$ tới một xích $\bar{\mathbf{v}}_1, \dots, \bar{\mathbf{v}}_k$ của $A - \bar\lambda I$, và đưa $G_\lambda$ lên $G_{\bar\lambda}$. Vậy ta có thể lấy một cơ sở Jordan trong đó các xích ứng với $\bar \lambda$ là liên hợp của các xích ứng với $\lambda$, và các xích ứng với các trị riêng thực là thực. Với một cặp có $\lambda = a - bi$, viết $\mathbf{v}_j = \mathbf{x}_j + i \mathbf{y}_j$. Phương trình $A \mathbf{v}_j = \lambda \mathbf{v}_j + \mathbf{v}_{j-1}$ tách thành phần thực và phần ảo:
$$ A \mathbf{x}_j = a \mathbf{x}_j + b \mathbf{y}_j + \mathbf{x}_{j-1}, \qquad A \mathbf{y}_j = -b \mathbf{x}_j + a \mathbf{y}_j + \mathbf{y}_{j-1}. $$
Vậy trong các vectơ $\mathbf{x}_1, \mathbf{y}_1, \dots, \mathbf{x}_k, \mathbf{y}_k$ ma trận của $A$ là $C_k(a, b)$. $2k$ vectơ này sinh ra cùng không gian phức như hai xích, vì $\mathbf{x}_j = (\mathbf{v}_j + \bar{\mathbf{v}}_j)/2$ và $\mathbf{y}_j = (\mathbf{v}_j - \bar{\mathbf{v}}_j)/(2i)$. Vậy danh sách mới vẫn là một cơ sở của $\mathbb{C}^n$, và các vectơ của nó là thực. Một danh sách thực độc lập trên $\mathbb{C}$ thì độc lập trên $\mathbb{R}$, nên nó là một cơ sở của $\mathbb{R}^n$.
:::

Với một khối $C_k(a, b)$ các nghiệm của $\mathbf{x}' = A\mathbf{x}$ kết hợp đường xoắn ốc của @prop:dyn-rotation với các nhân tử $t^j$. @fig:jor-real-blocks cho thấy trường hợp $k = 2$.

::: figure fig:jor-real-blocks {fig=a2-jor-real-blocks panels=2 width=1.0}
Trái: khuôn mẫu của khối Jordan thực $C_2(a, b)$, với hai khối quay-co giãn $C$ trên đường chéo và $I_2$ phía trên chúng. Phải: hai tọa độ đầu của nghiệm của $\mathbf{x}' = C_2(-0.3, 2)\,\mathbf{x}$ với $\mathbf{x}(0) = e_3$. Nhân tử $t e^{-0.3 t}$ làm đường xoắn ốc lúc đầu lớn ra, rồi co lại về $\mathbf{0}$.
:::

::: check chk:jor-functions
Tính $J_2(\lambda)^{10}$ và $e^{t J_2(0)}$. Hệ $\mathbf{x}' = J_2(0) \mathbf{x}$ có ổn định không? Các nghiệm của nó có bị chặn không?
:::
