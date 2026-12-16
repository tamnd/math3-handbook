---
title: "Lời giải"
source: content/D12-algorithms/07-greedy/solutions.md
source_hash: "52597e53"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grd-greedy
1. Theo thời điểm kết thúc, thứ tự là $[1, 2)$, $[0, 3)$, $[3, 5)$, $[2, 6)$, $[4, 7)$, $[5, 8)$. Thuật toán chọn $[1, 2)$, $[3, 5)$ và $[5, 8)$.
2. Ba khoảng rời nhau bất kỳ đều được. Quy tắc này là @alg:grd-interval-scheduling cho các thời điểm $-t$: đảo ngược thời gian biến thời điểm bắt đầu muộn nhất thành thời điểm kết thúc sớm nhất. Vậy nó tối ưu theo @thm:grd-interval-scheduling.
3. Trong bất đẳng thức $s_{j_r} \ge f_{j_{r-1}}$, đúng vì $j_{r-1}$ và $j_r$ rời nhau và $j_r$ kết thúc muộn hơn.
:::

::: answer chk:grd-exchange
1. Độ sâu là 3, tại thời điểm $2.5$ hoặc $3.5$. Các phòng là $\{[0, 4), [5, 7)\}$, $\{[1, 3), [3, 6)\}$ và $\{[2, 5)\}$.
2. EDF chạy các công việc có hạn chót $2, 3, 4$ theo thứ tự này. Chúng kết thúc tại $1, 4, 6$, với độ trễ $0, 1, 2$. Vậy $L_{\max} = 2$.
3. Các tỉ số là 3 và $\frac12$, nên công việc thứ hai chạy trước. Các thời điểm kết thúc là 1 và 4, và tổng là $2 \cdot 1 + 1 \cdot 4 = 6$. Thứ tự kia cho 11.
:::

::: answer chk:grd-huffman
1. Mã thứ nhất là một mã tiền tố với tổng Kraft $\frac12 + \frac14 + \frac18 + \frac18 = 1$. Mã thứ hai thì không, vì $0$ là một tiền tố của $01$, dù tổng Kraft của nó là $\frac12 + \frac14 + \frac14 = 1$. Bất đẳng thức là cần cho một mã tiền tố, không phải đủ.
2. Thuật toán tạo hai cây có trọng số 2 và nối chúng. Mỗi từ mã có độ dài 2, và chi phí là 8.
3. Không. Tổng Kraft là $\frac12 + \frac14 + \frac14 + \frac18 = \frac98 > 1$.
:::

::: answer chk:grd-mst
1. Cạnh $bc$, cạnh nặng nhất của chu trình $a, b, c$.
2. Trong pha 1, các đỉnh chọn các cạnh $12$, $23$, $23$, $45$, $45$, để lại các thành phần $\{1, 2, 3\}$ và $\{4, 5\}$. Pha 2 thêm $34$. Vậy nó mất hai pha.
3. Một tam giác với ba cạnh có trọng số 1 có ba cây khung nhỏ nhất.
:::

::: answer chk:grd-matroids
1. Có. Nó là matroid đều $U_{n,n}$ với $n = |E|$, và cơ sở duy nhất của nó là $E$.
2. Các cơ sở là các cây khung của $K_4$. Theo công thức Cayley có $4^2 = 16$ cây, và hạng là 3.
3. Nó giữ các phần tử có trọng số 4 và 3, và đầu ra nặng 7.
:::

::: answer chk:grd-failures
1. Tham lam trả $4 + 4 + 1 + 1$, bốn đồng xu. Số nhỏ nhất là ba, $4 + 3 + 3$.
2. Lấy nguyên hai đồ vật đầu và $\frac23$ của đồ vật thứ ba. Giá trị là $60 + 100 + 80 = 240$.
3. Tham lam lấy $\{1, 2, 3\}$, sau đó một trong $\{1, 4\}$ và $\{2, 4\}$, mỗi tập phủ đúng một phần tử mới là 4. Hai tập là tối ưu, vì không tập đơn lẻ nào phủ $U$.
:::

## Bài tập

::: solution exr:grd-intervals-hand
Theo thời điểm kết thúc, thuật toán chọn $[1, 4)$, $[5, 7)$, $[8, 11)$ và $[12, 16)$, bốn khoảng. Độ sâu là 6: thời điểm $8.5$ nằm trong $[3, 9)$, $[5, 9)$, $[6, 10)$, $[8, 11)$, $[8, 12)$ và $[2, 14)$. @alg:grd-interval-partitioning mở sáu phòng: $\{[0, 6), [6, 10)\}$, $\{[1, 4), [5, 7), [8, 11)\}$, $\{[2, 14)\}$, $\{[3, 5), [5, 9), [12, 16)\}$, $\{[3, 9)\}$ và $\{[8, 12)\}$.
:::

