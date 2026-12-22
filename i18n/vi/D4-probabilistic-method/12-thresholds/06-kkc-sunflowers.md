---
title: "Hoa hướng dương"
source: content/D4-probabilistic-method/12-thresholds/06-kkc-sunflowers.md
source_hash: "b95c59ce"
translator: agent
reviewed_by: ""
---

Ý tưởng của chứng minh trong @sec:kkc-park-pham xuất hiện lần đầu trong một bài toán khác, bài toán hoa hướng dương của Erdős và Rado. Năm 2019, Alweiss, Lovett, Wu và Zhang tạo ra tiến bộ lớn đầu tiên về bài toán này sau sáu mươi năm [@alweiss2021]. Công cụ của họ là một bổ đề về các họ trải, và các chứng minh của Frankston, Kahn, Narayanan và Park, cũng như của Park và Pham, đã phát triển từ bổ đề đó.

::: definition def:kkc-sunflower (Hoa hướng dương)
Cho $r \ge 1$. Một họ gồm $r$ tập khác nhau $S_1, \dots, S_r$ là một **hoa hướng dương** có $r$ cánh hoa khi mọi giao từng đôi $S_i \cap S_j$ với $i \ne j$ đều là cùng một tập $K$. Tập $K$ là *lõi*, và các tập $S_i \setminus K$ là các *cánh hoa*.
:::

::: lean def:kkc-sunflower
:::

Các cánh hoa của một hoa hướng dương rời nhau từng đôi, vì một điểm nằm trong hai cánh hoa sẽ nằm trong một giao, và do đó nằm trong $K$. Ngược lại, các tập khác nhau cùng chứa $K$ và có các phần ngoài $K$ rời nhau từng đôi tạo thành một hoa hướng dương. Các tập rời nhau từng đôi tạo thành một hoa hướng dương có lõi rỗng. Một tập là một hoa hướng dương có một cánh hoa, và hai tập khác nhau bất kỳ tạo thành một hoa hướng dương có hai cánh hoa. @fig:kkc-sunflower cho một ví dụ.

::: figure fig:kkc-sunflower {fig=d4-kkc-sunflower width=0.5}
Một hoa hướng dương có $3$ cánh hoa. Mỗi tập $S_1$, $S_2$ và $S_3$ có $4$ điểm. Hai điểm được vẽ to hơn ở giữa tạo thành lõi $K$, mà cả ba tập đều chứa. Hai điểm còn lại của mỗi tập tạo thành cánh hoa của nó, và các cánh hoa rời nhau.
:::

## Cận của Erdős và Rado

::: theorem thm:kkc-erdos-rado (Erdős và Rado)
Cho $w \ge 0$ và $r \ge 1$. Một họ gồm nhiều hơn $w! \, (r - 1)^w$ tập khác nhau, mỗi tập có kích thước $w$, chứa một hoa hướng dương có $r$ cánh hoa.
:::

::: proof
Với $r = 1$, một phần tử bất kỳ là một hoa hướng dương. Cho $r \ge 2$, và dùng quy nạp theo $w$. Với $w = 0$, tập duy nhất có kích thước $0$ là $\emptyset$, nên một họ các tập khác nhau có kích thước $0$ có nhiều nhất $1 = 0! \, (r - 1)^0$ phần tử, và không có gì để chứng minh.

Cho $w \ge 1$, và cho $\mathcal{A}$ là một họ gồm nhiều hơn $w! \, (r - 1)^w$ tập khác nhau có kích thước $w$. Chọn một họ con lớn nhất $D_1, \dots, D_k$ gồm các phần tử rời nhau từng đôi. Nếu $k \ge r$ thì $D_1, \dots, D_r$ là một hoa hướng dương có lõi rỗng. Ngược lại $k \le r - 1$, và hợp $U = D_1 \cup \dots \cup D_k$ có nhiều nhất $w (r - 1)$ điểm. Mỗi phần tử của $\mathcal{A}$ giao với $U$, vì nếu không thì nó có thể nhập vào họ con rời nhau kia. Vậy có một điểm $x \in U$ nằm trong nhiều hơn
$$ \frac{w! \, (r - 1)^w}{w (r - 1)} = (w - 1)! \, (r - 1)^{w-1} $$
phần tử của $\mathcal{A}$. Bỏ $x$ khỏi các phần tử này. Kết quả là các tập khác nhau có kích thước $w - 1$, gồm nhiều hơn $(w - 1)! (r - 1)^{w-1}$ tập. Theo giả thiết quy nạp, $r$ tập trong số đó tạo thành một hoa hướng dương có lõi $K$ nào đó. Thêm $x$ trở lại, ta được $r$ phần tử khác nhau của $\mathcal{A}$ có mọi giao từng đôi bằng $K \cup \{x\}$.
:::

