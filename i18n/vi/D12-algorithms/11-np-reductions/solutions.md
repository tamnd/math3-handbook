---
title: "Lời giải"
source: content/D12-algorithms/11-np-reductions/solutions.md
source_hash: "1c4c5b48"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:npc-problems
1. Các hàng là 010, 101 và 010, nên mã là 010101010.
2. Danh sách cần khoảng $2m \lceil \log_2 (n + 1) \rceil$ bit, và ma trận cần $n^2$. Danh sách ngắn hơn khi $m$ nhỏ hơn khoảng $n^2 / (2 \log_2 n)$, tức là với các đồ thị thưa.
3. Có. Bảng mất $O(nt) = O(n^3)$ bước, và đầu vào có ít nhất $n$ bit.
:::

::: answer chk:npc-turing
1. Cả hai đều là xâu đối xứng, nên máy chấp nhận. Trên 010 nó mất $(3 + 1)(3 + 2)/2 = 10$ bước, và trên 0110 nó mất 15 bước.
2. Ở trạng thái $s$, máy chấp nhận khi gặp $\sqcup$, từ chối khi gặp 1, và xóa một số 0. Nó chạy sang phải tới cuối, kiểm tra rằng ký hiệu cuối là 1, xóa nó, và chạy ngược lại. Một số 0 đứng sau một số 1 không bao giờ bị xóa, nên máy cũng từ chối các xâu như 0101. Nó mất $O(n^2)$ bước, như với các xâu đối xứng.
3. Có. Tìm kiếm theo chiều sâu từ $s$ (@alg:gra-dfs-times) quyết định nó trong $O(n + m)$ bước.
:::

::: answer chk:npc-np
1. Thứ tự 0, 1, 2, 3, 4, 5: các cạnh 01, 12, 23, 34, 45 và 50 đều thuộc đồ thị.
2. Một danh sách $k$ đỉnh, đôi một không kề nhau. Nó có $O(k \log n)$ bit. Bộ kiểm chứng là @alg:npc-verify-clique với phép kiểm tra kề nhau đảo ngược lại.
3. Với $a_1, \dots, a_6 = 3, 34, 4, 12, 5, 2$, các tập $\{3, 5\}$ (với $4 + 5 = 9$) và $\{1, 3, 6\}$ (với $3 + 4 + 2 = 9$).
:::

::: answer chk:npc-reductions
1. Đồ thị bù của $K_4$ không có cạnh nào, nên phép quy dẫn cho (bốn đỉnh cô lập, 2). Nó không có clique nào gồm 2 đỉnh, và câu trả lời là không. Điều này đúng, vì hai đỉnh bất kỳ của $K_4$ đều kề nhau.
2. $10 - 4 = 6$, theo @prop:npc-cover-independent.
3. Với một đỉnh, $G$ có một đường đi Hamilton, nhưng $G^+$ có hai đỉnh và không có chu trình nào. Ánh xạ sẽ gửi một thể hiện có tới một thể hiện không.
:::

::: answer chk:npc-complete
1. $C \in \mathrm{NP}$, theo @prop:npc-p-closed. Nó không nói gì về độ khó của $C$. Để chỉ ra rằng $C$ khó, một bài toán đã biết là khó phải quy dẫn được về $C$.
2. Các lần gọi cho các đỉnh 3, 4 và 5 trả lời không. Với $k = 2$, các lần gọi cho 0, 1, 2 và 3 trả lời có, các lần gọi cho 4 và 5 trả lời không, và thuật toán trả về cạnh 45.
3. Tìm $k$ lớn nhất có $D(G, k)$ đúng bằng tìm kiếm nhị phân, với $O(\log n)$ lần gọi. Sau đó chạy @alg:npc-search-clique với $k$ đó. Lần gọi đầu tiên của nó có thể bỏ qua, nên nó gọi thêm $n$ lần.
:::

