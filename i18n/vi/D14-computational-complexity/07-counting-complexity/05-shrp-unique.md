---
title: "Một phần tử còn lại"
source: content/D14-computational-complexity/07-counting-complexity/05-shrp-unique.md
source_hash: "0e1f22db"
translator: agent
reviewed_by: ""
---

Việc tìm kiếm có dễ hơn không nếu có nhiều nhất một nghiệm? L. G. Valiant và V. V. Vazirani chỉ ra rằng đối với $\mathrm{SAT}$, điều kiện này không giúp được gì [@valiantvazirani1986]. Nhờ các đồng xu ngẫu nhiên, một công thức có nhiều phép gán thỏa mãn trở thành một công thức có đúng một phép gán thỏa mãn.

Một phương trình tuyến tính ngẫu nhiên theo môđun $2$ loại đi khoảng một nửa số nghiệm. Nếu số phương trình phù hợp với số nghiệm, thì có cơ hội tốt để còn lại một nghiệm. Ta không biết số nghiệm, nên ta đoán số phương trình từ một danh sách ngắn.

## Các phương trình ngẫu nhiên

Cho $n \geq 1$. Với các từ $a, y \in \{0, 1\}^n$, đặt $a \cdot y = a_1 y_1 + \dots + a_n y_n$ theo môđun $2$. Một *phương trình ngẫu nhiên* là điều kiện $a \cdot y = b$, trong đó $n + 1$ bit của $a$ và $b$ là các đồng xu cân đối độc lập. Chương trình lưu $a$ và $b$ dưới dạng số. Hàm `fulfils` kiểm tra mọi phương trình cho một từ.

```go file=examples/D14/counting/unique.go region=equations
// Equations draws k random linear equations modulo 2 for n bits. Each one is a pair of a mask and
// a bit: the sum of the bits of y under the mask must be equal to the bit.
func Equations(n, k int, rng *rand.Rand) [][2]uint64 {
    eq := make([][2]uint64, k)
    for i := range eq {
        eq[i] = [2]uint64{rng.Uint64() & (1<<n - 1), rng.Uint64() & 1}
    }
    return eq
}

// Survivors returns the words of the set that fulfil all equations.
func Survivors(set []uint64, eq [][2]uint64) []uint64 {
    var left []uint64
    for _, y := range set {
        if fulfils(y, eq) {
            left = append(left, y)
        }
    }
    return left
}
```

::: lemma lem:shrp-survivor (Một phần tử còn lại) {lean="none: một tổng theo các cặp từ; Mathlib chưa có mệnh đề như vậy"}
Cho $k$ phương trình ngẫu nhiên độc lập.

1. Một từ $y$ thỏa mãn tất cả các phương trình với xác suất $2^{-k}$. Hai từ khác nhau $y$ và $z$ cùng thỏa mãn tất cả các phương trình với xác suất $2^{-2k}$.
2. Cho $S \subseteq \{0, 1\}^n$ và $2^{k-2} \leq |S| \leq 2^{k-1}$. Khi đó có đúng một từ của $S$ thỏa mãn mọi phương trình với xác suất ít nhất là $\frac{3}{16}$.
:::

::: proof
*Phần 1.* Lấy một phương trình. Với mỗi giá trị của $a$, bit $b$ bằng $a \cdot y$ với xác suất $\frac12$. Cả hai từ thỏa mãn phương trình khi và chỉ khi $a \cdot (y + z) = 0$ và $b = a \cdot y$, trong đó $y + z$ là tổng theo môđun $2$. Vì $y + z$ có một chữ cái $1$ ở một vị trí $i$ nào đó, đồng xu $a_i$ làm cho $a \cdot (y+z)$ là một bit cân đối. Bit $b$ độc lập với $a$. Vậy xác suất là $\frac12 \cdot \frac12$. Ngoài ra, $k$ phương trình là độc lập.

