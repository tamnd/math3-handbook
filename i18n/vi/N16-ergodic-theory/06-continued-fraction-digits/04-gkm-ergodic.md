---
title: "Phép biến đổi này là ergodic"
source: content/N16-ergodic-theory/06-continued-fraction-digits/04-gkm-ergodic.md
source_hash: "fe8f7615"
translator: agent
reviewed_by: ""
---

Ánh xạ nhân đôi là ergodic vì $T^n$ kéo giãn đều mỗi khoảng nhị phân ra toàn bộ không gian. Các nhánh của $G^n$ không thẳng. Nhưng chúng chỉ cong một ít, và độ cong này không tăng theo $n$.

::: definition def:gkm-distortion (Độ méo bị chặn)
Cho $T$ là một ánh xạ của một khoảng, và cho $C \ge 1$. Các lần lặp của $T$ có **độ méo bị chặn** với hằng số $C$ nếu $\lvert (T^n)'(x) \rvert \le C \, \lvert (T^n)'(x') \rvert$ với mọi $x, x'$ trong phần trong của $J$. Điều này phải đúng, với cùng một hằng số, cho mỗi $n \ge 1$ và mỗi khoảng $J$ mà trên đó $T^n$ là một nhánh.
:::

::: lemma lem:gkm-distortion (Độ méo của phép biến đổi Gauss)
Cho $I = I(a_1, \dots, a_n)$ là một khoảng hạng $n \ge 1$, và cho $r = \frac{q_{n-1}}{q_n} \in [0, 1]$.

1. Trên $I$ đạo hàm của $G^n$ có giá trị tuyệt đối nằm giữa $q_n^2$ và $4 q_n^2$. Vậy các lần lặp của $G$ có độ méo bị chặn với hằng số $4$.
2. Lấy một điểm ngẫu nhiên của $I$ có phân phối đều. Khi đó $G^n x$ có mật độ
$$ h(t) = \frac{1 + r}{(1 + rt)^2} \qquad (0 < t < 1) , $$ {#eq:gkm-density}
và $\frac12 \le h \le 2$.
3. Với mỗi tập Borel $E \subseteq [0, 1)$, ta có
$$ \tfrac12 \, m(E) \, m(I) \le m(I \cap G^{-n}E) \le 2 \, m(E) \, m(I) . $$ {#eq:gkm-quasi}
:::

::: proof
1. Tại $x = \psi_w(t)$ đạo hàm của $G^n$ là $\psi_w'(t)^{-1}$, nên theo @eq:gkm-derivative giá trị tuyệt đối của nó là $(q_n + q_{n-1}t)^2$ với $0 < t < 1$.
2. Mật độ tại $t$ là $\frac{\lvert \psi_w'(t) \rvert}{m(I)} = \frac{q_n (q_n + q_{n-1})}{(q_n + q_{n-1} t)^2}$ theo @eq:gkm-length. Chia tử số và mẫu số cho $q_n^2$. Hàm $h$ không tăng theo $t$, nên $h \le h(0) = 1 + r \le 2$ và $h \ge h(1) = \frac{1}{1 + r} \ge \frac12$.
3. Số hạng ở giữa là $m(I) \int_E h \, dm$.
:::

Các cận trong phần 3 là như nhau với mọi khoảng của mọi hạng (@fig:gkm-distortion). Vậy các chữ số sau vị trí $n$ chỉ phụ thuộc yếu vào các chữ số đứng trước. Ta dùng điều này thay cho tính độc lập.

::: figure fig:gkm-distortion {fig=n16-gkm-distortion width=0.75}
Mật độ $h$ của $G^n x$ với một $x$ ngẫu nhiên trong một khoảng hạng $n$: với các từ $(1)$, $(1, 1)$, $(3)$ và $(7, 15, 1)$. Mọi mật độ nằm giữa hai đường nét đứt $\frac12$ và $2$.
:::

::: theorem thm:gkm-ergodic (Tính ergodic của phép biến đổi Gauss)
Hệ $([0, 1), \mu, G)$ là ergodic.
:::

::: proof
Cho $B$ là một tập Borel với $G^{-1}B = B$ và $\mu(B) > 0$. Khi đó $m(B) > 0$ theo @eq:gkm-compare. Với một khoảng $I$ hạng $n$ ta có $B = G^{-n}B$, và @eq:gkm-quasi cho $m(I \cap B) \ge \frac12 \, m(B) \, m(I)$. Theo @eq:gkm-open ta có thể cộng các bất đẳng thức như vậy và được $m(U \cap B) \ge \frac12 m(B) m(U)$ với mỗi tập mở $U \subseteq (0, 1)$.

Cho $C = (0, 1) \setminus B$ và $\varepsilon > 0$. Theo @thm:omeas-regularity có một tập mở $U$ với $C \subseteq U \subseteq (0, 1)$ và $m(U \setminus C) < \varepsilon$. Vì $U \cap B \subseteq U \setminus C$, ta được $\frac12 m(B) m(C) \le \frac12 m(B) m(U) \le m(U \cap B) < \varepsilon$. Điều này đúng với mỗi $\varepsilon$, nên $m(C) = 0$. Theo @eq:gkm-compare $\mu(C) = 0$ và $\mu(B) = 1$.
:::

Mục 6.6 chứng minh rằng hệ này thậm chí là hệ trộn (@cor:gkm-mixing).

::: corollary cor:gkm-unique (Chỉ có một mật độ bất biến)
Cho $\nu$ là một độ đo xác suất trên $[0, 1)$ với $\nu(G^{-1}E) = \nu(E)$ với mỗi tập Borel $E$, và giả sử $\nu$ có mật độ đối với $m$. Khi đó $\nu = \mu$.
:::

::: proof
Cho $E$ là một tập Borel. Theo @cor:bkh-time-space các trung bình $\frac1N \sum_{n < N} 1_E(G^n x)$ dần tới $\mu(E)$ bên ngoài một tập $Z$ với $m(Z) = 0$. Vì $\nu$ có mật độ, $\nu(Z) = 0$. Tích phân của mỗi trung bình đối với $\nu$ là $\nu(E)$, và các trung bình này nhiều nhất là $1$. Vậy $\nu(E) = \mu(E)$ theo định lý hội tụ bị trội (@thm:mct-dominated).
:::

Có những độ đo xác suất bất biến khác không có mật độ, chẳng hạn khối lượng điểm tại $[0; 1, 1, 1, \dots]$.

::: check chk:gkm-ergodic
1. Tìm $h$ với $w = (1)$ và kiểm tra rằng $\int_0^1 h \, dt = 1$.
2. Hãy nêu một cận dưới cho độ dài của $\{ x \in I(5, 5, 5) : a_4(x) = 1 \}$ từ @eq:gkm-quasi, không cần con số chính xác.
:::
