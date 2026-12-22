---
title: Tô màu theo danh sách và chu trình trong đồ thị có hướng
source: content/D4-probabilistic-method/05-local-lemma/05-lll-colorings.md
source_hash: "65739557"
translator: agent
reviewed_by: ""
---

Trong mục này, lựa chọn ngẫu nhiên là một màu cho mỗi đỉnh. Các biến cố xấu đều mang tính địa phương: một cạnh có cùng màu ở hai đầu, hay một đỉnh mà mọi đỉnh ra kề của nó đều có màu của nó.

## Tô màu theo danh sách

Nhắc lại từ D3 rằng một phép gán danh sách $L$ cho mỗi đỉnh $v$ của một đồ thị một tập màu $L(v)$. Một $L$-tô màu là một cách tô màu đúng với $c(v) \in L(v)$ cho mỗi $v$ (@def:lcol-list-assignment). Nếu một màu của $L(v)$ chỉ xuất hiện trong danh sách của ít đỉnh kề với $v$ thì một lựa chọn ngẫu nhiên từ các danh sách hiếm khi xung đột.

::: theorem thm:lll-list-coloring (Danh sách ít xung đột) {lean="none: rests on the local lemma, and list colorings are not in Mathlib"}
Cho $G$ là một đồ thị hữu hạn, $d \ge 1$ là một số nguyên và $L$ là một phép gán danh sách cho $G$ với $|L(v)| \ge 2ed$ cho mỗi đỉnh $v$. Giả sử với mỗi đỉnh $v$ và mỗi màu $c \in L(v)$, có không quá $d$ đỉnh $u$ kề với $v$ có $c \in L(u)$. Khi đó $G$ có một [[list-coloring|$L$-tô màu]].
:::

::: proof
Cho $\ell = \lceil 2ed \rceil$. Thay mỗi danh sách bằng một tập con gồm đúng $\ell$ màu của nó; một $L$-tô màu cho các danh sách nhỏ hơn cũng là một tô màu như vậy cho $L$, và giả thiết vẫn đúng. Chọn $c(v)$ đều từ $L(v)$, độc lập giữa các đỉnh. Với mỗi cạnh $uv$ và mỗi màu $c \in L(u) \cap L(v)$, cho $A_{uv, c}$ là biến cố $c(u) = c(v) = c$. Khi đó $\mathbb{P}(A_{uv, c}) = 1/\ell^2$, và cách tô là một $L$-tô màu khi và chỉ khi không biến cố nào như vậy xảy ra.

