---
title: Tóm tắt
source: content/D1-discrete-mathematics/02-permutations-combinations/summary.md
source_hash: "0da777e5"
translator: agent
reviewed_by: ""
---

- Một hoán vị của một tập hữu hạn là một song ánh từ tập đó tới chính nó (@def:permutation), và một tập $n$ phần tử có $n!$ hoán vị (@thm:count-permutations). Số đơn ánh từ một tập $k$ phần tử tới một tập $n$ phần tử, hay số chỉnh hợp chập $k$ của $n$, là $n^{\underline{k}} = n (n-1) \cdots (n-k+1)$ (@def:falling-factorial, @thm:count-injections).
- Một chương trình liệt kê các hoán vị theo thứ tự từ điển: tìm chỗ tăng cuối cùng, đổi chỗ với phần tử lớn hơn cuối cùng, đảo ngược đuôi (@alg:next-permutation).
- Một tập con $k$ phần tử của một tập $n$ phần tử là một tổ hợp chập $k$ (@def:combination), và có $\binom{n}{k} = n^{\underline{k}}/k! = n!/(k!(n-k)!)$ tổ hợp như thế (@thm:count-combinations). Chứng minh đếm bằng hai cách các cặp (chỉnh hợp, tập các chữ cái của nó). Số đường đi trên lưới tới $(m, n)$ là $\binom{m+n}{m}$.
- Tổ hợp lặp là các đa tập (@def:multiset-selection). Phương pháp sao và vạch đếm các đa tập $k$ phần tử trên $n$ phần tử, và các nghiệm nguyên không âm của $x_1 + \dots + x_n = k$, được $\binom{n+k-1}{k}$ (@thm:stars-and-bars); số nghiệm nguyên dương là $\binom{k-1}{n-1}$.
- Số từ có $k_i$ bản sao của chữ cái $i$ là $\binom{n}{k_1, \dots, k_m} = n!/(k_1! \cdots k_m!)$ (@def:multinomial-coefficient, @thm:multinomial-count), và các số này là các hệ số trong định lý đa thức.
- Quy tắc chia: nếu một tập $N$ đối tượng chia thành các lớp có cùng số phần tử $d$, thì có $N/d$ lớp (@prop:sel-division-rule). Vì vậy $n$ người ngồi quanh một bàn tròn theo $(n-1)!$ cách. Phép chia thất bại khi các lớp có số phần tử khác nhau, như với các vòng cổ, và bổ đề Burnside khắc phục điều đó.
- Mười hai cách đếm phân loại các phép đếm đặt $k$ quả bóng vào $n$ hộp theo ba câu hỏi. Các quả bóng có khác nhau không? Các hộp có khác nhau không? Một hộp được chứa số quả bóng bất kỳ, nhiều nhất một quả, hay ít nhất một quả?

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $n^{\underline{k}}$ | giai thừa giảm $n (n-1) \cdots (n-k+1)$, gồm $k$ thừa số | @sec:arrangements |
| $n!$ | giai thừa của $n$, tích các số từ 1 đến $n$, với $0! = 1$ | @sec:arrangements |
| $\binom{n}{k}$ | hệ số nhị thức, tổ hợp chập $k$ của $n$, tức số tập con $k$ phần tử của một tập $n$ phần tử | @sec:selections |
| $\binom{n}{k_1, \dots, k_m}$ | hệ số đa thức $n!/(k_1! \cdots k_m!)$ | @sec:multinomial-coefficients |
