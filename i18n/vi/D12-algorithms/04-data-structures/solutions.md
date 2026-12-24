---
title: "Lời giải"
source: content/D12-algorithms/04-data-structures/solutions.md
source_hash: "efa12027"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dst-adt
1. Một đống nhị phân: $n$ lần chèn và $n$ lần gọi ExtractMin tốn $O(n \log n)$ bước. Vì mọi lần chèn đến trước, một mảng đã sắp xếp cũng dùng được: một lần sắp xếp trong $O(n \log n)$ bước, rồi mỗi giá trị nhỏ nhất trong $O(1)$.
2. Insert ghi cặp sau cặp cuối cùng. Delete trước hết phải tìm khóa, việc này duyệt tới $n$ ô. Sau đó nó chuyển cặp cuối cùng vào chỗ trống trong $O(1)$ bước.
3. $\{(3, c), (5, b)\}$, rồi cùng tập đó, vì không có khóa 4, rồi $\{(3, c), (4, d), (5, b)\}$.
:::

::: answer chk:dst-priority-queues
1. Khóa 6 ở vị trí 4, có nút cha 5 ở vị trí 1 và nút ông 2 ở vị trí 0. Cả hai đều lớn hơn 1, nên cả hai đi xuống. Mảng là $1, 2, 3, 9, 5, 4, 8$, sau 2 phép so sánh.
2. $100 = 1100100_2$, nên có 3 cây: $B_6$, $B_5$ và $B_2$, với $64 + 32 + 4$ khóa.
3. Nhiều nhất $n = 1000$ lần gọi ExtractMin, và tổng cộng nhiều nhất $2m = 10000$ lần gọi Insert và DecreaseKey. Trong số đó, nhiều nhất 1000 lần là gọi Insert.
:::

::: answer chk:dst-bst
1. Gốc 8 có các con 3 và 10. 3 có 1 và 6, 6 có 4 và 7, 10 có con phải 14, và 14 có con trái 13. Chiều cao là 3. Nút 7 không có con phải, và tổ tiên thấp nhất của nó có cây con trái chứa 7 là 8. Vậy nút kế tiếp là 8.
2. Nút 3 có hai con. Nút kế tiếp của nó là 4, nút trái nhất của cây con dưới 6. Khóa 4 thế chỗ của 3, và 6 mất con trái của nó.
3. Các thứ tự $2, 1, 3$ và $2, 3, 1$. Cây có chiều cao 1 đúng khi 2 là gốc.
:::

::: answer chk:dst-avl
1. Chiều cao của hai cây con chênh nhau nhiều nhất 1 tại mỗi nút. Nhưng 9 là con trái của 8 và lớn hơn 8, nên cây không phải là một cây tìm kiếm và không phải là một cây AVL.
2. $N(6) = F_9 - 1 = 33$.
3. Sau khi chèn 1, nút 3 có một cây con trái có chiều cao 1 và một cây con phải rỗng. Con trái 2 của nó cao hơn ở bên trái, nên một phép quay phải tại 3 cho gốc 2 với các con 1 và 3.
:::

::: answer chk:dst-red-black
1. Không. Gốc có màu đen. Đường đi từ gốc tới lá nil của chính nó gặp 1 nút đen. Đường đi xuống các lá nil của nút thấp nhất gặp hai nút trong kia và một lá nil. Vậy cả hai nút trong đó phải có màu đỏ, nhưng chúng đứng cạnh nhau, trái với quy tắc 2.
2. Bảy. Theo bổ đề của @thm:dst-red-black-height, nó có ít nhất $2^3 - 1 = 7$ nút trong, và một cây hoàn hảo có chiều cao 2 với mọi nút màu đen có 7 nút.
3. Ít nhất $2t^h - 1 = 17$ khóa. Nhiều nhất $(2t)^{h+1} - 1 = 215$, khi mỗi nút trong $1 + 6 + 36$ nút chứa 5 khóa.
:::

::: answer chk:dst-chaining
1. $3 \cdot 50 + 5 = 155$, $155 \bmod 101 = 54$ và $54 \bmod 8 = 6$. Vậy 50 đi vào ô 6, có chuỗi chứa 11, và phép tìm kiếm so sánh 1 khóa.
2. Ở hai chỗ: $p$ không chia hết $a(x - y)$, nên $r \ne s$; và $x - y$ có nghịch đảo theo môđun $p$, nên ánh xạ $(a, b) \mapsto (r, s)$ có thể đảo ngược.
3. $\alpha = 3$. Nhiều nhất 3 khóa với một khóa không có, và nhiều nhất 4 với một khóa có trong bảng, tính cả chính khóa đó.
:::

