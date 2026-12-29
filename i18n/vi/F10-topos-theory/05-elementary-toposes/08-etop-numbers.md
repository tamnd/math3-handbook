---
title: "Các số"
source: content/F10-topos-theory/05-elementary-toposes/08-etop-numbers.md
source_hash: "d592c014"
translator: agent
reviewed_by: ""
---

Các tiên đề của một topos không cho một vật vô hạn: $\mathsf{FinSet}$ là một topos. Mục này thêm các số tự nhiên theo dạng của Lawvere. Đó là một vật có một điểm bắt đầu và một bước, sao cho mỗi phép đệ quy phân tích qua nó theo đúng một cách.

## Định nghĩa

::: definition def:etop-nno (Vật số tự nhiên) {lean="none: Mathlib không có các vật số tự nhiên, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một phạm trù có một vật cuối. Một **vật số tự nhiên** trong $\mathcal{E}$ là một vật $N$ cùng các ánh xạ $0 \colon 1 \to N$ và $s \colon N \to N$ có tính chất sau. Với mỗi vật $X$, mỗi ánh xạ $x \colon 1 \to X$ và mỗi ánh xạ $f \colon X \to X$, có đúng một ánh xạ $h \colon N \to X$ với
$$ h \, 0 = x , \qquad h \, s = f \, h . $$
:::

Trong các tập hợp, $\mathbb{N}$ cùng $0$ và $s(n) = n + 1$ là một vật số tự nhiên: $h(n) = f^n(x)$ là nghiệm duy nhất. Hai vật số tự nhiên đẳng cấu với nhau qua đúng một đẳng cấu tôn trọng $0$ và $s$, như với mọi tính chất phổ dụng. @fig:etop-recursion vẽ định nghĩa này.

::: figure fig:etop-recursion {fig=f10-etop-recursion width=0.9}
Bên trái: hai đẳng thức $h 0 = x$ và $h s = f h$ của một vật số tự nhiên. Bên phải: vì sao $\mathsf{FinSet}$ không có vật số tự nhiên nào. Với $X = \{0, 1, 2, 3\}$, $x = 0$ và bước $f(i) = \min(i + 1, 3)$, ánh xạ $h$ phải nhận bốn giá trị $0, 1, 2, 3$ tại $0, s0, s^2 0, s^3 0$. Chương trình tính $h$ trên $\mathbb{N}$ đến $9$ và kiểm tra cả hai đẳng thức cùng bốn giá trị ấy.
:::

Phạm trù $\mathsf{FinSet}$ không có vật số tự nhiên. Giả sử $(N, 0, s)$ là một vật số tự nhiên, và cho $k$ là số phần tử của $N$. Lấy $X = \{0, 1, \dots, k\}$, $x = 0$ và $f(i) = \min(i + 1, k)$. Khi đó $h(s^i 0) = f^i(0) = \min(i, k)$, nên $h$ nhận $k + 1$ giá trị trên một tập có $k$ phần tử. Tương tự, $\mathsf{Set}_{<\kappa}$ có một vật số tự nhiên khi và chỉ khi $\kappa > \aleph_0$. Với $\kappa > \aleph_0$ tập $\mathbb{N}$ nằm trong $\mathsf{Set}_{<\kappa}$, và ánh xạ $h$ của các tập hợp là một ánh xạ của phạm trù con.

## Đệ quy có tham số

Phép cộng cần một phép đệ quy có một tham số: $a + 0 = a$ và $a + s(k) = s(a + k)$ định nghĩa một ánh xạ $N \times N \to N$, không phải một ánh xạ $N \to N$. Trong một phạm trù đóng Descartes, tham số có được mà không cần thêm gì.

::: proposition prop:etop-recursion (Đệ quy có tham số) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một phạm trù đóng Descartes có một vật số tự nhiên $(N, 0, s)$. Cho $g \colon A \to X$ và $f \colon X \times A \to X$ là các ánh xạ. Khi đó có đúng một ánh xạ $h \colon N \times A \to X$ với
$$ h \, (0 \times 1_A) = g \, \pi_A , \qquad h \, (s \times 1_A) = f \, (h, \pi_A) , $$
trong đó đẳng thức thứ nhất là giữa các ánh xạ $1 \times A \to X$, và $\pi_A$ là phép chiếu lên $A$.
:::

::: proof
Cho $x_0 \colon 1 \to X^A$ là chuyển vị của $g \pi_A \colon 1 \times A \to X$, và cho $F \colon X^A \to X^A$ là chuyển vị của $f(\operatorname{ev}, \pi_A) \colon X^A \times A \to X$. Theo @def:etop-nno có đúng một $k \colon N \to X^A$ với $k 0 = x_0$ và $k s = F k$. Đặt $h = \operatorname{ev}(k \times 1_A)$. Khi đó
$$ h (0 \times 1_A) = \operatorname{ev}(x_0 \times 1_A) = g \pi_A , \qquad h (s \times 1_A) = \operatorname{ev}(F k \times 1_A) = f(\operatorname{ev}, \pi_A)(k \times 1_A) = f(h, \pi_A) . $$
Bây giờ cho $h'$ thỏa mãn cả hai đẳng thức, với chuyển vị $k'$. Chuyển vị của $h'(0 \times 1_A)$ là $k' 0$, nên $k' 0 = x_0$. Chuyển vị của $h'(s \times 1_A)$ là $k' s$, và chuyển vị của $f(h', \pi_A) = f(\operatorname{ev}, \pi_A)(k' \times 1_A) = \operatorname{ev}(F k' \times 1_A)$ là $F k'$. Vậy $k' s = F k'$, và $k' = k$ theo tính duy nhất. Do đó $h' = h$.
:::

