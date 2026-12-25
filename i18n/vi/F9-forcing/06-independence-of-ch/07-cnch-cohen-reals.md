---
title: "Số thực Cohen"
source: content/F9-forcing/06-independence-of-ch/07-cnch-cohen-reals.md
source_hash: "045fe571"
translator: agent
reviewed_by: ""
---

Một hàng của bảng là một số thực mới $c$. Số thực này có những tính chất nào? Nó không bằng không từ một vị trí nào đó trở đi, và nó không phải là dãy các chữ số nhị phân của $\pi$, vì các dãy này thuộc $M$. Khối $0110$ xuất hiện vô hạn lần trong $c$. Trong mỗi trường hợp, có một tập đóng “mảnh” trong $M$, và $c$ tránh tập này. Mục này làm cho danh sách các tập mảnh trở nên chính xác. Sau đó ta hỏi số thực mới làm gì với các số thực cũ: chúng trở thành một tập có độ đo không.

## Định nghĩa

Trong Mục 4.5, ta đã viết $G_x = \{p \in \operatorname{Fn}(\omega, 2) : p \subseteq x\}$ cho bộ lọc của một điểm $x \in 2^\omega$.

::: definition def:cnch-cohen-real (Số thực Cohen)
Poset $\operatorname{Fn}(\omega, 2)$ được gọi là **forcing Cohen**. Một điểm $x \in 2^\omega$ là một **số thực Cohen** trên $M$ nếu $G_x$ generic trên $\operatorname{Fn}(\omega, 2)$ đối với $M$. Khi đó ta viết $M[x]$ thay cho $M[G_x]$.
:::

Mô hình $M[x]$ là mô hình bắc cầu nhỏ nhất của ZF nhận $M$ làm tập con và chứa phần tử $x$, theo @thm:fnam-extension, vì $x$ và $G_x$ định nghĩa được từ nhau. Nếu $G$ generic trên $\operatorname{Fn}(\omega, 2)$ và $c = \bigcup G$, thì $G = G_c$ theo @prop:fpos-generic-function. Vậy $c$ là một số thực Cohen, và $M[c] = M[G]$.

## Các tập đóng có mã trong mô hình

Cho $2^{< \omega}$ là tập các dãy hữu hạn các số không và số một. Một *cây* ở đây là một tập $T \subseteq 2^{< \omega}$ sao cho mọi đoạn đầu của mỗi dãy thuộc $T$ cũng thuộc $T$. Tập các nhánh của cây là
$$ [T] = \{x \in 2^\omega : x \restriction n \in T \text{ với mỗi } n\} . $$
Một tập $C \subseteq 2^\omega$ là đóng khi và chỉ khi $C = [T]$ với cây $T$ gồm mọi đoạn đầu của các phần tử của $C$. Vậy một cây là một *mã* của một tập đóng. Cây này là một tập các đối tượng hữu hạn, và nó có thể thuộc $M$. Khi đó cả $M$ và $M[c]$ đều có tập đóng $[T]$, mỗi mô hình với các điểm của riêng nó: $M$ thấy các điểm thuộc $[T] \cap M$.

Một tập là không đâu trù mật nếu không có tập mở khác rỗng nào nằm trong bao đóng của nó. Với một tập đóng, ta có thể thấy điều này ở mã.

::: lemma lem:cnch-nowhere-dense (Cây mảnh)
Cho $T \subseteq 2^{< \omega}$ là một cây. Tập $[T]$ không đâu trù mật trong $2^\omega$ khi và chỉ khi mỗi $s \in 2^{< \omega}$ có một mở rộng $t \supseteq s$ với $t \notin T$. Điều kiện này về $T$ là $\Delta_0$. Vậy nó có cùng giá trị chân lý trong mọi mô hình bắc cầu của ZFC chứa $T$.
:::

::: proof
Với $s \in 2^{< \omega}$, đặt $N_s = \{x \in 2^\omega : s \subseteq x\}$. Các tập này là một cơ sở của các tập mở. Nếu mọi mở rộng của $s$ đều thuộc $T$, thì $N_s \subseteq [T]$, và $[T]$ không phải là không đâu trù mật. Bây giờ giả sử mỗi $s$ có một mở rộng $t \notin T$. Khi đó $N_t \subseteq N_s$, và không có điểm nào của $N_t$ thuộc $[T]$. Vậy không có $N_s$ nào nằm trong tập đóng $[T]$.

Các lượng từ chạy trên $2^{< \omega}$ và $T$, và $2^{< \omega}$ là cùng một tập trong mọi mô hình bắc cầu của ZFC.
:::

