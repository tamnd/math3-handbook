---
title: "Sự luân phiên"
source: content/D14-computational-complexity/04-polynomial-hierarchy/06-phie-alternation.md
source_hash: "faa0b3c9"
translator: agent
reviewed_by: ""
---

Một máy không tất định đoán thay cho một người chơi muốn máy chấp nhận. Một máy luân phiên còn đoán thay cho một người chơi thứ hai muốn máy bác bỏ.

## Các máy luân phiên

::: definition def:phie-alternating (Máy luân phiên) {lean="none: Mathlib chưa có những máy như vậy"}
Một *máy luân phiên* là một máy không tất định của @def:tihi-ntime, với hai hàm chuyển $\delta_0$ và $\delta_1$, trong đó các trạng thái khác $q_{\mathrm{acc}}$ và $q_{\mathrm{rej}}$ được chia thành các trạng thái *tồn tại* và các trạng thái *với mọi*. Trên một đầu vào $x$, các *con* của một cấu hình là các cấu hình sau một bước theo $\delta_0$ và sau một bước theo $\delta_1$. Tập các *cấu hình chấp nhận* là tập cấu hình nhỏ nhất $\mathcal{A}$ có ba tính chất sau:

1. mỗi cấu hình có trạng thái $q_{\mathrm{acc}}$ thuộc $\mathcal{A}$;
2. nếu một cấu hình có trạng thái tồn tại và ít nhất một trong các con của cấu hình ấy thuộc $\mathcal{A}$, thì cấu hình ấy thuộc $\mathcal{A}$;
3. nếu một cấu hình có trạng thái với mọi và cả hai con của cấu hình ấy thuộc $\mathcal{A}$, thì cấu hình ấy thuộc $\mathcal{A}$.

Máy *chấp nhận* $x$ nếu cấu hình đầu của máy thuộc $\mathcal{A}$. Máy *dùng thời gian* $T$ nếu trên mỗi đầu vào có độ dài $n$, mọi nhánh dừng trong vòng $T(n)$ bước. Máy *dùng không gian* $S$ nếu mọi nhánh dừng và tới không quá $S(n)$ ô của các băng làm việc. Lớp $\mathrm{ATIME}(T)$ là lớp các tập mà một máy luân phiên quyết định trong thời gian $c \, T$, và $\mathrm{ASPACE}(S)$ là lớp các tập mà một máy luân phiên quyết định trong không gian $c \, S$, với một hằng số $c$. Đặt
$$ \mathrm{AP} = \bigcup_{k \geq 1} \mathrm{ATIME}(n^k) , \qquad \mathrm{AL} = \mathrm{ASPACE}(\log n) , \qquad \mathrm{APSPACE} = \bigcup_{k \geq 1} \mathrm{ASPACE}(n^k) . $$
:::

Đây là [[alternating-turing-machine|**máy Turing luân phiên**]] (@chandrakozenstockmeyer1981). Tập nhỏ nhất tồn tại: đó là giao của mọi tập có ba tính chất trên. Nếu mọi trạng thái đều là trạng thái tồn tại, thì máy chấp nhận khi và chỉ khi có một nhánh kết thúc ở $q_{\mathrm{acc}}$. Nếu mọi nhánh đều dừng, thì các lần chạy trên $x$ tạo thành một cây hữu hạn, và $\mathcal{A}$ được tính từ các lá đi lên.

::: example ex:phie-mod-three (Số chữ số một chia hết cho 3, trong không gian lôgarit)
Cho $A$ là tập các từ mà số chữ số một của từ chia hết cho $3$. Một máy luân phiên làm việc với các *khẳng định* $(i, j, r)$: “các chữ cái $x_i \cdots x_{j-1}$ chứa $r$ chữ số một, theo modulo $3$”. Máy bắt đầu với khẳng định $(1, n + 1, 0)$. Với một khẳng định có $j \leq i + 1$, máy đọc chữ cái $x_i$, hoặc không đọc chữ cái nào nếu $j = i$, và chấp nhận nếu khẳng định đúng. Trong trường hợp còn lại, đặt $h = \lfloor (i + j)/2 \rfloor$. Ở một trạng thái tồn tại, máy đoán $r_1 \in \{0, 1, 2\}$, và ở một trạng thái với mọi, máy chọn một trong hai khẳng định $(i, h, r_1)$ và $(h, j, r - r_1 \bmod 3)$.

