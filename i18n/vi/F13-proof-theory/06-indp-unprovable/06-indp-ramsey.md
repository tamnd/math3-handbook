---
title: "Các tập lớn cùng một màu"
source: content/F13-proof-theory/06-indp-unprovable/06-indp-ramsey.md
source_hash: "2277e35d"
translator: agent
reviewed_by: ""
---

Mệnh đề không chứng minh được đầu tiên thuộc loại này đã được tìm thấy trước các dãy Goodstein và con hydra. J. Paris và L. Harrington lấy một định lý của tổ hợp hữu hạn mà $\mathsf{PA}$ chứng minh được, và thay đổi vài từ trong đó [@paris1977]. Mệnh đề mới vẫn đúng, và $\mathsf{PA}$ không chứng minh nó. Mục này nói mệnh đề ấy là gì và vì sao nó đúng.

## Định lý Ramsey

Sáu người gặp nhau. Hai người bất kỳ trong số họ hoặc quen nhau, hoặc không quen nhau. Khi đó có ba người đôi một quen nhau, hoặc có ba người mà không có hai người nào quen nhau. Đây là trường hợp nhỏ nhất của một định lý của Ramsey [@ramsey1930]. Ta cần các từ cho trường hợp tổng quát. Với một tập $X$, gọi $[X]^k$ là tập gồm mọi tập con của $X$ có đúng $k$ phần tử. Một *phép tô màu* $[X]^k$ với $c$ màu là một hàm $f \colon [X]^k \to \{1, \dots, c\}$. Một tập $H \subseteq X$ là *thuần nhất* đối với $f$ nếu mọi tập con $k$ phần tử của $H$ có cùng một màu. Trong ví dụ trên, $X$ là tập gồm sáu người, $k = 2$ và $c = 2$.

F3 đã chứng minh một trường hợp với một tập vô hạn. Nếu các cặp số tự nhiên được tô bằng hai màu thì có một tập thuần nhất vô hạn (@thm:club-ramsey). Chứng minh ấy dùng một siêu lọc. Bây giờ ta cần mọi $k$ và mọi số màu hữu hạn. Nơi trình bày chính của định lý tổng quát là F8, một cuốn mà bạn không cần đến ở đây. Ở đây ta đưa ra một chứng minh không cần gì ngoài nguyên lý chuồng bồ câu, vì về sau ta phải xem lại các phương tiện của nó.

::: theorem thm:indp-ramsey (Định lý Ramsey vô hạn) {lean="none: Mathlib có nguyên lý chuồng bồ câu vô hạn, nhưng không có định lý Ramsey"}
Cho $k \ge 1$ và $c \ge 1$, cho $X$ là một tập vô hạn các số tự nhiên, và cho $f \colon [X]^k \to \{1, \dots, c\}$. Khi đó $X$ có một tập con vô hạn thuần nhất đối với $f$.
:::

::: proof
Ta dùng quy nạp theo $k$. Với $k = 1$, hàm $f$ tô màu các phần tử của $X$. Vì $X$ vô hạn và chỉ có $c$ màu, có vô hạn phần tử cùng một màu.

Giả sử định lý đúng với $k$, và cho $f$ là một phép tô màu $[X]^{k + 1}$. Kế hoạch có hai bước: trước hết ta chọn một dãy các phần tử sao cho màu của một tập chỉ phụ thuộc vào phần tử nhỏ nhất của tập ấy. Sau đó ta dùng trường hợp $k = 1$.

*Bước 1.* Ta chọn các số $x_0 < x_1 < x_2 < \dots$, các màu $c_0, c_1, c_2, \dots$ và các tập vô hạn $X = X_0 \supseteq X_1 \supseteq X_2 \supseteq \dots$ như sau. Khi đã có $X_i$, gọi $x_i$ là phần tử nhỏ nhất của nó, và tô màu các tập con $k$ phần tử $s$ của $X_i \setminus \{x_i\}$ bằng
$$ f_i(s) = f(\{x_i\} \cup s) . $$
Theo giả thiết quy nạp, có một tập vô hạn $X_{i + 1} \subseteq X_i \setminus \{x_i\}$ thuần nhất đối với $f_i$. Gọi $c_i$ là màu của các tập con $k$ phần tử của tập này.

