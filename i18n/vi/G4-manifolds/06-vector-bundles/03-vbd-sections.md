---
title: Lát cắt và khung
source: content/G4-manifolds/06-vector-bundles/03-vbd-sections.md
source_hash: "d62375f7"
translator: agent
reviewed_by: ""
---

Một trường vectơ trên $M$ chọn một vectơ tiếp xúc tại mỗi điểm (@def:vff-vector-field). Ý tưởng này áp dụng được cho mọi phân thớ.

::: definition def:vbd-section (Lát cắt)
Cho $\pi \colon E \to M$ là một phân thớ vectơ. Một **lát cắt của phân thớ** $E$ là một ánh xạ $s \colon M \to E$ với $\pi \circ s = \mathrm{id}_M$, tức là $s(p) \in E_p$ với mọi $p$. Nó là một lát cắt trơn khi $s$ trơn. Một lát cắt trên một tập mở $U$ là một lát cắt của phân thớ $\pi^{-1}(U) \to U$, gọi là một lát cắt địa phương. Các lát cắt trơn của $E$ tạo thành một không gian vectơ $\Gamma(E)$, với các phép toán trong từng thớ, và ta có thể nhân chúng với các hàm trơn: $(fs)(p) = f(p) s(p)$.
:::

Mỗi phân thớ có lát cắt không $p \mapsto 0_p$, phần tử không của $E_p$. Nó trơn, vì trong một tầm thường hóa địa phương nó có dạng $p \mapsto (p, \mathbf{0})$. Tổng quát, một tầm thường hóa địa phương $\Phi$ trên $U$ biến một lát cắt $s$ trên $U$ thành một ánh xạ $\sigma \colon U \to \mathbb{R}^k$ với $\Phi(s(p)) = (p, \sigma(p))$, và $s$ trơn đúng khi $\sigma$ trơn. Các lát cắt của $TM$ là các trường vectơ của Chương 5, và các lát cắt của $T^*M$ là các trường đối vectơ, mà Chương 8 gọi là các $1$-dạng.

::: definition def:vbd-frame (Khung địa phương)
Cho $E$ là một phân thớ hạng $k$. Một **khung địa phương** của $E$ trên một tập mở $U$ là một họ các lát cắt trơn $s_1, \dots, s_k$ trên $U$ sao cho $s_1(p), \dots, s_k(p)$ là một cơ sở của $E_p$ với mỗi $p \in U$. Nó là một khung toàn cục khi $U = M$.
:::

::: example ex:vbd-coordinate-frame (Khung tọa độ)
Một bản đồ $(U, (x^i))$ cho khung địa phương $\partial/\partial x^1, \dots, \partial/\partial x^n$ của $TM$ trên $U$ và khung địa phương $dx^1, \dots, dx^n$ của $T^*M$. Một tầm thường hóa địa phương $\Phi$ trên $U$ cho khung địa phương $s_i(p) = \Phi^{-1}(p, \mathbf{e}_i)$. Với các tầm thường hóa @eq:vbd-tangent-trivialization, đây lại là khung tọa độ.
:::

::: definition def:vbd-trivial (Phân thớ tầm thường)
Một phân thớ vectơ $E$ hạng $k$ trên $M$ là một **phân thớ tầm thường** nếu nó đẳng cấu với tích $M \times \mathbb{R}^k$, tức là nếu nó có một tầm thường hóa toàn cục. Ta viết $\varepsilon^k$ cho phân thớ tích $M \times \mathbb{R}^k$.
:::

Định lý tiếp theo biến câu hỏi về tính tầm thường thành một câu hỏi về lát cắt.

::: theorem thm:vbd-frame-trivial (Khung và tầm thường hóa)
Cho $E$ là một phân thớ vectơ hạng $k$ trên $M$, và $U \subseteq M$ là một tập mở. Với mỗi khung địa phương $s_1, \dots, s_k$ trên $U$, có đúng một tầm thường hóa địa phương $\Phi$ trên $U$ với $\Phi(s_i(p)) = (p, \mathbf{e}_i)$. Nói riêng, $E$ tầm thường khi và chỉ khi nó có một khung toàn cục.
:::

