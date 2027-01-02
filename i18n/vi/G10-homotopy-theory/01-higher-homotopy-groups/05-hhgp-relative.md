---
title: "Các nhóm tương đối và dãy khớp của một cặp"
source: content/G10-homotopy-theory/01-higher-homotopy-groups/05-hhgp-relative.md
source_hash: "b1678838"
translator: agent
reviewed_by: ""
---

Đĩa $D^2$ cùng với đường tròn biên của nó là ví dụ đầu tiên. Ánh xạ đồng nhất của $D^2$ là một ánh xạ từ một đĩa có biên nằm trong $S^1$, và không thể đẩy nó vào $S^1$ mà giữ cố định biên. Các ánh xạ loại này lập thành các nhóm đồng luân tương đối. Chúng khớp với $\pi_n(A)$ và $\pi_n(X)$ thành một dãy khớp dài, như đồng điều tương đối.

## Các nhóm tương đối

Cho $n \ge 1$. Ta đồng nhất $I^{n-1}$ với mặt $I^{n-1} \times 0$ của $I^n$, nơi $s_n = 0$. Cho $J^{n-1}$ là bao đóng của $\partial I^n \setminus I^{n-1}$, nên $J^{n-1} = \partial I^{n-1} \times I \cup I^{n-1} \times 1$. Với $n = 1$, $I^0$ là điểm $0$ và $J^0$ là điểm $1$. Cho $A \subseteq X$ và $x_0 \in A$. Một ánh xạ giữa các bộ ba $f \colon (I^n, \partial I^n, J^{n-1}) \to (X, A, x_0)$ là một ánh xạ với $f(\partial I^n) \subseteq A$ và $f(J^{n-1}) = x_0$. Một đồng luân giữa các ánh xạ như vậy là một đồng luân qua các ánh xạ giữa các bộ ba. @fig:hhgp-relative vẽ các mặt với $n = 2$ và $n = 3$.

::: figure fig:hhgp-relative {fig=g10-hhgp-relative width=0.85}
(a) Hình vuông $I^2$ cho một lớp tương đối trong $\pi_2(X, A, x_0)$. Cạnh đáy $I^1 \times 0$ được đưa vào $A$, và ba cạnh còn lại lập thành $J^1$, được gửi thành $x_0$. (b) Hình lập phương $I^3$ cho $\pi_3(X, A, x_0)$. Mặt đáy $I^2 \times 0$ được đưa vào $A$. Năm mặt còn lại lập thành $J^2$, và chúng được gửi thành điểm $x_0$. Các cạnh nét đứt nằm phía sau hình lập phương.
:::

::: definition def:hhgp-relative (Các nhóm đồng luân tương đối) {lean="none: Mathlib không có các nhóm đồng luân tương đối"}
Với $n \ge 1$, **nhóm đồng luân tương đối** $\pi_n(X, A, x_0)$ là tập các lớp đồng luân của các ánh xạ giữa các bộ ba $(I^n, \partial I^n, J^{n-1}) \to (X, A, x_0)$. Với $n \ge 2$, nó có tổng @eq:hhgp-sum. Với $n = 1$, nó là một tập có điểm gốc, với lớp của ánh xạ hằng làm điểm gốc.
:::

Với $n \ge 2$, tổng dùng $s_1$, và $s_1$ không phải là tọa độ cuối cùng. Vậy mặt $s_n = 0$ của $f + g$ được đưa vào $A$, và phần còn lại của biên được gửi thành $x_0$. Chứng minh phần 1 của @prop:hhgp-abelian vẫn đúng mà không phải sửa gì: mỗi đồng luân ở đó giữ các điểm có $s_n = 0$ tại $s_n = 0$ và giữ các điểm của $J^{n-1}$ trong $J^{n-1}$. Vậy $\pi_n(X, A, x_0)$ là một nhóm với $n \ge 2$. Với $n \ge 3$, cả hai tọa độ $s_1$ và $s_2$ đều tự do, và chứng minh phần 2 chỉ ra rằng nhóm này là nhóm abel. Nếu $A = x_0$, thì $\pi_n(X, x_0, x_0) = \pi_n(X, x_0)$.

