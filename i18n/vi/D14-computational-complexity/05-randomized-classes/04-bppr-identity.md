---
title: "Mạch này có bằng 0 không?"
source: content/D14-computational-complexity/05-randomized-classes/04-bppr-identity.md
source_hash: "1f1df57d"
translator: agent
reviewed_by: ""
---

Biểu thức $(x + y)(x - y) - (x^2 - y^2)$ có phải là đa thức $0$ không? Ta có thể khai triển biểu thức rồi xem kết quả. Bây giờ lấy một tích của $100$ tổng như $(x_1 + x_2)(x_3 + x_4) \cdots$. Khi khai triển, tích này có $2^{100}$ số hạng. Một quy tắc ngắn cho một đa thức có thể đại diện cho một tổng mà không ai viết ra được.

::: definition def:bppr-pit (Mạch số học và kiểm tra đồng nhất thức) {lean="none: Mathlib chưa có mạch số học"}
Một *mạch số học* có kích thước $s$ là một danh sách gồm $s$ cổng. Mỗi cổng là một biến $x_j$, hoặc là hằng số $1$, hoặc có dạng $g + h$, $g - h$ hoặc $g \times h$, trong đó $g$ và $h$ là các cổng đứng trước và có thể trùng nhau. Mỗi cổng tính một đa thức có hệ số nguyên, và đa thức của cổng cuối cùng là đa thức của mạch. Bài toán [[polynomial-identity-testing|**kiểm tra đồng nhất thức đa thức**]] hỏi đa thức của một mạch cho trước có bằng $0$ hay không. Tập $\mathrm{PIT}$ gồm các mạch mà câu trả lời là “có”.
:::

Để so sánh hai mạch, hãy kiểm tra hiệu của chúng. Từ mã hóa một mạch có kích thước $s$ có độ dài ít nhất là $s$.

Ở đây một đa thức bằng $0$ nghĩa là mọi hệ số đều là $0$. Trên các số nguyên, điều kiện này tương đương với việc đa thức có giá trị $0$ tại mọi điểm nguyên (@thm:gmx-schwartz-zippel với các tập lớn).

Phép kiểm tra tự nhiên là chọn một điểm bằng các đồng xu và tính giá trị tại điểm đó. Nếu đa thức khác $0$, thì theo @thm:gmx-schwartz-zippel giá trị chỉ bằng $0$ tại một ít điểm của một hộp lớn. Nhưng các số lớn đến mức nào?

::: example ex:bppr-tower (Một trăm phép bình phương)
Lấy các cổng $1$ và $1 + 1$, rồi $100$ cổng, mỗi cổng bình phương cổng đứng ngay trước. Mạch có $102$ cổng và không có biến nào. Từ cổng thứ hai, các giá trị là $2, 2^2, 2^4, 2^8, \dots$, và giá trị cuối cùng là $2^{2^{100}}$. Số này có khoảng $3.8 \cdot 10^{29}$ chữ số thập phân. Không máy tính nào viết ra được số này.

Để tính giá trị của mạch theo modulo $101$, chỉ cần $100$ phép bình phương các số nhỏ hơn $101$. Định lý nhỏ Fermat cho kết quả bằng cách tính tay: $2^{100} \equiv 1 \pmod{101}$. Số mũ $2^{100}$ đồng dư với $76$ theo modulo $100$. Vậy $2^{2^{100}} \equiv 2^{76} \equiv 81 \pmod{101}$.
:::

Vì vậy máy còn chọn một số nguyên $k$ bằng các đồng xu, và tính theo modulo $k$. Môđun không được là ước của giá trị. Một số có số chữ số cỡ hàm mũ có thể có nhiều ước, nhưng số ước nguyên tố của số đó là ít so với số tất cả các số nguyên tố có $O(s)$ chữ số.

