---
title: "Bài tập"
source: content/D12-algorithms/02-sorting-selection/exercises.md
source_hash: "2b59aa01"
translator: agent
reviewed_by: ""
---

::: exercise exr:srt-heapsort-hand {level=1}
Chạy sắp xếp vun đống (@alg:srt-heapsort) trên $6, 14, 3, 25, 9, 18, 21, 7, 2$. Viết đống sau khi dựng và mảng sau mỗi lần lấy ra giá trị lớn nhất, và đếm số phép so sánh.
:::

::: exercise exr:srt-partition-hand {level=1}
Phân hoạch $7, 15, 4, 11, 2, 13, 9, 10$ bằng @alg:srt-partition, rồi hoàn tất sắp xếp nhanh với khóa cuối làm phần tử chốt của mỗi phần. Đếm số phép so sánh.
:::

::: exercise exr:srt-count-inversions {level=1}
Liệt kê các nghịch thế của $4, 7, 2, 9, 1, 5$, và kiểm tra rằng sắp xếp chèn thực hiện đúng số lần dịch bằng số này. Sau đó chứng minh rằng một hoán vị và hoán vị nghịch đảo của nó có cùng số nghịch thế.
:::

::: exercise exr:srt-stability {level=1}
Trong sắp xếp chèn, sắp xếp trộn, sắp xếp vun đống, sắp xếp nhanh và sắp xếp đếm, những phương pháp nào ổn định? Với mỗi phương pháp không ổn định, hãy cho một đầu vào có hai khóa bằng nhau mà nó đổi thứ tự.
:::

::: exercise exr:srt-inversions-repeated {level=2}
Cho $a_1, \dots, a_n$ độc lập và phân phối đều trên $\{1, \dots, k\}$. Chứng minh rằng $\mathbb{E}[\operatorname{inv}(a)] = n(n-1)(k-1)/(4k)$.
:::

::: exercise exr:srt-heap-size {level=2}
Chứng minh rằng một đống có chiều cao $h$ có từ $2^h$ đến $2^{h+1} - 1$ khóa, nên một đống gồm $n$ khóa có chiều cao $\lfloor \log_2 n \rfloor$.
:::

::: exercise exr:srt-sorted-input {level=2}
1. Chứng minh rằng sắp xếp nhanh với khóa cuối làm phần tử chốt thực hiện $n(n-1)/2$ phép so sánh trên một đầu vào đã sắp xếp.
2. Chứng minh rằng sắp xếp nhanh ngẫu nhiên hóa thực hiện $n(n-1)/2$ phép so sánh khi mọi khóa bằng nhau. Một phép phân hoạch ba phần sửa điều này như thế nào?
3. Chứng minh rằng trên các khóa phân biệt, giá trị trung bình của sắp xếp nhanh ngẫu nhiên hóa không phụ thuộc vào đầu vào.
:::

::: exercise exr:srt-min-max {level=2}
Chứng minh rằng phương pháp theo cặp của @prop:srt-min-max thực hiện đúng $\lceil 3n/2 \rceil - 2$ phép so sánh với mỗi $n \ge 2$.
:::

::: exercise exr:srt-groups {level=2}
Làm lại chứng minh của @thm:srt-linear-select với các nhóm ba phần tử và với các nhóm bảy phần tử. Chứng minh rằng phép quy nạp thất bại với các nhóm ba phần tử và thành công với các nhóm bảy phần tử.
:::

::: exercise exr:srt-quicksort-recurrence {level=3}
Gọi $C(n)$ là số phép so sánh trung bình của sắp xếp nhanh ngẫu nhiên hóa trên $n$ khóa phân biệt. Chứng minh rằng $C(n) = n - 1 + \frac2n \sum_{k=0}^{n-1} C(k)$. Giải hệ thức truy hồi, và như vậy chứng minh lại @thm:srt-quicksort-expected. (Trừ các phương trình cho $n$ và $n - 1$, sau khi nhân chúng với $n$ và $n - 1$.)
:::