::: solution exr:grd-huffman-hand
Các phép gộp là $f + e = 14$, $c + b = 25$, $14 + d = 30$, $25 + 30 = 55$ và $a + 55 = 100$. Một mã Huffman là $a = 0$, $c = 100$, $b = 101$, $d = 111$, $f = 1100$, $e = 1101$. Chi phí của nó là $45 + 3(12 + 13 + 16) + 4(5 + 9) = 224$. Một mã cố định cần 3 bit cho mỗi chữ cái, nên nó có chi phí 300.
:::

::: solution exr:grd-kraft-sum
Tổng là $\frac14 + \frac14 + \frac18 + \frac18 + \frac18 = \frac78$. Không từ nào là tiền tố của từ khác, nên đây là một mã tiền tố. Từ $111$ thêm $\frac18$, và tổng trở thành 1. Cây là đầy đủ. Gốc có các con $0$ và $1$, và nút $0$ có các lá $00$ và $01$. Nút $1$ có các con $10$ và $11$, với các lá $100$, $101$, $110$, $111$ bên dưới chúng.
:::

::: solution exr:grd-earliest-start
Với $[0, 10)$, $[1, 2)$, $[3, 4)$, quy tắc lấy $[0, 10)$ và dừng, trong khi $[1, 2)$ và $[3, 4)$ tương thích. Thừa số không bị chặn: một khoảng dài $[0, n)$ và $n - 1$ khoảng ngắn rời nhau bên trong nó cho 1 so với $n - 1$.
:::

::: solution exr:grd-shortest
Với $[0, 5)$, $[4, 7)$, $[6, 11)$, khoảng ngắn nhất $[4, 7)$ chồng lên cả hai khoảng kia, nên quy tắc nhận một khoảng so với hai.

Về cận, cho $O$ là một tập tối ưu. Mỗi khoảng của $O$ hoặc được chọn hoặc bị loại khi một khoảng được chọn $i$ chồng lên nó. Tại lúc đó $i$ là khoảng còn lại ngắn nhất, nên các khoảng của $O$ bị loại cùng với nó dài ít nhất bằng $i$. Giả sử ba khoảng rời nhau của $O$ chồng lên $i$. Khoảng ở giữa nằm hẳn giữa khoảng bên trái, kết thúc sau $s_i$, và khoảng bên phải, bắt đầu trước $f_i$. Vậy nó ngắn hơn $i$, mâu thuẫn. Vậy mỗi khoảng được chọn chịu trách nhiệm cho nhiều nhất hai khoảng của $O$, và $|O| \le 2|A|$.
:::

::: solution exr:grd-smith-exchange
1. Với $w_j = 1$, tỉ số là $p_j$, nên công việc ngắn nhất chạy trước. Thời điểm kết thúc trung bình là $\frac1n \sum_j C_j$, tức là tổng chia cho một hằng số.
2. Các công việc $(p, d) = (10, 10)$ và $(1, 11)$: EDF chạy công việc dài trước, với $\sum C_j = 10 + 11 = 21$, và thứ tự kia cho $1 + 11 = 12$. Các công việc $(1, 10)$ và $(5, 5)$: công việc ngắn nhất trước cho độ trễ 1 với công việc thứ hai, và EDF cho $L_{\max} = 0$.
3. Các công việc $(4, 4)$, $(2, 5)$, $(2, 6)$: EDF kết thúc chúng tại $4, 6, 8$, với hai công việc trễ. Thứ tự $(2, 5)$, $(2, 6)$, $(4, 4)$ kết thúc tại $2, 4, 8$, với một công việc trễ.
:::

::: solution exr:grd-coins-us
Lấy một cách trả $a$ bằng ít đồng xu nhất. Nó có nhiều nhất bốn đồng xu 1, vì năm đồng có thể thành một đồng xu 5. Nó có nhiều nhất một đồng xu 5, vì hai đồng có thể thành một đồng 10. Nó có nhiều nhất hai đồng xu 10, vì ba đồng có thể thành $25 + 5$, và không có hai đồng xu 10 cùng với một đồng xu 5, vì chúng có thể thành một đồng 25. Vậy các đồng xu khác 25 có tổng nhiều nhất $20 + 4 = 24$ hoặc $10 + 5 + 4 = 19$, nhỏ hơn 25. Do đó số đồng xu 25 là $\lfloor a / 25 \rfloor$, như trong tham lam. Cùng lập luận đó cho phần còn lại $r < 25$ cho $\lfloor r / 10 \rfloor$ đồng xu 10, vì các đồng xu 5 và 1 có tổng nhiều nhất 9, và sau đó các đồng xu 5 và 1 như trong tham lam. Vậy tham lam cho cách trả tối ưu.
:::

