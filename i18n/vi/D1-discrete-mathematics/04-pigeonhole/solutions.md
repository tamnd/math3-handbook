---
title: Lời giải
source: content/D1-discrete-mathematics/04-pigeonhole/solutions.md
source_hash: "0412b41c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pig-principle
1. Sáu chiếc tất. Các hộp là 5 màu, và 6 chiếc tất trong 5 hộp buộc hai chiếc nằm cùng một hộp. Năm chiếc tất có năm màu khác nhau cho thấy 5 chiếc là không đủ.
2. Các hộp là năm cặp $\{1, 10\}, \{2, 9\}, \{3, 8\}, \{4, 7\}, \{5, 6\}$, mỗi cặp có tổng bằng 11. Sáu số trong năm cặp buộc hai số nằm cùng một cặp.
3. Các số $1, 3, 5, 7, 9$. @ex:pig-consecutive với $n = 5$ cần $n + 1 = 6$ số, mà ở đây chỉ có 5 số.
:::

::: answer chk:pig-general
1. $\lceil 7/3 \rceil = 3$, $\lceil 12/4 \rceil = 3$, $\lceil 0.01 \rceil = 1$ và $\lceil -2.7 \rceil = -2$.
2. Một năm có nhiều nhất 366 ngày và $400 > 366$, nên có hai học sinh cùng ngày sinh. Các ngày sinh nhật năm nay rơi vào 7 thứ trong tuần, nên có một thứ chứa ít nhất $\lceil 400/7 \rceil = 58$ ngày sinh nhật, vì $57 \cdot 7 = 399 < 400$.
3. Mười bảy lá bài. Các hộp là 4 chất, và $\lceil 17/4 \rceil = 5$. Mười sáu lá bài, mỗi chất bốn lá, cho thấy 16 lá là không đủ.
:::

::: answer chk:pig-classic
1. Trong $1, 1, 1, 1$, cả dãy có tổng bằng 4. Trong $2, 3, 2, 3$, các tổng riêng phần là $0, 2, 5, 7, 10$, với các số dư khi chia cho 4 là $0, 2, 1, 3, 2$. Các số dư bằng nhau của $s_1$ và $s_4$ cho khối $3, 2, 3$ có tổng bằng 8.
2. Chẳng hạn $9, 11, 12, 13, 14, 15, 16, 17, 19, 20$: thay 18 bằng 9. Trong các số không vượt quá 20 khác chính nó, số 9 chỉ là ước của 18, và không số nào trong danh sách là ước của 9.
3. Ta cần $\sqrt{2}/n \le 0.15$, tức là $n \ge \sqrt{2}/0.15 \approx 9.43$. Vậy $n = 10$ và cần $10^2 + 1 = 101$ điểm.
:::

::: answer chk:pig-dirichlet
1. $\sqrt{2} \approx 1.41421$, và $f_1, \dots, f_5 \approx 0.41, 0.83, 0.24, 0.66, 0.07$. Sáu hộp có độ dài $1/6 \approx 0.167$. Hộp thứ nhất chứa $f_0 = 0$ và $f_5 \approx 0.07$, và không hộp nào khác chứa hai số. Vậy $q = 5$, $p = \lfloor 5\sqrt{2} \rfloor = 7$, và $\lvert 5\sqrt{2} - 7 \rvert \approx 0.071 \le 1/6$.
2. $\lvert \sqrt{2} - 7/5 \rvert \approx 0.0142 < 0.04$ và $\lvert \sqrt{2} - 17/12 \rvert \approx 0.00245 < 1/144 \approx 0.00694$.
3. Các số $f_0, \dots, f_n$ chỉ là $n + 1$ vật cho $n + 1$ hộp, và chúng có thể nằm ở các hộp khác nhau. Số 1 là vật thêm vào. Nó cũng xử lý trường hợp có một $f_k$ gần 1, như $f_7$ với $\pi$: khi đó $k\alpha$ gần số nguyên ngay trên nó.
:::

::: answer chk:pig-monotone
1. Các nhãn là $(1, 1), (1, 2), (2, 1), (3, 1), (4, 1), (2, 2), (4, 2)$. Giá trị $u$ lớn nhất là 4, tại các số hạng 9 và 6. Đi ngược từ 9 qua các nhãn $u = 3, 2, 1$, ta được $3, 4, 5, 9$.
2. Các chồng, đọc từ dưới lên, là $3, 1$, rồi $4, 2$, rồi $5$, rồi $9, 6$. Có 4 chồng, và các liên kết ngược từ 6 cho $1, 4, 5, 6$.
3. Chẳng hạn $3, 2, 1, 6, 5, 4, 9, 8, 7$, tức các khối với $r = s = 3$.
:::

