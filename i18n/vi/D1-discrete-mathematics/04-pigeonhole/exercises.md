---
title: Bài tập
source: content/D1-discrete-mathematics/04-pigeonhole/exercises.md
source_hash: "f35c0259"
translator: agent
reviewed_by: ""
---

::: exercise exr:pig-direct {level=1}
Trong mỗi phần, hãy chỉ ra các vật và các hộp.

1. Một ngăn kéo có 10 chiếc tất đen, 10 chiếc tất trắng và 10 chiếc tất đỏ. Trong bóng tối, bạn phải lấy ra bao nhiêu chiếc tất để chắc chắn có hai chiếc cùng màu? Để chắc chắn có hai chiếc tất đen?
2. Trong một bài kiểm tra, mỗi người trong 30 sinh viên được một điểm số từ 0 đến 10. Chứng minh rằng có một điểm số mà ít nhất 3 sinh viên cùng đạt.
3. Chứng minh rằng trong 5 số nguyên bất kỳ, có hai số có hiệu chia hết cho 4.
4. Chứng minh rằng trong 3 số nguyên bất kỳ, có hai số có tổng chẵn.
:::

::: exercise exr:pig-ceiling {level=1}
1. Tính $\lceil 5/5 \rceil$, $\lceil 26/5 \rceil$, $\lceil -0.5 \rceil$ và $\lceil \pi \rceil$.
2. Chứng minh rằng $\lceil x \rceil = -\lfloor -x \rfloor$ với mọi số thực $x$.
3. Chứng minh rằng $\lceil m/n \rceil = \lfloor (m + n - 1)/n \rfloor$ với mọi số nguyên $m \ge 0$ và $n \ge 1$.
4. Chứng minh rằng $\lceil m/n \rceil$ là số nguyên $k$ nhỏ nhất với $kn \ge m$. Giải thích vì sao đây là dạng mà @thm:pigeonhole-general được dùng.
:::

::: exercise exr:pig-patience-hand {level=1}
1. Chia dãy $5, 2, 8, 6, 3, 6, 9, 7, 1, 4$ thành các chồng theo @alg:patience-sorting. Viết ra các chồng, rồi đi theo các liên kết ngược để được một dãy con tăng dài nhất.
2. Đổi dấu mọi số hạng rồi chia lại. Số chồng cho bạn biết điều gì về dãy ban đầu?
3. Những hoán vị nào của $1, \dots, N$ cho một chồng? Những hoán vị nào cho $N$ chồng?
:::

::: exercise exr:pig-party {level=2}
Trong một bữa tiệc có $n \ge 2$ người, một số cặp người là bạn của nhau, và quan hệ bạn bè có tính hai chiều. Chứng minh rằng có hai người trong bữa tiệc có cùng số bạn trong bữa tiệc. (Gợi ý: các số này nằm trong $\{0, 1, \dots, n - 1\}$, nhưng 0 và $n - 1$ không thể cùng xuất hiện.)
:::

::: exercise exr:pig-sum-pairs {level=2}
1. Chứng minh rằng trong $n + 1$ số bất kỳ lấy từ $\{1, \dots, 2n\}$, có hai số có tổng bằng $2n + 1$. Chứng minh rằng $n$ số là không đủ.
2. Chứng minh rằng trong $n + 2$ số bất kỳ lấy từ $\{1, \dots, 2n\}$, có hai số có tổng bằng $2n$. Chứng minh rằng $n + 1$ số là không đủ.
3. Chứng minh rằng trong 7 số nguyên bất kỳ, có hai số có tổng hoặc hiệu chia hết cho 10. (Gợi ý: đặt các số dư $r$ và $10 - r$ vào cùng một hộp.)
:::

::: exercise exr:pig-triangle-points {level=2}
1. Đặt 5 điểm vào một tam giác đều cạnh 1. Chứng minh rằng có hai điểm cách nhau không quá $1/2$.
2. Tổng quát hơn, chứng minh rằng trong $n^2 + 1$ điểm thuộc tam giác, có hai điểm cách nhau không quá $1/n$.
3. Có phải 5 là số điểm nhỏ nhất buộc phải có một khoảng cách không quá $1/2$? (Gợi ý: xét ba đỉnh và tâm của tam giác.)
:::

::: exercise exr:pig-lattice-midpoint {level=2}
Một điểm nguyên của mặt phẳng là một điểm có các tọa độ nguyên.

1. Chứng minh rằng trong 5 điểm nguyên bất kỳ, có hai điểm có trung điểm cũng là một điểm nguyên.
2. Hãy cho 4 điểm nguyên sao cho trung điểm của hai điểm bất kỳ trong chúng đều không phải là điểm nguyên.
3. Cần bao nhiêu điểm nguyên trong không gian để buộc có một cặp như vậy?
:::

