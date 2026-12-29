---
title: "Lời giải"
source: content/D15-randomized-algorithms/03-randomized-hashing/solutions.md
source_hash: "8f692a13"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hash-opening

1. Tổng là $13 + 1 + 25 = 39 = 3 \cdot 13$, nên $h(\mathtt{may}) = 0$. Từ $\mathtt{yam}$ có cùng các chữ cái và cùng tổng, nên $h(\mathtt{yam})$ cũng bằng $0$.
2. Nó cần $u\log_2 m = 2^{16} \cdot 8 = 524\,288$ bit.
3. Nếu mỗi ô nhận nhiều nhất $n - 1$ khóa của $U$ thì $U$ có nhiều nhất $(n - 1)m < u$ khóa.
:::

::: answer chk:hash-families

1. Ta cần $a + b = 2$ và $3a + b = 6$ trong $\mathbb{F}_7$. Trừ hai phương trình cho $2a = 4$, nên $a = 2$ và $b = 0$.
2. Nó có $q^k = 11^4 = 14\,641$ hàm.
3. Theo phép tính của @sec:hash-families, $\mathbb{P}(h(x) = c) = n_c/p$, và các số $n_c$ không bằng nhau hết, vì số nguyên tố $p$ không phải là bội của $m$. Vậy các giá trị không phân phối đều trên $m$ ô, và các xác suất $\mathbb{P}(h(x) = c, h(y) = d)$ không thể đều bằng $1/m^2$.
:::

::: answer chk:hash-fks

1. Tầng thứ nhất cho $h(18) = 5$. Hàm tầng thứ hai của ô $5$ là $(3x \bmod 31) \bmod 4$, và $54 \equiv 23 \pmod{31}$, nên phép tra cứu đọc ngăn $3$ của $T_5$.
2. Khi đó $\sum_i b_i^2 = n^2$. Bước 2 từ chối nó khi $n^2 \ge 4n$, tức là khi $n \ge 4$. Với $n = 2$ và $n = 3$, nó được chấp nhận, vì $4 < 8$ và $9 < 12$.
3. @thm:dst-universal cần $m < p$. Chứng minh áp dụng định lý này với $m = n$ ở tầng thứ nhất và với $m = b_i^2 \le n^2$ ở tầng thứ hai, và $p > n^2$ cho phép cả hai.
:::

::: answer chk:hash-cuckoo-graph

1. Khi không có $F$, thành phần của $D$ có $5$ cạnh $A, \dots, E$ và $5$ đỉnh $(1, 0)$, $(1, 1)$, $(2, 1)$, $(2, 2)$ và $(2, 3)$. Khi có $F$, nó có $6$ cạnh trên cùng $5$ đỉnh đó.
2. Gọi chu trình là $v_1 v_2 v_3 v_4 v_1$, và cho cạnh thêm nối $v_1$ với một đỉnh mới $w$. Định hướng các cạnh của chu trình lần lượt tới $v_2$, $v_3$, $v_4$ và $v_1$, và định hướng cạnh thêm tới $w$. Khi đó mỗi đỉnh nhận đúng một cạnh.
3. Các cận là các tổng trên mọi cỡ $s$ của các số hạng như $s^4 q^s$. Một chuỗi như vậy chỉ hội tụ với $q < 1$. Với $q \ge 1$, các số hạng của nó thậm chí không tiến tới $0$.
:::

::: answer chk:hash-cuckoo

1. Bảng $T_1$ chứa $E$ trong ô $0$ và $C$ trong ô $1$. Bảng $T_2$ chứa $A$ trong ô $1$, $B$ trong ô $2$ và $D$ trong ô $3$.
2. Ở đây $\log_{1.1} 11\,000 = \ln 11\,000/\ln 1.1 = 97.64$, nên $\lceil 2 \cdot 97.64 \rceil = 196$ và $L = 3 \cdot 196 + 3 = 591$.
3. Với thứ tự cũ, công việc sau một lần băm lại giống như một lần dựng mới của cùng dãy khóa cố định với các hàm mới. Vậy các lần dựng độc lập và có cùng phân phối, và các phần 2 và 3 áp dụng cho mỗi lần dựng.
:::