::: answer chk:npc-conp
1. Mọi số đều chẵn và 5 lẻ, nên không tập con nào có tổng bằng 5. Điều này chứng minh câu trả lời không chỉ cho thể hiện này. Một bài toán thuộc coNP khi mọi thể hiện không có một chứng chỉ mà một bộ kiểm chứng duy nhất kiểm tra được, và tính chẵn lẻ không cho điều đó.
2. Nếu $L \in \mathrm{coNP}$, thì $\overline L \in \mathrm{NP}$, nên $\overline L \le_p \text{CLIQUE}$ vì CLIQUE là NP-đầy đủ. Nếu $\overline L \le_p \text{CLIQUE}$, thì $\overline L \in \mathrm{NP}$ theo @prop:npc-p-closed, nên $L \in \mathrm{coNP}$.
3. Nó thuộc coNP, vì là phần bù của CLIQUE. Nó thuộc NP chỉ khi $\mathrm{NP} = \mathrm{coNP}$, và thuộc P chỉ khi $\mathrm{P} = \mathrm{NP}$, một khi đã biết CLIQUE là NP-đầy đủ. Cả hai điều này đều chưa được biết.
:::

## Bài tập

::: solution exr:npc-encode-graph
Các hàng của ma trận là 0101, 1010, 0101 và 1010, nên mã là 0101101001011010, với 16 bit. Với danh sách, viết $n = 4$ là 100 và mỗi đỉnh bằng 2 bit: 00 01, 01 10, 10 11, 11 00. Với một quy tắc cố định cho độ rộng, đây là $3 + 16 = 19$ bit. Một xâu độ dài 3 không là mã ma trận của đồ thị nào, vì 3 không là số chính phương, và 0100 cũng không, vì ma trận không đối xứng. Trong danh sách, một số hiệu đỉnh ít nhất bằng $n$ không mã hóa gì cả.
:::

::: solution exr:npc-certificates-hand
Với CLIQUE và $k = 2$, mọi cạnh đều là một chứng chỉ, chẳng hạn $\{0, 1\}$. Bộ kiểm chứng kiểm tra rằng hai đỉnh khác nhau và kề nhau. Đồ thị bù $\overline G$ có các cạnh 02, 03, 04, 13, 15, 24, 25 và 35, và 0, 3, 1, 5, 2, 4 là một chu trình Hamilton. Bộ kiểm chứng kiểm tra rằng mỗi đỉnh xuất hiện một lần và các cặp 03, 31, 15, 52, 24 và 40 là các cạnh. Với SUBSET-SUM, $7 + 11 + 13 + 19 = 50$: bộ kiểm chứng cộng bốn số. Với COMPOSITE, ước 13, vì $221 = 13 \cdot 17$: bộ kiểm chứng thực hiện phép chia.
:::

::: solution exr:npc-reduce-hand
Đồ thị bù của đường đi có các cạnh 13, 14, 15, 24, 25 và 35. Các đỉnh 1, 3, 5 tạo thành một clique của $\overline G$, và trong đường đi không có hai đỉnh nào trong số chúng kề nhau, nên chúng tạo thành một tập độc lập gồm 3 đỉnh.
:::

::: solution exr:npc-unary-subset-sum
Cho $N$ là độ dài của đầu vào. Khi đó $n \le N$ và $t \le N$. Bảng của Chương 8 mất $O(nt) = O(N^2)$ bước, nên UNARY-SUBSET-SUM thuộc P. Điều này không giúp gì với các đầu vào nhị phân. Việc chuyển $t$ từ dạng nhị phân sang dạng đơn phân làm đầu vào dài hơn theo hàm mũ, nên hai mã hóa không liên hệ đa thức, và @prop:npc-encodings không áp dụng được.
:::

::: solution exr:npc-divisor-search
Một chứng chỉ là ước $d$, và bộ kiểm chứng kiểm tra $2 \le d \le y$ và chia $x$ cho $d$, trong thời gian đa thức theo số bit. Với phân tích thừa số, tìm $y$ nhỏ nhất có $(x, y) \in \text{DIVISOR}$ bằng tìm kiếm nhị phân trên $[2, x]$, với $O(\log x)$ lần gọi. $y$ này là ước nhỏ nhất lớn hơn 1 của $x$, nên nó là một số nguyên tố $p$. Ghi lại $p$, thay $x$ bằng $x / p$, và lặp lại cho tới khi $x = 1$. Có nhiều nhất $\log_2 x$ thừa số nguyên tố, nên số lần gọi là $O((\log x)^2)$.
:::

