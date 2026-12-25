---
title: Cây không gán nhãn
source: content/D2-combinatorics/07-symbolic-method/06-smb-trees.md
source_hash: "7d727a5b"
translator: agent
reviewed_by: ""
---

D1 đã đếm các cây trên tập đỉnh $[n]$ bằng công thức Cayley $n^{n-2}$ (@thm:cayley-formula). Ở đó các đỉnh có tên, và hai cây cùng hình dạng nhưng khác tên được đếm hai lần. Mục này đếm các hình dạng. Các con của một đỉnh không có thứ tự, nên một cây là một gốc với một đa tập các cây, và phép dựng đa tập của @sec:smb-multiset cho số đếm.

## Cây có gốc sai khác đẳng cấu

Hai cây có gốc là đẳng cấu nếu có một song ánh giữa các tập đỉnh của chúng gửi gốc thành gốc và cạnh thành cạnh. Một **cây có gốc không gán nhãn** là một lớp các cây có gốc đẳng cấu, hay một cây có gốc được vẽ không có tên trên các đỉnh. Kích thước là số đỉnh. @fig:smb-rooted-trees cho thấy chín cây có gốc không gán nhãn có 5 đỉnh.

::: figure fig:smb-rooted-trees {fig=d2-smb-rooted-trees width=1.0}
9 cây có gốc không gán nhãn có 5 đỉnh, với gốc ở trên cùng. Xóa gốc để lại một rừng có 4 đỉnh, một đa tập các cây nhỏ hơn. Các cây con của gốc được tô màu theo số đỉnh của chúng, từ 1 đến 4.
:::

