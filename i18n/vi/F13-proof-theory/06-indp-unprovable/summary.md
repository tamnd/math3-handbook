---
title: "Tóm tắt"
source: content/F13-proof-theory/06-indp-unprovable/summary.md
source_hash: "764dd5ac"
translator: agent
reviewed_by: ""
---

- Trong một dãy Goodstein, các số tăng trong một thời gian dài. Các số thứ tự $o_b(m)$, trong đó $\omega$ đứng ở chỗ của cơ số, giảm ở mỗi bước (@thm:oar-goodstein).
- Một bước của dãy là một đường đi gồm các bước giới hạn và một bước kế tiếp (@lem:indp-step). Vậy cơ số cuối của dãy bắt đầu từ $m$ trong cơ số $b$ là $H_{o_b(m)}(b)$ (@thm:indp-cichon).
- Với các số bắt đầu $2_{n + 2} + 2_{n + 1}$, cơ số cuối lớn hơn $F_{\varepsilon_0}(n)$. Vậy $\mathsf{PA}$ không chứng minh rằng mỗi dãy Goodstein đều kết thúc (@thm:indp-goodstein). Lý thuyết này chứng minh điều đó cho từng số bắt đầu riêng lẻ (@prop:indp-each-start).
- Một nhát chặt trong trò chơi hydra làm cho số thứ tự của con hydra nhỏ đi, với mỗi chiến lược và mỗi số bản sao mới. Vậy Hercules luôn thắng (@thm:indp-hydra-ends).
- Nếu anh ta luôn chặt đầu bên phải thì trận đấu ít nhất cũng dài bằng một đường đi Hardy. Lý thuyết $\mathsf{PA}$ không chứng minh rằng anh ta luôn thắng (@thm:indp-hydra-unprovable).
- Định lý Ramsey vô hạn (@thm:indp-ramsey) và bổ đề Kőnig cho ta nguyên lý Paris-Harrington (@thm:indp-paris-harrington-true). Nguyên lý này đòi hỏi một tập thuần nhất có số phần tử ít nhất bằng số mà phần tử nhỏ nhất của nó nêu ra.
- Các chỗ khác nhau đầu tiên của các số thứ tự trong một dãy Goodstein cho ta một phép tô màu có các tập thuần nhất đều ngắn (@lem:indp-colouring). Vậy các số $N$ của nguyên lý tăng quá nhanh, và $\mathsf{PA}$ không chứng minh nguyên lý này (@thm:indp-paris-harrington).
- Mọi chứng minh này dùng cùng một khuôn mẫu. Câu được xét nói rằng “với mỗi $x$ có một $y$”, một chương trình có thể kiểm tra điều kiện, và với các $x$ thích hợp, số $y$ nhỏ nhất tăng nhanh hơn mỗi hàm mà $\mathsf{PA}$ chứng minh là toàn phần.
- Có những mệnh đề hữu hạn mà các lý thuyết mạnh hơn nhiều cũng không chứng minh (@thm:indp-friedman), và có những ranh giới chính xác giữa chứng minh được và không chứng minh được (@thm:indp-weiermann).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $B_b(m)$ | phép nâng cơ số: $b + 1$ ở chỗ của $b$ trong biểu diễn di truyền của $m$ | @sec:indp-opening |
| $o_b(m)$ | số thứ tự với $\omega$ ở chỗ của $b$ | @sec:indp-opening |
| $v_c(\alpha)$ | số tự nhiên với $c$ ở chỗ của $\omega$ | @sec:indp-cichon |
| $K(\alpha)$ | hệ số lớn nhất trong $\alpha$, ở độ sâu bất kỳ | @sec:indp-cichon |
| $g(m, k)$, $G(b, m, j)$ | các số hạng của dãy Goodstein, viết bằng ký hiệu hàm | @sec:indp-goodstein |
| $t(n)$ | số bắt đầu $2_{n + 2} + 2_{n + 1}$ | @sec:indp-goodstein |
| $B_\alpha(n)$ | giai đoạn mà ở đó trận đấu từ $\alpha$ và giai đoạn $n$ kết thúc | @sec:indp-hydra-unprovable |
| $[X]^k$ | tập các tập con có $k$ phần tử của $X$ | @sec:indp-ramsey |
| $[n, N] \to_* (m)^k_c$ | mỗi phép tô màu các tập con $k$ phần tử của $\{n, \dots, N\}$ với $c$ màu có một tập thuần nhất lớn tương đối với ít nhất $m$ phần tử | @sec:indp-ramsey |
| $\delta(\alpha, \beta)$ | số mũ lớn nhất có hai hệ số khác nhau | @sec:indp-paris-harrington |
| $c^r_j$ | phần tử số $j$ trong hàng $r$ của các chỗ sai khác | @sec:indp-paris-harrington |
| $\lvert i \rvert_h$, $\operatorname{inv}(i)$ | độ dài nhị phân được lấy $h$ lần, và số $h$ đầu tiên mà với số ấy độ dài này nhiều nhất bằng 2 | @sec:indp-outlook |