::: answer chk:dst-open-addressing
1. 5 đi vào ô 5 với 1 lần dò. 16 được băm vào 5 và đi vào 6 với 2 lần dò. 27 được băm vào 5 và đi vào 7 với 3 lần dò. 6 được băm vào 6 và đi vào 8 với 3 lần dò.
2. Phép tìm kiếm 27 dò ô 5, đi qua dấu ở ô 6, và tìm thấy 27 ở ô 7. Nếu ô 6 rỗng, phép tìm kiếm sẽ dừng ở đó và báo rằng 27 không có.
3. $1/(1 - \alpha) \le 4$ cho $\alpha \le 3/4$.
:::

## Bài tập

::: solution exr:dst-bst-hand
Cây có gốc 41 với các con 20 và 65. 20 có 11 và 29, và 29 có con phải 32. 65 có 50 và 91, và 91 có 72 và 99. Chiều cao là 3. Lần xóa 20 lấy nút kế tiếp 29 của nó, nút có con phải 32: kết quả có 29 với các con 11 và 32. Lần xóa 41 lấy nút kế tiếp 50 của nó, một lá. Khi đó gốc là 50, với cây con trái $29(11, 32)$ và con phải 65, nút chỉ có con phải 91. Chiều cao vẫn là 3.
:::

::: solution exr:dst-rotations
Cây là đường đi $1, 2, 3, 4, 5$ có chiều cao 4, mỗi khóa là con phải của khóa trước nó. Một phép quay trái tại 1 cho gốc 2 với các con 1 và đường đi $3, 4, 5$, có chiều cao 3. Một phép quay trái tại 3 cho gốc 2 với các con 1 và $4(3, 5)$, có chiều cao 2. Một phép quay tại $y$ nâng các nút của $A$ lên một mức, hạ các nút của $C$ xuống một mức, và giữ nguyên mọi độ sâu khác. Vậy độ sâu lớn nhất giảm nhiều nhất 1, và cần hai phép quay.
:::

::: solution exr:dst-hash-hand
Với nối chuỗi, ô 0 chứa $44, 88, 11$, ô 1 chứa $12, 23$, ô 2 chứa 13, ô 6 chứa $94, 39$, và ô 9 chứa 20. Các ô khác rỗng. Với dò tuyến tính, các khóa đi vào các ô $1, 0, 2, 3, 4, 6, 5, 7, 9$, theo thứ tự chèn, với $1, 1, 1, 4, 4, 1, 6, 2, 1$ lần dò. Bảng là $44, 12, 13, 88, 23, 11, 94, 39, -, 20, -$. Khóa 11 làm 6 lần dò, vì cụm từ ô 0 tới ô 4 nằm trên đường đi của nó.
:::

::: solution exr:dst-successor
Nếu $x$ có con phải, trả về nút trái nhất của cây con phải. Ngược lại, đi lên từ $x$ chừng nào nút hiện tại là một con phải, và trả về nút cha của nó, hoặc “không có” ở gốc. Trong trường hợp thứ nhất, kết quả là khóa nhỏ nhất lớn hơn $x$ trong cây con của nó. Mọi khóa khác lớn hơn $x$ đều lớn hơn cây con của $x$. Trong trường hợp thứ hai, gọi nút được trả về là $y$. Khi đó $x$ là khóa lớn nhất trong cây con trái của $y$, và không có khóa nào nằm giữa chúng. Mỗi trường hợp đi dọc theo một đường đi, trong $O(h)$ bước. Trong một lần đi qua cả cây, mỗi cạnh được đi qua nhiều nhất hai lần, một lần xuống và một lần lên, nên $n - 1$ lần gọi tốn tổng cộng $O(n)$ bước.
:::

::: solution exr:dst-catalan
Bỏ các khóa khỏi một cây tìm kiếm để được một cây nhị phân. Ngược lại, một cây nhị phân có $n$ nút nhận các khóa $1, \dots, n$ theo trung thứ tự, và theo @prop:dst-inorder, đây là cách duy nhất để biến nó thành một cây tìm kiếm. Vậy hai tập có cùng kích thước, $C_n$. Với $n = 3$ có $C_3 = 5$ cây. Cây có gốc 2 đến từ các thứ tự $2, 1, 3$ và $2, 3, 1$. Mỗi đường đi trong bốn đường đi đến từ một thứ tự: $1, 2, 3$, rồi $1, 3, 2$, rồi $3, 1, 2$ và $3, 2, 1$. Sáu thứ tự đều đã được tính hết.
:::

