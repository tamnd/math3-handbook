---
title: Lời giải
source: content/D1-discrete-mathematics/02-permutations-combinations/solutions.md
source_hash: "95fb053a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sel-arrangements
1. Một đơn ánh từ {chủ tịch, thư ký} tới 10 thành viên: $10^{\underline{2}} = 10 \cdot 9 = 90$ cách.
2. $6^{\underline{3}} = 6 \cdot 5 \cdot 4 = 120$, số chỉnh hợp chập 3 của 6. Ngoài ra $7!/4! = 7 \cdot 6 \cdot 5 = 210 = 7^{\underline{3}}$, số chỉnh hợp chập 3 của 7.
3. Chỗ tăng cuối cùng là $1 < 4$ ở vị trí 1. Phần tử cuối cùng lớn hơn 1 là chữ số 2 ở vị trí 4. Phép đổi chỗ cho 2431, và việc đảo ngược đuôi cho 2134.
:::

::: answer chk:sel-selections
1. $\binom{8}{3} = \frac{8 \cdot 7 \cdot 6}{6} = 56$, và $\binom{8}{5} = 56$ cũng vậy: phép lấy phần bù là một song ánh từ các tập con 3 phần tử tới các tập con 5 phần tử của $[8]$.
2. Một chiếc pizza là một tập con 3 phần tử của 9 loại nhân phủ, nên có $\binom{9}{3} = 84$ loại pizza.
3. $\binom{6}{3} = 20$.
:::

::: answer chk:sel-repetition
1. Một đa tập 5 phần tử trên 4 loại đồng xu: $\binom{4 + 5 - 1}{5} = \binom{8}{3} = 56$ cách.
2. Theo @cor:sel-positive, $\binom{6}{2} = 15$.
3. Không có sao nào cho loại 1, hai sao cho loại 2, bốn sao cho loại 3, không có sao nào cho loại 4: $\mid \star \star \mid \star \star \star \star \mid$.
:::

::: answer chk:sel-multinomial
1. LEVEL có hai chữ L, hai chữ E và một chữ V, nên có $\frac{5!}{2! \, 2! \, 1!} = 30$ từ đảo chữ.
2. $\binom{6}{2, 3, 1} = \frac{720}{2 \cdot 6 \cdot 1} = 60$.
3. Một cách đặt 9 đối tượng khác nhau vào 3 hộp có đánh số, mỗi hộp 3 đối tượng: $\binom{9}{3, 3, 3} = \frac{9!}{3! \, 3! \, 3!} = 1680$.
:::

::: answer chk:sel-circular
1. $7! = 5040$.
2. Chứng minh cần $n$ lần xoay của mỗi đối tượng cho các kết quả khác nhau. Với một cách xếp chỗ, điều này đúng vì một người cố định đi tới $n$ ghế khác nhau. Với từ 0000, mọi lần xoay cho cùng một từ, và với 0101 chỉ có hai từ khác nhau xuất hiện.
3. 000, 001, 011 và 111, nên có 4 vòng cổ. Các lớp có số phần tử là 1, 3, 3 và 1.
:::

::: answer chk:sel-twelvefold
1. Bóng khác nhau (các lá thư), hộp khác nhau (các hộp thư), mỗi hộp ít nhất một quả: $3! \, S(4, 3)$. Một cách chia 4 lá thư thành 3 khối khác rỗng có một khối gồm 2 lá, nên $S(4, 3) = \binom{4}{2} = 6$, và số đếm là 36.
2. Bóng giống nhau (các đồng xu), hộp khác nhau (những người nhận), mọi cách đặt: $\binom{3 + 8 - 1}{8} = \binom{10}{2} = 45$.
3. Bóng giống nhau và hộp giống nhau, mỗi hộp nhiều nhất một quả: $[4 \le 4] = 1$.
:::

## Bài tập

