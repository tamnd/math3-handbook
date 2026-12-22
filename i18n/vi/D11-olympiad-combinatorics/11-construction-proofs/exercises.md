---
title: Bài tập
source: content/D11-olympiad-combinatorics/11-construction-proofs/exercises.md
source_hash: "3971ebac"
translator: agent
reviewed_by: ""
---

::: exercise exr:cons-kings-seven {level=1}
Tìm số quân vua lớn nhất trên một bàn cờ $7 \times 7$ sao cho không có hai quân nào tấn công nhau. Đưa ra một cách đặt, và chia bàn cờ thành các mảnh, mỗi mảnh chứa nhiều nhất một quân vua.
:::

::: exercise exr:cons-rooks-small {level=1}
(a) Tìm một cách đặt hòa bình 6 quân xe trên bàn cờ $6 \times 6$ không có hình vuông trống $3 \times 3$ nào. (b) Chứng tỏ rằng không có cách đặt hòa bình 5 quân xe nào để lại một hình vuông trống $3 \times 3$. Kiểm tra rằng cả hai phần phù hợp với @prop:cons-rooks.
:::

::: exercise exr:cons-gray-four {level=1}
Viết ra mã $G_4$ của @def:cons-gray. Với mỗi bước từ vị trí $t$ sang vị trí $t + 1$, tìm bit nào thay đổi, đánh số vị trí các bit từ 0 ở bên phải. So sánh câu trả lời với số chữ số 0 ở đầu bên phải của dạng nhị phân của $t + 1$.
:::

::: exercise exr:cons-de-bruijn-small {level=1}
Kiểm tra rằng $0011$ là một dãy de Bruijn cấp 2 và $0000100110101111$ là một dãy de Bruijn cấp 4. Với dãy thứ hai, liệt kê 16 cửa sổ theo thứ tự.
:::

::: exercise exr:cons-egyptian-run {level=1}
Chạy quy tắc tham lam của @prop:cons-egyptian trên $\frac{3}{7}$, $\frac{5}{6}$ và $\frac{2}{9}$. Kiểm tra mỗi câu trả lời bằng cách cộng các phân số đơn vị.
:::

::: exercise exr:cons-coins-seven {level=1}
Các đồng xu có giá trị 1, 7 và 10. Tìm số tiền nhỏ nhất mà quy tắc tham lam không dùng ít đồng xu nhất, và chứng tỏ rằng quy tắc là tốt nhất với mọi số tiền nhỏ hơn.
:::

::: exercise exr:cons-gray-formula {level=2}
Chứng minh rằng từ ở vị trí $t$ của $G_d$, đếm từ 0, là dạng nhị phân của $t \oplus \lfloor t/2 \rfloor$. Ở đây $\oplus$ kết hợp hai số theo từng bit, với $0 \oplus 0 = 1 \oplus 1 = 0$ và $0 \oplus 1 = 1 \oplus 0 = 1$. (Dùng quy nạp theo $d$, và phép phản chiếu trong nửa sau của $G_{d+1}$.)
:::

::: exercise exr:cons-de-bruijn-letters {level=2}
Cho $q \ge 2$ và $k \ge 1$. Chứng tỏ rằng có một dãy vòng có độ dài $q^k$ với các chữ cái từ $\{0, 1, \dots, q - 1\}$ trong đó mỗi từ có độ dài $k$ xuất hiện đúng một lần dưới dạng một cửa sổ. Viết ra một dãy như vậy với $q = 3$ và $k = 2$.
:::

::: exercise exr:cons-de-bruijn-three {level=2}
Chứng tỏ rằng có đúng hai dãy de Bruijn cấp 3 bắt đầu bằng $000$. (Tìm chữ cái thứ tư và chữ cái cuối cùng trước.)
:::

::: exercise exr:cons-egyptian-split {level=2}
(a) Kiểm tra rằng $\frac{1}{n} = \frac{1}{n + 1} + \frac{1}{n(n + 1)}$ với $n \ge 1$. (b) Chứng tỏ rằng với mỗi $k \ge 3$, số 1 là tổng của $k$ phân số đơn vị có mẫu số khác nhau. (c) Vì sao điều này sai với $k = 2$?
:::

::: exercise exr:cons-boxes-finite {level=2}
Trong trò chơi của @prop:cons-boxes, bắt đầu từ một trạng thái bất kỳ. Chứng tỏ rằng mọi dãy thao tác đều hữu hạn. (Dùng @def:mono-lex và @thm:mono-lex-wellfounded.)
:::

::: exercise exr:cons-knights {level=2}
Tìm số quân mã lớn nhất trên bàn cờ $8 \times 8$ sao cho không có hai quân nào tấn công nhau. (Với cận, chia bàn cờ thành tám mảnh gồm $2 \times 4$ ô, và ghép cặp các ô của mỗi mảnh.)
:::

::: exercise exr:cons-stones-small {level=2}
Chơi trò chơi của @prop:cons-stones trên các vị trí $(x, y)$ với $1 \le x, y \le 4m$, với một số nguyên $m \ge 1$. Tìm số viên đá đỏ lớn nhất mà Amy chắc chắn đặt được.
:::

::: exercise exr:cons-japanese-four {level=2}
(a) Vẽ ví dụ của @prop:cons-japanese với $n = 4$. Liệt kê 8 đường đi ninja của nó và đếm số hình tròn đỏ trên mỗi đường. (b) Với một tam giác Nhật Bản bất kỳ có 4 hàng, dùng @lem:cons-ninja-sum để tìm các cận dưới cho $S_2$, $S_3$ và $S_4$, và suy ra rằng có một đường đi có 3 hình tròn đỏ.
:::