*Bước 2.* Với $j > i$, ta có $x_j \in X_j \subseteq X_{i + 1}$. Vậy nếu $s$ là một tập gồm $k + 1$ số của dãy và $x_i$ là phần tử nhỏ nhất của nó thì $f(s) = c_i$. Có vô hạn chỗ $i$ và chỉ có $c$ màu. Vậy có một tập vô hạn $I$ gồm các chỗ cùng một màu, tức là $c_i = d$ với mọi $i \in I$. Tập $\{x_i : i \in I\}$ vô hạn, và mọi tập con có $k + 1$ phần tử của nó có màu $d$.
:::

Định lý này có một dạng hữu hạn. Với mọi $k$, $c$ và $m$ có một số $N$ sao cho mỗi phép tô màu các tập con $k$ phần tử của $\{1, \dots, N\}$ với $c$ màu có một tập thuần nhất với $m$ phần tử. Với $k = c = 2$ và $m = 3$, số $N = 6$ là đủ. Dạng hữu hạn là một câu số học, và $\mathsf{PA}$ chứng minh nó. Có các cận tường minh cho $N$, là những tháp lũy thừa có chiều cao phụ thuộc vào $k$, và các phép quy nạp chỉ ra rằng các cận này đúng [@graham1990].

## Lớn tương đối

Trong định lý hữu hạn, cỡ $m$ mong muốn được cố định trước khi phép tô màu được cho. Paris và Harrington để cho chính tập ấy nói nó phải lớn đến đâu.

::: definition def:indp-relatively-large (Tập lớn tương đối) {lean="none: dự kiến làm trong math3-lean, một dòng với các tập hữu hạn của Mathlib"}
Một tập hữu hạn khác rỗng $H$ gồm các số tự nhiên là một **tập lớn tương đối** nếu số phần tử của nó ít nhất bằng số mà phần tử nhỏ nhất của nó nêu ra: $|H| \ge \min H$.
:::

Các tập $\{2, 17\}$ và $\{3, 50, 1000\}$ lớn tương đối, còn $\{4, 5, 6\}$ thì không. Trong 31 tập con khác rỗng của $\{1, \dots, 5\}$, có 24 tập lớn tương đối. Một tập bắt đầu muộn thì phải dài. Mỗi tập vô hạn $H$ gồm các số tự nhiên đều có các tập con lớn tương đối: hãy lấy $\min H$ phần tử đầu tiên của nó, hoặc lấy phần tử đầu tiên của nó nếu $\min H$ là 0.