::: solution exr:sel-club
1. $12^{\underline{3}} = 12 \cdot 11 \cdot 10 = 1320$.
2. $\binom{12}{3} = 1320 / 6 = 220$.
3. Chọn ủy ban, rồi chọn chủ tịch của nó: $220 \cdot 3 = 660$. Hoặc chọn chủ tịch, rồi chọn 2 người trong 11 người còn lại: $12 \cdot \binom{11}{2} = 12 \cdot 55 = 660$.
:::

::: solution exr:sel-seatings
1. $6! = 720$.
2. Gộp Ana và Ben thành một khối. Khi đó 5 khối ngồi thành hàng theo $5! = 120$ cách, và hai người trong khối có 2 thứ tự, được 240 cách.
3. $5! = 120$ theo @prop:sel-round-table.
:::

::: solution exr:sel-anagrams
1. BANANA có một chữ B, ba chữ A và hai chữ N: $\frac{6!}{1! \, 3! \, 2!} = 60$.
2. LETTER có một chữ L, hai chữ E, hai chữ T và một chữ R: $\frac{6!}{2! \, 2!} = 180$.
3. Sau chữ B là các từ đảo chữ của ANANA: $\frac{5!}{3! \, 2!} = 10$.
:::

::: solution exr:sel-poker
1. Chọn giá trị của bộ bốn theo 13 cách và lá thứ năm trong 48 lá còn lại: $13 \cdot 48 = 624$.
2. Chọn giá trị của bộ ba (13 cách) và 3 trong 4 chất của nó ($\binom{4}{3} = 4$), rồi chọn giá trị của đôi (12 cách) và 2 chất của nó ($\binom{4}{2} = 6$): $13 \cdot 4 \cdot 12 \cdot 6 = 3744$.
3. Cù lũ, vì $3744 > 624$. Giá trị của bộ ba và giá trị của đôi đóng vai trò khác nhau: ba lá K và hai lá 5 không phải là ba lá 5 và hai lá K. Vì vậy ta nhân với 13 và với 12, và không dùng $\binom{13}{2}$.
:::

::: solution exr:sel-paths-through
1. $\binom{10}{4} = 210$ theo @prop:sel-lattice-paths.
2. Một đường đi qua $(3, 2)$ là một đường đi tới $(3, 2)$, gồm 3 bước E và 2 bước N, tiếp theo là một đường đi từ $(3, 2)$ tới $(6, 4)$, gồm 3 bước E và 2 bước N. Quy tắc nhân cho $\binom{5}{2} \binom{5}{2} = 100$.
3. $210 - 100 = 110$.
:::

::: solution exr:sel-nonneg-solutions
1. $\binom{4 + 10 - 1}{3} = \binom{13}{3} = 286$.
2. $\binom{9}{3} = 84$ theo @cor:sel-positive.
3. Nhờ phép đặt $y_1 = x_1 - 3$, các nghiệm với $x_1 \ge 3$ tương ứng với các nghiệm nguyên không âm của $y_1 + x_2 + x_3 + x_4 = 7$, và số các nghiệm này là $\binom{10}{3} = 120$. Vậy có $286 - 120 = 166$ nghiệm với $x_1 \le 2$.
:::

::: solution exr:sel-dice
1. Một mặt: 6 kết quả. Hai mặt: chọn mặt xuất hiện hai lần (6 cách) và mặt còn lại (5 cách), được 30 kết quả. Ba mặt: $\binom{6}{3} = 20$ kết quả. Quả thật $6 + 30 + 20 = 56$.
2. Một kết quả chỉ có một mặt đến từ 1 lần gieo xúc xắc khác màu. Một kết quả như 1, 1, 2 đến từ 3 lần gieo, mỗi lần ứng với một màu của con xúc xắc hiện mặt 2. Một kết quả có ba mặt khác nhau đến từ $3! = 6$ lần gieo.
3. $6 \cdot 1 + 30 \cdot 3 + 20 \cdot 6 = 6 + 90 + 120 = 216$.
:::

