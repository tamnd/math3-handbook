---
title: "Liên hệ: công thức tích Trotter"
source: content/P6-stochastic-calculus/12-feynman-kac/09-fkac-link-semigroups.md
source_hash: "f4eb2a69"
translator: agent
reviewed_by: ""
---

Mục này xem công thức Feynman-Kac như một công thức tích cho các nửa nhóm của N12. Không có phần nào phía sau phụ thuộc vào mục này.

## Tích của hai nửa nhóm {#sec:fkac-trotter link=N12}

Phương trình $\partial_t u = \frac12 \Delta u - V u$ có hai phần. Phần nhiệt cho nửa nhóm $P_h f(x) = \mathbb{E} f(x + B_h)$, tức là toán tử $e^{h \Delta / 2}$, và phần thế cho $M_h f = e^{-h V} f$. Chạy mỗi phần trong thời gian $h = t/n$, phần này sau phần kia, $n$ lần. Với $V$ liên tục và bị chặn, giới hạn là nghiệm của toàn bộ phương trình.

::: proposition prop:fkac-product (Công thức tích cho một thế bị chặn)
Giả sử $V$ bị chặn và liên tục trên $\mathbb{R}^d$, $f$ là hàm Borel bị chặn, $t > 0$ và $h = t/n$. Khi đó
$$ \begin{aligned} &(P_h M_h)^n f(x) \\ &\qquad = \mathbb{E} \, \exp\Big( -h \sum_{k = 1}^n V(x + B_{kh}) \Big) \, f(x + B_t) , \end{aligned} $$ {#eq:fkac-trotter}
và khi $n \to \infty$, biểu thức này dần tới $u(t, x) = \mathbb{E} \big[ \exp \big( -\int_0^t V(x + B_s) \, ds \big) f(x + B_t) \big]$ với mọi $x$. Nếu $V$ liên tục đều thì sự hội tụ là đều theo $x$.
:::

::: proof
*Trung bình.* Với $n = 1$, đây chính là định nghĩa. Nếu @eq:fkac-trotter đúng với $n - 1$, và $g(y)$ là vế phải của nó khi điểm xuất phát là $y$, thì $(P_h M_h)^n f(x) = \mathbb{E}[e^{-h V(x + B_h)} g(x + B_h)]$. Vì $B'_s = B_{h + s} - B_h$ là một chuyển động Brown độc lập với $B_h$ (@prop:brown-increments), định lý Fubini (@thm:fub-fubini) cho @eq:fkac-trotter với $n$, do $x + B_h + B'_{kh} = x + B_{(k + 1) h}$.

*Giới hạn.* Cả hai số mũ đều không nhỏ hơn $-t \lVert V \rVert$, và $\lvert e^{-\alpha} - e^{-\beta} \rvert \le e^{t \lVert V \rVert} \lvert \alpha - \beta \rvert$ với các $\alpha$ và $\beta$ như vậy. Với $v_s = V(x + B_s)$, hiệu của hai số mũ thỏa mãn
$$ \begin{aligned} &\Big\lvert h \sum_{k = 1}^n v_{kh} - \int_0^t v_s \, ds \Big\rvert \\ &\qquad \le \sum_{k = 1}^n \int_{(k - 1) h}^{kh} \lvert v_{kh} - v_s \rvert \, ds . \end{aligned} $$
Với mỗi quỹ đạo, $s \mapsto v_s$ liên tục đều trên $[0, t]$, nên vế phải dần tới $0$, và định lý hội tụ bị trội (@thm:mct-dominated) cho giới hạn với mỗi $x$. Nếu $V$ liên tục đều với môđun liên tục $\omega$, đặt $\rho_h = \sup \{ \lvert B_s - B_r \rvert : r, s \le t, \ \lvert s - r \rvert \le h \}$. Vế phải ở trên không vượt quá $t \, \omega(\rho_h)$, nên
$$ \begin{aligned} &\lvert (P_h M_h)^n f(x) - u(t, x) \rvert \\ &\qquad \le \lVert f \rVert \, e^{t \lVert V \rVert} \, t \, \mathbb{E} \, \omega(\rho_h) \end{aligned} $$
với mọi $x$, và $\mathbb{E} \, \omega(\rho_h) \to 0$ theo định lý hội tụ bị trội, vì $\omega \le 2 \lVert V \rVert$.
:::

Với $V$ và $f$ thuộc $C^2_b$, $u$ là nghiệm của $\partial_t u = \frac12 \Delta u - V u$ (@thm:fkac-existence), nên @prop:fkac-product viết nghiệm thành giới hạn của $(e^{t \Delta/(2n)} e^{-t V/n})^n f$, một công thức tích kiểu Trotter. @thm:ston-trotter là dạng của nó cho các nhóm unita: với $A$ và $B$ tự liên hợp sao cho $A + B$ tự liên hợp trên $D(A) \cap D(B)$, ta có $(e^{itA/n} e^{itB/n})^n x \to e^{it(A + B)} x$. Sau định lý đó, N12 phát biểu dạng của Kato: với $A, B \ge 0$ có tổng dạng (form sum) $A \dotplus B$ xác định trù mật, ta có $(e^{-tA/n} e^{-tB/n})^n \to e^{-t(A \dotplus B)}$ theo nghĩa mạnh [@kato1978]. Với $A = -\frac12 \Delta$ và $B = V \ge 0$, kết quả này bao gồm cả các thế không bị chặn. Trotter chứng minh công thức tích cho các nửa nhóm co (contraction semigroups) trên một không gian Banach khi bao đóng của $A + B$ sinh ra một nửa nhóm như vậy [@trotter1959]. Ta không dùng kết quả nào trong hai kết quả này.

Năm 1948, Feynman tìm ra cùng tích này cho phương trình Schrödinger, tức là phương trình truyền nhiệt với thời gian $t$ được thay bằng $it$ [@feynman1948]. Phương trình Schrödinger $i \, \partial_t \psi = H \psi$, với $H = -\frac12 \Delta + V$ tự liên hợp khi $V$ là hàm thực bị chặn, có nghiệm $e^{-itH} \psi$, và @thm:ston-trotter viết nghiệm này thành giới hạn của $(e^{it\Delta/(2n)} e^{-itV/n})^n$. Feynman viết mỗi tích thành một tích phân theo các vị trí tại các thời điểm $kt/n$ với trọng số $e^{i S}$, trong đó $S$ là một tổng xấp xỉ tác dụng (action) cổ điển. Năm 1960, Cameron chứng minh rằng các trọng số này không đến từ một độ đo phức có biến phân bị chặn trên các quỹ đạo [@cameron1960]. Khi $it$ được thay trở lại bằng thời gian thực $t$, chúng trở thành các trọng số Gauss của chuyển động Brown, và giới hạn là một trung bình trên các quỹ đạo.
