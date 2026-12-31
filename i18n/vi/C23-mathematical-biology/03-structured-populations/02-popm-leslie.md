---
title: Các ma trận Leslie
source: content/C23-mathematical-biology/03-structured-populations/02-popm-leslie.md
source_hash: "e6d92d56"
translator: agent
reviewed_by: ""
---

Con bọ có ba lớp và một tuổi sinh đẻ. Một bảng sống thật có nhiều lớp và nhiều tuổi có sinh đẻ. Làm sao ta tìm hệ số tăng trưởng của một quần thể như vậy mà không phải tính mọi trị riêng, và khi nào mọi điểm xuất phát đều quên phân bố tuổi của nó?

## Các lớp, độ mắn đẻ và sự sống sót

::: definition def:popm-leslie (Ma trận dự phóng và ma trận Leslie) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Chia một quần thể thành $m \ge 1$ lớp, và cho $n(t) \in \mathbb{R}^m$ chứa số cá thể trong các lớp tại lần đếm của năm $t$. Một **ma trận dự phóng quần thể** là một ma trận $A \in \mathbb{R}^{m \times m}$ có các phần tử $a_{ij} \ge 0$ sao cho $n(t + 1) = A n(t)$. Phần tử $a_{ij}$ là số trung bình các cá thể của lớp $i$ ở lần đếm tiếp theo đến từ một cá thể của lớp $j$, do sống sót hoặc do được sinh ra. *Đồ thị vòng đời* của $A$ có một mũi tên từ lớp $j$ đến lớp $i$ khi $a_{ij} > 0$.

