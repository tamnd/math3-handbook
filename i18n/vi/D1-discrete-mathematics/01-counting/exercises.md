---
title: Bài tập
source: content/D1-discrete-mathematics/01-counting/exercises.md
source_hash: "0b763669"
translator: agent
reviewed_by: ""
---

::: exercise exr:cnt-plates {level=1}
Một quốc gia làm biển số xe gồm 3 chữ cái, tiếp theo là 3 chữ số. Quốc gia đó không dùng các chữ cái I và O, vì chúng trông giống 1 và 0.

1. Có bao nhiêu biển số?
2. Có bao nhiêu biển số nếu chữ số đầu tiên không được là 0?
3. Có bao nhiêu biển số có ba chữ cái giống nhau?
:::

::: exercise exr:cnt-passwords {level=1}
Một mật khẩu là một từ trên 36 ký hiệu từ a đến z và từ 0 đến 9.

1. Có bao nhiêu mật khẩu độ dài 6?
2. Trong số đó, có bao nhiêu mật khẩu chứa ít nhất một chữ số?
3. Có bao nhiêu mật khẩu có độ dài 6, 7 hoặc 8?
:::

::: exercise exr:cnt-menu {level=1}
Một nhà hàng có 4 món khai vị, 6 món chính và 3 món tráng miệng.

1. Một bữa ăn gồm một món chính, có hoặc không có món khai vị, và có hoặc không có món tráng miệng. Có bao nhiêu bữa ăn?
2. Có bao nhiêu bữa ăn gồm đúng hai món, trong đó có một món chính?
3. Bạn đã dùng quy tắc nào ở mỗi bước?
:::

::: exercise exr:cnt-functions-small {level=1}
1. Hãy viết tất cả các hàm từ $[3]$ tới $\{a, b\}$ dưới dạng các từ độ dài 3.
2. Có bao nhiêu hàm trong số đó nhận cả hai giá trị $a$ và $b$?
3. Có bao nhiêu hàm từ $[2]$ tới $[3]$ nhận hai giá trị khác nhau? Hãy vẽ chúng như trong @fig:function-arrows.
:::

::: exercise exr:cnt-bits {level=1}
Đếm các từ nhị phân độ dài 8

1. bắt đầu và kết thúc bằng 1;
2. có đúng một chữ số 1;
3. đọc từ trái sang phải và từ phải sang trái đều như nhau.
:::

::: exercise exr:cnt-divisors {level=2}
Cho $n = p_1^{a_1} p_2^{a_2} \cdots p_k^{a_k}$, với các số nguyên tố $p_i$ khác nhau và các số mũ $a_i \ge 1$.

1. Chứng minh rằng số ước dương của $n$ là $d(n) = (a_1 + 1)(a_2 + 1) \cdots (a_k + 1)$. Hãy gọi tên song ánh mà bạn dùng.
2. Tính $d(360)$.
3. Tìm số $n$ nhỏ nhất có $d(n) = 12$.
:::

::: exercise exr:cnt-even-subsets {level=2}
1. Chứng minh lại @prop:cnt-even-odd, lần này bằng quy nạp theo $n$.
2. Chứng minh rằng, với $n \ge 1$, đúng một nửa số tập con của $[n]$ có tổng các phần tử là số chẵn. (Tập rỗng có tổng bằng 0.)
:::

::: exercise exr:cnt-distinct-digits-four {level=2}
Đếm các số có bốn chữ số (từ 1000 đến 9999)

1. có bốn chữ số khác nhau;
2. có bốn chữ số khác nhau và là số chẵn;
3. có bốn chữ số khác nhau, trong đó có một chữ số là 7.
:::

::: exercise exr:cnt-handshake-parity {level=2}
1. Xếp 10 người ngồi tại các vị trí $0, 1, \dots, 9$ quanh một bàn tròn. Mỗi người $i$ bắt tay với những người ở vị trí $i + 1$, $i - 1$ và $i + 5$, các vị trí được lấy theo modulo 10. Chứng minh rằng mỗi người bắt tay đúng 3 lần.
2. Với những $n \ge 1$ nào thì $n$ người có thể bắt tay nhau sao cho mỗi người bắt tay đúng 3 lần? Hãy chứng minh câu trả lời của bạn.
:::

::: exercise exr:cnt-divisor-sum {level=2}
Gọi $\sigma(k)$ là tổng các ước dương của $k$. Chứng minh bằng phương pháp đếm bằng hai cách rằng
$$ \sigma(1) + \sigma(2) + \dots + \sigma(n) = \sum_{j=1}^{n} j \Bigl\lfloor \frac{n}{j} \Bigr\rfloor , $$
và kiểm tra công thức với $n = 6$.
:::

::: exercise exr:cnt-committee-pairs {level=2}
Một câu lạc bộ có 9 thành viên có 12 ủy ban, mỗi ủy ban 3 thành viên, và mỗi cặp thành viên ngồi chung đúng một ủy ban.