Một ánh xạ giữa các bộ ba $(X, A, x_0) \to (Y, B, y_0)$ cảm sinh các ánh xạ trên các nhóm tương đối, và các đồng cấu với $n \ge 2$, như trong @prop:hhgp-induced.

## Tiêu chuẩn nén

Một lớp tương đối bằng $0$ khi ánh xạ của nó đẩy được vào $A$.

::: proposition prop:hhgp-compression-criterion (Tiêu chuẩn nén) {lean="none: Mathlib không có các nhóm đồng luân tương đối"}
Cho $n \ge 1$. Một ánh xạ giữa các bộ ba $f \colon (I^n, \partial I^n, J^{n-1}) \to (X, A, x_0)$ đại diện cho điểm gốc của $\pi_n(X, A, x_0)$ khi và chỉ khi $f$ đồng luân tương đối với $\partial I^n$ với một ánh xạ vào $A$.
:::

::: proof
Cho $c$ là tâm của $I^n$, và viết $s = (s', s_n)$ và $c = (c', \frac12)$.

Giả sử $f$ đồng luân tương đối với $\partial I^n$ với một ánh xạ $g$ có $g(I^n) \subseteq A$. Một đồng luân tương đối với $\partial I^n$ là một đồng luân giữa các ánh xạ giữa các bộ ba, nên $[f] = [g]$. Cho $P = (c', -1)$, một điểm nằm dưới hình lập phương. Tia từ $P$ qua $s$ ra khỏi hình lập phương tại một điểm $\rho(s) = P + \lambda(s)(s - P)$ của $J^{n-1}$, trong đó
$$ \lambda(s) = \min \Bigl( \frac{2}{s_n + 1} , \, \frac{1}{2 \| s' - c' \|_\infty} \Bigr) , $$
và bỏ số hạng thứ hai khi $s' = c'$. Số hạng thứ nhất không vượt quá $2$, nên $\lambda$ liên tục, và $\lambda(s) = 1$ với $s \in J^{n-1}$. Vậy $\rho \colon I^n \to J^{n-1}$ là một phép co rút. Các ánh xạ $g((1 - u) s + u \rho(s))$ là các ánh xạ giữa các bộ ba, vì $g$ nhận mọi giá trị của nó trong $A$ và các điểm của $J^{n-1}$ được giữ cố định. Chúng lập thành một đồng luân từ $g$ đến $g \circ \rho$, là ánh xạ hằng với giá trị $x_0$.

Ngược lại, cho $F \colon I^n \times I \to X$ là một đồng luân giữa các ánh xạ giữa các bộ ba, từ $f$ đến ánh xạ hằng. Khi đó $F$ gửi $\partial I^n \times I$ và $I^n \times 1$ vào $A$. Với $s \in I^n$, cho $r = \| s - c \|_\infty$ và đặt
$$ k(s) = \begin{cases} (c + 2(s - c), \, 1) & \text{nếu } r \le \frac14 , \\ \bigl( c + \frac{s - c}{2r}, \, \frac{1}{2r} - 1 \bigr) & \text{nếu } r \ge \frac14 . \end{cases} $$
Hai dòng trùng nhau tại $r = \frac14$. Ánh xạ $k$ gửi $I^n$ vào $\partial I^n \times I \cup I^n \times 1$, và $k(s) = (s, 0)$ với $s \in \partial I^n$, nơi $r = \frac12$. Đặt $k_u = (1 - u)(s, 0) + u \, k(s)$ trong tập lồi $I^n \times I$. Khi đó $F \circ k_u$ là một đồng luân tương đối với $\partial I^n$ từ $f$ đến $F \circ k$, và $F \circ k$ nhận giá trị trong $A$.
:::

## Dãy khớp của một cặp

Cho $i \colon (A, x_0) \to (X, x_0)$ và $j \colon (X, x_0, x_0) \to (X, A, x_0)$ là các phép nhúng. Ánh xạ biên $\partial \colon \pi_n(X, A, x_0) \to \pi_{n-1}(A, x_0)$ thu hẹp một ánh xạ lên mặt $I^{n-1}$. Ánh xạ thu hẹp gửi $\partial I^{n-1} \subseteq J^{n-1}$ thành $x_0$, nên nó là một ánh xạ từ hình lập phương. Với $n = 1$, $\partial [f]$ là thành phần liên thông đường của $f(0)$ trong $A$. Một đồng luân giữa các ánh xạ giữa các bộ ba thu hẹp thành một đồng luân trong $A$, nên $\partial$ được định nghĩa tốt, và với $n \ge 2$ nó là một đồng cấu, vì tổng dùng $s_1$.

Ba tập cuối của dãy dưới đây chỉ là các tập có điểm gốc. Một dãy các tập có điểm gốc $K \xrightarrow{a} L \xrightarrow{b} M$ được gọi là khớp tại $L$ nếu ảnh của $a$ là tập các điểm mà $b$ gửi thành điểm gốc của $M$. Với các nhóm, đây là tính khớp thông thường.

::: theorem thm:hhgp-pair-sequence (Dãy khớp của một cặp) {lean="none: Mathlib không có các nhóm đồng luân tương đối"}
Dãy
$$ \begin{gathered} \cdots \to \pi_n(A, x_0) \xrightarrow{i_*} \pi_n(X, x_0) \xrightarrow{j_*} \pi_n(X, A, x_0) \xrightarrow{\partial} \pi_{n-1}(A, x_0) \to \cdots \\ \cdots \to \pi_1(X, A, x_0) \xrightarrow{\partial} \pi_0(A, x_0) \xrightarrow{i_*} \pi_0(X, x_0) \end{gathered} $$ {#eq:hhgp-pair-sequence}
khớp tại mọi số hạng trừ số hạng cuối. Tại $\pi_1(X, A, x_0)$, điều này có nghĩa là các lớp có $\partial [f]$ bằng thành phần chứa $x_0$ chính là các lớp $j_*[g]$. Tại $\pi_0(A, x_0)$, nó có nghĩa là các thành phần của $A$ nằm trong thành phần chứa $x_0$ của $X$ chính là các thành phần $\partial [f]$.
:::

Dãy kết thúc tại $\pi_0(X, x_0)$, và định lý không nói gì tại đó. Ánh xạ $i_*$ vào $\pi_0(X)$ là toàn ánh khi và chỉ khi mỗi thành phần liên thông đường của $X$ gặp $A$, và đó là một điều kiện thêm. Chẳng hạn, cho $X$ là một không gian gồm hai điểm và $A$ là một trong hai điểm đó: ánh xạ $i_* \colon \pi_0(A) \to \pi_0(X)$ không phải là toàn ánh.

::: proof
*Kế hoạch.* Có ba loại số hạng. Tại $\pi_n(X)$, tiêu chuẩn nén làm việc chính. Tại $\pi_n(X, A)$, một đồng luân đưa mặt đáy về ánh xạ hằng được dán vào bên dưới hình lập phương. Tại $\pi_{n-1}(A)$, một đồng luân trong $X$ về ánh xạ hằng được đọc như một ánh xạ giữa các bộ ba.

*Tại $\pi_n(X, x_0)$, $n \ge 1$.* Một ánh xạ từ hình lập phương vào $A$ là một ánh xạ vào $A$, nên $j_* i_* = 0$ theo @prop:hhgp-compression-criterion. Nếu $j_*[f] = 0$, tiêu chuẩn cho một đồng luân tương đối với $\partial I^n$ từ $f$ đến một ánh xạ $g$ vào $A$. Đây là một đồng luân giữa các ánh xạ từ hình lập phương, nên $[f] = i_*[g]$.

*Tại $\pi_n(X, A, x_0)$, $n \ge 1$.* Nếu $f(\partial I^n) = x_0$, thì $f$ là hằng trên $I^{n-1}$, nên $\partial j_* = 0$. Bây giờ giả sử $\partial [f]$ là điểm gốc. Với $n \ge 2$, có một đồng luân $G \colon I^{n-1} \times I \to A$ giữa các ánh xạ từ hình lập phương, từ $f|_{I^{n-1}}$ đến ánh xạ hằng. Với $n = 1$, cho $G$ là một đường trong $A$ từ $f(0)$ đến $x_0$. Cho $f'$ trên $I^{n-1} \times [-1, 1]$ là $G(s', -s_n)$ với $s_n \le 0$ và $f(s', s_n)$ với $s_n \ge 0$. Nó gửi toàn bộ biên của $I^{n-1} \times [-1, 1]$ thành $x_0$, nên $g(s', s_n) = f'(s', 2 s_n - 1)$ là một ánh xạ từ hình lập phương. Các ánh xạ $f_\tau(s', s_n) = f'(s', (1 + \tau) s_n - \tau)$ với $\tau \in I$ là các ánh xạ giữa các bộ ba: trên mặt $s_n = 0$ giá trị là $G(s', \tau) \in A$, và trên $J^{n-1}$ giá trị là $x_0$. Chúng lập thành một đồng luân từ $f$ đến $g$, nên $[f] = j_*[g]$.

*Tại $\pi_{n-1}(A, x_0)$, $n \ge 1$.* Với một ánh xạ giữa các bộ ba $f$, ánh xạ $(s', t) \mapsto f(s', t)$ là một đồng luân trong $X$ từ $f|_{I^{n-1}}$ đến ánh xạ hằng, và nó giữ $\partial I^{n-1}$ tại $x_0$. Với $n = 1$, nó là một đường trong $X$ từ $f(0)$ đến $x_0$. Vậy $i_* \partial = 0$. Ngược lại, cho $h \colon I^{n-1} \to A$ là một ánh xạ từ hình lập phương, và cho $H \colon I^{n-1} \times I \to X$ là một đồng luân giữa các ánh xạ từ hình lập phương, từ $h$ đến ánh xạ hằng. Với $n = 1$, cho $H$ là một đường trong $X$ từ điểm $h \in A$ đến $x_0$. Đọc $H$ như một ánh xạ $I^n \to X$. Nó gửi mặt $s_n = 0$ thành $h$, tức là vào $A$, và gửi $J^{n-1}$ thành $x_0$. Vậy nó là một ánh xạ giữa các bộ ba với $\partial [H] = [h]$.
:::

## Không gian liên thông và cặp liên thông

::: definition def:hhgp-n-connected (Không gian và cặp $n$-liên thông) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $n \ge 0$.

1. Một không gian khác rỗng $X$ được gọi là một **không gian n-liên thông** nếu $\pi_i(X, x_0)$ có một phần tử với $0 \le i \le n$ và mỗi $x_0 \in X$.
2. Một cặp $(X, A)$ được gọi là $n$-liên thông nếu mỗi thành phần liên thông đường của $X$ gặp $A$, và $\pi_i(X, A, x_0)$ có một phần tử với $1 \le i \le n$ và mọi $x_0 \in A$.
:::

Một không gian $n$-liên thông thì liên thông đường và, với $n \ge 1$, đơn liên. Theo @prop:hhgp-spheres, $S^n$ là $(n - 1)$-liên thông. Với $n = 0$, phần 2 chỉ đòi hỏi mỗi thành phần liên thông đường của $X$ gặp $A$, tức là $i_* \colon \pi_0(A) \to \pi_0(X)$ là toàn ánh.

Chữ “mọi $x_0$” có ý nghĩa khi $A$ không liên thông đường. Cho $X$ là hợp của hai đường tròn rời nhau $C_1$ và $C_2$, và cho $A = C_1 \cup \{ p \}$ với $p \in C_2$. Với $x_0 \in C_1$, mỗi ánh xạ giữa các bộ ba nằm trong $C_1 \subseteq A$, nên $\pi_i(X, A, x_0)$ là một điểm với mọi $i$, theo tiêu chuẩn nén. Tại $p$, một vòng quanh $C_2$ là một ánh xạ giữa các bộ ba, và nó không đồng luân tương đối với hai đầu mút với một ánh xạ vào $A \cap C_2 = \{ p \}$. Vậy $\pi_1(X, A, p)$ có từ hai phần tử trở lên.

Với chữ “mọi $x_0$”, dãy khớp cho hệ quả mà ta chờ đợi. Cho $(X, A)$ là $n$-liên thông với $n \ge 1$. Tính khớp tại $\pi_0(A, x_0)$ với mỗi $x_0 \in A$ nói rằng chỉ có thành phần chứa $x_0$ được gửi thành thành phần chứa $x_0$ trong $X$. Vậy $i_*$ là một song ánh trên $\pi_0$. Với $1 \le i < n$, nó là một đẳng cấu trên $\pi_i$, và với $i = n$, nó là toàn ánh.

## Nón

Cho $C X = (X \times I) / (X \times 1)$ là nón của G5, với $X$ là không gian con $X \times 0$.

::: example ex:hhgp-cone (Nón)
Với $x_0 \in X$ và $n \ge 1$, $\partial \colon \pi_n(C X, X, x_0) \to \pi_{n-1}(X, x_0)$ là một song ánh, và là một đẳng cấu với $n \ge 2$.

Nón co rút được theo @prop:htpy-cone-contractible, nên $\pi_n(C X, x_0) = 0$ với mọi $n \ge 0$ theo @prop:hhgp-homotopy-invariance. Với $n \ge 2$, dãy khớp $0 \to \pi_n(C X, X) \to \pi_{n-1}(X) \to 0$ làm cho $\partial$ là một đẳng cấu. Với $n = 1$, tính khớp tại $\pi_0(X)$ chỉ ra rằng $\partial$ là toàn ánh. Nó là đơn ánh: cho $f$ và $g$ là các đường trong $C X$ từ các điểm của $X$ đến $x_0$, với $f(0)$ và $g(0)$ được nối bởi một đường $\delta$ trong $X$. Nón đơn liên, nên $f \simeq_p \delta \cdot g$ theo @prop:fgrp-path-laws. Các đường $\delta(u + (1 - u) t)$ nối tiếp bởi $g$ lập thành một đồng luân giữa các ánh xạ giữa các bộ ba, từ $\delta \cdot g$ đến $g$, sau một phép tham số hóa lại. Vậy $[f] = [g]$.

Theo @thm:svk-every-group, mỗi nhóm $G$ là $\pi_1(X_G)$ với một phức CW $X_G$ có số chiều không quá $2$. Vậy $G \cong \pi_2(C X_G, X_G)$, và mỗi nhóm là một $\pi_2$ tương đối. Đặc biệt $\pi_2(X, A)$ không nhất thiết là nhóm abel.
:::

::: check chk:hhgp-relative
1. Chỉ ra rằng $\pi_1(X, A, x_0)$ là tập các lớp đồng luân của các đường bắt đầu trong $A$ và kết thúc tại $x_0$, trong đó điểm đầu được phép di chuyển trong $A$.
2. Dùng @thm:hhgp-pair-sequence để tính $\pi_n(D^2, S^1)$ với mọi $n \ge 1$ từ Mục 1.4.
3. Chỉ ra rằng $\pi_n(X, X, x_0)$ có một phần tử với mỗi $n \ge 1$.
:::