Nếu một cây $T$ thỏa mãn điều kiện này, ta gọi nó là một *cây mảnh*. Ví dụ, cho $T$ là cây gồm mọi dãy mà trong đó không có khối $0110$. Cây này mảnh: chỉ cần thêm $0110$ vào $s$. Một điểm tránh $[T]$ khi và chỉ khi khối này xuất hiện trong điểm đó.

::: theorem thm:cnch-cohen-real (Những số thực nào là số thực Cohen)
Với $x \in 2^\omega$, các phát biểu sau tương đương.

1. Điểm $x$ là một số thực Cohen trên $M$.
2. Ta có $x \notin [T]$ với mỗi cây mảnh $T \in M$.
3. Ta có $x \notin \bigcup_n [T_n]$ với mỗi dãy $(T_n)_{n \in \omega} \in M$ các cây mảnh.
:::

::: proof
*Từ 1 đến 2.* Cho $T \in M$ là một cây mảnh, và đặt
$$ D = \{p \in \operatorname{Fn}(\omega, 2) : \text{một } t \in 2^{< \omega} \text{ nào đó với } t \notin T \text{ thỏa mãn } t \subseteq p\} . $$
Tập này thuộc $M$. Tập này trù mật: cho $p$ là một điều kiện. Điền các số không vào các chỗ trống của $p$, để được một dãy hữu hạn $s \supseteq p$. Có một $t \supseteq s$ không thuộc $T$, và $t \in D$. Vậy $G_x$ gặp $D$, và có một $t \notin T$ với $t \subseteq x$. Do đó $x \notin [T]$.

*Từ 2 đến 1.* Tập $G_x$ là một bộ lọc. Cho $D \in M$ trù mật trong $\operatorname{Fn}(\omega, 2)$, và đặt
$$ T = \{s \in 2^{< \omega} : \text{không có } p \in D \text{ nào thỏa mãn } p \subseteq s\} . $$
Đây là một cây thuộc $M$. Cây này mảnh: một dãy $s$ là một điều kiện, nên có một $p \in D$ với $p \supseteq s$. Điền vào các chỗ trống của $p$ để được một dãy $t \supseteq p$. Khi đó $t \supseteq s$ và $t \notin T$. Theo 2, $x \notin [T]$. Vậy $x \restriction n \notin T$ với một $n$ nào đó, và có một $p \in D$ với $p \subseteq x \restriction n$. Điều kiện $p$ này thuộc $G_x \cap D$.

*2 và 3.* Mỗi thành viên của dãy thuộc $M$. Với chiều ngược lại, lấy dãy hằng.
:::

Nói bằng lời: một số thực Cohen là một điểm không thuộc tập gầy nào có mã trong $M$. Đây là dạng của tính generic trong Mục 4.5 mà các nhà giải tích dùng. Như @fig:cnch-nowhere-dense cho thấy, một mẩu hữu hạn của $c$ là đủ để rời khỏi một tập mảnh cho trước.

::: figure fig:cnch-nowhere-dense {fig=f9-cnch-nowhere-dense width=0.85}
Một cây mảnh $T$ (các đường đậm) bên trong cây gồm mọi dãy hữu hạn. Số thực Cohen $c$ đi theo đường được tô màu. Tại một bước hữu hạn nào đó, đường này rời khỏi $T$. Từ bước này trở đi, không có mở rộng nào quay lại, và $c$ không thuộc tập đóng $[T]$.
:::

::: example ex:cnch-rows-are-cohen (Mỗi hàng là một số thực Cohen)
Cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\kappa \times \omega, 2)$ đối với $M$. Khi đó mỗi hàng $g_\alpha$ là một số thực Cohen trên $M$. Cho $T \in M$ là một cây mảnh. Với một điều kiện $p$, cho $p_\alpha$ là phần của nó ở hàng $\alpha$. Như trong chứng minh trên, ta có thể mở rộng $p_\alpha$ thành một dãy $t \notin T$ và để nguyên các hàng khác của $p$. Vậy $G$ có một thành viên mà hàng $\alpha$ của nó nhận một dãy $t \notin T$ làm đoạn đầu, và $g_\alpha \notin [T]$. Bây giờ dùng @thm:cnch-cohen-real.

Vậy mô hình Cohen của các mục trước chứa $\kappa$ số thực Cohen khác nhau trên $M$.
:::

## Các số thực cũ có độ đo không

