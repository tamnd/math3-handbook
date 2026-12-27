---
title: "Cỡ của mạch nhỏ nhất"
source: content/D14-computational-complexity/09-barriers/06-barr-mcsp.md
source_hash: "858f3d7b"
translator: agent
reviewed_by: ""
---

Tính chất đếm của @sec:barr-natural hỏi xem một hàm có cần nhiều cổng hay không. Bản thân câu hỏi này là một bài toán tính toán.

::: definition def:barr-mcsp (Bài toán kích thước mạch nhỏ nhất) {lean="none: Mathlib chưa có mạch Boole"}
[[circuit-minimization-problem|**Bài toán kích thước mạch nhỏ nhất**]] $\mathrm{MCSP}$ là một tập gồm các cặp $\langle T, s \rangle$. Ở đây $T$ là một từ có độ dài $2^n$ với $n \geq 1$, và $s \geq 0$ là một số viết ở hệ nhị phân. Cặp này thuộc $\mathrm{MCSP}$ nếu hàm có bảng chân trị $T$ có cỡ không quá $s$.
:::

Đầu vào có độ dài ít nhất $N = 2^n$, vì bảng là một phần của nó. Một mạch là một chứng chỉ, và chứng chỉ này ngắn: theo @prop:ckts-upper, mỗi hàm có cỡ không quá $13 \cdot 2^n / n$. Vậy $\mathrm{MCSP} \in \mathrm{NP}$: một máy đoán một mạch có không quá $\min(s, 13 \cdot 2^n / n)$ cổng và so sánh các giá trị của nó tại cả $2^n$ từ với bảng. Nếu thay bảng bằng một mạch, thì câu hỏi sẽ là một câu hỏi khác, với một đầu vào ngắn hơn nhiều.

::: example ex:barr-table (Một bảng có độ dài 16)
Cho $T = 0001\,0001\,0001\,1110$, nên $n = 4$. Bảng này thuộc về $x_1 x_2 \oplus x_3 x_4$: bốn khối của nó ứng với các giá trị của $(x_1, x_2)$, và chỉ khối cuối cùng, với $x_1 x_2 = 1$, bị phủ định. Ba cổng là đủ. Hai cổng thì không đủ, vì hàm phụ thuộc vào cả bốn biến (@exr:ckts-all-variables). Vậy $\langle T, 3 \rangle \in \mathrm{MCSP}$ và $\langle T, 2 \rangle \notin \mathrm{MCSP}$.
:::

Một chương trình có thể thử mọi mạch. Hàm dưới đây nhận bảng `f`, một số cổng `s` và danh sách `known` gồm mọi bảng đã có. Lúc đầu danh sách này gồm các hằng $0$ và $1$ và các biến. Hàm phụ `gate(t, g, h, one)` áp dụng cổng loại `t` cho hai bảng, trong đó `one` là bảng của hằng $1$.

```go file=examples/D14/barriers/size.go region=fits
// Fits reports if at most s further gates compute f from the tables in known.
func Fits(f Table, s int, known []Table) bool {
    if slices.Contains(known, f) {
        return true
    }
    if s == 0 {
        return false
    }
    seen := slices.Clone(known)
    for i, g := range known {
        for _, h := range known[:i] {
            for t := range 16 {
                k := gate(t, g, h, known[1])
                if slices.Contains(seen, k) {
                    continue
                }
                seen = append(seen, k)
                if Fits(f, s-1, append(known, k)) {
                    return true
                }
            }
        }
    }
    return false
}
```

Các cổng có hai nút bằng nhau không được thử, vì một cổng có một hằng làm được cùng việc đó. Hàm `Size` tăng `s` từ $0$ cho đến khi `Fits` trả lời có. Với $n = 3$, chương trình lại cho các số $5, 33, 114, 80, 24$. Các cặp $\langle T, s \rangle$ cắt danh sách này tại $s$ (@fig:barr-mcsp). Phép tìm kiếm này quá chậm với các bảng dài.

::: figure fig:barr-mcsp {fig=d14-barr-mcsp width=0.75}
$256$ hàm của ba biến, xếp theo cỡ. Với $s = 2$, bài toán $\mathrm{MCSP}$ có câu trả lời có cho $152$ hàm ở bên trái chỗ cắt, và không cho $104$ hàm ở bên phải.
:::

::: corollary cor:barr-mcsp (Một MCSP dễ phá các hàm giả ngẫu nhiên) {lean="none: Mathlib chưa có mạch Boole"}
Nếu $\mathrm{MCSP} \in \mathrm{P}$, thì không có $\varepsilon > 0$ nào để có một họ trong $\mathrm{P/poly}$ là giả ngẫu nhiên đối với các mạch có cỡ $2^{k^\varepsilon}$.
:::

::: proof
Tính chất đếm $\mathcal{H}$ là lớn và hữu ích (@sec:barr-natural). Ta có $f \in \mathcal{H}_n$ khi và chỉ khi $\langle T, \lfloor 2^n / (2n) \rfloor \rangle \notin \mathrm{MCSP}$ với bảng $T$ của $f$. Nếu $\mathrm{MCSP} \in \mathrm{P}$, thì một máy quyết định điều này trong thời gian $2^{O(n)}$. Vậy $\mathcal{H}$ là tự nhiên và hữu ích, và @thm:barr-razborov-rudich cho khẳng định.
:::

V. Kabanets và J.-Y. Cai nghiên cứu bài toán này theo hướng đó vào năm 2000 [@kabanetscai2000]. Hai ông đưa ra thêm các hệ quả của $\mathrm{MCSP} \in \mathrm{P}$. Hai ông cũng lập luận rằng một chứng minh cho thấy $\mathrm{MCSP}$ là NP-đầy đủ sẽ cho các cận dưới mạnh cho mạch. Cuốn sách này không chứng minh $\mathrm{MCSP}$ là NP-đầy đủ, cũng không chứng minh điều ngược lại.

Với một dạng bộ phận thì có một định lý. Một *hàm bộ phận* có một bảng với các chữ cái $0$, $1$ và $*$. Đầu vào là một bảng như vậy và một số $s$. Câu hỏi là có một mạch nào với không quá $s$ cổng đúng tại mọi vị trí có $0$ hoặc $1$ hay không. Một *phép quy dẫn ngẫu nhiên hóa* là một phép quy dẫn bằng một máy xác suất, có thể sai với xác suất không quá $\frac13$ trên mỗi đầu vào.

::: theorem thm:barr-hirahara (Hirahara) {lean="none: chỉ phát biểu; Mathlib chưa có mạch Boole"}
Bài toán kích thước mạch nhỏ nhất cho các hàm bộ phận là NP-khó đối với các phép quy dẫn ngẫu nhiên hóa trong thời gian đa thức.
:::

S. Hirahara chứng minh điều này vào năm 2022 [@hirahara2022]. Bài báo nói rằng kết quả chính của nó, về việc học các chương trình, chứng minh được là không tương đối hóa được.

::: check chk:barr-mcsp
1. $\langle 0110, 0 \rangle \in \mathrm{MCSP}$ có đúng không? Còn $\langle 0110, 1 \rangle$ thì sao?
2. Với những $s$ nào thì $\langle T, s \rangle \in \mathrm{MCSP}$ với mọi bảng $T$ có độ dài $8$?
3. Vì sao chứng minh của @cor:barr-mcsp không dùng một cận như $s = n^2$ thay cho $\lfloor 2^n/(2n) \rfloor$? Cách đó có dùng được không?
:::