::: definition def:indp-paris-harrington (Nguyên lý Paris-Harrington) {lean="none: dự kiến làm trong math3-lean, một mệnh đề về các tập hữu hạn của Mathlib"}
Cho $k, c \ge 1$ và $n \le N$. Ta viết
$$ [n, N] \to_* (m)^k_c $$ {#eq:indp-arrow}
nếu với mỗi phép tô màu các tập con $k$ phần tử của $\{n, n + 1, \dots, N\}$ với $c$ màu, có một tập thuần nhất $H$ lớn tương đối và có ít nhất $m$ phần tử. **Nguyên lý Paris-Harrington** nói rằng: với mọi $k, c \ge 1$ và mọi $m$ và $n$ có một số $N$ với $[n, N] \to_* (m)^k_c$.
:::

Nếu $N$ có tính chất này thì mỗi số lớn hơn cũng có: ta chỉ nhìn các số đến $N$. Một tập có ít hơn $k$ phần tử thì không có tập con $k$ phần tử nào, và nó thuần nhất vì một lý do ngớ ngẩn. Vậy trường hợp đáng quan tâm là $m > k$.

::: example ex:indp-small-intervals (Các cặp, hai màu, ba phần tử)
Cho $k = c = 2$ và $m = 3$.

*Từ 1.* Trong các số $1, \dots, 6$, hãy lấy một tập thuần nhất có ba phần tử. Phần tử nhỏ nhất của nó nhiều nhất là 4. Nếu phần tử này nhiều nhất là 3 thì tập ấy lớn tương đối. Bộ ba duy nhất có phần tử nhỏ nhất là 4 là $\{4, 5, 6\}$, và bộ ba này không lớn tương đối. Nhưng luôn có ít nhất hai bộ ba thuần nhất. Để thấy điều đó, hãy đếm các góc có hai cạnh khác màu. Tại mỗi điểm có 5 cặp, nên có nhiều nhất $2 \cdot 3 = 6$ góc như vậy, và nhiều nhất 36 góc tất cả. Một bộ ba không thuần nhất có đúng hai góc trong số đó. Vậy nhiều nhất 18 trong 20 bộ ba không thuần nhất. Một trong hai bộ ba còn lại khác $\{4, 5, 6\}$, và do đó $[1, 6] \to_* (3)^2_2$. Số 5 thì không đủ: có 12 phép tô màu các cặp của $1, \dots, 5$ không có bộ ba thuần nhất nào.

*Từ 2.* Các số $2, \dots, 7$ lại là sáu số, và mỗi phép tô màu có một bộ ba thuần nhất. Nhưng bộ ba ấy có thể nằm trong số $4, 5, 6, 7$, và khi đó nó quá ngắn. Một chương trình tìm thấy 24 phép tô màu không có tập thuần nhất lớn tương đối nào có ít nhất ba phần tử. Với các số $2, \dots, 8$, nó không tìm thấy phép tô màu nào như vậy, nên $[2, 8] \to_* (3)^2_2$.

*Từ 3.* Các số $3, \dots, 9$ không đủ. Có 7230 phép tô màu không có tập nào như vậy.

@fig:indp-relatively-large cho thấy một phép tô màu trong trường hợp thứ nhất.
:::

::: figure fig:indp-relatively-large {fig=f13-indp-relatively-large width=0.75}
Một phép tô màu các cặp của $1, \dots, 6$ với hai màu, được vẽ bằng các đường đậm và các đường mảnh. Tam giác có các đỉnh 2, 4 và 6 đậm ở mọi cạnh. Đỉnh nhỏ nhất của nó là 2, và nó có ba đỉnh, nên nó lớn tương đối.
:::

Số bắt đầu $n$ có vai trò quan trọng. Khi $n$ tăng, các bộ ba, rồi về sau các tập có 4, 5, 6 phần tử đều quá ngắn, và cần những tập thuần nhất lớn hơn. Vậy $N$ phải tăng theo $n$, và nhanh hơn so với trong định lý Ramsey hữu hạn, vì cỡ mong muốn tăng lên trong khi ta tìm.

## Vì sao nguyên lý này đúng

::: theorem thm:indp-paris-harrington-true (Nguyên lý này đúng) {lean="none: cần định lý Ramsey vô hạn, mà Mathlib không có"}
Với mọi $k, c \ge 1$ và mọi $m$ và $n$ có một số $N$ với $[n, N] \to_* (m)^k_c$.
:::

::: proof
Cố định $n$, $m$, $k$ và $c$. Ta gọi một phép tô màu các tập con $k$ phần tử của $\{n, \dots, N\}$ với $c$ màu là *xấu* nếu nó không có tập thuần nhất nào lớn tương đối và có ít nhất $m$ phần tử. Giả sử với mỗi $N \ge n$ có một phép tô màu xấu. Kế hoạch: ta dán các phép tô màu xấu lại thành một phép tô màu mọi tập con $k$ phần tử của $\{n, n + 1, \dots\}$, và khi đó @thm:indp-ramsey cho ta một mâu thuẫn.

*Bước 1: các phép thu hẹp.* Cho $f$ là một phép tô màu xấu cho $N$ và cho $n \le N' \le N$. Khi đó thu hẹp của $f$ trên các tập con $k$ phần tử của $\{n, \dots, N'\}$ cũng xấu, vì một tập thuần nhất của thu hẹp là một tập thuần nhất của $f$.

*Bước 2: các phép tô màu giàu.* Ta gọi một phép tô màu xấu $f$ cho $N$ là *giàu* nếu với mỗi $M \ge N$ có một phép tô màu xấu cho $M$ có thu hẹp trên $\{n, \dots, N\}$ là $f$. Ta chỉ ra hai điều.