::: exercise exr:pig-decimal-period {level=2}
Cho $0 < a < b$ là các số nguyên. Phép chia dài $a$ cho $b$ sinh ra các số dư $r_0 = a$ và $r_{k+1}$, là số dư của $10 r_k$ khi chia cho $b$, cùng các chữ số $d_{k+1} = \lfloor 10 r_k / b \rfloor$ của $a/b = 0.d_1 d_2 d_3 \ldots$.

1. Chứng minh rằng nếu không có số dư nào bằng 0, thì có hai số trong $r_0, \dots, r_{b-1}$ bằng nhau.
2. Suy ra rằng kể từ một vị trí nào đó, khai triển thập phân của $a/b$ hoặc kết thúc, hoặc lặp lại một khối gồm không quá $b - 1$ chữ số.
3. Tìm khối lặp lại của $1/7$ và của $1/13$. Chứng minh rằng cận $b - 1$ đạt được với $b = 7$.
:::

::: exercise exr:pig-rational-dirichlet {level=2}
Cho $\alpha = a/b$ là một số hữu tỉ với $b \ge 1$.

1. Chứng minh rằng với một phân số $p/q \ne a/b$ với $q \ge 1$, ta có $\lvert \alpha - p/q \rvert \ge 1/(bq)$.
2. Suy ra rằng chỉ có hữu hạn số hữu tỉ $p/q$, viết dưới dạng tối giản, thỏa mãn $\lvert \alpha - p/q \rvert < 1/q^2$.
3. Dùng phần 2 và @cor:pig-dirichlet-infinite để chứng minh rằng một số thực $\alpha$ là số vô tỉ khi và chỉ khi có vô hạn số hữu tỉ $p/q$ thỏa mãn $\lvert \alpha - p/q \rvert < 1/q^2$.
:::

::: exercise exr:pig-patience-code {level=2 compute=true}
Viết một chương trình cho @alg:patience-sorting, như `Patience` trong `examples/D1/lis`.

1. Kiểm thử nó bằng cách so sánh với quy tắc $O(N^2)$ của các nhãn Seidenberg trên mọi hoán vị của $1, \dots, 7$ và trên các dãy ngẫu nhiên.
2. Sửa một phép so sánh để chương trình tìm được một dãy con không giảm dài nhất, cho các dãy có số hạng lặp lại.
3. Đo thời gian chạy trên các hoán vị ngẫu nhiên của $10^6$ số. So sánh độ dài với $2\sqrt{10^6} = 2000$.
:::

::: exercise exr:pig-lean {level=2 lean=true}
Trong Lean với Mathlib, `Fintype.exists_ne_map_eq_of_card_lt` nói rằng nếu hàm `f : α → β` có `Fintype.card β < Fintype.card α` thì `f x = f y` với hai phần tử `x ≠ y` nào đó. Định lý `Fintype.card_le_of_injective` nói rằng `Fintype.card α ≤ Fintype.card β` khi `f` là đơn ánh. Định lý `Finite.exists_infinite_fiber` nói rằng một ánh xạ từ một kiểu vô hạn vào một kiểu hữu hạn có một thớ vô hạn.

1. Phát biểu và chứng minh trong Lean rằng mỗi hàm `f : Fin 13 → Fin 12` đều thỏa mãn `f a = f b` với hai phần tử `a ≠ b` nào đó: trong 13 người, có hai người có sinh nhật trong cùng một tháng.
2. Phát biểu và chứng minh rằng không có `f : Fin (n + 1) → Fin n` nào là đơn ánh.
3. Phát biểu và chứng minh rằng mỗi hàm `f : ℕ → Fin 10` đều có một thớ `f ⁻¹' {d}` vô hạn, như với các chữ số của $\pi$ ở Mục 6.
:::

::: lean exr:pig-lean
:::

::: exercise exr:pig-erdos-szekeres-full {level=3 source=erdos1935}
1. Cho $a_1, \dots, a_N$ là các số thực, không nhất thiết đôi một khác nhau, với $N = rs + 1$. Chứng minh rằng có một dãy con không giảm độ dài $r + 1$, hoặc một dãy con giảm ngặt độ dài $s + 1$.
2. Cho $a_1, \dots, a_{rs}$ là các số đôi một khác nhau, không có dãy con tăng nào độ dài $r + 1$ và không có dãy con giảm nào độ dài $s + 1$. Chứng minh rằng mỗi cặp $(u, d)$ với $1 \le u \le r$ và $1 \le d \le s$ là nhãn của đúng một vị trí.
3. Chứng minh rằng một dãy gồm 101 số đôi một khác nhau có một dãy con đơn điệu độ dài 11. Hãy cho một dãy gồm 100 số đôi một khác nhau không có dãy con đơn điệu nào độ dài 11.
4. Lấy $rs + 1$ điểm trong mặt phẳng, không có hai điểm nào cùng hoành độ $x$ hoặc cùng tung độ $y$. Chứng minh rằng có $r + 1$ điểm nằm trên đồ thị của một hàm tăng hoặc $s + 1$ điểm nằm trên đồ thị của một hàm giảm.
:::

