---
title: Bài tập
source: content/D2-combinatorics/07-symbolic-method/exercises.md
source_hash: "fa2703fd"
translator: agent
reviewed_by: ""
---

::: exercise exr:smb-words-compositions {level=1}
1. Chứng minh rằng các hợp thành của $n$ với mọi phần ít nhất 3 có chuỗi $(1 - x)/(1 - x - x^3)$, và đếm chúng với $n \le 10$.
2. Có bao nhiêu hợp thành của 10 có đúng 4 phần?
3. Mô tả các từ trên $\{a, b, c\}$ không bắt đầu bằng $a$ bằng các phép dựng, và tìm chuỗi của chúng.
:::

::: exercise exr:smb-motzkin-first {level=1}
1. Vẽ bốn đường Motzkin độ dài 3.
2. Tính $M_6$ bằng tổng trong @eq:smb-motzkin.
3. Vẽ các cây một-hai ngôi có 4 đỉnh, và kiểm tra rằng có $M_3$ cây như vậy.
:::

::: exercise exr:smb-parts-one-two {level=1 lean=true}
Gọi $a_{n,k}$ là số hợp thành của $n$ với các phần trong $\{1, 2\}$ và đúng $k$ phần bằng 2.

1. Chứng minh rằng $\sum_{n,k} a_{n,k} x^n u^k = 1/(1 - x - u x^2)$.
2. Chứng minh rằng $a_{n,k} = \binom{n-k}{k}$, và suy ra $F_{n+1} = \sum_{k} \binom{n-k}{k}$.
:::

::: lean exr:smb-parts-one-two
:::

::: exercise exr:smb-odd-parts {level=2 lean=true}
1. Chứng minh rằng các hệ số của $(1 - x^2)/(1 - x - x^2)$ là các số Fibonacci $F_n$ với $n \ge 1$, nên $n$ có $F_n$ hợp thành thành các phần lẻ.
2. Liệt kê các hợp thành của 5 thành các phần lẻ.
3. Tìm một song ánh giữa các hợp thành của $n$ thành các phần lẻ và các hợp thành của $n - 1$ thành các phần 1 và 2, với $n \ge 1$.
:::

::: exercise exr:smb-degree-023 {level=2 compute=true}
Gọi $t_n$ là số cây phẳng có $n$ đỉnh trong đó mỗi đỉnh có 0, 2 hoặc 3 con.

1. Chứng minh rằng $T(x) = x \bigl( 1 + T(x)^2 + T(x)^3 \bigr)$.
2. Tính $t_n$ với $n \le 9$ bằng cách so sánh các hệ số.
3. Vẽ các cây có 6 đỉnh.
:::

::: exercise exr:smb-narayana-bgf {level=2}
1. Chứng minh @eq:smb-narayana-bgf cho các cây phẳng với $x$ cho các đỉnh và $u$ cho các lá.
2. Tính các hệ số của $x^4$ và $x^5$ của $P(x, u)$ bằng cách lặp phương trình, và so sánh với @eq:smb-narayana.
:::

::: exercise exr:smb-mean-leaves {level=2}
1. Dùng tính đối xứng của @eq:smb-narayana để chứng minh rằng một cây phẳng ngẫu nhiên có $n \ge 1$ cạnh có trung bình $(n + 1)/2$ lá.
2. Chứng minh điều đó bằng @thm:smb-mean-variance. Lấy đạo hàm @eq:smb-narayana-bgf theo $u$ tại $u = 1$, và dùng $P = x/(1 - P)$ và $P = (1 - \sqrt{1 - 4x})/2$.
:::

::: exercise exr:smb-distinct-pset {level=2 compute=true}
1. Mô tả các phân hoạch của $n$ thành các phần lẻ phân biệt bằng phép dựng tập con, và viết chuỗi của chúng.
2. Đếm chúng với $n \le 15$.
3. So sánh với các phân hoạch tự liên hợp của @exr:ptid-self-conjugate.
:::

::: exercise exr:smb-necklace-prime {level=2 lean=true}
Cho $p$ là một số nguyên tố và $q \ge 1$.

1. Dùng @eq:smb-cycle để chứng minh rằng có $(q^p - q)/p + q$ vòng cổ độ dài $p$ với các hạt có $q$ màu.
2. Suy ra định lý nhỏ Fermat $q^p \equiv q \pmod p$.
3. Chứng minh số đếm của phần 1 mà không dùng chuỗi. Những từ độ dài $p$ nào bằng một phép quay khác của chính nó?
:::

