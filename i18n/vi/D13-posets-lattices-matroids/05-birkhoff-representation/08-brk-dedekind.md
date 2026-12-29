---
title: "Có bao nhiêu tập dưới?"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/08-brk-dedekind.md
source_hash: "60e467d1"
translator: agent
reviewed_by: ""
---

Theo @thm:brk-birkhoff, việc đếm các dàn phân phối có một tập sắp thứ tự các phần tử bất khả quy đối với hội cho trước là dễ: có đúng một dàn. Việc đếm các phần tử của một dàn $J(P)$ là một chuyện khác. Mục này chặn $\lvert J(P) \rvert$ bằng độ rộng và chiều cao của $P$. Sau đó mục này xét dàn Boole $B_n$ gồm các tập con của một tập có $n$ phần tử; với dàn này, số đếm chính xác chỉ được biết khi $n$ nhỏ.

Nhắc lại rằng $w(P)$ là độ rộng của $P$, và $h(P)$ là chiều cao của nó, tức là số lớn nhất các phần tử của một xích. Theo @thm:dlw-dilworth, $P$ có một phân hoạch thành $w(P)$ xích.

::: proposition prop:brk-dedekind-bounds (Các cận theo độ rộng và chiều cao) {lean="none: planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn với $w = w(P)$ và $h = h(P)$, và cho $C_1, \dots, C_w$ là một phân hoạch thành xích của $P$. Khi đó
$$ 2^w \le \lvert J(P) \rvert \le \prod_{i=1}^{w} \bigl( \lvert C_i \rvert + 1 \bigr) \le (h + 1)^w . $$
Nói riêng, cho $n \ge 0$, đặt $b = \binom{n}{\lfloor n/2 \rfloor}$, và gọi $D(n)$ là số tập dưới của $B_n$. Khi đó $2^b \le D(n) \le (n + 2)^b$.
:::

::: proof
*Cận dưới.* Cho $A$ là một phản xích có $w$ phần tử. Với mỗi tập con $S \subseteq A$, tập ${\downarrow} S$ gồm các phần tử nhỏ hơn hoặc bằng một phần tử nào đó của $S$ là một tập dưới. Vì $A$ là một phản xích, nên một phần tử của $A$ chỉ nằm trong ${\downarrow} S$ khi nó nằm trong $S$. Vậy ${\downarrow} S \cap A = S$, và $2^w$ tập con của $A$ cho $2^w$ tập dưới khác nhau.

*Cận trên.* Cho $D$ là một tập dưới. Với mỗi $i$, tập $D \cap C_i$ là một tập dưới của xích $C_i$, nên nó gồm $k$ phần tử nhỏ nhất của $C_i$, với một $k$ nào đó thỏa mãn $0 \le k \le \lvert C_i \rvert$. Vậy có nhiều nhất $\lvert C_i \rvert + 1$ cách chọn $D \cap C_i$. Vì các xích phủ kín $P$, nên $D$ là hợp của các tập $D \cap C_i$. Vậy $D$ được xác định bởi $w$ tập này, và số tập dưới không vượt quá tích. Mỗi xích có nhiều nhất $h$ phần tử, và điều này cho bất đẳng thức cuối.

*Dàn Boole.* Theo @cor:dlw-sperner, $w(B_n) = b$. Xích $\varnothing \subset \{1\} \subset \{1, 2\} \subset \dots \subset \{1, \dots, n\}$ có $n + 1$ phần tử, và không xích nào có nhiều phần tử hơn, vì kích thước của các tập trong một xích đôi một khác nhau. Vậy $h(B_n) = n + 1$, và ta được các cận.
:::

Với $P = \varnothing$, cả hai cận đều bằng $1$, với $w = 0$ và tích rỗng. Với một phản xích có $w$ phần tử, cả bốn số đều bằng $2^w$.

## Các số Dedekind

Các số $D(n)$ là các *số Dedekind*. Chúng đếm nhiều đối tượng. Ánh xạ $D \mapsto \operatorname{Max}(D)$ là một song ánh từ tập các tập dưới của một tập sắp thứ tự hữu hạn lên tập các phản xích của nó, với ánh xạ ngược $A \mapsto {\downarrow} A$. Vậy $D(n)$ cũng là số phản xích gồm các tập con của một tập có $n$ phần tử. Một hàm $f$ từ tập các tập con của một tập có $n$ phần tử tới $\{0, 1\}$ là *đơn điệu* khi từ $X \subseteq Y$ suy ra $f(X) \le f(Y)$. Các tập $X$ với $f(X) = 0$ lập thành một tập dưới, và mỗi tập dưới đến từ đúng một hàm đơn điệu $f$. Vậy $D(n)$ cũng là số hàm đơn điệu loại này.

Các giá trị nhỏ dễ tìm bằng tay. Dàn $B_0$ có một phần tử, là tập rỗng, và có hai tập dưới. Dàn $B_1$ là một xích có hai phần tử và có ba tập dưới. Dàn $B_2$ là một hình vuông, và sáu tập dưới của nó là $\varnothing$, $\{\varnothing\}$, hai tập $\{\varnothing, \{i\}\}$, tập $\{\varnothing, \{1\}, \{2\}\}$ và toàn bộ $B_2$. Với $n = 3$, số đếm là $20$. Đây là dàn phân phối tự do của @prop:dml-free-distributive, với $18$ phần tử của nó, cùng với một phần tử nhỏ nhất mới và một phần tử lớn nhất mới, như Chương 4 nhận xét sau mệnh đề đó.

Bảng dưới đây so sánh $D(n)$, với $b = \binom{n}{\lfloor n/2 \rfloor}$, với các cận của @prop:brk-dedekind-bounds. Hàm `CountDownSets` của `examples/D13/downsets` tính cột $D(n)$ cho $n \le 5$ bằng phương pháp của @sec:brk-down-sets. Các phép thử của nó kiểm tra các giá trị, độ rộng $b$ và chiều cao $n + 1$ của $B_n$, và các cận cho mọi tập sắp thứ tự có nhiều nhất $6$ phần tử.

| $n$ | $b$ | $2^b$ | $D(n)$ | $(n + 2)^b$ |
| --- | --- | --- | --- | --- |
| $0$ | $1$ | $2$ | $2$ | $2$ |
| $1$ | $1$ | $2$ | $3$ | $3$ |
| $2$ | $2$ | $4$ | $6$ | $16$ |
| $3$ | $3$ | $8$ | $20$ | $125$ |
| $4$ | $6$ | $64$ | $168$ | $46656$ |
| $5$ | $10$ | $1024$ | $7581$ | $282475249$ |

Bảng cho thấy cận trên tăng nhanh hơn $D(n)$ nhiều. Trên thang logarit, cận dưới gần hơn: $\log_2 D(5) \approx 12.9$, so với $b = 10$ và $\log_2 7^{10} \approx 28.1$.

## Các giá trị về sau

Một máy tính chỉ có thể đếm lần lượt từng tập dưới của $B_n$ khi $n$ nhỏ. Vượt quá đó, cần những phương pháp tốt hơn. Bảng 1 của [@vanhirtumetal2023] liệt kê các giá trị đã biết cùng với nguồn của chúng:

- $D(0)$ tới $D(4)$: Dedekind, 1897;
- $D(5) = 7581$: Church, 1940;
- $D(6) = 7828354$: Ward, 1946;
- $D(7) = 2414682040998$: Church, 1965;
- $D(8) = 56130437228687557907788$: Wiedemann, 1991.

Giá trị thứ chín được công bố trong một bản thảo tháng 4 năm 2023 [@vanhirtumetal2023]:
$$ D(9) = 286386577668298411128469151667598498812366 . $$
Phiên bản thứ ba của bản thảo, ngày 18 tháng 4 năm 2023, ghi chú rằng một bản thảo của C. Jäkel, xuất hiện ngày 4 tháng 4 năm 2023, đã tìm được cùng giá trị đó. Công trình được đăng năm 2024 trên một tạp chí [@vanhirtumetal2024], và phần tóm tắt của bài báo cho tổng thời gian tính toán là $47{,}000$ giờ FPGA. Một FPGA là một vi mạch có thể lập trình các mạch của nó cho một nhiệm vụ. Dãy A000372 của OEIS [@oeisa000372], truy cập ngày 29 tháng 12 năm 2026, liệt kê các giá trị từ $D(0)$ tới $D(9)$. Ta không dùng giá trị lớn nào trong số này trong một chứng minh.

Đến đây kết thúc việc nghiên cứu các dàn $J(P)$ vì chính chúng. Chương 6 tính hàm Möbius của một dàn, và các dàn $J(P)$ cho những ví dụ đầu tiên của nó. Phần 3 của @prop:brk-zeta-values và @prop:brk-zeta-order đã cho thấy rằng $\mu(\varnothing, P)$ trong $J(P)$ là giá trị $\Omega(P, -1)$ của đa thức thứ tự.

::: check chk:brk-dedekind

1. Nêu các cận của @prop:brk-dedekind-bounds cho một xích có $h$ phần tử, và so sánh chúng với $\lvert J(P) \rvert$.
2. Cho $P$ là hợp rời của hai xích có $2$ phần tử. Tìm $\lvert J(P) \rvert$ và cả hai cận.
3. Hàm đơn điệu nào từ tập các tập con của một tập có $2$ phần tử tới $\{0, 1\}$ ứng với tập dưới $\{\varnothing, \{1\}\}$?
:::