Tập $N_s$ có độ đo $2^{-|s|}$: đây là xác suất để $|s|$ lần tung một đồng xu cho kết quả $s$. Ta nói rằng $X \subseteq 2^\omega$ có *độ đo không* nếu với mỗi $\varepsilon > 0$ có các dãy hữu hạn $s_0, s_1, \dots$ với $X \subseteq \bigcup_i N_{s_i}$ và $\sum_i 2^{-|s_i|} < \varepsilon$. Ánh xạ $x \mapsto \sum_n x(n) 2^{-n-1}$ gửi $N_s$ lên một đoạn đóng có độ dài $2^{-|s|}$. Vậy nó gửi các tập có độ đo không đến các tập con của $[0, 1]$ có độ đo không theo nghĩa của @def:leb-measure-zero.

::: proposition prop:cnch-ground-null (Các số thực cũ trở nên nhỏ)
Cho $c$ là một số thực Cohen trên $M$. Trong $M[c]$, tập $2^\omega \cap M$ có độ đo không.
:::

::: proof
Cắt $\omega$ thành các khối $I_0, I_1, I_2, \dots$ nối tiếp nhau, sao cho $I_n$ có $n + 1$ phần tử. Vậy $I_0 = \{0\}$, $I_1 = \{1, 2\}$ và $I_2 = \{3, 4, 5\}$. Trong $M[c]$, đặt
$$ E_n = \{x \in 2^\omega : x \restriction I_n = c \restriction I_n\} , \qquad H_m = \bigcup_{n \ge m} E_n . $$
Cho $k$ là số các vị trí đứng trước $I_n$. Tập $E_n$ là hợp của $2^k$ tập $N_s$ với $|s| = k + n + 1$: các vị trí trước $I_n$ là tự do, và các vị trí trong $I_n$ do $c$ cho. Tổng các độ đo của chúng là $2^k \cdot 2^{-(k + n + 1)} = 2^{-(n + 1)}$. Vậy $H_m$ được phủ bởi đếm được tập $N_s$, và các độ đo của những tập này có tổng
$$ \sum_{n \ge m} 2^{-(n + 1)} = 2^{-m} . $$
Ta chỉ ra rằng $2^\omega \cap M \subseteq H_m$ với mỗi $m$. Từ đó suy ra khẳng định, vì $2^{-m}$ nhỏ tùy ý.

Cho $x \in 2^\omega \cap M$. Xét tập các điều kiện $p$ có tính chất sau: có một $n \ge m$ sao cho $I_n \subseteq \operatorname{dom}(p)$ và $p \restriction I_n = x \restriction I_n$. Tập này thuộc $M$. Tập này trù mật: một điều kiện là hữu hạn, nên nó không quyết định gì trong một khối $I_n$ nào đó với $n \ge m$, và ta chép $x$ vào khối này. Vậy $G_c$ gặp tập này, và $x \in E_n$ với một $n \ge m$ nào đó.
:::

::: example ex:cnch-block (Tập $E_2$)
Giả sử $c$ bắt đầu bằng $1, 0, 1, 1, 0, 0$. Khi đó $c \restriction I_2$ có các giá trị $1, 0, 0$ tại các vị trí $3, 4, 5$. Tập $E_2$ gồm các $x$ với $x(3) = 1$ và $x(4) = x(5) = 0$. Các vị trí $0, 1, 2$ là tự do, nên $E_2$ là hợp của $8$ tập $N_s$ với $|s| = 6$. Độ đo là $8 / 64 = 1 / 8$. Mệnh đề trên nói rằng mỗi số thực cũ trùng với $c$ trên vô hạn khối.
:::

Nếu CH đúng trong $M$, thì các số thực cũ là $\aleph_1$ điểm, và với $\aleph_2$ hàng, chúng là một phần nhỏ của các số thực của $M[G]$. Khi CH sai, có phải *mọi* tập gồm $\aleph_1$ số thực đều có độ đo không hay không? Chương 9 trở lại những câu hỏi như vậy.

## Độ tăng

Với các hàm $f, h: \omega \to \omega$, ta nói rằng $h$ *trội hơn* $f$ nếu $f(n) \le h(n)$ với mọi $n$ trừ hữu hạn số. Một số thực Cohen cho một hàm mà không hàm cũ nào trội hơn hàm đó. Nhưng nó không cho một hàm trội hơn mọi hàm cũ.

::: proposition prop:cnch-no-dominating (Không bị chặn và không trội hơn)
Cho $c$ là một số thực Cohen trên $M$.

1. Có một hàm $d: \omega \to \omega$ thuộc $M[c]$ mà không hàm $f \in M$ nào trội hơn $d$.
2. Không có hàm $h: \omega \to \omega$ nào thuộc $M[c]$ trội hơn mọi hàm $f: \omega \to \omega$ thuộc $M$.
:::