Cho các lớp là các tuổi: lớp $i$ chứa các con cái trong năm thứ $i$ của chúng. Gọi $f_i \ge 0$ là số trung bình các con cái do một con cái của lớp $i$ đẻ ra mà còn sống ở lần đếm tiếp theo, tức là độ mắn đẻ của lớp $i$. Với $1 \le i \le m - 1$, gọi $s_i \in [0, 1]$ là xác suất để một con cái của lớp $i$ sống tới lớp $i + 1$. **Ma trận Leslie** của các số này là
$$ L = \begin{pmatrix} f_1 & f_2 & \cdots & f_{m-1} & f_m \\ s_1 & 0 & \cdots & 0 & 0 \\ 0 & s_2 & \cdots & 0 & 0 \\ \vdots & & \ddots & & \vdots \\ 0 & 0 & \cdots & s_{m-1} & 0 \end{pmatrix} . $$ {#eq:popm-leslie}
Hàm sống sót $\ell_i$ là xác suất để một con mới sinh đạt tới lớp $i$: $\ell_1 = 1$ và $\ell_i = s_1 s_2 \cdots s_{i-1}$ với $2 \le i \le m$.
:::

Đồ thị của một ma trận Leslie có các mũi tên $i \to i + 1$ với $s_i > 0$ và $j \to 1$ với $f_j > 0$. Đây là đồ thị của Mục 13.6 của A2, trong đó một mũi tên từ $j$ đến $i$ ứng với $a_{ij} > 0$. Một mô hình có các lớp theo kích thước hoặc theo giai đoạn thay cho tuổi cũng có cùng dạng $n(t + 1) = A n(t)$. Ma trận của nó có thể có $a_{ii} > 0$, cho các cá thể ở lại trong giai đoạn của chúng, và có các mũi tên bỏ qua một lớp. @fig:popm-life-cycle cho thấy một đồ thị như vậy.

::: figure fig:popm-life-cycle {fig=c23-popm-life-cycle width=0.75}
Đồ thị vòng đời của một mô hình có ba giai đoạn: con non, con chưa trưởng thành và con trưởng thành. Một mũi tên từ $j$ đến $i$ mang phần tử $a_{ij}$. Các vòng là những cá thể ở lại trong giai đoạn của chúng thêm một năm, còn các mũi tên đi vào con non là các lần sinh.
:::

::: example ex:popm-three-classes (Ba lớp tuổi)
Lấy $m = 3$, $f = (0, 3, 4.5)$ và $s_1 = s_2 = 1/2$. Khi đó $\ell = (1, 1/2, 1/4)$ và
$$ L = \begin{pmatrix} 0 & 3 & 4.5 \\ 1/2 & 0 & 0 \\ 0 & 1/2 & 0 \end{pmatrix} . $$
Một con mới sinh đẻ trung bình $\ell_2 f_2 + \ell_3 f_3 = 1.5 + 1.125 = 2.625$ con cái trong đời nó. Ta dùng lại ma trận này trong @sec:popm-growth và @sec:popm-sensitivity.
:::

## Phương trình Euler-Lotka

Ta tìm một lần đếm giữ nguyên các tỉ phần của nó: $L x = \mu x$. Các hàng của @eq:popm-leslie cho $x_{i+1} = s_i x_i / \mu$, nên vectơ được xác định bởi $x_1$. Khi đó hàng thứ nhất cho một phương trình của $\mu$. Phương trình
$$ \sum_{i=1}^m \ell_i f_i \, \lambda^{-i} = 1 $$ {#eq:popm-euler-lotka}
là **phương trình Euler-Lotka** của ma trận Leslie. Tổng của nó là số con cái mà một con mới sinh đẻ ra trong đời nó, trong đó mỗi con cái được chiết khấu bằng cách chia cho $\lambda$ một lần ứng với mỗi năm tuổi của mẹ nó.

::: proposition prop:popm-euler-lotka (Phương trình Euler-Lotka) {lean="none: chứng minh là một phép khai triển theo phần bù đại số và một hàm đơn điệu của một biến; Mathlib có cả hai, nhưng không có ma trận Leslie"}
Cho $L$ là ma trận Leslie @eq:popm-leslie, và giả sử $\ell_i f_i > 0$ với một $i$ nào đó. Khi đó:

1. Một số $\mu \ne 0$ là một trị riêng của $L$ khi và chỉ khi $\sum_i \ell_i f_i \mu^{-i} = 1$. Mỗi $\mu$ như vậy có đúng một vectơ riêng, sai khác một hệ số, là $x_i = \ell_i \mu^{-(i-1)}$.
2. Đa thức đặc trưng là $p(z) = \det(zI - L) = z^m - \sum_{i=1}^m \ell_i f_i z^{m-i}$.
3. @eq:popm-euler-lotka có đúng một nghiệm $\lambda > 0$. Nó là một nghiệm đơn của $p$, nó bằng bán kính phổ $\rho(L)$, và vectơ riêng $w_i = \ell_i \lambda^{-(i-1)}$ của nó có $w \ge 0$ và $w_1 = 1$.
:::

::: proof
1\. Cho $L x = \mu x$ với $\mu \ne 0$ và $x \ne 0$. Hàng $i + 1$ của $L$ cho $s_i x_i = \mu x_{i+1}$, nên $x_i = \ell_i \mu^{-(i-1)} x_1$ với mọi $i$. Nếu $x_1 = 0$ thì $x = 0$, nên $x_1 \ne 0$, và ta có thể lấy $x_1 = 1$. Hàng 1 cho $\sum_j f_j x_j = \mu x_1$, tức là $\sum_j \ell_j f_j \mu^{-(j-1)} = \mu$. Chia cho $\mu$. Ngược lại, nếu $\mu \ne 0$ là nghiệm của phương trình này, thì vectơ $x_i = \ell_i \mu^{-(i-1)}$ thỏa mãn cả $m$ hàng. Vectơ riêng là duy nhất sai khác một hệ số, vì $x_1$ xác định nó.

2\. Khai triển $\det(zI - L)$ theo hàng thứ nhất, có các phần tử $z - f_1, -f_2, \dots, -f_m$. Xóa hàng thứ nhất và cột $j$. Phần còn lại là chéo khối: một khối tam giác cỡ $j - 1$ có đường chéo $-s_1, \dots, -s_{j-1}$, và một khối tam giác cỡ $m - j$ có đường chéo $z, \dots, z$. Vậy định thức con này là $(-1)^{j-1} \ell_j z^{m-j}$. Số hạng ứng với $j = 1$ là $(z - f_1) z^{m-1}$. Với $j \ge 2$, số hạng là $(-1)^{1+j} (-f_j) (-1)^{j-1} \ell_j z^{m-j} = -\ell_j f_j z^{m-j}$. Tổng là $z^m - \sum_j \ell_j f_j z^{m-j}$, vì $\ell_1 = 1$.

3\. Đặt $\varphi(x) = \sum_i \ell_i f_i x^{-i}$ với $x > 0$. Hàm này liên tục và giảm ngặt, vì có một số hạng dương và không có số hạng nào âm. Nó dần tới $\infty$ khi $x \to 0^+$ và dần tới $0$ khi $x \to \infty$. Vậy $\varphi(x) = 1$ có đúng một nghiệm $\lambda > 0$. Với $z \ne 0$, ta có $p(z) = z^m (1 - \varphi(z))$ theo phần 2. Vậy
$$ p'(\lambda) = m \lambda^{m-1} (1 - \varphi(\lambda)) - \lambda^m \varphi'(\lambda) = -\lambda^m \varphi'(\lambda) > 0 , $$
và $\lambda$ là một nghiệm đơn. Cho $\mu \ne 0$ là một trị riêng bất kỳ. Theo phần 1 và bất đẳng thức tam giác,
$$ 1 = \Big\lvert \sum_i \ell_i f_i \mu^{-i} \Big\rvert \le \sum_i \ell_i f_i \lvert \mu \rvert^{-i} = \varphi(\lvert \mu \rvert) . $$
Vì $\varphi$ giảm và $\varphi(\lambda) = 1$, điều này cho $\lvert \mu \rvert \le \lambda$. Trị riêng $0$ cũng nhỏ hơn $\lambda$. Vậy $\rho(L) = \lambda$. Vectơ $w$ là vectơ của phần 1 với $\mu = \lambda$.
:::

Mệnh đề không cần tính bất khả quy. Một lớp sau tuổi sinh đẻ cuối cùng, hoặc một tỉ lệ sống sót $s_i = 0$, không làm thay đổi gì trong chứng minh. Điều này quan trọng trong @sec:popm-sensitivity, nơi một bảng sống kết thúc bằng những năm không có sinh đẻ.

::: example ex:popm-euler-lotka-cases (Ba phương trình)
Với con bọ của @eq:popm-beetle, $\ell = (1, 1/2, 1/6)$ và $f = (0, 0, 6)$, nên @eq:popm-euler-lotka trở thành $\lambda^{-3} = 1$ và $\lambda = 1$. Với con bọ đã đổi của @eq:popm-beetle-two, nó trở thành $\frac12 \lambda^{-2} + \lambda^{-3} = 1$, với nghiệm $\lambda = 1.16537$. Với @ex:popm-three-classes, nó trở thành $1.5 \lambda^{-2} + 1.125 \lambda^{-3} = 1$. Thử $\lambda = 3/2$: $1.5/2.25 + 1.125/3.375 = 2/3 + 1/3 = 1$. Vậy $\lambda = 3/2$, và quần thể tăng thêm một nửa mỗi năm.
:::

Hàm `EulerLotka` của phần ví dụ tìm nghiệm bằng phương pháp chia đôi. Nó chỉ dùng tính chất $\varphi$ giảm.

```go file=examples/C23/structured/leslie.go region=eulerlotka
// EulerLotka returns the root x > 0 of sum_i l_i f_i x^(-i) = 1; some l_i f_i must be > 0.
func EulerLotka(f, s []float64) float64 {
    l := Survivorship(s, len(f))
    phi := func(x float64) (sum float64) {
        for i := range f {
            sum += l[i] * f[i] * math.Pow(x, -float64(i+1))
        }
        return sum
    }
    lo, hi := 1e-9, 1+LeslieR0(f, s) // phi(x) <= R0/x for x >= 1
    for range 200 {
        if mid := (lo + hi) / 2; phi(mid) > 1 {
            lo = mid
        } else {
            hi = mid
        }
    }
    return (lo + hi) / 2
}
```

## Khi nào một ma trận Leslie là nguyên thủy?

Nhắc lại từ Mục 13.6 của A2 rằng một ma trận $A \ge 0$ là [[irreducible-matrix|bất khả quy]] nếu đồ thị của nó có một đường đi độ dài ít nhất 1 từ mỗi đỉnh đến mỗi đỉnh. Nó là [[primitive-matrix|nguyên thủy]] nếu $A^t > 0$ với một $t$ nào đó. Với một ma trận Leslie, có thể đọc cả hai tính chất từ các tuổi sinh đẻ.

::: proposition prop:popm-primitive (Các ma trận Leslie nguyên thủy) {lean="none: chứng minh cần các đường đi của đồ thị của một ma trận Leslie và một phép đếm độ dài của chúng; Mathlib không có phép đếm như vậy"}
Cho $L$ là ma trận Leslie @eq:popm-leslie với $s_1, \dots, s_{m-1} > 0$ và $f_m > 0$. Gọi $I = \{ i : f_i > 0 \}$ là tập các tuổi sinh đẻ, và gọi $d$ là ước chung lớn nhất của $I$. Khi đó $L$ bất khả quy, và $L$ nguyên thủy khi và chỉ khi $d = 1$.
:::

::: proof
Các mũi tên của đồ thị là $i \to i + 1$ với $1 \le i \le m - 1$ và $j \to 1$ với $j \in I$. Từ một lớp $j$ đến một lớp $i$ có đường đi $j \to j + 1 \to \dots \to m \to 1 \to 2 \to \dots \to i$, dùng mũi tên $m \to 1$ vì $m \in I$. Nó có độ dài $m - j + i \ge 1$. Vậy $L$ bất khả quy.

Bây giờ xét các hành trình khép kín từ lớp 1 về lớp 1. Mũi tên duy nhất đi ra từ một lớp $i < m$ mà không đi tới lớp 1 là $i \to i + 1$. Vậy một hành trình khép kín chỉ gặp lớp 1 tại hai đầu của nó là $1 \to 2 \to \dots \to j \to 1$ với $j \in I$, và nó có độ dài $j$. Mỗi hành trình khép kín tại lớp 1 là một chuỗi các hành trình như vậy. Vậy độ dài của các hành trình khép kín tại lớp 1 đúng là các tổng $j_1 + \dots + j_q$ với $q \ge 1$ và mọi $j_k \in I$. Vì mọi phần tử trên các mũi tên đều dương, $(L^t)_{11} > 0$ khi và chỉ khi $t$ là một tổng như vậy.

Cho $d > 1$. Mỗi tổng như vậy là một bội của $d$, nên $(L^t)_{11} = 0$ với mọi $t$ không phải là bội của $d$. Nếu $L^t > 0$ với một $t$ nào đó, thì $L^{t'} > 0$ với mọi $t' \ge t$, vì $L$ không có cột nào bằng không: cột $j$ chứa $s_j > 0$ với $j < m$, và cột $m$ chứa $f_m > 0$. Điều này sai với $t' = dt + 1$. Vậy $L$ không nguyên thủy.

Cho $d = 1$. Các tổ hợp nguyên $\sum_{i \in I} c_i i$ với $c_i \in \mathbb{Z}$ tạo thành một nhóm con của $\mathbb{Z}$. Nhóm con đó là $d' \mathbb{Z}$, với $d'$ là phần tử dương nhỏ nhất của nó, và $d'$ chia hết mỗi $i \in I$, nên $d' = 1$. Gom các số hạng dương và các số hạng âm của một tổ hợp có giá trị 1: $1 = P - N$, trong đó $P$ và $N$ là các tổng của các phần tử của $I$ hoặc bằng 0. Nếu $N = 0$, thì $P = 1$, nên $1 \in I$ và mọi $t \ge 1$ là một tổng. Nếu $N \ge 1$, lấy $t \ge N^2$ và viết $t = qN + r$ với $0 \le r < N$. Khi đó $q \ge N > r$ và
$$ t = (q - r) N + r (N + 1) = (q - r) N + r P , $$
là một tổng của các phần tử của $I$. Vậy $(L^t)_{11} > 0$ với mọi $t \ge N^2$. Với mọi $i$ và $j$, đường đi $j \to \dots \to m \to 1$ có độ dài $a = m - j + 1$ và đường đi $1 \to \dots \to i$ có độ dài $b = i - 1$. Vì mọi phần tử đều $\ge 0$,
$$ (L^t)_{ij} \ge (L^b)_{i1} \, (L^{t-a-b})_{11} \, (L^a)_{1j} > 0 \quad \text{với } t \ge N^2 + 2m . $$
Vậy $L^t > 0$ với $t \ge N^2 + 2m$, và $L$ nguyên thủy.
:::

Ta gọi $d$ là chu kỳ của ma trận Leslie. Với con bọ, $I = \{3\}$ và $d = 3$, đó là chu kỳ ba năm của @sec:popm-opening. Với con bọ đã đổi, $I = \{2, 3\}$ và $d = 1$. Ở đây $1 = 3 - 2$, nên $N = 2$, và chứng minh cho $\tilde L^t > 0$ với $t \ge 10$. Một phép tính trực tiếp cho thấy $\tilde L^5$ là lũy thừa dương đầu tiên.

::: pitfall pit:popm-last-class (Những năm sau lần sinh cuối cùng)
@prop:popm-primitive cần $f_m > 0$. Lấy $f = (1, 1, 0)$ và $s_1 = s_2 = 1/2$. Các tuổi sinh đẻ $\{1, 2\}$ có ước chung 1, nhưng cột thứ ba của $L$ bằng $0$: một con cái trong năm thứ ba của nó không đẻ con cái nào và chết. Vậy mọi lũy thừa $L^t$ đều có cột thứ ba bằng không, và $L$ không bất khả quy, cũng không nguyên thủy. Một điểm xuất phát chỉ có các con cái của lớp 3 bị tuyệt chủng sau một bước. Với các điểm xuất phát khác, hệ số tăng trưởng vẫn là nghiệm $\lambda$ của $\lambda^{-1} + \frac12 \lambda^{-2} = 1$, theo @prop:popm-euler-lotka, mệnh đề không cần tính bất khả quy.
:::

::: check chk:popm-leslie
1. Ma trận Leslie với $f = (0, 0, 1, 1)$ và $s_1 = s_2 = s_3 = 0.9$ có nguyên thủy không? Chu kỳ của nó là bao nhiêu?
2. Viết $\det(zI - L)$ với $m = 2$, và đối chiếu nó với phần 2 của @prop:popm-euler-lotka.
3. Tìm công thức tường minh của $\lambda$ với $f = (1, 1, 0)$ và $s_1 = s_2 = 1/2$.
:::