Biến cố $A_{uv, c}$ được xác định bởi $c(u)$ và $c(v)$. Một biến cố $A_{uw, c'}$ liên quan tới $u$ qua một trong $\ell$ màu $c' \in L(u)$, và với mỗi $c'$ có không quá $d$ đỉnh $w$ kề với $u$ có $c'$ trong danh sách của chúng. Vậy có không quá $\ell d$ biến cố liên quan tới $u$, và không quá $\ell d$ biến cố liên quan tới $v$, trong đó $A_{uv, c}$ được tính ở cả hai. Theo @lem:lll-variables, có một đồ thị phụ thuộc của các biến cố có bậc không vượt quá $2\ell d - 2$. Vì $\ell \ge 2ed$,
$$ e \cdot \frac{1}{\ell^2} \, (2 \ell d - 1) < \frac{2ed}{\ell} \le 1 , $$
và @cor:lll-symmetric cho một $L$-tô màu.
:::

Các danh sách không cần giống nhau, và [[choice-number|số chọn]] của $G$ có thể lớn: điều kiện xét riêng từng màu. Thuật toán lấy mẫu lại tìm ra cách tô. Nó rút lại màu của hai đầu một cạnh bị xung đột, như trong @fig:lll-list.

::: example ex:lll-list-k33 (Danh sách trên $K_{3,3}$)
Cho $G = K_{3,3}$ với hai phần $\{u_1, u_2, u_3\}$ và $\{v_1, v_2, v_3\}$. Cặp $u_i v_j$ sở hữu hai màu $6(i - 1) + 2(j - 1) + 1$ và $6(i - 1) + 2(j - 1) + 2$ của $\{1, \dots, 18\}$. Mỗi đỉnh nhận các màu của ba cặp chứa nó, thành một danh sách 6 màu. Một màu của $L(v)$ nằm trong danh sách của đúng một đỉnh kề với $v$, nên $d = 1$, và $2e \approx 5.44 \le 6$. Vậy @thm:lll-list-coloring áp dụng được. Ở đây, một xung đột trên cạnh $u_i v_j$ đòi hỏi cả hai đầu chọn cùng một trong hai màu chung của chúng.
:::

::: figure fig:lll-list {fig=d4-lll-list width=1}
Đồ thị $K_{3,3}$ với các danh sách 6 màu lấy từ $\{1, \dots, 18\}$, trong đó mỗi cặp $u_i v_j$ sở hữu hai màu (@ex:lll-list-k33), nên $d = 1$ và $2ed \approx 5.44 \le 6$. Các màu được chọn (in đậm) lấy từ thuật toán lấy mẫu lại (hạt giống 3) sau 2 lần lấy mẫu lại: $u_1, u_2, u_3$ nhận 4, 11, 17 và $v_1, v_2, v_3$ nhận 14, 9, 5.
:::

## Chu trình chẵn trong đồ thị có hướng

Một [[directed-graph|đồ thị có hướng]] trong đó mỗi đỉnh có bậc ra ít nhất 1 thì có một chu trình có hướng: đi theo các cung cho đến khi một đỉnh lặp lại. N. Alon và N. Linial dùng bổ đề địa phương để tìm một chu trình có độ dài chẵn khi các bậc ra lớn và các bậc vào không lớn hơn nhiều [@alonlinial1989].

::: proposition prop:lll-even-cycle (Chu trình chẵn) {lean="none: rests on the local lemma"}
Cho $D$ là một đồ thị có hướng hữu hạn trong đó mỗi đỉnh có [[out-degree|bậc ra]] ít nhất $\delta \ge 1$ và bậc vào không quá $\Delta$. Nếu
$$ e \, (\Delta \delta + 1) \, 2^{-\delta} \le 1 , $$ {#eq:lll-even-cycle}
thì $D$ có một chu trình có hướng độ dài chẵn.
:::

::: proof
Xóa các cung cho đến khi mỗi đỉnh có bậc ra đúng bằng $\delta$. Các bậc vào không tăng, và một chu trình của đồ thị mới là một chu trình của $D$. Viết $N^+(v)$ cho tập $\delta$ đỉnh ra kề của $v$.

Tô mỗi đỉnh bằng 0 hoặc 1, một cách độc lập và đều, và cho $A_v$ là biến cố mọi đỉnh ra kề của $v$ đều có màu của $v$. Giả sử không $A_v$ nào xảy ra. Bắt đầu tại một đỉnh $v_0$ bất kỳ, và từ $v_t$ đi tới một đỉnh ra kề $v_{t+1}$ có màu khác. Các màu luân phiên dọc theo đường đi. Đồ thị hữu hạn, nên có một $v_j$ trùng với một $v_i$ trước đó; lấy $j$ nhỏ nhất như vậy. Khi đó $v_i, \dots, v_{j-1}$ là một chu trình có hướng độ dài $j - i$, và $j - i$ chẵn, vì $v_i$ và $v_j$ có cùng màu.

Cố định $v$. Với mỗi cách tô các đỉnh nằm ngoài $N^+(v)$, biến cố $A_v$ có xác suất có điều kiện $2^{-\delta}$, vì $\delta$ đỉnh ra kề phải lấy màu của $v$. Lấy tổng theo các cách tô này, như trong chứng minh của @lem:lll-variables, ta thấy $A_v$ độc lập với mọi biến cố được xác định bởi màu của các đỉnh nằm ngoài $N^+(v)$. Biến cố $A_u$ được xác định bởi màu của $u$ và của $N^+(u)$. Vậy $A_v$ độc lập toàn phần với các $A_u$ có $u \notin N^+(v)$ và $N^+(u) \cap N^+(v) = \emptyset$. Có $\delta$ đỉnh $u \in N^+(v)$. Mỗi $w \in N^+(v)$ có không quá $\Delta - 1$ đỉnh vào kề khác $v$, nên có không quá $\delta (\Delta - 1)$ đỉnh $u \ne v$ có $N^+(u) \cap N^+(v) \ne \emptyset$. Vậy có một đồ thị phụ thuộc của các biến cố có bậc không vượt quá $\delta \Delta$, và @eq:lll-even-cycle chính là @eq:lll-symmetric với $p = 2^{-\delta}$ và $d = \delta \Delta$. Theo @cor:lll-symmetric, có một cách tô tránh được mọi $A_v$.
:::

Chứng minh không dùng đồ thị của @lem:lll-variables. Đồ thị đó sẽ nối $A_v$ với mọi $A_u$ có $v \in N^+(u)$, tức là thêm tới $\Delta$ biến cố. Lập luận tinh hơn dùng việc $A_v$ vẫn độc lập khi đã biết màu của $v$. Với $k$ màu thay cho 2 màu, cùng chứng minh đó cho một chu trình có độ dài chia hết cho $k$ (@exr:lll-even-cycle-mod-k).

::: check chk:lll-colorings
1. Các danh sách phải dài bao nhiêu trong @thm:lll-list-coloring khi $d = 3$?
2. Trong chứng minh của @prop:lll-even-cycle, vì sao ta được phép xóa các cung trước?
3. Vì sao nói chung $A_v$ và $A_u$ không độc lập khi $u \in N^+(v)$?
:::
