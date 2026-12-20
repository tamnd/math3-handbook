---
title: Xâu và mã
source: content/N3-real-analysis/01-metric-spaces/04-ms-hamming.md
source_hash: "ca05058a"
translator: agent
reviewed_by: ""
---

Một từ có độ dài $n$ trên một bảng chữ cái $\Sigma$ là một danh sách $u = u_1 u_2 \dots u_n$ gồm $n$ chữ cái lấy từ $\Sigma$. Bảng chữ cái có thể là 26 chữ cái tiếng Anh, bốn base A, C, G và T của DNA, hay hai bit 0 và 1. Một chương trình kiểm tra chính tả tìm từ trong từ điển gần nhất với một lỗi gõ. Một người nhận thông điệp tìm từ mã gần nhất với một từ bị nhiễu. Cả hai đều cần một khoảng cách giữa các từ.

## Khoảng cách Hamming

::: definition def:ms-hamming-distance (Khoảng cách Hamming)
Cho $\Sigma^n$ là tập các từ có độ dài $n$ trên bảng chữ cái $\Sigma$. **Khoảng cách Hamming** của hai từ $u$ và $v$ thuộc $\Sigma^n$ là số vị trí mà tại đó chúng khác nhau:
$$ d_H(u, v) = \#\{ i : 1 \le i \le n, \ u_i \ne v_i \} . $$
:::

::: lean def:ms-hamming-distance
:::

Ví dụ, $d_H(\mathtt{karolin}, \mathtt{kathrin}) = 3$, vì hai từ khác nhau ở các vị trí 3, 4 và 5, và $d_H(\mathtt{1011101}, \mathtt{1001001}) = 2$. Khoảng cách Hamming là một mêtric trên $\Sigma^n$. Nó không nhỏ hơn 0, và nó bằng 0 chỉ khi hai từ trùng nhau ở mọi vị trí. Nó đối xứng. Với bất đẳng thức tam giác, lấy ba từ $u$, $v$ và $w$. Nếu $u_i \ne w_i$ tại một vị trí $i$ nào đó, thì $u_i \ne v_i$ hoặc $v_i \ne w_i$, vì nếu không thì $u_i = v_i = w_i$. Vậy tập các vị trí mà $u$ và $w$ khác nhau nằm trong hợp của hai tập: các vị trí mà $u$ và $v$ khác nhau và các vị trí mà $v$ và $w$ khác nhau. Đếm lại ta được $d_H(u, w) \le d_H(u, v) + d_H(v, w)$.

Với các bit thì có một hình ảnh. Một từ của $\{0, 1\}^n$ là một đỉnh của khối lập phương $[0, 1]^n$, và $d_H(u, v)$ là số cạnh ít nhất của khối lập phương trên một đường đi từ $u$ tới $v$ (@fig:ms-hamming-cube). Mỗi cạnh thay đổi một bit, nên một đường đi từ $u$ tới $v$ cần ít nhất $d_H(u, v)$ cạnh, và việc đổi lần lượt từng bit khác nhau cho một đường đi có đúng chừng ấy cạnh. Với các bit, $d_H(u, v) = \sum_i |u_i - v_i|$ cũng là khoảng cách taxi $d_1$ của $\mathbb{R}^n$ giữa hai đỉnh.

::: figure fig:ms-hamming-cube {fig=n3-ms-hamming-cube width=0.55}
Tám từ của $\{0, 1\}^3$ là các đỉnh của một khối lập phương; đỉnh ứng với một từ có các chữ cái của từ đó làm tọa độ. Hai từ được nối bằng một cạnh khi chúng khác nhau ở một vị trí. Các đỉnh tô đậm là các từ có khoảng cách tới $\mathtt{000}$ không quá 1, và đường đi đậm gồm ba cạnh cho thấy $d_H(\mathtt{000}, \mathtt{111}) = 3$.
:::

## Khoảng cách chỉnh sửa

Khoảng cách Hamming chỉ so sánh các từ có cùng độ dài, và nó đếm một chữ cái bị thiếu thành nhiều lỗi. Các từ $\mathtt{abcdef}$ và $\mathtt{bcdefa}$ khác nhau ở cả sáu vị trí, mặc dù hai phép chỉnh sửa biến từ thứ nhất thành từ thứ hai: xóa chữ cái đầu tiên và thêm nó vào cuối. Một khoảng cách giữa các xâu có độ dài bất kỳ đếm các phép chỉnh sửa.

Một phép chỉnh sửa một xâu là một trong ba thao tác: chèn một chữ cái vào một vị trí nào đó, xóa một chữ cái, hoặc thay một chữ cái bằng một chữ cái khác. Cho $\Sigma^*$ là tập mọi xâu hữu hạn trên $\Sigma$, kể cả xâu rỗng.

