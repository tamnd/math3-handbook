---
title: "Mở rộng Friedrichs"
source: content/N12-spectral-theory/06-quadratic-forms/04-qfrm-friedrichs.md
source_hash: "ff993e0e"
translator: agent
reviewed_by: ""
---

Một toán tử đối xứng $S \ge m$ cho dạng $q_S$ trên $D(S)$. Định lý biểu diễn biến bao đóng của dạng này thành một mở rộng tự liên hợp của $S$, mà không cần tính các chỉ số khuyết.

::: theorem thm:qfrm-friedrichs (Mở rộng Friedrichs)
Cho $S$ là một toán tử đối xứng có miền xác định trù mật với $S \ge m$. Khi đó:

1. Dạng $q_S$ đóng hóa được. Gọi $\bar q_S$ là bao đóng của nó và $A_F$ là toán tử của $\bar q_S$.
2. Toán tử $A_F$ là một mở rộng tự liên hợp của $S$, và $\inf \sigma(A_F) = \inf \{ \langle u, S u \rangle : u \in D(S), \ \lVert u \rVert = 1 \}$.
3. Toán tử $A_F$ là thu hẹp của $S^*$ trên $D(S^*) \cap Q(\bar q_S)$.
4. Toán tử $A_F$ là mở rộng tự liên hợp duy nhất của $S$ có miền xác định chứa trong $Q(\bar q_S)$.
:::

Toán tử $A_F$ là **mở rộng Friedrichs** của $S$.

::: proof
Như trong định lý biểu diễn, ta có thể giả sử $m = 1$, nên $\lVert u \rVert_q^2 = q_S(u)$.

*Phần 1.* Ta kiểm tra @eq:qfrm-closable. Cho $u_n \in D(S)$ với $\lVert u_n \rVert \to 0$ và $q_S(u_n - u_k) \to 0$. Dãy này là Cauchy theo chuẩn của dạng, nên $q_S(u_n) \le C$. Vì $S$ đối xứng,
$$ q_S(u_n) = q_S(u_n, u_n - u_k) + \langle S u_n, u_k \rangle . $$
Cho $\varepsilon > 0$, chọn $N$ sao cho $q_S(u_n - u_k) \le \varepsilon^2$ với mọi $n, k \ge N$. Theo bất đẳng thức Cauchy-Schwarz cho dạng dương $q_S$, số hạng thứ nhất không quá $C^{1/2} \varepsilon$. Với một $n \ge N$ cố định, số hạng thứ hai dần tới $0$ khi $k \to \infty$. Vậy $q_S(u_n) \le C^{1/2} \varepsilon$ với $n \ge N$, và $q_S(u_n) \to 0$.

*Phần 2.* Cho $v \in D(S)$. Đẳng thức $\bar q_S(u, v) = \langle u, S v \rangle$ đúng với $u \in D(S)$, và do tính liên tục theo chuẩn của dạng, nó đúng với mọi $u \in Q(\bar q_S)$. Theo phần 4 của @thm:qfrm-representation, $v \in D(A_F)$ và $A_F v = S v$. Cận dưới suy ra từ phần 1 của @thm:qfrm-representation, vì $D(S)$ là một lõi của dạng.

*Phần 3.* Cho $v \in D(A_F)$ và $u \in D(S)$. Theo phần 2, $\langle S u, v \rangle = \overline{\bar q_S(v, u)} = \bar q_S(u, v) = \langle u, A_F v \rangle$, nên $v \in D(S^*)$ và $S^* v = A_F v$. Ngược lại, cho $v \in D(S^*) \cap Q(\bar q_S)$. Với $u \in D(S)$, $\bar q_S(u, v) = \overline{\bar q_S(v, u)} = \overline{\langle v, S u \rangle} = \langle u, S^* v \rangle$, và theo tính liên tục điều này đúng với mọi $u \in Q(\bar q_S)$. Phần 4 của @thm:qfrm-representation cho $v \in D(A_F)$.

*Phần 4.* Nếu $B$ là một mở rộng tự liên hợp của $S$ với $D(B) \subset Q(\bar q_S)$, thì $B = B^* \subset S^*$, nên $B \subset A_F$ theo phần 3, và $B = A_F$ theo @prop:sadj-maximal.
:::

Mọi mở rộng tự liên hợp $B$ của $S$ có $\inf \sigma(B) \le \inf \sigma(A_F)$ theo @eq:qfrm-bottom, vì $D(S) \subset D(B)$. Vậy mở rộng Friedrichs có cận dưới lớn nhất trong tất cả các mở rộng đó (@fig:qfrm-friedrichs).

::: example ex:qfrm-friedrichs-interval (Mở rộng Friedrichs trên một khoảng)
Cho $S = -\frac{d^2}{dx^2}$ trên $C_c^\infty(0, 1)$ trong $L^2(0, 1)$. Tích phân từng phần cho $q_S(u) = \int_0^1 |u'|^2 \, dx$, nên $S \ge 0$, và chuẩn của dạng với $m = 0$ là chuẩn của $H^1(0, 1)$. Bao đóng của $C_c^\infty(0, 1)$ theo chuẩn này là $H_0^1(0, 1)$, tập các $u \in H^1(0, 1)$ với $u(0) = u(1) = 0$, theo @exr:ubd-closure-cc. Vậy
$$ Q(\bar q_S) = H_0^1(0, 1) , \qquad \bar q_S(u) = \int_0^1 |u'|^2 \, dx . $$
Theo @sec:sadj-extensions, $S^*$ là $-\frac{d^2}{dx^2}$ trên $H^2(0, 1)$. Phần 3 của định lý cho $D(A_F) = H^2(0, 1) \cap H_0^1(0, 1)$, nên $A_F$ là toán tử Dirichlet $A_D$ của @ex:sadj-dirichlet, và $\inf \sigma(A_D) = \pi^2$ là cận dưới của $S$. Toán tử Neumann của @sec:sadj-extensions là một mở rộng khác, với hàm riêng $1 \notin H_0^1(0, 1)$ và cận dưới $0$.
:::

::: figure fig:qfrm-friedrichs {fig=n12-qfrm-friedrichs width=0.95}
Các trị riêng đầu tiên của năm mở rộng tự liên hợp của $S = -\frac{d^2}{dx^2}$ trên $C_c^\infty(0, 1)$, mỗi mở rộng một hàng. Chỉ toán tử Dirichlet giữ được cận dưới $\pi^2$ của $S$ (đường đứt nét). Mở rộng Krein của @sec:qfrm-extensions có $0$ hai lần.
:::

::: check chk:qfrm-friedrichs
1. Cho $S \ge m$ có bao đóng $\bar S$ tự liên hợp. Chứng minh rằng $A_F = \bar S$.
2. Chứng minh rằng toán tử Robin của @sec:sadj-extensions với $h > 0$ không phải là mở rộng Friedrichs của $S$ trong @ex:qfrm-friedrichs-interval, mà không tính các trị riêng của nó.
:::
