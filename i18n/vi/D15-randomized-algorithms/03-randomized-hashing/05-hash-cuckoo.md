---
title: "Băm chim cu"
source: content/D15-randomized-algorithms/03-randomized-hashing/05-hash-cuckoo.md
source_hash: "54288438"
translator: agent
reviewed_by: ""
---

**Băm chim cu** lưu mỗi khóa $x$ trong ô $h_1(x)$ của $T_1$ hoặc trong ô $h_2(x)$ của $T_2$, như trong @sec:hash-cuckoo-graph. Một khóa mới chiếm ngay ô của nó trong $T_1$. Nếu ô này đầy, khóa cũ của ô bị đẩy ra và chuyển tới ô của nó trong bảng kia, ở đó nó có thể đẩy ra một khóa khác, và cứ thế. Tên gọi này lấy từ loài chim cu, vì chim cu non đẩy các quả trứng khác ra khỏi tổ.

::: algorithm alg:hash-cuckoo-insert (Chèn vào một bảng băm chim cu)
Đầu vào: các bảng $T_1$ và $T_2$ gồm $r$ ô chứa một cách đặt hợp lệ, các hàm $h_1$ và $h_2$, một khóa $x$ không có trong bảng, và một cận $L \ge 1$.

1. Đặt $j = 1$.
2. Lặp lại nhiều nhất $L$ lần:
3. $\quad$ đặt $x$ vào ô $h_j(x)$ của $T_j$; nếu trước đó ô này rỗng, dừng;
4. $\quad$ nếu không, cho $x$ là khóa trước đó nằm trong ô, và đặt $j = 3 - j$.
5. Nếu vòng lặp kết thúc mà không dừng ở bước 3, băm lại: rút các hàm mới $h_1$ và $h_2$, và xóa trắng cả hai bảng. Sau đó chèn lại, theo thứ tự cũ, mọi khóa mà các bảng chứa lúc đầu, rồi chèn khóa đầu vào. Một lần băm lại có thể lại gây ra băm lại.
:::

Mỗi lần thực hiện bước 3 là một lần đặt. Một phép xóa làm rỗng ô của $x$. Dưới đây là vòng lặp viết bằng Go, với các bảng `T[0]` và `T[1]` và ô rỗng được ghi là $-1$.

```go file=examples/D15/hashing/hashing.go region=insert
side := 0
for i := 1; i <= maxLoop; i++ {
    pos := c.cell(side, x)
    x, c.T[side][pos] = c.T[side][pos], x // place x, and take out the old key
    c.Moves++
    if x == -1 {
        return i, true
    }
    side = 1 - side // the old key goes to its cell in the other table
}
return maxLoop, false
```

::: example ex:hash-cuckoo-insert (Các lần chuyển trong một bảng nhỏ)
Lấy $r = 5$ và các khóa của @fig:hash-cuckoo-graph, được chèn theo thứ tự $A, B, C, D, E$. Khóa $A$ vào ô $0$ của $T_1$, với $1$ lần đặt. Khóa $B$ chiếm ô $0$ của $T_1$ và đẩy $A$ vào ô $h_2(A) = 1$ của $T_2$, với $2$ lần đặt. Khóa $C$ thấy ô $1$ của $T_1$ rỗng. Lúc này $T_1$ chứa $B$ và $C$ trong các ô $0$ và $1$, và $T_2$ chứa $A$ trong ô $1$.

Khóa $D$ chiếm ô $1$ của $T_1$ và đẩy $C$ ra. Sau đó $C$ đến ô $1$ của $T_2$ và đẩy $A$ ra. Sau đó $A$ đến ô $0$ của $T_1$ và đẩy $B$ ra. Sau đó $B$ đến ô $2$ của $T_2$, và ô này rỗng. Việc này gồm $4$ lần đặt, như @fig:hash-cuckoo-moves cho thấy. Khóa $E$ cũng cần $4$ lần đặt, nên năm khóa tốn tổng cộng $12$ lần đặt.

