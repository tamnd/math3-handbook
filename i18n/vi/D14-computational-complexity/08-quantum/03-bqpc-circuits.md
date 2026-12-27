---
title: "Mạch gồm các cổng"
source: content/D14-computational-complexity/08-quantum/03-bqpc-circuits.md
source_hash: "ea3295de"
translator: agent
reviewed_by: ""
---

## Cổng

Một [[quantum-gate|**cổng lượng tử**]] trên $k$ qubit là một ma trận trực giao có $2^k$ hàng. Ta áp dụng được nó cho $k$ qubit được chọn của một trạng thái của $m$ qubit. Mỗi giá trị của $m - k$ chữ cái còn lại có một vectơ gồm $2^k$ biên độ, và ta nhân mỗi vectơ này với ma trận. Việc này giữ nguyên tổng các bình phương. Vậy trạng thái được đưa tới trạng thái.

Ta dùng các cổng sau, trong đó $a, b, c \in \{0, 1\}$ và $\oplus$ là phép cộng môđun $2$.

1. *Cổng Hadamard* $H$ là đồng xu lượng tử của @sec:bqpc-opening:
$$ H \lvert a \rangle = \tfrac{1}{\sqrt2} \bigl( \lvert 0 \rangle + (-1)^a \lvert 1 \rangle \bigr) , \qquad H = \tfrac{1}{\sqrt2} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} . $$
2. *Cổng Toffoli* $T$ lật qubit thứ ba nếu hai qubit đầu là $1$: $T \lvert abc \rangle = \lvert a \, b \, (c \oplus ab) \rangle$.
3. *Cổng NOT có điều khiển* lật qubit thứ hai nếu qubit thứ nhất là $1$: $\lvert ab \rangle \mapsto \lvert a \, (b \oplus a) \rangle$.
4. *Các cổng Pauli* $X \lvert a \rangle = \lvert 1 \oplus a \rangle$ và $Z \lvert a \rangle = (-1)^a \lvert a \rangle$.

Các cổng 2 và 3 và cổng $X$ hoán vị các từ. Mỗi cổng trong danh sách là nghịch đảo của chính nó. Trên đường tròn các trạng thái của một qubit, $H$ là một phép phản xạ (@fig:bqpc-circle).

::: figure fig:bqpc-circle {fig=d14-bqpc-circle width=0.55}
Các trạng thái $\cos \alpha \lvert 0 \rangle + \sin \alpha \lvert 1 \rangle$ của một qubit. Cổng $H$ là phép phản xạ qua đường nét đứt có góc $\frac{\pi}{8}$. Nó đổi chỗ $\lvert 0 \rangle$ với $\frac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle)$, và $\lvert 1 \rangle$ với $\frac{1}{\sqrt2} (\lvert 0 \rangle - \lvert 1 \rangle)$.
:::

::: example ex:bqpc-toffoli (Cổng Toffoli dưới dạng ma trận)
Theo thứ tự $000, 001, \dots, 111$ của các từ, ma trận của $T$ là ma trận đơn vị với hai hàng cuối đổi chỗ cho nhau:
$$ T = \begin{pmatrix} I_6 & 0 \\ 0 & X \end{pmatrix} , \qquad X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
Ở đây $I_6$ có sáu hàng, cho các từ có $ab = 0$.
:::

Một cổng Toffoli có qubit thứ nhất bằng $1$ là một cổng NOT có điều khiển, và có hai qubit đầu bằng $1$ thì là $X$. Nhưng $T \lvert 000 \rangle = \lvert 000 \rangle$: các cổng Toffoli không bao giờ tạo ra số $1$ từ các số không. Vậy các mạch của ta có thêm hai qubit bắt đầu bằng $1$. Từ hai qubit này, một cổng Toffoli tạo ra thêm các số một trên các qubit bắt đầu bằng $0$.

::: definition def:bqpc-circuit (Mạch lượng tử) {lean="none: Mathlib chưa có mạch lượng tử"}
Một [[quantum-circuit|**mạch lượng tử**]] trên $m$ qubit là một dãy hữu hạn các cổng, mỗi cổng đi kèm một danh sách các qubit khác nhau mà ta áp dụng cổng đó lên. Nếu không nói gì khác, mỗi cổng là một cổng Hadamard hoặc một cổng Toffoli. *Cỡ* của mạch là số cổng.
:::

Ánh xạ tuyến tính của một mạch $Q$ cũng được viết là $Q$. Nếu ta áp dụng các cổng nghịch đảo theo thứ tự ngược lại, ta được ánh xạ nghịch đảo $Q^{-1}$. Với các cổng Hadamard và Toffoli, đó là cùng danh sách các cổng, đọc từ cuối lên.

