---
title: "Bài tập"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/exercises.md
source_hash: "8f1390c4"
translator: agent
reviewed_by: ""
---

::: exercise exr:ldim-four-clubs {level=1}
Bốn người muốn có bốn câu lạc bộ theo luật lẻ: mỗi kích thước là số lẻ, và hai câu lạc bộ bất kỳ có một số chẵn thành viên chung. Tìm mọi danh sách gồm bốn câu lạc bộ. Có bao nhiêu danh sách, nếu thứ tự của các câu lạc bộ không quan trọng?
:::

::: exercise exr:ldim-size-one {level=1}
1. Tại sao họ $\{1\}, \dots, \{n\}$ là một họ lớn nhất theo luật lẻ?
2. Với những $n$ nào, đây là họ lớn nhất duy nhất?
:::

::: exercise exr:ldim-k5-bicliques {level=1}
1. Tìm một phân tích của $K_5$ thành bốn biclique trong đó một thành viên là $K_{2,2}$.
2. Chứng minh rằng mỗi phân tích của $K_5$ thành bốn biclique có ít nhất ba hình sao. Ở đây, hình sao là một biclique có một đỉnh ở một phía.
:::

::: exercise exr:ldim-pair-points {level=1}
Lấy 10 điểm $e_i + e_j$ của @ex:ldim-pairs với $n = 4$.

1. Có bao nhiêu điểm khác ở khoảng cách $\sqrt 2$ từ một điểm cho trước, và bao nhiêu điểm ở khoảng cách 2?
2. Nối hai điểm nếu chúng có khoảng cách 2. Bạn được đồ thị nổi tiếng nào?
3. Bây giờ lấy các điểm $e_i + e_j + e_k$ trong $\mathbb{R}^7$ với bảy đường thẳng $\{i, j, k\}$ của một mặt phẳng Fano. Có những khoảng cách nào?
:::

::: exercise exr:ldim-odd-odd {level=2}
Cho $\mathcal{F}$ là một họ các tập con khác nhau của $[n]$, với $n \ge 1$, sao cho mọi kích thước là số lẻ và mọi giao của hai thành viên có kích thước lẻ. Chứng minh rằng $\lvert \mathcal{F} \rvert \le 2^{\lfloor (n-1)/2 \rfloor}$, và cận này đạt được.

*Gợi ý.* Cho $v_1, \dots, v_m$ là các vectơ liên thuộc trên $\mathbb{F}_2$. Hãy xét các vectơ $v_i + v_1$, rồi thêm $v_1$ vào không gian sinh bởi chúng.
:::

::: exercise exr:ldim-fano {level=2}
1. Các tập $\{i, i + 1, i + 3\}$ với $i = 1, \dots, 7$, trong đó các số được lấy modulo 7 trong $[7]$, là các đường thẳng của một mặt phẳng Fano. Kiểm tra rằng chúng cho dấu bằng trong @thm:ldim-fisher. Tìm $\det(A A^{\mathsf T})$ và $\lvert \det A \rvert$ cho bảng $A$ cỡ $7 \times 7$ của các tập này.
2. Giả sử $n$ tập con khác nhau của $[n]$ có cùng kích thước $k$, và hai tập bất kỳ có đúng $\lambda$ phần tử chung, với $1 \le \lambda < k$. Chứng minh rằng mỗi phần tử của $[n]$ thuộc đúng $k$ tập.
:::

::: exercise exr:ldim-one-distance {level=2}
Chứng minh rằng một tập điểm trong $\mathbb{R}^n$ mà hai điểm khác nhau bất kỳ có cùng một khoảng cách thì có không quá $n + 1$ điểm. Chứng minh rằng số $n + 1$ đạt được.

*Gợi ý.* Tịnh tiến cả tập sao cho một điểm trở thành 0, và tính các tích vô hướng của các điểm còn lại.
:::

::: exercise exr:ldim-lines {level=2}
1. Cho $n \ge 3$ điểm của mặt phẳng, không cùng nằm trên một đường thẳng. Vẽ mọi đường thẳng chứa ít nhất hai điểm trong số đó. Dùng @thm:ldim-fisher để chứng minh rằng có ít nhất $n$ đường thẳng.
2. Với mỗi $n \ge 3$, tìm một tập điểm có đúng $n$ đường thẳng.
3. Bạn đã dùng những tính chất nào của đường thẳng? Phát biểu một định lý về các họ tập con của một tập hữu hạn có cùng chứng minh.
:::