::: answer chk:hash-bloom

1. Không. Mỗi khóa của $S$ đã đặt $k$ bit của nó thành $1$, và không bit nào trở lại $0$.
2. Ở đây $\mathbb{E}X = m(1 - \frac{1}{m})^{kn} = 16 \cdot (15/16)^9 = 8.95$.
3. Với $k = 1$, phần 1 cho $\rho = \mathbb{E}[1 - X/m] = 1 - \mathbb{E}X/m = 1 - p_0$, theo tính tuyến tính của kỳ vọng. Hàm $\varphi$ là afin, nên bất đẳng thức Jensen là một đẳng thức.
:::

::: answer chk:hash-bloom-best

1. Ở đây $c\ln 2 = 8.318$. Tỷ lệ $(1 - e^{-k/12})^k$ là $0.0031424$ với $k = 8$ và $0.0031695$ với $k = 9$, nên số nguyên tốt nhất là $k = 8$.
2. Khoảng một nửa. Tỷ phần của các bit 0 gần $e^{-kn/m}$, và với $k = c\ln 2$ số này là $e^{-\ln 2} = \frac{1}{2}$.
3. Chứng minh chỉ dùng việc xâu $w$ xác định một tập $Q(w)$ các khóa được chấp nhận. Mọi quy tắc trả lời truy vấn đều cho một tập như vậy, nên phép đếm áp dụng cho mọi quy tắc.
:::

::: answer chk:hash-known

1. Bậc là $n^{-s-1} = (10^6)^{-4} = 10^{-24}$, sai khác một thừa số hằng số.
2. Chi phí của phép nối chuỗi chỉ phụ thuộc vào các cặp khóa: một phép tra cứu đọc các khóa xung đột với nó, mỗi lần một cặp. Chi phí của dò tuyến tính phụ thuộc vào các đoạn đầy, do nhiều khóa cùng tạo thành. Tính độc lập từng đôi kiểm soát được loại chi phí thứ nhất, nhưng không kiểm soát được loại thứ hai.
:::

## Bài tập

::: solution exr:hash-zero-slope
Theo chứng minh của @prop:hash-affine, cặp $(g(x), g(y))$ phân phối đều trên $\mathbb{F}_p^2$, trong đó $g(t) = (at + b) \bmod p$. Vậy
$$ \mathbb{P}(h(x) = h(y)) = \sum_{c=0}^{m-1} \mathbb{P}\bigl(g(x) \bmod m = c,\ g(y) \bmod m = c\bigr) = \sum_{c=0}^{m-1} \frac{n_c^2}{p^2} . $$
Mỗi $n_c$ nhiều nhất là $\lceil p/m \rceil$, và $\sum_c n_c = p$. Do đó $\sum_c n_c^2 \le \lceil p/m \rceil \sum_c n_c = p\lceil p/m \rceil$, và xác suất nhiều nhất là $\lceil p/m \rceil/p < \frac{1}{m} + \frac{1}{p}$. Với $p = 5$ và $m = 2$, các số dư chẵn $0, 2, 4$ cho $n_0 = 3$, và $1, 3$ cho $n_1 = 2$. Xác suất là $(9 + 4)/25 = \frac{13}{25} = 0.52$, lớn hơn $\frac{1}{2}$ và dưới cận $\frac{3}{5}$.
:::

::: solution exr:hash-months-affine