Trong chương trình, qubit $q$ là bit thứ $q$ của chỉ số `x`, và `x | 1<<q` là từ có chữ cái $1$ ở vị trí này.

```go file=examples/D14/quantum/quantum.go region=gates
// State has the amplitudes of the basis states of some qubits. Qubit q is bit q of the index.
type State []float64

// Basis returns the basis state x of m qubits.
func Basis(m int, x uint64) State {
    s := make(State, 1<<m)
    s[x] = 1
    return s
}

// Hadamard applies a Hadamard gate to the qubit q.
func (s State) Hadamard(q int) {
    for x := range s {
        if y := x | 1<<q; y != x { // x has the letter 0 at the place q, and y has the letter 1
            s[x], s[y] = (s[x]+s[y])/math.Sqrt2, (s[x]-s[y])/math.Sqrt2
        }
    }
}

// Toffoli flips the qubit c in the basis states in which the qubits a and b are 1.
func (s State) Toffoli(a, b, c int) {
    for x := range s {
        if y := x | 1<<c; y != x && x>>a&1 == 1 && x>>b&1 == 1 {
            s[x], s[y] = s[y], s[x]
        }
    }
}
```

Vectơ có $2^m$ phần tử, nên phép mô phỏng này tốn không gian hàm mũ. Nó dùng được cho khoảng $25$ qubit.

## Mạch cổ điển không có rác

Một mạch Boole làm mất thông tin: từ $a \wedge b = 0$ ta không tìm lại được $a$ và $b$. Các cổng Toffoli không thể làm mất thông tin. Chúng giữ các đầu vào, và cộng kết quả vào một bit khác. Các kết quả trung gian là *rác*. Rác có hại, vì các đường đi chỉ triệt tiêu nhau nếu chúng kết thúc ở cùng một từ, và rác làm cho các từ khác nhau. Cách giải quyết là tính, sao chép kết quả, rồi tính ngược lại (@fig:bqpc-uncompute).

::: figure fig:bqpc-uncompute {fig=d14-bqpc-uncompute width=1}
Mạch của @lem:bqpc-reversible. Mỗi đường thẳng biểu diễn một số qubit, và thời gian chạy từ trái sang phải. Hộp thứ nhất điền các qubit làm việc, các cổng ở giữa cộng kết quả vào $y$, và hộp cuối xóa các qubit làm việc.
:::

Nhắc lại rằng một mạch Boole có $n$ đầu vào là một danh sách các cổng. Mỗi cổng áp dụng một trong $16$ hàm $\{0, 1\}^2 \to \{0, 1\}$ cho hai nút, trong đó một nút là một hằng số, một đầu vào hoặc một cổng đứng trước. Một số nút là các đầu ra. Với hai từ $y$ và $z$ có cùng độ dài, gọi $y \oplus z$ là từ gồm các tổng môđun $2$.

::: lemma lem:bqpc-reversible (Tính toán khả nghịch) {lean="none: Mathlib chưa có mạch Boole và chưa có mạch lượng tử"}
Cho $C$ là một mạch Boole có $n$ đầu vào, $s$ cổng và $l$ đầu ra, và cho $C(x) \in \{0, 1\}^l$ là từ gồm các đầu ra. Có một mạch $Q$ gồm không quá $8s + l$ cổng Toffoli trên $n + l + s + 2$ qubit sao cho
$$ Q \, \lvert x \rangle \lvert y \rangle \lvert 0^s \rangle \lvert 11 \rangle = \lvert x \rangle \lvert y \oplus C(x) \rangle \lvert 0^s \rangle \lvert 11 \rangle $$ {#eq:bqpc-reversible}
với mọi $x \in \{0, 1\}^n$ và $y \in \{0, 1\}^l$.
:::

::: proof
*Một cổng.* Mỗi hàm của hai bit có dạng $o(a, b) = c_0 \oplus c_1 a \oplus c_2 b \oplus c_3 ab$ với các hằng số $c_i \in \{0, 1\}$. Thật vậy, lấy $c_0 = o(0, 0)$, $c_1 = o(1, 0) \oplus c_0$, $c_2 = o(0, 1) \oplus c_0$ và $c_3 = o(1,1) \oplus c_0 \oplus c_1 \oplus c_2$. Cho $a$ và $b$ là giá trị của hai qubit khác nhau, và cho $e, e'$ là hai qubit cuối, có giá trị $1$. Bốn cổng Toffoli cộng bốn số hạng vào một qubit làm việc: với hai qubit đầu là $(e, e')$ cho số hạng $1$, $(a, e)$ cho $a$, $(b, e)$ cho $b$ và $(a, b)$ cho $ab$. Ta bỏ các số hạng có $c_i = 0$. Nếu hai nút bằng nhau, thì $ab = a$, và nếu một nút là hằng số, thì dạng trên ngắn hơn. Trong các trường hợp này hai cổng là đủ.

