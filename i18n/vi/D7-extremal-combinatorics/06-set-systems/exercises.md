---
title: "Bài tập"
source: content/D7-extremal-combinatorics/06-set-systems/exercises.md
source_hash: "590afbbf"
translator: agent
reviewed_by: ""
---

::: exercise exr:sset-two-sizes {level=1}
Xét các họ Sperner gồm các tập con của $[4]$ mà các thành viên có đúng hai kích thước khác nhau. Chứng minh rằng số thành viên lớn nhất là 4. Số này đạt được với những cặp kích thước nào?
:::

::: exercise exr:sset-chains-by-hand {level=1}
1. Tập $\mathcal{P}([3])$ có bao nhiêu phân tích thành xích đối xứng? Hãy liệt kê chúng.
2. Với $n = 5$, một phân tích thành xích đối xứng có bao nhiêu xích ứng với mỗi độ dài? Kiểm tra rằng tổng các độ dài là 32.
3. Dùng @eq:sset-two-chains để tìm xích với $n = 5$ bắt đầu từ $\{5\}$.
:::

::: exercise exr:sset-ten-triples {level=1}
1. Viết mười bộ ba đầu tiên theo thứ tự colex mà không nhìn vào bài. Chúng cho những số nào khi viết ở hệ nhị phân?
2. Nếu $\{1, 2, 3\}$ có vị trí 1 thì $\{2, 4, 7\}$ có vị trí nào trong các bộ ba?
3. Bộ ba nào có vị trí 50?
:::

::: exercise exr:sset-cascade-hundred {level=1}
Viết biểu diễn thác của 100 với $k = 4$. Bóng nhỏ nhất của 100 tập có 4 phần tử có kích thước bao nhiêu? Tập 4 phần tử nào có vị trí 101 trong thứ tự colex?
:::

::: exercise exr:sset-lym-equality {level=2}
Cho $\mathcal{F}$ là một họ Sperner gồm các tập con của $[n]$ sao cho @eq:sset-lym là đẳng thức. Chứng minh rằng $\mathcal{F}$ là trọn một tầng $\binom{[n]}{k}$.

*Gợi ý.* Gọi $k$ là kích thước lớn nhất của một thành viên. Dùng lập luận đổi phần tử trong chứng minh của @thm:sset-sperner cho các kích thước $k$ và $k - 1$.
:::

::: exercise exr:sset-divisors {level=2}
Một tập các ước của một số nguyên dương $N$ là *tự do* nếu không thành viên nào là ước của một thành viên khác.

1. Cho $N$ là tích của $n$ số nguyên tố khác nhau. Kích thước lớn nhất của một tập tự do là bao nhiêu?
2. Cho $N = 360 = 2^3 \cdot 3^2 \cdot 5$. Chia 24 ước của $N$ thành 6 xích, trong đó mỗi số là ước của số kế tiếp. Suy ra kích thước lớn nhất của một tập tự do, và tìm một tập như vậy.
:::

::: exercise exr:sset-half {level=2}
Cho $k \ge 1$ và $n = 2k$. Chứng minh rằng có đúng $2^{\binom{2k-1}{k-1}}$ họ giao nhau gồm các tập $k$ phần tử trong $[2k]$ có kích thước lớn nhất $\binom{2k-1}{k-1}$. Trong số đó có bao nhiêu hình sao? So sánh đáp số của bạn với bảng trong @sec:sset-computing.
:::

::: exercise exr:sset-any-size {level=2}
Cho $\mathcal{F}$ là một họ giao nhau gồm các tập con của $[n]$, với kích thước tùy ý, trong đó $n \ge 1$.

1. Chứng minh rằng $\lvert \mathcal{F} \rvert \le 2^{n-1}$.
2. Giả sử không thể thêm một tập con nào khác của $[n]$ vào $\mathcal{F}$. Chứng minh rằng $\lvert \mathcal{F} \rvert = 2^{n-1}$.
3. Vì sao mệnh đề của phần 2 sai đối với các họ gồm các tập $k$ phần tử? Dùng $n = 5$ và $k = 2$.
:::

::: exercise exr:sset-two-families {level=2}
Cho $\mathcal{A}$ và $\mathcal{B}$ là hai họ các tập con của $[n]$ sao cho $A \cap B \ne \emptyset$ với mọi $A \in \mathcal{A}$ và $B \in \mathcal{B}$.

1. Chứng minh rằng $\lvert \mathcal{A} \rvert + \lvert \mathcal{B} \rvert \le 2^n$, và suy ra $\lvert \mathcal{A} \rvert \cdot \lvert \mathcal{B} \rvert \le 4^{n-1}$.
2. Bây giờ cho mọi thành viên của cả hai họ có kích thước $k$, với $n \ge 2k$ và $k \ge 1$. Chứng minh rằng họ nhỏ hơn trong hai họ có không quá $\binom{n-1}{k-1}$ thành viên.