Chứng minh cần vật lũy thừa $X^A$. Với các phạm trù không có vật lũy thừa, một số sách lấy dạng có tham số làm định nghĩa. Trong một topos hai dạng trùng nhau, theo @thm:etop-ccc.

Ba ví dụ, mỗi ví dụ với $A = N$:

1. *Phép cộng.* Với $g = 1_N$ và $f = s \pi_1$, ánh xạ $\mathrm{add} \colon N \times N \to N$ thỏa mãn $\mathrm{add}(0, a) = a$ và $\mathrm{add}(s k, a) = s \, \mathrm{add}(k, a)$.
2. *Phép nhân.* Với $g = 0 \, !_N$ và $f = \mathrm{add}$, ánh xạ $\mathrm{mul}$ thỏa mãn $\mathrm{mul}(0, a) = 0$ và $\mathrm{mul}(s k, a) = \mathrm{mul}(k, a) + a$.
3. *Thứ tự.* Trong một topos, cho $\leq_N \, \rightarrowtail N \times N$ là ảnh của $(\pi_2, \mathrm{add}) \colon N \times N \to N \times N$, ánh xạ $(k, m) \mapsto (m, k + m)$. Trong các tập hợp, $(m, n) \in \leq_N$ khi $n = k + m$ với một $k$ nào đó, tức là khi $m \leq n$. Định nghĩa này chỉ dùng các ảnh, và vì thế nó dùng được trong mỗi topos có một vật số tự nhiên. Ở đây ta không chứng minh rằng $\leq_N$ là một thứ tự bộ phận trong mỗi topos.

Ở đây và phía dưới, một đẳng thức như $\mathrm{add}(s k, a) = s \, \mathrm{add}(k, a)$ là cách viết tắt của đẳng thức giữa các ánh xạ trong mệnh đề.

## Các topos Grothendieck