::: solution exr:npc-preorder
Hàm đồng nhất được tính trong thời gian đa thức và $x \in A \iff x \in A$. Với phần thứ hai, cố định $y_1 \in B$ và $y_0 \notin B$. Cho $f(x) = y_1$ nếu $x \in A$ và $f(x) = y_0$ trong trường hợp ngược lại. Một máy quyết định $x \in A$ trong thời gian đa thức rồi viết một xâu cố định, nên $f$ là một phép quy dẫn. Nếu $B = \emptyset$, thì $f(x) \in B$ không bao giờ đúng, nên chỉ có $A = \emptyset$ quy dẫn được về $B$. Tương tự, chỉ có $\{0, 1\}^*$ quy dẫn được về $\{0, 1\}^*$.
:::

::: solution exr:npc-union-intersection
Cho $(V_A, p_A)$ và $(V_B, p_B)$ là các bộ kiểm chứng. Với $A \cup B$, một chứng chỉ là một bit $b$ và một xâu $y$. Bộ kiểm chứng chạy $V_A(x, y)$ nếu $b = 0$ và $V_B(x, y)$ nếu $b = 1$, với cận $1 + p_A + p_B$. Với $A \cap B$, một chứng chỉ là một cặp $(y_1, y_2)$, viết với độ dài của $y_1$ đứng đầu. Bộ kiểm chứng chấp nhận nếu $V_A(x, y_1) = 1$ và $V_B(x, y_2) = 1$. Cả hai chạy trong thời gian đa thức, và cả hai đúng theo các định nghĩa. Với P, chạy hai máy lần lượt và kết hợp các câu trả lời bằng “hoặc” hay “và”.
:::

::: solution exr:npc-search-ham
Nếu $D(G)$ sai, dừng. Ngược lại, đặt $H = G$, và lần lượt với mỗi cạnh $e$, đặt $H = H - e$ nếu $D(H - e)$ đúng. Việc này gọi $m + 1$ lần. Bất biến là $H$ có một chu trình Hamilton. Ở cuối, cho $C$ là một chu trình như vậy. Cho $e$ là một cạnh của $H$ cuối cùng. Tại lần thử của nó, $D(H_e - e)$ đã sai, nên mọi chu trình Hamilton của $H_e$ đều dùng $e$. $H$ cuối cùng là một đồ thị con của $H_e$, nên $C$ là một chu trình Hamilton của $H_e$, và $e \in C$. Vậy mọi cạnh của $H$ đều thuộc $C$, và $H = C$.
:::

::: solution exr:npc-one-tape
Máy một băng dùng bảng chữ cái $(\Gamma \times \{0, 1\})^k$: một ô chứa $k$ ký hiệu của $k$ băng tại một vị trí, mỗi ký hiệu với một bit đánh dấu đầu đọc của băng đó. Trước hết nó viết lại đầu vào ở dạng này, trong $O(n^2)$ bước, tức là $O(t(n)^2)$. Để mô phỏng một bước, nó quét từ đầu trái tới đầu phải của phần đã dùng và ghi nhớ $k$ ký hiệu dưới các dấu trong trạng thái của nó. Khi đó nó biết bước đi của máy $k$ băng. Nó quét ngược lại, viết các ký hiệu mới và dịch mỗi dấu một ô. Máy $k$ băng ghé thăm nhiều nhất $t(n)$ ô trên mỗi băng, nên phần đã dùng có $O(t(n))$ ô, và mỗi bước được mô phỏng tốn $O(t(n))$ bước. Tổng là $O(t(n)^2)$.
:::

::: solution exr:npc-space
Phép tìm kiếm giữ mỗi lúc một chứng chỉ $y$, với nhiều nhất $p(n)$ ô, và một bộ đếm cho $y$ chạy qua mọi xâu theo thứ tự. Một lần chạy $V(x, y)$ mất $q(n)$ bước và ghé thăm nhiều nhất $q(n)$ ô. Sau lần chạy, các ô của nó được xóa và dùng lại. Vậy không gian là $O(p(n) + q(n))$. Thời gian thì không dùng lại được: mỗi lần chạy trong $2^{p(n)}$ lần chạy cần các bước riêng của nó.
:::

