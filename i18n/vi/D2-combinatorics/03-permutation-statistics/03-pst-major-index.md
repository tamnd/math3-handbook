---
title: Điểm giảm và chỉ số chính
source: content/D2-combinatorics/03-permutation-statistics/03-pst-major-index.md
source_hash: "d99adbf4"
translator: agent
reviewed_by: ""
---

Một điểm giảm là một chỗ hoán vị đi xuống. Số điểm giảm có một phân phối mới, là chủ đề của mục sau. Tổng các vị trí giảm, tức chỉ số chính, có cùng phân phối với số nghịch thế. MacMahon tìm ra điều này năm 1913, và Foata đưa ra một song ánh giải thích nó năm 1968.

## Điểm giảm

::: definition def:pst-descent (Điểm giảm)
Một **điểm giảm** của $w \in S_n$ là một vị trí $i \in [n - 1]$ với $w_i > w_{i+1}$. [Tập điểm giảm]{.idx} $\operatorname{Des}(w)$ là tập các điểm giảm, và $\operatorname{des}(w) = |\operatorname{Des}(w)|$. Một vị trí $i \in [n - 1]$ với $w_i < w_{i+1}$ là một [điểm tăng]{.idx}.
:::

::: lean def:pst-descent
:::

::: definition def:pst-major-index (Chỉ số chính)
**Chỉ số chính** của $w$ là tổng các điểm giảm của nó,
$$ \operatorname{maj}(w) = \sum_{i \in \operatorname{Des}(w)} i . $$
:::

::: lean def:pst-major-index
:::

Vẽ $w$ thành một đường đi qua các điểm $(i, w_i)$, như trong @fig:pst-major-index. Các điểm giảm là các bước đi xuống, và chỉ số chính cộng các vị trí của chúng. Với $w = 25317846$ tập điểm giảm là $\{2, 3, 6\}$, nên $\operatorname{des}(w) = 3$ và $\operatorname{maj}(w) = 11$. Ở đây $\operatorname{inv}(w) = 9$, nên hai thống kê khác nhau trên $w$.

::: figure fig:pst-major-index {fig=d2-pst-major-index width=0.9}
Dãy núi của $w = 25317846$, được tô màu: các bước đi lên vẽ nét liền, các bước đi xuống vẽ nét đứt. Các điểm giảm là các vị trí 2, 3 và 6, và $\operatorname{maj}(w) = 2 + 3 + 6 = 11$.
:::

Một điểm giảm là một nghịch thế của hai phần tử kề nhau, nên $\operatorname{des}(w) \le \operatorname{inv}(w)$. Chỉ số chính lớn nhất là $1 + 2 + \dots + (n - 1) = \binom{n}{2}$, đạt tại $n (n - 1) \cdots 1$, bằng số nghịch thế lớn nhất. Tập điểm giảm còn xa mới xác định được hoán vị. Chẳng hạn các hoán vị với $\operatorname{Des}(w) \subseteq \{k\}$ là những hoán vị tăng đến vị trí $k$ và tăng từ vị trí $k + 1$ trở đi. Chúng được xác định bởi tập $k$ giá trị đầu tiên, nên có $\binom{n}{k}$ hoán vị như vậy.

## Định lý MacMahon

