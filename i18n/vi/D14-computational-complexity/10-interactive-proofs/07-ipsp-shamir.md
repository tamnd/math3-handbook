---
title: "Định lý Shamir"
source: content/D14-computational-complexity/10-interactive-proofs/07-ipsp-shamir.md
source_hash: "15a2617d"
translator: agent
reviewed_by: ""
---

## Lượng từ xem như toán tử

Một công thức có lượng từ $\forall x_1 \exists x_2 \cdots \varphi$ là một trò chơi có $2^n$ kết cục. Ta thay các tổng của mục trước bằng các phép toán khác. Với một đa thức $g$ và một biến $x_i$, gọi $g|_{x_i = 0}$ và $g|_{x_i = 1}$ là các đa thức thu được khi thay một số vào $x_i$. Đặt
$$ \forall_i \, g = g|_{x_i = 0} \cdot g|_{x_i = 1} , \qquad \exists_i \, g = g|_{x_i = 0} + g|_{x_i = 1} - g|_{x_i = 0} \cdot g|_{x_i = 1} . $$ {#eq:ipsp-quantifiers}
Trên các số $0$ và $1$, đây là “và” và “hoặc”. Vậy ta có thể hỏi bên chứng minh lần lượt về từng biến, như trước. Nhưng mỗi toán tử có một tích, và có thể tăng gấp đôi bậc theo mỗi biến còn lại. Sau $n - 1$ toán tử cho $x_n, \dots, x_2$, bậc theo $x_1$ có thể gấp $2^{n-1}$ lần bậc trong $\hat\varphi$.

Lối thoát dựa vào việc chỉ các giá trị tại $0$ và $1$ là quan trọng, và ở đó $x^2 = x$. Ta định nghĩa [[linearization-operator|**toán tử tuyến tính hóa**]]
$$ \Lambda_i \, g = (1 - x_i) \cdot g|_{x_i = 0} + x_i \cdot g|_{x_i = 1} $$ {#eq:ipsp-linearize}
Đa thức này có cùng các giá trị với $g$ tại các điểm có $x_i \in \{0, 1\}$, và bậc của đa thức này theo $x_i$ nhiều nhất là $1$. Toán tử này lấy từ chứng minh của A. Shen cho định lý [@shen1992].

::: example ex:ipsp-linearize (Tuyến tính hóa)
Cho $g = x^3 y + x^2 y^2$. Với $x = 0$, đa thức này là $0$, và với $x = 1$, đa thức này là $y + y^2$. Vậy tuyến tính hóa theo $x$ cho $x (y + y^2)$. Với $y = 0$, kết quả này là $0$, và với $y = 1$, kết quả này là $2x$. Vậy tuyến tính hóa theo $y$ cho $2xy$. Nói chung, mỗi lũy thừa $x^a$ với $a \geq 1$ trở thành $x$.
:::

Với một công thức $Q_1 x_1 \cdots Q_n x_n \, \varphi$, sau mỗi lượng từ $Q_i$ ta viết các phép tuyến tính hóa theo $x_1, \dots, x_i$:
$$ Q_1 \Lambda_1 \; \; Q_2 \Lambda_1 \Lambda_2 \; \; Q_3 \Lambda_1 \Lambda_2 \Lambda_3 \; \; \cdots \; \; Q_n \Lambda_1 \cdots \Lambda_n \; \hat\varphi . $$ {#eq:ipsp-row}
Ở đây $Q_i$ là toán tử $\forall_i$ hoặc $\exists_i$. Toán tử đứng cạnh $\hat\varphi$ được áp dụng trước tiên. Có $J = n + \frac{n(n+1)}2$ toán tử. @fig:ipsp-operators cho thấy dãy này với $n = 3$.

::: figure fig:ipsp-operators {fig=d14-ipsp-operators width=1}
Dãy @eq:ipsp-row với $n = 3$. Bên dưới mỗi toán tử ghi một cận cho bậc, theo biến của toán tử đó, của đa thức mà toán tử được áp dụng vào. Số $D$ là bậc lớn nhất của $\hat\varphi$ theo một biến.
:::

::: lemma lem:ipsp-row (Giá trị và bậc) {lean="none: Mathlib có các ánh xạ đa tuyến tính, nhưng chưa có các toán tử này trên các đa thức"}
Cho $\hat\varphi$ là một đa thức trên $\mathbb{F}_p$ theo $x_1, \dots, x_n$, và tại mỗi điểm của $\{0, 1\}^n$ có giá trị $1$ hoặc $0$ của một công thức $\varphi$. Giả sử bậc của đa thức này theo mỗi biến nhiều nhất là $D$, với $D \geq 1$.

1. Dãy @eq:ipsp-row có giá trị $1$ trong $\mathbb{F}_p$ nếu $Q_1 x_1 \cdots Q_n x_n \, \varphi$ đúng, và có giá trị $0$ nếu công thức này sai.
2. Đặt $d_j = 1$ nếu toán tử thứ $j$ là một lượng từ, $d_j = D$ nếu đó là một trong $n$ phép tuyến tính hóa cuối cùng, và $d_j = 2$ với các phép tuyến tính hóa khác. Khi đó đa thức ở bên phải toán tử thứ $j$ có bậc nhiều nhất là $d_j$ theo biến của toán tử thứ $j$, và $d_1 + \dots + d_J = n(n + D)$.
:::

::: proof
*Phần 1.* Đi qua dãy từ bên phải. Giả sử một đa thức có các giá trị của một công thức $\psi$ tại mọi điểm có tọa độ là $0$ và $1$. Sau $\Lambda_i$, điều này vẫn đúng. Sau $\forall_i$ hoặc $\exists_i$, đa thức mới có các giá trị của $\forall x_i \psi$ hoặc $\exists x_i \psi$ tại các điểm này, theo @eq:ipsp-quantifiers. Mọi giá trị đều là $0$ hoặc $1$, nên không có gì có thể triệt tiêu theo môđun $p$, với bất kỳ số nguyên tố $p$ nào. Cuối cùng không còn biến nào.

*Phần 2.* Mỗi $\Lambda_i$ làm cho bậc theo $x_i$ nhiều nhất là $1$, và không làm tăng bậc theo một biến khác. Vậy đa thức ở bên phải $Q_k$ có bậc nhiều nhất là $1$ theo mỗi biến của đa thức này, vì $\Lambda_1, \dots, \Lambda_k$ đã được áp dụng. Đây là $n$ toán tử có $d_j = 1$. Sau đó toán tử $Q_k$ cho một đa thức có bậc nhiều nhất là $2$ theo mỗi biến. Với $k \geq 2$, đa thức này gặp $k - 1$ toán tử $\Lambda_{1}, \dots, \Lambda_{k-1}$ ở bên trái $Q_k$, nên $d_j = 2$ là đủ cho các toán tử đó. Tổng cộng đây là $\frac{n(n-1)}{2}$ toán tử. Các phép tuyến tính hóa cuối cùng, gồm $n$ phép, gặp bậc $D$ của $\hat\varphi$. Tổng là $n + n(n-1) + nD = n^2 + nD$.
:::

::: example ex:ipsp-row (Mỗi x có một y riêng)
Cho công thức $\forall x \exists y \; (x \lor y) \land (\lnot x \lor \lnot y)$. Công thức này đúng: lấy $y = 1 - x$. Đa thức của công thức là $\hat\varphi = (x + y - xy)(1 - xy)$, có bậc $2$ theo mỗi biến. Từ bên phải, dãy diễn ra như sau:

| Toán tử | Kết quả |
| --- | --- |
| | $(x + y - xy)(1 - xy)$ |
| $\Lambda_x \Lambda_y$ | $x + y - 2xy$ |
| $\exists_y$ | $x + (1 - x) - x(1 - x) = 1 - x + x^2$ |
| $\Lambda_x$ | $1$ |
| $\forall_x$ | $1$ |
:::

## Giao thức của Shen

Các toán tử được bỏ đi từ bên trái. Ở mỗi thời điểm, có một khẳng định về giá trị, tại một điểm $r = (r_1, \dots, r_n)$, của đa thức mà phần còn lại của dãy xác định.

::: lemma lem:ipsp-shen (Một dãy toán tử) {lean="none: một mệnh đề về các giao thức"}
Cho $\hat\varphi$, $n$, $D$, $p$ và dãy như trong @lem:ipsp-row. Có một giao thức với $J$ vòng và đồng xu công khai cho khẳng định rằng dãy có giá trị $1$. Bộ kiểm chứng tính $\hat\varphi$ tại một điểm, và phần việc còn lại của bộ kiểm chứng là đa thức theo $n$, $D$ và $\log p$. Nếu khẳng định đúng, bên chứng minh trung thực làm cho bộ kiểm chứng chấp nhận với xác suất $1$. Nếu khẳng định sai, bộ kiểm chứng chấp nhận với xác suất nhiều nhất là $\frac{n(n + D)}{p}$ với mỗi bên chứng minh.
:::

::: proof
Đặt $g_J = \hat\varphi$, và gọi $g_{j-1}$ là kết quả của toán tử thứ $j$ trên $g_j$. Vậy $g_0$ là giá trị của dãy. Bắt đầu với $r = (0, \dots, 0)$ và khẳng định $c_0 = 1$ cho $g_0$.

*Vòng $j$.* Khẳng định là $g_{j-1}(r) = c_{j-1}$. (Chỉ các biến xuất hiện trong $g_{j-1}$ là quan trọng.) Gọi $x_i$ là biến của toán tử thứ $j$, và gọi $s_j(X)$ là đa thức $g_j$ tại điểm $r$ với $X$ thay cho $r_i$. Bên chứng minh gửi $d_j + 1$ hệ số của một đa thức $\tilde{s}$. Bộ kiểm chứng bác bỏ nếu đó không phải là $d_j + 1$ phần tử của $\mathbb{F}_p$. Với $a = \tilde{s}(0)$ và $b = \tilde{s}(1)$, bộ kiểm chứng kiểm tra
$$ c_{j-1} = \begin{cases} ab & \text{với } \forall_i , \\ a + b - ab & \text{với } \exists_i , \\ (1 - r_i) a + r_i b & \text{với } \Lambda_i . \end{cases} $$ {#eq:ipsp-checks}
Sau đó bộ kiểm chứng chọn một giá trị ngẫu nhiên mới cho $r_i$, gửi đi, và đặt $c_j = \tilde{s}(r_i)$. Sau vòng $J$, bộ kiểm chứng chấp nhận nếu $\hat\varphi(r) = c_J$.

*Tính đầy đủ.* Bên chứng minh trung thực gửi $\tilde{s} = s_j$. Khi đó @eq:ipsp-checks đúng theo định nghĩa của các toán tử, và khẳng định tiếp theo là đúng.

*Tính đúng đắn.* Nếu $c_{j-1}$ sai và phép kiểm tra đạt, thì $\tilde{s} \neq s_j$, vì các giá trị của $s_j$ tại $0$ và $1$ cho $g_{j-1}(r)$ đúng. Cả hai đa thức có bậc nhiều nhất là $d_j$. Vậy chúng trùng nhau tại $r_i$ mới với xác suất nhiều nhất là $\frac{d_j}{p}$. Như trong @thm:ipsp-sum-check, cận hợp theo các vòng và @lem:ipsp-row cho kết quả.
:::

Trong Go, một toán tử là một `Step` với loại của toán tử, biến của toán tử, và cận `Deg` cho $d_j$. Các loại `ForAll`, `Exists` và `Linear` là các hằng. Phương thức `join` có ba trường hợp của @eq:ipsp-checks.

```go file=examples/D14/interactive/shen.go region=shen
// Step is one operator: Op is ForAll, Exists or Linear, and Var is its variable. Deg bounds the degree
// in Var of the polynomial to which the operator is applied.
type Step struct {
    Op       rune
    Var, Deg int
}

// join gives the value of the operator from the values a and b at 0 and 1. The point x of the variable
// matters only for Linear.
func (s Step) join(p Field, a, b, x int64) int64 {
    switch s.Op {
    case ForAll:
        return p.Norm(a * b)
    case Exists:
        return p.Norm(a + b - p.Norm(a*b))
    }
    return p.Norm(p.Norm((1-x)*a) + p.Norm(x*b))
}

// Shen checks the claim that all steps applied to g give the value 1. The prover gets the number of the
// step, the point and the claim, and returns values at 0, 1, ..., Deg.
func Shen(p Field, steps []Step, g Poly, prove func(j int, r []int64, c int64) []int64, rng *rand.Rand) bool {
    r, c := make([]int64, len(g.Deg)), int64(1)
    for j, step := range steps {
        s := prove(j, r, c)
        if len(s) != step.Deg+1 || step.join(p, s[0], s[1], r[step.Var]) != c {
            return false
        }
        r[step.Var] = rng.Int64N(int64(p))
        c = p.At(s, r[step.Var])
    }
    return g.At(r) == c
}
```

Đối số `prove` là bên chứng minh. Bên này nhận số thứ tự `j` của toán tử, điểm và khẳng định, và trả về các giá trị của đa thức của mình tại $0, \dots, d_j$. Hàm `Steps` trong cùng tệp viết ra dãy @eq:ipsp-row cho một từ như `"AE"`, ứng với $\forall \exists$.

## Định lý

::: theorem thm:ipsp-shamir (Shamir) {lean="none: Mathlib chưa có chứng minh tương tác và chưa có các lớp không gian"}
Ta có $\mathrm{IP} = \mathrm{PSPACE}$. Mỗi tập trong $\mathrm{PSPACE}$ có một giao thức với đồng xu công khai và tính đầy đủ với xác suất $1$.
:::

Đây là [[shamir-theorem|**định lý Shamir**]] [@shamir1992]. Kế hoạch như sau. Trước hết ta biến đầu vào $x$ thành một công thức có lượng từ. Tiếp theo ta biến phần lõi của công thức này thành một đa thức trên $\mathbb{F}_p$. Giao thức bỏ đi lần lượt từng toán tử, và mỗi bước tốn một điểm ngẫu nhiên. Cuối cùng ta chặn sai số bằng tổng các bậc chia cho $p$.

::: proof
Bao hàm $\mathrm{IP} \subseteq \mathrm{PSPACE}$ là @prop:ipsp-in-pspace. Cho $A \in \mathrm{PSPACE}$. Theo @cor:spcx-tqbf-cnf, một hàm tính được trong thời gian đa thức đưa $x$ tới một công thức $\Phi = Q_1 x_1 \cdots Q_n x_n \, \varphi$ sao cho $x \in A$ khi và chỉ khi $\Phi$ đúng. Ở đây $\varphi$ là hội của $m$ mệnh đề tuyển có nhiều nhất ba literal. Gọi $N$ là độ dài của $\Phi$. Như trong @thm:ipsp-sharp-sat, ta bỏ các literal lặp lại và các mệnh đề tuyển luôn đúng. Khi đó $n, m \leq N$, và $\hat\varphi$ có bậc nhiều nhất là $D = N$ theo mỗi biến.

Bộ kiểm chứng tính $\Phi$ và tìm bằng phép chia thử số nguyên tố nhỏ nhất $p > 12 N^2$. Đặt $K = 12 N^2$. Theo @lem:spcx-primes, có ít nhất $K^2 / (1 + 2 \log K)$ số nguyên tố không vượt quá $2K^2$, và số này lớn hơn $K$ với $K \geq 12$. Vậy $p \leq 2K^2 = 288 N^4$, và việc tìm kiếm mất thời gian đa thức. Sau đó hai bên chạy giao thức của @lem:ipsp-shen.

Nếu $x \in A$, thì dãy có giá trị $1$, và bên chứng minh trung thực thuyết phục được bộ kiểm chứng với xác suất $1$. Nếu $x \notin A$, thì dãy có giá trị $0$ và khẳng định là sai. Với thừa số $2$ dành cho các điểm ngẫu nhiên lấy từ đồng xu, mỗi bên chứng minh thành công với xác suất nhiều nhất là
$$ 2 \cdot \frac{n (n + D)}{p} \leq \frac{4 N^2}{12 N^2} = \frac13 . $$
Mọi thông điệp có độ dài đa thức. Vậy $A \in \mathrm{IP}$.
:::

Vậy lớp $\mathrm{IP}$ đóng với phép lấy phần bù, điều mà định nghĩa của lớp không cho thấy.

## Với một lời sấm

Chứng minh thay các số khác $0$ và $1$ vào $\hat\varphi$. Chứng minh này không tương đối hóa được, như mục tiếp theo chỉ ra. Nhưng chứng minh vẫn đứng vững nếu bộ kiểm chứng cũng được phép xem lời sấm như một đa thức. Khi đó ta nói rằng kết quả *đại số hóa được*. Chương 9 nghiên cứu khái niệm này.

Một *mở rộng* $\tilde{A}$ của một tập $A$ cho, với mỗi độ dài $\ell$ và mỗi trường hữu hạn $\mathbb{F}$, một đa thức trên $\mathbb{F}$ có $\ell$ biến, với bậc nhiều nhất là $2$ theo mỗi biến. Đa thức này có giá trị $1$ tại mỗi từ $w \in \{0, 1\}^\ell$ với $w \in A$, và có giá trị $0$ tại các từ khác có độ dài này. Một máy có lời sấm $\tilde{A}$ hỏi về một trường, một độ dài và một điểm, và nhận được giá trị trong một bước. Với $\mathrm{PSPACE}^A$, ta tính các ô của băng câu hỏi vào không gian. Vậy một máy dùng không gian $p(n)$ hỏi các từ có độ dài nhiều nhất là $p(n)$.

::: proposition prop:ipsp-algebrizes (Định lý Shamir đại số hóa được) {lean="none: Mathlib chưa có các máy có lời sấm với các cận"}
Với mỗi tập $A$ và mỗi mở rộng $\tilde{A}$ của $A$, ta có $\mathrm{PSPACE}^A \subseteq \mathrm{IP}^{\tilde{A}}$.
:::

::: proof
*Một công thức với $A$.* Cho $M$ quyết định $B$ trong không gian $p(n)$ với lời sấm $A$, và cho $x$ có độ dài $n$. Ta dùng lại chứng minh của @thm:spcx-tqbf. Bây giờ các bit của một cấu hình cũng mô tả băng câu hỏi: với mỗi ô có các bit “ô này trống”, “ô này có chữ cái $1$” và “đầu đọc ở đây”. Vẫn chỉ có $O(p(n))$ bit. Chỉ công thức $\operatorname{step}(C, D)$ thay đổi. Nếu $C$ ở trạng thái đặt câu hỏi, thì trạng thái tiếp theo phụ thuộc vào từ $w$ trên băng câu hỏi. Với $\ell = 0, \dots, p(n)$, gọi $A_\ell(w_1, \dots, w_\ell)$ là một loại công thức nguyên tử mới, đúng khi và chỉ khi $w_1 \dots w_\ell \in A$. Với mỗi $\ell$, ta thêm vào $\operatorname{step}(C, D)$ một điều kiện cho trường hợp trong $C$ các ô $0, \dots, \ell - 1$ của băng câu hỏi không trống và ô $\ell$, nếu có, là trống. Điều kiện này nói rằng trạng thái của $D$ là “có” khi và chỉ khi $A_\ell(w_1, \dots, w_\ell)$. Ở đây $w_i$ là bit “ô $i - 1$ có chữ cái $1$” của $C$. Trong cả hai trường hợp, băng câu hỏi của $D$ rỗng và đầu đọc của băng này ở ô $0$. Việc này thêm $O(p(n)^2)$ ký hiệu.

Như trước, từ đây ta được trong thời gian đa thức một công thức $Q_1 z_1 \cdots Q_k z_k \, \theta$ đúng khi và chỉ khi $x \in B$. Ở đây $\theta$ được tạo thành từ các biến và các công thức nguyên tử bằng $\lnot$, $\land$ và $\lor$.

*Một đa thức với $\tilde{A}$.* Cố định một số nguyên tố $p$. Thay các phép nối logic theo @eq:ipsp-arithmetic, và thay mỗi công thức nguyên tử $A_\ell(z_{i_1}, \dots, z_{i_\ell})$ bằng đa thức của $\tilde{A}$ cho $\mathbb{F}_p$ và $\ell$ tại $(z_{i_1}, \dots, z_{i_\ell})$. Kết quả $\hat\theta$ có giá trị của $\theta$ tại mỗi điểm của $\{0, 1\}^k$, vì $\tilde{A}$ có các giá trị đúng ở đó. Bậc của một tích nhiều nhất là tổng của các bậc. Vậy mỗi chỗ có một biến trong $\theta$ thêm nhiều nhất $2$ vào bậc theo biến đó. Nếu $\theta$ có $N$ ký hiệu, thì $\hat\theta$ có bậc nhiều nhất là $D = 2N$ theo mỗi biến, và $k \leq N$ nếu ta bỏ các biến không xuất hiện.

*Giao thức.* Cả @lem:ipsp-row và @lem:ipsp-shen chỉ dùng các giá trị tại $\{0, 1\}^k$ và bậc, nên hai bổ đề này đúng với $\hat\theta$, trong đó $k$ thay cho $n$. Bộ kiểm chứng lấy số nguyên tố nhỏ nhất $p > 18 N^2$ và tìm số này như trước. Sai số nhiều nhất là $2 \cdot \frac{k(k + 2N)}{p} \leq \frac{6 N^2}{18 N^2} = \frac13$. Bộ kiểm chứng chỉ cần $\hat\theta$ tại một điểm, ở cuối cùng. Bộ kiểm chứng tính giá trị này từ trong ra ngoài, và với mỗi công thức nguyên tử thì hỏi $\tilde{A}$ về trường $\mathbb{F}_p$, độ dài $\ell$ và một điểm.
:::

::: check chk:ipsp-shamir
1. Vì sao ở đây một số nguyên tố là đủ, dù @thm:ipsp-sharp-sat cần nhiều số nguyên tố?
2. Tính $\Lambda_x$ của $1 - x + x^2$, và so sánh các giá trị tại $x = 2$ trước và sau đó.
3. Trong dãy cho $\forall x \exists y$ có năm vòng. Trong những vòng nào điểm cho $x$ thay đổi?
:::