::: solution exr:npc-p-np-conp
Cho $\mathrm{P} = \mathrm{NP}$. Nếu $L \in \mathrm{NP}$, thì $L \in \mathrm{P}$, nên $\overline L \in \mathrm{P} \subseteq \mathrm{NP}$ và $L \in \mathrm{coNP}$. Nếu $L \in \mathrm{coNP}$, thì $\overline L \in \mathrm{NP} = \mathrm{P}$, nên $L \in \mathrm{P} \subseteq \mathrm{NP}$. Với phần thứ hai, cho $B$ là NP-đầy đủ và thuộc coNP. Với $A \in \mathrm{NP}$, một phép quy dẫn từ $A$ tới $B$ cũng là một phép quy dẫn từ $\overline A$ tới $\overline B$, và $\overline B \in \mathrm{NP}$. Theo @prop:npc-p-closed, $\overline A \in \mathrm{NP}$, nên $A \in \mathrm{coNP}$. Do đó $\mathrm{NP} \subseteq \mathrm{coNP}$. Khi đó $L \in \mathrm{coNP}$ cho $\overline L \in \mathrm{NP} \subseteq \mathrm{coNP}$, nên $L \in \mathrm{NP}$.
:::

::: solution exr:npc-halting
Cho $A \in \mathrm{NP}$ với bộ kiểm chứng $V$ và cận $p$. Với $x$, cho $M_x$ là máy lần lượt viết mỗi xâu $y$ có độ dài nhiều nhất $p(|x|)$, chạy $V(x, y)$, và dừng nếu kết quả là 1. Nếu không $y$ nào dùng được, nó chuyển sang một trạng thái dịch sang phải mãi mãi. Cho $f(x) = (M_x, \varepsilon)$. Bảng của $M_x$ là một bảng cố định có gắn sẵn xâu $x$, nên $f$ được tính trong thời gian đa thức theo $|x|$. Bây giờ $x \in A$ khi và chỉ khi có một $y$ nào đó dùng được, khi và chỉ khi $M_x$ dừng. HALT không thuộc NP, vì nó hoàn toàn không quyết định được [@turing1937].
:::

::: solution exr:npc-edmonds-paper
Edmonds gọi một thuật toán là tốt nếu độ khó của nó chỉ tăng theo kiểu đại số với kích thước của đồ thị, và đối lập điều này với phép tìm kiếm hữu hạn hiển nhiên, có độ khó tăng theo hàm mũ. Sau đó ông đưa ra một thuật toán tốt cho một cặp ghép lớn nhất. “Theo kiểu đại số” nghĩa là bị chặn bởi một đa thức, nên các thuật toán tốt là các thuật toán đặt một bài toán vào P. Công thức Tutte-Berge nói rằng cặp ghép lớn nhất có $\min_U \frac12 (n + |U| - o(G - U))$ cạnh, trong đó $o(G - U)$ là số thành phần của $G - U$ có số đỉnh lẻ. Một chứng chỉ có cho $k$ là một cặp ghép gồm $k$ cạnh. Một chứng chỉ không là một tập $U$ với $\frac12 (n + |U| - o(G - U)) < k$, điều mà một phép tìm kiếm các thành phần kiểm tra được trong thời gian đa thức. Vậy bài toán thuộc $\mathrm{NP} \cap \mathrm{coNP}$.
:::

::: solution exr:npc-hartmanis-paper
Hartmanis và Stearns đếm các bước của một máy nhiều băng in ra một dãy bit vô hạn. Một dãy thuộc lớp $S_T$ nếu bit thứ $n$ được in ra trong vòng $T(n)$ bước. Định lý phân cấp của họ nói, một cách đại khái, rằng nếu $U$ tính được trong cận của chính nó và giới hạn dưới của $T(n)^2 / U(n)$ bằng 0, thì $S_U$ chứa một dãy không thuộc $S_T$. Chứng minh dùng phép chéo hóa trên mọi máy nằm trong cận $T$. Cùng lập luận này đúng cho các bài toán quyết định. Lấy $T(n) = 2^n$ và $U(n) = 2^{3n}$. Mọi bài toán trong P được quyết định trong vòng $2^n$ bước với $n$ lớn, và một bài toán nào đó được quyết định trong vòng $2^{3n}$ bước thì không được quyết định trong vòng $2^n$ bước. Bài toán đó thuộc EXP và không thuộc P.
:::