Bây giờ hãy chèn $F$, với $h_1(F) = 1$ và $h_2(F) = 2$. Các lần chuyển là $F, C, A, E, C, F, B, A, E, B$ vào các ô $1, 1, 0, 1, 1, 2, 0, 1, 0, 2$, lần lượt xen kẽ của $T_1$ và $T_2$. Sau $10$ lần chuyển này, các bảng trở lại như trước lần chuyển đầu tiên, và $F$ lại là khóa đang chờ, nên các lần chuyển lặp lại với chu kỳ $10$. Việc này kết thúc sau $L$ lần đặt bằng một lần băm lại. Không thuật toán nào có thể làm tốt hơn với các hàm này: theo @prop:hash-cuckoo-placeable, không thể đặt sáu khóa này, vì thành phần của chúng có $6$ cạnh và $5$ đỉnh.
:::

::: figure fig:hash-cuckoo-moves {fig=d15-hash-cuckoo-moves width=0.8}
Phép chèn $D$ trong @ex:hash-cuckoo-insert. Bên trái: các bảng lúc trước, với $B$ và $C$ trong các ô $0$ và $1$ của $T_1$ và $A$ trong ô $1$ của $T_2$. Bên phải: các bảng lúc sau, với bốn lần chuyển theo thứ tự. $D$ vào ô $1$ của $T_1$, $C$ đến ô $1$ của $T_2$, $A$ đến ô $0$ của $T_1$, và $B$ đến ô $2$ của $T_2$.
:::

Bổ đề sau cho thấy một phép chèn dài hoặc gặp một thành phần có hai chu trình, hoặc để lại một đường đi dài bắt đầu tại một ô của $x$. Cả hai đều hiếm theo @lem:hash-cuckoo-paths.

::: lemma lem:hash-cuckoo-walk (Hành trình của một phép chèn) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Chạy @alg:hash-cuckoo-insert cho một khóa $x$ trên các bảng chứa một cách đặt hợp lệ của một tập $S'$. Gọi $K$ là thành phần chứa cạnh của $x$ trong đồ thị chim cu của $S' \cup \{x\}$, và giả sử $K$ có số cạnh nhiều nhất bằng số đỉnh. Giả sử vòng lặp thực hiện ít nhất $t$ lần đặt. Khi đó đồ thị chim cu của $S' \cup \{x\}$ có một đường đi độ dài ít nhất $\lceil (t - 3)/3 \rceil$ không dùng cạnh của $x$. Đường đi này bắt đầu tại $(1, h_1(x))$ hoặc tại $(2, h_2(x))$.
:::

::: proof
Viết $z_0 = x$ và $c_0 = (1, h_1(x))$. Lần đặt thứ $k + 1$ đặt $z_k$ vào đỉnh $c_k$. Nếu $c_k$ đầy, khóa $z_{k+1}$ của nó bị đẩy ra, và $c_{k+1}$ là đầu kia của cạnh của $z_{k+1}$. Vậy cạnh của $z_{k+1}$ nối $c_k$ và $c_{k+1}$. Gọi $j$ là chỉ số đầu tiên với $c_j \in \{c_0, \dots, c_{j-1}\}$, chẳng hạn $c_j = c_i$ với $i < j$, nếu có một chỉ số như vậy. Trước đó, các đỉnh $c_0, \dots, c_{j-1}$ đôi một khác nhau. Mỗi $z_k$ với $1 \le k \le j$ là khóa của ô $c_{k-1}$ trước phép chèn, nên các khóa này đôi một khác nhau.

*Giai đoạn 1.* Nếu không có sự lặp lại nào, hành trình dừng ở một ô rỗng. Sau $t$ lần đặt, các đỉnh $c_0, \dots, c_{t-1}$ và các khóa $z_1, \dots, z_{t-1}$ tạo thành một đường đi độ dài $t - 1$ từ $c_0$ không dùng $x$. Vì $t - 1 \ge (t - 3)/3$, khẳng định đúng.