::: theorem thm:pst-macmahon (Định lý MacMahon) {lean="none: needs Foata or a second insertion argument"}
Hai thống kê $\operatorname{maj}$ và $\operatorname{inv}$ cùng phân phối trên $S_n$:
$$ \sum_{w \in S_n} q^{\operatorname{maj}(w)} = \sum_{w \in S_n} q^{\operatorname{inv}(w)} = \prod_{k=1}^{n} \bigl(1 + q + \dots + q^{k-1}\bigr) . $$ {#eq:pst-macmahon}
:::

::: proof
Ta chèn chữ $n$ vào một hoán vị $v \in S_{n-1}$. Có $n$ khe: trước $v_1$, giữa $v_i$ và $v_{i+1}$ với $1 \le i \le n - 2$, và sau $v_{n-1}$. Mỗi $w \in S_n$ xuất hiện đúng một lần, từ $v$ còn lại khi ta xóa $n$. Ta chứng minh rằng $n$ cách chèn làm chỉ số chính tăng thêm $0, 1, \dots, n - 1$, mỗi giá trị một lần. Khi đó đa thức sinh của $\operatorname{maj}$ trên $S_n$ bằng $1 + q + \dots + q^{n-1}$ nhân với đa thức sinh trên $S_{n-1}$, và quy nạp từ $S_1$ cho @eq:pst-macmahon.

Đặt $d = \operatorname{des}(v)$, và gọi $w$ là $v$ với $n$ đặt vào một khe. Mỗi điểm giảm của $v$ trước khe vẫn là một điểm giảm của $w$ ở cùng vị trí. Mỗi điểm giảm sau khe dời sang phải một vị trí. Có bốn loại khe.

1. Khe sau $v_{n-1}$: $v_{n-1} < n$ là một điểm tăng, và không có gì dời chỗ. Chỉ số chính tăng thêm 0.
2. Khe trước $v_1$: $n > v_1$ là một điểm giảm mới ở vị trí 1, và cả $d$ điểm giảm đều dời chỗ. Chỉ số chính tăng thêm $d + 1$.
3. Khe sau một điểm giảm $i$ của $v$: điểm giảm tại $i$ trở thành điểm tăng $v_i < n$, và $n > v_{i+1}$ là một điểm giảm mới tại $i + 1$. Nếu $v$ có $m$ điểm giảm sau $i$, mức tăng là $(i + 1) - i + m = 1 + m$. Đi từ phải sang trái, $d$ điểm giảm có $m = 0, 1, \dots, d - 1$, nên chúng cho các mức tăng $1, 2, \dots, d$.
4. Khe sau một điểm tăng $i$ của $v$ với $i \le n - 2$: điểm giảm mới ở $i + 1$, và mức tăng là $i + 1 + m$, với $m$ như trên. Nếu có $a$ điểm tăng của $v$ đứng trước $i$, thì $i - 1 = a + (d - m)$, nên mức tăng là $d + 2 + a$. Đi từ trái sang phải, $n - 2 - d$ điểm tăng cho $d + 2, d + 3, \dots, n - 1$.

Gộp lại, các mức tăng là $0$, rồi $1, \dots, d$, rồi $d + 1$, rồi $d + 2, \dots, n - 1$: mỗi số trong $0, 1, \dots, n - 1$ đúng một lần.
:::

Với $n = 3$ và $v = 21$, có $d = 1$, các khe cho $213$ (tăng 0), $321$ (tăng 2), $231$ (tăng 1). Thật vậy $\operatorname{maj}(21) = 1$, và ba kết quả có chỉ số chính 1, 3 và 2.

::: definition def:pst-mahonian (Thống kê Mahon)
Một thống kê hoán vị là **thống kê Mahon** nếu nó cùng phân phối với $\operatorname{inv}$ trên $S_n$ với mọi $n$.
:::

::: lean def:pst-mahonian
:::

::: corollary cor:pst-mahonian (Số Mahon) {lean="none: rests on MacMahon"}
Thống kê $\operatorname{maj}$ là thống kê Mahon. Gọi $I(n, k)$ là số các $w \in S_n$ với $\operatorname{inv}(w) = k$. Khi đó $I(n, k)$ cũng là số các $w \in S_n$ với $\operatorname{maj}(w) = k$, và
$$ I(n, k) = I\bigl(n, \tbinom{n}{2} - k\bigr), \qquad I(n, k) = \sum_{j=0}^{\min(k, n-1)} I(n - 1, k - j) . $$ {#eq:pst-mahonian-rec}
:::

::: proof
Khẳng định thứ nhất là @thm:pst-macmahon. Tính đối xứng đã được chứng minh sau @thm:pst-inversion-gf. Hệ thức truy hồi so sánh các hệ số của $q^k$ trong $\sum_k I(n, k) q^k = (1 + q + \dots + q^{n-1}) \sum_k I(n - 1, k) q^k$.
:::

Các số $I(n, k)$ là các [số Mahon]{.idx}. Theo @exr:pst-inverse-inversions, $\operatorname{inv}(w^{-1}) = \operatorname{inv}(w)$, nên $w \mapsto \operatorname{maj}(w^{-1})$ cũng là thống kê Mahon.

## Song ánh Foata

Chứng minh bằng phép chèn so sánh hai tích. Foata tìm ra một song ánh $F$ của $S_n$ với $\operatorname{inv}(F(w)) = \operatorname{maj}(w)$ [@foata1968]. Nó đọc $w$ từ trái sang phải và dựng một từ $u$ sao cho sau mỗi bước $\operatorname{inv}(u) = \operatorname{maj}(w_1 \cdots w_i)$.

::: algorithm alg:pst-foata (Song ánh Foata)
1. đầu vào: một hoán vị $w = w_1 \cdots w_n$
2. $u \leftarrow w_1$
3. với $i = 2, 3, \dots, n$:
4. | $x \leftarrow w_i$
5. | nếu chữ cuối của $u$ lớn hơn $x$: cắt $u$ sau mỗi chữ lớn hơn $x$
6. | ngược lại: cắt $u$ sau mỗi chữ nhỏ hơn $x$
7. | trong mỗi khối, đưa chữ cuối lên đầu
8. | nối $x$ vào cuối $u$
9. trả về $u$
:::

```go file=examples/D2/permstat/foata.go region=foata
for _, x := range w {
    if len(u) > 0 {
        big := u[len(u)-1] > x // the side of x of the last letter of u
        var out []int
        start := 0
        for i, y := range u {
            if (y > x) == big { // y ends a block: move it to the front
                out = append(out, y)
                out = append(out, u[start:i]...)
                start = i + 1
            }
        }
        u = out
    }
    u = append(u, x)
}
```

@fig:pst-foata chạy thuật toán trên $w = 315426$, với $\operatorname{maj}(w) = 1 + 3 + 4 = 8$.

::: figure fig:pst-foata {fig=d2-pst-foata width=1.0}
Song ánh Foata trên $w = 315426$. Mỗi hàng cắt từ $u$ thành các khối theo chữ tiếp theo $x$, đưa chữ cuối của mỗi khối lên đầu khối (được tô màu), rồi nối thêm $x$. Kết quả $534126$ có 8 nghịch thế, và $\operatorname{maj}(w) = 8$.
:::

::: theorem thm:pst-foata (Định lý Foata) {lean="none: a long bijection"}
Ánh xạ $F$ của @alg:pst-foata là một song ánh từ $S_n$ đến $S_n$ với $\operatorname{inv}(F(w)) = \operatorname{maj}(w)$ và có cùng chữ cuối với $w$.
:::

::: proof
Từ $u$ luôn chứa các chữ $w_1, \dots, w_{i-1}$, nên $F(w) \in S_n$ kết thúc bằng $w_n$. Ta chứng minh rằng một bước làm $\operatorname{inv}(u)$ tăng đúng bằng mức tăng của chỉ số chính từ $w_1 \cdots w_{i-1}$ đến $w_1 \cdots w_i$. Mức tăng đó là $i - 1$ nếu $w_{i-1} > x$ và là 0 nếu $w_{i-1} < x$, và $w_{i-1}$ là chữ cuối của $u$.

Giả sử chữ cuối của $u$ lớn hơn $x$. Mỗi khối là một dãy chữ nhỏ hơn $x$ theo sau bởi một chữ lớn hơn $x$. Đưa chữ lớn lên đầu đặt nó trước các chữ nhỏ trong khối của nó, thêm một nghịch thế cho mỗi chữ nhỏ. Các cặp ở hai khối khác nhau giữ nguyên thứ tự. Sau đó $x$ đứng sau các chữ lớn, mỗi khối một chữ, thêm một nghịch thế cho mỗi chữ lớn. Vậy $\operatorname{inv}$ tăng thêm số chữ của $u$, tức là $i - 1$.

Giả sử chữ cuối của $u$ nhỏ hơn $x$. Mỗi khối là một dãy chữ lớn hơn $x$ theo sau bởi một chữ nhỏ hơn $x$. Đưa chữ nhỏ lên đầu bỏ đi một nghịch thế cho mỗi chữ lớn trong khối của nó. Sau đó $x$ đứng sau các chữ lớn, thêm một nghịch thế cho mỗi chữ đó. Vậy $\operatorname{inv}$ không đổi.

Vậy $\operatorname{inv}(F(w)) = \operatorname{maj}(w)$. Để tìm ánh xạ ngược của $F$, để ý rằng $x = w_n$ là chữ cuối của $F(w)$. Bỏ nó đi. Chữ đầu của phần còn lại lớn hơn $x$ trong trường hợp thứ nhất và nhỏ hơn trong trường hợp thứ hai, vì nó là chữ được dời của khối đầu tiên. Vậy ta biết đang ở trường hợp nào, và biết các khối: mỗi khối bắt đầu bằng một chữ cùng phía với chữ đầu so với $x$, theo sau là các chữ ở phía kia. Đưa chữ đầu của mỗi khối trở về cuối khối cho ta từ của bước trước. Lặp lại cho đến khi chỉ còn một chữ. Vậy $F$ có ánh xạ ngược.
:::

Phép thử `TestFoata` kiểm tra định lý và ánh xạ ngược với $n \le 8$. Vì $F$ giữ nguyên chữ cuối, $\operatorname{inv}$ và $\operatorname{maj}$ cũng cùng phân phối trên các hoán vị kết thúc bằng một chữ cho trước (@exr:pst-last-letter).

::: check chk:pst-major-index
1. Tìm $\operatorname{Des}(w)$, $\operatorname{des}(w)$, $\operatorname{maj}(w)$ và $\operatorname{inv}(w)$ với $w = 41532$.
2. Chạy @alg:pst-foata trên $w = 2431$ và kiểm tra rằng $\operatorname{inv}(F(w)) = \operatorname{maj}(w)$.
:::