*Gợi ý cho phần 2.* Làm theo chứng minh thứ hai của @thm:sset-ekr ở cuối @sec:sset-kruskal-katona.
:::

::: exercise exr:sset-seven-pairs {level=2}
Cho $k = 2$. Một họ các cặp là một đồ thị, và bóng của họ này là tập các đỉnh có ít nhất một cạnh.

1. Bóng nhỏ nhất của 7 cặp có kích thước bao nhiêu? So sánh nó với $\partial_2(7)$.
2. Có bao nhiêu đồ thị có 7 cạnh đạt được giá trị này, sai khác một đẳng cấu?
3. Một đồ thị có 7 cạnh có nhiều nhất bao nhiêu tam giác? Dùng @thm:sset-kruskal-katona cho các bộ ba.
:::

::: exercise exr:sset-cube-equality {level=2}
Cho $\mathcal{A}$ là một tập khác rỗng các đỉnh của hình lập phương $n$ chiều sao cho @eq:sset-edges là đẳng thức. Chứng minh rằng $\mathcal{A}$ là tập đỉnh của một hình lập phương con: có các tập $B \subseteq C \subseteq [n]$ với $\mathcal{A} = \{A : B \subseteq A \subseteq C\}$.

*Gợi ý.* Với những $b$ nào thì $g(b) = 0$ trong @eq:sset-entropy? Làm điều này cho từng hướng trong $n$ hướng của hình lập phương.
:::

::: exercise exr:sset-shatters-nothing {level=2}
1. Những họ nào gồm các tập con của $[n]$ không tách hoàn toàn tập một phần tử nào?
2. Lấy $n$ điểm khác nhau trên một đường thẳng. Bạn có thể cắt ra bao nhiêu tập con khác nhau của các điểm này bằng một khoảng đóng, nếu tính cả tập rỗng? Chứng minh rằng không có tập 3 điểm nào bị tách hoàn toàn, và so sánh con số tìm được với @eq:sset-sauer.
:::

::: exercise exr:sset-no-long-chain {level=3}
Cho $1 \le k \le n + 1$. Cho $\mathcal{F}$ là một họ các tập con của $[n]$ không chứa $k + 1$ tập $F_0 \subset F_1 \subset \dots \subset F_k$ nào đôi một khác nhau.

1. Chứng minh rằng $\sum_{F \in \mathcal{F}} \binom{n}{\lvert F \rvert}^{-1} \le k$.
2. Suy ra rằng $\lvert \mathcal{F} \rvert$ không quá tổng của $k$ hệ số nhị thức lớn nhất trong các số $\binom{n}{i}$ với $0 \le i \le n$, và đây là cận tốt nhất có thể.
3. Cho $x_1, \dots, x_n \ge 1$ là các số thực. Xét các tổng $\sum_{i \in S} x_i$, được đếm riêng cho mỗi $S \subseteq [n]$. Chứng minh rằng số các tổng nằm trong một khoảng nửa mở $[a, a + k)$ không quá con số trong phần 2.
:::

::: exercise exr:sset-lovasz-steps {level=3}
Cho $1 \le j \le k$. Với một họ $\mathcal{F}$ các tập $k$ phần tử, gọi $\partial^j \mathcal{F}$ là họ tất cả các tập $(k-j)$ phần tử nằm trong một thành viên của $\mathcal{F}$.

1. Cho $\lvert \mathcal{F} \rvert = \binom{x}{k}$ với một số thực $x \ge k$. Chứng minh rằng $\lvert \partial^j \mathcal{F} \rvert \ge \binom{x}{k-j}$.
2. Cho $G$ là một đồ thị có $\binom{x}{2}$ cạnh, trong đó $x \ge 2$ là số thực. Chứng minh rằng $G$ có không quá $\binom{x}{r}$ đồ thị con đầy đủ có $r$ đỉnh, với mỗi $r$ thỏa mãn $2 \le r \le x$.
3. Một đồ thị có 100 cạnh. Phần 2 cho điều gì về số tam giác? Còn @thm:sset-kruskal-katona cho điều gì?
:::

::: exercise exr:sset-ekr-ratio {level=3}
Cho $k \ge 1$ và $n \ge 2k$. *Đồ thị Kneser* có các đỉnh là các tập $k$ phần tử trong $[n]$, và hai đỉnh được nối với nhau nếu hai tập đó rời nhau. Các trị riêng của nó là
$$ (-1)^j \binom{n-k-j}{k-j} \quad \text{với } j = 0, 1, \dots, k . $$
Bạn có thể dùng điều này mà không cần chứng minh.