::: exercise exr:ldim-two-sizes {level=2}
Gọi $f(n, k, L)$ là kích thước lớn nhất của một họ các tập con $k$ phần tử của $[n]$ mà giao của hai thành viên bất kỳ có kích thước thuộc $L$.

1. Chứng minh rằng $f(n, 2, \{0, 1\}) = \binom{n}{2}$ với $n \ge 2$, nên @thm:ldim-ray-chaudhuri-wilson cho giá trị chính xác trong trường hợp này.
2. Cho $n \ge k \ge 3$. Chứng minh rằng $f(n, k, \{k - 2, k - 1\}) \ge \binom{n-k+2}{2}$.
3. Tìm $f(n, 3, \{1, 2\})$ với mọi $n \ge 6$.
4. Chứng minh rằng $f(7, 3, \{0, 1\}) = 7$. Định lý cho gì?
:::

::: exercise exr:ldim-sphere {level=2}
1. Cho $X$ là một tập hai khoảng cách trong $\mathbb{R}^n$ có mọi điểm nằm trên cùng một mặt cầu. Chứng minh rằng $\lvert X \rvert \le \frac12 n (n + 3)$.
2. Cho một ví dụ có dấu bằng với $n = 2$.
3. Chứng minh rằng tập của @ex:ldim-pairs nằm trên một mặt cầu. Tập này còn cách cận bao xa?
:::

::: exercise exr:ldim-weak-triangles {level=2}
Cho $n \ge 3$.

1. Chứng minh rằng một đồ thị có $n$ đỉnh là $K_3$-bão hòa yếu đúng khi nó liên thông.
2. Cần bao nhiêu bước để đi từ một cây đến $K_n$, nếu mỗi bước thêm một cạnh?
3. Bây giờ, trong mỗi vòng, hãy thêm mọi cạnh được phép ở đầu vòng đó. Đường đi có $n$ đỉnh cần bao nhiêu vòng?
:::

::: exercise exr:ldim-plane {level=2}
1. Cho $P, Q, R, S$ là các điểm của mặt phẳng sao cho $PQR$ và $QRS$ là hai tam giác đều có cạnh 1 và $P \ne S$. Khoảng cách $PS$ là bao nhiêu? Trong một cách tô bằng 3 màu mà không có hai điểm cùng màu nào ở khoảng cách 1, màu của $P$ và của $S$ như thế nào?
2. Quay hình quanh $P$ sao cho $S$ đi đến một điểm $S'$ ở khoảng cách 1 từ $S$. Suy ra $\chi(\mathbb{R}^2) \ge 4$.
3. Tìm số $n$ nhỏ nhất mà @eq:ldim-chi-prime với $p = 2$ cho một số lớn hơn 4.
:::

::: exercise exr:ldim-cube {level=2 compute=true}
1. Viết một chương trình tìm số lớn nhất các đỉnh của hình lập phương $\{0, 1\}^5$ sao cho chỉ có hai khoảng cách xuất hiện. Đó là hai khoảng cách nào?
2. Mô tả bằng lời một tập có kích thước này, và chứng minh rằng không có tập nào lớn hơn với hai khoảng cách đó.
3. So sánh số của bạn với @thm:ldim-two-distance. Bạn được gì với $\{0, 1\}^4$ và $\{0, 1\}^6$?
:::

::: exercise exr:ldim-lean {level=2 lean=true}
1. Chứng minh trong Lean: $n + 1$ vectơ bất kỳ trong $\mathbb{F}_2^n$ có một họ con khác rỗng với tổng bằng 0. Dùng `LinearIndependent.fintype_card_le_finrank` của Mathlib.
2. Suy ra một phát biểu về các câu lạc bộ: trong $n + 1$ câu lạc bộ của $n$ người, có một số câu lạc bộ, ít nhất là một, sao cho mỗi người thuộc một số chẵn trong các câu lạc bộ đó.
:::

