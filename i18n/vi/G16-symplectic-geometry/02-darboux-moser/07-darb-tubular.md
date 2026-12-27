---
title: "Lân cận của một đa tạp con"
source: content/G16-symplectic-geometry/02-darboux-moser/07-darb-tubular.md
source_hash: "04def4fb"
translator: agent
reviewed_by: ""
---

Trong định lý Darboux, hai dạng trùng nhau tại một điểm. Bây giờ chúng trùng nhau dọc theo một đa tạp con compact, và ta muốn một ánh xạ duy nhất đưa dạng này đến dạng kia ở gần toàn bộ đa tạp con đó. Để làm vậy ta cần một phép đồng luân co một lân cận về đa tạp con, và nó đến từ ánh xạ mũ của một mêtric.

## Ánh xạ mũ

Cho $M$ là một đa tạp với một [[riemannian-metric|mêtric Riemann]]. Trên $T^*M$ lấy hàm $H(x, \xi) = \frac12|\xi|_x^2$ và dòng Hamilton $\varphi_H^t$ của nó đối với $\omega = -d\lambda$. Trong tọa độ, $x' = \partial H/\partial \xi$ và $\xi' = -\partial H/\partial x$. Vậy $x'$ là vectơ mà mêtric gán cho $\xi$. Với $v \in T_xM$, cho $v^\flat = \langle v, \cdot \rangle \in T_x^*M$, và định nghĩa
$$ \exp_x(v) = \text{điểm gốc của } \varphi_H^1(x, v^\flat) , $$ {#eq:darb-exp}
ở những chỗ mà dòng tồn tại cho đến thời điểm $1$. Đó là ánh xạ mũ của mêtric. Các đường cong của nó là các đường trắc địa, nhưng ta chỉ dùng bốn sự kiện.

1. Nếu $(x(t), \xi(t))$ là một đường cong của dòng, thì $(x(st), s\xi(st))$ cũng vậy với mỗi số thực $s$, vì $H$ là bậc hai theo $\xi$. Vậy $\exp_x(sv) = x(s)$ với đường cong bắt đầu tại $(x, v^\flat)$.
2. $\exp_x(0) = x$, vì $dH = 0$ tại các đối vectơ $\xi = 0$. Theo @thm:vff-fundamental-flows, $\exp$ được xác định và trơn trên một tập mở của $TM$ chứa mọi vectơ không.
3. Theo sự kiện 1, đạo hàm của $s \mapsto \exp_x(sv)$ tại $s = 0$ là $x'(0) = v$. Vậy đạo hàm của $\exp_x$ tại $0 \in T_xM$ là ánh xạ đồng nhất.
4. Một phép đẳng cự $f$ của $M$ nâng lên thành một vi phôi symplectic của $T^*M$ (@prop:cano-cotangent-lift) giữ nguyên $H$. Vậy $f(\exp_x(v)) = \exp_{f(x)}(df_x(v))$.

## Các lân cận ống

Cho $Q \subseteq M$ là một đa tạp con nhúng. Một phần bù của $TQ$ là một họ không gian con $N_x \subseteq T_xM$, $x \in Q$, với $T_xM = T_xQ \oplus N_x$, có một khung trơn ở gần mỗi điểm của $Q$. Các phần bù trực giao đối với một mêtric là một cách chọn: áp dụng quá trình Gram-Schmidt cho một khung của $TM$ mà các vectơ đầu tiên của nó tiếp xúc với $Q$. Tập $N$ gồm mọi cặp $(x, v)$ với $v \in N_x$ là một phân thớ vectơ trên $Q$, và không gian toàn phần của nó có số chiều của $M$. Cho $N(\varepsilon)$ là tập các vectơ của nó có độ dài nhỏ hơn $\varepsilon$. Ta xem $Q$ như lát cắt không của $N$.

::: theorem thm:darb-tubular (Các lân cận ống) {lean="none: Mathlib has no tubular neighborhood theorem"}
Cho $M$ là một đa tạp với một mêtric Riemann, $Q \subseteq M$ là một đa tạp con nhúng compact, và $N$ là một phần bù của $TQ$. Khi đó có một $\varepsilon > 0$ sao cho
$$ E \colon N(\varepsilon) \to M , \quad E(x, v) = \exp_x(v) , $$
là một vi phôi lên một lân cận mở của $Q$. Tại một điểm $(x, 0)$, đạo hàm của nó là ánh xạ $T_xQ \oplus N_x \to T_xM$, $(u, v) \mapsto u + v$. Nếu một phép đẳng cự $f$ của $M$ biến $Q$ thành $Q$ và $df$ biến $N$ thành $N$, thì $E \circ df = f \circ E$ trên $N(\varepsilon)$.
:::

::: proof
Không gian tiếp xúc của $N$ tại $(x, 0)$ là $T_xQ \oplus N_x$. Trên lát cắt không $E(x, 0) = x$, và trên một thớ đạo hàm là ánh xạ đồng nhất theo sự kiện 3. Điều này cho công thức của đạo hàm, và đạo hàm này là một đẳng cấu. Theo @thm:tgt-inverse-function, mỗi điểm $(x, 0)$ có một lân cận mà trên đó $E$ là một vi phôi lên một tập mở. Lát cắt không là compact, nên $E$ được xác định và là một vi phôi địa phương trên $N(\varepsilon)$ với $\varepsilon$ nhỏ.

Còn phải làm cho $E$ đơn ánh. Giả sử điều này không đúng với mọi $\varepsilon = \frac1k$. Khi đó có các điểm $(x_k, v_k) \ne (y_k, w_k)$ trong $N(\frac1k)$ có cùng ảnh. Vì $Q$ compact, ta có thể chuyển sang một dãy con với $x_k \to x$ và $y_k \to y$. Các vectơ tiến tới $0$, nên các ảnh chung tiến tới $x$ và tới $y$, và $x = y$. Vậy cả hai dãy hội tụ tới $(x, 0)$. Nhưng $E$ là đơn ánh ở gần $(x, 0)$. Đây là một mâu thuẫn. Một vi phôi địa phương đơn ánh là một vi phôi lên một tập mở. Khẳng định cuối là sự kiện 4, vì $df$ giữ nguyên độ dài.
:::

G4 đã chứng minh điều này cho các đa tạp con của $\mathbb{R}^n$ và các không gian pháp (@thm:vbd-tubular). Trong @fig:darb-tubular, các đường cong của $E$ là thẳng, như trong trường hợp đó.

::: figure fig:darb-tubular {fig=g16-darb-tubular width=0.95}
Ánh xạ $E$ ở gần một mảnh của một đường cong $Q$ trong một mặt phẳng. (a) Phân thớ $N(\varepsilon)$, vẽ như một dải quanh lát cắt không. (b) Ảnh của nó, một lân cận của $Q$. Các vectơ ngắn vuông góc với $Q$ trở thành các mảnh ngắn của đường trắc địa. Trong mặt phẳng với mêtric phẳng, các mảnh này là thẳng.
:::

## Các dạng trùng nhau dọc theo một đa tạp con

::: theorem thm:darb-neighborhood (Hai dạng trùng nhau dọc theo một đa tạp con) {lean="none: Mathlib has no symplectic manifolds"}
Cho $\omega$ và $\omega'$ là các dạng symplectic trên $M$, và cho $Q \subseteq M$ là một đa tạp con nhúng compact sao cho $\omega_x = \omega'_x$ trên $T_xM$ với mỗi $x \in Q$. Khi đó có các lân cận mở $U$ và $U'$ của $Q$ và một vi phôi $\varphi \colon U \to U'$ với $\varphi^*\omega' = \omega$. Với $x \in Q$ ta có $\varphi(x) = x$, và $d\varphi_x$ là ánh xạ đồng nhất của $T_xM$.
:::

::: proof
Chọn một mêtric, và cho $V = E(N(\varepsilon))$ là lân cận của @thm:darb-tubular đối với các phần bù trực giao. Với hàm bậc thang trơn $h$ của @lem:pou-step, cho
$$ H \colon V \times \mathbb{R} \to V , \quad H(E(x, v), t) = E(x, h(t)v) . $$
Ánh xạ này được xác định vì $0 \le h \le 1$. Nó thỏa mãn các giả thiết của @lem:darb-relative-poincare. Dạng $\eta = \omega' - \omega$ là đóng và bằng không trên $T_xM$ với $x \in Q$. Vậy có một $\beta$ trên $V$ với $d\beta = \eta$, và $\beta$ cùng các đạo hàm cấp một của nó bằng không trên $Q$.

Cho $\omega_t = \omega + t\eta$. Dọc theo $Q$, dạng này là $\omega$ với mọi $t$. Tập các $(t, y)$ mà tại đó $\omega_t$ không suy biến là mở và chứa $[0, 1] \times Q$. Vì $Q$ compact, ta có thể thu nhỏ $\varepsilon$ sao cho $\omega_t$ là symplectic trên $V$ với $t$ trong một khoảng mở chứa $[0, 1]$. Giải $i_{X_t}\omega_t = -\beta$. Trường $X_t$ bằng $0$ trên $Q$. Theo sự kiện 4 của @sec:darb-moser, dòng $\varphi_t$ của nó tồn tại với $0 \le t \le 1$ trên một lân cận $U$ của $Q$. Vậy $\varphi = \varphi_1$ thỏa mãn $\varphi^*\omega' = \omega$ theo @lem:darb-moser-equation, và nó giữ cố định mỗi điểm của $Q$.

Trong một bản đồ quanh $x \in Q$, các hệ số của $X_t$ là tuyến tính theo các hệ số của $\beta$. Vậy các đạo hàm cấp một của $X_t$ cũng bằng không tại $x$. Đạo hàm của dòng tại $x$ thỏa mãn phương trình $\frac{d}{dt}(d\varphi_t)_x = (DX_t)_x \circ (d\varphi_t)_x = 0$, mà ta có được từ @eq:darb-flow. Vậy $(d\varphi_t)_x$ là ánh xạ đồng nhất với mọi $t$.
:::

Định lý cần các dạng bằng nhau trên toàn bộ $T_xM$, không chỉ trên $T_xQ$. Nếu $Q$ là một điểm, đó lại là định lý Darboux.

## Cũng điều đó khi có một nhóm

Cho một nhóm Lie compact $G$ tác động trơn lên $M$. Ta cũng viết $g$ cho ánh xạ $x \mapsto gx$, nên $(gh)^* = h^*g^*$. Một khung bất biến trái của $G$ (@prop:lgp-orientable) cho một dạng thể tích $\nu$ với $L_h^*\nu = \nu$ với mỗi phép tịnh tiến trái $L_h(g) = hg$. Ta dùng định hướng của $\nu$ và nhân $\nu$ với một hệ số để $\int_G \nu = 1$. Với một nhóm hữu hạn, tích phân là trung bình của các giá trị. Nhóm không nhất thiết liên thông. Với một trường tensor $A$ trên $M$ có thể kéo lùi được, chẳng hạn một mêtric hay một dạng, cho
$$ \bar A = \int_G (g^{-1})^*A\;\nu(g) . $$ {#eq:darb-mean}
Tại mỗi điểm $x$, đây là tích phân của một hàm trơn của $g$ có giá trị trong các tensor tại $x$. Nó phụ thuộc trơn vào $x$.

*Trung bình là bất biến.* Với $h \in G$ ta có $h^*(g^{-1})^*A = (g^{-1}h)^*A = ((h^{-1}g)^{-1})^*A$. Vậy $h^*\bar A$ là tích phân của cùng hàm đó của $h^{-1}g$ thay cho $g$. Đây là một phép tịnh tiến trái, và nó giữ nguyên $\nu$ và định hướng, nên $h^*\bar A = \bar A$.

*Trung bình giữ nguyên những gì bất biến.* Nếu $g^*A = A$ với mọi $g$, thì $\bar A = A$. Hơn nữa trung bình của một mêtric là một mêtric, vì các dạng xác định dương có trung bình xác định dương. Và $d\bar\beta$ là trung bình của $d\beta$, vì $d$ giao hoán với các phép kéo lùi và với tích phân theo $g$.

::: corollary cor:darb-equivariant (Lân cận với một nhóm đối xứng) {lean="none: Mathlib has no symplectic manifolds"}
Trong @thm:darb-neighborhood, cho một nhóm Lie compact $G$ tác động trơn lên $M$ sao cho $g^*\omega = \omega$, $g^*\omega' = \omega'$ và $gQ = Q$ với mọi $g \in G$. Khi đó có thể chọn $U$, $U'$ và $\varphi$ sao cho $gU = U$, $gU' = U'$ và $\varphi \circ g = g \circ \varphi$ với mọi $g \in G$.
:::

::: proof
Lấy trung bình của một mêtric trên $G$. Bây giờ $G$ tác động bởi các phép đẳng cự biến $Q$ thành $Q$, nên mỗi $dg$ biến các phần bù trực giao của $TQ$ thành các phần bù như thế. Theo phần cuối của @thm:darb-tubular, các ống $E(N(\delta))$, $\delta \le \varepsilon$, là bất biến. Cho $\beta$ là nguyên hàm của $\eta$ trong chứng minh trước. Khi đó $d\bar\beta = \bar\eta = \eta$, vì $\eta$ bất biến. Các ánh xạ $g$ giữ nguyên $Q$, nên $\bar\beta$ và các đạo hàm cấp một của nó bằng không trên $Q$. Dùng $\bar\beta$ thay cho $\beta$. Phương trình $i_{X_t}\omega_t = -\bar\beta$ có đúng một nghiệm, và $\omega_t$ và $\bar\beta$ là bất biến, nên $X_t$ là bất biến. Khi đó $g \circ \varphi_t$ và $\varphi_t \circ g$ là nghiệm của cùng một phương trình vi phân với cùng điểm xuất phát, nên chúng bằng nhau. Cuối cùng, chọn $U$ là một ống $E(N(\delta))$ nằm trong tập mở mà ở đó dòng tồn tại cho đến thời điểm $1$. Khi đó $U$ và $U' = \varphi(U)$ là bất biến.
:::

Với một điểm bất động $Q = \{ x \}$ của tác động, ta được một định lý Darboux đẳng biến. Ở gần $x$, tác động là một tác động symplectic tuyến tính trong các tọa độ Darboux thích hợp. Lý do là ánh xạ mũ của một mêtric bất biến trước hết làm cho tác động trở thành tuyến tính, rồi hệ quả so sánh $\omega$ với giá trị của nó tại $x$. Chương 7 dùng điều này.

## Các đa tạp con symplectic

Cho $Q$ là một đa tạp con symplectic của $(M, \omega)$. Theo @prop:slin-complement, $T_xM = T_xQ \oplus (T_xQ)^\omega$ với $x \in Q$. Phép chiếu từ $T_xM$ lên $(T_xQ)^\omega$ dọc theo $T_xQ$ phụ thuộc trơn vào $x$. Vậy nó biến một khung trơn của các phần bù trực giao thành một khung trơn. Vậy các phần bù symplectic là một phần bù của $TQ$ theo nghĩa ở trên. Ta viết $N^\omega Q$ cho phân thớ này, phân thớ pháp symplectic. Dạng $\omega$ không suy biến trên các thớ của nó.

::: theorem thm:darb-symplectic-neighborhood (Lân cận của các đa tạp con symplectic) {lean="none: Mathlib has no symplectic manifolds"}
Cho $Q \subseteq (M, \omega)$ và $Q' \subseteq (M', \omega')$ là các đa tạp con symplectic compact, và cho $f \colon Q \to Q'$ là một vi phôi symplectic. Cho $F \colon N^\omega Q \to N^{\omega'}Q'$ là một đẳng cấu phân thớ vectơ nằm trên $f$ với $\omega'(Fv, Fw) = \omega(v, w)$ với $v, w$ trong cùng một thớ. Khi đó có các lân cận $U$ của $Q$ và $U'$ của $Q'$ và một vi phôi symplectic $\varphi \colon U \to U'$ với $\varphi = f$ trên $Q$ và $d\varphi = F$ trên $N^\omega Q$.
:::

::: proof
Chọn các mêtric trên $M$ và $M'$, và cho $E$ và $E'$ là các ánh xạ của @thm:darb-tubular đối với các phần bù $N^\omega Q$ và $N^{\omega'}Q'$. Ánh xạ $\chi = E' \circ F \circ E^{-1}$ được xác định ở gần $Q$, và nó là một vi phôi lên một lân cận của $Q'$. Theo công thức đạo hàm của $E$ và $E'$, với $x \in Q$ ánh xạ $d\chi_x$ là $df_x$ trên $T_xQ$ và là $F$ trên $(T_xQ)^\omega$. Ta so sánh $\chi^*\omega'$ với $\omega$ tại $x$. Chúng trùng nhau trên hai vectơ của $T_xQ$ vì $f^*\omega' = \omega$ ở đó. Chúng trùng nhau trên hai vectơ của $(T_xQ)^\omega$ theo giả thiết về $F$. Trên một vectơ của $T_xQ$ và một vectơ của $(T_xQ)^\omega$, cả hai bằng $0$. Vậy $\chi^*\omega' = \omega$ trên $T_xM$ với mọi $x \in Q$. Theo @thm:darb-neighborhood, có một ánh xạ $\varphi'$ ở gần $Q$ với $(\varphi')^*\chi^*\omega' = \omega$, giữ cố định $Q$ và có đạo hàm $1$ ở đó. Vậy $\varphi = \chi \circ \varphi'$ là ánh xạ mà ta muốn.
:::

Vậy ở gần $Q$, đa tạp symplectic được biết khi đã biết $(Q, \omega)$ và phân thớ $N^\omega Q$ cùng các dạng của nó. Một đường thẳng phức trong $\mathbb{C}P^2$ có diện tích $\pi$, và phân thớ pháp của nó không tầm thường (@exr:darb-trivial-normal). Một đa tạp con mà trên đó $\omega$ bằng $0$ là trường hợp ngược lại. Chương 4 xét nó bằng @thm:darb-neighborhood, và ở đó không cần thêm dữ liệu nào.

::: check chk:darb-tubular
1. Tính $\exp_x(v)$ với $M = \mathbb{R}^m$ và mêtric thông thường.
2. Trong chứng minh của @thm:darb-tubular, tính compact tham gia vào ở đâu? Cho một đường cong mở trong mặt phẳng mà với nó không $\varepsilon$ nào dùng được.
3. Vì sao trung bình @eq:darb-mean được định nghĩa với $g^{-1}$ mà không phải với $g$?
:::