*Phần thứ nhất.* Cho $Q_1$ làm việc này cho các cổng của $C$ theo thứ tự của chúng, với qubit làm việc thứ $i$ cho cổng thứ $i$. Mạch này có không quá $4s$ cổng. Nó đổi $\lvert 0^s \rangle$ thành $\lvert w \rangle$, trong đó $w$ là từ gồm giá trị của mọi cổng, và nó không đổi qubit nào khác.

*Bản sao.* Với mỗi đầu ra, một cổng Toffoli với hai qubit đầu $(g, e)$ cộng giá trị của đầu ra đó vào qubit của $y$, trong đó $g$ là qubit của nút đầu ra. Với hằng số $1$ lấy $(e, e')$, và với hằng số $0$ thì không cần cổng nào.

*Phần cuối.* Bây giờ áp dụng $Q_1^{-1}$. Các qubit mà $Q_1$ đọc hoặc thay đổi có cùng giá trị như sau $Q_1$, vì bước sao chép chỉ thay đổi các qubit của $y$. Vậy $\lvert w \rangle$ trở về $\lvert 0^s \rangle$.
:::

Theo tính tuyến tính, @eq:bqpc-reversible cũng đúng cho các tổng: $Q$ đưa $\sum_x a_x \lvert x \rangle \lvert 0^l \rangle$ tới $\sum_x a_x \lvert x \rangle \lvert C(x) \rangle$, cùng với các qubit làm việc không thay đổi. Nhưng một phép đo chỉ cho thấy một trong các từ $x$ cùng với giá trị của nó.

## Mạch từ máy

Một máy phải viết ra các mạch như vậy cho mọi độ dài đầu vào. Ta dùng một khẳng định của Chương 6. Với $D \in \mathrm{P}$, có một máy viết ra, từ $1^m$ và trong thời gian đa thức, một mạch Boole $C_m$ có $m$ đầu vào với $C_m(u) = 1$ khi và chỉ khi $u \in D$, với mọi $u \in \{0, 1\}^m$. Điều này suy ra từ @lem:ckts-table, vì có một máy một băng quyết định $D$ trong thời gian đa thức.

::: theorem thm:bqpc-classical (Tính toán cổ điển trong mạch lượng tử) {lean="none: Mathlib chưa có các lớp định nghĩa bằng thời gian và chưa có mạch lượng tử"}
Cho $D \in \mathrm{P}$, và cho $p$ là một đa thức có giá trị trong $\{0, 1, 2, \dots\}$. Có một máy viết ra từ $1^n$, trong thời gian đa thức, một số $w$ và một mạch $Q$ gồm các cổng Toffoli sao cho với mọi $x \in \{0, 1\}^n$, $r \in \{0, 1\}^{p(n)}$ và $b \in \{0, 1\}$
$$ Q \, \lvert x \rangle \lvert r \rangle \lvert b \rangle \lvert 0^w \rangle \lvert 11 \rangle = \lvert x \rangle \lvert r \rangle \lvert b \oplus d \rangle \lvert 0^w \rangle \lvert 11 \rangle , $$
trong đó $d = 1$ nếu $\langle x, r \rangle \in D$ và $d = 0$ trong trường hợp còn lại.
:::

::: proof
Từ $\langle x, r \rangle$ có độ dài $m = 2n + 2 + p(n)$, và mỗi chữ cái của nó là $0$, $1$, một chữ cái của $x$ hoặc một chữ cái của $r$. Máy viết ra $C_m$ và thay các đầu vào của $C_m$ bằng các nút này. Ta được một mạch có $n + p(n)$ đầu vào và cùng các cổng. Sau đó máy áp dụng cách dựng của @lem:bqpc-reversible với $l = 1$. Ở đây $w$ là số cổng của $C_m$.
:::

::: check chk:bqpc-circuits
1. Áp dụng $H$ cho cả hai qubit của $\lvert 00 \rangle$, rồi áp dụng một cổng NOT có điều khiển. Trạng thái nhận được là gì? Nó có vướng víu không?
2. Chứng minh của @lem:bqpc-reversible dùng những cổng Toffoli nào cho một cổng $a \vee b$?
3. Bỏ phần cuối trong chứng minh của @lem:bqpc-reversible. Ta được trạng thái nào từ đầu vào $x$ là $\frac{1}{\sqrt2} (\lvert 00 \rangle + \lvert 11 \rangle)$, nếu $C$ có một cổng duy nhất $x_1 \wedge x_2$, cũng là đầu ra?
:::