::: exercise exr:pig-dirichlet-full {level=3 source=hardy2008}
1. Chứng minh rằng nếu $\alpha$ là số vô tỉ thì bất đẳng thức của @thm:dirichlet-approximation là ngặt: $\lvert q\alpha - p \rvert < 1/(n + 1)$.
2. Chứng minh rằng không thể làm tốt hơn cận $1/(n + 1)$: với $\alpha = 1/(n + 1)$, mọi $q$ với $1 \le q \le n$ và mọi số nguyên $p$ đều cho $\lvert q\alpha - p \rvert \ge 1/(n + 1)$.
3. Cho $\alpha$ và $\beta$ là các số thực và $n \ge 1$. Chứng minh rằng tồn tại một số nguyên $q$ với $1 \le q \le n^2$ và các số nguyên $p$ và $p'$ sao cho $\lvert q\alpha - p \rvert < 1/n$ và $\lvert q\beta - p' \rvert < 1/n$. (Gợi ý: dùng các điểm $(k\alpha - \lfloor k\alpha \rfloor, k\beta - \lfloor k\beta \rfloor)$ trong một hình vuông đơn vị, như trong @ex:pig-square-points.)
:::

::: exercise exr:pig-random-lis {level=4 source=vershik1977}
Cho $\pi$ là một hoán vị ngẫu nhiên của $1, \dots, n$, trong đó mọi hoán vị trong $n!$ hoán vị đều đồng khả năng. Gọi $L_n$ là độ dài của một dãy con tăng dài nhất của $\pi$, và $D_n$ là độ dài của một dãy con giảm dài nhất. Hãy dùng kỳ vọng $\mathbb{E}$ của một số đếm, như trong P1 Xác suất: kỳ vọng của một tổng các số đếm bằng tổng các kỳ vọng của chúng.

1. Gọi $X_k$ là số dãy con tăng độ dài $k$. Chứng minh rằng $\mathbb{E} X_k = \binom{n}{k}/k!$.
2. Chứng minh rằng $\Pr(L_n \ge k) \le \mathbb{E} X_k \le (e^2 n / k^2)^k$. (Gợi ý: $\binom{n}{k} \le n^k/k!$, và $k! \ge (k/e)^k$ vì $k^k/k!$ là một số hạng của chuỗi của $e^k$.) Suy ra rằng với mọi $\varepsilon > 0$, ta có $\mathbb{E} L_n \le (1 + \varepsilon) e \sqrt{n}$ với mọi $n$ đủ lớn.
3. Chứng minh rằng $L_n$ và $D_n$ có cùng phân phối, và theo @thm:erdos-szekeres, $L_n D_n \ge n$. Suy ra $\mathbb{E} L_n \ge \sqrt{n}$.
4. Chạy `MeanLongest` của `examples/D1/lis`, hoặc chương trình của bạn ở @exr:pig-patience-code, với $n = 10^2, 10^3, 10^4, 10^5$, rồi so sánh $\mathbb{E} L_n / \sqrt{n}$ với giới hạn 2 của Logan, Shepp, Vershik và Kerov.
:::

## Cùng trao đổi

- Nguyên lý chuồng bồ câu chứng minh được rằng có hai người trong một thành phố có cùng số sợi tóc, nhưng không chỉ ra được đó là ai. Một chứng minh không chỉ ra được gì có phải là một chứng minh đầy đủ không? Hãy so sánh với một chứng minh cho ra một thuật toán, như ở Mục 4.
- Trong mỗi ứng dụng của chương này, bước khó là chọn các hộp: các số dư, các phần lẻ, các hình vuông nhỏ, các nhãn cặp, các chồng bài. Hãy chọn hai ứng dụng và thảo luận xem làm thế nào một người có thể tìm ra các hộp đó.
- Sắp xếp patience là một trò chơi bài, đồng thời là một trong những thuật toán nhanh nhất cho bài toán của nó. Hãy thảo luận về những trò chơi hay câu đố khác ẩn chứa một thuật toán.
- @fig:monotone-subsequence và @exr:pig-random-lis cho thấy một hoán vị điển hình có các dãy con đơn điệu dài hơn nhiều so với trường hợp xấu nhất. Khi nào trường hợp xấu nhất quan trọng, và khi nào trường hợp điển hình quan trọng?
- Nguyên lý chuồng bồ câu vô hạn nói rằng có một chữ số xuất hiện vô hạn lần trong $\pi$, nhưng không ai biết đó là chữ số nào. Hãy thảo luận về những điều ta biết và những điều ta chưa biết về các chữ số của $\pi$.
