---
title: "Lời giải"
source: content/D12-algorithms/02-sorting-selection/solutions.md
source_hash: "bdaf580a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:srt-problem
1. Có 8 nghịch thế: $(3, 1)$ hai lần, $(3, 2)$, $(4, 1)$, $(4, 2)$, $(5, 2)$, $(9, 2)$ và $(9, 6)$. Hai khóa 1 không tạo thành nghịch thế, vì chúng bằng nhau.
2. Một thuật toán sắp xếp ổn định cho $(1, b), (1, d), (2, a), (2, c)$. Một thuật toán sắp xếp không ổn định cũng có thể đặt $(1, d)$ trước $(1, b)$ hoặc $(2, c)$ trước $(2, a)$, nên cả bốn thứ tự có các khóa $1, 1, 2, 2$ đều có thể xảy ra.
3. Đúng $\binom{n}{2} = n(n-1)/2$. Mỗi cặp vị trí bị sai thứ tự trong đúng một trong hai dãy.
:::

::: answer chk:srt-heapsort
1. Có. Các nút cha là các vị trí từ 0 đến 3, và $9 \ge 7, 8$, $7 \ge 3, 7$, $8 \ge 8, 1$ và $3 \ge 2$. Các khóa bằng nhau không vi phạm quy tắc.
2. Phép sàng xuống tại vị trí 2 đổi chỗ 4 và 8, với 1 phép so sánh. Phép sàng xuống tại vị trí 1 thực hiện 2 phép so sánh và không đổi chỗ. Phép sàng xuống tại gốc đổi chỗ 2 với 9 rồi với 7, với 4 phép so sánh. Đống là $9, 7, 8, 2, 5, 4$, sau 7 phép so sánh.
3. Chỉ tại một lá, tức là tại một vị trí $i \ge \lfloor n/2 \rfloor$. Một khóa có con thì lớn hơn con đó.
:::

::: answer chk:srt-quicksort
1. Các khóa không vượt quá 5 được chuyển lên đầu theo thứ tự của chúng: $4, 1, 3, 2, 5, 7, 6, 8$, với $q = 4$.
2. Với $n = 2$: $2 \cdot 3 \cdot \frac32 - 8 = 1$, và luôn có đúng một phép so sánh. Với $n = 3$: $2 \cdot 4 \cdot \frac{11}{6} - 12 = \frac83$. Phép phân hoạch đầu tiên thực hiện 2 phép so sánh. Với xác suất $\frac23$, phần tử chốt là khóa nhỏ nhất hoặc lớn nhất, và có thêm một phép so sánh nữa. Vậy giá trị trung bình là $2 + \frac23 = \frac83$.
3. $2/n$, theo công thức $2/(j - i + 1)$ với $i = 1$ và $j = n$. Chúng chỉ được so sánh khi một trong hai là phần tử chốt đầu tiên trong cả $n$ khóa.
:::

::: answer chk:srt-lower-bound
1. $6! = 720$ và $2^9 = 512 < 720 \le 1024 = 2^{10}$, nên đáp số là 10. $7! = 5040$ và $2^{12} = 4096 < 5040 \le 8192$, nên đáp số là 13.
2. Các độ sâu $2, 2, 2, 3, 3$ cho tổng 12, và không cây nào có 5 lá làm tốt hơn. Số này lớn hơn $5 \log_2 5 \approx 11.61$, vì 5 không phải là lũy thừa của 2.
3. Đối thủ trả lời như thể $a_1 < b_1 < a_2 < b_2$. Vậy phương pháp phải so sánh $a_1$ với $b_1$, $b_1$ với $a_2$, và $a_2$ với $b_2$, tức là $2n - 1 = 3$ phép so sánh.
:::

::: answer chk:srt-linear
1. Số lần xuất hiện của các khóa 0, 1, 2 và 3 là 2, 1, 3 và 1. Sau dòng 3, $c_0, \dots, c_4 = 0, 2, 3, 6, 7$. Đầu ra là $0, 0, 1, 2, 2, 2, 3$.
2. Sau lượt theo chữ số cuối: $40, 12, 42, 47, 17$. Sau lượt theo chữ số đầu: $12, 17, 40, 42, 47$.
3. Lấy 12 và 11. Lượt đầu tiên cho $11, 12$. Cả hai khóa có chữ số đầu là 1, và một lượt thứ hai không ổn định có thể trả về $12, 11$.
:::