::: solution exr:sel-couples
Xếp chỗ cho bốn người chồng trước, các phép xoay được xem là như nhau: có $3! = 6$ cách theo @prop:sel-round-table. Việc này cố định chiếc bàn, nên bốn chỗ trống giữa các người chồng giờ là các ghế khác nhau, và bốn người vợ ngồi vào đó theo $4! = 24$ cách. Đáp số là $6 \cdot 24 = 144$.
:::

::: solution exr:sel-chair-identity
Gọi $X$ là tập các cặp (ủy ban, chủ tịch), trong đó ủy ban gồm $k$ người trong $n$ người và chủ tịch là một thành viên của ủy ban. Chọn ủy ban trước rồi chọn chủ tịch: $\lvert X \rvert = \binom{n}{k} \cdot k$. Chọn chủ tịch trước, trong $n$ người, rồi chọn $k - 1$ thành viên còn lại trong $n - 1$ người kia: $\lvert X \rvert = n \binom{n - 1}{k - 1}$. Hai số đếm bằng nhau.
:::

::: solution exr:sel-no-consecutive
1. 135, 136, 137, 146, 147, 157, 246, 247, 257, 357, tất cả mười tập con.
2. Vì $a_{i+1} \ge a_i + 2$, ta có $b_{i+1} = a_{i+1} - i \ge a_i + 2 - i = b_i + 1$, nên các $b_i$ tăng. Ngoài ra $b_1 = a_1 \ge 1$ và $b_k = a_k - k + 1 \le n - k + 1$. Vậy $\{b_1, \dots, b_k\}$ là một tập con $k$ phần tử của $[n - k + 1]$. Ánh xạ ngược gửi một tập con $k$ phần tử $\{b_1 < \dots < b_k\}$ của $[n - k + 1]$ tới $\{b_i + i - 1\}$. Các phần tử của tập này thỏa mãn $a_{i+1} - a_i = b_{i+1} - b_i + 1 \ge 2$ và $a_k \le n$, nên nó không chứa hai phần tử liên tiếp, và hai ánh xạ là ngược của nhau.
3. Theo phần 2 và @thm:count-combinations, có $\binom{n - k + 1}{k}$ tập con. Với $n = 7$ và $k = 3$, số này là $\binom{5}{3} = 10$, như ở phần 1.
:::

::: solution exr:sel-multiset-shift
Đặt $c_i = a_i + i - 1$. Vì $a_{i+1} \ge a_i$, ta có $c_{i+1} = a_{i+1} + i \ge a_i + i = c_i + 1$, nên các $c_i$ đôi một khác nhau và tăng. Ngoài ra $1 \le c_1$ và $c_k \le n + k - 1$. Vậy ảnh là một tập con $k$ phần tử của $[n + k - 1]$. Ngược lại, với một tập con $k$ phần tử $c_1 < \dots < c_k$ của $[n + k - 1]$, đặt $a_i = c_i - i + 1$. Khi đó $a_{i+1} - a_i = c_{i+1} - c_i - 1 \ge 0$, $a_1 \ge 1$ và $a_k \le n$, nên $a_1 \le \dots \le a_k$ là một đa tập $k$ phần tử trên $[n]$. Hai ánh xạ là ngược của nhau, nên số đa tập $k$ phần tử là $\binom{n + k - 1}{k}$.
:::