1. Vì $13$ là số nguyên tố và $a \not\equiv 0$, ánh xạ $t \mapsto (at + b) \bmod 13$ là một song ánh của $\{0, \dots, 12\}$. Hai số dư bằng nhau sau ánh xạ đúng khi chúng đã bằng nhau trước đó, nên $7$ cặp vẫn còn nguyên. Các tổng đã được lấy theo môđun $13$ trước ánh xạ ngẫu nhiên, và bước này không phải là đơn ánh trên các khóa. Đây là @pit:hash-key-map: các bảo đảm cần các số khác nhau trong $\mathbb{F}_p$.
2. Với $(2, 5)$, các ô là $0, 12, 0, 10, 5, 1, 8, 11, 0, 2, 8, 8$ từ tháng Một đến tháng Mười hai. Tháng Một, tháng Ba và tháng Chín cùng ở ô $0$, và tháng Bảy, tháng Mười một và tháng Mười hai cùng ở ô $8$, nên có $6$ cặp. Với $(17, 3)$, các ô là $9, 4, 1, 8, 11, 0, 11, 5, 3, 6, 12, 4$, với $2$ cặp là tháng Hai và tháng Mười hai, tháng Năm và tháng Bảy. Với $(50, 91)$, các ô là $6, 11, 10, 2, 8, 10, 2, 8, 1, 6, 5, 7$, với $4$ cặp.
3. Mười hai tổng là các số khác nhau nhỏ hơn $107$, và $2 \le 13 < 107$. Theo @thm:dst-universal, mỗi cặp xung đột với xác suất nhiều nhất $\frac{1}{13}$, nên số cặp kỳ vọng nhiều nhất là $66/13 = 5.08$. Một chương trình ngắn lấy trung bình trên cả $106 \cdot 107$ cặp $(a, b)$ và tìm được trung bình chính xác $4.516$.
:::

::: solution exr:hash-pairs
Với mỗi cặp $\{x, y\}$ khóa của $S$, gọi $I_{xy}$ là biến chỉ thị của $h(x) = h(y)$. Tính phổ quát mạnh cho
$$ \mathbb{P}(h(x) = h(y)) = \sum_{c=0}^{m-1} \mathbb{P}(h(x) = c,\ h(y) = c) = m \cdot \frac{1}{m^2} = \frac{1}{m} . $$
Theo tính tuyến tính của kỳ vọng, số cặp xung đột có trung bình $\binom{n}{2}/m$. Với họ của @thm:dst-universal, mỗi cặp xung đột với xác suất nhiều nhất $\frac{1}{m}$, và cùng tổng đó cho nhiều nhất $\binom{n}{2}/m$.
:::

::: solution exr:hash-bloom-small
Ở đây $kn = 12$ và $p_0 = (15/16)^{12} = 0.46095$, nên $(1 - p_0)^3 = 0.53905^3 = 0.1566$. Tiếp theo, $e^{-12/16} = 0.47237$, nên $(1 - e^{-0.75})^3 = 0.52763^3 = 0.1469$. Cả hai thấp hơn tỷ lệ chính xác $0.1650$, và xấp xỉ là số thấp hơn trong hai số. Đây là phần 2 của @prop:hash-bloom-rate: $(1 - e^{-kn/m})^k \le (1 - p_0)^k < \rho$ với $k \ge 2$. Phép thử `TestSolutions` kiểm tra ba số này.
:::

::: solution exr:hash-bloom-delete
Lấy $m = 4$, $k = 2$ và các khóa $x$ và $z$ với các giá trị $\{1, 2\}$ và $\{2, 3\}$. Xóa $x$ đặt các bit $1$ và $2$ thành $0$. Khi đó một truy vấn $z$ thấy bit $2$ bằng $0$, và nó được trả lời “không” dù $z$ vẫn ở trong tập.

Với bộ lọc đếm, cho tập hiện tại là một danh sách các khóa, trong đó mỗi khóa được chèn được thêm vào một lần và mỗi khóa bị xóa được bỏ đi một lần. Ta khẳng định rằng bộ đếm của mỗi ô $c$ bằng số cặp $(y, i)$ với $y$ trong danh sách hiện tại và $h_i(y) = c$. Điều này đúng với bộ lọc rỗng. Phép chèn $y$ cộng $1$ tại mỗi giá trị trong $k$ giá trị của nó, nên thêm đúng các cặp của nó. Phép xóa một khóa trong danh sách trừ đi đúng các cặp của nó. Vậy khẳng định đúng sau mỗi bước, miễn là không bộ đếm nào bị tràn. Với một khóa $y$ của tập hiện tại, mỗi giá trị $h_i(y)$ của nó có cặp $(y, i)$, nên bộ đếm ở đó ít nhất là $1$, và truy vấn được trả lời “có”.
:::