::: answer chk:srt-selection
1. Nó so sánh $3 : 8$, rồi $1 : 9$, $1 : 3$ và $9 : 8$, rồi $4 : 7$, $4 : 1$ và $7 : 9$. Giá trị nhỏ nhất là 1 và giá trị lớn nhất là 9, sau $7 = \lceil 18/2 \rceil - 2$ phép so sánh.
2. Với phần tử chốt 3, mảng trở thành $1, 2, 3, 5, 4$ và $m = 3 > k$, nên việc tìm kiếm tiếp tục với $1, 2$. Với phần tử chốt 2, $m = 2 = k$, và đáp số là 2. Nó thực hiện $4 + 1 = 5$ phép so sánh.
3. Có 5 nhóm, và 3 trong số đó có trung vị không vượt quá $x$. Mỗi nhóm này có 3 khóa không vượt quá $x$, vậy có 9 khóa, trong đó có $x$. Chứng minh bỏ qua hai nhóm để tính đến các nhóm ngắn, và chỉ cho 3.
:::

## Bài tập

::: solution exr:srt-heapsort-hand
Phép dựng cho $25, 14, 21, 7, 9, 18, 3, 6, 2$ với 14 phép so sánh. Các lần lấy ra cho các đống $21, 14, 18, 7, 9, 2, 3, 6$, rồi $18, 14, 6, 7, 9, 2, 3$, rồi $14, 9, 6, 7, 3, 2$, rồi $9, 7, 6, 2, 3$, rồi $7, 3, 6, 2$, rồi $6, 3, 2$, rồi $3, 2$ và $2$, với $4, 4, 4, 4, 3, 2, 1, 0$ phép so sánh. Tổng cộng là 36.
:::

::: solution exr:srt-partition-hand
Phép phân hoạch quanh 10 cho $7, 4, 2, 9, 10, 13, 11, 15$ với $q = 4$ và 7 phép so sánh. Phần trái $7, 4, 2, 9$ cần 3, rồi 2 cho $7, 4, 2$, rồi 1 cho $4, 7$. Phần phải $13, 11, 15$ cần 2, rồi 1 cho $13, 11$. Tổng cộng là $7 + 3 + 2 + 1 + 2 + 1 = 16$.
:::

::: solution exr:srt-count-inversions
Các nghịch thế là $(4, 2)$, $(4, 1)$, $(7, 2)$, $(7, 1)$, $(7, 5)$, $(2, 1)$, $(9, 1)$ và $(9, 5)$, vậy có 8. Sắp xếp chèn dịch 2 qua 4 và 7, rồi dịch 1 qua bốn khóa, rồi dịch 5 qua 7 và 9, vậy có $2 + 4 + 2 = 8$ lần dịch. Với một hoán vị $\pi$, cặp $(i, j)$ với $i < j$ và $\pi(i) > \pi(j)$ là một nghịch thế khi và chỉ khi $(\pi(j), \pi(i))$ là một nghịch thế của $\pi^{-1}$. Đây là một song ánh.
:::

::: solution exr:srt-stability
Sắp xếp chèn ổn định, vì nó chỉ dịch một bản ghi qua các khóa lớn hơn. Sắp xếp trộn ổn định khi nó lấy bản ghi của danh sách trái khi hai khóa bằng nhau. Sắp xếp đếm ổn định theo @sec:srt-linear. Sắp xếp vun đống thì không: trên $1_a, 1_b$ đống giữ nguyên, và phép đổi chỗ đầu tiên cho $1_b, 1_a$. Sắp xếp nhanh với phần tử chốt cuối thì không: trên $2_a, 2_b, 1$ nó trả về $1, 2_b, 2_a$.
:::

::: solution exr:srt-inversions-repeated
Với $i < j$, biến cố $a_i > a_j$ có xác suất $\frac12 (1 - \frac1k)$, vì $a_i = a_j$ có xác suất $\frac1k$ và hai biến cố còn lại có cùng xác suất. Tính tuyến tính trên $\binom n2$ cặp cho $\binom n2 \cdot \frac{k-1}{2k} = \frac{n(n-1)(k-1)}{4k}$.
:::

::: solution exr:srt-heap-size
Các mức $0, \dots, h - 1$ đầy, với $2^h - 1$ khóa, và mức $h$ có từ 1 đến $2^h$ khóa. Vậy $2^h \le n \le 2^{h+1} - 1$, tức là $h \le \log_2 n < h + 1$.
:::

