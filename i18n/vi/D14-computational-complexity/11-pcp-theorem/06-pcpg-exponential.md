---
title: "Một chứng minh dài"
source: content/D14-computational-complexity/11-pcp-theorem/06-pcpg-exponential.md
source_hash: "07ad95a6"
translator: agent
reviewed_by: ""
---

Bây giờ ta dựng một chứng minh có độ dài hàm mũ mà ta kiểm tra được bằng cách chỉ đọc một số bit, với số bit là một hằng số. Độ dài hàm mũ sẽ không gây hại về sau, vì ta chỉ dùng chứng minh này cho các đối tượng có kích thước hằng số.

## Phương trình bậc hai

Một *phương trình bậc hai* trên $\mathbb{F}_2$ với các biến $z_1, \dots, z_s$ là một phương trình
$$ \sum_{i, j = 1}^{s} a_{ij} z_i z_j = b $$ {#eq:pcpg-quadratic}
với $a_{ij}, b \in \mathbb{F}_2$. Vì $z_i^2 = z_i$, các hệ số $a_{ii}$ cho các số hạng tuyến tính. Một hệ là một danh sách gồm $m \geq 1$ phương trình như vậy.

::: proposition prop:pcpg-quadratic (Viết mạch thành phương trình) {lean="none: một cách mã hóa các mạch, theo lối quen thuộc và dài"}
Từ một mạch $C$ có $k$ đầu vào và $s_0 \geq 1$ cổng, ta có thể tính trong thời gian đa thức một hệ gồm $s_0 + 1$ phương trình bậc hai với $s = k + s_0$ biến sao cho với mỗi đầu vào $x$:

1. nếu $C(x) = 1$, thì hệ có đúng một nghiệm $z$ với $z_i = x_i$ khi $i \leq k$;
2. nếu $C(x) = 0$, thì hệ không có nghiệm nào như vậy.

Bài toán quyết định xem một hệ phương trình bậc hai có nghiệm hay không là $\mathrm{NP}$-đầy đủ.
:::

::: proof
Lấy một biến cho mỗi đầu vào và cho mỗi cổng. Một cổng nhận hai giá trị $a, b$ và tính một hàm $h(a, b)$. Mỗi hàm của hai bit là một đa thức trên $\mathbb{F}_2$,
$$ h(a, b) = h(0,0) + \bigl( h(0,0) + h(1,0) \bigr) a + \bigl( h(0,0) + h(0,1) \bigr) b + \bigl( h(0,0) + h(0,1) + h(1,0) + h(1,1) \bigr) a b , $$
như bốn cặp $(a, b)$ cho thấy. Nếu $a$ hoặc $b$ là một hằng số, hãy thay hằng số đó vào. Vậy mệnh đề “biến của cổng bằng $h(a, b)$” là một phương trình bậc hai. Thêm một phương trình nói rằng đầu ra là $1$. Tất cả $s_0$ phương trình đầu tiên lần lượt xác định giá trị của các cổng, và đó là các giá trị trong phép tính $C(x)$. Từ đó suy ra Phần 1 và Phần 2.

Bài toán về các hệ có nghiệm thuộc $\mathrm{NP}$, vì nghiệm là một chứng chỉ. Theo @thm:ckl-three-sat, chỉ cần quy dẫn từ $3$-SAT. Một công thức $3$-CNF là một mạch có kích thước đa thức. Mạch này chấp nhận một đầu vào nào đó khi và chỉ khi hệ của mạch có nghiệm.
:::

::: example ex:pcpg-and-gate (Một cổng AND và một cổng OR)
Mạch $(x_1 \wedge x_2) \vee x_3$ có $k = 3$ đầu vào và hai cổng. Nếu $z_4$ là biến của cổng thứ nhất và $z_5$ là biến của cổng thứ hai, thì hệ là $z_4 = z_1 z_2$, $z_5 = z_4 + z_3 + z_4 z_3$ và $z_5 = 1$. Với $x = (0, 0, 1)$, nghiệm duy nhất là $z = (0, 0, 1, 0, 1)$.
:::

## Hai bảng

Cố định một hệ có $s$ biến và $m$ phương trình. Phương trình thứ $i$ có ma trận $A_i \in \mathbb{F}_2^{s \times s}$ và vế phải $b_i$. Với hai ma trận, viết $A \cdot B = \sum_{i,j} a_{ij} b_{ij}$ trong $\mathbb{F}_2$. Với hai từ $u, v$, gọi $u v^T$ là ma trận có các phần tử $u_i v_j$. Khi đó phương trình thứ $i$ nói rằng $A_i \cdot z z^T = b_i$, và
$$ (u u^T) \cdot (y {y'}^T) = (u \cdot y) (u \cdot y') . $$ {#eq:pcpg-tensor}

Một người biết một nghiệm $z$ viết ra hai bảng:

- bảng $f(y) = z \cdot y$ với mọi $y \in \mathbb{F}_2^s$, gồm $2^s$ bit;
- bảng $g(B) = z z^T \cdot B$ với mọi $B \in \mathbb{F}_2^{s \times s}$, gồm $2^{s^2}$ bit.

Bộ kiểm chứng nhận hai bảng $f$ và $g$ nào đó và không tin vào chúng. Trong một lần chạy, bộ kiểm chứng chọn $y, y' \in \mathbb{F}_2^s$, $B, B' \in \mathbb{F}_2^{s \times s}$ và $c \in \mathbb{F}_2^m$ độc lập theo phân phối đều. Bộ kiểm chứng đặt $A_c = \sum_i c_i A_i$ và $b_c = \sum_i c_i b_i$, rồi đọc tám bit
$$ f(y), \; f(y'), \; f(y + y'), \; g(B), \; g(B'), \; g(B + B'), \; g(B + y {y'}^T), \; g(B + A_c) . $$
Bộ kiểm chứng chấp nhận nếu tất cả các điều sau đều đúng.

1. *Tuyến tính:* $f(y) + f(y') = f(y + y')$ và $g(B) + g(B') = g(B + B')$.
2. *Tensor:* $g(B + y {y'}^T) + g(B) = f(y) f(y')$.
3. *Phương trình:* $g(B + A_c) + g(B) = b_c$.

Chương trình thực hiện một lần chạy. Chương trình viết phần tử $(i, j)$ của một ma trận, với $i$ và $j$ đếm từ $0$, thành bit $i s + j$ của một số. Các bảng có các điểm làm chỉ số, như trong mục trước. Giá trị `Outer(s, y, z)` là ma trận $y z^T$. Tập $c$ các phương trình cũng được cho bằng các bit của một số.

```go file=examples/D14/pcp/quadratic.go region=quadratic
// Equation is a quadratic equation over F_2: the sum of z_i z_j over the pairs (i, j) in A is B. The pair
// (i, j) is the bit i*s+j of A, for i and j from 0 to s-1. A pair (i, i) stands for z_i.
type Equation struct {
    A uint32
    B uint8
}

// System is a list of equations in s variables, with s at most 4.
type System struct {
    S  int
    Eq []Equation
}

// Proof has the two tables. F has 2^s bits, and G has 2^(s*s) bits.
type Proof struct{ F, G []uint8 }

// Coins are the random choices of one run: two points, two matrices and a set of equations.
type Coins struct{ Y, Z, B, D, C uint32 }

// Accept is one run of the verifier. It reads eight bits of the proof.
func (sys System) Accept(p Proof, c Coins) bool {
    y, z, b := p.F[c.Y], p.F[c.Z], p.G[c.B]
    if y^z != p.F[c.Y^c.Z] || b^p.G[c.D] != p.G[c.B^c.D] {
        return false // a table is not linear
    }
    if y&z != p.G[c.B^Outer(sys.S, c.Y, c.Z)]^b {
        return false // the tables do not belong together
    }
    var sum Equation // the sum of the equations in the set C
    for i, e := range sys.Eq {
        if c.C>>i&1 == 1 {
            sum.A ^= e.A
            sum.B ^= e.B
        }
    }
    return p.G[c.B^sum.A]^b == sum.B
}
```

::: lemma lem:pcpg-long-proof (Một lần chạy) {lean="none: dùng phép kiểm tra tính tuyến tính, chưa có trong Mathlib"}
Nếu hệ có nghiệm, thì có một cặp bảng được chấp nhận với mọi kết quả tung đồng xu. Nếu hệ không có nghiệm, thì mỗi cặp bảng bị bác bỏ với xác suất ít nhất là $\frac{1}{20}$.
:::

::: proof
Mệnh đề thứ nhất suy ra từ @eq:pcpg-tensor. Đối với mệnh đề thứ hai, đặt $\theta = \frac{1}{20}$. Nếu $\mathrm{dist}(f) \geq \theta$ hoặc $\mathrm{dist}(g) \geq \theta$, thì Phép kiểm tra 1 bác bỏ với xác suất ít nhất là $\theta$, theo @thm:pcpg-blr. Vậy giả sử $f$ có khoảng cách nhỏ hơn $\theta$ tới hàm $y \mapsto u \cdot y$, và $g$ có khoảng cách nhỏ hơn $\theta$ tới hàm $B \mapsto w \cdot B$, với $u \in \mathbb{F}_2^s$ và $w \in \mathbb{F}_2^{s \times s}$.

*Ma trận không ứng với $u$.* Giả sử $w \neq u u^T$. Khi đó ma trận $M = w - u u^T$ có một hàng khác không. Dạng song tuyến tính $w \cdot y {y'}^T - (u \cdot y)(u \cdot y') = \sum_{i, j} M_{ij} y_i y'_j$ là một tổng $\sum_j r_j y'_j$ với vectơ hàng $r = y^T M$. Gọi $i$ là chỉ số của một hàng khác không của $M$. Nếu bit $y_i$ thay đổi, thì $r$ thay đổi một lượng bằng hàng này. Vậy với mỗi cách chọn các bit còn lại, ít nhất một trong hai giá trị của $y_i$ cho $r \neq 0$. Do đó $r \neq 0$ với xác suất ít nhất là $\frac12$ theo $y$, và khi đó tổng là $1$ với một nửa số $y'$. Vậy
$$ w \cdot y {y'}^T \neq (u \cdot y)(u \cdot y') $$
với xác suất ít nhất là $\frac14$. Vế phải của Phép kiểm tra 2 là $(u \cdot y)(u \cdot y')$, trừ khi $f$ sai tại $y$ hoặc $y'$, và việc này có xác suất nhiều nhất là $2 \theta$. Với mỗi cặp $y, y'$ cố định, vế trái là $w \cdot y {y'}^T$ với xác suất ít nhất là $1 - 2\theta$ theo $B$, theo @lem:pcpg-correct. Vậy Phép kiểm tra 2 bác bỏ với xác suất ít nhất là $\frac14 - 4 \theta = \frac{1}{20}$.

*Ma trận ứng với $u$.* Giả sử $w = u u^T$. Vì $u$ không phải là nghiệm, ít nhất một trong các số $w \cdot A_i - b_i$ là $1$. Vậy $w \cdot A_c - b_c = \sum_i c_i (w \cdot A_i - b_i)$ là $1$ với một nửa số $c$. Với mỗi $c$ cố định, vế trái của Phép kiểm tra 3 là $w \cdot A_c$ với xác suất ít nhất là $1 - 2 \theta$. Vậy Phép kiểm tra 3 bác bỏ với xác suất ít nhất là $\frac12 - 2 \theta > \frac{1}{20}$.
:::

::: example ex:pcpg-two-equations (Hai phương trình)
Cho $s = 2$. Hệ $z_1 + z_2 = 1$, $z_1 z_2 = 0$ có nghiệm $z = (1, 0)$. Các bảng của nghiệm này có $4$ và $16$ bit, và cả $2^{14} = 16\,384$ từ gồm các kết quả tung của một lần chạy đều dẫn tới chấp nhận.

Hệ $z_1 + z_2 = 1$, $z_1 z_2 = 1$ không có nghiệm. Lấy các bảng trung thực của $z = (1, 1)$. Chúng vi phạm phương trình thứ nhất, và Phép kiểm tra 3 bác bỏ với đúng một nửa số từ gồm các kết quả tung. Một cách giả mạo tốt hơn là lấy $u = (1, 0)$ và một ma trận $w$ có các phần tử $w_{11} = w_{12} = 1$ và $w_{21} = w_{22} = 0$. Ma trận này thỏa mãn cả hai phương trình, nhưng không bằng $u u^T$. Bây giờ chỉ Phép kiểm tra 2 có thể bác bỏ, và phép kiểm tra này bác bỏ với $4096$ từ gồm các kết quả tung, tức là một phần tư. Trong tất cả $4 \cdot 16$ cặp bảng tuyến tính, không cặp nào đạt kết quả tốt hơn.
:::

::: theorem thm:pcpg-exponential (Chứng minh có độ dài hàm mũ với số câu hỏi là hằng số) {lean="none: Mathlib chưa có máy xác suất"}
Ta có $\mathrm{NP} \subseteq \mathrm{PCP}(\mathrm{poly}(n), O(1))$. Ở đây $112$ câu hỏi là đủ cho mỗi tập trong $\mathrm{NP}$.
:::

::: proof
Cho $A \in \mathrm{NP}$. Theo @prop:pcpg-quadratic, có một phép quy dẫn từ $A$ về các hệ phương trình bậc hai. Với một đầu vào có độ dài $n$, giả sử hệ có $s$ biến và $m$ phương trình. Chứng minh là một cặp bảng cho hệ này. Vị trí $(y, \text{bảng } f)$ hoặc $(B, \text{bảng } g)$ là một số có nhiều nhất $s^2 + 1$ chữ số nhị phân, nên bộ kiểm chứng viết được vị trí này trong thời gian đa thức.

Bộ kiểm chứng thực hiện $14$ lần chạy. Theo @lem:pcpg-long-proof, mỗi lần chạy bác bỏ một khẳng định sai với xác suất ít nhất là $\frac{1}{20}$, và $\bigl( \frac{19}{20} \bigr)^{14} < 0.49 < \frac12$. Bộ kiểm chứng đọc $14 \cdot 8 = 112$ bit. Một lần chạy cần $2s + 2s^2 + m$ đồng xu, và tất cả các lần chạy cần gấp $14$ lần số đó. Số này nhiều nhất là $n^c + c$ với một hằng số $c$ nào đó, và bộ kiểm chứng bỏ qua các đồng xu không cần đến.
:::

Định lý này nói ít hơn định lý PCP, vì $\mathrm{poly}(n)$ đồng xu cho phép một chứng minh có độ dài hàm mũ. Nhưng số câu hỏi không phụ thuộc vào hệ. Với một hệ có kích thước hằng số, độ dài cũng là một hằng số.

::: check chk:pcpg-exponential
1. Hai bảng có bao nhiêu bit khi $s = 5$?
2. Viết cổng $z_3 = \neg (z_1 \wedge z_2)$ thành một phương trình bậc hai.
3. Vì sao bộ kiểm chứng đọc $g(B + A_c) + g(B)$ chứ không đọc $g(A_c)$?
:::