::: answer chk:pig-infinite
1. Các hộp là 7 số dư $0, 1, \dots, 6$. Theo @thm:pigeonhole-infinite, có một số dư là số dư của vô hạn số nguyên trong các số đã cho.
2. Không. Ánh xạ $f(n) = n$ từ tập các số nguyên dương vào chính nó có mọi thớ đều có cỡ 1.
3. $a_1 = -1$ và mọi số hạng sau đều lớn hơn, nên $c_1$ là lên và $S_1 = \{2, 3, \dots\}$. Tiếp theo $i_2 = 2$, $a_2 = 1/2$, và mọi số hạng sau đều không quá $1/4$, nên $c_2$ là xuống và $S_2 = \{3, 4, \dots\}$. Tiếp theo $i_3 = 3$, $a_3 = -1/3$, và mọi số hạng sau đều lớn hơn, nên $c_3$ là lên. Các màu tiếp tục xen kẽ, với $i_k = k$. Cả hai màu đều xuất hiện vô hạn lần. Màu lên cho dãy con tăng $-1, -1/3, -1/5, \dots$, và màu xuống cho $1/2, 1/4, 1/6, \dots$.
:::

## Bài tập

::: solution exr:pig-direct
1. Bốn chiếc tất: 3 màu là các hộp. Để chắc chắn có hai chiếc tất đen, bạn cần 22 chiếc, vì 20 chiếc đầu tiên có thể là toàn bộ số tất trắng và tất đỏ.
2. Các sinh viên là các vật và 11 điểm số là các hộp. Vì $\lceil 30/11 \rceil = 3$, có một điểm số mà ít nhất 3 sinh viên cùng đạt.
3. Các hộp là 4 số dư khi chia cho 4, như trong @ex:pig-remainders.
4. Các hộp là chẵn và lẻ. Hai trong 3 số nguyên có cùng tính chẵn lẻ, và tổng của hai số cùng tính chẵn lẻ là số chẵn.
:::

::: solution exr:pig-ceiling
1. $1$, $6$, $0$ và $4$.
2. Đặt $k = \lfloor -x \rfloor$, khi đó $k \le -x < k + 1$. Suy ra $-k - 1 < x \le -k$. Vậy $-k$ là một số nguyên lớn hơn hoặc bằng $x$, còn số nguyên nhỏ hơn liền trước nó là $-k - 1$ thì nhỏ hơn $x$. Do đó $-k$ là số nguyên nhỏ nhất lớn hơn hoặc bằng $x$, tức là $\lceil x \rceil = -k$.
3. Viết $m = qn + r$ với $0 \le r < n$. Nếu $r = 0$ thì $\lceil m/n \rceil = q$, và $(m + n - 1)/n = q + (n - 1)/n$ có phần nguyên bằng $q$. Nếu $r \ge 1$ thì $\lceil m/n \rceil = q + 1$, và $(m + n - 1)/n = q + 1 + (r - 1)/n$ với $0 \le (r - 1)/n < 1$, nên phần nguyên bằng $q + 1$.
4. Với số nguyên $k$, bất đẳng thức $kn \ge m$ đúng khi và chỉ khi $k \ge m/n$, và theo @def:pig-ceiling, số nguyên nhỏ nhất như thế là $\lceil m/n \rceil$. Vậy kết luận “có một hộp chứa ít nhất $k$ vật” suy ra từ @thm:pigeonhole-general ngay khi $(k - 1)n < m$. Trong thực hành, ta kiểm tra bất đẳng thức này: nếu mỗi hộp chứa nhiều nhất $k - 1$ vật, thì có nhiều nhất $(k - 1)n$ vật.
:::