::: definition def:ms-edit-distance (Khoảng cách chỉnh sửa)
**Khoảng cách chỉnh sửa** $d_E(s, t)$ của hai xâu $s$ và $t$ thuộc $\Sigma^*$ là số phép chỉnh sửa ít nhất biến $s$ thành $t$.
:::

Luôn có một số phép chỉnh sửa đủ dùng: xóa mọi chữ cái của $s$, rồi chèn các chữ cái của $t$. Vậy $d_E(s, t)$ là một số hữu hạn, không quá tổng các độ dài. Khoảng cách chỉnh sửa còn được gọi là khoảng cách Levenshtein, theo tên người đầu tiên nghiên cứu nó [@levenshtein1966].

::: theorem thm:ms-edit-distance (Khoảng cách chỉnh sửa là một mêtric)
Khoảng cách chỉnh sửa là một mêtric trên $\Sigma^*$. Với hai xâu $s$ và $t$ có độ dài $m$ và $n$,
$$ |m - n| \le d_E(s, t) \le \max(m, n) , $$
và khi $m = n$ thì còn có $d_E(s, t) \le d_H(s, t)$.
:::

::: proof
Không cần phép chỉnh sửa nào để biến $s$ thành $s$, nên $d_E(s, s) = 0$. Nếu $s \ne t$ thì cần ít nhất một phép chỉnh sửa, nên $d_E(s, t) \ge 1$. Với tính đối xứng, mỗi phép chỉnh sửa có thể được hoàn tác bằng một phép chỉnh sửa: một phép chèn bằng một phép xóa, một phép xóa bằng một phép chèn, và một phép thay bằng một phép thay. Vậy một danh sách $k$ phép chỉnh sửa từ $s$ tới $t$, được hoàn tác theo thứ tự ngược lại, là một danh sách $k$ phép chỉnh sửa từ $t$ tới $s$. Với bất đẳng thức tam giác, nối tiếp một danh sách ngắn nhất các phép chỉnh sửa từ $r$ tới $s$ bởi một danh sách ngắn nhất từ $s$ tới $t$. Đây là một danh sách $d_E(r, s) + d_E(s, t)$ phép chỉnh sửa từ $r$ tới $t$, và danh sách ngắn nhất không dài hơn nó.

Mỗi phép chỉnh sửa thay đổi độ dài nhiều nhất là 1, điều này cho cận dưới. Với cận trên, cho $m \le n$: thay các chữ cái của $s$ khác với $m$ chữ cái đầu tiên của $t$, rồi chèn $n - m$ chữ cái cuối của $t$. Việc này cần nhiều nhất $m + (n - m) = n$ phép chỉnh sửa. Khi $m = n$, thay các chữ cái khác nhau cần $d_H(s, t)$ phép chỉnh sửa.
:::

## Tính khoảng cách chỉnh sửa

