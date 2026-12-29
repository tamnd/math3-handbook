---
title: "Hai định lý về các hệ số"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/08-glt-coefficients.md
source_hash: "c516d254"
translator: agent
reviewed_by: ""
---

Các số $W_k$ và $\lvert w_k \rvert$ của chương này cho thấy hai quy luật. Mục này phát biểu hai định lý về chúng. Chứng minh của các định lý đó dùng đại số vượt xa cuốn sách này, nên ta không nêu chứng minh.

## Các hệ số

Một dãy $a_0, a_1, \dots, a_n$ gồm các số dương là *lõm lôgarit* nếu $a_{k-1} a_{k+1} \le a_k^2$ với $1 \le k \le n - 1$. Khi đó các tỉ số $a_{k+1} / a_k$ không tăng. Vậy dãy không giảm cho đến một chỉ số nào đó, và không tăng sau chỉ số đó.

::: theorem thm:glt-log-concave (Các hệ số lõm lôgarit) {lean="none: stated without proof; the proof needs a ring and a theory that Mathlib does not have"}
Cho $M$ là một matroid có hạng $r$ không có phần tử khuyên, với $\chi(M, t) = \sum_{k} w_k t^{r-k}$. Khi đó với $1 \le k \le r - 1$,
$$ \lvert w_{k-1} \rvert \, \lvert w_{k+1} \rvert \le \lvert w_k \rvert^{2} . $$
:::

Mỗi số $\lvert w_k \rvert$ với $0 \le k \le r$ đều dương. Thật vậy, theo @cor:glt-nbc-mobius, mỗi phẳng $F$ có hạng $k$ cho ít nhất một tập NBC có bao đóng $F$, và do đó $\lvert w_k \rvert \ge W_k \ge 1$. Với $K_6$, ô bên phải của @fig:glt-levels cho thấy hình dạng của dãy: $1, 15, 85, 225, 274, 120$.

Định lý này trước đây là một giả thuyết của Heron, Rota và Welsh. K. Adiprasito, J. Huh và E. Katz đưa một chứng minh lên arXiv ngày 9 tháng 11 năm 2015, và chứng minh đó được công bố năm 2018 [@adiprasitohuhkatz2018]. Họ dựng một vành từ dàn các phẳng của $M$. Với vành này, họ chứng minh định lý Lefschetz cứng (hard Lefschetz theorem) và các hệ thức Hodge-Riemann, hai tính chất của đối đồng điều của các đa tạp xạ ảnh trơn. Cuốn Lý thuyết Hodge tổ hợp của bộ sách này, hiện chưa được viết, nghiên cứu vành này.

## Các số Whitney

::: theorem thm:glt-top-heavy (Nặng phía trên) {lean="none: stated without proof; the proof needs a module and a theory that Mathlib does not have"}
Cho $L$ là một dàn hình học có hạng $r$. Khi đó $W_k \le W_{r-k}$ với $0 \le k \le r/2$.
:::

Với $k \le r/2$, tổng của các trường hợp $1, \dots, k$ cho @eq:glt-levels, và trường hợp $k = 1$ chính là trường hợp $k = 1$ của @thm:glt-levels. Với $\Pi_6$, trường hợp mới là $W_2 = 65 \le 90 = W_3$. T. A. Dowling và R. M. Wilson nêu định lý này như một giả thuyết năm 1974, và nó còn được gọi là giả thuyết nặng phía trên (top heavy conjecture) [@bradenmatherneproudfoot2024]. J. Huh và B. Wang chứng minh nó năm 2017 cho các matroid đến từ vectơ [@bradenmatherneproudfoot2024].

T. Braden, J. Huh, J. P. Matherne, N. Proudfoot và B. Wang đưa một chứng minh cho mọi matroid lên arXiv ngày 13 tháng 10 năm 2020 [@bradenhuhmatherneproudfootwang2026]. Ngày 29 tháng 12 năm 2026, Crossref ghi bài báo này trong Journal of the American Mathematical Society, chưa có số tập và chưa có số trang. Chứng minh đó dựng một môđun trên một vành của dàn các phẳng, gọi là đối đồng điều giao (intersection cohomology) của matroid, và chứng minh định lý Lefschetz cứng cho môđun đó. Cuốn Lý thuyết Hodge tổ hợp cũng xét môđun này.

## Một bảng

Bảng dưới đây cho cả hai dãy của năm matroid. Bánh xe là đồ thị gồm một chu trình trên bốn đỉnh và một đỉnh thứ năm nối với cả bốn đỉnh đó. Phép thử `TestValues` tính bảng này. Phép thử `TestCoefficients` kiểm tra cả hai định lý cho mọi matroid trong các phép thử.

| Matroid | $r$ | $W_0, \dots, W_r$ | $\lvert w_0 \rvert, \dots, \lvert w_r \rvert$ |
| --- | --- | --- | --- |
| $M(K_4)$ | $3$ | $1, 6, 7, 1$ | $1, 6, 11, 6$ |
| $F_7$ | $3$ | $1, 7, 7, 1$ | $1, 7, 14, 8$ |
| Vámos | $4$ | $1, 8, 28, 41, 1$ | $1, 8, 28, 51, 30$ |
| bánh xe | $4$ | $1, 8, 20, 13, 1$ | $1, 8, 24, 31, 14$ |
| $M(K_{3,3})$ | $5$ | $1, 9, 36, 57, 24, 1$ | $1, 9, 36, 75, 78, 31$ |

Các số Whitney còn rất xa mới đối xứng: matroid Vámos có $W_1 = 8$ và $W_3 = 41$. Matroid này không đến từ vectơ nào [@bradenmatherneproudfoot2024], và Chương 10 chứng minh điều đó. Vậy định lý của Huh và Wang không áp dụng được cho matroid này.

::: check chk:glt-coefficients

1. Kiểm tra @thm:glt-log-concave cho hàng của bánh xe trong bảng.
2. Trường hợp nào của @thm:glt-top-heavy cho $M(K_{3,3})$ không suy ra được từ @thm:glt-levels?
3. Chỉ ra rằng các số $\binom{n}{k}$ với $0 \le k \le n$ là lõm lôgarit. Dàn nào của chương này có các số đó là các số $\lvert w_k \rvert$?
:::

## Tiếp theo là gì

Trong một đồ thị vẽ trên mặt phẳng, các cạnh nằm ngoài một cây khung cắt qua các mặt và lập thành một cây khung của đồ thị đối ngẫu. Chương 10 biến điều này thành một định lý về matroid. Phần bù của các cơ sở của $M$ là các cơ sở của một matroid thứ hai trên cùng tập đó, gọi là matroid đối ngẫu $M^*$. Chương 10 cũng xóa và co các phần tử, và các phẳng của matroid nhận được bằng một phép co lập thành một đoạn của dàn các phẳng.