::: solution exr:sel-multinomial-recurrence
1. Gọi $W$ là tập các từ có $k_i$ bản sao của $a_i$ với mỗi $i$. Chia $W$ theo chữ cái đầu tiên. Các từ bắt đầu bằng $a_i$ là $a_i$ theo sau bởi một từ độ dài $n - 1$ có $k_i - 1$ bản sao của $a_i$ và $k_j$ bản sao của $a_j$ với $j \ne i$. Theo @thm:multinomial-count, có $\binom{n - 1}{k_1, \dots, k_i - 1, \dots, k_m}$ từ như thế. Quy tắc cộng cho đẳng thức cần chứng minh.
2. Nếu $k_i = 0$, không có từ nào bắt đầu bằng $a_i$, nên phải bỏ số hạng ứng với $i$. Với quy ước rằng một hệ số đa thức có một chỉ số âm thì bằng 0, đẳng thức đúng với mọi $k_i \ge 0$ có tổng $n \ge 1$.
3. Ở đây $k = (k_1, \dots, k_m)$ là một danh sách số mũ, và $x^k = x_1^{k_1} \cdots x_m^{k_m}$. Với $n = 0$, cả hai vế đều bằng 1. Cho $n \ge 1$ và đặt $s = x_1 + \cdots + x_m$. Theo giả thiết quy nạp, $s^{n-1}$ là tổng của $\binom{n-1}{j_1, \dots, j_m} x^{j}$ trên các danh sách $j$ có tổng $n - 1$, trong đó $x^{j} = x_1^{j_1} \cdots x_m^{j_m}$. Nhân với $s$. Số hạng $x^k$, với $k$ là một danh sách có tổng $n$, xuất hiện từ $x^{j} x_i$ khi và chỉ khi $j$ là $k$ với $k_i$ giảm đi 1. Vậy hệ số của $x^k$ trong $s^n$ là tổng của $\binom{n - 1}{k_1, \dots, k_i - 1, \dots, k_m}$ trên các $i$ có $k_i \ge 1$, và tổng này bằng $\binom{n}{k_1, \dots, k_m}$ theo phần 1 và phần 2.
:::

::: solution exr:sel-rooks
1. Mỗi hàng chứa đúng một quân xe, và quân xe của hàng $i$ đứng ở cột $\sigma(i)$, trong đó $\sigma$ là một hoán vị của $[8]$. Vậy có $8! = 40\,320$ cách.
2. Cách thứ nhất: chọn $k$ hàng theo $\binom{n}{k}$ cách và $k$ cột theo $\binom{n}{k}$ cách, rồi chọn một song ánh từ các hàng đã chọn tới các cột đã chọn theo $k!$ cách. Cách thứ hai: chọn $k$ hàng, rồi đi từ hàng trên cùng xuống, chọn một đơn ánh từ các hàng đã chọn tới $n$ cột, theo $n^{\underline{k}}$ cách. Hai đáp số trùng nhau, vì $\binom{n}{k} k! = n^{\underline{k}}$ theo @thm:count-combinations. Chẳng hạn, 3 quân xe trên một bàn cờ $4 \times 4$ có $16 \cdot 6 = 4 \cdot 24 = 96$ cách đặt.
:::

::: solution exr:sel-lex-rank
1. Các hoán vị bắt đầu bằng 1 hoặc 2 chiếm các vị trí từ 1 đến 12. Trong các hoán vị bắt đầu bằng 3, các đuôi theo thứ tự là 124, 142, 214, và cứ thế, nên 3142 ở vị trí $12 + 2 = 14$.
2. Chương trình in ra 51342.
3. Mỗi chữ cái đầu mở ra một khối gồm $(n - 1)!$ hoán vị liên tiếp, vì các đuôi là các hoán vị của $n - 1$ chữ cái còn lại. Vậy vị trí $r$ nằm trong khối $\lfloor (r - 1)/(n - 1)! \rfloor$, đếm từ 0. Với $n = 5$ và $r = 100$: $99 = 4 \cdot 24 + 3$, nên chữ cái đầu là 5, và đuôi ở vị trí $3 + 1 = 4$ trong danh sách các hoán vị của $\{1, 2, 3, 4\}$. Tiếp theo, $3 = 0 \cdot 6 + 3$ cho chữ cái 1, $3 = 1 \cdot 2 + 1$ cho chữ cái thứ hai là 3 của $\{2, 3, 4\}$, $1 = 1 \cdot 1 + 0$ cho chữ cái thứ hai là 4 của $\{2, 4\}$, và còn lại 2. Vậy hoán vị cần tìm là 51342.
:::

