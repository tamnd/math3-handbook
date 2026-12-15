---
title: Lời giải
source: content/D1-discrete-mathematics/01-counting/solutions.md
source_hash: "ee1a57e3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cnt-meaning
1. Ánh xạ $k \mapsto k - 36$ là một song ánh từ phạm vi đó lên $[177]$, nên có $213 - 37 + 1 = 177$ số nguyên.
2. Các bội là $6j$ với $6j \le 500$, tức là $j \le 83$. Vậy có 83 bội.
3. Ánh xạ $k \mapsto 2k - 1$ từ $[50]$ tới tập các số lẻ từ 1 đến 99, với ánh xạ ngược $m \mapsto (m + 1)/2$.
:::

::: answer chk:cnt-sum
1. Có $5 + 7 + 3 = 15$ cách, theo quy tắc cộng.
2. Đếm các hình vuông theo độ dài cạnh: $16 + 9 + 4 + 1 = 30$.
3. Có 15 bội của 4 trong $[60]$, nên có $60 - 15 = 45$ số nguyên không là bội của 4.
:::

::: answer chk:cnt-product
1. $26 \cdot 26 \cdot 10^4 = 6{,}760{,}000$.
2. Mỗi chữ số là một trong các số 1, 3, 5, 7, 9, nên có $5^3 = 125$ số nguyên như thế.
3. Phép đếm $10 \cdot 9 \cdot 8$ cho phép chữ số đầu tiên bằng 0, và các từ như thế không phải là số nguyên có ba chữ số. Chữ số đầu tiên có 9 lựa chọn (từ 1 đến 9), chữ số thứ hai có 9 (mọi chữ số trừ chữ số đầu tiên), chữ số thứ ba có 8. Vậy số cần tìm là $9 \cdot 9 \cdot 8 = 648$.
:::

::: answer chk:cnt-functions
1. Có $4^3 = 64$ hàm từ tập 3 phần tử tới tập 4 phần tử, và $3^4 = 81$ hàm theo chiều ngược lại.
2. Đó là các tập con của $\{2, 3, 4, 5\}$, nên có $2^4 = 16$ tập.
3. Ba chữ cái ở giữa tự do, nên có $3^3 = 27$ từ.
:::

::: answer chk:cnt-double
1. Đếm các cặp (học sinh, môn học) mà học sinh học môn đó. Đếm theo học sinh có $30 \cdot 3 = 90$ cặp, đếm theo môn học có $18c$ cặp. Vậy có $c = 5$ môn học.
2. Phép lấy phần bù $S \mapsto [n] \setminus S$. Nó gửi một tập con 2 phần tử thành một tập con $(n-2)$ phần tử, và nó là ánh xạ ngược của chính nó.
3. $10 + 5 + 3 + 2 + 2 + 1 + 1 + 1 + 1 + 1 = 27$.
:::

::: answer chk:cnt-handshake
1. Mỗi người trong 6 người bắt tay 5 lần, nên $2\lvert H \rvert = 6 \cdot 5 = 30$ và có 15 cái bắt tay.
2. Không. Tổng $1 + 1 + 2 + 2 + 2 + 2 + 1 = 11$ là số lẻ, trong khi @eq:cnt-handshake nói rằng tổng đó phải chẵn.
3. Đếm các cặp (mặt, cạnh) mà cạnh nằm trên mặt. Đếm theo mặt có $3f$ cặp, đếm theo cạnh có $2 \cdot 12 = 24$ cặp. Vậy $f = 8$; khối đa diện này là hình bát diện.
:::

## Bài tập

::: solution exr:cnt-plates
1. Có 24 chữ cái được dùng, nên có $24^3 \cdot 10^3 = 13{,}824{,}000$ biển số.
2. $24^3 \cdot 9 \cdot 10 \cdot 10 = 12{,}441{,}600$.
3. Chữ cái là một trong 24 chữ cái, và các chữ số tự do: $24 \cdot 10^3 = 24{,}000$.
:::

::: solution exr:cnt-passwords
1. $36^6 = 2{,}176{,}782{,}336$.
2. Theo quy tắc phần bù, $36^6 - 26^6 = 2{,}176{,}782{,}336 - 308{,}915{,}776 = 1{,}867{,}866{,}560$.
3. Theo quy tắc cộng, $36^6 + 36^7 + 36^8 = 2{,}901{,}650{,}853{,}888$.
:::