::: solution exr:dst-d-ary
1. Nút cha của $i \ge 1$ là $\lfloor (i - 1)/d \rfloor$. Một đống có chiều cao $h$ có các mức đầy $0, \dots, h - 1$, chứa $(d^h - 1)/(d - 1) < n$ phần tử. Vậy $d^h < (d - 1)n + 1$.
2. DecreaseKey làm một phép so sánh ở mỗi mức khi nó đi lên. ExtractMin tìm con nhỏ nhất trong $d$ con ở mỗi mức với $d - 1$ phép so sánh và làm thêm một phép so sánh với khóa đang di chuyển.
3. Với $n$ lần gọi ExtractMin và $O(m)$ lần gọi DecreaseKey, chi phí là $O(nd \log_d n + m \log_d n)$, và $nd = O(m + n)$. Nếu $m \ge n^{1+\varepsilon}$, thì $d \ge n^\varepsilon$ và $\log_d n \le 1/\varepsilon$.
:::

::: solution exr:dst-avl-sorted
Các khóa 1, 2, 3 cho một phép quay trái tại 1, với gốc 2. Khóa 5 làm nút 3 lệch phải 2, và một phép quay trái tại 3 cho $2(1, 4(3, 5))$. Khóa 6 làm gốc lệch phải 2, và một phép quay trái tại 2 cho $4(2(1, 3), 5(-, 6))$. Khóa 7 cho một phép quay trái tại 5. Kết quả là cây hoàn hảo $4(2(1, 3), 6(5, 7))$ có chiều cao 2, sau 4 phép quay đơn.
:::

::: solution exr:dst-empty-slots
Một ô cố định vẫn rỗng với xác suất $(1 - 1/m)^n$, vì mỗi khóa trượt nó với xác suất $1 - 1/m$. Theo tính tuyến tính, số ô rỗng trung bình là $m(1 - 1/m)^n$, và $(1 - 1/m)^n \approx e^{-n/m} = e^{-\alpha}$. Một ô cố định nhận đúng một khóa với xác suất $n \cdot \frac1m (1 - \frac1m)^{n-1}$, nên số ô như vậy trung bình là $n(1 - 1/m)^{n-1} \approx n e^{-\alpha}$. Với $m = 8$ và $n = 10$, kỳ vọng có $8 \cdot (7/8)^{10} \approx 2.1$ ô rỗng. Bảng của @fig:dst-chaining có một ô rỗng.
:::

::: solution exr:dst-avl-height
Với $k = 0$ và $k = 1$, $\phi^0 = 1 = F_2$ và $\phi < 2 = F_3$. Nếu khẳng định đúng với $k$ và $k + 1$, thì $\phi^{k+2} = \phi^{k+1} + \phi^k \le F_{k+3} + F_{k+2} = F_{k+4}$. Vậy $n + 1 \ge N(h) + 1 = F_{h+3} \ge \phi^{h+1}$, và $h \le \log_\phi(n + 1) - 1$. Với $n = 10^6$, điều này cho $h \le 27.71$, và định lý cho $h < 27.39$. Cả hai đều nói $h \le 27$.
:::

::: solution exr:dst-red-black-height
Một lá nil $x$ có $\mathrm{bh}(x) = 0$ và $0 = 2^0 - 1$ nút trong. Với một nút trong $x$, mỗi con $c$ có $\mathrm{bh}(c) = \mathrm{bh}(x)$ nếu $c$ màu đỏ và $\mathrm{bh}(x) - 1$ nếu $c$ màu đen. Các con thấp hơn $x$, nên theo giả thiết quy nạp, cây con của $x$ có ít nhất $1 + 2(2^{\mathrm{bh}(x) - 1} - 1) = 2^{\mathrm{bh}(x)} - 1$ nút trong. Với cận trên, lấy một đường đi từ gốc tới một lá nil. Nó có $b$ nút đen dưới gốc, tính cả lá nil, và mỗi nút đỏ trên nó có một nút đen theo sau. Vậy nó có nhiều nhất $2b$ nút dưới gốc, và chiều cao nhiều nhất là $2b - 1$. Một cây nhị phân có chiều cao $2b - 1$ có nhiều nhất $2^{2b} - 1$ nút (@prop:tree-binary-height).
:::

