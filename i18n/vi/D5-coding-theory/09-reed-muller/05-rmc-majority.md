---
title: "Giải mã bằng bỏ phiếu theo đa số"
source: content/D5-coding-theory/09-reed-muller/05-rmc-majority.md
source_hash: "b2fc871a"
translator: agent
reviewed_by: ""
---

Một từ của $\operatorname{RM}(r, m)$ được gửi đi, và một số chữ cái đến nơi bị sai. Bộ giải mã của Reed không tìm kiếm một từ mã. Nó tìm lần lượt từng hệ số, mỗi hệ số bằng một cuộc bỏ phiếu.

## Nhiều tổng cho một hệ số

Theo @lem:rmc-sum, tổng của $c$ trên toàn không gian là hệ số của $x_1 x_2 \cdots x_m$. Điều tương tự đúng trên một khối lập phương con. Với $S \subseteq \{1, \dots, m\}$ và một điểm $b$ có $b_i = 0$ với mọi $i \in S$, đặt
$$ Q_S(b) = \{ x \in \mathbb{F}_2^m : x_i = b_i \text{ với mọi } i \notin S \} . $$ {#eq:rmc-subcube}
Các tọa độ trong $S$ là tự do, nên $Q_S(b)$ có $2^{|S|}$ điểm. Có $2^{m - |S|}$ cách chọn $b$. Các tập $Q_S(b)$ với các $b$ này rời nhau và phủ mọi điểm.

::: proposition prop:rmc-votes (Các phiếu bầu) {lean="none: needs the sums of monomials over the subcubes; the proof is long"}
Cho $c$ là từ của đa thức rút gọn $\sum_T a_T x_T$. Cho $S$ là một tập sao cho $a_T = 0$ với mọi $T$ chứa $S$ và lớn hơn $S$. Khi đó với mỗi điểm $b$ trong $2^{m - |S|}$ điểm,
$$ \sum_{x \in Q_S(b)} c(x) = a_S . $$ {#eq:rmc-votes}
:::

::: proof
Trên $Q_S(b)$, các biến ngoài $S$ là hằng số. Vậy ở đó $c$ là một đa thức theo các biến $x_i$ với $i \in S$. Một số hạng $a_T x_T$ cho một bội của $x_S$ chỉ khi $T$ chứa $S$, và theo giả thiết, chỉ còn lại $T = S$. Vậy hệ số của $x_S$ trong đa thức này là $a_S$. Áp dụng @lem:rmc-sum cho nó, với $|S|$ biến.
:::

Giả thiết đúng với mọi $S$ có $|S| = r$, nếu $c$ thuộc $\operatorname{RM}(r, m)$. Nó có thể sai với một $S$ nhỏ hơn, nên bộ giải mã bắt đầu từ bậc lớn nhất.

Bây giờ cho $y$ là từ nhận được. Ta tính các tổng @eq:rmc-votes với $y$ thay cho $c$, và gọi mỗi tổng là một phiếu bầu. Các khối lập phương con rời nhau, nên một chữ cái sai làm hỏng đúng một phiếu bầu.

## Thuật toán Reed

Vòng đầu tiên tìm $a_S$ với mọi $S$ có $|S| = r$. Sau đó ta trừ các đơn thức này khỏi $y$. Nếu các hệ số của chúng đúng thì phần còn lại là một từ của $\operatorname{RM}(r - 1, m)$ với cùng các lỗi, và ta tiếp tục với bậc $r - 1$. Đây là **giải mã theo đa số**.

::: algorithm alg:rmc-majority (Thuật toán Reed)
1. đầu vào: một từ $y$ độ dài $2^m$ và bậc $r$
2. với $s = r, r - 1, \dots, 0$:
3. | với mỗi $S$ có $|S| = s$: tính $2^{m-s}$ phiếu bầu $\sum_{x \in Q_S(b)} y(x)$
4. | với mỗi $S$ có $|S| = s$: đặt $a_S \leftarrow 1$ nếu hơn một nửa số phiếu bầu của nó là 1, ngược lại $a_S \leftarrow 0$
5. | $y \leftarrow y - {}$ từ của $\sum_{|S| = s} a_S x_S$
6. trả về các hệ số $a_S$ với $|S| \le r$
:::

Khi số phiếu hòa, kết quả được tính là 0. Trong chương trình, `Votes(y, S)` liệt kê các phiếu bầu.

```go file=examples/D5/reedmuller/reedmuller.go region=majority
for s := r; s >= 0; s-- {
    top := make([]int, len(y)) // the part of degree s
    for S := range y {
        if bits.OnesCount(uint(S)) != s {
            continue
        }
        ones := 0
        for _, v := range Votes(y, S) {
            ones += v
        }
        if 2*ones > 1<<(m-s) {
            a[S], top[S] = 1, 1
        }
    }
    for x, v := range Encode(top) { // subtract this part
        y[x] ^= v
    }
}
```

::: theorem thm:rmc-majority (Thuật toán Reed sửa lỗi tới một nửa khoảng cách) {lean="none: rests on prop:rmc-votes"}
Cho $0 \le r < m$, và cho $c \in \operatorname{RM}(r, m)$. Nếu $y$ khác $c$ tại nhiều nhất $2^{m-r-1} - 1$ vị trí thì @alg:rmc-majority trả về các hệ số của $c$.
:::

::: proof
Cho $e \le 2^{m-r-1} - 1$ là số vị trí sai. Ta chứng minh bằng quy nạp theo các vòng: ở đầu vòng ứng với $s$, từ $y$ khác tại $e$ vị trí với từ của các số hạng bậc nhiều nhất là $s$ của $c$. Với $s = r$, đây là giả thiết.

Trong vòng ứng với $s$, cho $|S| = s$. Từ của các số hạng bậc nhiều nhất là $s$ thỏa giả thiết của @prop:rmc-votes, nên khi không có lỗi, cả $2^{m-s}$ phiếu bầu đều bằng $a_S$. Nhiều nhất $e$ phiếu bầu bị hỏng, và $e < 2^{m-r-1} \le 2^{m-s-1}$. Vậy ít hơn một nửa số phiếu bầu sai, và đa số là $a_S$. Điều này đúng với mọi $S$ có $|S| = s$. Khi đó phép trừ loại bỏ đúng các số hạng bậc $s$ của $c$, và $e$ lỗi vẫn ở nguyên chỗ cũ.
:::

Không bộ giải mã nào sửa được mọi mẫu gồm $2^{m-r-1}$ lỗi (@exr:rmc-beyond).

::: example ex:rmc-vote (Một lỗi trong $\operatorname{RM}(2, 4)$)
Mã này có $d = 4$ và sửa được một lỗi. Gửi từ $0001 \; 1110 \; 0100 \; 1011$ của $x_1 x_2 + x_1 x_4 + x_3$. Giả sử chữ cái tại $x = (0, 1, 1, 0)$ bị sai, nên bên nhận có $0001 \; 1100 \; 0100 \; 1011$. Với $S = \{1, 2\}$, bốn khối lập phương con là các khối bốn chữ cái (@fig:rmc-majority). Các tổng của chúng là $1, 0, 1, 1$, nên $a_{\{1,2\}} = 1$ với ba phiếu chống một.

Với $S = \{1, 4\}$, các phiếu bầu là $1, 1, 1, 0$. Mỗi cặp khác có ba phiếu 0 và một phiếu 1. Ta trừ đi $x_1 x_2 + x_1 x_4$. Bây giờ mỗi biến có 8 phiếu bầu. Với $x_3$, bảy phiếu là 1, còn với mỗi biến khác chỉ có một phiếu là 1. Ta trừ đi $x_3$. Còn lại một chữ số 1 trong 16 chữ cái, nên $a_{\varnothing} = 0$.
:::

::: figure fig:rmc-majority {fig=d5-rmc-majority width=1}
Các phiếu bầu cho hệ số của $x_1 x_2$ trong @ex:rmc-vote. Bốn khối lập phương con song song $Q_S(b)$ với $S = \{1, 2\}$ là các hình vuông, mỗi hình ứng với một cặp $(x_3, x_4)$. Một điểm tô đậm là một chữ số 1 nhận được. Chữ cái sai làm hỏng phiếu bầu của chính hình vuông chứa nó.
:::

## Chương trình cho thấy gì

Mã $\operatorname{RM}(2, 5)$ có $d = 8$. Có $\binom{32}{3} = 4960$ mẫu gồm 3 lỗi. Chương trình sửa được tất cả, như @thm:rmc-majority khẳng định. Với 4 lỗi, định lý không nói gì. Trong mỗi mẫu trong số 35,960 mẫu, có một hệ số bị hòa phiếu hoặc có đa số sai. Vậy kết quả có thể sai, và không có gì trong đầu ra cho thấy điều đó.

Các phiếu bầu của một hệ số dùng mỗi chữ cái của $y$ một lần. Vậy mọi phiếu bầu cộng lại cần ít hơn $k \, 2^m$ phép cộng, trong đó $k$ là số chiều. Một phép tìm kiếm so sánh $y$ với $2^k$ từ mã.

::: check chk:rmc-majority
1. Xét mã $\operatorname{RM}(1, 4)$. Mỗi $x_i$ có bao nhiêu phiếu bầu, mỗi phiếu bầu dùng bao nhiêu điểm, và @thm:rmc-majority cho phép bao nhiêu lỗi?
2. Vì sao thuật toán không thể tìm $a_{\{1\}}$ của một từ của $\operatorname{RM}(2, 4)$ trước tiên?
3. Với $S = \{1, 2\}$, chỉ ra rằng hai lỗi trong $\operatorname{RM}(2, 4)$ có thể làm hòa phiếu.
:::
