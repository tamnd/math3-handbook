---
title: "Các không gian xạ ảnh"
source: content/G5-algebraic-topology/10-cup-products/05-cup-projective.md
source_hash: "ec4a98c5"
translator: agent
reviewed_by: ""
---

Mục này chứng tỏ rằng mỗi lớp của một không gian xạ ảnh là một lũy thừa của lớp có bậc thấp nhất.

::: theorem thm:cup-projective (Các vành của các không gian xạ ảnh) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $n \ge 1$.

1. $H^*(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2[\alpha] / (\alpha^{n+1})$, với $\alpha$ có bậc $1$.
2. $H^*(\mathbb{C}P^n) \cong \mathbb{Z}[\alpha] / (\alpha^{n+1})$, với $\alpha$ có bậc $2$.

Trong cả hai trường hợp, phép nhúng $\mathbb{R}P^{n-1}$ hay $\mathbb{C}P^{n-1}$ gửi $\alpha$ tới $\alpha$.
:::

Các nhóm thì ta đã biết: $H^k(\mathbb{C}P^n) \cong \mathbb{Z}$ với $k$ chẵn từ $0$ tới $2 n$ và bằng $0$ trong các trường hợp khác (@prop:cell-cpn, @prop:coh-free-case), và $H^k(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2$ với $0 \le k \le n$ (@prop:coh-rpn). Định lý nói rằng $\alpha^k$ sinh ra $H^{2k}(\mathbb{C}P^n)$ với $k \le n$, và điều tương tự đúng cho $\mathbb{R}P^n$ với bậc $k$. Ta chứng minh phần 2. Phần 1 có cùng chứng minh với tọa độ thực và hệ số trong $\mathbb{Z}/2$, và nó là @exr:cup-rpn-proof.

## Hạn chế xuống một không gian xạ ảnh nhỏ hơn

Theo @prop:cw-projective, $\mathbb{C}P^{n-1}$ là khung $(2n-2)$ chiều của $\mathbb{C}P^n$, và $\mathbb{C}P^n / \mathbb{C}P^{n-1} \cong S^{2n}$. Cặp này là cặp tốt, nên theo @prop:exc-good-pair-quotient và @cor:coh-quasi-iso, $H^k(\mathbb{C}P^n, \mathbb{C}P^{n-1}) \cong \tilde{H}^k(S^{2n})$, nhóm này bằng $0$ với $k < 2 n$. Khi đó dãy của cặp cho thấy phép hạn chế $H^k(\mathbb{C}P^n) \to H^k(\mathbb{C}P^{n-1})$ là một đẳng cấu với $k \le 2 n - 2$. Hợp thành các ánh xạ như vậy, phép hạn chế xuống $\mathbb{C}P^i$ là một đẳng cấu ở các bậc $k \le 2 i$.

Vậy theo quy nạp trên $n$, chỉ cần chứng minh điều sau. Cho $n \ge 2$ và $1 \le i \le n - 1$, và cho $a \in H^{2i}(\mathbb{C}P^n)$ và $b \in H^{2n-2i}(\mathbb{C}P^n)$ là các phần tử sinh. Khi đó $a \smile b$ sinh ra $H^{2n}(\mathbb{C}P^n)$. Thật vậy, cho $\alpha \in H^2(\mathbb{C}P^n)$ có hạn chế là phần tử sinh của $H^2(\mathbb{C}P^{n-1})$. Phép hạn chế là một đồng cấu vành, nên theo giả thiết quy nạp $\alpha^k$ sinh ra $H^{2k}(\mathbb{C}P^n)$ với $k \le n - 1$. Khi đó $\alpha^n = \alpha \smile \alpha^{n-1}$ sinh ra $H^{2n}$, và $\alpha^{n+1} = 0$, vì $H^{2n+2}(\mathbb{C}P^n) = 0$. Trường hợp $n = 1$ là $\mathbb{C}P^1 = S^2$, ở đó $\alpha^2 \in H^4(S^2) = 0$.

## Một tích địa phương

Với các cặp $(X, A)$ và $(Y, B)$, trong đó $A$ mở trong $X$ và $B$ mở trong $Y$, tích chéo tương đối của $a \in H^p(X, A; R)$ và $b \in H^q(Y, B; R)$ là $a \times b = p_1^* a \smile p_2^* b$. Nó nằm trong $H^{p+q}(X \times Y, A \times Y \cup X \times B; R)$, theo @eq:cup-relative.

::: lemma lem:cup-local (Tích chéo địa phương) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $p, q \ge 1$, và cho $a$ và $b$ lần lượt sinh ra $H^p(\mathbb{R}^p, \mathbb{R}^p \setminus 0) \cong \mathbb{Z}$ và $H^q(\mathbb{R}^q, \mathbb{R}^q \setminus 0) \cong \mathbb{Z}$. Khi đó $a \times b$ sinh ra $H^{p+q}(\mathbb{R}^{p+q}, \mathbb{R}^{p+q} \setminus 0) \cong \mathbb{Z}$.
:::

::: proof
Cho $S^p = \mathbb{R}^p \cup \{ \infty \}$. Tập $S^p \setminus 0$ co rút được, nên $H^p(S^p, S^p \setminus 0) \to H^p(S^p)$ là một đẳng cấu. Cắt bỏ $\infty$ cho một đẳng cấu $H^p(S^p, S^p \setminus 0) \to H^p(\mathbb{R}^p, \mathbb{R}^p \setminus 0)$ (@thm:coh-cohomology-axioms). Vậy $a$ và $b$ đến từ các lớp $a''$ và $b''$ của các mặt cầu, các lớp này được ánh xạ tới các phần tử sinh $a'$ và $b'$ của $H^p(S^p)$ và $H^q(S^q)$.

Cho $Z = S^p \times S^q$ và $o = (0, 0)$. Khi đó $a'' \times b'' \in H^{p+q}(Z, Z \setminus o)$. Ảnh của nó trong $H^{p+q}(Z)$ là $a' \times b'$, một phần tử sinh theo @thm:cup-kunneth. Hạn chế của nó xuống $(\mathbb{R}^{p+q}, \mathbb{R}^{p+q} \setminus 0)$ là $a \times b$, và phép hạn chế này là một đẳng cấu theo phép cắt bỏ tập đóng $S^p \vee S^q = Z \setminus \mathbb{R}^{p+q}$.

Còn phải thấy rằng $H^{p+q}(Z, Z \setminus o) \to H^{p+q}(Z)$ là một đẳng cấu. Không gian $Z$ là $S^p \vee S^q$ cùng một ô $(p+q)$ chiều, và $o$ nằm trong ô đó. Vậy $Z \setminus o$ co rút biến dạng lên $S^p \vee S^q$, như trong chứng minh của @thm:svk-attach-cell. Theo @prop:cup-wedge, $H^{p+q}(S^p \vee S^q) = 0$, và $H^{p+q-1}(Z) \to H^{p+q-1}(S^p \vee S^q)$ là toàn ánh, vì $a' \times 1$ và $1 \times b'$ có hạn chế là các lớp của hai mặt cầu. Dãy của cặp $(Z, Z \setminus o)$ cho ta khẳng định.
:::

## Chứng minh

Cho $X = \mathbb{C}P^n$, với các điểm $[z_0 : \cdots : z_n]$, và cho $1 \le i \le n - 1$. Xét các không gian con tuyến tính
$$ P = \{ z_{i+1} = \cdots = z_n = 0 \} \cong \mathbb{C}P^i , \qquad Q = \{ z_0 = \cdots = z_{i-1} = 0 \} \cong \mathbb{C}P^{n-i} . $$
Chúng gặp nhau tại đúng một điểm $x = [e_i]$, ở đó chỉ có $z_i$ khác $0$. Cho $A = X \setminus Q$ và $B = X \setminus P$, đây là các tập mở, với $A \cup B = X \setminus x$. Co giãn một số tọa độ theo $t \in [0, 1]$ cho các phép co rút biến dạng:

1. $A$ lên $\{ z_i = \cdots = z_n = 0 \} \cong \mathbb{C}P^{i-1}$, co giãn $z_i, \ldots, z_n$;
2. $B$ lên $\{ z_0 = \cdots = z_i = 0 \} \cong \mathbb{C}P^{n-i-1}$, co giãn $z_0, \ldots, z_i$;
3. $X \setminus x$ lên $\Pi = \{ z_i = 0 \} \cong \mathbb{C}P^{n-1}$, co giãn $z_i$.

Cho $U = \{ z_i \ne 0 \} = X \setminus \Pi$. Đặt $z_i = 1$ đồng nhất $U$ với $\mathbb{C}^n = V \times W$, trong đó $V = \mathbb{C}^i$ có các tọa độ $z_0, \ldots, z_{i-1}$ và $W = \mathbb{C}^{n-i}$ có các tọa độ còn lại. Khi đó $U \cap A = (V \setminus 0) \times W$, $U \cap B = V \times (W \setminus 0)$ và $U \cap (A \cup B) = \mathbb{C}^n \setminus 0$. Các tích cup tương đối của @eq:cup-relative và tính tự nhiên của chúng cho một biểu đồ giao hoán
$$ \begin{array}{ccccc} H^{2i}(X) & \times & H^{2n-2i}(X) & \to & H^{2n}(X) \\ \uparrow & & \uparrow & & \uparrow \\ H^{2i}(X, A) & \times & H^{2n-2i}(X, B) & \to & H^{2n}(X, X \setminus x) \\ \downarrow & & \downarrow & & \downarrow \\ H^{2i}(U, U \cap A) & \times & H^{2n-2i}(U, U \cap B) & \to & H^{2n}(U, U \setminus x) \end{array} $$ {#eq:cup-projective-diagram}
với các phép hạn chế là các ánh xạ dọc. Ta chứng tỏ rằng cả sáu ánh xạ dọc đều là đẳng cấu. Khi đó một tích các phần tử sinh ở hàng trên tương ứng với một tích các phần tử sinh ở hàng dưới, tích này là phần tử sinh theo @lem:cup-local, và chứng minh hoàn tất.

*Các ánh xạ đi lên.* Theo dãy của cặp $(X, A)$, ánh xạ $H^{2i}(X, A) \to H^{2i}(X)$ là một đẳng cấu nếu $H^{2i-1}(A) = H^{2i}(A) = 0$. Điều này đúng vì $A$ có kiểu đồng luân của $\mathbb{C}P^{i-1}$, có số chiều $2 i - 2$. Lập luận tương tự áp dụng cho $B$ và cho $X \setminus x$, nhờ các phép co rút 2 và 3.

*Ánh xạ đi xuống ở bên phải.* Tập đóng $\Pi$ nằm trong tập mở $X \setminus x$, nên cắt bỏ $\Pi$ cho một đẳng cấu.

*Các ánh xạ đi xuống ở bên trái.* Ở đây $\Pi$ không nằm trong $A$, nên ta so sánh thông qua $P$. Phép hạn chế cho các ánh xạ
$$ H^{2i}(X, A) \to H^{2i}(U, U \cap A) \to H^{2i}(U \cap P, U \cap P \setminus x) , $$
mà hợp thành của chúng cũng là hợp thành $H^{2i}(X, A) \to H^{2i}(P, P \setminus x) \to H^{2i}(U \cap P, U \cap P \setminus x)$. Theo đường thứ hai, ánh xạ đầu tiên là một đẳng cấu. Thật vậy, $P \setminus x$ co rút lên một bản sao của $\mathbb{C}P^{i-1}$, nên như với các ánh xạ đi lên, hai nhóm lần lượt bằng $H^{2i}(X)$ và $H^{2i}(P)$, và phép hạn chế xuống $P = \mathbb{C}P^i$ là một đẳng cấu. Ánh xạ thứ hai là một phép cắt bỏ $P \cap \Pi$. Theo đường thứ nhất, ánh xạ thứ hai là phép hạn chế từ $(V \times W, (V \setminus 0) \times W)$ xuống $(V \times 0, (V \setminus 0) \times 0)$, một tương đương đồng luân giữa các cặp. Vậy ánh xạ đầu tiên của đường thứ nhất là một đẳng cấu. Ánh xạ cho $B$ cũng như vậy, với $Q$ thay cho $P$.

Hàng dưới của @eq:cup-projective-diagram là tích chéo tương đối của @lem:cup-local, với $p = 2 i$ và $q = 2 n - 2 i$, được kéo lùi dọc theo các phép chiếu của $V \times W$. Các phép chiếu này là các tương đương đồng luân giữa các cặp, nên chúng gửi phần tử sinh tới phần tử sinh.

## Hệ quả

Vành mịn hơn các nhóm. Không gian $S^2 \vee S^4$ có cùng các nhóm với $\mathbb{C}P^2$, nhưng theo @prop:cup-wedge, bình phương của mỗi lớp bậc $2$ trong nó nằm trong ảnh của $H^4(S^2) = 0$. Trong $\mathbb{C}P^2$, bình phương $\alpha^2$ sinh ra $H^4$, nên hai không gian này không tương đương đồng luân.

Trên $\mathbb{Z}/2$, $\alpha^k \ne 0$ với $k \le n$, nên $\alpha^n$ là phần tử sinh của $H^n(\mathbb{R}P^n; \mathbb{Z}/2)$. Đây là sự kiện mà Mục 10.6 dùng đến. Một ánh xạ $f \colon \mathbb{R}P^m \to \mathbb{R}P^n$ với $f^* \alpha = \alpha$ phải có $m \le n$: nếu không thì $\alpha^{n+1} = 0$ trong vành của $\mathbb{R}P^n$, nhưng $f^* \alpha^{n+1} = \alpha^{n+1} \ne 0$ trong vành của $\mathbb{R}P^m$.

::: check chk:cup-projective
1. Hãy dùng @thm:cup-projective để tìm mọi $k$ với $\alpha^k \ne 0$ trong $H^*(\mathbb{R}P^5; \mathbb{Z}/2)$, và các số nguyên $k$ với $H^k(\mathbb{C}P^3) \ne 0$.
2. Trong chứng minh, với $n = 2$ và $i = 1$, hãy chỉ ra các không gian con $P$, $Q$ và $\Pi$ và điểm $x$.
3. Hãy chứng tỏ rằng mỗi ánh xạ $\mathbb{C}P^2 \to \mathbb{C}P^2$ gửi $\alpha$ tới $d \alpha$ với một số nguyên $d$ nào đó, và gửi $\alpha^2$ tới $d^2 \alpha^2$.
:::