::: solution exr:dst-ax-mod-p
Lấy $p = 5$, $m = 3$, $x = 1$ và $y = 4$. Với $a = 1$, các giá trị là $1 \bmod 3 = 1$ và $4 \bmod 3 = 1$. Với $a = 4$, chúng là $4 \bmod 3 = 1$ và $(16 \bmod 5) \bmod 3 = 1$. Với $a = 2$ và $a = 3$, chúng khác nhau. Vậy xác suất là $2/4 = 1/2 > 1/3$. Trong trường hợp tổng quát, đặt $r = ax \bmod p$ và $s = ay \bmod p$, và $d = a(x - y) \bmod p$. Khi $a$ chạy qua $1, \dots, p - 1$, $d$ cũng vậy. Ta có $r - s$ bằng $d$ hoặc $d - p$, nên một xung đột cần $d \equiv 0$ hoặc $d \equiv p \pmod m$. Mỗi điều kiện này đúng với nhiều nhất $(p - 1)/m$ giá trị của $d$, nên xác suất nhiều nhất là $2/m$.
:::

::: solution exr:dst-longest-chain
Một ô nhận ít nhất $k$ khóa chỉ khi có $k$ khóa nào đó cùng rơi vào nó, nên xác suất nhiều nhất là $\binom nk n^{-k} \le 1/k!$. Theo cận hợp, có một ô nhận $k$ khóa với xác suất nhiều nhất $n/k!$. Chọn $k$ nhỏ nhất với $k! \ge n^2$. Vì $\ln k! \ge k \ln(k/e)$, số $k$ này là $O(\log n / \log \log n)$. Khi đó chuỗi dài nhất ngắn hơn $k$ với xác suất ít nhất $1 - 1/n$. Nó không bao giờ vượt quá $n$, nên trung bình của nó nhiều nhất là $k + n \cdot (1/n) = k + 1$.
:::

::: solution exr:dst-treap
1. Khóa có độ ưu tiên nhỏ nhất phải là gốc, vì mọi nút khác có một tổ tiên nhỏ hơn. Các khóa nhỏ hơn gốc tạo thành cây con trái, cây này lại là một treap, và điều tương tự đúng ở bên phải. Bằng quy nạp, có một treap. Cây tìm kiếm được dựng theo thứ tự của các độ ưu tiên có cùng gốc và, bằng quy nạp, cùng các cây con.
2. Thứ tự của các độ ưu tiên là một thứ tự ngẫu nhiên đều. Vậy chứng minh của @prop:dst-random-bst-depth áp dụng được. Khóa $j \ne i$ là một tổ tiên của $i$ với xác suất $1/(|i - j| + 1)$, và tổng trên $j < i$ là $H_i - 1$ và trên $j > i$ là $H_{n-i+1} - 1$.
3. Chèn khóa làm một lá với một độ ưu tiên ngẫu nhiên mới, và quay nó lên chừng nào độ ưu tiên của nó nhỏ hơn độ ưu tiên của nút cha. Theo @prop:dst-rotation, thứ tự của các khóa vẫn đúng, và thứ tự đống đúng ở cuối. Theo phần 1, kết quả là treap duy nhất của các khóa và các độ ưu tiên, nên hình dạng của nó là hình dạng của một cây tìm kiếm ngẫu nhiên. Seidel và Aragon chứng tỏ rằng một lần chèn làm ít hơn 2 phép quay theo kỳ vọng [@seidel1996].
:::

::: solution exr:dst-avl-paper
Bài báo chèn rồi sửa nút thấp nhất mất cân bằng bằng một trong hai loại phép quay, như trong @alg:dst-avl-insert. Với phép xóa, xương sống phải của $T_h$ đi qua gốc của $T_{h-2}, T_{h-4}, \dots$. Việc xóa khóa lớn nhất hạ cây dưới cùng của xương sống này đi 1. Nút cha của nó trên xương sống khi đó có cây con trái cao hơn 2 và được quay, và cây con đã quay thấp hơn trước 1. Điều này lặp lại ở mỗi nút của xương sống, nên có $\lfloor h/2 \rfloor$ phép quay. Một chương trình kiểm tra các cây $T_2, \dots, T_7$ cho 1, 1, 2, 2, 3 và 3 phép quay, và không khóa nào khác của các cây này cần nhiều hơn. Vì $n = F_{h+3} - 1$, nên $h = \Theta(\log n)$.
:::