::: solution exr:hash-strong-weak

1. Với $x \ne y$, $\mathbb{P}(h(x) = h(y)) = \sum_c \mathbb{P}(h(x) = c, h(y) = c) = m \cdot \frac{1}{m^2} = \frac{1}{m}$.
2. Với $x \ne y$, $ax + b = ay + b$ trong $\mathbb{F}_p$ nghĩa là $a(x - y) = 0$, nên $a = 0$, và trường hợp này đã bị loại. Vậy hai khóa không bao giờ xung đột, và họ là phổ quát. Nó không phổ quát mạnh, vì $\mathbb{P}(g(x) = c, g(y) = c) = 0 \ne 1/p^2$.
3. Không. Khi đó mỗi hàm có $g(0) = 0$, nên $\mathbb{P}(g(0) = 1, g(y) = d) = 0$ với mọi $y$ và $d$.
:::

::: solution exr:hash-not-three

1. Từ $g(x) = c$ và $g(y) = d$, ta được $a = (c - d)(x - y)^{-1}$ và $b = c - ax$, như trong chứng minh của @prop:hash-affine. Vậy $g(z) = c + (c - d)(z - x)(x - y)^{-1}$ được xác định. Với $c = d = 0$, điều này buộc $g(z) = 0$, nên $\mathbb{P}(g(x) = 0, g(y) = 0, g(z) = 1) = 0$, trong khi tính độc lập $3$-bộ cần $p^{-3}$.
2. Cố định các khóa khác nhau $x_1, \dots, x_k$. Mỗi vectơ $(c_1, \dots, c_k)$ trong $m^k$ vectơ có xác suất $m^{-k} > 0$, nên có một hàm $h$ của họ thỏa $h(x_i) = c_i$ với mọi $i$. Các vectơ khác nhau cần các hàm khác nhau, nên họ có ít nhất $m^k$ hàm. Họ của @prop:hash-polynomial có $q^k$ hàm với $m = q$, đúng bằng số nhỏ nhất đó.
:::

::: solution exr:hash-fks-double
Tầng thứ nhất không thay đổi, nên $\sum_i b_i^2 < 4n$. Với $b_i \ge 2$ ta có $2 \le 2b_i^2 \le 2n^2 < p$, nên @thm:dst-universal áp dụng được với $m = 2b_i^2$. Số cặp xung đột kỳ vọng trong ô là
$$ \mathbb{E}D \le \binom{b_i}{2}\frac{1}{2b_i^2} = \frac{b_i - 1}{4b_i} < \frac{1}{4} , $$
nên theo bất đẳng thức Markov, một lần thử thành công với xác suất lớn hơn $\frac{3}{4}$. Số lần thử có phân phối hình học với trung bình nhỏ hơn $\frac{4}{3}$. Tầng thứ hai có $\sum_i 2b_i^2 < 8n$ ngăn. Sự đánh đổi này giảm một nửa cận của xác suất để một lần thử thất bại, từ $\frac{1}{2}$ xuống $\frac{1}{4}$. Cận của số lần thử thêm kỳ vọng giảm từ $1$ xuống $\frac{1}{3}$. Cái giá là bộ nhớ gấp đôi, và nó hiếm khi đáng: trong các lần chạy nêu sau @thm:hash-fks, một ô chỉ cần $1.155$ lần thử.
:::

::: solution exr:hash-cuckoo-compute
Phép thử `TestCuckooRuns` thực hiện các lần chạy này. Với $r = 11\,000$, đó là các lần chạy nêu sau @thm:hash-cuckoo, và mọi tập khóa đều đặt được. Với $r = 9000$, $97$ trong $100$ lần chạy cần băm lại, và trong cả $97$ lần đó, các khóa hoàn toàn không đặt được. Trên cả $100$ lần chạy với $r = 9000$, số lần đặt trung bình là $18\,179.9$.

