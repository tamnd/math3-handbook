---
title: "Các delta-hàm tử phổ dụng"
source: content/A10-homological-algebra/04-derived-functors/03-drvf-universal.md
source_hash: "968150ec"
translator: agent
reviewed_by: ""
---

## Các lý thuyết có một dãy khớp dài

Nhóm $T^1(A)$ của @sec:drvf-opening đến từ một công thức, và $R^1$ của hàm tử lấy phần tử bất biến đến từ một giải thức nội xạ. Cả hai nhận các phần tử bị mất. Để so sánh chúng, ta dùng điều mà chúng có chung: một dãy khớp dài.

::: definition def:drvf-delta-functor (Delta-hàm tử) {lean="none: Mathlib không có các delta-hàm tử và tính phổ dụng của chúng"}
Một **$\delta$-hàm tử** $T$ từ $\mathcal{A}$ đến $\mathcal{B}$ gồm các hàm tử cộng tính $T^i\colon \mathcal{A} \to \mathcal{B}$ với $i \geq 0$ và một cấu xạ $\delta\colon T^i(C) \to T^{i+1}(A)$ với mỗi $i$ và mỗi dãy khớp ngắn $0 \to A \to B \to C \to 0$, sao cho:

1. dãy $0 \to T^0(A) \to T^0(B) \to T^0(C) \xrightarrow{\delta} T^1(A) \to T^1(B) \to \cdots$ là khớp;
2. với mỗi cấu xạ của các dãy khớp ngắn, các hình vuông với $\delta$ giao hoán.

Một cấu xạ $T \to S$ của các $\delta$-hàm tử là một họ các phép biến đổi tự nhiên $f^i\colon T^i \to S^i$ giao hoán với mọi $\delta$. $\delta$-hàm tử $T$ là *phổ dụng* khi, với mọi $\delta$-hàm tử $S$, mỗi phép biến đổi tự nhiên $T^0 \to S^0$ mở rộng thành đúng một cấu xạ $T \to S$.
:::

Vậy $T^0$ khớp trái. Nếu hai $\delta$-hàm tử phổ dụng có các hàm tử $T^0$ đẳng cấu, thì chúng đẳng cấu, qua đúng một đẳng cấu mở rộng đẳng cấu đã cho. Theo @thm:drvf-long-exact, các hàm tử $R^iF$ lập thành một $\delta$-hàm tử. Ta muốn thấy rằng nó là phổ dụng, và ta muốn một phép kiểm tra cho các $\delta$-hàm tử khác.

::: definition def:drvf-effaceable (Hàm tử xóa được) {lean="none: định nghĩa dùng các delta-hàm tử và tính phổ dụng của chúng, mà Mathlib không có"}
Một hàm tử cộng tính $T\colon \mathcal{A} \to \mathcal{B}$ là một **hàm tử xóa được** khi với mọi vật $A$ có một đơn cấu $u\colon A \to B$ với $T(u) = 0$.
:::

Từ này nói rằng mỗi phần tử của $T(A)$ bị xóa đi trong một vật lớn hơn. Nếu $T(I) = 0$ với mọi vật nội xạ $I$ và $\mathcal{A}$ có đủ vật nội xạ, thì $T$ là xóa được. Vậy mỗi $R^iF$ với $i > 0$ là xóa được.

::: theorem thm:drvf-universal (Các delta-hàm tử xóa được là phổ dụng) {lean="none: phát biểu dùng các delta-hàm tử và tính phổ dụng của chúng, mà Mathlib không có"}
Cho $T$ là một $\delta$-hàm tử từ $\mathcal{A}$ đến $\mathcal{B}$. Nếu $T^i$ là xóa được với mọi $i > 0$, thì $T$ là phổ dụng.
:::

::: proof
Cho $S$ là một $\delta$-hàm tử, và giả sử cho trước các phép biến đổi tự nhiên $f^0, \dots, f^i$ giao hoán với $\delta$ cho đến bậc $i$. Ta chỉ ra rằng có đúng một $f^{i+1}$ nối tiếp chúng.