::: solution exr:srt-sorted-input
1. Phần tử chốt là khóa lớn nhất, nên các phần có $n - 1$ và 0 khóa, và số phép so sánh là $(n-1) + (n-2) + \dots + 1$.
2. Mọi khóa đều thỏa phép kiểm tra $a_j \le x$, nên $q = hi$ và cùng một cách chia xảy ra ở mỗi mức. Một phép phân hoạch ba phần, như trong @alg:amz-dutch-flag, đặt mọi khóa bằng phần tử chốt vào giữa và kết thúc sau một lượt.
3. Chứng minh của @thm:srt-quicksort-expected chỉ dùng hạng của các phần tử chốt, và các hạng này phân phối đều bất kể đầu vào là gì.
:::

::: solution exr:srt-min-max
Với $n$ chẵn: 1 phép so sánh cho cặp đầu tiên và 3 cho mỗi cặp trong $(n - 2)/2$ cặp còn lại, vậy là $3n/2 - 2$. Với $n$ lẻ: khóa đầu tiên khởi tạo cả hai giá trị, và 3 phép so sánh cho mỗi cặp trong $(n-1)/2$ cặp, vậy là $(3n - 3)/2 = \lceil 3n/2 \rceil - 2$.
:::

::: solution exr:srt-groups
Với các nhóm ba phần tử, có ít nhất $2(\lceil m/2 \rceil - 2) \ge n/3 - 4$ khóa ở mỗi phía của $x$, nên mỗi phần có nhiều nhất $2n/3 + 4$ khóa. Khi đó $c(n/3 + 1) + c(2n/3 + 4) + an = cn + 5c + an > cn$, và phép quy nạp thất bại, vì $\frac13 + \frac23 = 1$. Với các nhóm bảy phần tử, có ít nhất $4(\lceil m/2 \rceil - 2) \ge 2n/7 - 8$ khóa ở mỗi phía, nên mỗi phần có nhiều nhất $5n/7 + 8$ khóa. Khi đó $c(n/7 + 1) + c(5n/7 + 8) + an = cn - (c(n/7 - 9) - an)$, và $n/7 - 9 \ge n/14$ với $n \ge 126$. Vậy $c \ge 14a$ là đủ.
:::

::: solution exr:srt-quicksort-recurrence
Phần tử chốt có hạng $q$ với xác suất $1/n$, và các phần có $q - 1$ và $n - q$ khóa. Vậy $C(n) = n - 1 + \frac1n \sum_{q=1}^n (C(q-1) + C(n-q))$, và mỗi $C(k)$ xuất hiện hai lần. Khi đó $nC(n) - (n-1)C(n-1) = 2(n-1) + 2C(n-1)$, nên
$$
\frac{C(n)}{n+1} = \frac{C(n-1)}{n} + \frac{4}{n+1} - \frac2n .
$$
Với $C(1) = 0$, lấy tổng ta được $\frac{C(n)}{n+1} = 4(H_{n+1} - \frac32) - 2(H_n - 1) = 2H_n + \frac{4}{n+1} - 4$, và do đó $C(n) = 2(n+1)H_n - 4n$.
:::

::: solution exr:srt-randomized-lower
Cố định các bit ngẫu nhiên $\rho$. Khi đó phương pháp là một cây quyết định $T_\rho$, và theo @thm:srt-average-lower-bound, giá trị trung bình của nó trên một đầu vào ngẫu nhiên phân phối đều ít nhất là $\log_2 n!$. Lấy trung bình theo cả $\rho$ và đổi thứ tự của hai phép lấy trung bình. Giá trị trung bình theo các đầu vào của chi phí kỳ vọng ít nhất là $\log_2 n!$, nên có một đầu vào nào đó có chi phí kỳ vọng ít nhất là $\log_2 n!$.
:::

::: solution exr:srt-merge-unequal
Đầu ra được xác định bởi tập $m$ vị trí của danh sách thứ nhất trong $m + n$ vị trí, và mỗi tập trong $\binom{m+n}{m}$ tập đều có thể xảy ra. Vậy cây quyết định có ngần ấy lá, và chiều cao của nó ít nhất bằng lôgarit của số đó. Với $m = 1$, tìm kiếm nhị phân tìm chỗ trong $n + 1$ khe với $\lceil \log_2 (n+1) \rceil$ phép so sánh. Với $m = n$, $\binom{2n}{n} \le 4^n$, nên cận này nhiều nhất là $2n$, và thực ra là $2n - O(\log n)$. Cận đối thủ $2n - 1$ tốt hơn.
:::