::: solution exr:pig-patience-hand
1. Các chồng, đọc từ dưới lên, là $5, 2, 1$, rồi $8, 6, 3$, rồi $6, 4$, rồi $9, 7$. Số hạng 7 được đặt lên chồng thứ tư khi lá trên cùng của chồng thứ ba là số 6 thứ hai. Số 6 đó được đặt lên chồng thứ ba khi lá trên cùng của chồng thứ hai là 3, và 3 được đặt lên chồng thứ hai khi lá trên cùng của chồng thứ nhất là 2. Vậy các liên kết ngược cho $2, 3, 6, 7$, có độ dài 4.
2. Dãy đã đổi dấu cũng cho 4 chồng: $-5, -8, -9$, rồi $-2, -6, -6, -7$, rồi $-3, -4$, rồi $-1$. Một dãy con tăng của dãy đã đổi dấu là một dãy con giảm của dãy ban đầu, nên dãy con giảm dài nhất của dãy ban đầu có độ dài 4, chẳng hạn $8, 6, 3, 1$.
3. Một chồng nghĩa là dãy con tăng dài nhất có độ dài 1, nên mỗi số hạng nhỏ hơn mọi số hạng đứng trước: chỉ có $N, N - 1, \dots, 1$. $N$ chồng nghĩa là có một dãy con tăng độ dài $N$: chỉ có $1, 2, \dots, N$.
:::

::: solution exr:pig-party
Mỗi người có từ $0$ đến $n - 1$ người bạn trong bữa tiệc. Nếu có người có $n - 1$ người bạn, thì người đó là bạn của tất cả mọi người, nên không ai có 0 người bạn. Vậy số bạn của mọi người nằm trong $\{0, \dots, n - 2\}$ hoặc trong $\{1, \dots, n - 1\}$, một tập gồm $n - 1$ giá trị. Có $n$ người, nên có hai người có cùng số bạn.
:::

::: solution exr:pig-sum-pairs
1. Các hộp là $n$ cặp $\{1, 2n\}, \{2, 2n - 1\}, \dots, \{n, n + 1\}$, mỗi cặp có tổng bằng $2n + 1$. Hai trong $n + 1$ số nằm cùng một cặp. Trong $n$ số $1, \dots, n$, không có hai số nào có tổng lớn hơn $2n - 1$.
2. Các hộp là $n - 1$ cặp $\{k, 2n - k\}$ với $1 \le k \le n - 1$, có tổng bằng $2n$, và hai tập $\{n\}$ và $\{2n\}$. Đó là $n + 1$ hộp. Hai trong $n + 2$ số nằm cùng một hộp, và vì chúng khác nhau, hộp đó là một cặp. Trong $n + 1$ số $n, n + 1, \dots, 2n$, không có hai số nào có tổng bằng $2n$, vì hai số khác nhau bất kỳ có tổng ít nhất là $2n + 1$.
3. Các hộp là các số dư khi chia cho 10, gộp thành $\{0\}, \{5\}, \{1, 9\}, \{2, 8\}, \{3, 7\}, \{4, 6\}$. Đó là 6 hộp, nên có hai trong 7 số nguyên có số dư nằm cùng một hộp. Nếu hai số dư bằng nhau, hiệu chia hết cho 10. Nếu chúng là $r$ và $10 - r$, tổng chia hết cho 10.
:::

::: solution exr:pig-triangle-points
1. Các đoạn thẳng nối trung điểm các cạnh chia tam giác thành 4 tam giác đều cạnh $1/2$. Một điểm nằm trên đường chia thuộc hai tam giác nhỏ; ta xếp nó vào một trong hai. Hai trong 5 điểm nằm cùng một tam giác nhỏ. Khoảng cách giữa hai điểm của một tam giác không vượt quá cạnh dài nhất của nó, vì điểm của tam giác xa một điểm cho trước nhất là một đỉnh. Vậy khoảng cách đó không quá $1/2$.
2. Chia mỗi cạnh thành $n$ phần bằng nhau và kẻ qua các điểm chia các đường thẳng song song với các cạnh. Các hàng của lưới chia chứa $1, 3, 5, \dots, 2n - 1$ tam giác cạnh $1/n$, nên có $n^2$ tam giác như thế. Như ở phần 1, hai trong $n^2 + 1$ điểm nằm cùng một tam giác nhỏ.
3. Đúng. Ba đỉnh và tâm là 4 điểm. Hai đỉnh cách nhau 1, và tâm cách mỗi đỉnh $1/\sqrt{3} \approx 0.577$, nên mọi khoảng cách đều lớn hơn $1/2$.
:::