::: solution exr:dst-carter-wegman
1. Đặt $z = x - y \ne 0$ trên trường hai phần tử, và giả sử $z_j = 1$. Khi đó $Mz = 0$ nói rằng cột $j$ của $M$ là tổng của các cột khác tại các bit 1 của $z$. Với mỗi lựa chọn các cột khác, đúng một trong $2^\ell$ giá trị của cột $j$ thỏa điều này. Vậy xác suất là $2^{-\ell} = 1/m$.
2. $Mx$ là tổng của các cột $M_j$ với $x_j = 1$, và một tổng trên trường hai phần tử là một phép hoặc loại trừ. Chi phí nhiều nhất là $b$ phép hoặc loại trừ trên các từ $\ell$ bit, không có phép nhân và không có phép rút gọn theo môđun một số nguyên tố.
3. Cận của họ đúng với mỗi dãy thao tác được cố định trước khi rút hàm, như trong @thm:dst-chaining.
:::

::: solution exr:dst-b-tree
1. Lần chèn 4 tách gốc $[1, 2, 3]$ thành gốc $[2]$ với các lá $[1]$ và $[3, 4]$. Các lần chèn 6 và 8 tách các lá đầy $[3, 4, 5]$ và $[5, 6, 7]$, cho gốc $[2, 4, 6]$ với các lá $[1], [3], [5], [7, 8]$. Lần chèn 10 trước hết tách gốc đầy thành $[4]$ với các con $[2]$ và $[6]$, rồi tách lá đầy $[7, 8, 9]$. Cây cuối cùng có gốc $[4]$, các con $[2]$ và $[6, 8]$, và các lá $[1], [3]$ và $[5], [7], [9, 10]$.
2. Một nút chứa nhiều nhất $2t - 1$ khóa và có nhiều nhất $2t$ con, nên một cây có chiều cao $h$ chứa nhiều nhất $(2t)^{h+1} - 1$ khóa.
3. Một khối chứa 256 mục, nên $2t - 1 \le 255$ và $t = 128$. Khi đó $h \le \log_{128}((10^{10} + 1)/2) < 4.61$, nên $h \le 4$ và một phép tìm kiếm đọc nhiều nhất 5 khối.
:::

::: solution exr:dst-splay
1. Một bước zig-zig làm 2 phép quay, và chỉ $x$, $y$ và $z$ đổi hạng, với $r'(x) = r(z)$. Vậy chi phí khấu hao là $2 + r'(y) + r'(z) - r(x) - r(y) \le 2 + r'(x) + r'(z) - 2r(x)$, do $r'(y) \le r'(x)$ và $r(y) \ge r(x)$. Cây con cũ của $x$ và cây con mới của $z$ là các phần rời nhau của cây con mới của $x$. Vậy $s(x) + s'(z) \le s'(x)$, và gợi ý cho $r(x) + r'(z) \le 2r'(x) - 2$. Với điều này, chi phí nhiều nhất là $3(r'(x) - r(x))$.
2. Bước zig-zag có cùng cận, và phép quay đơn cuối cùng tốn nhiều nhất $1 + 3(r'(x) - r(x))$. Tổng rút gọn kiểu ống lồng thành $3(r(\text{gốc}) - r(x)) + 1 \le 3 \log_2 n + 1$.
3. Các phép quay đơn lên gốc tốn $(n - 1)(n + 2)/2$ phép quay cho $n$ phép tìm kiếm trong @exr:amz-splay-path, nên chi phí khấu hao của chúng là $\Theta(n)$. Một lần splay trên cùng đường đi đó làm độ sâu của các nút trên nó giảm khoảng một nửa.
:::

::: solution exr:dst-random-depth-compute
Một lần chạy Python với các hoán vị ngẫu nhiên cho các độ sâu trung bình sau:

| $n$ | số hoán vị | độ sâu trung bình | $2(1 + 1/n)H_n - 4$ | $2 \ln n$ |
| --- | --- | --- | --- | --- |
| 10 | 1000 | 2.427 | 2.444 | 4.605 |
| 100 | 1000 | 6.450 | 6.479 | 9.210 |
| 1000 | 200 | 10.986 | 10.986 | 13.816 |
| 10000 | 100 | 15.481 | 15.577 | 18.421 |
| 100000 | 20 | 20.134 | 20.181 | 23.026 |

Các trung bình khớp với công thức trong phạm vi nhiễu của các lần chạy, và hiệu với $2 \ln n$ khoảng $-2.85$ với $n$ lớn. Thật vậy, $2(1 + 1/n)H_n - 4 - 2 \ln n = 2(H_n - \ln n) - 4 + 2H_n/n \to 2\gamma - 4 = -2.8456\ldots$.
:::