::: exercise exr:ldim-nonuniform {level=3}
Cho $L$ là một tập gồm $s$ số nguyên không âm, và cho $\mathcal{F} = \{A_1, \dots, A_m\}$ là một họ các tập con khác nhau của $[n]$, có kích thước bất kỳ, sao cho $\lvert A_i \cap A_j \rvert \in L$ với mọi $i \ne j$. Bài tập này chứng minh rằng $m \le \sum_{i=0}^{s} \binom{n}{i}$.

1. Sắp thứ tự các tập sao cho $\lvert A_1 \rvert \le \dots \le \lvert A_m \rvert$, và cho $v_i \in \mathbb{R}^n$ là các vectơ liên thuộc. Định nghĩa $f_i(x) = \prod_l (v_i \cdot x - l)$, trong đó $l$ chạy qua các phần tử của $L$ với $l < \lvert A_i \rvert$. Chứng minh rằng $f_i(v_i) \ne 0$, và $f_i(v_j) = 0$ với $j < i$.
2. Chứng minh rằng $f_1, \dots, f_m$ độc lập tuyến tính khi được xem là các hàm trên $\{0, 1\}^n$.
3. Chứng minh rằng mọi $f_i$ nằm trong một không gian các hàm trên $\{0, 1\}^n$ có số chiều không quá $\sum_{i=0}^{s} \binom{n}{i}$. (Trên tập này, $x_i^2 = x_i$.)
4. Chứng minh rằng cận này đạt được với mọi $n \ge s \ge 0$.
:::

::: exercise exr:ldim-raigorodskii {level=3}
Cho $a > b \ge 0$ và $n \ge a + b$. Gọi $V$ là tập gồm mọi vectơ trong $\{-1, 0, 1\}^n$ có đúng $a$ thành phần 1 và $b$ thành phần $-1$. Cho $p$ là một số nguyên tố với $\frac12 (a + 3b) < p \le a + b$.

1. Chứng minh rằng với $x \ne y$ trong $V$, số $x \cdot y$ chỉ đồng dư với $a + b$ modulo $p$ nếu $x \cdot y = a + b - p$. Khi đó khoảng cách giữa $x$ và $y$ là bao nhiêu?
2. Cho $X \subseteq V$ không có hai vectơ nào ở khoảng cách này. Chứng minh rằng $\lvert X \rvert \le D$, trong đó $D$ là số đơn thức $y_1^{c_1} \cdots y_n^{c_n}$ với mọi $c_i \in \{0, 1, 2\}$ và $\sum_i c_i \le p - 1$. Dùng các đa thức trên $\mathbb{F}_p$, như trong @exr:ldim-nonuniform.
3. Chứng minh rằng $D \le q^{-(p-1)} (1 + q + q^2)^n$ với mỗi số thực $q$ thỏa mãn $0 < q < 1$.
4. Lấy $a \approx 0.3 n$, $b \approx 0.06 n$, $p \approx 0.24 n$ và $q = 0.23$. Chứng minh rằng $\chi(\mathbb{R}^n) \ge 1.238^n$ với mọi $n$ lớn.
:::

::: exercise exr:ldim-parts {level=3}
Cho tập nền là hợp rời của các tập hữu hạn $X_1, \dots, X_q$, và cho $a_1, \dots, a_q$ và $b_1, \dots, b_q$ là các số nguyên không âm. Cho $A_i, B_i$ với $i = 1, \dots, m$ là các tập sao cho $\lvert A_i \cap X_k \rvert = a_k$ và $\lvert B_i \cap X_k \rvert = b_k$ với mọi $i$ và $k$. Giả sử $A_i \cap B_i = \emptyset$ với mọi $i$, và $A_i \cap B_j \ne \emptyset$ với mọi $i < j$.

1. Chứng minh rằng $m \le \prod_{k=1}^{q} \binom{a_k + b_k}{a_k}$. (Hãy lập một định thức cho mỗi $X_k$, và nhân chúng với nhau.)
2. Cho $M$ và $N$ là hai phía của $K_{\mu,\nu}$, lần lượt có $\mu$ và $\nu$ đỉnh, và cho $1 \le s \le \mu$ và $1 \le t \le \nu$. Bắt đầu với một đồ thị con $G$ trên mọi đỉnh này. Một bước thêm một cạnh còn thiếu giữa $M$ và $N$ sao cho cạnh này hoàn thành một bản sao của $K_{s,t}$ có $s$ đỉnh trong $M$ và $t$ đỉnh trong $N$. Giả sử các bước như vậy dẫn đến $K_{\mu,\nu}$. Chứng minh rằng $G$ thiếu không quá $(\mu - s + 1)(\nu - t + 1)$ cạnh, và số này đạt được.
:::