::: solution exr:cnt-menu
1. Món khai vị là một trong 4 món hoặc không có, nên có 5 lựa chọn; món chính có 6; món tráng miệng là một trong 3 món hoặc không có, nên có 4 lựa chọn. Quy tắc nhân cho $5 \cdot 6 \cdot 4 = 120$ bữa ăn.
2. Một món chính và một món khai vị cho $6 \cdot 4 = 24$ bữa ăn, một món chính và một món tráng miệng cho $6 \cdot 3 = 18$ bữa ăn. Quy tắc cộng cho 42.
3. Phần 1 dùng quy tắc nhân, với “không có” là một lựa chọn thêm. Phần 2 dùng quy tắc nhân trong mỗi trường hợp và quy tắc cộng cho hai trường hợp, vốn rời nhau.
:::

::: solution exr:cnt-functions-small
1. $aaa$, $aab$, $aba$, $abb$, $baa$, $bab$, $bba$, $bbb$.
2. Tất cả trừ $aaa$ và $bbb$, nên có 6 hàm.
3. Giá trị tại 1 có 3 lựa chọn và giá trị tại 2 có 2 lựa chọn, nên có 6 hàm. Đó là các từ 12, 13, 21, 23, 31 và 32.
:::

::: solution exr:cnt-bits
1. Sáu chữ số ở giữa tự do: $2^6 = 64$.
2. Chữ số 1 nằm ở một trong 8 vị trí: 8.
3. Bốn chữ số đầu xác định cả từ, và chúng tự do: $2^4 = 16$.
:::

::: solution exr:cnt-divisors
1. Theo tính duy nhất của phân tích ra thừa số nguyên tố (F1, Chương 9), một ước dương của $n$ có dạng $p_1^{b_1} \cdots p_k^{b_k}$ với $0 \le b_i \le a_i$. Ánh xạ gửi ước đó tới từ $(b_1, \dots, b_k)$ là một song ánh lên $\{0, \dots, a_1\} \times \dots \times \{0, \dots, a_k\}$, và quy tắc nhân đếm tập này.
2. $360 = 2^3 \cdot 3^2 \cdot 5$, nên $d(360) = 4 \cdot 3 \cdot 2 = 24$.
3. Các cách viết 12 thành tích các thừa số không nhỏ hơn 2 là $12$, $6 \cdot 2$, $4 \cdot 3$ và $3 \cdot 2 \cdot 2$, và chúng cho các bộ số mũ $11$; $5, 1$; $3, 2$; $2, 1, 1$. Các số nhỏ nhất có các dạng này là $2^{11}$, $2^5 \cdot 3 = 96$, $2^3 \cdot 3^2 = 72$ và $2^2 \cdot 3 \cdot 5 = 60$. Vậy $n = 60$.
:::

::: solution exr:cnt-even-subsets
1. Với $n = 1$, $\varnothing$ là tập con chẵn và $\{1\}$ là tập con lẻ. Giả sử $[n]$ có $2^{n-1}$ tập con chẵn và $2^{n-1}$ tập con lẻ. Một tập con chẵn của $[n + 1]$ hoặc là một tập con chẵn của $[n]$, hoặc là một tập con lẻ của $[n]$ được thêm $n + 1$. Hai trường hợp này rời nhau, nên $[n + 1]$ có $2^{n-1} + 2^{n-1} = 2^n$ tập con chẵn, và $2^{n+1} - 2^n = 2^n$ tập con còn lại là lẻ.
2. Ánh xạ $t$ của @prop:cnt-even-odd cộng 1 vào tổng hoặc bớt 1 khỏi tổng, nên nó đổi tính chẵn lẻ của tổng. Như trong chứng minh của mệnh đề, $t$ ghép các tập con có tổng chẵn với các tập con có tổng lẻ thành từng cặp.
:::

::: solution exr:cnt-distinct-digits-four
1. $9 \cdot 9 \cdot 8 \cdot 7 = 4536$, như trong @ex:cnt-distinct-digits.
2. Chia theo chữ số cuối. Nếu chữ số cuối là 0, các chữ số còn lại cho $9 \cdot 8 \cdot 7 = 504$ số. Nếu chữ số cuối là 2, 4, 6 hoặc 8, chữ số đầu tiên có 8 lựa chọn (khác 0, khác chữ số cuối), rồi đến $8 \cdot 7$: $4 \cdot 8 \cdot 8 \cdot 7 = 1792$. Tổng cộng là 2296.
3. Không có chữ số 7 thì chữ số đầu tiên có 8 lựa chọn và các chữ số còn lại có $8 \cdot 7 \cdot 6$, nên có 2688 số. Theo quy tắc phần bù, $4536 - 2688 = 1848$.
:::