::: solution exr:sel-injections-lean
```lean
import Mathlib

example : Fintype.card (Fin 3 ↪ Fin 8) = 336 := by
  rw [Fintype.card_embedding_eq, Fintype.card_fin, Fintype.card_fin]
  rfl

theorem card_injections (k n : ℕ) :
    Fintype.card (Fin k ↪ Fin n) = n.descFactorial k := by
  simp [Fintype.card_embedding_eq]
```
Trong chứng minh thứ nhất, các phép viết lại biến mục tiêu thành `Nat.descFactorial 8 3 = 336`, và Lean kiểm tra điều này bằng cách tính toán.
:::

::: solution exr:sel-burnside
1. Nếu $t_r(w) = v$, thì $t_{r - r_0}(w) = t_{-r_0}(t_r(w)) = t_{-r_0}(v) = w$, vì $t_{-r_0}$ hoàn tác $t_{r_0}$. Chiều ngược lại chứng minh tương tự. Vậy các phép xoay đưa $w$ thành $v$ là các $r_0 + s$ với $t_s(w) = w$, và có $\operatorname{st}(w)$ phép xoay như thế. Ta chia $n$ phép xoay thành các nhóm theo từ $t_r(w)$ mà chúng cho ra; từ này chạy qua $\lvert C \rvert$ từ của $C$, và mỗi từ nhận $\operatorname{st}(w)$ phép xoay. Vậy $n = \lvert C \rvert \operatorname{st}(w)$.
2. Gọi $P$ là tập các cặp $(r, w)$ với $t_r(w) = w$. Đếm theo $r$ cho $\lvert P \rvert = \sum_r \operatorname{fix}(r)$. Đếm theo $w$ cho $\lvert P \rvert = \sum_w \operatorname{st}(w) = \sum_w n / \lvert C_w \rvert$, trong đó $C_w$ là vòng cổ của $w$. Nhóm các từ theo vòng cổ: một vòng cổ $C$ đóng góp $\lvert C \rvert \cdot n / \lvert C \rvert = n$. Vậy $\lvert P \rvert = n N$, trong đó $N$ là số vòng cổ, và $N = \frac1n \sum_r \operatorname{fix}(r)$.
3. Đặt $g = \gcd(r, n)$. Điều kiện $w_{i+r} = w_i$ với mọi $i$ buộc $w_i = w_j$ mỗi khi $j - i$ là một bội của $r$ theo mod $n$. Các bội của $r$ theo mod $n$ chính là các bội của $g$ theo mod $n$, theo đẳng thức Bézout (F1 Chương 8). Vậy từ phải không đổi trên mỗi lớp trong $g$ lớp vị trí theo mod $g$, và trên mỗi lớp có thể nhận màu bất kỳ. Do đó $\operatorname{fix}(r) = k^g$.
4. Với $n = 4$: $\frac14 (2^4 + 2^1 + 2^2 + 2^1) = \frac{24}{4} = 6$, như ở @fig:necklace-rotations. Với $n = 6$: $\frac16 (2^6 + 2 + 2^2 + 2^3 + 2^2 + 2) = \frac{84}{6} = 14$.
5. Với $r = 0$, $\operatorname{fix}(0) = k^p$. Với $1 \le r < p$, $\gcd(r, p) = 1$ và $\operatorname{fix}(r) = k$. Vậy có $\frac1p \bigl(k^p + (p - 1) k\bigr) = \frac{k^p - k}{p} + k$ vòng cổ. Số này là một số nguyên, nên $p$ chia hết $k^p - k$. Đây là định lý Fermat nhỏ, được chứng minh bằng phép đếm.
:::