1. Trị riêng nào nhỏ nhất?
2. Suy ra cận @eq:sset-ekr từ [[ratio-bound|cận tỉ số]] (@thm:gmx-ratio-bound).
3. Cho $a_1, \dots, a_n$ là các số thực có tổng bằng 0. Chứng minh rằng $f(S) = \sum_{x \in S} a_x$ là một vectơ riêng ứng với $j = 1$, nếu các số $a_x$ không cùng bằng 0.
:::

::: exercise exr:sset-complexes {level=3}
Một *phức đơn hình* trên $[n]$ là một tập dưới $\mathcal{K}$ gồm các tập con của $[n]$ và chứa $\emptyset$. Gọi $f_i$ là số thành viên có $i$ phần tử của nó.

1. Cho $f_0 = 1$ và cho $f_1, \dots, f_r$ là các số nguyên dương. Xét các phức đơn hình có những số này và không có thành viên nào có kích thước lớn hơn $r$. Chứng minh rằng một phức như vậy tồn tại với một $n$ nào đó khi và chỉ khi $\partial_{i+1}(f_{i+1}) \le f_i$ với $1 \le i < r$.
2. Có phức đơn hình nào với 5 điểm, 9 cạnh, 7 tam giác và 2 thành viên có kích thước 4 không? Còn với 5 điểm, 9 cạnh và 8 tam giác thì sao?
:::

::: exercise exr:sset-kk-equality {level=4 source=mors1985}
Cho $k \ge 2$ và cho $m \ge 1$ có biểu diễn thác @eq:sset-cascade. Một họ gồm $m$ tập có kích thước $k$ là *cực trị* nếu bóng của họ này có $\partial_k(m)$ thành viên. Ta nói $m$ là *cứng* đối với $k$ nếu tất cả các họ cực trị bằng nhau khi không phân biệt tên của các phần tử. M. Mörs đã tìm được tất cả các số cứng [@mors1985]. Bài tập này cho một phần của đáp án.

1. Chứng minh rằng $m = \binom{a}{k}$ là cứng với mọi số nguyên $a \ge k$.
2. Chứng minh rằng $m = \binom{a}{k} - 1$ là cứng với mọi số nguyên $a > k$.
3. Cho $s = 1$ trong biểu diễn thác của $m$, và đặt $q = a_2 - a_1$. Chứng minh rằng bóng của $m + q$ tập đầu tiên có cùng kích thước với bóng của $m$ tập đầu tiên.
4. Cho $s = 1$, và giả sử $m$ không có dạng trong phần 2. Chứng minh rằng $m$ không cứng.
:::

::: exercise exr:sset-count-families {level=2 compute=true}
1. Viết một chương trình tìm tất cả các họ giao nhau có kích thước lớn nhất gồm các bộ ba trong $[6]$. Có bao nhiêu họ như vậy?
2. Hãy nhóm chúng theo tên của các phần tử: hai họ cùng loại nếu có một hoán vị của $[6]$ biến họ này thành họ kia. Có bao nhiêu loại? Mô tả hai loại có số họ nhỏ nhất.
3. Có một loại trong đó mỗi phần tử nằm trong đúng 5 bộ ba. Có bao nhiêu họ thuộc loại này?
:::

::: exercise exr:sset-lean-sperner {level=2 lean=true}
Mathlib có định lý Sperner dưới tên `IsAntichain.sperner`, cho một tập hữu hạn các tập hữu hạn trên một kiểu hữu hạn.

1. Chứng minh trong Lean rằng một họ Sperner gồm các tập con của một tập có 4 phần tử có không quá 6 thành viên.
2. Chứng minh trong Lean rằng số 6 đạt được.
:::

## Cùng trao đổi

1. Giải thích cho một người bạn vì sao chỉ có thể chọn không quá 6 tập con của $\{1, 2, 3, 4\}$ mà không có quan hệ bao hàm nào giữa chúng. Chỉ dùng 24 thứ tự của bốn phần tử.
2. Đường tròn Katona, các xích của Lubell và các phép dịch đều chứng minh một cận cho một họ. Phương pháp nào trong số này còn cho biết những họ nào là lớn nhất? Bạn cần thêm gì trong mỗi trường hợp?
3. Một phép dịch có thể làm mất thông tin: họ $123, 145, 246$ trở thành một phần của một hình sao. Hãy nêu một tính chất của một họ mà mọi phép dịch đều bảo toàn, và một tính chất mà một phép dịch có thể phá hủy.
4. Dự án nhỏ: chọn $m$ bộ ba ngẫu nhiên trong $[8]$ với $m = 10, 20, 30, 40$, và so sánh kích thước của bóng với $\partial_3(m)$. Sau đó áp dụng lần lượt các phép dịch và vẽ kích thước của bóng sau mỗi bước.