::: exercise exr:smb-cyclic-compositions {level=2 compute=true}
Một hợp thành vòng của $n$ là một hợp thành sai khác phép quay các phần của nó, nên $2 + 1 + 1$, $1 + 2 + 1$ và $1 + 1 + 2$ là như nhau.

1. Chứng minh rằng số hợp thành vòng của $n \ge 1$ là $\frac{1}{n} \sum_{d \mid n} \varphi(d) \bigl( 2^{n/d} - 1 \bigr)$.
2. Liệt kê các hợp thành vòng của 4 và 5, và tính số đếm với $n \le 10$.
:::

::: exercise exr:smb-powerset-proof {level=3}
Chứng minh @thm:smb-powerset theo cùng cách như @thm:smb-multiset. Dùng $\log(1 + y) = \sum_{k \ge 1} (-1)^{k-1} y^k/k$, suy ra từ @lem:smb-exp-log.
:::

::: exercise exr:smb-parts-variance {level=3}
1. Dùng @eq:smb-composition-bgf và @thm:smb-mean-variance để chứng minh rằng số phần của một hợp thành ngẫu nhiên của $n \ge 2$ có phương sai $(n - 1)/4$.
2. Giải thích trung bình và phương sai mà không dùng chuỗi, bằng $n - 1$ khe của @fig:smb-compositions.
:::

::: exercise exr:smb-schroeder-paths {level=3 compute=true}
1. Chứng minh rằng các đường đi trên lưới từ $(0, 0)$ đến $(n, n)$ với các bước $(1, 0)$, $(0, 1)$ và $(1, 1)$ không bao giờ đi lên trên đường thẳng $y = x$ có $r_n$ đường.
2. Chứng minh rằng $r_n = \sum_{k=0}^{n} \binom{n+k}{2k} C_k$, trong đó $k$ là số bước lên của một đường Schröder lớn. Kiểm tra các số đếm của @fig:smb-schroeder.
3. Tính $r_n$ với $n \le 8$ bằng hệ thức truy hồi của @sec:smb-recursive và bằng phần 2.
:::

::: exercise exr:smb-otter-small {level=3 compute=true}
1. Dùng @eq:smb-otter với $h_1, \dots, h_7$ để tính $f_6$ và $f_7$.
2. Vẽ sáu cây tự do có 6 đỉnh.
3. Chạy `FreeTrees` của `examples/D2/symbolic` đến $n = 20$, và so sánh với các ankan của @fig:smb-alkanes: vì sao số ankan ít hơn số cây tự do?
:::

::: exercise exr:smb-motzkin-paper {level=4 source=motzkin1948}
Đọc [@motzkin1948], và liệt kê các bài toán đếm trong đó. Số $M_n$ cũng đếm các cách nối một số trong $n$ điểm trên một đường tròn bằng các dây cung không cắt nhau, với mỗi điểm nằm trên nhiều nhất một dây cung. Chứng minh điều này bằng một phân tích theo dây cung đầu tiên, và cho một song ánh với các đường Motzkin độ dài $n$.
:::

::: exercise exr:smb-cayley-trees {level=4 source=cayley1857}
Đọc [@cayley1857]. Cayley đếm các cây theo số nhánh của chúng, tức là số cạnh. Viết tích của ông theo ký hiệu của @thm:smb-rooted-trees, giải thích sự dịch chỉ số, và so sánh các giá trị của ông với các giá trị của @sec:smb-trees.
:::

::: exercise exr:smb-otter {level=4 source=otter1948}
Đọc [@otter1948]. Phát biểu định lý đặc trưng không tương tự (dissimilarity characteristic theorem), liên hệ các loại đỉnh, các loại cạnh và các cạnh đối xứng của một cây. Kiểm tra nó cho ba cây tự do có 5 đỉnh. Rồi giải thích vì sao tổng của định lý trên mọi cây tự do cho @eq:smb-otter.
:::

::: exercise exr:smb-flajolet {level=4 source=flajolet2009}
Đọc Chương I của [@flajolet2009]. Nó thêm hai phép dựng vào các phép dựng của chương này: phép trỏ (pointing), đánh dấu một nguyên tử của một đối tượng, và phép thế. Tìm phép toán trên chuỗi của mỗi phép dựng. Dùng phép trỏ để đếm các cây phẳng có $n$ đỉnh và một đỉnh được đánh dấu, và kiểm tra đáp số với $n = 3$.
:::
