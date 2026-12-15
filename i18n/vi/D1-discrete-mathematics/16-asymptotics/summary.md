---
title: Tóm tắt
source: content/D1-discrete-mathematics/16-asymptotics/summary.md
source_hash: "01f4954e"
translator: agent
reviewed_by: ""
---

- Thời gian chạy của một thuật toán là số bước lớn nhất trên một đầu vào có kích thước $n$ (@def:running-time). Một bất biến vòng lặp đúng trước và sau mỗi lượt của một vòng lặp, và cùng với điều kiện dừng, nó chứng minh vòng lặp là đúng (@def:loop-invariant). Tìm kiếm nhị phân thực hiện nhiều nhất $\lfloor \log_2 n \rfloor + 1$ vòng (@prop:asy-binary-search).
- $f(n) = O(g(n))$ nghĩa là $|f(n)| \le C |g(n)|$ với mọi $n \ge n_0$ (@def:big-o). $\Omega$ cho cận dưới (@def:big-omega), và $\Theta$ cho cả hai cận (@def:big-theta). Các quy tắc cho hằng số, tổng, tích, chuỗi và tổng các số hạng cho phần lớn các cận mà không cần hằng số (@thm:big-o-rules), và một đa thức bậc $d$ có hệ số cao nhất dương là $\Theta(n^d)$ (@cor:asy-polynomial).
- Logarit tăng chậm hơn lũy thừa, lũy thừa chậm hơn hàm mũ, và hàm mũ chậm hơn $n!$ (@prop:growth-hierarchy). Các số điều hòa thỏa mãn $\ln(n + 1) \le H_n \le 1 + \ln n$ (@prop:harmonic-log), và $\log_2 n! = \Theta(n \log n)$ (@eq:asy-log-factorial).
- Sắp xếp chèn là đúng, và nó thực hiện từ $I$ đến $I + n - 1$ phép so sánh trên một danh sách có $I$ nghịch thế, $\binom{n}{2}$ trong trường hợp xấu nhất và khoảng $n^2/4$ trung bình (@prop:asy-insertion-cost, @ex:asy-insertion-average).
- Sắp xếp trộn là đúng (@thm:merge-sort-correct), và nó thực hiện nhiều nhất $n \lceil \log_2 n \rceil$ phép so sánh (@prop:asy-merge-cost). Các thời gian đo được trên máy chủ của chúng tôi tăng với các số mũ 2.09 và 0.98 (@fig:timing-plot).
- Định lý thợ giải $T(n) = a T(n/b) + c n^d$: kết quả là $\Theta(n^d)$, $\Theta(n^d \log n)$ hoặc $\Theta(n^{\log_b a})$ tùy theo $a$ nhỏ hơn, bằng hay lớn hơn $b^d$ (@thm:master-theorem). Nó cho $\Theta(n^{\log_2 3})$ với phép nhân Karatsuba.
- Thuật toán Dijkstra tìm các khoảng cách từ một đỉnh trong một đồ thị có các trọng số không âm (@thm:dijkstra-correct). Nó thất bại với trọng số âm (@pit:asy-negative-weights). Với một đống nhị phân, nó mất $O((n + m) \log n)$ bước.
- Một cách sắp xếp bằng so sánh là một cây quyết định (@def:asy-decision-tree), và nó cần ít nhất $\lceil \log_2 n! \rceil$ phép so sánh trong trường hợp xấu nhất, vậy là $\Omega(n \log n)$ (@thm:comparison-lower-bound).
- Lớp P chứa các bài toán có thuật toán với thời gian chạy đa thức, và NP chứa các bài toán mà các câu trả lời có của chúng có chứng chỉ kiểm tra được trong thời gian đa thức. Bài toán tô màu đồ thị bằng 3 màu và bài toán chu trình Hamilton là NP-đầy đủ, và câu hỏi P có bằng NP hay không còn mở.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $O(g(n))$ | một dãy không quá một hằng số nhân với giá trị tuyệt đối của g(n) với mọi n lớn | @sec:big-o |
| $\Omega(g(n))$ | một dãy ít nhất bằng một hằng số dương nhân với giá trị tuyệt đối của g(n) với mọi n lớn | @sec:big-o |
| $\Theta(g(n))$ | một dãy vừa là O(g(n)) vừa là \Omega(g(n)) | @sec:big-o |
| $H_{n}$ | số điều hòa thứ n, 1 + 1/2 + ... + 1/n | @sec:comparing-growth |