*Giai đoạn 2.* Giả sử sự lặp lại $c_j = c_i$ xảy ra. Khóa $z_j$ vào $c_i$, lúc này ô đó chứa $z_i$ nếu $i \ge 1$, và chứa $z_0 = x$ nếu $i = 0$. Khóa $z_i$ trở lại $c_{i-1}$ và đẩy $z_{i-1}$ ra, và cứ thế, cho đến khi $z_1$ trở lại $c_0$ và đẩy $x$ ra. Đó là $i$ lần đặt. Sau đó $x$ đến $d_0 = (2, h_2(x))$. Cho đến lúc này có $j + i + 2$ lần đặt, với $i \le j - 1$. Đường đi $c_0, \dots, c_{j-1}$ có độ dài $j - 1$ và không dùng $x$.

*Giai đoạn 3.* Từ $d_0$, một hành trình thứ hai bắt đầu, qua các đỉnh $d_0, d_1, \dots$ với các khóa bị đẩy ra $y_1, y_2, \dots$, theo cùng cách đó. Các cạnh $z_{i+1}, \dots, z_j$ tạo thành một chu trình $Z$ qua $c_i$, và $x$ không nằm trên $Z$. Nếu $d_0$ là một trong các đỉnh $c_0, \dots, c_{j-1}$, cạnh của $x$ và đường đi thứ nhất sẽ khép thành một chu trình thứ hai, đi qua $x$. Nếu một đỉnh $d_k$ sau đó bằng một $c_l$ nào đó hoặc bằng một $d_{k'}$ nào đó đứng trước, hành trình thứ hai sẽ khép thành một chu trình qua $x$ hoặc một chu trình gồm các khóa $y$ khác với $Z$. Một chu trình thứ hai trong $K$ sẽ làm $K$ có nhiều cạnh hơn đỉnh. Vậy các đỉnh $d_0, d_1, \dots$ là mới và đôi một khác nhau, và chúng tạo thành một đường đi không dùng $x$. Vì $K$ hữu hạn, hành trình dừng ở một ô rỗng.

*Đếm.* Giả sử có $t$ lần đặt được thực hiện, và hành trình thứ hai đã đến $d_m$, nên $t \le j + i + 2 + m$. Đặt $M = \max(j - 1, m)$. Khi đó
$$ t \le 2j + m + 1 = 2(j - 1) + m + 3 \le 3M + 3 , $$
nên $M \ge (t - 3)/3$. Nếu phép chèn dừng trong giai đoạn 2 thì $t \le 2j \le 3(j - 1) + 3$, và ta có cùng kết luận với $M = j - 1$. Vì $M$ là một số nguyên, một trong hai đường đi có độ dài ít nhất $\lceil (t - 3)/3 \rceil$.
:::

Chứng minh cũng cho thấy vòng lặp dừng sau nhiều nhất $2v$ lần đặt nếu $K$ có $v$ đỉnh và nhiều nhất một chu trình. Trong định lý sau, “thời gian kỳ vọng $O(1)$ cho mỗi lần chèn” nghĩa là cả $n$ lần chèn, kể cả mọi lần băm lại, thực hiện nhiều nhất $C(\varepsilon)n$ lần đặt theo kỳ vọng. Ở đây $C(\varepsilon)$ không phụ thuộc vào $n$ và cũng không phụ thuộc vào các khóa.

::: theorem thm:hash-cuckoo (Băm chim cu) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $\varepsilon > 0$, cho $n \ge 1$ và $r \ge (1 + \varepsilon)n$, và cho $L = 3\lceil 2\log_{1+\varepsilon} r \rceil + 3$. Chèn $n$ khóa khác nhau $x_1, \dots, x_n$, đã cố định từ trước, vào các bảng rỗng bằng @alg:hash-cuckoo-insert với cận $L$. Cho $h_1$ và $h_2$ là ngẫu nhiên hoàn toàn, và cho mỗi lần băm lại rút các hàm ngẫu nhiên hoàn toàn độc lập với mọi hàm trước đó. Đặt
$$ c_\varepsilon = 2 + \frac{48(1 + \varepsilon)^5}{\varepsilon^5} . $$

1. Một phép tra cứu đọc hai ô, trong trường hợp xấu nhất.
2. Với các hàm đang dùng, phép chèn $x_k$ gây ra một lần băm lại với xác suất nhiều nhất $c_\varepsilon/r^2 \le c_\varepsilon/n^2$. Vậy cả $n$ phép chèn thành công với cặp hàm đầu tiên với xác suất ít nhất $1 - c_\varepsilon/n$.
3. Với các hàm đang dùng, số lần đặt kỳ vọng của phép chèn $x_k$ nhiều nhất là $3 + 6/\varepsilon + Lc_\varepsilon/r^2$.
4. Nếu $n \ge 2c_\varepsilon$, số lần đặt kỳ vọng của cả $n$ phép chèn, kể cả mọi lần băm lại, nhiều nhất là $2n(3 + 6/\varepsilon + Lc_\varepsilon/r^2)$.
:::

::: proof
Phần 1 đúng vì mỗi khóa luôn nằm ở một trong hai ô của nó.

Cố định $k$ và các hàm đang dùng, và giả sử $x_1, \dots, x_{k-1}$ đã được đặt mà không có lần băm lại nào. Gọi $G_k$ là đồ thị chim cu của $x_1, \dots, x_k$, với $k \le n$ khóa, nên tỷ số giữa số khóa và số ô của nó nhiều nhất là $q = n/r \le 1/(1 + \varepsilon)$. Gọi $B_k$ là biến cố thành phần chứa cạnh của $x_k$ trong $G_k$ có nhiều cạnh hơn đỉnh. Theo phần 4 của @lem:hash-cuckoo-paths, $\mathbb{P}(B_k) \le 48(1 + \varepsilon)^5/(\varepsilon^5 r^2)$. Gọi $P_\ell$ là biến cố $G_k$ có một đường đi độ dài ít nhất $\ell$ bắt đầu tại $(1, h_1(x_k))$ hoặc $(2, h_2(x_k))$ và không dùng $x_k$. Một đường đi như vậy bắt đầu bằng một đường đi độ dài đúng $\ell$. Theo phần 2 của @lem:hash-cuckoo-paths cho mỗi đỉnh trong hai đỉnh bắt đầu, rồi lấy trung bình theo $h_1(x_k)$ và $h_2(x_k)$, ta được $\mathbb{P}(P_\ell) \le 2q^\ell$. Gọi $t_k$ là số lần đặt của phép chèn $x_k$. Theo @lem:hash-cuckoo-walk, ngoài $B_k$, biến cố $t_k \ge t$ kéo theo $P_\ell$ với $\ell = \lceil (t - 3)/3 \rceil$.

*Phần 2.* Một lần băm lại bắt đầu khi $t_k$ đạt tới $L$ mà vòng lặp không dừng. Vì $\lceil (L - 3)/3 \rceil = \lceil 2\log_{1+\varepsilon} r \rceil =: \ell^*$, điều này cần $B_k$ hoặc $P_{\ell^*}$. Mà $q^{\ell^*} \le (1 + \varepsilon)^{-2\log_{1+\varepsilon} r} = r^{-2}$, nên
$$ \mathbb{P}(\text{băm lại tại } x_k) \le \frac{48(1 + \varepsilon)^5}{\varepsilon^5 r^2} + \frac{2}{r^2} = \frac{c_\varepsilon}{r^2} . $$
Theo cận hợp trên các $k$, có một phép chèn gây ra băm lại với xác suất nhiều nhất $nc_\varepsilon/r^2 \le c_\varepsilon/n$.

*Phần 3.* Luôn có $t_k \le L$. Ngoài $B_k$, ta dùng tổng các đuôi $\mathbb{E}Y = \sum_{t \ge 1}\mathbb{P}(Y \ge t)$ với $Y = t_k\mathbf{1}_{B_k^c}$:
$$ \mathbb{E}[t_k] \le L\,\mathbb{P}(B_k) + \sum_{t \ge 1} \min\bigl(1, 2q^{\lceil (t-3)/3 \rceil}\bigr) \le L\,\mathbb{P}(B_k) + 3 + 3\sum_{\ell \ge 1} 2q^\ell . $$
Ở đây các số hạng $t = 1, 2, 3$ nhiều nhất là $1$, và mỗi $\ell \ge 1$ xuất hiện với ba giá trị của $t$. Số hạng cuối là $3\sum_{\ell \ge 1} 2q^\ell = 6q/(1 - q) \le 6/\varepsilon$, vì $q/(1 - q)$ tăng theo $q$ và bằng $1/\varepsilon$ tại $q = 1/(1 + \varepsilon)$. Cùng với $\mathbb{P}(B_k) \le c_\varepsilon/r^2$, điều này cho phần 3.

*Phần 4.* Một lần băm lại tại $x_k$ rút các hàm mới và chèn lại $x_1, \dots, x_k$ theo thứ tự, rồi đến các khóa sau. Việc này giống như dựng lại toàn bộ dãy với các hàm mới. Vậy công việc là một dãy các lần dựng độc lập, mỗi lần dừng ở lần băm lại đầu tiên của nó, cho đến khi một lần dựng thành công. Gọi $W_b$ là số lần đặt của lần dựng $b$, và gọi $N$ là số lần dựng. Theo các phần 2 và 3, $\mathbb{E}W_b \le n(3 + 6/\varepsilon + Lc_\varepsilon/r^2)$, và mỗi lần dựng thành công với xác suất ít nhất $1 - c_\varepsilon/n \ge \frac{1}{2}$. Biến cố $N \ge b$ chỉ phụ thuộc vào các lần dựng trước $b$, nên nó độc lập với $W_b$. Vậy
$$ \mathbb{E}\sum_{b=1}^{N} W_b = \sum_{b \ge 1} \mathbb{E}W_b\,\mathbb{P}(N \ge b) \le n\Bigl(3 + \frac{6}{\varepsilon} + \frac{Lc_\varepsilon}{r^2}\Bigr)\sum_{b \ge 1} 2^{-(b-1)} , $$
và tổng cuối cùng là $2$.
:::

Vì $L$ chỉ tăng như $\log r$, số hạng $Lc_\varepsilon/r^2$ tiến tới $0$, và phần 4 cho số $C(\varepsilon)$. Các hằng số này thô: với $\varepsilon = 0.1$, ta được $c_\varepsilon \approx 7.7 \cdot 10^6$. Phép thử `TestCuckooRuns` chèn các khóa $0, \dots, 9999$ với $r = 11\,000$ và $L = 591$, trong $100$ lần chạy rút từ bộ sinh `rand.NewPCG(2026, 11000)`. Không lần chạy nào cần băm lại, và một lần chạy thực hiện khoảng $1.57$ lần đặt cho mỗi khóa.

Chứng minh dùng các hàm ngẫu nhiên hoàn toàn trong @lem:hash-cuckoo-paths, ở đó mọi khóa của một đường đi độc lập. Thay vào đó, Pagh và Rodler dùng một họ của Siegel mà, với xác suất $1 - O(1/n^2)$, xử sự như các hàm ngẫu nhiên hoàn toàn trên mọi tập gồm $n^\delta$ khóa, với một hằng số $\delta > 0$. Các hàm của họ này mất thời gian hằng số, nhưng hằng số đó không nhỏ [@paghrodler2004, Section 2.1 and Appendix A]. @sec:hash-known nêu một họ đơn giản hơn đã được chứng minh là dùng được.

::: pitfall pit:hash-cuckoo-load (Mức tải phải ở dưới một nửa)
Điều kiện $r \ge (1 + \varepsilon)n$ nghĩa là ít hơn một nửa trong $2r$ ô được dùng, để các tổng của @lem:hash-cuckoo-paths hội tụ. Đây không chỉ là một điểm yếu của chứng minh. Trong các lần chạy của @exr:hash-cuckoo-compute với $r = 0.9n$, hầu như không đặt được tập khóa nào, tuy các bảng có $1.8n$ ô.
:::

::: check chk:hash-cuckoo

1. Trong @ex:hash-cuckoo-insert, năm khóa nằm ở đâu sau khi chèn $E$?
2. Tính $L$ với $r = 11\,000$ và $\varepsilon = 0.1$.
3. Trong chứng minh của phần 4, vì sao một lần băm lại chèn các khóa cũ theo thứ tự cũ của chúng?
:::