::: proof
*Phần 1.* Số thực $c$ có vô hạn số một, vì nó không thuộc $[T]$ nào với $T$ là cây mảnh gồm các dãy có nhiều nhất là $k$ số một. Vậy ta có thể đọc $c$ dưới dạng
$$ c = 0^{d(0)}\, 1\, 0^{d(1)}\, 1\, 0^{d(2)}\, 1 \dots , $$
trong đó $0^{j}$ là một khối gồm $j$ số không. Cách đọc này định nghĩa $d \in M[c]$. Cho $f \in M$ và $m \in \omega$. Ta mở rộng một điều kiện thành một dãy hữu hạn $s$ kết thúc bằng $1$ và có $n \ge m$ số một. Sau đó ta thêm $f(n) + 1$ số không và một số $1$. Nếu điều kiện mới thuộc $G_c$, thì $d(n) = f(n) + 1$. Vậy theo tính trù mật, có một $n \ge m$ với $d(n) > f(n)$. Điều này đúng với mỗi $m$, và $f$ không trội hơn $d$.

*Phần 2.* Cho $h = \dot{h}_G$ với $G = G_c$, và cho $p \in G$ cưỡng bức rằng $\dot{h}$ là một hàm từ $\check{\omega}$ vào $\check{\omega}$. Trong $M$ chỉ có đếm được điều kiện. Cho $(p_i)_{i \in \omega}$ là một danh sách thuộc $M$ gồm các điều kiện dưới $p$. Với $i, n \in \omega$, cho $v(i, n)$ là số $v$ nhỏ nhất sao cho có một $q \le p_i$ cưỡng bức $\dot{h}(\check{n}) = \check{v}$. Theo @thm:fnam-definability, hàm $v$ thuộc $M$. Vậy $M$ chứa hàm
$$ f(n) = 1 + \max \{v(i, n) : i \le n\} . $$ {#eq:cnch-escape}
Cho $m \in \omega$, và cho $D$ là tập các $q \le p$ cưỡng bức $\dot{h}(\check{n}) < \check{f}(\check{n})$ với một $n \ge m$ nào đó. Ta chỉ ra rằng $D$ trù mật dưới $p$. Một điều kiện dưới $p$ là $p_i$ với một $i$ nào đó. Cho $n$ là số lớn hơn trong hai số $i$ và $m$. Có một $q \le p_i$ cưỡng bức $\dot{h}(\check{n}) = \check{v}$ với $v = v(i, n) < f(n)$, và $q \in D$. Vậy $G$ gặp $D$. Do đó với mỗi $m$ có một $n \ge m$ với $h(n) < f(n)$, và $h$ không trội hơn $f$.
:::

Chứng minh của phần 2 dùng việc forcing Cohen là đếm được. Khi chọn $f(n)$, hàm $f$ nhìn vào các điều kiện $p_0, \dots, p_n$. Vậy mỗi điều kiện có thể giữ $\dot{h}$ ở dưới $f$ tại hầu hết mọi vị trí.

::: pitfall
“$c$ là một số thực Cohen” là một quan hệ giữa $c$ và một mô hình. Cùng số thực $c$ này không là một số thực Cohen trên $M[c]$, vì nó là một phần tử của $M[c]$. Trong $\mathbf{V}$ không có số thực nào tránh *mọi* tập đóng không đâu trù mật, vì với mỗi số thực $x$, tập $\{x\}$ là một trong các tập đó.
:::

::: check chk:cnch-cohen-reals
1. Cho ba tập các dãy. Tập thứ nhất gồm các dãy có nhiều nhất là ba số một. Tập thứ hai gồm các dãy bắt đầu bằng $0$, và dãy rỗng. Tập thứ ba gồm các dãy mà trong đó sau mỗi số $1$ là một số $0$, trừ ở cuối dãy. Những tập nào trong số đó là cây mảnh?
2. Cho $c$ là một số thực Cohen trên $M$. Số thực $c'$ với $c'(n) = c(2n)$ có là một số thực Cohen trên $M$ không? Còn $c''$ với $c''(2n) = c(n)$ và $c''(2n + 1) = 0$ thì sao?
3. Trong chứng minh của @prop:cnch-ground-null, độ đo của tập $E_5$ là bao nhiêu, và chứng minh dùng bao nhiêu tập $N_s$ cho tập này?
4. Cho $h_1, h_2 \in M[c]$ là các hàm $\omega \to \omega$. Chỉ ra rằng có một $f \in M$ sao cho với vô hạn $n$ ta có cả $f(n) > h_1(n)$ và $f(n) > h_2(n)$.
:::