::: lemma lem:bppr-circuit-size (Bậc và giá trị) {lean="none: Mathlib chưa có mạch số học"}
Cho $B \geq 2$, và gọi các cổng của một mạch là $g_1, \dots, g_s$. Đa thức của $g_i$ có bậc không vượt quá $2^{i - 1}$. Nếu mỗi biến có một giá trị nguyên với giá trị tuyệt đối không vượt quá $B$, thì giá trị của $g_i$ có giá trị tuyệt đối không vượt quá $B^{2^{i - 1}}$.
:::

::: proof
Ta quy nạp theo $i$. Cổng thứ nhất là một biến hoặc là $1$. Cho $i > 1$, và giả sử $g_i$ được tính từ hai cổng đứng trước. Bậc của hai cổng ấy không vượt quá $2^{i - 2}$, nên bậc của $g_i$ không vượt quá $2 \cdot 2^{i - 2} = 2^{i - 1}$. Giá trị tuyệt đối của hai cổng ấy không vượt quá $V = B^{2^{i - 2}}$. Vậy giá trị tuyệt đối của $g_i$ không vượt quá $\max(2V, V^2) = V^2 = B^{2^{i - 1}}$, vì $V \geq 2$.
:::

::: theorem thm:bppr-pit (Kiểm tra đồng nhất thức bằng đồng xu) {lean="none: Mathlib có bổ đề của Schwartz và Zippel, nhưng chưa có mạch và chưa có những lớp như vậy"}
Ta có $\mathrm{PIT} \in \mathrm{coRP}$.

Trên một mạch $C$ có kích thước $s$, một vòng của phép kiểm tra làm như sau. Chọn mỗi biến theo phân phối đều trong $\{ 0, \dots, 2^{s + 1} - 1 \}$ và một số nguyên $k$ theo phân phối đều trong $\{ 1, \dots, 2^{2s + 4} \}$. Tính giá trị của $C$ theo modulo $k$, và trả lời “khác không” nếu kết quả khác $0$. Nếu đa thức của $C$ khác $0$, thì một vòng phát hiện được điều đó với xác suất ít nhất là $\frac{3}{32 (s + 2)}$, và ít nhất một vòng trong $8(s + 2)$ vòng phát hiện được điều đó với xác suất lớn hơn $\frac12$.
:::

Ý tưởng: với một xác suất đủ lớn, giá trị tại điểm được chọn khác $0$. Khi đó giá trị này có không quá $s \, 2^s$ ước nguyên tố, và $k$ thường xuyên là một số nguyên tố không nằm trong các ước ấy.

::: proof
*Thời gian.* Một vòng có không quá $s$ biến, và mọi số có $O(s)$ chữ số, vì ta rút gọn theo modulo $k$ sau mỗi cổng. Vậy $8(s + 2)$ vòng mất thời gian đa thức. Kích thước của cả hai khoảng là lũy thừa của hai, nên các đồng xu cho đúng các phân phối này.

*Đa thức bằng $0$.* Khi đó giá trị là $0$ theo modulo mọi $k$, và phép kiểm tra không bao giờ trả lời “khác không”. Phép kiểm tra chỉ sai ở một phía.

*Điểm.* Giả sử đa thức $f$ của $C$ khác $0$. Theo bổ đề, bậc của $f$ không vượt quá $2^{s - 1}$. Theo @thm:gmx-schwartz-zippel, áp dụng cho trường $\mathbb{Q}$ và tập $\{ 0, \dots, 2^{s + 1} - 1 \}$, giá trị $v = f(a)$ tại điểm ngẫu nhiên $a$ thỏa mãn
$$ \Pr[v = 0] \leq \frac{2^{s - 1}}{2^{s + 1}} = \frac14 . $$

*Các ước.* Giả sử $v \neq 0$. Theo bổ đề với $B = 2^{s + 1}$, ta có $|v| \leq 2^{(s + 1) 2^{s - 1}}$. Tích của $j$ số nguyên tố khác nhau ít nhất là $2^j$. Vậy $v$ có không quá $(s + 1) \, 2^{s - 1}$ ước nguyên tố khác nhau.