::: solution exr:cnt-handshake-parity
1. Theo modulo 10, các số $i + 1$, $i - 1$, $i + 5$ khác nhau từng đôi và khác $i$. Quy tắc này đối xứng: $j = i + 1$ khi và chỉ khi $i = j - 1$, và $j = i + 5$ khi và chỉ khi $i = j + 5$, vì $10 = 5 + 5$. Vậy các cái bắt tay được xác định tốt, và mỗi người có đúng ba người bắt tay đã nêu.
2. Đúng với các số chẵn $n \ge 4$. Nếu mỗi người trong $n$ người bắt tay 3 lần, thì tổng $3n$ là số chẵn theo @prop:handshake-count, nên $n$ chẵn, và $n \ge 4$ vì mỗi người cần 3 người khác. Ngược lại, với $n = 2m \ge 4$, xếp mọi người ngồi tại $0, \dots, n - 1$ và cho $i$ bắt tay với $i + 1$, $i - 1$ và $i + m$ theo modulo $n$. Như trong phần 1, đây là ba người khác nhau, vì $m \ne 1$ và $n \ne 2$.
:::

::: solution exr:cnt-divisor-sum
Gọi $R$ là tập các cặp $(k, j)$ trong $[n] \times [n]$ với $j$ là một ước của $k$, và cộng $j$ trên toàn bộ $R$. Theo hàng, hàng của $k$ cho $\sigma(k)$. Theo cột, cột của $j$ có $\lfloor n/j \rfloor$ cặp, mỗi cặp mang giá trị $j$. Chứng minh của @thm:double-counting dùng được cho tổng các giá trị cũng như cho các số đếm. Với $n = 6$: $1 + 3 + 4 + 7 + 6 + 12 = 33$, và $6 + 2 \cdot 3 + 3 \cdot 2 + 4 + 5 + 6 = 33$.
:::

::: solution exr:cnt-committee-pairs
1. Cố định một thành viên $x$ và đếm các cặp ($y$, ủy ban) với $y \ne x$ và cả $x$ lẫn $y$ đều thuộc ủy ban. Đếm theo $y$: mỗi thành viên trong 8 thành viên còn lại ngồi chung đúng một ủy ban với $x$, nên có 8 cặp. Đếm theo ủy ban: mỗi ủy ban trong $r$ ủy ban của $x$ có 2 thành viên khác, nên có $2r$ cặp. Do đó $r = 4$ với mọi thành viên. Để kiểm tra, số cặp (thành viên, ủy ban) là $9 \cdot 4 = 36 = 12 \cdot 3$.
2. Mỗi ủy ban chứa 3 cặp thành viên, và mỗi cặp nằm trong đúng một ủy ban, nên có $12 \cdot 3 = 36$ cặp, và $9 \cdot 8 / 2 = 36$.
:::

::: solution exr:cnt-sum-k-subsets
Đếm các cặp $(x, S)$ với $x \in S \subseteq [n]$. Với $S$ cố định có $\lvert S \rvert$ cách chọn $x$, nên số cặp là $\sum_S \lvert S \rvert = \sum_k k \, s(n, k)$. Với $x$ cố định, các tập $S$ chứa $x$ tương ứng song ánh với các tập con của $[n] \setminus \{x\}$ qua $S \mapsto S \setminus \{x\}$, nên có $2^{n-1}$ tập như thế, và số cặp là $n \, 2^{n-1}$.
:::

::: solution exr:cnt-onto-two
1. Có $2^m$ hàm tới $\{a, b\}$, và đúng 2 trong số đó không là toàn ánh: hai hàm hằng. Vậy có $2^m - 2$ toàn ánh.
2. Tập giá trị là $\{a, b\}$, $\{a, c\}$ hoặc $\{b, c\}$, và với mỗi tập có $2^m - 2$ toàn ánh lên tập đó. Vậy có $3(2^m - 2)$ hàm.
3. Một hàm tới $\{a, b, c\}$ nhận một, hai hoặc ba giá trị. Có 3 hàm hằng, nên có $3^m - 3 - 3(2^m - 2) = 3^m - 3 \cdot 2^m + 3$ toàn ánh. Với $m = 3$, số này là $27 - 24 + 3 = 6$. Chương 5 tìm số đếm tổng quát.
:::

