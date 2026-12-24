---
title: "Các độ đo mà nhóm bảo toàn"
source: content/G17-geometric-group-theory/07-amenability/03-amen-measures.md
source_hash: "28704a9c"
translator: agent
reviewed_by: ""
---

Ta có thể chọn ngẫu nhiên một phần tử của $\mathbb{Z}$ sao cho không phần tử nào được ưu tiên hay không? Một độ đo xác suất theo nghĩa thông thường không làm được điều này, vì mỗi số riêng lẻ sẽ có cùng một xác suất, trong khi tổng trên mọi số là $1$. Ta từ bỏ các tổng đếm được và chỉ dùng các tổng hữu hạn.

::: definition def:amen-measure (Độ đo cộng tính hữu hạn bất biến)
Ở đây, một *độ đo cộng tính hữu hạn* trên một tập $X$ là một hàm $\mu$ từ tập mọi tập con của $X$ đến $[0, 1]$. Hàm này thỏa mãn $\mu(X) = 1$ và $\mu(A \cup B) = \mu(A) + \mu(B)$ khi $A$ và $B$ rời nhau. Một **độ đo cộng tính hữu hạn bất biến** trên một nhóm $G$ là một độ đo như vậy trên tập $X = G$ với $\mu(gA) = \mu(A)$ với mọi $g \in G$ và $A \subseteq G$.
:::

Nhóm tác động từ bên trái. Nếu $\mu$ bất biến, thì $A \mapsto \mu(A^{-1})$ bất biến dưới phép nhân từ bên phải, nên việc chọn phía nào là một quy ước.

::: example ex:amen-integers (Các số nguyên)
Cho $\mu$ là một độ đo bất biến trên $\mathbb{Z}$. Trong @thm:amen-measure, ta chứng minh rằng có một độ đo như vậy. Tập các số chẵn và tập các số lẻ là ảnh tịnh tiến của nhau, nên cả hai có độ đo $\frac12$. Mọi tập có một phần tử có cùng một độ đo $c$, và $nc \leq 1$ với mỗi $n$, nên $c = 0$. Do đó mỗi tập hữu hạn có độ đo $0$.

Độ đo này không duy nhất. Gọi $A$ là hợp của các khoảng $I_k = [4^k, 2 \cdot 4^k)$, và đặt $J_k = [2 \cdot 4^k, 4^{k+1})$. Chứng minh dưới đây tìm một độ đo bất biến trong giao của các tập đóng $M_n$, và các tập này chứa các trung bình trên những khoảng dài. Thêm điều kiện $\mu(A) = 1$ vào mỗi $M_n$. Các trung bình trên các tập $I_k$ thỏa mãn điều kiện này, nên giao vẫn khác rỗng, và có một độ đo bất biến với $\mu(A) = 1$. Với các tập $J_k$, ta được một độ đo với $\mu(A) = 0$.
:::

## Tích phân

Ta có thể lấy tích phân của mỗi hàm bị chặn theo một độ đo cộng tính hữu hạn. Gọi $\ell^\infty(X)$ là không gian các hàm bị chặn $f \colon X \to \mathbb{R}$ với chuẩn $\|f\|_\infty = \sup |f|$.

::: lemma lem:amen-integral (Tích phân của các hàm bị chặn)
Cho $\mu$ là một độ đo cộng tính hữu hạn trên $X$. Có đúng một ánh xạ tuyến tính $f \mapsto \int f \, d\mu$ từ $\ell^\infty(X)$ đến $\mathbb{R}$ sao cho $\int 1_A \, d\mu = \mu(A)$ với mọi $A \subseteq X$ và $\int f \, d\mu \leq \sup f$ với mọi $f$. Nếu $\mu$ là một độ đo bất biến trên một nhóm, thì $\int f(gx) \, d\mu(x) = \int f \, d\mu$ với mọi $g$.
:::

::: proof
Một hàm có hữu hạn giá trị là $f = \sum c_i 1_{A_i}$ với một phân hoạch của $X$ thành các tập $A_i$. Đặt $\int f \, d\mu = \sum c_i \mu(A_i)$. Nếu ta cắt các $A_i$ thành các phần nhỏ hơn, thì tổng không đổi, vì $\mu$ cộng tính. Với hai hàm, ta dùng một phân hoạch chung, nên tích phân là tuyến tính. Nó không quá $\sup f$, vì $\sum \mu(A_i) = 1$. Dùng thêm $-f$, ta được $|\int f \, d\mu| \leq \|f\|_\infty$.

