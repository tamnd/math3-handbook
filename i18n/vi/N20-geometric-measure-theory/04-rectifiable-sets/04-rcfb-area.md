---
title: "Diện tích và đối diện tích trên các tập khả trường"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/04-rcfb-area.md
source_hash: "6177c97a"
translator: agent
reviewed_by: ""
---

Các mục 3.3 và 3.6 lấy tích phân trên các tập con của $\mathbb{R}^m$. Bây giờ miền xác định là một tập khả trường. Trên một mặt, đạo hàm chỉ có nghĩa theo các hướng của mặt phẳng tiếp xúc, và ở đây như vậy cũng là đủ.

## Đạo hàm tiếp tuyến

Cho $E \subset \mathbb{R}^n$ là $m$-khả trường có độ đo hữu hạn trên các tập compact, và cho $f \colon \mathbb{R}^n \to \mathbb{R}^k$ là Lipschitz. Một ánh xạ Lipschitz chỉ được cho trên $E$ thì mở rộng được ra $\mathbb{R}^n$ theo @thm:lipf-kirszbraun.

::: lemma lem:rcfb-tangential (Đạo hàm tiếp tuyến)
Tại $\mathcal{H}^m$-hầu hết mọi $x \in E$, thu hẹp của $f$ lên mặt phẳng affine $x + T_xE$ khả vi tại $x$. Nếu $g = g_i$ là một ánh xạ đồ thị của @lem:rcfb-pieces thì đạo hàm của thu hẹp này thỏa mãn
$$ D(f \circ g)(u) = d^E f(g(u)) \circ Dg(u) \qquad \text{với hầu hết mọi } u \in g^{-1}(E) . $$ {#eq:rcfb-chain}
Hai ánh xạ Lipschitz bằng nhau trên $E$ có cùng đạo hàm này tại hầu hết mọi $x \in E$.
:::

Ở đây $d^E f(x) \colon T_xE \to \mathbb{R}^k$ ký hiệu đạo hàm nói trên, gọi là *đạo hàm tiếp tuyến* của $f$ tại $x$. Jacobi $J^E f(x) = J_{d^E f(x)}$ của nó là Jacobi của @def:arco-jacobian, được tính với một cơ sở trực chuẩn của $T_xE$.

::: proof
Gọi $G$ là đồ thị và $g$ là ánh xạ đồ thị của nó. Ánh xạ $f \circ g$ là Lipschitz, nên nó khả vi tại hầu hết mọi $u$ theo @thm:lipf-rademacher. Ánh xạ $g$ biến các tập có độ đo không thành các tập có độ đo không. Ánh xạ ngược của nó có hằng số Lipschitz $1$, nên cũng biến các tập có độ đo không thành các tập có độ đo không. Vậy tại hầu hết mọi $x = g(u) \in E \cap G$, đạo hàm này tồn tại và $T_xE = T_xG$. Với $w \in \mathbb{R}^m$, đặt $v = Dg(u)w \in T_xG$. Vì $g(u + w) = x + v + o(|w|)$ và $f$ là Lipschitz, ta có
$$ f(x + v) = f(g(u + w)) + o(|w|) = f(x) + D(f \circ g)(u) w + o(|w|) . $$
Các chuẩn của $v$ và $w$ so sánh được với nhau. Vậy $f$ khả vi tại $x$ dọc theo $x + T_xG$, với @eq:rcfb-chain. Để chứng minh khẳng định cuối, gọi $h$ là hiệu của hai ánh xạ. Khi đó $h \circ g = 0$ trên $g^{-1}(E)$, và $D(h \circ g) = 0$ tại hầu hết mọi điểm của tập này (@exr:lipf-level).
:::

Đạo hàm đầy đủ của $f$ có thể không tồn tại ở bất kỳ điểm nào của $E$. Chẳng hạn, lấy hàm $|x_2|$ trên trục $x_2 = 0$. Đạo hàm tiếp tuyến không nhìn thấy điểm góc của hàm này.

::: theorem thm:rcfb-area (Công thức diện tích trên các tập khả trường)
Cho $E \subset \mathbb{R}^n$ là $m$-khả trường có độ đo hữu hạn trên các tập compact, cho $f \colon \mathbb{R}^n \to \mathbb{R}^N$ là Lipschitz với $N \ge m$, và cho $h \ge 0$ là một hàm đo được trên $E$. Khi đó
$$ \int_E h \, J^E f \, d\mathcal{H}^m = \int_{\mathbb{R}^N} \sum_{x \in E, \, f(x) = y} h(x) \, d\mathcal{H}^m(y) . $$ {#eq:rcfb-area}
Với $h = 1$, hàm dưới dấu tích phân ở vế phải là số điểm của $E$ mà $f$ biến thành $y$.
:::

::: proof
Lấy các mảnh $K_i$ của @lem:rcfb-pieces với $\varepsilon = 1$, và đặt $A_i = g_i^{-1}(K_i)$. Một tập có độ đo không $Z \subset E$ không thêm gì vào vế trái. Nó cũng không thêm gì vào vế phải, vì $f(Z)$ là một tập có độ đo không. Vậy chỉ cần chứng minh công thức cho mỗi $K_i$ rồi cộng lại. Ta viết $g$, $A$, $K$ thay cho $g_i$, $A_i$, $K_i$. Theo @thm:lipf-kirszbraun, ta mở rộng $g$ thành một ánh xạ Lipschitz trên $\mathbb{R}^m$, và điều này không thay đổi gì ở gần $A$.

Các ánh xạ tuyến tính trong @eq:rcfb-chain có các Jacobi $J(f \circ g)(u) = J^E f(g(u)) \, Jg(u)$, vì $Dg(u)$ là một đẳng cấu lên $T_xE$. Ánh xạ $g$ là đơn ánh. Áp dụng @cor:arco-change, trước hết cho $g$ rồi cho $f \circ g$, ta được
$$ \int_K h \, J^E f \, d\mathcal{H}^m = \int_A h(g(u)) \, J(f \circ g)(u) \, du = \int_{\mathbb{R}^N} \sum_{u \in A, \, f(g(u)) = y} h(g(u)) \, d\mathcal{H}^m(y) . $$
Tổng cuối chạy trên các điểm $x = g(u) \in K$ với $f(x) = y$.
:::

::: example ex:rcfb-shadow (Bóng của một tập khả trường)
Cho $E \subset \mathbb{R}^2$ là $1$-khả trường với $0 < \mathcal{H}^1(E) < \infty$, và đặt $p_\theta(x) = x \cdot (\cos \theta, \sin \theta)$. Nếu $T_xE$ có góc $\alpha(x)$ thì $J^E p_\theta(x) = |\cos(\theta - \alpha(x))|$. Nếu hình chiếu $p_\theta(E)$ là một tập có độ đo không thì vế phải của @eq:rcfb-area bằng $0$. Vậy $T_xE$ vuông góc với hướng $\theta$ tại hầu hết mọi $x \in E$. Điều này không thể đúng với hai hướng khác nhau. Vậy $p_\theta(E)$ có độ dài dương với mọi $\theta \in [0, \pi)$, trừ không quá một ngoại lệ.
:::

## Các lát cắt

::: theorem thm:rcfb-coarea (Công thức đối diện tích trên các tập khả trường)
Cho $E \subset \mathbb{R}^n$ là $m$-khả trường có độ đo hữu hạn trên các tập compact, cho $1 \le k \le m$, và cho $f \colon \mathbb{R}^n \to \mathbb{R}^k$ là Lipschitz. Khi đó với mọi hàm đo được $h \ge 0$ trên $E$ ta có
$$ \int_E h \, J^E f \, d\mathcal{H}^m = \int_{\mathbb{R}^k} \Big( \int_{E \cap f^{-1}(y)} h \, d\mathcal{H}^{m-k} \Big) dy . $$ {#eq:rcfb-coarea}
Cho $k < m$. Khi đó với hầu hết mọi $y \in \mathbb{R}^k$, lát cắt $E_y = E \cap f^{-1}(y)$ là $(m - k)$-khả trường có độ đo hữu hạn trên các tập compact, và $T_xE_y = \ker d^E f(x)$ tại $\mathcal{H}^{m-k}$-hầu hết mọi $x \in E_y$.
:::

::: proof
*Các tập có độ đo không.* Nếu $\mathcal{H}^m(Z) = 0$ thì $\mathcal{H}^{m-k}(Z \cap f^{-1}(y)) = 0$ với hầu hết mọi $y$, theo bất đẳng thức Eilenberg (@thm:arco-eilenberg).

*Công thức với $h = 1$.* Cố định $\varepsilon > 0$ và lấy các mảnh của @lem:rcfb-pieces. Đặt $A_i = g_i^{-1}(K_i)$. Như trước, ta mở rộng $g_i$ thành một ánh xạ Lipschitz trên $\mathbb{R}^m$ mà không thay đổi gì ở gần $A_i$. Đặt $\Phi_i = f \circ g_i$ và
$$ a_\varepsilon(y) = \sum_i \mathcal{H}^{m-k} \big( A_i \cap \Phi_i^{-1}(y) \big) , \qquad b(y) = \mathcal{H}^{m-k} \big( E \cap f^{-1}(y) \big) . $$
Công thức đối diện tích (@thm:arco-coarea) nói rằng $a_\varepsilon$ đo được với $\int a_\varepsilon \, dy = \sum_i \int_{A_i} J\Phi_i \, du$. Đặt $q = \sqrt{1 + \varepsilon^2}$. Ta so sánh sai khác các lũy thừa của $q$.

- Theo @eq:rcfb-graph-map và @prop:haus-lipschitz, ta có $a_\varepsilon \le b \le q^{m-k} a_\varepsilon$ tại hầu hết mọi $y$.
- Đặt $L = d^E f(x)$ và $S = Dg_i(u)$ với $x = g_i(u)$. Khi đó $J_{LS}^2 = \det(L S S^{\mathsf T} L^{\mathsf T})$. Các giá trị riêng của $S S^{\mathsf T}$ trên $T_xE$ nằm giữa $1$ và $q^2$. Vậy $J_L \le J_{LS} \le q^k J_L$.
- Tương tự $1 \le Jg_i \le q^m$. Vậy $\mathcal{H}^m \llcorner K_i$ và ảnh của độ đo Lebesgue trên $A_i$ qua $g_i$ sai khác nhau không quá nhân tử $q^m$.

Gộp lại, $\int a_\varepsilon \, dy$ nằm giữa $q^{-m} \int_E J^E f \, d\mathcal{H}^m$ và $q^k \int_E J^E f \, d\mathcal{H}^m$. Cho $\varepsilon = \frac1j \to 0$. Dòng thứ nhất chứng tỏ rằng $b$ là giới hạn hầu khắp nơi của các hàm đo được, nên $b$ đo được. Nó cũng cho $\int b \, dy = \int_E J^E f \, d\mathcal{H}^m$.

*Hàm $h$ tổng quát.* Áp dụng điều trên cho các tập con đo được của $E$, vốn có cùng các mặt phẳng tiếp xúc theo @cor:rcfb-locality. Đây là trường hợp của một hàm chỉ thị. Các tổng và các giới hạn tăng cho mọi $h \ge 0$.

*Các lát cắt.* Cho $k < m$. Công thức cho $E \cap B(0, R)$, $R = 1, 2, \dots$, có vế trái hữu hạn. Vậy với hầu hết mọi $y$, lát cắt có độ đo hữu hạn trên các tập compact.

Tập $E \setminus \bigcup_i K_i$ là một tập có độ đo không, và hầu hết mọi lát cắt của nó cũng vậy. Vậy ta cố định $i$ và viết $g$, $A$, $K$ và $U$ thay cho $g_i$, $A_i$, $K_i$ và $U_i$. Cho $\Phi \colon \mathbb{R}^m \to \mathbb{R}^k$ là một ánh xạ Lipschitz với $\Phi = f \circ g$ trên $U$ (@thm:lipf-kirszbraun). Theo @thm:lipf-lusin, có các ánh xạ $\Phi_j$ lớp $C^1$ sao cho hầu hết mọi điểm của $\mathbb{R}^m$ nằm trong một trong các tập $\{\Phi = \Phi_j, \, D\Phi = D\Phi_j\}$. Ta bỏ ra ba tập con của $A$:

- tập có độ đo không gồm các điểm còn lại;
- tập có độ đo không mà ở đó @eq:rcfb-chain không đúng;
- tập $Z = A \cap \{J\Phi = 0\}$.

Hầu hết mọi lát cắt của các tập có độ đo không là các tập có độ đo không, theo @thm:arco-eilenberg. Điều này cũng đúng với $Z$, vì $\int \mathcal{H}^{m-k}(Z \cap \Phi^{-1}(y)) \, dy = \int_Z J\Phi \, du = 0$. Mọi điểm khác của $A \cap \Phi^{-1}(y)$ nằm trong một trong các tập
$$ N_j = \{ u \in U : \Phi_j(u) = y, \ J\Phi_j(u) \ne 0 \} . $$
Theo định lý hàm ẩn (@thm:bder-implicit-function), $N_j$ là một đa tạp con lớp $C^1$ có số chiều $m - k$, với không gian tiếp xúc $\ker D\Phi_j(u)$. Ánh xạ $g$ thuộc lớp $C^1$, $Dg(u)$ là đơn ánh, và $g^{-1}$ là Lipschitz. Vậy $g(N_j)$ cũng là một đa tạp con lớp $C^1$, và không gian tiếp xúc của nó tại $x = g(u)$ là $Dg(u) \ker D\Phi_j(u)$. Ánh xạ $g$ biến các tập có độ đo $m - k$ chiều bằng không thành các tập như vậy. Vậy với hầu hết mọi $y$, các tập $g(N_j)$ phủ hầu hết $K \cap f^{-1}(y)$. Theo @thm:rcfb-c1, lát cắt là khả trường.

*Các mặt phẳng tiếp xúc của các lát cắt.* Cho $u$ là một trong các điểm mà ta không bỏ ra, với $D\Phi(u) = D\Phi_j(u)$. Theo @eq:rcfb-chain, ta có $D\Phi(u) = d^E f(x) \circ Dg(u)$, và $Dg(u)$ là một đẳng cấu lên $T_xE$. Vậy $Dg(u) \ker D\Phi(u) = \ker d^E f(x)$. Đây là không gian tiếp xúc của $g(N_j)$ tại $x$. Theo phần 2 của @thm:rcfb-tangent, nó là mặt phẳng tiếp xúc xấp xỉ của lát cắt tại hầu hết mọi điểm như vậy.
:::

Với $k = m$, các lát cắt là hữu hạn trong mỗi tập compact với hầu hết mọi $y$, và định lý khớp với công thức diện tích. Trong @fig:rcfb-coarea, một mặt bị cắt bởi các mức của một hàm.

::: example ex:rcfb-sphere-height (Mặt cầu và độ cao của nó)
Cho $E \subset \mathbb{R}^3$ là mặt cầu đơn vị và $f(x) = x_3$. Đạo hàm tiếp tuyến được cho bởi hình chiếu của $e_3$ lên mặt phẳng tiếp xúc, nên $J^E f(x) = \sqrt{1 - x_3^2}$. Lát cắt ở độ cao $t$ là một đường tròn có độ dài $2\pi \sqrt{1 - t^2}$. Định lý cho
$$ \int_E \sqrt{1 - x_3^2} \, d\mathcal{H}^2 = \int_{-1}^1 2\pi \sqrt{1 - t^2} \, dt = \pi^2 . $$
Với $h = (1 - x_3^2)^{-1/2}$, vế trái trở thành diện tích của mặt cầu, và vế phải là $\int_{-1}^1 2\pi \, dt = 4\pi$. Đây là định lý của Archimedes về diện tích các đới cầu.
:::

::: figure fig:rcfb-coarea {fig=n20-rcfb-coarea width=0.9}
(a) Một mặt với các mức của độ cao của nó. (b) Độ dài của mức ở độ cao $t$ với mặt cầu đơn vị. Diện tích dưới đường cong này là tích phân của $J^E f$ trên mặt cầu, bằng $\pi^2$.
:::

## Các tập trong một tập mở

Các chương sau làm việc trong một tập mở $\Omega \subset \mathbb{R}^n$. Cho $E \subset \Omega$ là $m$-khả trường có độ đo hữu hạn trên mỗi tập con compact của $\Omega$. Cho $f$ là một ánh xạ trên $\Omega$, là Lipschitz trên mỗi tập con compact của $\Omega$. Khi đó @thm:rcfb-tangent, @lem:rcfb-tangential, @thm:rcfb-area và @thm:rcfb-coarea đúng với $E$ và $f$, trong đó các lát cắt có độ đo hữu hạn trên các tập con compact của $\Omega$.

Thật vậy, $\Omega$ là hợp của một số đếm được các hình cầu mở $B_1, B_2, \dots$ có bao đóng nằm trong $\Omega$. Tập $E \cap B_j$ có độ đo hữu hạn, và theo @thm:lipf-kirszbraun có một ánh xạ Lipschitz $f_j$ trên $\mathbb{R}^n$ với $f_j = f$ trên $B_j$. Với $x \in B_j$, mặt phẳng tiếp xúc của $E$ tại $x$ và đạo hàm tiếp tuyến chỉ phụ thuộc vào $E \cap B_j$ và $f_j$. Vậy hai kết quả đầu đúng trong mỗi hình cầu. Với các công thức, ta dùng các phần rời nhau $E \cap B_j \setminus (B_1 \cup \dots \cup B_{j-1})$, vốn có cùng các mặt phẳng tiếp xúc theo @cor:rcfb-locality, rồi cộng lại. Lát cắt trong $B_j$ là một lát cắt của $E \cap B_j$ theo $f_j$. Một tập con compact của $\Omega$ nằm trong hữu hạn hình cầu.

Tương tự, @thm:rcfb-measure ở mục tiếp theo đúng với một độ đo Radon $\mu$ trên $\Omega$. Ta áp dụng nó cho các độ đo $\mu \llcorner B_j$, và lấy $E$ là hợp của các tập mà nó cho, mỗi tập được cắt với $B_j$. Trên các phần chung, các hàm bằng nhau hầu khắp nơi, vì chúng đều bằng $\Theta^m(\mu, x)$.

::: check chk:rcfb-area
1. Cho $E$ là một đoạn thẳng trong mặt phẳng có góc $\alpha$ và $f(x, y) = x$. Jacobi $J^E f$ bằng bao nhiêu?
2. Trong @ex:rcfb-sphere-height, tại những điểm nào ta có $J^E f = 0$?
3. Vì sao chứng minh của công thức đối diện tích cần $\varepsilon \to 0$, còn chứng minh của công thức diện tích thì không?
:::
