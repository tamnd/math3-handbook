---
title: Hai loài cạnh tranh
source: content/C23-mathematical-biology/02-competing-species/02-lvco-two-competitors.md
source_hash: "8436037c"
translator: agent
reviewed_by: ""
---

Lấy hai loài cạnh tranh theo dạng đã đổi thang đo @eq:lvco-scaling. Với mỗi điểm xuất phát có cả hai cỡ đều dương, cặp cỡ đi về đâu? Câu trả lời chỉ phụ thuộc vào việc $a$ và $b$ nhỏ hơn hay lớn hơn $1$.

## Bốn kết cục

::: definition def:lvco-competition (Hai loài cạnh tranh) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Cho $a, b, \rho > 0$. **Mô hình cạnh tranh Lotka-Volterra** của hai loài cạnh tranh là
$$ x' = x (1 - x - a y) , \qquad y' = \rho \, y (1 - y - b x) , $$ {#eq:lvco-competition}
với các cỡ $x, y \ge 0$ tính theo đơn vị là sức chứa của chúng. Nếu $ab \ne 1$, điểm cân bằng trong của nó là
$$ E = (x^*, y^*) = \Big( \frac{1 - a}{1 - ab} , \frac{1 - b}{1 - ab} \Big) . $$ {#eq:lvco-inner}
:::

Các điểm cân bằng khác là $(0, 0)$, $(1, 0)$ và $(0, 1)$. Điểm $E$ là giao điểm của hai đường thẳng $x + ay = 1$ và $y + bx = 1$, trên đó $x' = 0$ và $y' = 0$. Nó nằm trong góc phần tư mở khi và chỉ khi $a, b < 1$ hoặc $a, b > 1$, vì khi đó $1 - a$, $1 - b$ và $1 - ab$ phải cùng dấu.

::: theorem thm:lvco-two-competitors (Kết cục của sự cạnh tranh) {lean="none: Mathlib chưa có lý thuyết về hệ phẳng, về tập giới hạn hay về đường cong ổn định"}
Cho $(x, y)$ là nghiệm của @eq:lvco-competition với $x(0) > 0$ và $y(0) > 0$. Khi đó nghiệm tồn tại với mọi $t \ge 0$, và:

1. nếu $a < 1 < b$ thì $(x, y) \to (1, 0)$;
2. nếu $b < 1 < a$ thì $(x, y) \to (0, 1)$;
3. nếu $a < 1$ và $b < 1$ thì $(x, y) \to E$;
4. nếu $a > 1$ và $b > 1$ thì $E$ là một điểm yên ngựa. Các điểm xuất phát trong góc phần tư mở có nghiệm dần tới $E$ gồm $E$ và hai quỹ đạo. Mọi điểm xuất phát khác dần tới $(1, 0)$ hoặc tới $(0, 1)$, và hai tập điểm xuất phát này mở và khác rỗng.
:::

::: proof
Bước 1: sự tồn tại và các cận. Các trục là bất biến: nghiệm với $y(0) = 0$ là $(x(t), 0)$, trong đó $x$ là nghiệm của phương trình logistic, và điều tương tự đúng với $x(0) = 0$. Các quỹ đạo không cắt nhau (@prop:exu-orbits-disjoint), nên một nghiệm với $x(0), y(0) > 0$ giữ $x, y > 0$. Khi đó $x' \le x(1 - x)$. Đặt $M = \max(x(0), 1)$, và giả sử $x(t) > M$ với một $t$ nào đó. Gọi $s < t$ là thời điểm cuối cùng trước $t$ có $x(s) = M$. Trên $(s, t]$ ta có $x > 1$, nên $x' < 0$ và $x(t) < x(s) = M$, điều này sai. Vậy $x \le \max(x(0), 1)$, và cũng như vậy $y \le \max(y(0), 1)$. Nghiệm nằm trong một tập compact, nên nó tồn tại với mọi $t \ge 0$ theo @thm:exu-blowup.

Bước 2: một giới hạn. Trong góc phần tư mở, $\partial x'/\partial y = -ax < 0$ và $\partial y'/\partial x = -\rho b y < 0$. Vậy @eq:lvco-competition là một hệ cạnh tranh ở đó, và theo @cor:lvco-planar-convergence của mục sau, nghiệm dần tới một điểm $p$ của góc phần tư đóng, và $p$ là một điểm cân bằng. Ở đây ta dùng việc trường là một đa thức, nên nó liên tục tại $p$.

Bước 3: những điểm cân bằng nào có thể là giới hạn. Giới hạn không phải là $(0, 0)$: gần $(0, 0)$ ta có $x'/x = 1 - x - ay > 1/2$, nên $x$ sẽ tăng từ một thời điểm nào đó trở đi, nhưng nó lại dần tới $0$. Nếu $b < 1$, giới hạn không phải là $(1, 0)$: gần $(1, 0)$ ta có $y'/y = \rho(1 - y - bx) > \rho(1 - b)/2 > 0$, và một lần nữa $y$ sẽ tăng nhưng lại dần tới $0$. Cũng như vậy, nếu $a < 1$ thì giới hạn không phải là $(0, 1)$.

Bước 4: ba trường hợp đầu. Nếu $a < 1 < b$ thì $E$ không nằm trong góc phần tư đóng, $(0, 0)$ và $(0, 1)$ bị loại, và giới hạn là $(1, 0)$. Trường hợp $b < 1 < a$ giống như vậy khi đổi chỗ hai loài. Nếu $a, b < 1$ thì ba điểm cân bằng trên các trục bị loại, và giới hạn là $E$.

Bước 5: điểm yên ngựa. Cho $a, b > 1$. Tại $E$ ta có $1 - x^* - ay^* = 0$ và $1 - y^* - bx^* = 0$, nên ma trận Jacobi tại đó là
$$ J = \begin{pmatrix} -x^* & -a x^* \\ -\rho b y^* & -\rho y^* \end{pmatrix} , \qquad \det J = \rho x^* y^* (1 - ab) < 0 . $$
Vậy hai trị riêng là số thực trái dấu, và $E$ là một điểm yên ngựa. Theo @thm:lzn-stable-manifold, tập ổn định của nó là một đường cong qua $E$, gồm $E$ và hai quỹ đạo dần tới $E$ từ hai phía. Một điểm xuất phát nằm ngoài đường cong này dần tới $(1, 0)$ hoặc tới $(0, 1)$ theo Bước 2 và Bước 3. Tại $(1, 0)$ các trị riêng là $-1$ và $\rho(1 - b) < 0$, nên $(1, 0)$ hút một lân cận theo @thm:lzn-attracting, và miền hút của nó mở (@def:lyap-basin) và chứa các điểm xuất phát dương. Điều tương tự đúng với $(0, 1)$.
:::

Số $\rho$ không có mặt trong bốn điều kiện. Một loài có tốc độ tăng trưởng thấp hơn vẫn có thể thắng, nếu nó cạnh tranh giỏi hơn.

::: example ex:lvco-four-cases (Bốn cặp số)
Lấy $\rho = 1$ và bốn cặp số dưới đây. Ma trận Jacobi của @eq:lvco-competition có các trị riêng $1$ và $\rho$ tại $(0, 0)$, $-1$ và $\rho(1 - b)$ tại $(1, 0)$, và $-\rho$ và $1 - a$ tại $(0, 1)$. Cột cuối cho trạng thái tại $t = 50$ của nghiệm xuất phát từ $(0.2, 0.3)$.

| $(a, b)$ | $E$ | trị riêng tại $E$ | tại $(1, 0)$ | tại $(0, 1)$ | trạng thái tại $t = 50$ |
| --- | --- | --- | --- | --- | --- |
| $(0.5, 1.5)$ | $(2, -2)$, ở ngoài | không có | $-1$, $-0.5$ | $-1$, $0.5$ | $(1.000, 0.000)$ |
| $(1.5, 0.5)$ | $(-2, 2)$, ở ngoài | không có | $-1$, $0.5$ | $-1$, $-0.5$ | $(0.000, 1.000)$ |
| $(0.5, 0.5)$ | $(\frac23, \frac23)$ | $-1$, $-0.3333$ | $-1$, $0.5$ | $-1$, $0.5$ | $(0.667, 0.667)$ |
| $(1.5, 1.5)$ | $(0.4, 0.4)$ | $-1$, $0.2$ | $-1$, $-0.5$ | $-1$, $-0.5$ | $(0.000, 1.000)$ |

Ở hàng cuối, đường cong ổn định của $E$ là đường chéo $y = x$, do tính đối xứng của các phương trình (@exr:lvco-diagonal-separatrix). Điểm xuất phát $(0.2, 0.3)$ nằm phía trên nó, và loài thứ hai thắng. Từ $(0.3, 0.29)$ loài thứ nhất thắng, và từ $(0.3, 0.31)$ loài thứ hai thắng, cả hai đều tại $t = 50$ với năm chữ số thập phân. @fig:lvco-four-cases cho thấy bốn chân dung pha. Các hàm `Inner` và `Jacobian` trong phần ví dụ tính các điểm cân bằng và các ma trận.

```go file=examples/C23/competition/two.go region=equilibria
// Inner returns the inner equilibrium of two competitors and whether it is positive.
func Inner(a, b float64) (x, y float64, ok bool) {
    if a*b == 1 {
        return 0, 0, false
    }
    x, y = (1-a)/(1-a*b), (1-b)/(1-a*b)
    return x, y, x > 0 && y > 0
}

// Jacobian returns the matrix of partial derivatives of the two competitors at (x, y).
func Jacobian(a, b, rho, x, y float64) [2][2]float64 {
    return [2][2]float64{
        {1 - 2*x - a*y, -a * x},
        {-rho * b * y, rho * (1 - 2*y - b*x)},
    }
}
```
:::

::: example ex:lvco-slow-winner (Loài chậm thắng)
Lấy $a = 0.5$, $b = 1.5$ và $\rho = 10$, để loài thứ hai tăng nhanh gấp mười lần loài thứ nhất. Từ $(0.01, 0.01)$, loài thứ hai đạt cỡ lớn nhất $y = 0.9671$ tại $t = 1.123$, trong khi $x$ vẫn chỉ là $0.0219$. Tại $t = 5$ trạng thái là $(0.1418, 0.7988)$. Sau đó loài thứ nhất vượt lên: hai cỡ bằng nhau, cùng bằng $0.4194$, tại $t = 7.568$. Tại $t = 10$ trạng thái là $(0.8282, 0.0192)$, và tại $t = 20$ nó là $(0.99999, 6.17 \cdot 10^{-23})$. Loài thứ hai thắng cuộc đua lúc đầu và thua trong sự cạnh tranh.
:::

::: pitfall pit:lvco-positive-start (Một điểm xuất phát trên một trục)
Trong @thm:lvco-two-competitors, cả hai cỡ ban đầu phải dương. Lấy $a = 1.5$ và $b = 0.5$, trường hợp thứ hai, khi loài thứ hai thắng. Điểm xuất phát $(0.2, 0)$ không có loài thứ hai, và nghiệm của nó là đường cong logistic $x(t) \to 1$ trên trục. Nó dần tới $(1, 0)$, một điểm cân bằng là điểm yên ngựa mà định lý loại trừ đối với các điểm xuất phát dương. Định lý sai ở đây chỉ vì $y(0) = 0$.
:::

::: check chk:lvco-two-competitors
1. Tìm $E$ và các trị riêng tại $E$ với $a = 0.25$, $b = 0.5$ và $\rho = 2$. Đó là trường hợp nào của @thm:lvco-two-competitors?
2. Chứng minh rằng $\operatorname{tr} J = -(x^* + \rho y^*)$ tại $E$, và suy ra rằng $E$ là một điểm nút ổn định hay một điểm tiêu ổn định khi $a, b < 1$.
3. Với $a = b = 2$ và $\rho = 1$, nghiệm xuất phát từ $(0.5, 0.5)$ đi về đâu?
:::