*Phần 2.* Cố định $y \in S$. Xác suất để $y$ thỏa mãn mọi phương trình còn không từ nào khác của $S$ thỏa mãn mọi phương trình ít nhất là
$$ 2^{-k} - \sum_{z \in S, \, z \neq y} 2^{-2k} \geq 2^{-k} \left( 1 - |S| \, 2^{-k} \right) . $$
Với các $y$ khác nhau, các biến cố này loại trừ nhau. Vậy xác suất để còn lại đúng một từ ít nhất là $\alpha (1 - \alpha)$ với $\alpha = |S| \, 2^{-k}$. Ở đây $\frac14 \leq \alpha \leq \frac12$, và $\alpha(1 - \alpha)$ tăng trên đoạn này. Vậy xác suất đó ít nhất là $\frac14 \cdot \frac34$.
:::

@fig:shrp-survivors cho thấy một tập gồm bảy từ bị thu nhỏ dần.

::: figure fig:shrp-survivors {fig=d14-shrp-survivors width=1}
Tất cả $64$ từ có độ dài $6$, vẽ dưới dạng các ô vuông, và một tập gồm bảy từ, vẽ dưới dạng các chấm. Từ trái sang phải, các từ ở những ô được tô thỏa mãn lần lượt $0$, $1$, $2$ và $3$ phương trình.
:::

## Phép quy dẫn

::: theorem thm:shrp-valiant-vazirani (Valiant và Vazirani) {lean="none: một mệnh đề về các máy có đồng xu và các công thức"}
Có một máy xác suất chạy trong thời gian đa thức biến mỗi công thức 3-CNF $\varphi$ có $n \geq 1$ biến thành một công thức 3-CNF $\psi$ sao cho

1. nếu $\varphi$ không thỏa được, thì $\psi$ không bao giờ thỏa được;
2. nếu $\varphi$ thỏa được, thì $\psi$ có đúng một phép gán thỏa mãn với xác suất ít nhất là $\frac{1}{8n}$.
:::

Đây là [[valiant-vazirani-theorem|**định lý Valiant-Vazirani**]].

::: proof
*Số phương trình.* Gọi $S \subseteq \{0, 1\}^n$ là tập các phép gán thỏa mãn $\varphi$. Nếu $1 \leq |S| \leq 2^n$, thì có một $k \in \{2, \dots, n + 1\}$ với $2^{k-2} \leq |S| \leq 2^{k-1}$: với $|S| = 1$ lấy $k = 2$, và với $|S| = 2^n$ lấy $k = n + 1$. Có $n$ số $k$ có thể chọn, kể cả khi $n = 1$. Máy đọc $L = \lceil \log n \rceil + 2$ đồng xu như một số, rồi lấy $k - 2$ là số dư của số này theo môđun $n$. Khi đó mỗi $k$ có xác suất ít nhất là $\frac1n - 2^{-L} \geq \frac1n - \frac{1}{4n} = \frac{3}{4n}$.