::: solution exr:grd-reverse-delete
Cho $T$ là cây khung nhỏ nhất. Ta chứng minh rằng đồ thị còn lại luôn chứa $T$ và vẫn liên thông. Một cạnh $f$ mà thuật toán giữ lại không nằm trên chu trình nào tại lúc đó, và do đó không nằm trên chu trình nào về sau, vì các cạnh chỉ bị bỏ đi. Cho $e$ bị bỏ, vì nó nằm trên một chu trình $C$ của đồ thị còn lại. Các cạnh khác của $C$ chưa được xét, vì các cạnh được giữ không nằm trên chu trình nào. Vậy chúng nhẹ hơn $e$, và $e$ là cạnh nặng nhất của $C$. Theo @prop:grd-cycle-property, $e \notin T$. Cuối cùng không cạnh nào nằm trên một chu trình, nên đồ thị còn lại là một rừng liên thông chứa $T$, và nó bằng $T$.
:::

::: solution exr:grd-ternary-huffman
Một cây tam phân đầy đủ với $k$ nút trong có $2k + 1$ lá, một số lẻ. Một cây tối ưu có thể được làm cho đầy đủ trừ các lá thiếu ở độ sâu lớn nhất, mà ta lấp bằng các chữ cái có tần số 0. Thêm một chữ cái như vậy nếu $n$ chẵn. Khi đó ba chữ cái có tần số nhỏ nhất là anh em ở độ sâu lớn nhất trong một cây tối ưu nào đó, theo các phép đổi chỗ của @lem:grd-siblings. Thuật toán gộp ba cây một lần. Phép quy nạp của @thm:grd-huffman vẫn đúng với $\mathrm{cost}(T) = \mathrm{cost}(T') + f_x + f_y + f_z$. Với các tần số $1, 1, 1, 1$ khi không có chữ cái thêm, gộp ba chữ cái trước cho các độ dài $2, 2, 2, 1$ và chi phí 7. Với một chữ cái có tần số 0, phép gộp đầu tiên nối nó với hai chữ cái, và chi phí là $1 + 1 + 2 + 2 = 6$.
:::

::: solution exr:grd-any-weights
Một tập độc lập có trọng số lớn nhất có thể bỏ các phần tử có trọng số âm của nó, vì mỗi tập con của một tập độc lập là độc lập. Các phần tử có trọng số ít nhất 0 lập thành một matroid, thu hẹp của $M$, và @thm:grd-rado-edmonds áp dụng cho nó. Thuật toán đã sửa là tham lam trên thu hẹp này.

Không có thay đổi, thuật toán trả về một cơ sở, như trong chứng minh của @thm:grd-rado-edmonds. Cộng một hằng số $c$ làm mọi trọng số ít nhất 0. Thứ tự của các phần tử không đổi, nên đầu ra như cũ. Mọi cơ sở có $r$ phần tử, nên mỗi cơ sở được thêm $rc$, và một cơ sở có trọng số lớn nhất với $w + c$ có trọng số lớn nhất với $w$. Đầu ra tham lam là một cơ sở như vậy. Để có một cơ sở có trọng số nhỏ nhất, chạy thuật toán với $-w$, tức là theo thứ tự tăng dần của $w$. Với matroid đồ thị, đây là thuật toán Kruskal.
:::

::: solution exr:grd-uniform-transversal
1. Các tập con của một tập có kích thước nhiều nhất $k$ có kích thước nhiều nhất $k$, và nếu $|I| < |J| \le k$, có thể thêm bất kỳ phần tử nào của $J \setminus I$. Hạng là $r(A) = \min(|A|, k)$.
2. Một hệ đại diện riêng phần là một tập phần tử được phủ bởi một cặp ghép của đồ thị hai phía giữa $E$ và $\{1, \dots, k\}$. Một tập con của nó được phủ bởi một phần của cặp ghép. Cho $I$ và $J$ được phủ bởi các cặp ghép $M_I$ và $M_J$, với $|I| < |J|$. Hiệu đối xứng $M_I \triangle M_J$ gồm các đường đi và chu trình có các cạnh xen kẽ. Vì $|M_J| > |M_I|$, có một đường đi có nhiều hơn một cạnh của $M_J$ so với của $M_I$. Hai đầu của nó nằm ở hai phía khác nhau, và đầu $e$ của nó trong $E$ được phủ bởi $M_J$ nhưng không bởi $M_I$, nên $e \in J \setminus I$. Đổi các cạnh của đường đi trong $M_I$ cho một cặp ghép phủ $I \cup \{e\}$.
:::

::: solution exr:grd-unit-jobs
Nếu $A$ có thể kết thúc đúng hạn, các công việc của $A$ có hạn chót nhiều nhất $t$ cần $t$ ô thời gian, nên có nhiều nhất $t$ công việc như vậy. Ngược lại, chạy $A$ theo thứ tự hạn chót. Nếu công việc ở vị trí $k$ bị trễ, thì cả $k$ công việc tới nó đều có hạn chót nhiều nhất $d < k$, và điều kiện sai tại $t = d$.

Viết $N_t(A) = |\{j \in A : d_j \le t\}|$. Các tập con giữ điều kiện. Với tiên đề trao đổi, cho $|I| < |J|$, và cho $t$ là thời điểm lớn nhất với $N_t(J) \le N_t(I)$; thời điểm $t = 0$ thỏa điều này. Khi đó $J$ có nhiều công việc hơn $I$ với các hạn chót sau $t$, nên có một $e \in J \setminus I$ với $d_e > t$. Với $s < d_e$, $N_s(I \cup \{e\}) = N_s(I) \le s$. Với $s \ge d_e > t$, $N_s(I \cup \{e\}) = N_s(I) + 1 \le N_s(J) \le s$. Vậy $I \cup \{e\}$ là độc lập.

Tổng tiền phạt là $\sum_j w_j$ trừ đi trọng số của tập các công việc đúng hạn. Vậy nó nhỏ nhất khi tập đó là một tập độc lập có trọng số lớn nhất, và @thm:grd-rado-edmonds nói rằng tham lam theo $w_j$ giảm dần tìm ra nó. Các công việc khác chạy sau nó, theo thứ tự bất kỳ.
:::

::: solution exr:grd-boruvka-tight
Lấy đường đi $1, 2, \dots, n$ và cho cạnh $\{j, j + 1\}$ trọng số $n \nu(j) + j$, trong đó $\nu(j)$ là số mũ của 2 trong $j$. Một đỉnh lẻ $j$ có cạnh tới $j + 1$ với $\nu(j) = 0$ và cạnh tới $j - 1$ với $\nu(j - 1) \ge 1$, nên nó chọn cạnh tới $j + 1$. Một đỉnh chẵn chọn cạnh tới $j - 1$ theo cùng cách. Vậy pha 1 nối đúng các cặp $\{2i - 1, 2i\}$. Đường đi sau khi co có cùng dạng với các trọng số cho $\nu(j) \ge 1$, và theo quy nạp mỗi pha giảm một nửa số thành phần. Vậy có đúng $k$ pha.

Sau một pha, co mỗi thành phần thành một đỉnh, bỏ các khuyên, và giữ cạnh nhẹ nhất trong các cạnh song song. Sắp xếp theo cơ số các cạnh theo các đầu của chúng làm điều này trong $O(n + m)$ bước. Đồ thị sau khi co là phẳng và đơn, nên nó có nhiều nhất $3n' - 6$ cạnh với $n' \ge 3$ đỉnh. Khi đó pha $p$ mất $O(n / 2^{p-1})$ bước, và tổng qua mọi pha là $O(n)$.
:::

::: solution exr:grd-huffman-paper
Huffman liệt kê các điều kiện mà một mã tối ưu phải thỏa. Một thông điệp có xác suất lớn hơn không bao giờ có từ mã dài hơn. Hai thông điệp có xác suất nhỏ nhất có các từ mã cùng độ dài, là độ dài lớn nhất. Hai từ mã có độ dài lớn nhất chỉ khác nhau ở chữ số cuối, đó là @lem:grd-siblings. Mọi dãy chữ số ngắn hơn độ dài lớn nhất một đơn vị được dùng làm một từ mã hoặc làm tiền tố của một từ mã, điều này nói rằng cây là đầy đủ. Sau đó ông gộp hai thông điệp có xác suất nhỏ nhất thành một và lặp lại, đó là phép quy nạp của @thm:grd-huffman.

Với $D$ chữ số, phép gộp đầu tiên nối $n_0$ thông điệp, trong đó $2 \le n_0 \le D$ và $(N - n_0)/(D - 1)$ là một số nguyên, và các phép gộp sau mỗi phép nối $D$ thông điệp. Với $D = 3$ và $N = 4$, điều này cho $n_0 = 2$. Điều này khớp với chữ cái thêm có tần số 0 trong @exr:grd-ternary-huffman, chữ cái nối hai chữ cái thật trong phép gộp đầu tiên.
:::

::: solution exr:grd-edmonds-paper
Edmonds giải quy hoạch tuyến tính $\max \sum_e w_e x_e$ trên đa diện bằng thuật toán tham lam. Ông dựng một nghiệm chấp nhận được của quy hoạch đối ngẫu có cùng giá trị, và do đó chứng minh rằng tập tham lam cũng tối ưu trong số các điểm phân số. Vì điều này đúng với mỗi $w$, mỗi đỉnh của đa diện là vectơ chỉ thị của một tập độc lập.

Với $U_{1,2}$, các bất đẳng thức là $x_1, x_2 \ge 0$, $x_1 \le 1$, $x_2 \le 1$ và $x_1 + x_2 \le 1$. Đa giác là tam giác với các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$, các vectơ của các tập độc lập $\emptyset$, $\{1\}$ và $\{2\}$.
:::

::: solution exr:grd-rado-paper
Với phần cuối, cho $|I| < |J|$. Theo tính chất 2, một tập con $J'$ của $J$ có $|I| + 1$ phần tử là độc lập. Trường hợp riêng cho một $e \in J' \setminus I \subseteq J \setminus I$ với $I \cup \{e\}$ độc lập. Vậy trường hợp riêng kéo theo tính chất 3, và chiều ngược lại là hiển nhiên.

Kết quả của Rado là chiều “matroid kéo theo tham lam tối ưu” của @thm:grd-rado-edmonds. Chứng minh trong bài chỉ dùng tiên đề trao đổi và tính chất 2, như mọi chứng minh của nó phải làm. Edmonds chứng minh chiều ngược lại [@edmonds1971], và định lý bây giờ mang cả hai tên.
:::

::: solution exr:grd-gale-paper
Định lý của Gale là khẳng định $w(g_r) \ge w(b_r)$ trong chứng minh của @thm:grd-rado-edmonds, phát biểu cho mọi tập độc lập $B$ thay cho một cơ sở. Chứng minh là cùng lập luận trao đổi đó. Nếu $w'$ là một trọng số khác với cùng thứ tự của các phần tử, tham lam với $w'$ chọn cùng tập $G$. Vậy $G$ cũng trội hơn mỗi tập độc lập với $w'$ theo từng số hạng, và nó có trọng số lớn nhất với $w'$. Gale áp dụng điều này cho việc phân người vào công việc theo thứ tự ưu tiên, trong đó các tập được ghép lập thành một matroid đại diện (@exr:grd-uniform-transversal).
:::

::: solution exr:grd-mst-history
Graham và Hell mô tả phương pháp của Borůvka như sau. Mỗi mảnh lấy cạnh ngắn nhất của nó tới một mảnh khác, các mảnh hợp lại, và bước này lặp lại, đó là @alg:grd-boruvka. Họ mô tả phương pháp của Jarník từ năm 1930, phương pháp phát triển một cây và được Prim tìm lại về sau. Họ cũng mô tả phương pháp của Kruskal, và các thuật toán nhanh hơn của thập niên 1970. Các thuật toán của Yao (1975) và của Cheriton và Tarjan (1976) chạy trong $O(m \log \log n)$ bước.
:::

::: solution exr:grd-english-compute
Chúng tôi dùng cuốn tiểu thuyết “Pride and Prejudice” từ Project Gutenberg, không kèm văn bản giấy phép. Chúng tôi đếm 26 chữ cái và mỗi dãy khoảng trắng như một dấu cách, tổng cộng $N = 691\,086$ chữ cái. Dấu cách có tần số $0.184$ và nhận 3 bit, cũng như $e$ với $0.105$. Các chữ cái hiếm $j$, $q$, $x$, $z$ nhận 10 bit. Mã Huffman có chi phí $2\,857\,851$ bit, tức $4.135$ bit cho mỗi chữ cái. Mã cố định cần 5 bit, nên Huffman tiết kiệm khoảng 17 phần trăm. Entropy là $H = 4.101$ bit, và $H \le L < H + 1$ đúng với khoảng cách chỉ $0.034$.
:::