::: solution exr:pig-lattice-midpoint
1. Trung điểm của $(x_1, y_1)$ và $(x_2, y_2)$ là một điểm nguyên khi và chỉ khi $x_1 + x_2$ và $y_1 + y_2$ đều chẵn, tức là $x_1$ và $x_2$ cùng tính chẵn lẻ, và $y_1$ và $y_2$ cũng vậy. Các hộp là 4 kiểu chẵn lẻ (chẵn, chẵn), (chẵn, lẻ), (lẻ, chẵn), (lẻ, lẻ). Hai trong 5 điểm có cùng kiểu.
2. $(0, 0), (1, 0), (0, 1), (1, 1)$: chúng có 4 kiểu khác nhau.
3. Chín điểm. Trong không gian có 8 kiểu chẵn lẻ, và 8 đỉnh của hình lập phương đơn vị cho thấy 8 điểm là không đủ.
:::

::: solution exr:pig-decimal-period
1. Nếu không có số dư nào bằng 0, các số dư nằm trong $\{1, \dots, b - 1\}$. $b$ số dư $r_0, \dots, r_{b-1}$ nằm trong $b - 1$ hộp, nên có hai số bằng nhau.
2. Nếu có $r_k = 0$, mọi số dư và chữ số sau đó đều bằng 0, và khai triển kết thúc. Nếu không, lấy $r_i = r_j$ với $i < j \le b - 1$. Vì $r_{k+1}$ và $d_{k+1}$ chỉ phụ thuộc vào $r_k$, ta có $r_{i+t} = r_{j+t}$ và $d_{i+1+t} = d_{j+1+t}$ với mọi $t \ge 0$. Vậy kể từ vị trí $i + 1$, các chữ số lặp lại khối $d_{i+1} \cdots d_j$ có độ dài $j - i \le b - 1$.
3. $1/7 = 0.142857\,142857\ldots$ lặp lại $142857$, một khối gồm $6 = 7 - 1$ chữ số; các số dư $1, 3, 2, 6, 4, 5$ là tất cả các số dư khác 0. $1/13 = 0.076923\,076923\ldots$ lặp lại một khối gồm 6 chữ số, ít hơn 12.
:::

::: solution exr:pig-rational-dirichlet
1. $\lvert a/b - p/q \rvert = \lvert aq - bp \rvert/(bq)$, và $aq - bp$ là một số nguyên khác 0, nên giá trị tuyệt đối của nó ít nhất là 1.
2. Giả sử $p/q \ne a/b$, viết dưới dạng tối giản, thỏa mãn bất đẳng thức. Theo phần 1, $1/(bq) \le \lvert \alpha - p/q \rvert < 1/q^2$, nên $q < b$. Với mỗi $q$ như thế, số nguyên $p$ thỏa mãn $\lvert q\alpha - p \rvert < 1/q \le 1$, nên có nhiều nhất hai giá trị của $p$. Cùng với chính $a/b$, ta được hữu hạn số hữu tỉ.
3. Nếu $\alpha$ là số vô tỉ, @cor:pig-dirichlet-infinite cho vô hạn số như thế. Nếu $\alpha$ là số hữu tỉ, phần 2 cho thấy chỉ có hữu hạn số.
:::

::: solution exr:pig-patience-code
1. Hàm `Patience` của `examples/D1/lis` là một chương trình như vậy. Phép kiểm thử của nó so sánh nó với `LongestBrute`, tức quy tắc $O(N^2)$, trên mọi hoán vị của không quá 8 số và trên các dãy ngẫu nhiên có số hạng lặp lại.
2. Đặt $x$ lên chồng ngoài cùng bên trái có lá trên cùng lớn hơn $x$, thay vì lớn hơn hoặc bằng $x$: trong chương trình, tìm theo điều kiện `a[tops[j]] > x`. Khi đó các số hạng bằng nhau đi vào các chồng mới ở bên phải, mỗi chồng giảm ngặt từ dưới lên, và các liên kết ngược trỏ tới một số hạng không lớn hơn $x$. Chứng minh của @prop:patience-sorting vẫn đúng khi thay “tăng” bằng “không giảm”.
3. Thời gian chạy là $O(N \log N)$; trong Go, nó mất chưa tới một giây với $N = 10^6$. Độ dài vào khoảng 1980, thấp hơn 2000 một chút, vì giá trị trung bình của $L_N$ tiến tới $2\sqrt{N}$ từ phía dưới.
:::

