---
title: Các đối tượng Catalan và bổ đề vòng
source: content/D2-combinatorics/01-involutions/06-invol-catalan.md
source_hash: "a7674de9"
translator: agent
reviewed_by: ""
---

D1 đã tìm thấy các số Catalan trong bốn họ: cây nhị phân, đường Dyck, cách đặt dấu ngoặc và phép tam giác phân đa giác. Nó đã chứng minh công thức $C_n = \frac{1}{n+1}\binom{2n}{n}$ hai lần, một lần bằng hàm sinh và một lần bằng nguyên lý phản xạ. Mục này thêm hai họ, cây phẳng và phân hoạch không cắt nhau, và nối tất cả các họ bằng các ánh xạ tường minh. Sau đó mục chứng minh bổ đề vòng của Dvoretzky và Motzkin, cho một chứng minh thứ ba của công thức và một chứng minh thứ hai của định lý lá phiếu.

## Ba họ

::: definition def:invol-dyck-path (Đường Dyck)
Một **đường Dyck** nửa độ dài $n$ là một từ gồm các chữ $U$ và $D$, với $n$ chữ mỗi loại, sao cho mỗi tiền tố có số chữ $U$ ít nhất bằng số chữ $D$. Xem như một đường đi trong mặt phẳng, nó dùng các bước $U = (1, 1)$ và $D = (1, -1)$ từ $(0, 0)$ đến $(2n, 0)$ và không bao giờ đi xuống dưới trục hoành.
:::

::: lean def:invol-dyck-path
:::

Đây là định nghĩa của @sec:catalan-numbers. Ta nói "nửa độ dài $n$" thay cho độ dài $2n$, để chỉ số khớp với $C_n$. Theo @prop:gf-dyck-count, có $C_n$ đường Dyck nửa độ dài $n$.

::: definition def:invol-plane-tree (Cây phẳng)
Một **cây phẳng** là một [[rooted-tree|cây có gốc]] trong đó các con của mỗi đỉnh được sắp theo một thứ tự, từ trái sang phải. Một cách tương đương, một cây phẳng là một gốc cùng với một danh sách hữu hạn $(T_1, \dots, T_k)$ các cây phẳng, $k \ge 0$, là các cây con của các con của gốc theo thứ tự.
:::

::: lean def:invol-plane-tree
:::

D1 gọi các cây này là cây có thứ tự. Một cây phẳng không phải là một cây nhị phân. Một đỉnh của một cây phẳng có thể có bao nhiêu con cũng được, và một con duy nhất không phải là con trái hay con phải. Có một cây phẳng không có cạnh nào, một cây có một cạnh, hai cây có hai cạnh (một đường đi, và một gốc có hai con), và năm cây có ba cạnh.

::: definition def:invol-noncrossing-partition (Phân hoạch không cắt nhau)
Một phân hoạch của $[n]$ thành các khối là một **phân hoạch không cắt nhau** nếu không có $a < b < c < d$ nào sao cho $a$ và $c$ nằm trong một khối còn $b$ và $d$ nằm trong một khối khác.
:::

::: lean def:invol-noncrossing-partition
:::

Đặt các điểm $1, \dots, n$ theo thứ tự trên một đường tròn và vẽ mỗi khối thành đa giác trên các điểm của nó. Khi đó phân hoạch không cắt nhau đúng khi không có hai đa giác nào gặp nhau. Trong 15 phân hoạch của $[4]$, chỉ có $\{1, 3\}, \{2, 4\}$ là cắt nhau, và @fig:invol-noncrossing cho thấy 14 phân hoạch còn lại. Các phân hoạch không cắt nhau được Kreweras nghiên cứu đầu tiên như một họ [@kreweras1972].

::: figure fig:invol-noncrossing {fig=d2-invol-noncrossing width=1.0}
14 phân hoạch không cắt nhau của $[4]$, với các điểm $1, 2, 3, 4$ theo chiều kim đồng hồ bắt đầu từ đỉnh. Một khối hai điểm là một đoạn thẳng, còn một khối lớn hơn là một đa giác được tô bóng. Hàng thứ nhất có các phân hoạch với một hay hai khối, hàng thứ hai có các phân hoạch với ba hay bốn khối. Dưới mỗi phân hoạch là đường Dyck của nó qua ánh xạ của @thm:invol-catalan-bijections.
:::