1. Chứng minh rằng mọi thành viên đều ngồi trong cùng một số $r$ ủy ban, và tìm $r$. (Gợi ý: cố định một thành viên và đếm các cặp gồm thành viên đó với một thành viên khác.)
2. Kiểm tra số cặp thành viên theo hai cách: có $9 \cdot 8 / 2 = 36$ cặp, và mỗi ủy ban chứa 3 cặp.
:::

::: exercise exr:cnt-sum-k-subsets {level=3}
Gọi $s(n, k)$ là số tập con $k$ phần tử của $[n]$. Chứng minh rằng
$$ \sum_{k=0}^{n} k \, s(n, k) = n \, 2^{n-1} $$
bằng cách đếm theo hai cách các cặp $(x, S)$ với $x \in S \subseteq [n]$.
:::

::: exercise exr:cnt-onto-two {level=3}
1. Chứng minh rằng với $m \ge 1$, có $2^m - 2$ toàn ánh từ $[m]$ lên $\{a, b\}$.
2. Có bao nhiêu hàm từ $[m]$ tới $\{a, b, c\}$ nhận đúng hai giá trị?
3. Dùng quy tắc cộng cùng các phần 1 và 2 để tìm số toàn ánh từ $[m]$ lên $\{a, b, c\}$.
:::

::: exercise exr:cnt-subset-pairs {level=3}
Chứng minh rằng số cặp $(A, B)$ với $A \subseteq B \subseteq [n]$ là $3^n$. (Gợi ý: gán cho mỗi phần tử một trong ba nhãn.) Có bao nhiêu cặp $(A, B)$ các tập con của $[n]$ có $A \cap B = \varnothing$?
:::

::: exercise exr:cnt-brute-force {level=3 compute=true}
Hãy viết một chương trình liệt kê tất cả các hàm từ $[m]$ tới $[n]$ theo phương pháp của @alg:cnt-enumerate-words. Với mỗi $m, n \le 6$, hãy đếm số hàm, số hàm nhận $n$ giá trị khác nhau, và số hàm nhận $m$ giá trị khác nhau. So sánh số đếm thứ nhất với @thm:count-functions, và số đếm thứ hai với câu trả lời của bạn ở @exr:cnt-onto-two cho $n = 2$ và $n = 3$. Gói `examples/D1/enumerate` có hàm `Functions(m, n)` để bạn bắt đầu.
:::

::: exercise exr:cnt-product-rule-lean {level=3 lean=true}
Trong Lean với Mathlib, `Fintype.card α` là số phần tử của một kiểu hữu hạn `α`, và `α × β` là kiểu các cặp. Định lý `Fintype.card_prod` nói rằng `Fintype.card (α × β) = Fintype.card α * Fintype.card β`.

1. Phát biểu quy tắc nhân cho ba kiểu hữu hạn `α`, `β`, `γ` và chứng minh nó bằng cách dùng `Fintype.card_prod` hai lần.
2. Định lý `Fintype.card_fun` nói rằng kiểu `α → β` các hàm có `Fintype.card β ^ Fintype.card α` phần tử. Hãy dùng nó để phát biểu @thm:count-functions cho `Fin m → Fin n`, và chứng minh bằng `simp`.
:::

::: lean exr:cnt-product-rule-lean
:::

::: exercise exr:cnt-permutation-matrices {level=4 source=anand1966}
Gọi $a_r(n)$ là số bảng $n \times n$ gồm các số 0 và 1 trong đó mỗi hàng và mỗi cột có đúng $r$ số 1.

1. Chứng minh rằng $a_1(n) = n!$, số các song ánh của $[n]$.
2. Chứng minh rằng $a_2(1) = 0$, $a_2(2) = 1$ và $a_2(3) = 6$.
3. Chứng minh rằng, với $a_2(0) = 1$,
$$ a_2(n) = \frac{n(n-1)}{2} \bigl( 2 a_2(n-1) + (n-1) a_2(n-2) \bigr) \qquad (n \ge 2) . $$
(Gợi ý: bỏ hàng đầu tiên, và cộng hai cột mà hàng đó có số 1 thành một cột. Xét các phần tử của cột mới đó.)
4. Tính $a_2(4)$, $a_2(5)$ và $a_2(6)$.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao $2^3 = 8$ vừa đếm các tập con của một tập ba phần tử, vừa đếm các từ nhị phân độ dài 3. Dùng @fig:subsets-bits.
- Hãy tìm một phép đếm trong đời sống hằng ngày, chẳng hạn số điện thoại, mã bưu chính hay mã của một ổ khóa, và thảo luận xem nó dùng quy tắc nào và bỏ qua điều gì.
- Phần mở đầu đã hỏi có bao nhiêu bộ đồ. Hãy thảo luận với một người bạn xem điều gì thay đổi nếu một số chiếc áo không hợp với một số chiếc quần.
- Chứng minh bằng song ánh có tốt hơn chứng minh bằng tính toán không? Hãy thảo luận, lấy các tập con chẵn và lẻ của @sec:double-counting làm ví dụ.
- Hãy xem @ex:cnt-soccer-ball và thử phép đếm đó trên một con xúc xắc, một hình chóp và một hình lăng trụ có hai đáy là hình lục giác.