::: solution exr:cnt-subset-pairs
Gán cho mỗi phần tử của $[n]$ nhãn “thuộc $A$”, “thuộc $B$ nhưng không thuộc $A$” hoặc “không thuộc $B$”. Đây là một song ánh từ các cặp $A \subseteq B$ lên các từ độ dài $n$ trên ba nhãn, nên có $3^n$ cặp. Với các cặp rời nhau, dùng các nhãn “thuộc $A$”, “thuộc $B$” và “không thuộc tập nào”: lại có $3^n$ cặp.
:::

::: solution exr:cnt-brute-force
Với mỗi $m$ và $n$, duyệt qua `Functions(m, n)` và đếm số giá trị khác nhau của mỗi hàm, chẳng hạn bằng một tập. Số đếm thứ nhất là $n^m$. Số hàm nhận $n$ giá trị là $2^m - 2$ khi $n = 2$ và $3^m - 3 \cdot 2^m + 3$ khi $n = 3$, như trong @exr:cnt-onto-two. Số hàm nhận $m$ giá trị là 0 khi $m > n$, và khi $m \le n$ thì bằng $n(n-1) \cdots (n - m + 1)$, điều mà Chương 2 chứng minh.
:::

::: solution exr:cnt-product-rule-lean
1. Kiểu `α × β × γ` là `α × (β × γ)`, nên dùng `Fintype.card_prod` hai lần cho `Fintype.card α * (Fintype.card β * Fintype.card γ)`, và `Nat.mul_assoc` đưa biểu thức này về dạng của phát biểu.

```lean
example (α β γ : Type) [Fintype α] [Fintype β] [Fintype γ] :
    Fintype.card (α × β × γ) =
      Fintype.card α * Fintype.card β * Fintype.card γ := by
  rw [Fintype.card_prod, Fintype.card_prod, Nat.mul_assoc]
```

2. `Fintype.card_fun` và `Fintype.card_fin` biến vế trái thành `n ^ m`.

```lean
example (m n : Nat) : Fintype.card (Fin m → Fin n) = n ^ m := by
  simp [Fintype.card_fun]
```
:::

::: solution exr:cnt-permutation-matrices
1. Gửi bảng tới hàm biến hàng $i$ thành cột chứa số 1 duy nhất của hàng đó. Mỗi cột có một số 1, nên hàm này là một song ánh của $[n]$, và mỗi song ánh cho đúng một bảng.
2. Với $n = 1$, hàng duy nhất chỉ có một phần tử, nên không thể chứa hai số 1. Với $n = 2$, cả bốn phần tử đều là 1. Với $n = 3$, mỗi hàng và mỗi cột có đúng một số 0, nên các số 0 tạo thành một bảng thuộc loại ở phần 1, và có $3! = 6$ bảng như thế.
3. Hàng đầu tiên có các số 1 ở các cột $j < k$, và có $n(n-1)/2$ cách chọn. Bỏ hàng đầu tiên và thay hai cột $j$ và $k$ bằng tổng của chúng. Bảng mới có $n - 1$ hàng và $n - 1$ cột. Mỗi hàng có tổng bằng 2, và mỗi cột cũng vậy: các cột $j$ và $k$ mỗi cột mất số 1 của hàng đầu tiên, nên tổng của chúng, tức là cột mới, có tổng $1 + 1 = 2$. Có hai trường hợp. Nếu cột mới có một số 2 ở hàng nào đó, thì hàng đó không có số 1 nào khác, và phần còn lại là một bảng cỡ $n - 2$ với các tổng bằng 2. Hàng đó có $n - 1$ cách chọn, nên trường hợp này cho $(n - 1) a_2(n - 2)$ bảng, và mỗi bảng đến từ đúng một bảng cỡ $n$. Nếu cột mới có hai số 1, thì bảng mới là một bảng gồm các số 0 và 1 với các tổng bằng 2. Nó đến từ đúng 2 bảng cỡ $n$: một trong hai hàng có số 1 ở cột $j$, và hàng kia có số 1 ở cột $k$. Vậy $a_2(n) = \frac{n(n-1)}{2}(2 a_2(n - 1) + (n - 1) a_2(n - 2))$.
4. $a_2(4) = 6 (2 \cdot 6 + 3 \cdot 1) = 90$, $a_2(5) = 10(2 \cdot 90 + 4 \cdot 6) = 2040$ và $a_2(6) = 15(2 \cdot 2040 + 5 \cdot 90) = 67{,}950$. Một phép đếm bằng máy tính trên mọi bảng cho cùng kết quả với $n \le 5$.
:::
