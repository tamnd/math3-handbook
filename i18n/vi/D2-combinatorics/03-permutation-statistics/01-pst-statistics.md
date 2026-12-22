---
title: Thống kê và phân phối của chúng
source: content/D2-combinatorics/03-permutation-statistics/01-pst-statistics.md
source_hash: "02474ebe"
translator: agent
reviewed_by: ""
---

Một hoán vị có nhiều số gắn với nó: số chu trình, số điểm bất động, số nghịch thế. Mỗi số như vậy chia $n!$ hoán vị của $[n]$ thành các lớp, và kích thước của các lớp tạo thành một hàng số. Mục này dựng ngôn ngữ cho các hàng như vậy, tức đa thức sinh, và câu hỏi chính của chương: khi nào hai thống kê khác nhau cho cùng một hàng?

## Thống kê

Ta viết một hoán vị $w$ của $[n]$ theo ký pháp một dòng, $w = w_1 w_2 \cdots w_n$ với $w_i = w(i)$, và viết $S_n$ cho tập $n!$ hoán vị của $[n]$. Các chu trình của $w$ là các chu trình của Chương 8 của D1 (@def:cycle-decomposition).

::: definition def:pst-statistic (Thống kê hoán vị)
Một **thống kê hoán vị** là một hàm $\operatorname{st}$ gán cho mỗi hoán vị $w$ của mỗi $[n]$ một số nguyên không âm $\operatorname{st}(w)$. Phân phối của nó trên $S_n$ là danh sách các số $|\{w \in S_n : \operatorname{st}(w) = k\}|$ với $k = 0, 1, 2, \dots$, và đa thức sinh của nó là
$$ \sum_{w \in S_n} q^{\operatorname{st}(w)} = \sum_{k \ge 0} |\{w \in S_n : \operatorname{st}(w) = k\}| \, q^k . $$ {#eq:pst-gen-poly}
Hai thống kê là [cùng phân phối]{.idx} trên $S_n$ nếu chúng có cùng đa thức sinh.
:::

::: lean def:pst-statistic
:::

Ba thống kê đến từ các chu trình và các giá trị:

- $\operatorname{cyc}(w)$, số chu trình của $w$;
- $\operatorname{fix}(w)$, số [điểm bất động]{.idx}, tức các $i$ với $w_i = i$;
- $\operatorname{rec}(w)$, số [kỷ lục]{.idx} của $w$, tức các phần tử $w_j$ lớn hơn mọi phần tử $w_i$ với $i < j$. Các sách khác gọi chúng là các cực đại từ trái sang phải.

Bảng dưới liệt kê chúng cho sáu hoán vị của $[3]$.

| $w$ | 123 | 132 | 213 | 231 | 312 | 321 |
| --- | --- | --- | --- | --- | --- | --- |
| $\operatorname{cyc}$ | 3 | 2 | 2 | 1 | 1 | 2 |
| $\operatorname{rec}$ | 3 | 2 | 2 | 2 | 1 | 1 |
| $\operatorname{fix}$ | 3 | 1 | 1 | 0 | 0 | 1 |

Các đa thức sinh là $q^3 + 3q^2 + 2q$ cho $\operatorname{cyc}$ và $\operatorname{rec}$, và $q^3 + 3q + 2$ cho $\operatorname{fix}$. Vậy $\operatorname{cyc}$ và $\operatorname{rec}$ cùng phân phối trên $S_3$, nhưng chúng là hai hàm khác nhau: $\operatorname{cyc}(231) = 1$ và $\operatorname{rec}(231) = 2$.

Đa thức sinh chứa toàn bộ phân phối. Tại $q = 1$ nó cho $n!$. Đạo hàm của nó tại $q = 1$ cho tổng $\sum_w \operatorname{st}(w)$, nên đạo hàm chia cho $n!$ là giá trị trung bình của thống kê trên $S_n$. Tại $q = -1$ nó cho hiệu giữa số các $w$ có $\operatorname{st}(w)$ chẵn và số các hoán vị có $\operatorname{st}(w)$ lẻ.

## Ví dụ đầu tiên: chu trình

Theo @prop:ptn-rising-expansion, số hoán vị của $[n]$ có $k$ chu trình là số Stirling $c(n, k)$, và
$$ \sum_{w \in S_n} q^{\operatorname{cyc}(w)} = \sum_{k} c(n, k) \, q^k = q (q + 1) (q + 2) \cdots (q + n - 1) . $$ {#eq:pst-cycles}
Chứng minh trong D1 bỏ $n$ khỏi chu trình của nó. Thừa số $q + n - 1$ nói rằng: $n$ là một điểm bất động, điều này thêm một chu trình và thừa số $q$, hoặc $n$ đứng sau một trong $n - 1$ phần tử khác trong một chu trình, điều này không thêm chu trình nào. Phần lớn các chứng minh của chương này có dạng như vậy. Chúng bỏ chữ lớn nhất, hoặc chữ cuối cùng, và theo dõi thống kê thay đổi thế nào.

Các kỷ lục có cùng phân phối, và chứng minh có cùng dạng.

::: example ex:pst-records (Kỷ lục)
Ta chứng minh rằng $\sum_{w \in S_n} q^{\operatorname{rec}(w)} = q (q + 1) \cdots (q + n - 1)$. Xét phần tử cuối $w_n$. Nếu $w_n = n$, nó là một kỷ lục. Nếu $w_n < n$, nó không phải, vì $n$ đứng trước nó. Trong cả hai trường hợp, các kỷ lục của $w$ trong $n - 1$ vị trí đầu là các kỷ lục của $w_1 \cdots w_{n-1}$. Bây giờ thay các giá trị của $w_1 \cdots w_{n-1}$ bằng $1, \dots, n - 1$ theo cùng thứ tự. Phép [chuẩn hóa]{.idx} này giữ thứ tự của mọi cặp phần tử, nên nó giữ các kỷ lục. Với mỗi $v \in S_{n-1}$ và mỗi giá trị $w_n$ có đúng một $w$ kết thúc bằng $w_n$ và chuẩn hóa thành $v$. Vậy
$$ \sum_{w \in S_n} q^{\operatorname{rec}(w)} = (q + n - 1) \sum_{v \in S_{n-1}} q^{\operatorname{rec}(v)} , $$
trong đó $q$ đến từ $w_n = n$ và $n - 1$ đến từ các giá trị khác. Quy nạp từ $S_1$, với đa thức $q$, cho tích.
:::

Vậy $\operatorname{cyc}$ và $\operatorname{rec}$ cùng phân phối trên mọi $S_n$. Hai chứng minh so sánh cùng một công thức truy hồi, nhưng chúng không cho ánh xạ nào đưa chu trình thành kỷ lục. @sec:pst-fundamental-bijection cho một ánh xạ như vậy. Một chứng minh bằng song ánh nói được nhiều hơn một chứng minh bằng đa thức sinh: thường thì ánh xạ còn giữ cả một thống kê thứ hai.

## Kế hoạch của chương

Hình mở đầu, @fig:pst-opening, cho thấy phân phối của số nghịch thế trên $S_4$. Mục tiếp theo chứng minh rằng đa thức sinh của nó là tích $(1)(1 + q)(1 + q + q^2) \cdots (1 + q + \dots + q^{n-1})$. @sec:pst-major-index gặp một thống kê thứ hai có cùng đa thức, chỉ số chính, và @sec:pst-eulerian gặp một thống kê có phân phối mới, số điểm giảm. Các số của nó là các số Euler của hoán vị. @sec:pst-fundamental-bijection tìm lại các số Euler của hoán vị trong các chu trình, và @sec:pst-patterns đếm các hoán vị tránh một mẫu.

Các chương trình của chương nằm trong `examples/D2/permstat`. Hàm `Distribution(n, st)` chạy qua $S_n$ bằng `NextPermutation` của `examples/D1/permutations` và trả về @eq:pst-gen-poly dưới dạng một đa thức của gói `examples/D2/poly`. Các phép thử so sánh nó với các công thức của chương với $n \le 9$.

::: check chk:pst-statistics
1. Viết đa thức sinh của $\operatorname{fix}$ trên $S_4$. Các hệ số của nó đếm các hoán vị của $[4]$ theo số điểm bất động của chúng.
2. Dùng @eq:pst-cycles để tìm số chu trình trung bình của một hoán vị của $[4]$.
:::