*Viết các phương trình thành mệnh đề tuyển.* Máy chọn ngẫu nhiên $k$ phương trình. Cho $a \cdot y = b$ là một trong các phương trình đó, và gọi $x_{j_1}, \dots, x_{j_r}$ là các biến có $a_j = 1$. Nếu $r \geq 1$, lấy các biến mới $u_1, \dots, u_r$ và đòi hỏi
$$ u_1 = x_{j_1} , \qquad u_i = u_{i-1} \oplus x_{j_i} \ (2 \leq i \leq r) , \qquad u_r = b . $$
Điều kiện $u = v \oplus x$ là hội của bốn mệnh đề tuyển:
$$ (\neg u \vee v \vee x) \wedge (u \vee \neg v \vee x) \wedge (u \vee v \vee \neg x) \wedge (\neg u \vee \neg v \vee \neg x) . $$ {#eq:shrp-xor}
Điều kiện đầu tiên là hai mệnh đề tuyển có hai literal, và điều kiện cuối cùng là một mệnh đề tuyển có một literal. Nếu $r = 0$, thì phương trình là $0 = b$. Với $b = 0$, phương trình này không cần mệnh đề tuyển nào. Với $b = 1$, phương trình này sai, và ta thêm hai mệnh đề tuyển $u$ và $\neg u$ với một biến mới $u$.

Thêm tất cả các mệnh đề tuyển này vào $\varphi$, và bổ sung các mệnh đề tuyển ngắn như trong @rem:npcr-three-sat. Kết quả là $\psi$. Công thức $\psi$ có độ dài đa thức. Các giá trị của $x_1, \dots, x_n$ xác định tất cả các biến mới. Vậy các phép gán thỏa mãn $\psi$ tương ứng một một với các $y \in S$ thỏa mãn cả $k$ phương trình.

*Xác suất.* Nếu $S$ rỗng, thì không kết quả tung đồng xu nào cho một phép gán thỏa mãn. Trong trường hợp còn lại, máy tìm được một $k$ phù hợp với xác suất ít nhất là $\frac{3}{4n}$, và khi đó @lem:shrp-survivor cho đúng một phép gán thỏa mãn với xác suất ít nhất là $\frac{3}{16}$. Tích của hai số này là $\frac{9}{64n} > \frac{1}{8n}$.
:::

::: example ex:shrp-survivor (Cơ hội còn lại đúng một phần tử)
Cho $n = 6$ và cho $S$ gồm $|S|$ số đầu tiên $0, 1, 2, \dots$, viết dưới dạng các từ gồm sáu bit. Bảng ghi các xác suất chính xác, làm tròn đến bốn chữ số thập phân. Hàng thứ hai lấy số phương trình $k$ tốt nhất. Trong hàng thứ ba, $k$ có phân phối đều trên $\{2, \dots, 7\}$. Định lý bảo đảm ít nhất $\frac{1}{48} \approx 0.0208$.

| $\lvert S \rvert$ | $1$ | $2$ | $5$ | $17$ | $40$ |
| --- | --- | --- | --- | --- | --- |
| $k$ tốt nhất | $0.2500$ | $0.3750$ | $0.3633$ | $0.3119$ | $0.3224$ |
| $k$ ngẫu nhiên | $0.0820$ | $0.1363$ | $0.2022$ | $0.1648$ | $0.1462$ |
:::

Máy không biết mình có thành công hay không. Đối với bài toán quyết định, điều này không quan trọng.

::: corollary cor:shrp-unique (Nghiệm duy nhất không giúp được gì) {lean="none: một mệnh đề về các máy chạy trong thời gian đa thức"}
Cho $M$ là một máy tất định chạy trong thời gian đa thức, chấp nhận mỗi công thức 3-CNF có đúng một phép gán thỏa mãn và bác bỏ mỗi công thức 3-CNF không có phép gán thỏa mãn nào. Với mọi công thức khác, câu trả lời của máy có thể tùy ý. Nếu có một máy như vậy, thì $\mathrm{NP} = \mathrm{RP}$.
:::

::: proof
Áp dụng $M$ cho công thức $\psi$ của định lý. Nếu $\varphi$ không thỏa được, $M$ luôn bác bỏ. Nếu $\varphi$ thỏa được, $M$ chấp nhận với xác suất ít nhất là $\frac{1}{8n}$. Sau $8n$ lần chạy độc lập, có ít nhất một lần chấp nhận với xác suất ít nhất là $1 - (1 - \frac{1}{8n})^{8n} \geq 1 - e^{-1} > \frac12$. Vậy $\mathrm{3SAT} \in \mathrm{RP}$, và $\mathrm{NP} \subseteq \mathrm{RP}$. Bao hàm ngược lại đã biết (@sec:bppr-classes).
:::

Giả thiết này là một hứa hẹn theo nghĩa của @def:bppr-promise.

::: check chk:shrp-unique
1. Vì sao danh sách các số $k$ bắt đầu bằng $2$ chứ không phải bằng $1$?
2. Cho $S = \{000, 111\}$ và cho một phương trình ngẫu nhiên $a \cdot y = b$. Xác suất để còn lại đúng một từ là bao nhiêu?
3. Giả sử ta lấy các phương trình $a \cdot y = 0$ không có bit $b$. Từ nào luôn còn lại? Phần 1 của @lem:shrp-survivor có còn đúng với hai từ khác nhau và khác $0$ không?
:::