Thử mọi danh sách phép chỉnh sửa sẽ mất nhiều thời gian. Một bảng các khoảng cách giữa các phần đầu của hai xâu làm tốt hơn. Cho $s = a_1 \dots a_m$ và $t = b_1 \dots b_n$, và cho $D(i, j)$ là khoảng cách chỉnh sửa từ $i$ chữ cái đầu tiên của $s$ tới $j$ chữ cái đầu tiên của $t$. Khi đó $D(i, 0) = i$ và $D(0, j) = j$, vì chỉ có các phép xóa hoặc chỉ có các phép chèn là giúp được. Với $i, j \ge 1$,
$$ D(i, j) = \min \big( D(i - 1, j - 1) + [a_i \ne b_j], \ D(i - 1, j) + 1, \ D(i, j - 1) + 1 \big) , $$ {#eq:ms-edit-recursion}
trong đó $[a_i \ne b_j]$ bằng 1 khi hai chữ cái khác nhau và bằng 0 khi chúng trùng nhau.

::: proposition prop:ms-edit-recursion (Hệ thức truy hồi của khoảng cách chỉnh sửa)
Các số $D(i, j)$ thỏa mãn @eq:ms-edit-recursion.
:::

::: proof
Viết $s_i$ và $t_j$ cho $i$ chữ cái đầu tiên của $s$ và $j$ chữ cái đầu tiên của $t$. Vế phải không nhỏ hơn $D(i, j)$. Để có số hạng thứ nhất, biến $s_{i-1}$ thành $t_{j-1}$ ở phía trước chữ cái $a_i$, rồi thay $a_i$ bằng $b_j$ nếu chúng khác nhau. Để có số hạng thứ hai, xóa $a_i$ và biến $s_{i-1}$ thành $t_j$. Để có số hạng thứ ba, biến $s_i$ thành $t_{j-1}$ và chèn $b_j$ vào cuối.

Với bất đẳng thức kia, lấy một danh sách ngắn nhất các phép chỉnh sửa từ $s_i$ tới $t_j$ và theo dõi chữ cái cuối $a_i$ qua danh sách đó. Có ba trường hợp có thể xảy ra. Nếu $a_i$ bị xóa ở một bước nào đó, hãy bỏ phép xóa đó và mọi phép thay chữ cái đó. Phần còn lại biến $s_{i-1}$ thành $t_j$ với ít hơn ít nhất một phép chỉnh sửa, nên $D(i, j) \ge D(i - 1, j) + 1$. Nếu $a_i$ còn lại như chữ cái cuối của $t_j$, các phép chỉnh sửa các chữ cái khác biến $s_{i-1}$ thành $t_{j-1}$, và nếu $a_i \ne b_j$ thì danh sách cũng thay $a_i$ ít nhất một lần; vậy $D(i, j) \ge D(i - 1, j - 1) + [a_i \ne b_j]$. Nếu $a_i$ còn lại nhưng không phải là chữ cái cuối, thì $b_j$ đến từ một chữ cái được chèn vào sau nó. Bỏ phép chèn đó và các phép thay chữ cái đó sẽ biến $s_i$ thành $t_{j-1}$, nên $D(i, j) \ge D(i, j - 1) + 1$. Trong mỗi trường hợp, $D(i, j)$ không nhỏ hơn vế phải.
:::

Hệ thức truy hồi điền bảng theo từng hàng, mỗi ô tính từ ba ô trước đó. Đây là phương pháp của Wagner và Fischer [@wagner1974], một trường hợp của quy hoạch động.

::: algorithm alg:ms-edit-distance (Khoảng cách chỉnh sửa bằng một bảng)
1. cho các xâu $s = a_1 \dots a_m$ và $t = b_1 \dots b_n$
2. với $i = 0, \dots, m$, đặt $D(i, 0) = i$; với $j = 0, \dots, n$, đặt $D(0, j) = j$
3. với $i = 1, \dots, m$
4. | với $j = 1, \dots, n$
5. | | đặt $D(i, j)$ theo @eq:ms-edit-recursion
6. trả về $D(m, n)$
:::

Bảng có $(m + 1)(n + 1)$ ô và mỗi ô tốn một số bước cố định, nên khối lượng công việc tỉ lệ với $mn$. Hàm Go đi theo thuật toán. Nó đọc các xâu $s$ và $t$ như các danh sách `a` và `b` gồm các rune, các chữ cái của Go, sao cho `a[i-1]` là $a_i$:

```go file=examples/N3/editdist/editdist.go region=table
// D[i][j] is the distance from the first i letters of a
// to the first j letters of b.
D := make([][]int, m+1)
for i := range D {
    D[i] = make([]int, n+1)
    D[i][0] = i // delete i letters
}
for j := 0; j <= n; j++ {
    D[0][j] = j // insert j letters
}
for i := 1; i <= m; i++ {
    for j := 1; j <= n; j++ {
        sub := D[i-1][j-1]
        if a[i-1] != b[j-1] {
            sub++ // substitute the last letter
        }
        del := D[i-1][j] + 1 // delete the last letter of a
        ins := D[i][j-1] + 1 // insert the last letter of b
        D[i][j] = min(sub, del, ins)
    }
}
return D[m][n]
```

Các phép thử của gói kiểm tra các giá trị đã biết, như $d_E(\mathtt{kitten}, \mathtt{sitting}) = 3$. Chúng cũng kiểm tra ba quy tắc của một mêtric và các cận của @thm:ms-edit-distance trên hàng nghìn xâu ngẫu nhiên trên bảng chữ cái $\{\mathtt{a}, \mathtt{b}, \mathtt{c}\}$.

::: example ex:ms-edit-table (Từ flaw tới lawn)
Bảng cho $s = \mathtt{flaw}$ và $t = \mathtt{lawn}$ có một hàng cho mỗi phần đầu của $s$ và một cột cho mỗi phần đầu của $t$:

| | $\varnothing$ | l | a | w | n |
| --- | --- | --- | --- | --- | --- |
| $\varnothing$ | 0 | 1 | 2 | 3 | 4 |
| f | 1 | 1 | 2 | 3 | 4 |
| l | 2 | 1 | 2 | 3 | 4 |
| a | 3 | 2 | 1 | 2 | 3 |
| w | 4 | 3 | 2 | 1 | 2 |

Ví dụ, ô ở hàng a và cột a là $D(2, 1) + 0 = 1$, vì hai chữ cái trùng nhau: biến $\mathtt{fl}$ thành $\mathtt{l}$ bằng một phép xóa và giữ nguyên $\mathtt{a}$. Ô cuối cùng là $d_E(\mathtt{flaw}, \mathtt{lawn}) = 2$: xóa $\mathtt{f}$ và chèn một $\mathtt{n}$. Khoảng cách Hamming của hai từ là 4, vì chúng khác nhau ở mọi vị trí.
:::

## Mã sửa lỗi

Một đường truyền có nhiễu gửi các từ của $\{0, 1\}^n$ và đôi khi lật một bit. Để phát hiện và sửa các bit bị lật, người gửi chỉ dùng một số từ, gọi là các từ mã, và người nhận thay mỗi từ nhận được bằng từ mã gần nhất. Một [mã nhị phân]{.idx} có độ dài $n$ là một tập $C \subseteq \{0, 1\}^n$ có ít nhất hai từ, và [khoảng cách tối thiểu]{.idx} của nó là khoảng cách Hamming nhỏ nhất giữa hai từ mã khác nhau.

::: proposition prop:ms-code-corrects (Mã sửa lỗi)
Cho $C$ là một mã nhị phân có khoảng cách tối thiểu ít nhất bằng $2e + 1$. Nếu một từ mã $c$ được gửi và nhiều nhất $e$ bit bị lật, thì $c$ là từ mã duy nhất gần nhất với từ nhận được.
:::

::: proof
Cho $r$ là từ nhận được, sao cho $d_H(c, r) \le e$. Với mỗi từ mã khác $c'$, bất đẳng thức tam giác cho
$$ d_H(c', r) \ge d_H(c', c) - d_H(c, r) \ge (2e + 1) - e = e + 1 > d_H(c, r) . $$
:::

::: lean prop:ms-code-corrects
:::

Chứng minh chỉ dùng bất đẳng thức tam giác, nên nó đúng trong mọi không gian mêtric. Một mã tốt cần một khoảng cách tối thiểu lớn và nhiều từ mã, và định lý tiếp theo cho thấy hai mục tiêu này cạnh tranh nhau.

::: theorem thm:ms-packing-bound (Cận đóng gói)
Cho $C$ là một mã nhị phân có độ dài $n$ với khoảng cách tối thiểu ít nhất bằng $2e + 1$. Khi đó
$$ |C| \cdot \sum_{i=0}^{e} \binom{n}{i} \le 2^n . $$
:::

::: proof
Với mỗi từ mã $c$, cho $S_c$ là tập các từ $u$ với $d_H(c, u) \le e$. Một từ có khoảng cách $i$ tới $c$ khác nó ở một tập gồm $i$ vị trí, và mỗi tập gồm $i$ vị trí cho một từ như vậy. Vậy $S_c$ có $\sum_{i=0}^{e} \binom{n}{i}$ từ. Các tập $S_c$ ứng với các từ mã khác nhau thì rời nhau: một từ $u$ thuộc $S_c \cap S_{c'}$ sẽ cho $d_H(c, c') \le d_H(c, u) + d_H(u, c') \le 2e$. Vậy các tập này cùng nhau chứa $|C| \sum_{i \le e} \binom{n}{i}$ từ khác nhau của $\{0, 1\}^n$, tập có $2^n$ từ.
:::

Với một lỗi, $e = 1$, cận trở thành $|C|(n + 1) \le 2^n$, nên $|C| \le 16$ khi $n = 7$. Một mã đạt tới cận được gọi là hoàn hảo: khi đó các tập $S_c$ phủ mọi từ, và mỗi từ nhận được nằm trong khoảng cách $e$ từ đúng một từ mã. Hamming đã tìm ra một mã hoàn hảo gồm 16 từ có độ dài 7 [@hamming1950], và @exr:ms-hamming-perfect kiểm tra mã đó.

::: check chk:ms-hamming
1. Tính $d_H(\mathtt{10110}, \mathtt{01100})$ và $d_E(\mathtt{10110}, \mathtt{01100})$.
2. Tính $d_E(\mathtt{abc}, \mathtt{ca})$ bằng bảng của @alg:ms-edit-distance.
3. Cận đóng gói cho kết quả gì với các mã có độ dài 5 sửa được một lỗi? Tìm một mã như vậy có 2 từ.
:::

## Mã Hamming của A1 {#sec:ms-hamming-link link=A1}

A1 xây dựng mã Hamming như một [[null-space]] trên trường có hai phần tử, trong @alg:hamming, và chỉ ra rằng khoảng cách tối thiểu của nó bằng 3. Vậy cận đóng gói xảy ra dấu bằng, $16 \cdot (1 + 7) = 2^7$. Hội chứng của A1 chỉ ra trực tiếp bit bị lật, nên người nhận tìm được từ mã gần nhất mà không cần so sánh từ nhận được với cả 16 từ mã.