Các băng làm việc chứa $i$, $j$, $h$ và $r$, tức là $O(\log n)$ ô. Bằng quy nạp theo $j - i$, khẳng định $(i, j, r)$ được chấp nhận khi và chỉ khi khẳng định ấy đúng. Nếu khẳng định đúng, giá trị thật của $r_1$ làm cho cả hai khẳng định mới đều đúng. Nếu khẳng định sai, mỗi giá trị của $r_1$ làm cho ít nhất một khẳng định mới sai. @fig:phie-alternation cho thấy cây với $x = 1011$.
:::

::: figure fig:phie-alternation {fig=d14-phie-alternation width=0.95}
Cây trò chơi của @ex:phie-mod-three với $x = 1011$. Cây chỉ cho thấy các lần đoán đúng, và mọi lá đều chấp nhận, vì $1011$ có ba chữ số một.
:::

## Thời gian và không gian

::: theorem thm:phie-alternation (Sự luân phiên, thời gian và không gian) {lean="none: Mathlib chưa có những máy như vậy"}
Cho $T$ là một hàm dựng được theo thời gian, và cho $S$ là một hàm dựng được theo không gian với $S(n) \geq \log n$.

1. Ta có $\mathrm{ATIME}(T) \subseteq \mathrm{SPACE}(T)$.
2. Ta có $\mathrm{SPACE}(T) \subseteq \mathrm{ATIME}(T^2)$.
3. Ta có $\mathrm{ASPACE}(S) = \bigcup_{c \geq 1} \mathrm{DTIME}(2^{c \, S})$.
:::

@fig:phie-square cho thấy định lý này với các lớp thường gặp. Một hàm $T$ dựng được theo thời gian thỏa mãn $T(n) \geq n + 1$ (@def:tihi-constructible).

::: proof
*Phần 1.* Ta viết $T$ và $S$ thay cho $T(n)$ và $S(n)$. Giả sử một máy luân phiên $M$ quyết định $A$ trong thời gian $c \, T$. Một máy tất định $M'$ tính giá trị của cây của $M$ trên $x$ từ các lá đi lên, theo chiều sâu. Một băng làm việc chứa từ $b$ gồm các lựa chọn từ cấu hình đầu tới nút hiện tại. Với mỗi chữ cái của $b$, băng này chứa thêm một bit cho giá trị của nút con đã tính xong. Để tìm cấu hình của một nút, $M'$ chạy $M$ từ đầu với các lựa chọn $b$ trên những băng khác. Lần chạy này tới $O(T)$ ô, và sau đó $M'$ xóa các ô ấy. Khi đã biết giá trị của một nút, $M'$ trở về nút cha và kết hợp các giá trị bằng “hoặc” ở một nút tồn tại và bằng “và” ở một nút với mọi. Không gian là $O(T)$.

*Phần 2.* Giả sử một máy tất định $M$ quyết định $A$ trong không gian $c \, T$. Ta có thể cho $M$ xóa các băng và đưa các đầu đọc về ô $0$ trước khi chấp nhận, để $M$ có đúng một cấu hình chấp nhận $C_{\mathrm{acc}}$. Như trong chứng minh của @thm:spcx-space-time, một cấu hình của $M$ trên $x$ là một từ có cùng một độ dài $m = O(T)$. Trong đó, vị trí của đầu đọc trên băng đầu vào cần $\ell(n + 2) = O(T)$ chữ cái. Theo @lem:spcx-configurations, $M$ dừng trong vòng $2^{i_0}$ bước với một số $i_0 = O(T)$ nào đó. Máy luân phiên $M'$ tính $T$, $m$ và $i_0$ trong thời gian $O(T)$, rồi chạy thủ tục Reach của @thm:spcx-savitch với sự luân phiên:

Reach($C$, $D$, $i$): nếu $i = 0$, chấp nhận nếu $C = D$, hoặc nếu $C$ là một cấu hình và $D$ theo sau $C$ trong một bước. Nếu $i > 0$, đoán một từ $E$ có độ dài $m$ ở các trạng thái tồn tại. Sau đó, ở một trạng thái với mọi, chọn giữa $(C, E)$ và $(E, D)$, rồi tiếp tục với cặp này và với $i - 1$.

