---
title: "Ba cánh hoa"
source: content/D7-extremal-combinatorics/07-sunflowers/01-sunf-opening.md
source_hash: "ecd67c0d"
translator: agent
reviewed_by: ""
---

## Hoa hướng dương gồm các cặp

Nhắc lại rằng $r$ tập phân biệt tạo thành một [[sunflower|hoa hướng dương]] có $r$ cánh hoa nếu mọi giao từng đôi của chúng đều là cùng một tập $K$ (@def:kkc-sunflower). Tập $K$ là *lõi*. Các *cánh hoa* là các tập đó sau khi bỏ các điểm của $K$, và chúng đôi một rời nhau. Ngược lại, giả sử các tập phân biệt đều chứa $K$, và các phần của chúng ở ngoài $K$ đôi một rời nhau. Khi đó chúng tạo thành một hoa hướng dương có lõi $K$.

Một họ là *$w$-đều* nếu mỗi thành viên của nó có $w$ điểm. Một họ 2-đều là một đồ thị không có đỉnh cô lập, và các thành viên của nó là các cạnh. Ba cạnh tạo thành một hoa hướng dương trong hai trường hợp. Trường hợp thứ nhất, lõi có một điểm, và khi đó ba cạnh cùng chung điểm này. Trường hợp thứ hai, lõi rỗng, và khi đó các cạnh đôi một rời nhau. Lõi không thể có hai điểm, vì các cạnh phân biệt.

::: example ex:sunf-pairs (Không quá sáu cặp)
Cho một đồ thị không chứa hoa hướng dương có ba cánh hoa. Khi đó mỗi đỉnh có bậc không quá 2, và không có ba cạnh nào đôi một rời nhau. Ta chứng minh rằng đồ thị có không quá 6 cạnh.

Vì các bậc không quá 2, mỗi thành phần liên thông là một đường đi hoặc một chu trình. Một đường đi có $m \ge 1$ cạnh chứa $\lceil m/2 \rceil$ cạnh đôi một rời nhau, và một chu trình có $m \ge 3$ cạnh chứa $\lfloor m/2 \rfloor$ cạnh như vậy. Trong cả hai trường hợp, số này ít nhất là $m/3$. Nó bằng $m/3$ chỉ với chu trình có 3 cạnh.

Hãy chọn các cạnh rời nhau như vậy trong mỗi thành phần. Gộp lại, chúng đôi một rời nhau, nên có không quá 2 cạnh được chọn. Vậy đồ thị có không quá $3 \cdot 2 = 6$ cạnh. Nếu nó có 6 cạnh thì mỗi thành phần là một tam giác, và có hai tam giác.
:::

Vậy hình trong @fig:sunf-opening là họ lớn nhất duy nhất, nếu không phân biệt tên của các điểm. Cận của Erdős và Rado nói rằng nhiều hơn $w! \, (r-1)^w$ tập $w$ phần tử phân biệt thì chứa một hoa hướng dương có $r$ cánh hoa (@thm:kkc-erdos-rado). Với $w = 2$ và $r = 3$, số này là $2 \cdot 4 = 8$, nên ngay ở đây cận tổng quát đã không chính xác.

## Câu hỏi

::: definition def:sunf-extremal-number (Kích thước lớn nhất khi không có hoa hướng dương)
Cho $r \ge 2$ và $w \ge 0$. Số $f_r(w)$ là số thành viên lớn nhất của một họ $w$-đều không chứa hoa hướng dương có $r$ cánh hoa.
:::

Các điểm có thể lấy từ một tập bất kỳ, và số điểm không bị giới hạn. Giá trị lớn nhất tồn tại nhờ @thm:kkc-erdos-rado, và định lý này cho
$$ f_r(w) \le w! \, (r-1)^w . $$ {#eq:sunf-erdos-rado}
Ta bỏ qua $r = 1$, vì một tập đã là một hoa hướng dương có một cánh hoa. Một số giá trị rất dễ tìm:

- ta có $f_r(0) = 1$, vì $\emptyset$ là tập duy nhất không có điểm nào;
- ta có $f_r(1) = r - 1$, vì $r$ điểm đơn bất kỳ tạo thành một hoa hướng dương có lõi rỗng;
- ta có $f_2(w) = 1$, vì hai tập phân biệt bất kỳ tạo thành một hoa hướng dương có hai cánh hoa;
- ta có $f_3(2) = 6$ theo @ex:sunf-pairs.

Cận trên @eq:sunf-erdos-rado tăng nhanh hơn $C^w$ với mỗi hằng số $C$. Từ D4 ta biết một cận dưới không tăng nhanh như vậy. Lấy $w$ khối rời nhau, mỗi khối có $r - 1$ điểm. Xét $(r-1)^w$ tập có một điểm trong mỗi khối. Chúng không chứa hoa hướng dương có $r$ cánh hoa. Vậy $f_r(w) \ge (r-1)^w$. *Giả thuyết hoa hướng dương* của Erdős và Rado nói rằng với mỗi $r$ có một hằng số $C_r$ sao cho $f_r(w) \le C_r^w$ với mọi $w \ge 1$ [@erdosrado1960].

Với các bộ ba và ba cánh hoa, các khối cho $2^3 = 8$ thành viên, và cận trên là $3! \cdot 2^3 = 48$.

## Chương này làm gì

Ba mục tiếp theo nói về $f_r(w)$: các họ lớn không chứa hoa hướng dương, một cận trên tốt hơn với $w$ lớn, và phép so sánh các cận. @sec:sunf-delta-systems và @sec:sunf-cube dùng hoa hướng dương làm công cụ. Mục thứ nhất xét các họ mà hai thành viên bất kỳ có chung $t$ điểm. Mục thứ hai xét các họ gồm các tập con của $[n]$ có mọi kích thước. @sec:sunf-entropy và @sec:sunf-union-closed nói về một câu hỏi khác và có thể đọc riêng. @sec:sunf-computing có các chương trình.

::: check chk:sunf-opening
1. Tìm một hoa hướng dương có ba cánh hoa trong họ gồm các tập $12$, $23$, $34$, $45$, $15$, $13$. (Ta viết $12$ cho tập $\{1, 2\}$.)
2. Tìm một hoa hướng dương có ba cánh hoa trong các tập $\{1, 2\}$, $\{1, 3\}$, $\{1, 2, 4\}$, $\{1\}$, $\{2, 3\}$. Vì sao lõi của nó có thể là một thành viên của hoa hướng dương?
3. Cho $\mathcal{F}$ là một họ $w$-đều với $w \ge 1$ và không chứa hoa hướng dương có ba cánh hoa. Lấy mọi thành viên chứa một điểm $x$, và bỏ $x$ khỏi mỗi thành viên đó. Vì sao các tập mới không chứa hoa hướng dương có ba cánh hoa, và có thể có bao nhiêu tập như vậy?
:::