*Định nghĩa.* Cho $u\colon A \to B$ là một đơn cấu với $T^{i+1}(u) = 0$, và cho $C$ là đối hạt nhân của nó. Các hàng của
$$ \begin{array}{ccccccc} T^i(B) & \to & T^i(C) & \xrightarrow{\delta_u} & T^{i+1}(A) & \to & 0 \\ \downarrow f^i & & \downarrow f^i & & & & \\ S^i(B) & \to & S^i(C) & \xrightarrow{\delta_u} & S^{i+1}(A) & & \end{array} $$
là khớp. Hợp thành $T^i(B) \to T^i(C) \to S^i(C) \to S^{i+1}(A)$ là $0$. Vậy có đúng một $g_u\colon T^{i+1}(A) \to S^{i+1}(A)$ với $g_u \delta_u = \delta_u f^i$. Đây là giá trị duy nhất có thể có của $f^{i+1}$ tại $A$, như @fig:drvf-universal cho thấy.

*Tính tự nhiên.* Cho $a\colon A \to A'$, và cho $u\colon A \to B$ và $u'\colon A' \to B'$ là các đơn cấu với $T^{i+1}(u) = 0$ và $T^{i+1}(u') = 0$. Đặt $w = (u, u'a)\colon A \to B \oplus B'$. Khi đó $w$ là đơn cấu và $T^{i+1}(w) = 0$. Phép chiếu $B \oplus B' \to B$ cho một cấu xạ từ dãy khớp ngắn của $w$ đến dãy của $u$, là $1_A$ trên $A$. Phép chiếu đến $B'$ cho một cấu xạ đến dãy của $u'$, là $a$ trên $A$. Cho $c'\colon C_w \to C_{u'}$ là phần của nó trên các đối hạt nhân. Mọi hình vuông với $\delta$ giao hoán, và $f^i$ là tự nhiên, nên
$$ g_{u'}\, T^{i+1}(a)\, \delta_w = g_{u'}\, \delta_{u'} T^i(c') = \delta_{u'} f^i T^i(c') = \delta_{u'} S^i(c') f^i = S^{i+1}(a)\, \delta_w f^i = S^{i+1}(a)\, g_w\, \delta_w . $$
Vì $\delta_w$ là toàn cấu, $g_{u'} T^{i+1}(a) = S^{i+1}(a) g_w$. Cùng phép tính với $u$ và $1_A$ thay cho $u'$ và $a$ cho $g_u = g_w$. Vậy $g_{u'} T^{i+1}(a) = S^{i+1}(a) g_u$. Với $a = 1_A$, điều này nói rằng $g_u$ không phụ thuộc vào $u$, và ta gọi nó là $f^{i+1}$. Trong trường hợp chung, nó nói rằng $f^{i+1}$ là tự nhiên.

*Mọi dãy.* Cho $0 \to A \xrightarrow{u_0} B_0 \to C_0 \to 0$ là khớp. Chọn một đơn cấu $v\colon B_0 \to B$ với $T^{i+1}(v) = 0$, và đặt $u = v u_0$. Khi đó $T^{i+1}(u) = 0$, và $v$ cho một cấu xạ từ dãy đã cho đến dãy của $u$, với $1_A$ trên $A$ và một $c\colon C_0 \to C$ nào đó. Vậy $f^{i+1} \delta_{u_0} = f^{i+1} \delta_u T^i(c) = \delta_u f^i T^i(c) = \delta_u S^i(c) f^i = \delta_{u_0} f^i$.
:::

::: figure fig:drvf-universal {fig=a10-drvf-universal width=0.95}
Một bước của chứng minh. Hàng trên là khớp và kết thúc bằng $0$, vì $T^{i+1}(u) = 0$. Vậy một lớp trong $T^{i+1}(A)$ đến từ $T^i(C)$, nơi $f^i$ đã biết, và mũi tên có màu được xác định.
:::

::: corollary cor:drvf-universal (Các hàm tử dẫn xuất qua các tính chất của chúng) {lean="none: phát biểu dùng các delta-hàm tử và tính phổ dụng của chúng, mà Mathlib không có"}
Cho $\mathcal{A}$ có đủ vật nội xạ và cho $F\colon \mathcal{A} \to \mathcal{B}$ khớp trái. Các hàm tử $R^iF$ cùng các cấu xạ $\delta$ lập thành một $\delta$-hàm tử phổ dụng. Một $\delta$-hàm tử $T$ với $T^0 \cong F$ và với $T^i$ xóa được với mọi $i > 0$ đẳng cấu với nó, qua đúng một đẳng cấu mở rộng $T^0 \cong F$.
:::

::: proof
Cả hai $\delta$-hàm tử là phổ dụng theo @thm:drvf-universal. Vậy đẳng cấu $T^0 \cong F$ và nghịch đảo của nó mở rộng thành các cấu xạ, và các hợp thành của chúng mở rộng các đồng nhất. Theo tính duy nhất, các hợp thành là các đồng nhất.
:::

Nói ngắn gọn, hai $\delta$-hàm tử trùng nhau nếu chúng trùng nhau ở bậc $0$ và cả hai là xóa được ở các bậc dương. Đây là cách nhận ra một hàm tử dẫn xuất đến từ một nơi khác.

::: example ex:drvf-c2 (Các hàm tử dẫn xuất của hàm tử lấy phần tử bất biến)
Cho $T^i(A)$ là đối đồng điều của phức @eq:drvf-c2-complex. Một dãy khớp ngắn các môđun trên $\mathbb{Z}[C_2]$ cho một dãy khớp ngắn các phức này, nên $T$ là một $\delta$-hàm tử theo @thm:lexh-long-exact, và $T^0(A) = A^{C_2}$.

Nó là xóa được. Với một nhóm abel $M$, cho $E(M) = M^2$, trong đó $s$ đổi chỗ hai tọa độ. Trên $E(M)$, ánh xạ $s - 1$ là $(x, y) \mapsto (y - x, x - y)$, và $s + 1$ là $(x, y) \mapsto (x + y, x + y)$. Hạt nhân của $s + 1$ và ảnh của $s - 1$ đều là nhóm các $(-z, z)$. Hạt nhân của $s - 1$ và ảnh của $s + 1$ đều là nhóm các $(z, z)$. Vậy $T^i(E(M)) = 0$ với $i > 0$. Và $A \to E(A)$, $a \mapsto (a, sa)$, là một đơn cấu môđun.

Vậy $T^i$ là hàm tử dẫn xuất bậc $i$ của hàm tử lấy phần tử bất biến. Với $\mathbb{Z}^-$, phức là $\mathbb{Z} \xrightarrow{-2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{-2} \cdots$. Đối đồng điều là $0$ ở các bậc chẵn và $\mathbb{Z}/2$ ở các bậc lẻ. Chương 6 gọi các nhóm này là $H^i(C_2, \mathbb{Z}^-)$ và làm như vậy cho mọi nhóm.
:::

Định lý so sánh hai hàm tử, và nó cũng dựng các phép biến đổi tự nhiên. Nếu $S$ là một $\delta$-hàm tử bất kỳ và $F \to S^0$ là một phép biến đổi tự nhiên, thì nó mở rộng thành mọi $R^iF \to S^i$ theo một cách duy nhất. @sec:drvf-sheaf dùng điều này để chuyển các lớp đối đồng điều từ một không gian sang một không gian khác.

Có một khái niệm đối ngẫu cho các hàm tử dẫn xuất trái. Các cấu xạ $\delta$ đi từ $T_{i+1}(C)$ đến $T_i(A)$, và một hàm tử là *đối xóa được* khi mỗi vật $A$ có một toàn cấu $P \to A$ mà hàm tử gửi đến $0$.

::: check chk:drvf-universal
1. Cho $F$ khớp. Các $\delta$-hàm tử $T$ nào với $T^0 = F$ có các hàm tử $T^i$ xóa được với mọi $i > 0$?
2. Trong @ex:drvf-c2, các hàm tử dẫn xuất trên $\mathbb{Z}$ với tác động tầm thường là gì?
3. Chứng minh của @thm:drvf-universal dùng tính khớp của $S$ ở đâu?
:::
