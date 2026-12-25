---
title: "Hàm tử dẫn xuất"
source: content/A10-homological-algebra/04-derived-functors/02-drvf-derived.md
source_hash: "c78d71e4"
translator: agent
reviewed_by: ""
---

## Cách làm

Cho $F\colon \mathcal{A} \to \mathcal{B}$ là một hàm tử cộng tính giữa các phạm trù abel. Giả sử $\mathcal{A}$ có [[enough-injectives|đủ vật nội xạ]]. Một giải thức nội xạ $A \to I$ thay $A$ bằng một phức, và không làm mất gì: $A \to I$ là một tựa đẳng cấu. Nhưng $F$ không nhất thiết giữ điều đó. Đối đồng điều của $F(I)$ đo xem $F$ làm gì.

::: definition def:drvf-right (Hàm tử dẫn xuất phải)
Với mỗi vật $A$ của $\mathcal{A}$, chọn một giải thức nội xạ $A \to I$. **Hàm tử dẫn xuất phải** bậc $i$ của $F$ có giá trị
$$ R^iF(A) = H^i(F(I)) , $$ {#eq:drvf-right}
và nó gửi $a\colon A \to A'$ đến $H^i(F(\tilde a))$, trong đó $\tilde a\colon I \to I'$ là một cấu xạ nâng của $a$ lên các giải thức đã chọn.
:::

::: lean def:drvf-right
:::

Vậy bước đầu tiên là quên $A$ và giữ $I^0 \to I^1 \to I^2 \to \cdots$. @fig:drvf-recipe cho thấy ba bước.

::: figure fig:drvf-recipe {fig=a10-drvf-recipe width=0.95}
Cách làm với $F(M) = \{m \in M : 2m = 0\}$ và $M = \mathbb{Z}$. Trên: giải thức nội xạ $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ của $\mathbb{Z}$. Giữa: $F$ giữ các phần tử $m$ với $2m = 0$ trong mỗi số hạng. Dưới: đối đồng điều của kết quả là $0$ ở bậc $0$ và $\mathbb{Z}/2$ ở bậc $1$.
:::

::: definition def:drvf-left (Hàm tử dẫn xuất trái)
Cho $\mathcal{A}$ có đủ vật xạ ảnh. **Hàm tử dẫn xuất trái** bậc $i$ của $F$ có giá trị $L_iF(A) = H_i(F(P))$, trong đó $P \to A$ là một giải thức xạ ảnh đã chọn, và nó gửi $a$ đến $H_i(F(\tilde a))$ với một cấu xạ nâng $\tilde a\colon P \to P'$.
:::

::: lean def:drvf-left
:::

Đây là định nghĩa thứ nhất trong các phạm trù đối, nên mỗi định lý dưới đây có một định lý đối ngẫu. Một hàm tử phản biến trên $\mathcal{A}$ là một hàm tử trên $\mathcal{A}^{\mathrm{op}}$. Một giải thức nội xạ trong $\mathcal{A}^{\mathrm{op}}$ là một giải thức xạ ảnh trong $\mathcal{A}$. Vậy các hàm tử dẫn xuất phải của một hàm tử phản biến khớp trái, như $\operatorname{Hom}(-, N)$, được tìm bằng các giải thức xạ ảnh.

::: proposition prop:drvf-independent (Tính độc lập với giải thức) {lean="none: thư viện này chưa phát biểu rằng các hàm tử dẫn xuất không phụ thuộc vào phép giải"}
Cho $F\colon \mathcal{A} \to \mathcal{B}$ là cộng tính, và cho $\mathcal{A}$ có đủ vật nội xạ.

1. $R^iF$ là một hàm tử cộng tính được định nghĩa tốt. Một cách chọn khác của các giải thức cho một hàm tử đẳng cấu, qua các đẳng cấu đến từ các cấu xạ nâng của các cấu xạ đồng nhất $1_A$.
2. $R^iF = 0$ với $i < 0$. Nếu $F$ khớp trái, thì $R^0F \cong F$.
3. Nếu $A$ là nội xạ, thì $R^iF(A) = 0$ với mọi $i > 0$.
4. Một phép biến đổi tự nhiên $F \to G$ cảm sinh các phép biến đổi tự nhiên $R^iF \to R^iG$.
:::

::: proof
Theo @thm:resl-comparison, một cấu xạ $a\colon A \to A'$ có một cấu xạ nâng $\tilde a\colon I \to I'$, và hai cấu xạ nâng đồng luân với nhau. Theo @prop:chcx-additive-homotopy, $F$ giữ đồng luân đó, và theo @prop:chcx-homotopy-cohomology, ánh xạ trên đối đồng điều không phụ thuộc vào cấu xạ nâng. Hợp thành và tổng của các cấu xạ nâng là cấu xạ nâng của hợp thành và của tổng. Vậy $R^iF$ là một hàm tử cộng tính. Với hai giải thức $I$ và $J$ của $A$, một cấu xạ nâng $I \to J$ của $1_A$ là một tương đương đồng luân (@cor:resl-unique). Vậy nó cho một đẳng cấu $H^i(F(I)) \cong H^i(F(J))$, không phụ thuộc vào cấu xạ nâng. Đẳng cấu này là tự nhiên, vì cả hai đường đi quanh hình vuông của $a$ đến từ các cấu xạ nâng của $a$.

Với phần 2, $0 \to A \to I^0 \to I^1$ là khớp. Nếu $F$ khớp trái, thì $0 \to F(A) \to F(I^0) \to F(I^1)$ là khớp, nên $F(A) \cong H^0(F(I))$. Với phần 3, lấy giải thức $I = A$ ở bậc $0$. Với phần 4, các ánh xạ $F(I^n) \to G(I^n)$ lập thành một cấu xạ phức, và chúng giao hoán với $F(\tilde a)$ và $G(\tilde a)$.
:::

## Dãy khớp dài

::: theorem thm:drvf-long-exact (Dãy khớp dài của các hàm tử dẫn xuất) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\mathcal{A}$ có đủ vật nội xạ, cho $F\colon \mathcal{A} \to \mathcal{B}$ khớp trái, và cho $0 \to A \to B \to C \to 0$ là khớp trong $\mathcal{A}$. Có một dãy khớp dài
$$ 0 \to F(A) \to F(B) \to F(C) \xrightarrow{\ \delta\ } R^1F(A) \to R^1F(B) \to R^1F(C) \xrightarrow{\ \delta\ } R^2F(A) \to \cdots . $$ {#eq:drvf-long}
Nó là tự nhiên: một cấu xạ của các dãy khớp ngắn cho một cấu xạ của các dãy khớp dài, và các hình vuông với $\delta$ giao hoán.
:::

::: proof
*Tính khớp.* Theo @thm:resl-horseshoe, có các giải thức nội xạ $I$, $J$, $K$ của $A$, $B$, $C$ và một dãy khớp $0 \to I \to J \to K \to 0$ các phức mở rộng dãy đã cho. Mỗi dãy $0 \to I^n \to J^n \to K^n \to 0$ chẻ ra, vì $I^n$ là nội xạ. Một hàm tử cộng tính giữ các dãy khớp chẻ ra. Vậy $0 \to F(I) \to F(J) \to F(K) \to 0$ là một dãy khớp các phức, và @thm:lexh-long-exact cho @eq:drvf-long. Ở bậc $0$, dùng $R^0F \cong F$.

*Tính tự nhiên.* Cho $(a, b, c)$ là một cấu xạ đến một dãy thứ hai $0 \to A' \to B' \to C' \to 0$ với các giải thức $I'$, $J'$, $K'$ cùng loại. Cho $\tilde a\colon I \to I'$ là một cấu xạ nâng của $a$. Ta dựng một cấu xạ nâng $\tilde b\colon J \to J'$ của $b$ có hạn chế trên $I$ là $\tilde a$. Cho $Q$ là đối tích thớ của $I^0$ và $B$ dưới $A$. Ta chỉ ra rằng $Q \to J^0$ là đơn cấu. Vì $I^0 \oplus B \to Q$ là toàn cấu, một cấu xạ đến $Q$, sau một phủ, là hiệu của một $x$ nào đó đến $I^0$ và một $y$ nào đó đến $B$. Giả sử $x$ và $y$ có cùng ảnh trong $J^0$. Khi đó $y$ đi đến $0$ trong $K^0$, và do đó trong $C$, vì $C \to K^0$ là đơn cấu. Vậy $y$ đến từ một $z$ nào đó đến $A$, và $x$ là ảnh của $z$. Vậy hiệu đó là $0$ trong $Q$. Các cấu xạ $I^0 \to I'^0 \to J'^0$ và $B \to B' \to J'^0$ trùng nhau trên $A$, nên chúng xác định $Q \to J'^0$. Vì $J'^0$ là nội xạ, cấu xạ này mở rộng thành $\tilde b^0\colon J^0 \to J'^0$.

Theo @lem:chcx-three-by-three, các đối hạt nhân lập thành một dãy khớp $0 \to I^0/A \to J^0/B \to K^0/C \to 0$. Các số hạng của nó có các giải thức là $I$, $J$, $K$ bỏ đi các số hạng bậc $0$. Các cấu xạ $\tilde a^0$ và $\tilde b^0$ cảm sinh một cấu xạ từ dãy này đến dãy thứ hai. Vậy ta có thể lặp lại bước này, và ta được $\tilde b$ theo từng bậc. Khi đó $\tilde b$ cảm sinh $\tilde c\colon K \to K'$ trên các thương, và $\tilde c$ nâng $c$. Ta áp dụng $F$ cho cấu xạ $(\tilde a, \tilde b, \tilde c)$ của các dãy khớp ngắn các phức, và dùng @prop:lexh-natural. Với đồng nhất của một dãy và hai cách chọn $I$, $J$, $K$, điều này cũng cho thấy rằng $\delta$ không phụ thuộc vào cách chọn.
:::

Dãy này được vẽ trong @fig:drvf-long. Dạng đối ngẫu của nó nói như sau. Cho $F$ khớp phải và cho $\mathcal{A}$ có đủ vật xạ ảnh. Khi đó $L_0F \cong F$, $L_iF$ là $0$ trên các vật xạ ảnh với $i > 0$, và có một dãy khớp dài tự nhiên
$$ \cdots \to L_1F(B) \to L_1F(C) \xrightarrow{\ \delta\ } F(A) \to F(B) \to F(C) \to 0 . $$ {#eq:drvf-long-left}

::: figure fig:drvf-long {fig=a10-drvf-long width=0.95}
Dãy khớp dài dưới dạng một cầu thang. Mỗi hàng là một bậc. Cấu xạ nối $\delta$ rời đầu bên phải của một hàng và đi vào đầu bên trái của hàng tiếp theo. Hàng đầu tiên bắt đầu bằng $0$, vì $F$ khớp trái.
:::

Các hàm tử dẫn xuất đo tính khớp: một hàm tử khớp trái $F$ là khớp đúng khi $R^1F = 0$. Một chiều là @eq:drvf-long. Với chiều kia, cho $F$ khớp. Khi đó $F(I)$ là một giải thức của $F(A)$, nên mọi $R^iF$ với $i > 0$ là $0$.

::: example ex:drvf-two-torsion (Các phần tử cấp hai)
Trên các nhóm abel, cho $F(M) = \{m \in M : 2m = 0\}$. Nhúng $M$ vào một nhóm nội xạ $I$. Thương $I/M$ là chia được, nên nó là nội xạ, và $I \to I/M$ là một giải thức nội xạ của $M$. Vậy $R^iF = 0$ với $i \geq 2$, và $R^1F(M)$ là đối hạt nhân của $F(I) \to F(I/M)$. Phép nhân với $2$ là một cấu xạ từ $0 \to M \to I \to I/M \to 0$ đến chính nó. Bổ đề con rắn (@thm:chcx-snake) cho dãy khớp
$$ F(I) \to F(I/M) \to M/2M \to I/2I = 0 . $$
Vậy $R^1F(M) \cong M/2M$. Dãy $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ cho
$$ 0 \to 0 \to 0 \to \mathbb{Z}/2 \xrightarrow{\ \delta\ } \mathbb{Z}/2 \xrightarrow{\ 0\ } \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0 , $$
trong đó $\delta$ và ánh xạ cuối cùng là các đẳng cấu.
:::

::: check chk:drvf-derived
1. Vì sao $R^1F(M) = 0$ với một nhóm chia được $M$ và hàm tử $F$ của @ex:drvf-two-torsion?
2. Cho $G(M) = M/2M$ trên các nhóm abel. Tìm $L_1G$ và $L_iG$ với $i \geq 2$. (Một nhóm con của một nhóm abel tự do là tự do.)
3. Cho $F$ khớp trái và $R^1F(A) = 0$. Điều này nói gì về mỗi dãy khớp ngắn bắt đầu bằng $A$?
:::
