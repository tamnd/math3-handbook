---
title: "Tóm tắt"
source: content/D12-algorithms/02-sorting-selection/summary.md
source_hash: "7d895dc2"
translator: agent
reviewed_by: ""
---

- Một phép sắp xếp là ổn định nếu các khóa bằng nhau giữ thứ tự của chúng, và là tại chỗ nếu nó chỉ cần thêm $O(1)$ từ, hoặc $O(\log n)$ từ cho một ngăn xếp (@def:srt-stable). Sắp xếp chèn thực hiện $\operatorname{inv}(a)$ lần dịch, và một hoán vị ngẫu nhiên có trung bình $n(n-1)/4$ nghịch thế (@prop:srt-insertion-inversions).
- Một đống nhị phân là một mảng trong đó mỗi khóa lớn hơn hoặc bằng các con của nó (@def:srt-heap). Cách dựng từ dưới lên thực hiện nhiều nhất $2(n - 1)$ phép so sánh (@prop:srt-build-heap), và sắp xếp vun đống chạy trong $O(n \log n)$ bước và tại chỗ (@thm:srt-heapsort).
- Phép phân hoạch chia một mảng quanh một phần tử chốt (@lem:srt-partition). Sắp xếp nhanh ngẫu nhiên hóa thực hiện trung bình $2(n+1)H_n - 4n \le 2n \ln n$ phép so sánh với mọi đầu vào (@thm:srt-quicksort-expected), và $n(n-1)/2$ trong trường hợp xấu nhất.
- Mỗi thuật toán sắp xếp dựa trên so sánh thực hiện trung bình ít nhất $\log_2 n!$ phép so sánh (@thm:srt-average-lower-bound), và trộn hai danh sách độ dài $n$ cần $2n - 1$ phép so sánh (@prop:srt-merge-lower-bound).
- Sắp xếp đếm và sắp xếp theo cơ số dùng các khóa làm chỉ số và sắp xếp các số nguyên trong thời gian tuyến tính (@prop:srt-radix-correct). Sắp xếp theo thùng chạy trong thời gian kỳ vọng tuyến tính trên các khóa phân phối đều (@prop:srt-bucket-expected).
- Tìm cùng lúc giá trị nhỏ nhất và giá trị lớn nhất cần đúng $\lceil 3n/2 \rceil - 2$ phép so sánh (@prop:srt-min-max). Bài toán chọn cần thời gian kỳ vọng tuyến tính với một phần tử chốt ngẫu nhiên (@thm:srt-randomized-select), và thời gian tuyến tính trong trường hợp xấu nhất với trung vị của các trung vị (@thm:srt-linear-select).