- Có một phép tô màu giàu cho $N = n$. Chỉ có hữu hạn phép tô màu $f$ cho $n$. Nếu không phép nào trong số đó giàu thì mỗi $f$ xấu có một số $M_f$ sao cho không có mở rộng xấu nào của $f$ cho $M_f$. Theo bước 1, khi đó $f$ cũng không có mở rộng xấu nào cho bất kỳ số nào lớn hơn. Gọi $M$ là số lớn nhất trong các số này. Có một phép tô màu xấu cho $M$, và thu hẹp của nó về $n$ là một trong các phép tô màu $f$. Đây là một mâu thuẫn.
- Mỗi phép tô màu giàu $f$ cho $N$ là thu hẹp của một phép tô màu giàu cho $N + 1$. Phép tô màu $f$ chỉ có hữu hạn mở rộng đến $N + 1$. Nếu không mở rộng nào trong số đó giàu thì lại có một số $M > N$ mà với số ấy không mở rộng nào trong số đó có một mở rộng xấu. Nhưng $f$ giàu và có một mở rộng xấu $h$ cho $M$. Thu hẹp của $h$ về $N + 1$ mở rộng $f$, và $h$ mở rộng thu hẹp ấy. Đây là một mâu thuẫn.

*Bước 3: giới hạn.* Theo bước 2, có các phép tô màu giàu $f_n, f_{n + 1}, f_{n + 2}, \dots$ sao cho $f_N$ là một phép tô màu cho $N$ và mỗi phép tô màu mở rộng phép đứng trước nó. Gộp lại, chúng cho ta một phép tô màu $F$ của mọi tập con $k$ phần tử của $\{n, n + 1, n + 2, \dots\}$, và thu hẹp của $F$ về mỗi $N$ đều xấu.

*Bước 4: một mâu thuẫn.* Theo @thm:indp-ramsey, có một tập vô hạn $H$ thuần nhất đối với $F$. Đặt $a = \min H$, và gọi $H'$ là tập gồm $\max(a, m, 1)$ phần tử đầu tiên của $H$. Khi đó $\min H' = a$, nên $H'$ lớn tương đối, và nó có ít nhất $m$ phần tử. Với $N = \max H'$, tập $H'$ thuần nhất đối với $f_N$. Vậy $f_N$ không xấu.
:::

Bước 2 và bước 3 là lập luận của bổ đề Kőnig. Trong @thm:psc-konig của F2, cây gồm các xâu nhị phân. Ở đây các nút của cây là các phép tô màu xấu, một thu hẹp đứng dưới các mở rộng của nó, và mỗi nút có hữu hạn nút kế tiếp.

Chứng minh này không cho ta biết $N$ lớn đến đâu. Nó giả sử không có $N$ nào và dựng một đối tượng vô hạn. Hai trong số các phương tiện của nó, ở dạng này, nằm ngoài tầm với của $\mathsf{PA}$. Nó nói về một phép tô màu $F$ của một tập vô hạn, và nó dùng định lý Ramsey cho mọi $k$ cùng một lúc. Với định lý Ramsey hữu hạn, ta có thể dùng cùng chứng minh ấy, và ở đó có thể tránh được các tập vô hạn. Ở đây có thể tránh được chúng không?

::: check chk:indp-ramsey

1. Tập nào trong các tập $\{1\}$, $\{2, 3\}$, $\{5, 6, 7, 8\}$ và $\{0\}$ lớn tương đối?
2. Cho $k = 1$, $c = 2$ và $m = 1$. Tìm số $N$ nhỏ nhất với $[2, N] \to_* (1)^1_2$.
3. Trong bước 1 của chứng minh @thm:indp-ramsey, tập $X_{i + 1}$ thuần nhất đối với $f_i$. Vì sao chọn nó thuần nhất đối với $f_0$ thì không đủ?
4. Chứng minh của @thm:indp-paris-harrington-true dùng việc $H$ vô hạn ở chỗ nào?
:::