::: lean thm:kkc-erdos-rado
:::

Cận không thể giảm xuống dưới $(r - 1)^w$. Lấy $w$ khối rời nhau, mỗi khối có $r - 1$ điểm, và $(r - 1)^w$ tập có một điểm trong mỗi khối. Giả sử $r$ tập trong số đó tạo thành một hoa hướng dương. Chúng khác nhau, nên có một khối $B$ mà trong đó chúng không cùng chọn một điểm. Nếu hai tập trong số đó chọn cùng một điểm của $B$, điểm đó sẽ nằm trong lõi, và khi đó mọi tập đều chọn nó. Vậy $r$ tập chọn $r$ điểm khác nhau của $B$, trong khi khối này chỉ có $r - 1$ điểm. Vậy họ này không có hoa hướng dương nào có $r$ cánh hoa. Erdős và Rado đưa ra giả thuyết rằng $C_r^w$ tập là đủ, với một hằng số $C_r$ chỉ phụ thuộc vào $r$ [@erdosrado1960]. Đây là *giả thuyết hoa hướng dương*. Một bản tiền ấn phẩm của OpenAI, đề ngày 24 tháng 11 năm 2026, công bố một chứng minh, kèm theo một chứng minh hình thức bằng Lean cho phát biểu nêu ở đây [@openai2026b]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Bản tiền ấn phẩm để ngỏ câu hỏi liệu $C_r$ có thể có cấp $r$ hay không.

## Tìm một hoa hướng dương

Một chương trình có thể tìm một hoa hướng dương trong một họ nhỏ bằng tìm kiếm. Nó cố định hai phần tử đầu tiên của một hoa hướng dương, hai phần tử này xác định lõi, rồi thêm các phần tử theo thứ tự.

::: algorithm alg:kkc-sunflower (Tìm một hoa hướng dương có $r \ge 2$ cánh hoa)
1. sắp xếp họ và bỏ các tập lặp lại
2. với mỗi cặp phần tử $a < b$: đặt $K = a \cap b$ và đặt danh sách đã chọn là $(a, b)$
3. mở rộng danh sách bằng các phần tử $c$ sau phần tử chọn cuối, với $K \subseteq c$ và $c \setminus K$ không giao các cánh hoa đã chọn; quay lui khi không còn $c$ nào như vậy
4. dừng và trả về danh sách khi nó có $r$ phần tử; nếu mọi cặp đều thất bại, báo rằng không có hoa hướng dương nào
:::

```go file=examples/D4/thresholds/thresholds.go region=sunflower
var pick []uint32
var grow func(start int, kernel, petals uint32) bool
grow = func(start int, kernel, petals uint32) bool {
    if len(pick) == r {
        return true
    }
    for k := start; k < len(fam); k++ {
        c := fam[k]
        if c&kernel == kernel && c&petals == 0 { // c meets each chosen set in the kernel
            pick = append(pick, c)
            if grow(k+1, kernel, petals|c&^kernel) {
                return true
            }
            pick = pick[:len(pick)-1]
        }
    }
    return false
}
for i, a := range fam {
    for j := i + 1; j < len(fam); j++ {
        b := fam[j]
        kernel := a & b
        pick = []uint32{a, b}
        if grow(j+1, kernel, (a|b)&^kernel) {
            return pick
        }
    }
}
```

Phép tìm kiếm là đầy đủ. Nếu $S_1 < \dots < S_r$ là một hoa hướng dương theo thứ tự đã sắp, cặp $(S_1, S_2)$ cho lõi của nó, và bước 3 có thể chọn $S_3, \dots, S_r$ theo thứ tự. Thời gian chạy tăng như $|\mathcal{A}|^r$, nên nó hợp với các họ nhỏ. Các phép kiểm thử kiểm tra phép tìm kiếm trên một họ cho trước, và kiểm tra rằng ba cạnh của một tam giác không chứa hoa hướng dương nào có $3$ cánh hoa. Chúng cũng kiểm tra @thm:kkc-erdos-rado với $w = 2$ và $r = 3$ trên $100$ họ ngẫu nhiên gồm $9 > 2! \cdot 2^2$ cặp.