Mỗi hàm bị chặn $f$ là giới hạn đều của các hàm có hữu hạn giá trị: làm tròn $f$ xuống các bội của $\frac1n$. Vậy tích phân có đúng một mở rộng liên tục lên $\ell^\infty(X)$, và cận $\sup f$ vẫn đúng. Mỗi ánh xạ tuyến tính có cận này là liên tục, và điều đó cho tính duy nhất.

Với $f = 1_A$, hàm $x \mapsto f(gx)$ là $1_{g^{-1}A}$, và nó có cùng tích phân với $f$ nếu $\mu$ bất biến. Bằng tính tuyến tính và bằng giới hạn, điều này đúng với mọi $f$.
:::

## Hai khái niệm trùng nhau

::: theorem thm:amen-measure (Nhóm amenable và độ đo bất biến)
Cho $G$ là một nhóm hữu hạn sinh. Khi đó $G$ là amenable khi và chỉ khi có một độ đo cộng tính hữu hạn bất biến trên $G$.
:::

Nửa thứ nhất lấy một giới hạn của các tập hữu hạn. Với nửa thứ hai, ta phải tìm các tập hữu hạn từ một độ đo mà ta không thể viết ra.

::: proof
*Từ các tập đến một độ đo.* Cho $h(G, S) = 0$. Với mỗi $n \geq 1$, chọn một tập hữu hạn khác rỗng $F$ với $|\partial F| \leq \frac1n |F|$ và đặt $\mu_n(A) = |A \cap F^{-1}| / |F|$. Đây là một độ đo cộng tính hữu hạn. Với $s \in S$, số phần tử của $sA \cap F^{-1}$ là $|A \cap s^{-1}F^{-1}|$, và
$$ |A \cap s^{-1}F^{-1}| - |A \cap F^{-1}| \leq |s^{-1}F^{-1} \setminus F^{-1}| = |Fs \setminus F| \leq |\partial F| . $$
Vậy $\mu_n(sA) - \mu_n(A) \leq \frac1n$ với mọi $s \in S$ và $A \subseteq G$. Thay $s$ và $A$ bằng $s^{-1}$ và $sA$, ta được $|\mu_n(sA) - \mu_n(A)| \leq \frac1n$.

Một hàm từ tập mọi tập con của $G$ đến $[0, 1]$ là một điểm của một tích các đoạn thẳng. Tích này compact theo @thm:tych-tychonoff. Gọi $M_n$ là tập các độ đo cộng tính hữu hạn $\mu$ sao cho $|\mu(sA) - \mu(A)| \leq \frac1n$ với mọi $s$ và $A$. Tập này đóng, vì mỗi điều kiện của nó chỉ liên quan đến hữu hạn tọa độ. Các tập $M_n$ giảm dần, và $\mu_n \in M_n$. Vậy giao của chúng khác rỗng. Mỗi $\mu$ trong giao thỏa mãn $\mu(sA) = \mu(A)$ với $s \in S$, và do đó với mọi phần tử của $G$.

