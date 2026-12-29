---
title: Thời gian ở phía trên số không
source: content/P6-stochastic-calculus/12-feynman-kac/01-fkac-opening.md
source_hash: "63124afd"
translator: agent
reviewed_by: ""
---

Cho $B$ là một chuyển động Brown xuất phát từ $0$ và gọi
$$ A_t = \int_0^t \mathbf{1}\{B_s > 0\} \, ds $$ {#eq:fkac-time-above}
là thời gian mà nó ở phía trên $0$ tính đến $t$. Do tính đối xứng, $A_1$ có trung bình $\frac12$, và một phỏng đoán theo luật số lớn sẽ đặt phần lớn khối lượng của nó ở gần $\frac12$. Sự thật thì ngược lại: $A_1$ có luật arcsin, với mật độ và hàm phân phối
$$ \begin{gathered} \frac{1}{\pi \sqrt{a (1 - a)}} , \\ \mathbb{P}(A_1 \le a) = \frac{2}{\pi} \arcsin \sqrt a , \qquad 0 \le a \le 1 . \end{gathered} $$ {#eq:fkac-arcsine}
Vậy $\mathbb{P}(A_1 \le 0.1) = 0.2048$: cứ năm quỹ đạo thì có một quỹ đạo ở phía trên $0$ nhiều nhất trong một phần mười thời gian. Các giá trị trong một phần mười ở giữa thì hiếm gặp: $\mathbb{P}(0.45 \le A_1 \le 0.55) = 0.0638$ (@fig:fkac-arcsine).

P4 đã chứng minh luật arcsin bằng các bước ngẫu nhiên và định lý Donsker (@prop:dnsk-arcsine).

::: example ex:fkac-arcsine-fraction (Tỉ lệ bằng mô phỏng)
Hàm `ArcsineFraction` của `examples/P6/feynmankac` sinh $10000$ quỹ đạo trên $[0, 1]$, mỗi quỹ đạo có $2^{14}$ bước có phân phối chuẩn, với hạt giống $121$, và với mỗi quỹ đạo, đếm các điểm lưới $k/n$ mà tại đó quỹ đạo ở phía trên $0$. Tỉ lệ các quỹ đạo có nhiều nhất một phần mười số điểm ở phía trên $0$ là $0.2083$, với sai số chuẩn $0.0041$, so với $0.2048$.
:::

::: algorithm alg:fkac-time-above (Thời gian ở phía trên số không trên một lưới)
Hàm `TimeAbove` trả về tỉ lệ các điểm $k/n$, $k = 1, \ldots, n$, mà tại đó quỹ đạo ở phía trên $0$.

```go file=examples/P6/feynmankac/feynmankac.go region=above
x, count := 0.0, 0
for k := 0; k < n; k++ {
    x += sd * src.Normal()
    if x > 0 {
        count++
    }
}
```
:::

Năm 1949, Kac tìm ra @eq:fkac-arcsine theo một con đường khác [@kac1949]. Ông chứng tỏ rằng trung bình $u(t, x) = \mathbb{E} \, e^{-\lambda A_t}$ của quỹ đạo xuất phát từ $x$ là nghiệm của
$$ \begin{gathered} \partial_t u = \tfrac12 \partial_{xx} u - \lambda \mathbf{1}\{x > 0\} \, u , \\ u(0, x) = 1 . \end{gathered} $$
Một phép biến đổi theo $t$ đưa bài toán này về một phương trình vi phân thường có các nghiệm mũ trên mỗi nửa đường thẳng, và nghiệm của nó tại $x = 0$ cho phân phối của $A_1$.

Làm sao một phương trình biết được về các quỹ đạo? Một quá trình khuếch tán có một toán tử sinh, một toán tử vi phân cho biết $f(X_t)$ thay đổi như thế nào trong một khoảng thời gian ngắn, và các trung bình trên các quỹ đạo là nghiệm của những phương trình dựng từ toán tử đó. Công thức Feynman-Kac (Mục 12.4) là trường hợp có một thế, và Mục 12.5 thực hiện phép tính của Kac.

::: check chk:fkac-opening
1. Dùng phép đối xứng $B \mapsto -B$, chứng tỏ rằng $A_1$ và $1 - A_1$ có cùng phân phối, và suy ra $\mathbb{E} A_1 = \frac12$.
2. Dùng @eq:fkac-arcsine để tính $\mathbb{P}(A_1 \ge 0.9)$ và $\mathbb{P}(A_1 \le 0.5)$.
:::