::: exercise exr:cons-coins-best {level=2}
Các đồng xu có giá trị 1, 2, 5 và 10. Chứng minh rằng quy tắc tham lam dùng ít đồng xu nhất với mọi số tiền. (Lấy một cách trả dùng ít đồng xu nhất. Chứng tỏ rằng nó có nhiều nhất một đồng 1, nhiều nhất hai đồng 2, không đồng thời có hai đồng 2 và một đồng 1, và nhiều nhất một đồng 5.)
:::

::: exercise exr:cons-egyptian-code {level=2 compute=true}
Dùng hàm `Egyptian` của examples/D11/debruijn. Với mỗi phân số $p/q$ ở dạng tối giản với $1 \le p < q \le 50$, tìm số số hạng của khai triển tham lam. Số số hạng lớn nhất là bao nhiêu, những phân số nào đạt được nó, và phân số nào trong số đó có mẫu số cuối cùng lớn nhất?
:::

::: exercise exr:cons-fleas {level=3}
Đây là Bài 3 của kỳ thi Olympic tổ chức tại Taejon [@imo2000]:

$k$ là một số thực dương. $N$ là một số nguyên lớn hơn 1. $N$ điểm được đặt trên một đường thẳng, không phải tất cả đều trùng nhau. Một bước đi được thực hiện như sau. Chọn hai điểm bất kỳ $A$ và $B$ không trùng nhau. Giả sử $A$ nằm bên phải $B$. Thay $B$ bằng một điểm $B'$ khác nằm bên phải $A$ sao cho $AB' = kBA$. Với những giá trị nào của $k$ thì ta có thể di chuyển các điểm sang phải xa tùy ý bằng các bước đi lặp lại?
:::

::: exercise exr:cons-caro-wei {level=3}
Cho $G$ là một đồ thị, và cho $d(v)$ là bậc của đỉnh $v$. Chứng tỏ rằng $G$ có một tập độc lập có ít nhất $\sum_v \frac{1}{d(v) + 1}$ đỉnh. Chứng tỏ rằng cận này cho cận của @ex:cons-independent, và tìm một đồ thị mà ở đó nó lớn hơn.
:::

::: exercise exr:cons-line-graph {level=3}
Một chu trình trong $D_{k+1}$ đi theo các mũi tên và thăm mỗi đỉnh một lần là một chu trình Hamilton của $D_{k+1}$. Chứng tỏ rằng các dãy de Bruijn cấp $k$ bắt đầu bằng $k$ chữ số 0 tương ứng một-một với các chu trình Hamilton của $D_{k+1}$, trong đó một chu trình không có đỉnh đầu tiên. $D_4$ có bao nhiêu chu trình Hamilton?
:::

::: exercise exr:cons-prefer-one {level=3}
Cho $k \ge 2$. Viết ra $k$ chữ số 0. Sau đó thêm từng chữ cái một: thêm 1 nếu khi đó $k$ chữ cái cuối là một từ chưa xuất hiện trước đó, nếu không thì thêm 0 nếu điều đó cho một từ mới, và nếu không nữa thì dừng. Chứng minh rằng mọi từ có độ dài $k$ xuất hiện đúng một lần, nên dòng có độ dài $2^k + k - 1$. M. H. Martin đưa ra quy tắc này năm 1934 [@martin1934].
:::

::: exercise exr:cons-de-bruijn-count {level=4 source=debruijn1946}
Chứng tỏ rằng số dãy de Bruijn cấp $k$ bắt đầu bằng $k$ chữ số 0 là $2^{2^{k-1} - k}$. Kiểm tra công thức với $k = 2, 3, 4$ bằng chương trình examples/D11/debruijn.
:::

::: exercise exr:cons-cape-town {level=4 source=imo2014}
Đây là Bài 5 của kỳ thi Olympic tổ chức tại Cape Town [@imo2014]:

<!-- mhb:allow W003 the problem statement is quoted from the IMO -->
Với mỗi số nguyên dương $n$, Ngân hàng Cape Town phát hành các đồng xu mệnh giá $\frac{1}{n}$. Cho một tập hữu hạn các đồng xu như vậy (không nhất thiết có mệnh giá khác nhau) với tổng giá trị nhiều nhất là $99 + \frac{1}{2}$, chứng minh rằng có thể chia tập này thành 100 nhóm hoặc ít hơn, sao cho mỗi nhóm có tổng giá trị nhiều nhất là 1.
:::

## Cùng trao đổi

- Nhiều chứng minh trong chương này là thuật toán. Thảo luận với một người bạn xem chứng minh nào bạn có thể chạy trên máy tính, chứng minh nào sẽ chạy quá lâu, và vì sao một thuật toán chậm vẫn chứng minh được rằng đối tượng tồn tại.
- Dạy dãy de Bruijn cấp 3 cho một người bạn với tám tấm thẻ trên bàn, mỗi tấm ghi 0 hoặc 1. Nhờ bạn đọc tám cửa sổ quanh vòng tròn, rồi dựng một dãy cấp 4 từ đồ thị $D_4$.
- Một dự án nhỏ: viết một chương trình chơi trò chơi đặt đá của @prop:cons-stones, với chiến lược của Ben chống lại một Amy chọn ngẫu nhiên, và kiểm tra rằng cô không bao giờ đặt quá 100 viên đá.