::: solution exr:pig-lean
```lean
import Mathlib

theorem two_same_month (f : Fin 13 → Fin 12) : ∃ a b, a ≠ b ∧ f a = f b :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)

theorem not_injective_succ (n : ℕ) (f : Fin (n + 1) → Fin n) :
    ¬ Function.Injective f := by
  intro hf
  have h := Fintype.card_le_of_injective f hf
  simp at h

theorem infinite_digit (f : ℕ → Fin 10) : ∃ d : Fin 10, (f ⁻¹' {d}).Infinite := by
  obtain ⟨d, hd⟩ := Finite.exists_infinite_fiber f
  exact ⟨d, Set.infinite_coe_iff.mp hd⟩
```
Trong chứng minh thứ hai, `h` nói rằng $n + 1 \le n$ sau khi `simp` viết lại hai lực lượng, và `simp` biến nó thành một mâu thuẫn. Trong chứng minh thứ ba, `Finite.exists_infinite_fiber` cho một kiểu vô hạn, và `Set.infinite_coe_iff` biến nó thành một tập vô hạn.
:::

::: solution exr:pig-erdos-szekeres-full
1. Gọi $u_i$ là độ dài của một dãy con không giảm dài nhất kết thúc tại $a_i$, và $d_i$ là độ dài của một dãy con giảm ngặt dài nhất kết thúc tại $a_i$. Với $i < j$, hoặc $a_i \le a_j$, và khi đó $u_j > u_i$, hoặc $a_i > a_j$, và khi đó $d_j > d_i$. Vậy các nhãn đôi một khác nhau, và chứng minh của @thm:erdos-szekeres vẫn đúng.
2. Chứng minh cho thấy $rs$ nhãn đôi một khác nhau và nằm trong tập $\{1, \dots, r\} \times \{1, \dots, s\}$ gồm $rs$ cặp. Một đơn ánh giữa hai tập hữu hạn cùng số phần tử là một song ánh (F1 Chương 10), nên mỗi cặp là nhãn của đúng một vị trí.
3. $101 = 10 \cdot 10 + 1$, nên @thm:erdos-szekeres với $r = s = 10$ cho một dãy con đơn điệu độ dài 11. Dãy $10, 9, \dots, 1, \ 20, 19, \dots, 11, \ \dots, \ 100, 99, \dots, 91$ gồm mười khối giảm không có dãy con như thế.
4. Sắp xếp các điểm theo tọa độ $x$ của chúng, $x_1 < x_2 < \dots < x_N$, rồi áp dụng định lý cho các số đôi một khác nhau $y_1, \dots, y_N$. Một dãy con tăng $y_{i_1} < \dots < y_{i_{r+1}}$ cho các điểm đi lên từ trái sang phải, và đường gấp khúc qua các điểm đó, kéo dài ở hai đầu bằng các đường thẳng có hệ số góc 1, là đồ thị của một hàm tăng. Trường hợp giảm làm tương tự.
:::

::: solution exr:pig-dirichlet-full
1. Hai số trong cùng một hộp $[j/(n+1), (j+1)/(n+1))$ cách nhau ít hơn $1/(n + 1)$. Dấu bằng chỉ có thể xảy ra ở hộp cuối, là hộp đóng, với cặp $f_k$ và 1 trong đó $f_k = n/(n + 1)$. Ở đây $k \ge 1$, vì $f_0 = 0$. Khi đó $k\alpha = \lfloor k\alpha \rfloor + n/(n + 1)$ là số hữu tỉ, và do đó $\alpha$ cũng vậy.
2. Với $1 \le q \le n$, số $q\alpha = q/(n + 1)$ nằm giữa $1/(n + 1)$ và $n/(n + 1)$. Khoảng cách từ nó tới 0 là $q/(n + 1) \ge 1/(n + 1)$, khoảng cách từ nó tới 1 là $(n + 1 - q)/(n + 1) \ge 1/(n + 1)$, và mọi số nguyên khác đều ở xa hơn.
3. Gọi $P_k$ là điểm $(k\alpha - \lfloor k\alpha \rfloor, \ k\beta - \lfloor k\beta \rfloor)$ với $k = 0, 1, \dots, n^2$. $n^2 + 1$ điểm này nằm trong $[0, 1)^2$, là hợp của $n^2$ hình vuông $[i/n, (i+1)/n) \times [j/n, (j+1)/n)$. Có hai điểm $P_k$ và $P_l$ với $k > l$ nằm cùng một hình vuông. Đặt $q = k - l$, $p = \lfloor k\alpha \rfloor - \lfloor l\alpha \rfloor$ và $p' = \lfloor k\beta \rfloor - \lfloor l\beta \rfloor$. Khi đó $1 \le q \le n^2$, và hai tọa độ của $P_k - P_l$ là $q\alpha - p$ và $q\beta - p'$, mỗi tọa độ có giá trị tuyệt đối nhỏ hơn $1/n$.
:::

