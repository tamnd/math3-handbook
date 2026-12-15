---
title: Các lớp và chu kỳ
source: content/P1-probability/12-markov/03-markov-classes.md
source_hash: "388a7bfc"
translator: agent
reviewed_by: ""
---

Một số trạng thái của một xích có thể đến được nhau và một số thì không. Một con bạc có 5 đơn vị có thể đến 0, nhưng một con bạc có 0 đơn vị thì ở lại 0. Mục này chia các trạng thái thành các lớp, và nó đo nhịp điệu của các lần quay lại một trạng thái. Cả hai ý tưởng đều đến từ đồ thị chuyển.

## Các lớp liên thông

::: definition def:markov-accessible (Trạng thái đến được và trạng thái liên thông)
Cho $P$ là một ma trận chuyển trên $S$. Một trạng thái $j$ [đến được]{.idx} từ một trạng thái $i$, viết là $i \to j$, nếu $P^n(i, j) > 0$ với một $n \ge 0$ nào đó. Các trạng thái $i$ và $j$ liên thông với nhau, viết là $i \leftrightarrow j$, nếu $i \to j$ và $j \to i$.
:::

Theo @eq:markov-paths, $P^n(i, j) > 0$ đúng khi đồ thị chuyển có một hành trình độ dài $n$ từ $i$ đến $j$ dọc theo các mũi tên: một tổng các số hạng không âm là dương khi có một số hạng dương. Vậy $i \to j$ khi đồ thị có một hành trình có hướng từ $i$ đến $j$. Mỗi trạng thái đến được từ chính nó, với hành trình độ dài 0, vì $P^0(i, i) = 1$.

::: proposition prop:markov-communicate-equivalence (Liên thông là một quan hệ tương đương)
Quan hệ $\leftrightarrow$ là một [[equivalence-relation|quan hệ tương đương]] trên $S$ (@def:equivalence-relation).
:::

::: proof
Nó có tính phản xạ, vì $i \to i$. Nó có tính đối xứng, vì định nghĩa của $i \leftrightarrow j$ đối xứng theo $i$ và $j$. Về tính bắc cầu, chỉ cần chứng minh rằng $i \to j$ và $j \to k$ cho $i \to k$. Lấy $m$ và $n$ với $P^m(i, j) > 0$ và $P^n(j, k) > 0$. Theo @eq:markov-ck, $P^{m+n}(i, k) = \sum_l P^m(i, l) P^n(l, k) \ge P^m(i, j) P^n(j, k) > 0$, vì mọi số hạng của tổng đều không âm.
:::