::: exercise exr:srt-randomized-lower {level=3}
Một thuật toán sắp xếp dựa trên so sánh ngẫu nhiên hóa dùng các bit ngẫu nhiên để chọn các phép so sánh của nó. Chứng minh rằng với một đầu vào nào đó gồm $n$ khóa phân biệt, số phép so sánh kỳ vọng của nó ít nhất là $\log_2 n!$. (Cố định các bit ngẫu nhiên và dùng @thm:srt-average-lower-bound.)
:::

::: exercise exr:srt-merge-unequal {level=3}
Chứng minh rằng mỗi phương pháp so sánh trộn các danh sách đã sắp xếp có độ dài $m$ và $n$ thực hiện ít nhất $\lceil \log_2 \binom{m+n}{m} \rceil$ phép so sánh trong trường hợp xấu nhất. Chứng minh rằng tìm kiếm nhị phân đạt cận này khi $m = 1$. So sánh cận với @prop:srt-merge-lower-bound khi $m = n$.
:::

::: exercise exr:srt-quickselect-4n {level=3}
Gọi $T(n)$ là số phép so sánh trung bình lớn nhất của @alg:srt-randomized-select trên $n$ khóa, trên mọi đầu vào và mọi hạng. Chứng minh rằng $T(n) \le n - 1 + \frac2n \sum_{k = \lfloor n/2 \rfloor}^{n-1} T(k)$, và suy ra $T(n) \le 4n$ bằng quy nạp.
:::

::: exercise exr:srt-k-way-merge {level=3}
Hãy cho một thuật toán trộn $k$ danh sách đã sắp xếp có tổng cộng $n$ khóa trong $O(n \log k)$ bước, với một đống gồm $k$ khóa. Dùng nó để chứng minh rằng sắp xếp trộn với $k$ phần ở mỗi bước vẫn thực hiện $O(n \log n)$ phép so sánh.
:::

::: exercise exr:srt-find {level=4 source=hoare1961}
Algorithm 65 Find của Hoare [@hoare1961] phân hoạch bằng hai chỉ số di chuyển về phía nhau, và nó chỉ giữ phần chứa hạng cần tìm. Hãy viết nó bằng Go, phát biểu các bất biến của các vòng lặp của nó, và so sánh số phép so sánh của nó với @alg:srt-randomized-select trên các đầu vào ngẫu nhiên.
:::

::: exercise exr:srt-group-size {level=4 source=blum1973}
Với $\alpha + \beta < 1$, chứng minh rằng $T(n) = an/(1 - \alpha - \beta)$ là nghiệm của $T(n) = T(\alpha n) + T(\beta n) + an$. Dùng các nhóm có kích thước $g = 2r + 1$, sắp xếp chúng bằng sắp xếp chèn và bỏ qua việc làm tròn. Tìm hằng số của cận tuyến tính với mỗi $g$ và giá trị $g$ tốt nhất. Sau đó so sánh với cận $5.4305n$ của [@blum1973].
:::

::: exercise exr:srt-floyd-heights {level=4 source=floyd1964}
Treesort 3 của Floyd [@floyd1964] dựng một đống như trong @prop:srt-build-heap. Chứng minh rằng tổng chiều cao của các nút của một đống gồm $n$ khóa bằng $n - \nu(n)$, trong đó $\nu(n)$ là số chữ số một trong dạng nhị phân của $n$. Vậy phép dựng thực hiện nhiều nhất $2(n - \nu(n))$ phép so sánh.
:::

::: exercise exr:srt-quicksort-exact {level=2 compute=true}
Tính giá trị trung bình chính xác $C(n)$ với $n \le 20$ bằng hệ thức truy hồi của @exr:srt-quicksort-recurrence và các phân số chính xác, và so sánh nó với $2(n+1)H_n - 4n$. Sau đó đo giá trị trung bình của `Quicksort` trong examples/D12/sorting qua 1000 lần chạy với $n = 20$.
:::