::: proof
Cho $F \colon U \times \mathbb{R}^k \to \pi^{-1}(U)$ là ánh xạ $F(p, c) = \sum_i c^i s_i(p)$. Nó tuyến tính trên mỗi thớ và là một song ánh, vì các $s_i(p)$ là một cơ sở của $E_p$. Nó trơn: trong một tầm thường hóa địa phương $\Psi$ trên một tập $V \subseteq U$, với $\Psi(s_i(p)) = (p, \sigma_i(p))$, nó có dạng $(p, c) \mapsto (p, S(p) c)$, trong đó $S(p)$ là ma trận có các cột $\sigma_i(p)$. Vậy $F$ là một đồng cấu phân thớ trên $U$, là đẳng cấu trên mỗi thớ, và theo @lem:vbd-fibrewise-iso nó là một đẳng cấu phân thớ. Nghịch đảo $\Phi = F^{-1}$ của nó là một tầm thường hóa địa phương với $\Phi(s_i(p)) = (p, \mathbf{e}_i)$, và điều kiện này xác định $\Phi$ trên mỗi thớ nhờ tính tuyến tính. Ngược lại, một tầm thường hóa toàn cục $\Phi$ cho khung toàn cục $\Phi^{-1}(p, \mathbf{e}_i)$ của @ex:vbd-coordinate-frame.
:::

Vậy một phân thớ đường thẳng là tầm thường đúng khi nó có một lát cắt trơn không có không điểm. Theo @ex:vbd-mobius-section, dải Möbius không có lát cắt như vậy, và như ta đã biết, nó không tầm thường.

## Đa tạp khả song

::: definition def:vbd-parallelizable (Đa tạp khả song)
Một đa tạp trơn $M$ là **khả song** nếu phân thớ tiếp xúc $TM$ của nó tầm thường, tức là nếu $TM$ có một khung toàn cục.
:::

Mọi tập mở của $\mathbb{R}^n$ đều khả song, với khung $\partial/\partial x^1, \dots, \partial/\partial x^n$. Đường tròn khả song với khung $\partial_\theta$ của @sec:vbd-pictures. Trên mặt xuyến tròn xoay @eq:smf-torus, các trường góc $\partial/\partial u$ và $\partial/\partial v$ trơn trên toàn bộ $T^2$, vì hai bản đồ góc sai khác nhau một phép tịnh tiến, và chúng là một cơ sở của mỗi mặt phẳng tiếp xúc. Vậy mặt xuyến khả song (@exr:vbd-tt2). Mặt cầu $S^3$ là ví dụ tiếp theo. Viết một điểm của $\mathbb{R}^4$ dưới dạng một quaternion $q = x_1 + x_2 i + x_3 j + x_4 k$, với $i^2 = j^2 = k^2 = ijk = -1$.