::: exercise exr:ldim-odd-cover {level=3}
Cho $n \ge 2$, và cho $(X_1, Y_1), \dots, (X_m, Y_m)$ là các biclique của $K_n$ sao cho mỗi cạnh của $K_n$ thuộc một số lẻ các biclique đó.

1. Tìm hạng của ma trận $J - I$ trên $\mathbb{F}_2$, và chứng minh rằng $m \ge \lfloor n/2 \rfloor$.
2. Kiểm tra rằng bốn biclique sau phủ mỗi cạnh của $K_8$ một số lẻ lần: $\{3,4,5\}$ và $\{6,7,8\}$; $\{1,4,7\}$ và $\{2,5,8\}$; $\{1,3,8\}$ và $\{2,4,6\}$; $\{1,5,6\}$ và $\{2,3,7\}$. Những cạnh nào được phủ ba lần?
3. Chứng minh rằng cận của Phần 1 không đạt được với $n = 3$.
:::

::: exercise exr:ldim-mod-six {level=4 source=grolmusz2000}
@thm:ldim-frankl-wilson sai với môđun 6. Bài đọc có hướng dẫn này xây dựng các họ gồm các tập $k$ phần tử với $k \equiv 0 \pmod 6$ mà không có giao nào của hai thành viên có kích thước chia hết cho 6. Trên một tập nền gồm $h$ phần tử, chúng có hơn $\binom{h}{5}$ thành viên.

1. Chứng minh của @thm:ldim-frankl-wilson hỏng ở đâu với $p = 6$ và $L = \{1, 2, 3, 4, 5\}$?
2. Với $j \ge 0$, chứng minh: $8 \mid j$ đúng khi $\binom j1$, $\binom j2$, $\binom j4$ đều chẵn, và $9 \mid j$ đúng khi $\binom j1$ và $\binom j3$ đều chia hết cho 3.
3. Suy ra rằng có một đa thức $Q$ của 71 biến, có hệ số nguyên và bậc không quá 8, sao cho với $x \in \{0, 1\}^{71}$, giá trị $Q(x)$ chỉ chia hết cho 6 khi $x = 0$.
4. Với $q \ge 2$, gọi $[q]^{71}$ là tập các từ $w$ có 71 chữ cái lấy từ $[q]$. Viết $Q(1 - z_1, \dots, 1 - z_{71})$ thành một tổng các tích của các biến khác nhau $z_i$ với hệ số trong $\{0, \dots, 5\}$, modulo 6. Dùng các số hạng để định nghĩa một tập $S_w$ cho mỗi từ $w$, sao cho $\lvert S_w \cap S_{w'} \rvert$ là giá trị của tổng này, trong đó $z_i = 1$ nếu $w_i = w'_i$ và $z_i = 0$ nếu không.
5. Chứng minh rằng với $q$ lớn, đây là họ mà ta muốn. Sau đó, đọc trong nguồn cách chọn số biến để được các họ còn lớn hơn.
:::

## Cùng trao đổi

1. Giải thích cho một người bạn tại sao 100 người có thể có không quá 100 câu lạc bộ theo luật lẻ, mà không dùng các từ vectơ và số chiều. Bạn đi được bao xa?
2. Luật lẻ và luật chẵn chỉ khác nhau một từ. Bước nào trong chứng minh của @thm:ldim-oddtown hỏng với luật chẵn, và điều gì thay thế bước đó?
3. Một tập nằm trong $\mathbb{R}^{1325}$ cần nhiều hơn 1326 phần có đường kính nhỏ hơn. Điều này nói gì về hình dung của bạn về không gian? Những tính chất nào của mặt phẳng mà bạn vẫn tin là đúng khi số chiều lớn?
4. Dự án nhỏ: chọn một luật về các kích thước và các giao modulo 3. Tìm các họ lớn nhất với $n \le 6$ bằng một chương trình, đoán một công thức, và tìm một chứng minh dùng các vectơ trên $\mathbb{F}_3$.