Gọi $\mathcal{H}$ là lớp các cây có gốc không gán nhãn, với $h_n$ cây cỡ $n$. Xóa gốc của một cây. Các cây con tại các con của gốc là các cây có gốc, và các loại của chúng tạo thành một đa tập. Hai cây có gốc đẳng cấu đúng khi các đa tập này bằng nhau. Thật vậy, một đẳng cấu gửi các con của một gốc thành các con của gốc kia và mỗi cây con thành một cây con đẳng cấu. Ngược lại, các đẳng cấu của các cây con, ghép cặp với nhau, cho một đẳng cấu của các cây. Vậy
$$ \mathcal{H} \cong \mathcal{Z} \times \operatorname{MSET}(\mathcal{H}) . $$ {#eq:smb-rooted-class}

::: theorem thm:smb-rooted-trees (Cây có gốc) {lean="none: needs unlabelled rooted trees as multisets, and `exp`"}
Chuỗi $H(x) = \sum_n h_n x^n$ của các cây có gốc không gán nhãn thỏa mãn
$$ H(x) = x \prod_{n \ge 1} \frac{1}{(1 - x^n)^{h_n}} = x \exp \Bigl( \sum_{k \ge 1} \frac{H(x^k)}{k} \Bigr) . $$ {#eq:smb-rooted-trees}
Vậy $h_1 = 1$ và, với $c_k = \sum_{d \mid k} d \, h_d$,
$$ n \, h_{n+1} = \sum_{k=1}^{n} c_k \, h_{n-k+1} \qquad (n \ge 1) . $$ {#eq:smb-rooted-recurrence}
:::

::: proof
Phương trình suy ra từ @eq:smb-rooted-class theo @thm:smb-sum-product và @thm:smb-multiset. Vì $h_0 = 0$, lớp $\mathcal{H}$ có thể đóng vai $\mathcal{B}$ trong phép dựng đa tập. Hệ số của $x^n$ trong tích chỉ phụ thuộc vào $h_1, \dots, h_n$, nên thừa số $x$ làm cho phương trình tính $h_{n+1}$ từ các giá trị trước. Khi đó $h_{n+1}$ là hệ số của $x^n$ trong $\operatorname{MSET}(\mathcal{H})$, và dòng 6 của @alg:smb-polya-exp cho @eq:smb-rooted-recurrence.
:::

Từ $h_1 = 1$, hệ thức truy hồi cho $c_1 = 1$ và $h_2 = 1$, rồi $c_2 = 1 + 2 = 3$ và $2 h_3 = c_1 h_2 + c_2 h_1 = 4$, nên $h_3 = 2$. Tiếp theo $c_3 = 1 + 3 \cdot 2 = 7$ và $3 h_4 = 1 \cdot 2 + 3 \cdot 1 + 7 \cdot 1 = 12$, nên $h_4 = 4$. Các giá trị tiếp tục
$$ 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842, 4766, \dots $$
và $h_5 = 9$ là số đếm của @fig:smb-rooted-trees. Cayley đã tìm ra tích trong @eq:smb-rooted-trees năm 1857 và tính các giá trị đầu tiên bằng tay [@cayley1857].

::: algorithm alg:smb-rooted-trees (Cây có gốc không gán nhãn)
1. đầu vào: một số nguyên $N \ge 1$
2. $h_1 \gets 1$
3. với $m = 1, \dots, N - 1$:
4. | $c_m \gets \sum_{d \mid m} d \, h_d$
5. | $h_{m+1} \gets \frac{1}{m} \sum_{k=1}^{m} c_k \, h_{m+1-k}$
6. trả về các số $h_1, \dots, h_N$
:::

Giá trị $c_m$ cần $h_m$, mà dòng 5 của bước trước đã tính. Thuật toán dùng khoảng $N^2$ phép toán trên số nguyên. Trong `examples/D2/symbolic` nó có dạng:

```go file=examples/D2/symbolic/symbolic.go region=rooted
h, c := zeros(n), zeros(n)
t := new(big.Int)
if n > 1 {
    h[1].SetInt64(1)
}
for m := 1; m+1 < n; m++ {
    for d := 1; d <= m; d++ { // c_m is the sum of d h_d over d | m
        if m%d == 0 {
            c[m].Add(c[m], t.Mul(big.NewInt(int64(d)), h[d]))
        }
    }
    for k := 1; k <= m; k++ { // m h_{m+1} = c_1 h_m + ... + c_m h_1
        h[m+1].Add(h[m+1], t.Mul(c[k], h[m+1-k]))
    }
    h[m+1].Quo(h[m+1], big.NewInt(int64(m)))
}
return h
```

Bài kiểm thử của nó so sánh $h_n$ với $n \le 11$ với một phép tìm kiếm dựng mọi cây dưới dạng các danh sách lồng nhau của các cây con đã sắp, và kiểm tra $h_{30} = 354{,}426{,}847{,}597$ với bảng các số Cayley trong OEIS, dãy A000081. Các số tăng như $2.9558^n$ nhân với một lũy thừa của $n$, theo một định lý của Pólya [@polya1937] mà Chương 11 phát biểu.

## Cây tự do

Một cây không có gốc là một cây tự do. Phiên bản không gán nhãn của nó là một lớp các cây đẳng cấu, và một cây có $n$ đỉnh cho nhiều nhất $n$ cây có gốc, một cây cho mỗi đỉnh làm gốc, ít hơn khi cây có các đối xứng. Otter đã tìm ra hệ thức chính xác năm 1948 [@otter1948].

::: theorem thm:smb-otter (Công thức Otter) {lean="none: dissimilarity theorem, long"}
Chuỗi $F(x) = \sum_{n \ge 1} f_n x^n$ của các [cây tự do]{.idx} không gán nhãn thỏa mãn
$$ F(x) = H(x) - \frac{1}{2} \bigl( H(x)^2 - H(x^2) \bigr) . $$ {#eq:smb-otter}
:::

Ta phát biểu công thức mà không chứng minh. Ý tưởng của nó là một phép đếm các đỉnh và các cạnh của mỗi cây sai khác các đối xứng của cây. Số hạng đầu đếm các cây có một đỉnh được đánh dấu. Một cạnh cắt cây thành một cặp không thứ tự gồm hai cây có gốc, và $\frac12 (H(x)^2 - H(x^2))$ đếm các cây có một cạnh được đánh dấu mà hai phía là hai cây có gốc khác nhau. Otter đã chứng minh, nhờ tâm của cây, rằng với mỗi cây, số loại đỉnh nhiều hơn số loại cạnh như vậy đúng 1. Các giá trị đầu tiên là
$$ f_n = 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235 \qquad (n = 1, \dots, 11) . $$
Với $n = 4$ có hai cây, đường đi và hình sao, và $h_4 - \frac12 (h_1 h_3 + h_2 h_2 + h_3 h_1 - h_2) = 4 - \frac12 (2 + 1 + 2 - 1) = 2$.

## Cây trong hóa học

Một [ankan]{.idx} $\mathrm{C}_n \mathrm{H}_{2n+2}$ là một phân tử gồm $n$ nguyên tử cacbon và $2n + 2$ nguyên tử hiđrô, trong đó các nguyên tử cacbon tạo thành một cây và mỗi nguyên tử cacbon có bốn liên kết. Các nguyên tử hiđrô lấp đầy các liên kết mà cây để trống, nên một ankan là một cây có $n$ đỉnh bậc nhiều nhất 4. Các phân tử cùng công thức nhưng khác cây là các đồng phân. @fig:smb-alkanes cho thấy ba đồng phân của $\mathrm{C}_5 \mathrm{H}_{12}$.

::: figure fig:smb-alkanes {fig=d2-smb-alkanes width=0.9}
Ba ankan $\mathrm{C}_5 \mathrm{H}_{12}$ dưới dạng các cây có năm nguyên tử cacbon: đường đi của pentan, cây của isopentan với một nhánh, và hình sao của neopentan. Các nguyên tử cacbon được tô màu, và các chấm xám nhỏ là các nguyên tử hiđrô trên các liên kết tự do.
:::

Cayley đã dùng các cây của ông để đếm các đồng phân như vậy. Phép đếm cần các cây con của một đỉnh dưới dạng một đa tập gồm nhiều nhất ba cây, và các đa tập có kích thước cố định cần nhiều hơn phép dựng của @thm:smb-multiset. Chương 10 nhận được chúng từ chỉ số chu trình của nhóm đối xứng, và đếm các ankan ở đó.

::: check chk:smb-trees
1. Tiếp tục hệ thức truy hồi của @thm:smb-rooted-trees để được $h_5 = 9$.
2. Vẽ ba cây tự do có 5 đỉnh, và kiểm tra $f_5 = 3$ bằng @eq:smb-otter.
3. Có bao nhiêu cây có gốc không gán nhãn có 4 đỉnh mà gốc có đúng hai con?
:::