::: proposition prop:vbd-ts3-trivial (Mặt cầu S^3 khả song)
Với $q \in S^3$, đặt $X_1(q) = iq$, $X_2(q) = jq$ và $X_3(q) = kq$, là các tích quaternion. Trong tọa độ,
$$ X_1 = (-x_2, x_1, -x_4, x_3) , \quad X_2 = (-x_3, x_4, x_1, -x_2) , \quad X_3 = (-x_4, -x_3, x_2, x_1) . $$ {#eq:vbd-s3-frame}
Đây là các trường vectơ trơn trên $S^3$, và tại mỗi điểm $q$ chúng là một cơ sở trực chuẩn của $T_qS^3$. Vậy $TS^3$ tầm thường.
:::

::: proof
Nhân ra: $iq = x_1 i - x_2 + x_3 ij + x_4 ik = -x_2 + x_1 i - x_4 j + x_3 k$, vì $ij = k$ và $ik = -j$. Đây là $X_1$, và $X_2$ và $X_3$ thu được theo cùng cách. Các ánh xạ này tuyến tính, nên chúng trơn trên $\mathbb{R}^4$. Tích trong của $\mathbb{R}^4$ là $\langle a, b \rangle = \operatorname{Re}(a\bar{b})$, và $\lvert ab \rvert = \lvert a \rvert \lvert b \rvert$. Vậy $\lvert X_m(q) \rvert = 1$ với $q \in S^3$. Ngoài ra $\langle iq, q \rangle = \operatorname{Re}(i q \bar{q}) = \operatorname{Re}(i) = 0$, và $\langle iq, jq \rangle = \operatorname{Re}(i q \bar{q} \bar{j}) = \operatorname{Re}(-ij) = \operatorname{Re}(-k) = 0$. Các cặp còn lại tương tự. Vậy $q, X_1(q), X_2(q), X_3(q)$ trực chuẩn. Vì $T_qS^3 = q^\perp$ theo @thm:sie-regular-level-set, ba trường này tiếp xúc với $S^3$, và theo @prop:vff-restriction chúng là các trường vectơ trơn trên $S^3$. Chúng là một cơ sở của không gian $3$ chiều $T_qS^3$, và ta áp dụng được @thm:vbd-frame-trivial.
:::

Đây là các trường của @exr:vff-s3-frame. Trường $X_1$ là trường Hopf của @prop:vff-odd-spheres, tiếp xúc với các đường tròn của ánh xạ Hopf. @fig:vbd-ts3-frame vẽ khung dọc theo một đường tròn như vậy, sau một phép chiếu nổi từ $S^3$ vào $\mathbb{R}^3$.

::: figure fig:vbd-ts3-frame {fig=g4-vbd-ts3-frame width=0.8}
Khung $X_1, X_2, X_3$ của @prop:vbd-ts3-trivial tại tám điểm của một đường tròn Hopf của $S^3$, vẽ trong $\mathbb{R}^3$ bằng phép chiếu nổi từ $(0, 0, 0, 1)$. Các mũi tên của $X_1$ tiếp xúc với đường tròn. Dọc theo đường tròn, khung xoay, nhưng nó vẫn là một cơ sở tại mỗi điểm.
:::

Cùng cách dựng đó với các octonion cho thấy $S^7$ khả song. Một định lý năm 1958, của Bott và Milnor và của Kervaire, nói rằng $S^0$, $S^1$, $S^3$ và $S^7$ là các mặt cầu khả song duy nhất. Chương 12 chỉ ra rằng mọi nhóm Lie đều khả song, nhờ các trường bất biến trái. Mặt cầu $S^2$ không khả song.

::: theorem thm:vbd-ts2-nontrivial (Phân thớ tiếp xúc của S^2)
Phân thớ tiếp xúc $TS^2$ không tầm thường: không có hai trường vectơ trơn nào trên $S^2$ tạo thành một cơ sở của $T_pS^2$ tại mỗi điểm $p$.
:::

::: proof
Chứng minh dùng hàm chuyển @eq:vbd-ts2-transition trên xích đạo và số vòng quấn của một vòng các ma trận. Nó được trình bày ở cuối @sec:vbd-clutching, sau @prop:vbd-clutching-degree. Tóm tắt: một khung toàn cục sẽ cho phép ta biến dạng hàm chuyển dọc theo xích đạo, qua các ma trận khả nghịch, thành một ma trận hằng. Nhưng cột thứ nhất của nó quay hai vòng quanh gốc tọa độ, và không phép biến dạng nào thay đổi được điều này.
:::

Một trường vectơ trơn $X$ trên $S^2$ không có không điểm sẽ cho khung $X(p)$, $p \times X(p)$, vì $p \times X(p)$ tiếp xúc và trực giao với $X(p)$. Vậy @thm:vbd-ts2-nontrivial cũng nói rằng mỗi trường vectơ trơn trên $S^2$ đều có một không điểm. Các mặt cầu lẻ chiều thì khác: @prop:vff-odd-spheres cho một trường không triệt tiêu tại điểm nào trên mỗi mặt cầu đó.

::: check chk:vbd-sections
1. Cho $s = (-y, x)$ trên $S^1$, xem như một lát cắt của $TS^1$, và $f(x, y) = 2 + x$. Viết $fs$ dưới dạng $c(p) \, \partial_\theta|_p$. Nó có phải là một khung không?
2. Chứng tỏ rằng $\partial/\partial x$ và $x \, \partial/\partial y$ không phải là một khung của $T\mathbb{R}^2$, còn $\partial/\partial x$ và $\partial/\partial y + x \, \partial/\partial x$ thì là một khung.
3. Tính $X_1$, $X_2$ và $X_3$ của @eq:vbd-s3-frame tại $q = (1, 0, 0, 0)$.
:::

## Một chứng minh đầu tiên từ G3 {#sec:vbd-sections-g3 link=G3}

G3 đã chứng minh [[hairy-ball-theorem|định lý quả cầu lông]] (@thm:ggb-hairy-ball): mỗi trường vectơ trên một mặt compact định hướng $S$ với $\chi(S) \ne 0$ đều có một không điểm, và $S^2$ là một mặt như vậy. Định lý này suy ra từ [[poincare-hopf-theorem|định lý Poincaré-Hopf]] (@thm:ggb-poincare-hopf), vì tổng các chỉ số của các không điểm bằng [[euler-characteristic|đặc trưng Euler]] $\chi(S^2) = 2 \ne 0$. Cùng với nhận xét sau @thm:vbd-ts2-nontrivial, điều này cho một chứng minh đầu tiên rằng $TS^2$ không tầm thường: trường thứ nhất của một khung toàn cục sẽ không có không điểm. Cùng lập luận đó chỉ ra rằng phân thớ tiếp xúc của một mặt compact định hướng với $\chi \ne 0$ không tầm thường. Mặt xuyến, với $\chi = 0$, là khả song. Chương 10 chứng minh rằng mọi trường trên một mặt cầu chẵn chiều $S^{2k}$ đều có một không điểm, bằng bậc của một ánh xạ.