## Các song ánh

@fig:invol-catalan-family cho thấy một đối tượng của mỗi họ với $n = 3$, nối với nhau bằng các ánh xạ của định lý tiếp theo.

::: figure fig:invol-catalan-family {fig=d2-invol-catalan-family width=1.0}
Đường Dyck $UUDUDD$ và các đối tác của nó trong bốn họ khác. Đó là cây phẳng có đường viền là đường này, cây nhị phân lấy từ lần trở về đầu tiên của nó, và phép tam giác phân của một ngũ giác lấy từ cây nhị phân đó. Đối tượng thứ năm là phân hoạch không cắt nhau $\{1, 3\}, \{2\}$ của $[3]$.
:::

::: theorem thm:invol-catalan-bijections (Các song ánh giữa các họ Catalan) {lean="none: thư viện này chỉ có song ánh của phần 2, chưa có ba song ánh còn lại"}
Cho $n \ge 0$. Mỗi ánh xạ sau đây là một song ánh, và mỗi họ có $C_n$ phần tử.

1. Ánh xạ [đường viền]{.idx} từ các cây phẳng có $n$ cạnh tới các đường Dyck nửa độ dài $n$. Đi vòng quanh cây từ gốc, đi xuống cây con bên trái nhất trước, và viết $U$ cho mỗi bước đi ra xa gốc và $D$ cho mỗi bước quay về.
2. Ánh xạ $U P_1 D P_2 \mapsto (L, R)$ từ các đường Dyck nửa độ dài $n$ tới các cây nhị phân có $n$ nút. Ở đây $P_1$ kết thúc tại lần trở về đầu tiên, còn $L$ và $R$ là các cây nhị phân của $P_1$ và $P_2$.
3. Với $n \ge 1$, ánh xạ từ các cây nhị phân có $n$ nút tới các phép tam giác phân của một đa giác lồi với các đỉnh $0, 1, \dots, n + 1$. Gốc đi tới tam giác $0, k, n + 1$ với $k = \lvert L \rvert + 1$, cây con trái $L$ đi tới phép tam giác phân của đa giác $0, \dots, k$, và cây con phải $R$ đi tới phép tam giác phân của $k, \dots, n + 1$.
4. Ánh xạ từ các phân hoạch không cắt nhau của $[n]$ tới các đường Dyck nửa độ dài $n$. Lần lượt với $i = 1, 2, \dots, n$, viết $U^b$ nếu $i$ là phần tử nhỏ nhất của một khối có $b$ phần tử, rồi viết $D$.
:::

::: proof
Ánh xạ 2 và 3 là các phép phân tích trong @prop:gf-dyck-count và @prop:gf-triangulations, được đọc như các ánh xạ. Ở đó D1 đã chỉ ra rằng phép phân tích là duy nhất và mỗi cách chọn các phần cho một đối tượng, nên các ánh xạ là song ánh.

Ánh xạ 1. Cuộc đi đi xuống và đi lên mỗi cạnh một lần, nên từ có $n$ chữ mỗi loại. Sau một tiền tố, cuộc đi ở tại một đỉnh nào đó, và số chữ $U$ trừ số chữ $D$ là độ sâu của đỉnh đó, không bao giờ âm. Vậy từ là một đường Dyck. Để có ánh xạ ngược, đọc một đường Dyck từng chữ một, bắt đầu tại một gốc. Với $U$, thêm một con mới bên phải các con khác của đỉnh hiện tại và đi tới nó. Với $D$, đi tới đỉnh cha. Điều kiện tiền tố nói rằng $D$ không bao giờ đòi đỉnh cha của gốc. Cách đọc này dựng lại cây, từng con một theo thứ tự của cuộc đi, nên hai ánh xạ là nghịch đảo của nhau.