::: proposition prop:etop-nno-grothendieck (Các số tự nhiên trong các bó) {lean="none: chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site nhỏ, và cho $L = \mathbf{a} \Delta \colon \mathsf{Set} \to \mathsf{Sh}(\mathcal{C}, J)$, trong đó $\Delta$ gửi một tập đến tiền bó hằng. Khi đó $L \mathbb{N}$, cùng $L(0)$ và $L(s)$, là một vật số tự nhiên trong $\mathsf{Sh}(\mathcal{C}, J)$. Phép cộng của nó là $L(+)$.
:::

::: proof
*Phép liên hợp.* Cho $\Gamma(F) = \mathsf{Sh}(\mathcal{C}, J)(1, F)$. Theo @prop:pshf-global, $\Delta$ là một liên hợp trái của hàm tử $P \mapsto \operatorname{Hom}(1, P)$ trên các tiền bó, và $\mathbf{a}$ là một liên hợp trái của phép bao hàm theo @thm:shfs-sheafification. Hợp của hai phép liên hợp (@prop:adj-compose) cho $L \dashv \Gamma$. Hàm tử $\Delta$ bảo toàn các giới hạn hữu hạn, vì chúng được lấy tại từng giai đoạn, và $\mathbf{a}$ cũng vậy (@thm:shfs-sheafification). Vậy $L$ bảo toàn các tích hữu hạn, và $L 1 \cong 1$. Ta dùng đẳng cấu này để đọc $L(0)$ như một ánh xạ $1 \to L \mathbb{N}$.

*Phép đệ quy.* Cho $F$ là một bó, $x \colon 1 \to F$ và $f \colon F \to F$. Theo phép liên hợp, các ánh xạ $h \colon L \mathbb{N} \to F$ tương ứng với các hàm $h^\flat \colon \mathbb{N} \to \Gamma F$. Theo tính tự nhiên của song ánh theo cả hai biến, $h L(0) = x$ đúng khi và chỉ khi $h^\flat(0) = x$, như một phần tử của $\Gamma F$. Ngoài ra $h L(s) = f h$ đúng khi và chỉ khi $h^\flat s = \Gamma(f) h^\flat$. Trong các tập hợp có đúng một hàm như vậy, $h^\flat(n) = \Gamma(f)^n(x)$. Vậy có đúng một $h$.

*Phép cộng.* Vì $L$ bảo toàn các tích hữu hạn, $L(+) \colon L\mathbb{N} \times L \mathbb{N} \to L \mathbb{N}$ thỏa mãn hai đẳng thức của phép cộng, đó là ảnh qua $L$ của các đẳng thức trong $\mathsf{Set}$. Theo tính duy nhất trong @prop:etop-recursion, $L(+) = \mathrm{add}$.
:::

Hai trường hợp biên đáng được kiểm tra. Nếu $J$ làm cho mọi sàng đều phủ, mỗi bó có một phần tử tại mỗi giai đoạn, và topos là *suy biến*: mọi vật của nó là vật cuối. Khi đó $L \mathbb{N} = 1$, với $0$ và $s$ là ánh xạ đồng nhất, và đây là một vật số tự nhiên, vì mỗi vật có đúng một ánh xạ đến $1$. Nếu sàng rỗng phủ một giai đoạn $c$, thì mỗi bó $F$ có đúng một phần tử tại $c$, và $L \mathbb{N}$ cũng vậy. Với một không gian $X$, tập mở rỗng được phủ bởi họ rỗng, và $L \mathbb{N}(\varnothing)$ có một phần tử, là hàm rỗng.

Trên một không gian, $L \mathbb{N}$ là bó hằng $\underline{\mathbb{N}}$ của các hàm hằng địa phương vào $\mathbb{N}$ (@def:shv-constant). Thật vậy, $\Delta \mathbb{N}$ là tiền bó hằng, và bó hóa của nó là $\underline{\mathbb{N}}$ theo @prop:shv-constant. Hai phép bó hóa đẳng cấu với nhau, vì cả hai là liên hợp trái của phép bao hàm. Ánh xạ $L(+)$ cộng hai hàm hằng địa phương theo từng điểm.

::: example ex:etop-constant-sheaf (Cộng các lát cắt của bó hằng)
Cho $X = \{0, 1, 2, 3\}$ với các tập mở sinh bởi $\{0\}$, $\{0, 1\}$, $\{2\}$ và $\{2, 3\}$. Không gian $X$ có hai thành phần liên thông $\{0, 1\}$ và $\{2, 3\}$, cả hai đều mở, nên một lát cắt của $\underline{\mathbb{N}}$ trên $X$ là một cặp số. Các lát cắt $m = (4, 4, 2, 2)$ và $n = (3, 3, 5, 5)$, liệt kê theo từng điểm, có tổng $(7, 7, 7, 7)$. Hàm `Add` trong `examples/F10/finitetopos` tính tổng tại mỗi điểm bằng phép đệ quy của phép cộng.
:::

## Quy nạp

::: proposition prop:etop-induction (Quy nạp và dạng của N) {lean="none: chương này không có liên kết với Lean"}
Cho $(N, 0, s)$ là một vật số tự nhiên trong một topos.

1. Cho $m \colon A \rightarrowtail N$ là một vật con sao cho $0$ phân tích qua $m$ và $s m$ phân tích qua $m$. Khi đó $A = N$.
2. Ánh xạ $[0, s] \colon 1 + N \to N$ là một đẳng cấu. Vậy $s$ là một đơn cấu, và tích thớ của $0$ và $s$ là $0$.
:::

::: proof
*1.* Cho $0 = m a_0$ và $s m = m t$. Theo @def:etop-nno cho $(A, a_0, t)$ có một ánh xạ $k \colon N \to A$ với $k 0 = a_0$ và $k s = t k$. Khi đó $m k 0 = 0$ và $m k s = m t k = s m k$. Ánh xạ $1_N$ thỏa mãn cùng hai đẳng thức ấy, nên $m k = 1_N$ theo tính duy nhất. Vậy $m$ là một đơn cấu có một nghịch đảo phải, và nó là một đẳng cấu.

*2.* Theo @def:etop-nno cho $X = 1 + N$, $x = \iota_1$ và $f = \iota_2 [0, s]$, có một ánh xạ $\psi \colon N \to 1 + N$ với $\psi 0 = \iota_1$ và $\psi s = \iota_2 [0, s] \psi$. Khi đó $[0, s] \psi$ gửi $0$ đến $[0, s] \iota_1 = 0$, và $[0, s] \psi s = [0, s] \iota_2 [0, s] \psi = s [0, s] \psi$. Theo tính duy nhất, $[0, s] \psi = 1_N$. Tiếp theo, $\psi [0, s] \iota_1 = \psi 0 = \iota_1$ và $\psi [0, s] \iota_2 = \psi s = \iota_2 [0, s] \psi = \iota_2$. Vậy $\psi [0, s] = 1_{1 + N}$. Các khẳng định cuối đúng vì các tổng trong một topos là rời (@prop:etop-exactness).
:::

Phần 1 là quy tắc quy nạp cho các vật con: một tính chất đúng tại $0$ và truyền từ $n$ sang $s(n)$ thì đúng ở mọi nơi. Ở Chương 6 tính chất có thể được viết thành một công thức, và khi đó phần 1 là quy tắc quy nạp thông thường.

::: check chk:etop-numbers
1. Trong các tập hợp, tìm ánh xạ $h$ của @def:etop-nno cho $X = \{0, 1\}$, $x = 0$ và $f(i) = 1 - i$.
2. Viết hai đẳng thức định nghĩa $n \mapsto 2^n$ bằng phép đệ quy với $g$ và $f$ như trong @prop:etop-recursion.
3. Dùng phần 2 của @prop:etop-induction để chỉ ra rằng tập $\{0, 1, 2\}$, cùng $0$ và $s(i) = \min(i + 1, 2)$, không phải là một vật số tự nhiên trong $\mathsf{FinSet}$.
:::