*Các số nguyên tố.* Đặt $m = 2^{2s + 3}$. Theo @lem:spcx-primes, có ít nhất $\frac{m}{\log(2m)} = \frac{2^{2s + 3}}{2s + 4}$ số nguyên tố không vượt quá $2m = 2^{2s + 4}$. Nhiều nhất một nửa trong các số nguyên tố này là ước của $v$, nếu
$$ (s + 1) \, 2^{s - 1} \leq \frac12 \cdot \frac{2^{2s + 3}}{2s + 4} , \quad \text{tức là,} \quad (s + 1)(2s + 4) \leq 2^{s + 3} . $$ {#eq:bppr-half}
Với $s = 1$, bất đẳng thức này là $12 \leq 16$. Khi đi từ $s$ đến $s + 1$, vế trái được nhân với $\frac{s + 3}{s + 1} \leq 2$, còn vế phải được nhân với $2$. Vậy @eq:bppr-half đúng với mọi $s \geq 1$.

*Một vòng.* Số nguyên $k$ là một số nguyên tố không phải là ước của $v$ với xác suất ít nhất là
$$ \frac12 \cdot \frac{2^{2s + 3}}{2s + 4} \cdot \frac{1}{2^{2s + 4}} = \frac{1}{8 (s + 2)} . $$
Khi đó giá trị theo modulo $k$ khác $0$. Vì điểm được chọn và số $k$ độc lập, một vòng tìm ra một giá trị khác $0$ với xác suất ít nhất là $\frac34 \cdot \frac{1}{8(s + 2)} = \frac{3}{32(s + 2)}$.

*Mọi vòng.* Vì $1 - u \leq e^{-u}$, xác suất để cả $8(s + 2)$ vòng đều thất bại không vượt quá $e^{-3/4} < 0.48$.
:::

Chương trình dùng đúng các số này. Hàm `Value` của chương trình tính mọi cổng theo modulo $k$.

```go file=examples/D14/random/random.go region=identity
// Value is the value of the circuit at the point a modulo k.
func (c Circuit) Value(a []*big.Int, k *big.Int) *big.Int {
    v := make([]*big.Int, len(c))
    for i, g := range c {
        v[i] = new(big.Int)
        switch g.Op {
        case 'x':
            v[i].Set(a[g.I])
        case '1':
            v[i].SetInt64(1)
        case '+':
            v[i].Add(v[g.I], v[g.J])
        case '-':
            v[i].Sub(v[g.I], v[g.J])
        case '*':
            v[i].Mul(v[g.I], v[g.J])
        }
        v[i].Mod(v[i], k)
    }
    return v[len(c)-1]
}

// IsZero makes 8(s+2) rounds. It is true for each circuit of the zero polynomial,
// and false with probability at least 1/2 for each other circuit.
func (c Circuit) IsZero(vars int, rng *rand.Rand) bool {
    s := len(c)
    a := make([]*big.Int, vars)
    for range 8 * (s + 2) {
        for j := range a {
            a[j] = randomBits(s+1, rng)
        }
        k := randomBits(2*s+4, rng)
        if c.Value(a, k.Add(k, big.NewInt(1))).Sign() != 0 {
            return false
        }
    }
    return true
}
```

Định thức của một ma trận có một mạch với kích thước đa thức, và @exr:bppr-matching dùng điều này cho các cặp ghép hoàn hảo.

Tập $\mathrm{PIT}$ có thuộc $\mathrm{P}$ không? Vào ngày 25 tháng 12 năm 2026, câu hỏi này còn mở. Một chứng minh cho câu trả lời “có” sẽ có những hệ quả vượt xa bài toán này (@sec:bppr-coins).

::: check chk:bppr-identity
1. Nêu một mạch có $5$ cổng mà đa thức của mạch có bậc $8$.
2. Một mạch có kích thước $s$ nhận điểm $(0, \dots, 0)$ thay cho một điểm ngẫu nhiên. Nêu một đa thức khác $0$ mà lúc này phép kiểm tra không phát hiện được.
3. Điều gì xảy ra trong phép kiểm tra nếu $k = 1$? Trường hợp này có làm hỏng định lý không?
:::