Ánh xạ 4. Các phần tử $1, \dots, i$ nằm trong các khối có phần tử nhỏ nhất không quá $i$, nên số chữ $U$ được viết tính đến chữ $D$ thứ $i$ ít nhất là $i$. Vậy từ là một đường Dyck. Để đảo ngược ánh xạ, ta cần một sự kiện. Gọi một khối là mở sau bước $i$ nếu phần tử nhỏ nhất của nó không quá $i$ và có một phần tử lớn hơn $i$. Nếu $i$ không phải là phần tử nhỏ nhất của khối $B$ chứa nó, thì $B$ là khối mở, sau bước $i - 1$, có phần tử nhỏ nhất lớn nhất. Thật vậy, cho $B'$ là một khối mở với $\min B < \min B' < i$, và cho $d \in B'$ với $d > i$. Khi đó $\min B < \min B' < i < d$, với $\min B$ và $i$ trong $B$, còn $\min B'$ và $d$ trong $B'$: một chỗ cắt nhau.

Vậy cách đọc sau đây đảo ngược ánh xạ. Giữ một ngăn xếp các khối mở cùng số chỗ còn trống trong mỗi khối. Tại chữ $D$ thứ $i$, gọi $b$ là số chữ $U$ ngay trước nó. Nếu $b > 0$, thì $i$ mở một khối mới có $b$ phần tử, khối này được đặt lên đỉnh ngăn xếp nếu $b > 1$. Nếu $b = 0$, thì $i$ gia nhập khối ở đỉnh ngăn xếp, và khối đó rời ngăn xếp khi nó đầy. Điều kiện tiền tố làm cho ngăn xếp khác rỗng khi cần đến nó. Cách đọc chỉ đặt $i$ vào khối ở đỉnh, nên nó không tạo ra chỗ cắt nhau nào. Thật vậy, nếu $a < a' < i < d$ với $a, i \in B$ và $a', d \in B'$, thì $B'$ nằm trên $B$ trong ngăn xếp khi $i$ tới, vì $d$ vẫn còn thiếu. Vậy mỗi đường Dyck đến từ đúng một phân hoạch không cắt nhau.

Giờ cả bốn họ đều có kích thước bằng số đường Dyck, tức là $C_n$ theo @prop:gf-dyck-count.
:::

@fig:invol-plane-tree-dyck cho thấy ánh xạ 1 với một cây có năm cạnh. Mỗi cạnh cho một cặp ghép đôi: chữ $U$ của nó và chữ $D$ quay về cùng độ cao.

::: figure fig:invol-plane-tree-dyck {fig=d2-invol-plane-tree-dyck width=0.9}
Một cây phẳng có năm cạnh và đường viền $UUDUDDUUDD$ của nó. Mỗi cạnh mang số thứ tự của hai bước của nó, bước đi xuống và bước quay về, và có màu của hai bước này trên đường đi.
:::

Hàm `DyckToNC` trong `examples/D2/involution` là cách đọc bằng ngăn xếp của ánh xạ 4. Phép thử của nó kiểm tra với mọi $n \le 10$ rằng các ánh xạ giữa cây phẳng, đường Dyck và phân hoạch không cắt nhau là nghịch đảo của nhau. Với $n \le 9$ nó còn so sánh các phân hoạch không cắt nhau với một cuộc tìm kiếm qua mọi phân hoạch của $[n]$.

## Bổ đề vòng

Chứng minh thứ ba của công thức Catalan đếm các từ theo các phép quay của chúng. Cho $x = (x_1, \dots, x_N)$ là một dãy số nguyên, gọi là các bước. Các [tổng riêng phần]{.idx} của nó là $s_j = x_1 + \dots + x_j$, với $s_0 = 0$. [Phép quay]{.idx} của $x$ đi $r$, với $0 \le r < N$, là $(x_{r+1}, \dots, x_N, x_1, \dots, x_r)$. Gọi một phép quay là tốt nếu mọi tổng riêng phần $s_1, \dots, s_N$ của nó đều dương. **Bổ đề vòng** đếm các phép quay tốt.

::: theorem thm:invol-cycle-lemma (Bổ đề vòng) {lean="none: a long combinatorial proof on rotations"}
Cho $x_1, \dots, x_N$ là các số nguyên với $x_i \le 1$ với mỗi $i$ và có tổng $k = x_1 + \dots + x_N \ge 1$. Khi đó có đúng $k$ trong $N$ phép quay của $x$ là tốt.
:::

