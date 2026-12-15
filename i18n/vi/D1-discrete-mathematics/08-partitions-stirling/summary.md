---
title: Tóm tắt
source: content/D1-discrete-mathematics/08-partitions-stirling/summary.md
source_hash: "e4ca51a3"
translator: agent
reviewed_by: ""
---

- Một phân hoạch của $[n]$ thành $k$ khối chia $[n]$ thành $k$ tập khác rỗng không có thứ tự (@def:set-partition). Số các phân hoạch đó là số Stirling loại hai $S(n, k)$ (@def:stirling-second), và $S(n, k) = k \, S(n - 1, k) + S(n - 1, k - 1)$ (@thm:stirling-second-recurrence). Số toàn ánh từ $[n]$ lên $[k]$ là $k! \, S(n, k)$.
- Các số này chuyển lũy thừa thành giai thừa giảm: $x^n = \sum_k S(n, k) \, x^{\underline{k}}$ (@prop:powers-by-falling-factorials). Cùng với đẳng thức gậy khúc côn cầu, điều này cho tổng các lũy thừa.
- Số Bell $B_n$ đếm mọi phân hoạch của $[n]$, và do đó mọi quan hệ tương đương trên $[n]$ (@def:bell-number). Nó thỏa mãn $B_{n+1} = \sum_k \binom{n}{k} B_k$ (@prop:ptn-bell-recurrence), và tam giác Bell tính nó chỉ bằng phép cộng (@prop:ptn-bell-triangle).
- Mỗi hoán vị của một tập hữu hạn chia tập đó thành các chu trình, và phân tích chu trình của nó là duy nhất, sai khác thứ tự các chu trình và các phép xoay vòng của chúng (@def:cycle-decomposition, @thm:cycle-decomposition-unique). Độ dài các chu trình tạo thành kiểu chu trình, một phân hoạch số nguyên của $n$.
- Số Stirling loại một $c(n, k)$ đếm các hoán vị của $[n]$ có $k$ chu trình (@def:stirling-first). Nó thỏa mãn $c(n, k) = (n - 1) \, c(n - 1, k) + c(n - 1, k - 1)$ (@thm:stirling-first-recurrence), và tổng mỗi hàng bằng $n!$.
- Giai thừa tăng $x^{\overline{n}} = x (x + 1) \cdots (x + n - 1)$ (@def:rising-factorial) khai triển thành $\sum_k c(n, k) \, x^k$ (@prop:ptn-rising-expansion). Khi có dấu, hai loại số Stirling là nghịch đảo của nhau (@rem:ptn-two-kinds).
- Số phân hoạch của $n$ thành đúng $k$ phần là $p_k(n)$, với $p_k(n) = p_{k-1}(n - 1) + p_k(n - k)$ (@prop:ptn-parts-recurrence). Phân hoạch liên hợp $\lambda'$ lấy đối xứng biểu đồ Ferrers (@def:conjugate-partition). Phép liên hợp là một song ánh hoán đổi số phần với phần lớn nhất (@thm:conjugate-partition).
- Với $k$ quả bóng và $n$ hộp giống nhau, các số đếm là $S(k, n)$, $\sum_{j \le n} S(k, j)$, $p_n(k)$ và $\sum_{j \le n} p_j(k)$ (@prop:ptn-identical-boxes). Chúng hoàn thành mười hai cách đếm. Chỉ chia một số đếm cho hộp có nhãn cho $n!$ khi mỗi cách đặt đến từ $n!$ hàm (@pit:ptn-divide).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S(n, k)$ | số Stirling loại hai, số phân hoạch của một tập n phần tử thành k khối, ký hiệu S(n, k) | @sec:set-partitions |
| $B_n$ | số Bell, số phân hoạch của một tập n phần tử | @sec:bell-numbers |
| $c(n, k)$ | số hoán vị của [n] có k chu trình, ký hiệu c(n, k) | @sec:permutation-cycles |
| $x^{\overline{n}}$ | giai thừa tăng, tích của n thừa số x, x + 1, cho đến x + n - 1 | @sec:permutation-cycles |
| $p_k(n)$ | số phân hoạch của n thành đúng k phần | @sec:partitions-by-parts |
| $\lambda'$ | phân hoạch liên hợp của phân hoạch $\lambda$ | @sec:partitions-by-parts |