Bằng quy nạp theo $i$, $M'$ chấp nhận ở Reach($C$, $D$, $i$) khi và chỉ khi $M$ có một đường đi từ $C$ tới $D$ với không quá $2^i$ bước. Vậy $M'$ chấp nhận ở Reach($C_{\mathrm{start}}$, $C_{\mathrm{acc}}$, $i_0$) khi và chỉ khi $x \in A$. Mỗi mức trong $i_0$ mức mất thời gian $O(m)$. Ở một lá, $M'$ đưa đầu đọc trên băng đầu vào của mình tới vị trí ghi trong $C$, trong thời gian $O(n + m)$, rồi so sánh. Vậy mọi nhánh dừng trong vòng $O(T^2)$ bước.

*Phần 3, quan hệ $\subseteq$.* Giả sử một máy luân phiên $M$ quyết định $A$ trong không gian $c_0 S$. Các cấu hình của $M$ trên $x$ là những từ có cùng một độ dài $m = O(S)$, trong đó ta cần điều kiện $S \geq \log n$ để viết được vị trí của đầu đọc trên băng đầu vào. Như trong chứng minh của @thm:spcx-space-time, một máy tất định liệt kê các cấu hình mà $M$ tới được từ cấu hình đầu, cùng với mọi con của mỗi cấu hình trong danh sách. Có không quá $2^m$ cấu hình như vậy. Máy đánh dấu các cấu hình có $q_{\mathrm{acc}}$. Sau đó máy lặp lại các vòng. Trong mỗi vòng, máy đánh dấu mỗi cấu hình có trạng thái tồn tại mà có một con đã được đánh dấu, và mỗi cấu hình có trạng thái với mọi mà cả hai con đã được đánh dấu. Máy ngừng lặp khi một vòng không cho dấu mới nào. Máy chấp nhận nếu cấu hình đầu đã được đánh dấu.

Các cấu hình được đánh dấu thuộc $\mathcal{A}$, theo ba quy tắc. Ngược lại, các cấu hình được đánh dấu cùng với mọi cấu hình nằm ngoài danh sách tạo thành một tập có ba tính chất, nên mỗi cấu hình của danh sách mà thuộc $\mathcal{A}$ đều được đánh dấu. Có không quá $2^m + 1$ vòng, mỗi vòng mất thời gian $2^{O(m)} + O(n)$, và $n \leq 2^{S + 1}$. Vậy thời gian là $2^{O(S)}$.

*Phần 3, quan hệ $\supseteq$.* Giả sử một máy tất định quyết định $A$ trong thời gian $2^{c S}$. Ta có thể lấy $c \geq 2$. Vì $S \geq 1$ và $S \geq \log n$, ta có $c S \geq S + 1 \geq \ell(n)$. Vậy $2^{c S} \geq n + 1$, và @prop:tihi-one-tape cho một máy một băng $M$ của F5 quyết định $A$ trong không quá $t_0 = 2^{2 c S + d}$ bước, với một hằng số $d$. Lần chạy của $M$ có một *bảng*: phần tử $R(t, j)$ là ký hiệu của ô $j$ sau $t$ bước, cùng với trạng thái nếu đầu đọc ở trên ô $j$. Ở đây $0 \leq t \leq t_0$ và $-t_0 \leq j \leq t_0$, và một lần chạy đã dừng thì giữ nguyên. Hàng $0$ chứa $x$ trong các ô $0, \dots, n - 1$, với đầu đọc ở ô $0$ trong trạng thái bắt đầu. Vì mỗi bước chỉ thay đổi ô dưới đầu đọc và dịch đầu đọc một ô, có một hàm $F$, xác định bởi bảng chuyển của $M$, với
$$ R(t, j) = F\big( R(t - 1, j - 1), \, R(t - 1, j), \, R(t - 1, j + 1) \big) , $$
trong đó các ô nằm ngoài khoảng trên được coi là ô trống. Máy luân phiên $M'$ kiểm tra các khẳng định $R(t, j) = v$:

Check($t$, $j$, $v$): nếu $t = 0$, so sánh $v$ với hàng $0$, đọc chữ cái của $x$ trong ô $j$ nếu $0 \leq j < n$, và chấp nhận nếu khẳng định đúng. Nếu $t > 0$, đoán các phần tử $v_{-1}, v_0, v_1$ với $F(v_{-1}, v_0, v_1) = v$ ở các trạng thái tồn tại. Sau đó chọn $e \in \{-1, 0, 1\}$ ở các trạng thái với mọi, rồi tiếp tục với Check($t - 1$, $j + e$, $v_e$).

Bằng quy nạp theo $t$, Check($t$, $j$, $v$) được chấp nhận khi và chỉ khi $R(t, j) = v$. Nếu khẳng định đúng, các phần tử thật làm cho cả ba khẳng định mới đều đúng. Nếu khẳng định sai, thì mỗi lần đoán khác với các phần tử thật ở một chỗ $e$ nào đó, vì $F$ của các phần tử thật không phải là $v$. Khẳng định ứng với $e$ này là sai. Trước hết $M'$ đoán một ô $j$ và một phần tử $v$ có đầu đọc ở trên một chữ số $1$, ở một trạng thái mà $M$ dừng, rồi chạy Check($t_0$, $j$, $v$). Máy $M'$ chấp nhận khi và chỉ khi $M$ dừng với chữ số $1$ dưới đầu đọc, tức là khi và chỉ khi $x \in A$. Các băng làm việc chứa $t$ và $j$ ở dạng nhị phân và một vài phần tử, tức là $O(S)$ ô. Vì $S$ dựng được theo không gian, $M'$ cũng tính được $t_0$ trong không gian này. Mỗi nhánh đều dừng, vì $t$ giảm dần.
:::

::: corollary cor:phie-ap (Các lớp luân phiên) {lean="none: Mathlib chưa có những máy như vậy"}
Ta có $\mathrm{AP} = \mathrm{PSPACE}$, $\mathrm{AL} = \mathrm{P}$ và $\mathrm{APSPACE} = \mathrm{EXP}$.
:::

::: proof
Các hàm $T(n) = n^k + 1$ dựng được theo thời gian, như trong chứng minh của @prop:tihi-constructible, và Phần 1 và 2 với mọi $k$ cho $\mathrm{AP} = \mathrm{PSPACE}$. Phần 3 với $S(n) = \ell(n)$ cho $\mathrm{AL} = \bigcup_c \mathrm{DTIME}(2^{c \ell(n)})$, và $n^c < 2^{c \ell(n)} \leq (2n)^c$ với $n \geq 1$, nên lớp này là $\mathrm{P}$. Phần 3 với $S(n) = n^k + 1$ cho hợp của các lớp $\mathrm{DTIME}(2^{c n^k})$ lấy trên mọi $c$ và $k$, và hợp này là $\mathrm{EXP}$ (@def:tihi-exp).
:::

::: figure fig:phie-square {fig=d14-phie-square width=0.85}
Một mũi tên thêm sự luân phiên vào các máy của một lớp.
:::

::: remark rem:phie-blocks (Các khối lượng từ và các khối trạng thái)
Một tập thuộc $\Sigma_k^p$ khi và chỉ khi có một máy luân phiên quyết định tập đó trong thời gian đa thức sao cho mỗi nhánh bắt đầu ở các trạng thái tồn tại và đổi giữa trạng thái tồn tại và trạng thái với mọi không quá $k - 1$ lần. Ở một chiều, máy đoán lần lượt các từ $y_i$. Ở chiều kia, $y_i$ là từ gồm các lựa chọn trong khối $i$, được chèn thêm ký hiệu cho tới cận thời gian.
:::

::: check chk:phie-alternation
1. Trong @ex:phie-mod-three, trên đầu vào $x = 1101$, nút với mọi đầu tiên kiểm tra gì nếu nút tồn tại đoán $r_1 = 2$? Khẳng định $(1, 5, 0)$ có được chấp nhận không?
2. Trong Phần 2 của chứng minh, vì sao máy không cần ngăn xếp, trong khi thủ tục Savitch thì cần?
3. Phần nào của @thm:phie-alternation cho $\mathrm{PSPACE} \subseteq \mathrm{AP}$, và với hàm $T$ nào?
:::