Với $r = 11\,000$ ta có $\varepsilon = 0.1$, và @thm:hash-cuckoo áp dụng được, tuy các hằng số của nó quá lớn. Với $r = 9000$ ta có $q = n/r = 1.11 > 1$, và định lý không nói gì. Đồ thị chim cu có bậc trung bình $2n/(2r) = 1.11 > 1$, và các đồ thị ngẫu nhiên như vậy thường có một thành phần lớn có nhiều cạnh hơn đỉnh. Theo @prop:hash-cuckoo-placeable, không thuật toán nào đặt được các khóa như vậy, nên việc băm lại không phải là lỗi của quy tắc chèn.
:::

::: solution exr:hash-cuckoo-tight
Trên $A$, có ba khóa có cùng hai ô. Một cách đặt hợp lệ sẽ cho chúng ba ô khác nhau trong hai ô, và điều này là không thể.

Với một bộ ba $T$, gọi $A_T$ là biến cố ba khóa của nó chung cả hai ô. Ba giá trị của $h_1$ bằng nhau với xác suất $r^{-2}$, và ba giá trị của $h_2$ cũng vậy, một cách độc lập, nên $\mathbb{P}(A_T) = r^{-4}$. Với $n \ge 6$ ta có $(n - 1)(n - 2) \ge \frac{5}{6} \cdot \frac{4}{6} n^2 > \frac{1}{2}n^2$, nên $\binom{n}{3} \ge n^3/12$. Với $r \le 2n$,
$$ \sum_T \mathbb{P}(A_T) = \binom{n}{3} r^{-4} \ge \frac{n^3}{12 \cdot 16 n^4} = \frac{1}{192n} . $$
Bây giờ lấy $T \ne T'$. Nếu chúng chung hai khóa, $A_T \cap A_{T'}$ nói rằng bốn khóa chung cả hai ô, với xác suất $r^{-6}$; có nhiều nhất $n^4$ cặp có thứ tự như vậy. Nếu chúng chung một khóa, năm khóa chung cả hai ô, với xác suất $r^{-8}$, cho nhiều nhất $n^5$ cặp. Nếu chúng rời nhau, hai biến cố độc lập, với xác suất $r^{-8}$, cho nhiều nhất $n^6$ cặp. Với $r \ge n$, tổng thứ hai nhiều nhất là $n^{-2} + n^{-3} + n^{-2} \le 3/n^2$. Vậy $\mathbb{P}(A) \ge 1/(192n) - 3/n^2 \ge 1/(384n)$ với $n \ge 1152$. Với $r = (1 + \varepsilon)n$ và $\varepsilon \le 1$, cặp hàm đầu tiên thất bại với xác suất ít nhất $1/(384n)$, và số này có bậc $1/n$ của phần 2 của @thm:hash-cuckoo.
:::

::: solution exr:hash-bloom-exact
Với $m = 2$, hai giá trị của khóa độc lập và phân phối đều trên hai bit. Chúng bằng nhau với xác suất $\frac{1}{2}$, và khi đó một bit là $1$; nếu không, cả hai bit là $1$. Một truy vấn trúng hai bit 1 với xác suất $(j/m)^2$ khi $j$ bit là $1$, nên
$$ \rho = \frac{1}{2} \cdot \frac{1}{4} + \frac{1}{2} \cdot 1 = \frac{5}{8} . $$
Tỷ lệ cổ điển dùng $p_0 = (\frac{1}{2})^2 = \frac{1}{4}$ và cho $(\frac{3}{4})^2 = \frac{9}{16} < \frac{5}{8}$. Với $m = 3$, hai giá trị bằng nhau với xác suất $\frac{1}{3}$, nên $\rho = \frac{1}{3} \cdot \frac{1}{9} + \frac{2}{3} \cdot \frac{4}{9} = \frac{1}{3}$. Tỷ lệ cổ điển là $(1 - \frac{4}{9})^2 = \frac{25}{81} < \frac{27}{81}$. Cả hai bất đẳng thức là ngặt, như phần 2 của @prop:hash-bloom-rate nói với $k \ge 2$. Phép thử `TestSolutions` kiểm tra chính xác các phân số này.
:::