## Họ trải và các cận tốt hơn

Chứng minh của @thm:kkc-erdos-rado mất thừa số $w!$ vì ở mỗi bước nó chỉ nói được rằng có một điểm nằm trong nhiều phần tử. Alweiss, Lovett, Wu và Zhang thay bước này bằng một phép chia hai trường hợp. Hoặc có một tập khác rỗng $T$ nằm trong một phần lớn các phần tử, và chứng minh chuyển sang họ $\{ S \setminus T : T \subseteq S \in \mathcal{A} \}$ gồm các tập nhỏ hơn, như trên. Hoặc không có $T$ như vậy, và $\mathcal{A}$ là họ trải theo nghĩa của @def:kkc-spread. Trong trường hợp thứ hai, chia tập nền thành $r$ phần ngẫu nhiên có cùng luật. Một bổ đề trải cho thấy rằng, khi họ đủ trải, mỗi phần chứa một phần tử của $\mathcal{A}$ với xác suất lớn hơn $1 - 1/r$. Vậy với xác suất dương, cả $r$ phần đều chứa một phần tử, và $r$ phần tử này rời nhau: một hoa hướng dương có lõi rỗng.

Ở dạng sắc nhất, bổ đề trải nói như sau. Nếu một họ các tập có kích thước $w$ là $\tau$-trải thì một tập ngẫu nhiên có mật độ $C \tau \ln w$, với một hằng số $C$ lớn, chứa một phần tử với xác suất gần $1$. Với xác suất $1/2$ thay cho một xác suất gần $1$, đây là @cor:kkc-fknp, và chứng minh của @lem:kkc-fragment là một dạng sắc hơn của cùng phép đếm đó.

::: theorem thm:kkc-alwz (Alweiss, Lovett, Wu và Zhang, phát biểu không chứng minh) {lean="none: a cited result, stated without proof in the book"}
Có một hằng số $C$ sao cho, với mọi $r \ge 2$ và $w \ge 3$, một họ gồm nhiều hơn $(C r^3 \ln w \ln \ln w)^w$ tập khác nhau có kích thước $w$ chứa một hoa hướng dương có $r$ cánh hoa [@alweiss2021].
:::

A. Rao đưa ra một chứng minh ngắn với cận $(C r \ln (r w))^w$ [@rao2020], và T. Bell, S. Chueluecha và L. Warnke cải thiện nó thành $(C r \ln w)^w$ [@bellchueluecha2021]. Giả thuyết hoa hướng dương đòi bỏ thừa số $\ln w$. @fig:kkc-sunflower-bounds so sánh tốc độ tăng của các cận này.

::: figure fig:kkc-sunflower-bounds {fig=d4-kkc-sunflower-bounds width=1}
Các cận cho hoa hướng dương có $r = 3$ cánh hoa, tính theo căn bậc $w$ của số tập, trên các trục lôgarit. Đường cong dốc là $(w!)^{1/w} (r - 1)$, từ @thm:kkc-erdos-rado, và nó tăng như $w$. Đường nằm ngang $r - 1$ là ví dụ cho cận dưới. Đường cong nét đứt $r^3 \ln w \ln \ln w$ và đường cong chấm chấm $r \ln w$ là các dạng của @thm:kkc-alwz và của cận của Bell, Chueluecha và Warnke với $C = 1$. Các hằng số của chúng không tường minh, nên hai đường cong này chỉ cho thấy tốc độ tăng theo $w$. Với $C = 1$, đường cong nét đứt nằm trên đường cong dốc khi $4 \le w \le 386$, và nằm dưới nó từ $w = 387$.
:::

::: check chk:kkc-sunflowers
1. Họ $\{1, 2, 3\}$, $\{1, 4, 5\}$, $\{1, 6, 7\}$, $\{2, 4, 6\}$ có chứa một hoa hướng dương có $3$ cánh hoa không?
2. Trong bước quy nạp của @thm:kkc-erdos-rado, vì sao các tập vẫn khác nhau sau khi bỏ $x$?
3. Với $w = 1$, @thm:kkc-erdos-rado nói gì, và cận đó có tốt nhất có thể không?
:::