::: proof
Mở rộng $x$ một cách tuần hoàn bằng $x_{j+N} = x_j$ với mọi số nguyên $j$, và mở rộng các tổng riêng phần cho mọi số nguyên $j$ bằng $s_j - s_{j-1} = x_j$ và $s_0 = 0$. Khi đó $s_{j+N} = s_j + k$. Các tổng riêng phần của phép quay đi $r$ là $s_{r+1} - s_r, \dots, s_{r+N} - s_r$. Vì $s_{j+N} > s_j$, phép quay đi $r$ là tốt đúng khi
$$ s_j > s_r \qquad \text{với mọi số nguyên } j > r . $$ {#eq:invol-good-index}
Gọi mọi số nguyên $r$ thỏa mãn @eq:invol-good-index là một chỉ số tốt. Khi đó $r$ tốt đúng khi $r + N$ tốt.

Các tổng $s_j$ dần tới $+\infty$ khi $j \to \infty$ và tới $-\infty$ khi $j \to -\infty$. Vậy với mỗi số nguyên $v$, tập $\{ j : s_j \le v \}$ khác rỗng và có một phần tử lớn nhất $r(v)$. Khi đó $s_{r(v)} \le v < s_{r(v)+1} \le s_{r(v)} + 1$, vì mỗi bước nhiều nhất là 1. Vậy $s_{r(v)} = v$, và $r(v)$ là một chỉ số tốt, vì mọi tổng về sau đều vượt quá $v$. Ngược lại, một chỉ số tốt $r$ là $j$ lớn nhất với $s_j \le s_r$, nên $r = r(s_r)$. Vậy $v \mapsto r(v)$ là một song ánh từ các số nguyên lên các chỉ số tốt, và nó tăng. Vì $s_{j+N} = s_j + k$, ta có $r(v + k) = r(v) + N$. Vậy trong $N$ chỉ số $0, 1, \dots, N - 1$ có đúng $k$ chỉ số tốt, là các giá trị $r(v)$ với $k$ số nguyên liên tiếp $v$.
:::

Bổ đề này có từ Dvoretzky và Motzkin [@dvoretzky1947], và Raney đã chứng minh một dạng của nó năm 1960, trong một bài báo về phép đảo chuỗi lũy thừa [@raney1960]. @fig:invol-cycle-lemma cho thấy trường hợp các bước $\pm 1$ với $N = 7$ và $k = 1$.

::: figure fig:invol-cycle-lemma {fig=d2-invol-cycle-lemma width=1.0}
Bảy phép quay của $UDDUUDU$, với $U = +1$ và $D = -1$. Mỗi đường đi bắt đầu trên trục màu xám và kết thúc ở độ cao 1. Chỉ có phép quay tô màu $UUDUUDD$ ở phía trên trục sau điểm xuất phát, đúng như bổ đề vòng với $k = 1$ dự đoán.
:::

Chứng minh cho một thuật toán. Chỉ số $r$ là tốt khi $s_r$ nhỏ hơn mọi tổng về sau, và với $0 \le r < N$, nhờ tính tuần hoàn, chỉ cần xét các tổng về sau cho tới $s_{2N}$.

::: algorithm alg:invol-cycle-lemma (Các phép quay tốt)
1. đầu vào: các số nguyên $x_1, \dots, x_N$, mỗi số nhiều nhất là 1, có tổng dương
2. tính $s_0, s_1, \dots, s_{2N}$ với $s_0 = 0$ và $s_j = s_{j-1} + x_{((j-1) \bmod N) + 1}$
3. $\mu \leftarrow s_{2N}$
4. với $r = 2N - 1, 2N - 2, \dots, 0$:
5. | nếu $r < N$ và $s_r < \mu$: ghi lại $r$ là tốt
6. | $\mu \leftarrow \min(\mu, s_r)$
7. trả về các $r$ đã ghi lại
:::

Vòng lặp chạy $2N$ lần với khối lượng công việc không đổi, nên thuật toán mất thời gian $O(N)$. Hàm Go `GoodShifts` theo đúng thuật toán này, và phép thử của nó kiểm tra số đếm $k$ trên mọi từ có $a \le 9$ chữ $+1$ và $b < a$ chữ $-1$, và trên một từ có các bước khác.

```go file=examples/D2/involution/involution.go region=cycle-lemma
s := make([]int, 2*n+1) // s[j] = x[0] + ... + x[j-1], over two periods
for j := 0; j < 2*n; j++ {
    s[j+1] = s[j] + x[j%n]
}
min := s[2*n] // the least partial sum after the current place
var good []int
for r := 2*n - 1; r >= 0; r-- {
    if r < n && s[r] < min {
        good = append(good, r)
    }
    if s[r] < min {
        min = s[r]
    }
}
```

## Hai hệ quả

::: corollary cor:invol-catalan-third-proof (Một chứng minh thứ ba của công thức Catalan)
Với $n \ge 0$, số đường Dyck nửa độ dài $n$ là
$$ C_n = \frac{1}{2n + 1} \binom{2n + 1}{n} = \frac{1}{n + 1} \binom{2n}{n} . $$
:::

::: proof
Cho $W$ là tập các từ có $n + 1$ chữ $U = +1$ và $n$ chữ $D = -1$, nên $\lvert W \rvert = \binom{2n+1}{n}$ và mỗi từ có tổng 1. Đếm các cặp $(w, r)$ với $w \in W$, $0 \le r \le 2n$, và phép quay của $w$ đi $r$ là tốt. Theo bổ đề vòng với $k = 1$, mỗi $w$ có đúng một $r$ như vậy, nên có $\binom{2n+1}{n}$ cặp. Mặt khác, một từ tốt $g$ là phép quay đi $r$ của đúng một từ, là phép quay của $g$ đi $2n + 1 - r$, với mỗi giá trị trong $2n + 1$ giá trị của $r$. Vậy số từ tốt là $\binom{2n+1}{n}/(2n + 1)$.

Một từ tốt bắt đầu bằng $U$, và phần còn lại luôn ở độ cao ít nhất 1 và kết thúc ở độ cao 1. Vậy các từ tốt là các từ $UP$ với $P$ là một đường Dyck nửa độ dài $n$. Cuối cùng, $\frac{1}{2n+1}\binom{2n+1}{n} = \frac{(2n)!}{n!\,(n+1)!} = \frac{1}{n+1}\binom{2n}{n}$.
:::

::: lean cor:invol-catalan-third-proof
:::

Cùng phép đếm đó với $a$ chữ $+1$ và $b$ chữ $-1$ lại cho [[ballot-problem|định lý lá phiếu]] của D1.

::: corollary cor:invol-ballot (Định lý lá phiếu bằng bổ đề vòng) {lean="none: rests on the cycle lemma"}
Cho $a > b \ge 0$. Trong $\binom{a+b}{a}$ từ có $a$ chữ $+1$ và $b$ chữ $-1$, có đúng $\frac{a - b}{a + b}\binom{a+b}{a}$ từ có mọi tổng riêng phần đều dương.
:::

::: proof
Mỗi từ có tổng $k = a - b \ge 1$. Đếm các cặp $(w, r)$ như trong chứng minh trước. Mỗi từ $w$ có đúng $a - b$ phép quay tốt, cho $(a - b)\binom{a+b}{a}$ cặp. Mỗi từ tốt xuất hiện từ $a + b$ cặp, mỗi cặp ứng với một $r$. Chia ra.
:::

Đây là @thm:ballot: một từ có mọi tổng riêng phần dương là một thứ tự kiểm phiếu trong đó ứng viên $A$ dẫn trước sau mỗi lá phiếu. Chứng minh của D1 dùng nguyên lý phản xạ. Bổ đề vòng thay phép phản xạ bằng một phép quay, và nó áp dụng được cho các bước khác $\pm 1$, miễn là mỗi bước nhiều nhất là 1. Chương 12 dùng sự tự do này để đếm các cây với số con bất kỳ.

::: check chk:invol-catalan
1. Tìm phân hoạch không cắt nhau của $[4]$ có đường Dyck là $UUDUDDUD$, bằng cách đọc bằng ngăn xếp.
2. Tìm phép quay tốt của $DUUDUDU$, và cây phẳng có đường viền là phép quay đó bỏ đi chữ cái đầu tiên.
:::