::: solution exr:srt-quickselect-4n
Gọi $T(n)$ là giá trị trung bình lớn nhất trên nhiều nhất $n$ khóa. Nếu phần tử chốt có hạng $r$, việc tìm kiếm tiếp tục trong một phần có nhiều nhất $\max(r - 1, n - r)$ khóa. Mỗi $k \ge \lfloor n/2 \rfloor$ là giá trị lớn nhất này với nhiều nhất hai hạng, và điều này cho bất đẳng thức. Nếu $T(k) \le 4k$ với $k < n$, thì
$$
T(n) \le n - 1 + \frac8n \sum_{k = \lfloor n/2 \rfloor}^{n-1} k \le n - 1 + \frac8n \cdot \frac{3n^2}{8} < 4n ,
$$
vì tổng bằng $\frac{3n^2}{8} - \frac n4$ với $n$ chẵn và $\frac{3(n^2 - 1)}{8}$ với $n$ lẻ.
:::

::: solution exr:srt-k-way-merge
Đặt khóa đầu tiên của mỗi danh sách vào một đống, cùng với chỉ số của danh sách của nó. Lấy ra giá trị nhỏ nhất, ghi nó ra, và chèn khóa tiếp theo của danh sách của nó. Mỗi khóa được chèn và lấy ra một lần, với chi phí $O(\log k)$ mỗi lần, nên tổng là $O(n \log k)$. Sắp xếp trộn với $k$ phần có $\lceil \log_k n \rceil$ mức, mỗi mức có chi phí $O(n \log k)$, vậy là $O(n \log k \cdot \log n / \log k) = O(n \log n)$.
:::

::: solution exr:srt-find
Gọi $r$ là phần tử chốt. Một chỉ số $i$ di chuyển sang phải qua các khóa nhỏ hơn $r$, và một chỉ số $j$ di chuyển sang trái qua các khóa lớn hơn $r$. Sau đó hai khóa được đổi chỗ. Bất biến là các khóa bên trái $i$ không vượt quá $r$ và các khóa bên phải $j$ không nhỏ hơn $r$, cho đến khi $i > j$. Vòng lặp ngoài giữ bất biến rằng vị trí cần tìm nằm trong khoảng hiện tại. Nếu phần tử chốt được chọn ngẫu nhiên, chứng minh của @thm:srt-randomized-select áp dụng được, nên giá trị trung bình là $O(n)$. Phép phân hoạch hai chỉ số thực hiện ít phép đổi chỗ hơn @alg:srt-partition, và cả hai thực hiện khoảng $n$ phép so sánh mỗi lượt.
:::

::: solution exr:srt-group-size
Đặt $T(n) = Cn$: khi đó $C = C\alpha + C\beta + a$. Với $g = 2r + 1$, sắp xếp chèn thực hiện nhiều nhất $g(g-1)/2$ phép so sánh cho mỗi nhóm và phép chia thực hiện một phép so sánh cho mỗi khóa, nên $a = r + 1$. Một nửa số nhóm có $r + 1$ khóa không vượt quá $x$, nên $\alpha = 1/g$ và $\beta = 1 - (r+1)/(2g)$, và $1 - \alpha - \beta = (r - 1)/(2g)$. Hằng số là $2(r+1)(2r+1)/(r-1)$: 30 với $g = 5$, 28 với $g = 7$, 30 với $g = 9$, và nó tăng sau đó. Vậy ở đây $g = 7$ là tốt nhất. Bài báo đạt được $5.4305n$ bằng một phương pháp cẩn thận hơn.
:::

::: solution exr:srt-floyd-heights
Trong chứng minh của @prop:srt-build-heap, có đúng $\lfloor n/2^h \rfloor$ nút có chiều cao ít nhất là $h$. Vậy tổng các chiều cao là $\sum_{h \ge 1} \lfloor n/2^h \rfloor$. Viết $n = \sum_t b_t 2^t$ ở dạng nhị phân. Khi đó $\lfloor n/2^h \rfloor = \sum_{t \ge h} b_t 2^{t-h}$, và tổng theo $h \ge 1$ là $\sum_t b_t (2^t - 1) = n - \nu(n)$. Một phép sàng xuống từ một nút có chiều cao $h$ thực hiện nhiều nhất $2h$ phép so sánh.
:::

::: solution exr:srt-quicksort-exact
Các phân số khớp với công thức với mỗi $n \le 20$. Ví dụ $C(10) = 30791/1260 \approx 24.437$ và $C(20) = 26274175/369512 \approx 71.105$. Phép kiểm thử Go `TestQuicksortExactSmall` kiểm tra mọi đầu vào với $n \le 8$, và 1000 lần chạy `Quicksort` với $n = 20$ và hạt giống 1 cho giá trị trung bình 70.987.
:::