*Từ một độ đo đến các hàm.* Cho $\mu$ là một độ đo bất biến. Gọi $P$ là tập các hàm $p \geq 0$ trên $G$ có giá hữu hạn và $\sum p(x) = 1$. Với $p \in P$ và $s \in S$, đặt $(s \cdot p)(x) = p(s^{-1}x)$. Ta khẳng định: với mỗi $\epsilon > 0$ có $p \in P$ với
$$ \sum_{s \in S} \| s \cdot p - p \|_1 < \epsilon . $$ {#eq:amen-reiter}
Nếu $G$ hữu hạn, lấy một hàm hằng. Cho $G$ vô hạn, khi đó $G$ đếm được, và gọi $E$ là không gian các họ $(u_s)_{s \in S}$ trong $\ell^1(G)$ với chuẩn $\sum_s \|u_s\|_1$. Các điểm $(s \cdot p - p)_{s \in S}$ với $p \in P$ tạo thành một tập lồi $D$ trong $E$. Bao đóng của nó cũng lồi. Giả sử $0$ không thuộc bao đóng của $D$. Theo @cor:hahn-closed-convex, có một phiếm hàm tuyến tính liên tục $\varphi$ trên $E$ và $c > 0$ sao cho $\varphi(d) \geq c$ với mọi $d \in D$. Theo @thm:bop-dual-ell1, phiếm hàm này có dạng $\varphi(u) = \sum_s \sum_x f_s(x) u_s(x)$ với các hàm bị chặn $f_s$. Bây giờ lấy $p$ là hàm bằng $1$ tại $y$ và bằng $0$ tại các điểm khác. Khi đó $s \cdot p$ bằng $1$ tại $sy$, nên
$$ \sum_{s \in S} \big( f_s(sy) - f_s(y) \big) \geq c \qquad \text{với mọi } y \in G . $$
Lấy tích phân theo $y$ đối với $\mu$. Theo @lem:amen-integral, vế trái trở thành $0$, còn vế phải vẫn là $c$. Đây là một mâu thuẫn. Vậy $0$ thuộc bao đóng của $D$, và đó là điều đã khẳng định.

*Từ các hàm đến các tập.* Cho $p$ như trong @eq:amen-reiter. Với $t > 0$, đặt $F_t = \{ x : p(x) > t \}$. Với các số $u, v \geq 0$, độ dài của tập các $t > 0$ nhỏ hơn đúng một trong hai số này là $|u - v|$. Do đó
$$ \sum_{x} p(x) = \int_0^\infty |F_t| \, dt = 1 , \qquad \| s \cdot p - p \|_1 = \int_0^\infty |sF_t \mathbin{\triangle} F_t| \, dt . $$
Theo @eq:amen-reiter, tích phân của $\epsilon |F_t| - \sum_s |sF_t \mathbin{\triangle} F_t|$ là dương. Vậy có $t$ với $\sum_s |sF_t \mathbin{\triangle} F_t| < \epsilon |F_t|$, và tập $F_t$ này hữu hạn và khác rỗng. Đặt $F = F_t^{-1}$. Khi đó $|Fs \setminus F| = |s^{-1}F_t \setminus F_t|$. Tổng theo $s \in S$ là $|\partial F|$ theo @eq:amen-count, và $s^{-1}$ chạy qua $S$. Vậy $|\partial F| < \epsilon |F|$, và $h(G, S) = 0$.
:::

Ta chỉ dùng tính bất biến cho một tích phân, và định lý Hahn-Banach làm phần còn lại. Cả hai nửa đều không có tính xây dựng. Không ai có thể viết ra một độ đo bất biến trên $\mathbb{Z}$, nhưng ta có thể tính giá trị của nó trên mỗi tập tuần hoàn.

*Mọi nhóm.* Định nghĩa bằng độ đo không cần các phần tử sinh. Từ đây trở đi, ta gọi mỗi nhóm là *amenable* nếu nó có một độ đo cộng tính hữu hạn bất biến, kể cả khi nó không hữu hạn sinh. Với các nhóm hữu hạn sinh, đây là nghĩa cũ.

::: proposition prop:amen-local (Chỉ cần xét các nhóm con hữu hạn sinh)
Nếu mỗi nhóm con hữu hạn sinh của một nhóm $G$ là amenable, thì $G$ là amenable.
:::

::: proof
Với một tập hữu hạn $K \subseteq G$, gọi $M_K$ là tập các độ đo cộng tính hữu hạn $\mu$ trên $G$ sao cho $\mu(gA) = \mu(A)$ với mọi $g \in K$ và $A \subseteq G$. Tập này đóng trong tích compact của chứng minh trước. Nó khác rỗng: cho $\nu$ là một độ đo bất biến trên nhóm con $H$ sinh bởi $K$, và đặt $\mu(A) = \nu(A \cap H)$. Với $g \in H$ ta có $gA \cap H = g(A \cap H)$, nên $\mu \in M_K$. Hữu hạn tập $M_{K_1}, \dots, M_{K_r}$ có một điểm chung, vì $M_K$ với $K = K_1 \cup \dots \cup K_r$ nằm trong tất cả các tập đó. Theo tính compact, tất cả các $M_K$ có một điểm chung, và đó là một độ đo bất biến trên $G$.
:::

::: check chk:amen-measures
1. Tập các bội của $3$ trong $\mathbb{Z}$ có độ đo bằng bao nhiêu? Tập các số dương cùng với tập các số âm có độ đo bằng bao nhiêu?
2. Một nhóm hữu hạn có bao nhiêu độ đo cộng tính hữu hạn bất biến?
3. Chứng minh của @thm:amen-measure sai ở chỗ nào với $F_2$, nếu ta bắt đầu từ các hình cầu $B(n)$?
:::