Bất đẳng thức trong chứng minh này được dùng lặp đi lặp lại trong chương này: với mọi trạng thái $i, j, k$ và mọi $m, n \ge 0$,
$$ P^{m+n}(i, k) \ge P^m(i, j) \, P^n(j, k) . $$ {#eq:markov-ck-lower}
Nói bằng lời: một cách để đi từ $i$ đến $k$ trong $m + n$ bước là đi qua $j$ tại thời điểm $m$.

::: definition def:communicating-class (Lớp liên thông)
Các lớp tương đương của $\leftrightarrow$ (@def:equivalence-class) là các **lớp liên thông** của xích. Một tập trạng thái $C$ là một **lớp đóng** nếu nó là một lớp liên thông và $P(i, j) = 0$ với mọi $i \in C$ và $j \notin C$. Một trạng thái $i$ với $P(i, i) = 1$ là một **trạng thái hấp thụ**.
:::

Một xích đi vào một lớp đóng thì không bao giờ rời nó. Một trạng thái hấp thụ $i$ tự nó tạo thành lớp đóng $\{i\}$. Trong bài toán phá sản của con bạc, các trạng thái 0 và $N$ là hấp thụ. Các trạng thái $1, \dots, N - 1$ tạo thành một lớp, và lớp này không đóng: từ 1 xích đi đến 0 với xác suất $q$.

::: definition def:irreducible-chain (Xích tối giản)
Một xích là **tối giản** nếu mọi trạng thái của nó liên thông với nhau, tức là $S$ là một lớp liên thông.
:::

Xích thời tiết là tối giản, vì mọi phần tử của ma trận của nó đều dương. Bước ngẫu nhiên đơn giản trên $\mathbb{Z}$ là tối giản: nó đi từ $i$ đến $j > i$ trong $j - i$ bước sang phải. Xích Ehrenfest là tối giản vì cùng lý do. Một bước ngẫu nhiên trên một đồ thị là tối giản đúng khi đồ thị [[connected-graph|liên thông]] (@def:connected), vì các mũi tên của nó là các cạnh của đồ thị, theo cả hai chiều.

::: example ex:markov-classes (Một xích có ba lớp)
Trên các trạng thái $1, 2, 3, 4, 5$ cho xích đi từ 1 đến 2 hoặc 3 với xác suất $\frac12$ mỗi trạng thái, và từ 2 đến 1, 2 hoặc 5 với xác suất $\frac13$ mỗi trạng thái. Cho nó đi từ 3 đến 4, từ 4 đến 3 hoặc 4 với xác suất $\frac12$ mỗi trạng thái, và cho 5 là hấp thụ. @fig:classes cho thấy đồ thị. Các hành trình $1 \to 2 \to 1$ cho thấy $1 \leftrightarrow 2$, và $3 \to 4 \to 3$ cho thấy $3 \leftrightarrow 4$. Không có mũi tên nào rời tập $\{3, 4\}$ hoặc tập $\{5\}$, nên không trạng thái nào trong số này đến được 1 hoặc 2. Các lớp là $\{1, 2\}$, $\{3, 4\}$ và $\{5\}$. Hai lớp cuối là đóng, và lớp đầu thì không: từ 1 xích đi đến 3, và từ 2 nó đi đến 5. Một xích bắt đầu tại 1 hoặc 2 rời $\{1, 2\}$ vào một thời điểm nào đó và không bao giờ quay lại. @sec:markov-hitting tính rằng nó kết thúc trong $\{5\}$ với xác suất $\frac13$ từ 1 và $\frac23$ từ 2.
:::

::: figure fig:classes {fig=p1-classes width=0.85}
Xích của @ex:markov-classes. Các hộp là ba lớp liên thông của nó. Các lớp đóng $\{3, 4\}$ và $\{5\}$ được tô bóng: một khi xích ở trong một lớp như vậy, nó ở lại đó. Lớp $\{1, 2\}$ không đóng, và xích rời nó vĩnh viễn.
:::

Các lớp và các mũi tên giữa chúng tạo thành một đồ thị có hướng không có chu trình có hướng. Nếu một mũi tên đi từ lớp $C$ đến lớp $D$ và một hành trình quay lại từ $D$ về $C$, thì các trạng thái của $C$ và $D$ sẽ liên thông với nhau, và $C$ và $D$ sẽ là một lớp. Vậy một xích hữu hạn luôn có một lớp đóng: bắt đầu trong một lớp và đi theo các mũi tên ra khỏi các lớp; không lớp nào lặp lại, nên sau hữu hạn lần di chuyển hành trình dừng trong một lớp không có mũi tên đi ra.

## Chu kỳ của một trạng thái

Xích Ehrenfest di chuyển một quả bóng ở mỗi bước. Vậy số quả bóng trong bình bên trái đổi tính chẵn lẻ ở mỗi bước, và xích chỉ có thể quay lại điểm xuất phát sau một số chẵn bước. Nhịp điệu này là chu kỳ.

::: definition def:period (Chu kỳ)
Cho $i$ là một trạng thái với $P^n(i, i) > 0$ với một $n \ge 1$ nào đó, và cho $R(i) = \{n \ge 1 : P^n(i, i) > 0\}$ là tập các thời điểm quay lại có thể có. **Chu kỳ** $d(i)$ của $i$ là ước chung lớn nhất của $R(i)$: số nguyên dương lớn nhất chia hết mọi phần tử của $R(i)$. Trạng thái $i$ là không tuần hoàn nếu $d(i) = 1$. Một xích là **không tuần hoàn** nếu mọi trạng thái của nó đều không tuần hoàn.
:::

Ước chung lớn nhất của một tập vô hạn các số nguyên dương tồn tại, và nó là ước chung lớn nhất của hữu hạn phần tử của tập. Liệt kê các phần tử $a_1 < a_2 < \cdots$ của tập và cho $g_k$ là ước chung lớn nhất của $a_1, \dots, a_k$ (@def:gcd, lấy hai số một lần). Khi đó $g_{k+1}$ chia hết $g_k$, nên $g_1 \ge g_2 \ge \cdots \ge 1$. Một dãy số nguyên dương không tăng thì là hằng từ một $k$ nào đó trở đi. Giá trị cuối cùng của nó chia hết mọi $a_k$, và nó là số lớn nhất có tính chất này.

Tập $R(i)$ đóng với phép cộng: nếu $m, n \in R(i)$ thì $P^{m+n}(i, i) \ge P^m(i, i) P^n(i, i) > 0$ theo @eq:markov-ck-lower. Nếu $P(i, i) > 0$ thì $1 \in R(i)$ và $d(i) = 1$.

::: proposition prop:markov-period-class (Chu kỳ là một tính chất của lớp)
Hai trạng thái liên thông với nhau có cùng chu kỳ. Đặc biệt, mọi trạng thái của một xích tối giản có cùng một chu kỳ.
:::

::: proof
Cho $i \leftrightarrow j$ với $i \ne j$. Lấy $a$ và $b$ với $P^a(i, j) > 0$ và $P^b(j, i) > 0$. Theo @eq:markov-ck-lower, $P^{a+b}(i, i) \ge P^a(i, j) P^b(j, i) > 0$, nên $a + b \in R(i)$. Với $n \in R(j)$, hành trình từ $i$ đến $j$, rồi từ $j$ quay lại $j$ trong $n$ bước, rồi từ $j$ đến $i$ cho $P^{a+n+b}(i, i) \ge P^a(i, j) P^n(j, j) P^b(j, i) > 0$. Vậy $d(i)$ chia hết cả $a + b$ và $a + n + b$, và nó chia hết hiệu $n$ của chúng. Do đó $d(i)$ là một ước chung của $R(j)$, và $d(i) \le d(j)$. Cùng lập luận với $i$ và $j$ đổi chỗ cho $d(j) \le d(i)$.
:::

::: example ex:markov-ehrenfest-period (Xích Ehrenfest có chu kỳ 2)
Lấy $M = 3$ quả bóng. Xích đi từ $k$ đến $k \pm 1$, nên mỗi bước đổi tính chẵn lẻ của $k$, và $R(0)$ chỉ chứa các số chẵn. Hành trình $0 \to 1 \to 0$ có xác suất $1 \cdot \frac13$, nên $2 \in R(0)$ và $d(0) = 2$. Theo @prop:markov-period-class cả bốn trạng thái có chu kỳ 2. @fig:periodic-chain cho thấy các xác suất quay lại $P^n(0, 0)$. Chúng bằng 0 tại mọi $n$ lẻ, và dọc theo các $n$ chẵn chúng tiến đến $\frac14$, không phải một giới hạn duy nhất.
:::

::: figure fig:periodic-chain {fig=p1-periodic-chain width=1}
(a) Xích Ehrenfest với 3 quả bóng; trạng thái là số quả bóng trong bình bên trái. Các trạng thái chẵn được tô bóng. Mỗi bước đi từ một trạng thái chẵn đến một trạng thái lẻ hoặc ngược lại. (b) Xác suất quay lại $P^n(0, 0)$ với $n = 0, 1, \dots, 20$. Nó bằng 0 tại $n$ lẻ, bằng $\frac13$ tại $n = 2$, và dọc theo $n$ chẵn nó tiến đến đường nét đứt tại $\frac14$. Vậy $P^n(0, 0)$ không có giới hạn.
:::

Cùng lập luận chẵn lẻ đúng cho bước ngẫu nhiên đơn giản trên $\mathbb{Z}$, có chu kỳ 2. Với bước ngẫu nhiên trên một đồ thị liên thông, chu kỳ là 1 hoặc 2, và đồ thị quyết định là số nào.

::: example ex:markov-graph-period (Chu kỳ của một bước ngẫu nhiên trên đồ thị)
Cho $G$ là một đồ thị liên thông có ít nhất một cạnh, và cho $u$ là một đỉnh. Hành trình $u \to v \to u$ dọc theo một cạnh cho thấy $2 \in R(u)$, nên $d(u)$ là 1 hoặc 2. Nếu $G$ là [[bipartite-graph|đồ thị hai phía]] (@def:bipartite-graph), mỗi bước đi từ một phía sang phía kia, nên mỗi hành trình khép kín có độ dài chẵn và $d(u) = 2$. Nếu $G$ không phải đồ thị hai phía, nó có một chu trình độ dài lẻ $\ell$ theo @thm:bipartite-odd-cycle. Cho $r$ là khoảng cách từ $u$ đến chu trình. Đi đến chu trình trong $r$ bước, đi quanh nó trong $\ell$ bước, và quay về trong $r$ bước: đây là một hành trình khép kín độ dài lẻ $2r + \ell$. Vậy $R(u)$ chứa 2 và một số lẻ, và $d(u) = 1$.
:::

Một xích tuần hoàn có thể được làm cho không tuần hoàn. Xích lười của $P$ có ma trận chuyển $\frac12 (P + I)$: ở mỗi bước nó ở yên tại chỗ với xác suất $\frac12$, và nếu không thì nó thực hiện một bước của $P$. Ở đây $I(i, j)$ bằng 1 khi $i = j$ và bằng 0 trong trường hợp còn lại. Mỗi trạng thái của xích lười có $P(i, i) \ge \frac12 > 0$, nên xích lười không tuần hoàn, và nó có cùng các lớp như $P$. Mục 7 dùng xích Ehrenfest lười.

## Các xích không tuần hoàn có lũy thừa dương

Với một trạng thái không tuần hoàn, mọi thời điểm đủ lớn đều là một thời điểm quay lại có thể có. Chứng minh dùng đẳng thức Bézout từ F1 (@thm:bezout).

::: lemma lem:markov-aperiodic-power (Các thời điểm quay lại lớn)
Cho $A$ là một tập các số nguyên dương đóng với phép cộng và có ước chung lớn nhất bằng 1. Khi đó có một $N$ với $n \in A$ với mọi $n \ge N$.
:::

::: proof
Theo nhận xét sau @def:period, có hữu hạn phần tử $a_1, \dots, a_r$ của $A$ có ước chung lớn nhất bằng 1. Trước hết ta tìm các số nguyên $c_1, \dots, c_r$ với $c_1 a_1 + \dots + c_r a_r = 1$, bằng quy nạp theo $r$. Với $r = 1$, $a_1 = 1$ và $c_1 = 1$. Với $r \ge 2$, cho $g$ là ước chung lớn nhất của $a_1, \dots, a_{r-1}$. Theo quy nạp, $g$ là một tổ hợp nguyên của $a_1, \dots, a_{r-1}$. Mỗi ước chung của $g$ và $a_r$ chia hết mọi số $a_1, \dots, a_r$, nên $\gcd(g, a_r) = 1$, và @thm:bezout cho $x g + y a_r = 1$. Thay tổ hợp của $g$ vào phương trình này.

Bây giờ cho $p$ là tổng các số hạng $c_k a_k$ với $c_k > 0$, và cho $q$ là đối của tổng các số hạng với $c_k < 0$. Khi đó $p - q = 1$, và $p \in A$ vì $A$ đóng với phép cộng. Nếu $q = 0$ thì $p = 1 \in A$, và mọi $n \ge 1$ là một tổng các số một, nên $N = 1$ thỏa mãn. Nếu không thì cũng có $q \in A$. Cho $N = q^2$ và $n \ge N$. Chia: $n = aq + b$ với $0 \le b < q$, nên $a \ge q > b$. Khi đó
$$ n = aq + b(p - q) = (a - b) q + b p , $$
một tổng của $a - b \ge 1$ bản sao của $q$ và $b \ge 0$ bản sao của $p$. Vậy $n \in A$.
:::

::: proposition prop:markov-positive-power (Các lũy thừa dương)
Cho $P$ là ma trận chuyển của một xích tối giản không tuần hoàn trên một tập hữu hạn $S$. Khi đó có một $n_0$ với $P^n(i, j) > 0$ với mọi trạng thái $i, j$ và mọi $n \ge n_0$.
:::

::: proof
Với mỗi trạng thái $i$, tập $R(i)$ đóng với phép cộng và có ước chung lớn nhất bằng 1, nên theo @lem:markov-aperiodic-power nó chứa mọi $n \ge N_i$. Với mỗi cặp $i, j$ chọn $m_{ij}$ với $P^{m_{ij}}(i, j) > 0$, theo tính tối giản. Với $n \ge N_i + m_{ij}$, @eq:markov-ck-lower cho
$$ P^n(i, j) \ge P^{n - m_{ij}}(i, i) \, P^{m_{ij}}(i, j) > 0 . $$
Lấy $n_0$ là số lớn nhất trong hữu hạn số $N_i + m_{ij}$.
:::

Mệnh đề không đúng với các xích tuần hoàn: trong xích Ehrenfest, $P^n(0, 0) = 0$ với mọi $n$ lẻ. Nó cũng không đúng với các xích không tối giản, khi một số $P^n(i, j)$ bằng 0 với mọi $n$. Mục 7 dùng nó để làm cho hai bản sao của một xích gặp nhau.

::: pitfall pit:markov-period-one-step
Chu kỳ không phải là độ dài của lần quay lại ngắn nhất. Một trạng thái có các thời điểm quay lại có thể có là 4, 6, 8, 10, và cứ thế, có chu kỳ 2, không phải 4. Ngoài ra, một trạng thái có thể có chu kỳ 1 với $P(i, i) = 0$: trong xích của @ex:markov-three, trạng thái 1 có $P(1, 1) = 0$, nhưng nó quay lại trong 2 bước dọc theo $1 \to 2 \to 1$ và trong 3 bước dọc theo $1 \to 2 \to 3 \to 1$, nên $d(1) = 1$.
:::

::: check chk:markov-classes
1. Hãy tìm các lớp liên thông của bài toán phá sản của con bạc với $N = 4$, và cho biết lớp nào đóng.
2. Hãy tìm chu kỳ của mỗi trạng thái của xích của @ex:markov-three. Xích có tối giản không?
3. Đồ thị chu trình với 5 đỉnh có một bước ngẫu nhiên. Chu kỳ của nó là bao nhiêu? Chu kỳ với chu trình 6 đỉnh là bao nhiêu?
:::