::: solution exr:npc-ladner-paper
Cho $B$ là NP-đầy đủ và $\mathrm{P} \ne \mathrm{NP}$. Tập của Ladner là $A = \{x \in B : f(|x|) \text{ chẵn}\}$, trong đó $f$ là một hàm tăng chậm mà một máy tính được trong thời gian đa thức theo $n$. Chừng nào $f(n) = 2i$, $A$ trùng với $B$ trên các đầu vào độ dài $n$. Giai đoạn này kết thúc khi một phép tìm kiếm đã tìm được một đầu vào mà trên đó máy thời gian đa thức thứ $i$ và $A$ không khớp nhau. Một đầu vào như vậy tồn tại, vì nếu không thì $A$ chỉ khác $B$ trên hữu hạn đầu vào, và $B$ sẽ thuộc P. Chừng nào $f(n) = 2i + 1$, $A$ rỗng trên các độ dài đó. Giai đoạn này kết thúc khi phép quy dẫn thứ $i$ đã được thấy là thất bại trên một đầu vào nào đó. Một đầu vào như vậy tồn tại. Nếu không, giai đoạn này không bao giờ kết thúc, $A$ rỗng trên mọi độ dài lớn hơn và do đó thuộc P, và phép quy dẫn đặt $B$ vào P. Mọi máy và mọi phép quy dẫn đều thất bại, nên $A \notin \mathrm{P}$ và $A$ không NP-đầy đủ. Việc kiểm tra thuộc $A$ cần một chứng chỉ cho $B$ và giá trị của $f(|x|)$, được tính trong thời gian đa thức, nên $A \in \mathrm{NP}$.
:::

::: solution exr:npc-fortnow-paper
Fortnow mô tả một thế giới có $\mathrm{P} = \mathrm{NP}$ và các thuật toán nhanh: các lịch biểu và thiết kế tối ưu sẽ dễ tìm, và việc học từ dữ liệu sẽ trở nên dễ hơn nhiều. Mật mã khóa công khai sẽ là không thể. Ông bàn về bốn cách tiếp cận tới $\mathrm{P} \ne \mathrm{NP}$. Phép chéo hóa gặp rào cản của Baker, Gill và Solovay, vì các chứng minh của nó đúng tương đối với mọi oracle. Các cận dưới cho mạch Boole cho các kết quả mạnh với các mạch bị hạn chế, rồi gặp rào cản chứng minh tự nhiên của Razborov và Rudich. Độ phức tạp chứng minh chỉ cho các cận dưới cho độ dài chứng minh trong các hệ bị hạn chế. Cách tiếp cận hình học của Mulmuley và Sohoni dùng hình học đại số và lý thuyết biểu diễn, và vẫn còn xa mục tiêu.
:::

::: solution exr:npc-adder-compute
Máy giữ số nhớ trong trạng thái của nó. Ở trạng thái $c_0$ hoặc $c_1$, nó đọc cột, viết bit của tổng, và dịch sang phải. Tại ký hiệu trống đầu tiên, nó viết một số 1 cuối cùng nếu có số nhớ, và dừng. Hàm Go `Adder` dựng máy này.

```go file=examples/D12/np/turing.go region=turing-adder
d := map[Key]Action{}
sum := map[byte]int{'a': 0, 'b': 1, 'c': 1, 'd': 2}
carry := []string{"c0", "c1"} // the state holds the carry
for c := 0; c <= 1; c++ {
    for sym, s := range sum {
        t := s + c
        d[Key{carry[c], sym}] = Action{carry[t/2], byte('0' + t%2), 1}
    }
}
d[Key{"c0", '_'}] = Action{"done", '_', 1}
d[Key{"c1", '_'}] = Action{"done", '1', 1}
return TM{Start: "c0", Accept: "done", Reject: "no", Delta: d}
```

Phép thử chạy nó trên mọi cặp số $n$ bit, với $n \le 7$, và thấy $n + 1$ bước với mọi cặp. Một máy một băng nhận $x + y$ ở dạng thông thường có hai số nằm cách xa nhau. Một máy trực tiếp lấy một bit của $y$, mang nó tới vị trí tương ứng của $x$, cộng nó vào rồi quay lại, nên mỗi bit tốn $O(n)$ bước và cả phép cộng tốn $O(n^2)$ bước. Mã hóa theo cột làm công việc này trước khi đầu vào tới được máy.
:::