::: solution exr:hash-stash

1. Giả sử $\operatorname{ex}(G) \le s$. Một thành phần $K$ với $e_K \le v_K$ đặt được theo @prop:hash-cuckoo-placeable. Trong một thành phần với $e_K > v_K$, lấy một cây khung và thêm một cạnh nữa của $K$. $v_K$ cạnh này tạo thành một đồ thị liên thông với $v_K$ cạnh và $v_K$ đỉnh, nên đặt được theo cùng mệnh đề đó. Đặt $e_K - v_K$ khóa còn lại của $K$ vào kho phụ. Các thành phần khác nhau dùng các ô khác nhau, và kho phụ nhận $\operatorname{ex}(G) \le s$ khóa. Ngược lại, cho một tập $T$ gồm nhiều nhất $s$ khóa nằm trong kho phụ và các khóa khác nằm hợp lệ trong các bảng. Các khóa của một thành phần $K$ không thuộc $T$ nằm trong các ô khác nhau của $K$, nên $e_K - |T \cap K| \le v_K$. Do đó $|T \cap K| \ge \max(0, e_K - v_K)$, và lấy tổng theo $K$ cho $\operatorname{ex}(G) \le |T| \le s$.
2. Khi có $F$, thành phần của $A, \dots, F$ có $6$ cạnh và $5$ đỉnh, và các ô vẽ bằng vòng tròn rỗng là các thành phần không có cạnh. Vậy độ dư là $1$, và một kho phụ gồm một ô là đủ. Bốn cạnh song song tạo thành một thành phần với $4$ cạnh và $2$ đỉnh, nên độ dư là $2$.
3. Bậc là $10^{-6(s+1)}$. Với $s = 2$ nó là $10^{-18}$, và với $s = 3$ nó là $10^{-24}$. Vậy $s = 3$, sai khác hằng số của định lý.
:::

::: solution exr:hash-space-random

1. Đặt $Z = |Q(\sigma(S, R)) \setminus S|$. Theo tính tuyến tính, $\mathbb{E}Z = \sum_{y \notin S} \mathbb{P}(y \in Q(\sigma(S, R))) \le \varepsilon(u - n)$. Nếu $\varepsilon(u - n) = 0$ thì chắc chắn $Z = 0$. Nếu không, bất đẳng thức Markov cho $\mathbb{P}(Z \ge (1 + \eta)\varepsilon(u - n)) \le 1/(1 + \eta)$, nên $Z < (1 + \eta)\varepsilon(u - n)$ với xác suất ít nhất $\eta/(1 + \eta)$.
2. Gọi $(S, r)$ là tốt nếu $Z \le (1 + \eta)\varepsilon(u - n)$ khi $R = r$. Theo bước 1, $\sum_S \mathbb{P}((S, R) \text{ tốt}) \ge \frac{\eta}{1 + \eta}\binom{u}{n}$. Vế trái là trung bình theo $R$ của số tập tốt đối với $R$. Vậy có một giá trị $r_0$ có ít nhất $\frac{\eta}{1 + \eta}\binom{u}{n}$ tập tốt.
3. Cố định $R = r_0$. Đặt $M_\eta = n + (1 + \eta)\varepsilon(u - n)$. Nếu $M_\eta > u$ thì vế phải âm và không có gì phải chứng minh. Nếu không, chứng minh của @prop:hash-space-lower, áp dụng cho các tập tốt, cho $2^B\binom{\lfloor M_\eta \rfloor}{n} \ge \frac{\eta}{1 + \eta}\binom{u}{n}$. Cùng cận tích đó cho $2^B \ge \frac{\eta}{1 + \eta}(u/M_\eta)^n$, và lấy $\log_2$ cho khẳng định.
4. Với $\eta = 1/n$ ta có $\log_2\frac{1 + \eta}{\eta} = \log_2(n + 1)$. Đặt $M = n + \varepsilon(u - n)$. Khi đó $M_\eta \le (1 + \frac{1}{n})M$, và
$$ n\log_2\frac{M_\eta}{M} \le n\log_2\Bigl(1 + \frac{1}{n}\Bigr) \le \log_2 e < 1.45 , $$
vì $\ln(1 + t) \le t$. Vậy $B \ge n\log_2(u/M) - \log_2(n + 1) - 1.45$. Với $u = 2^{32}$, $n = 10^6$ và $\varepsilon = 0.01$, phần mất là $2.1 \cdot 10^{-5}$ bit cho mỗi khóa, nên cận vẫn là $6.61$ bit cho mỗi khóa.
:::