::: solution exr:pig-random-lis
1. Với một tập $I$ gồm $k$ vị trí, các giá trị của $\pi$ trên $I$ xuất hiện theo mỗi thứ tự trong $k!$ thứ tự của chúng với cùng số lần. Lý do là việc hoán vị $k$ giá trị này giữa các vị trí của $I$ là một song ánh trên tập các hoán vị. Vậy các giá trị tăng dần với xác suất $1/k!$. Có $\binom{n}{k}$ tập $I$, và kỳ vọng của tổng các số đếm là $\binom{n}{k}/k!$.
2. Nếu $L_n \ge k$ thì $X_k \ge 1$. Vì $X_k \ge 0$, ta có $\Pr(X_k \ge 1) \le \mathbb{E} X_k$. Tiếp theo, $\binom{n}{k}/k! \le n^k/(k!)^2 \le n^k e^{2k}/k^{2k} = (e^2 n/k^2)^k$. Cố định $\varepsilon > 0$, đặt $k = \lceil (1 + \varepsilon/2) e\sqrt{n} \rceil$ và $\theta = (1 + \varepsilon/2)^{-2} < 1$. Khi đó $e^2 n/k^2 \le \theta$, nên $\Pr(L_n \ge k) \le \theta^k \le \theta^{e\sqrt{n}}$. Vì $L_n \le n$, ta có $L_n \le (k - 1) + n$ khi $L_n \ge k$, và $L_n \le k - 1$ trong trường hợp còn lại. Vậy
$$ \mathbb{E} L_n \le (k - 1) + n\theta^{e\sqrt{n}} \le (1 + \varepsilon/2) e\sqrt{n} + n\theta^{e\sqrt{n}} . $$
Số hạng cuối dần tới 0, vì $\theta^{e\sqrt{n}}$ giảm nhanh hơn mọi lũy thừa của $n$. Vậy $\mathbb{E} L_n \le (1 + \varepsilon) e\sqrt{n}$ với mọi $n$ đủ lớn.
3. Đặt $\pi'(i) = \pi(n + 1 - i)$. Ánh xạ $\pi \mapsto \pi'$ là một song ánh trên tập các hoán vị, nên $\pi'$ cũng là một hoán vị ngẫu nhiên. Các dãy con tăng của $\pi'$ là các dãy con giảm của $\pi$ đọc ngược lại, nên $D_n(\pi) = L_n(\pi')$, và $D_n$ có cùng phân phối với $L_n$. Nếu $n \ge L_n D_n + 1$, thì @thm:erdos-szekeres với $r = L_n$ và $s = D_n$ sẽ cho một dãy con đơn điệu dài hơn, nên $L_n D_n \ge n$. Khi đó $L_n + D_n \ge 2\sqrt{L_n D_n} \ge 2\sqrt{n}$, và $\mathbb{E} L_n = \mathbb{E}(L_n + D_n)/2 \ge \sqrt{n}$.
4. Với 200 hoán vị cho mỗi $n$ đến $10^4$, 50 hoán vị cho $10^5$, và hạt giống 7, `MeanLongest` cho các giá trị trung bình $16.8$, $58.2$, $192.4$ và $620.2$, cùng các tỉ số $1.68$, $1.84$, $1.92$ và $1.96$. Tỉ số tăng chậm tới 2, nằm giữa các cận 1 và $e \approx 2.72$ của phần 2 và phần 3. Năm 1999, J. Baik, P. Deift và K. Johansson chứng minh rằng $\mathbb{E} L_n$ xấp xỉ $2\sqrt{n} - 1.77\, n^{1/6}$, điều này giải thích vì sao tỉ số tiến tới 2 chậm như vậy [@aldous1999].
:::