::: solution exr:hash-fingerprints

1. Hàm $g$ là đơn ánh trên $S$, nên không khóa nào ghi đè lên khóa khác, và ô $g(x)$ chứa $\varphi(x)$ với $x \in S$. Vì $|S| = n$, ánh xạ $g$ là một song ánh từ $S$ lên $n$ ô. Với $y \notin S$, ô $g(y)$ chứa $\varphi(x')$ của khóa duy nhất $x' \in S$ có $g(x') = g(y)$, và $x' \ne y$. Hàm $g$ không phụ thuộc vào $\varphi$, và $\varphi(y)$ phân phối đều và độc lập với $\varphi(x')$. Vậy câu trả lời là “có” với xác suất $2^{-f}$.
2. Ta cần $2^{-f} \le 0.01$, nên $f \ge \log_2 100 = 6.64$ và $f = 7$, với tỷ lệ $2^{-7} = 0.0078$. Bảng dùng $7 + a$ bit cho mỗi khóa, so với $9.585$ của bộ lọc Bloom và cận dưới $6.61$. Nó tốt hơn bộ lọc Bloom khi $a < 2.585$. Có một hàm $g$ như vậy với $a$ nhỏ hay không, và có thể tìm nó nhanh đến mức nào, là một câu hỏi riêng, mà bài tập này bỏ qua bằng giả thiết của nó.
:::

::: solution exr:hash-linear-probing

1. Đặt $Z_i = Y_i - \pi_i$, nên $\mathbb{E}Z_i = 0$ và $|Z_i| \le 1$. Khai triển $\mathbb{E}(\sum_i Z_i)^4$ thành một tổng của các $\mathbb{E}[Z_a Z_b Z_c Z_d]$. Có nhiều nhất bốn chỉ số xuất hiện, nên các thừa số ứng với các chỉ số khác nhau độc lập. Nếu có một chỉ số xuất hiện đúng một lần thì số hạng là $0$. Còn lại là $\sum_i \mathbb{E}Z_i^4$ và các số hạng có hai chỉ số, mỗi chỉ số hai lần. Với một cặp $\{i, j\}$ có $\binom{4}{2} = 6$ thứ tự như vậy, nên chúng cộng lại thành $3\sum_{i \ne j} \mathbb{E}Z_i^2\,\mathbb{E}Z_j^2$. Vì $\mathbb{E}Z_i^4 \le \mathbb{E}Z_i^2 = \pi_i(1 - \pi_i) \le \pi_i$, tổng cộng nhiều nhất là $\mu + 3\mu^2$. Bất đẳng thức Markov cho $(X - \mu)^4$ cho cận của đuôi.
2. Một khóa lưu trong ô $c$ đã dò các ô từ giá trị băm $h$ của nó tới $c$, và tất cả các ô đó trừ $c$ đều đầy. Các ô không bao giờ trở thành rỗng, nên cuối cùng mọi ô từ $h$ tới $c$ đều đầy, và $h$ nằm trong đoạn đầy của $c$. Một đoạn đầy độ dài $L$ lưu $L$ khóa, và tất cả chúng được băm vào nó. Vì $n \le r/3 < r$, có ô rỗng. Một phép tìm kiếm $x$ đọc $h(x)$ và các ô đầy tiếp theo, rồi một ô rỗng. Các ô đầy được đọc nằm trong đoạn đầy chứa $h(x)$, nên luôn có $T \le 1 + R$.
3. Viết các ô của $I$ là $h(x) + t$ với $-(L - 1) \le t \le L - 1$. Vì $L < 8 \cdot 2^j$, mỗi khối gặp $I$ có $-8 \le i \le 7$. Các khối gặp $I$ là liên tiếp, và có nhiều nhất $L/2^j + 2 \le \frac{3}{2}L/2^j$ khối như vậy, vì $L \ge 4 \cdot 2^j$. Mỗi khóa được băm vào $I$ thì được băm vào một trong các khối đó. Nếu mỗi khối có ít hơn $\frac{2}{3}2^j$ khóa thì ít hơn $\frac{3}{2}(L/2^j) \cdot \frac{2}{3}2^j = L$ khóa được băm vào $I$.
4. Ở đây $4 \cdot 2^j \le R \le n < r$, nên $2^j < r/4$, và mỗi khối là một tập gồm $2^j$ ô khác nhau. Cố định $h(x) = c$ và một khối $B_i$. Khi đó các biến chỉ thị của $h(y) \in B_i$, với $y \in S$, độc lập $4$-bộ với $\pi = 2^j/r$, và $\mu = \alpha 2^j \le 2^j/3$. Bước 1 với $t = \frac{2}{3}2^j - \mu \ge \frac{1}{3}2^j$ cho
$$ \mathbb{P}\Bigl(X \ge \tfrac{2}{3}2^j\Bigr) \le \frac{2^j/3 + 4^j/3}{(2^j/3)^4} = \frac{27(2^j + 4^j)}{16^j} \le \frac{54}{4^j} . $$
Theo bước 3 và cận hợp trên $16$ khối, $\mathbb{P}(4 \cdot 2^j \le R < 8 \cdot 2^j) \le 16 \cdot 54 \cdot 4^{-j} = 864 \cdot 4^{-j}$. Các độ dài $R \le 3$ đóng góp nhiều nhất $3$ vào $\mathbb{E}R$, nên
$$ \mathbb{E}R \le 3 + \sum_{j \ge 0} 8 \cdot 2^j \cdot 864 \cdot 4^{-j} = 3 + 6912 \sum_{j \ge 0} 2^{-j} = 13\,827 , $$
và $\mathbb{E}T \le 13\,828$ theo bước 2. Hằng số này thô. Pagh, Pagh và Ružić [@paghpaghruzic2009] dùng các khoảng bắt đầu tại $h(x)$ và được các cận với mọi mức tải nhỏ hơn $1$.
:::

::: solution exr:hash-lean
Ánh xạ ngược gửi $(u, v)$ tới $a = (u - v)/(x - y)$ và $b = u - ax$, như trong chứng minh của @prop:hash-affine. `Function.bijective_iff_has_inverse` biến tính song ánh thành một ánh xạ ngược hai phía. Điều `x - y ≠ 0` có từ `sub_ne_zero`, và `field_simp` và `ring` kiểm tra hai đẳng thức trong trường `ZMod p`.

```lean
import Mathlib.Tactic
import Mathlib.Data.ZMod.Basic

theorem affine_pair_bijective (p : ℕ) [Fact p.Prime] (x y : ZMod p) (hxy : x ≠ y) :
    Function.Bijective
      (fun ab : ZMod p × ZMod p => (ab.1 * x + ab.2, ab.1 * y + ab.2)) := by
  have hne : x - y ≠ 0 := sub_ne_zero.mpr hxy
  refine Function.bijective_iff_has_inverse.mpr
    ⟨fun uv => ((uv.1 - uv.2) / (x - y), uv.1 - (uv.1 - uv.2) / (x - y) * x), ?_, ?_⟩
  · rintro ⟨a, b⟩
    simp only [Prod.mk.injEq]
    constructor
    · field_simp
      ring
    · field_simp
      ring
  · rintro ⟨u, v⟩
    simp only [Prod.mk.injEq]
    constructor
    · ring
    · field_simp
      ring
```

Mã nguồn đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
