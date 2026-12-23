---
title: "Các ánh xạ bảo toàn khoảng cách"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/08-hori-myers-steenrod.md
source_hash: "4b8fac1d"
translator: agent
reviewed_by: ""
---

Một phép đẳng cự của các đa tạp Riemann bảo toàn độ dài của các đường cong và các khoảng cách. Bây giờ cho một ánh xạ bảo toàn mọi khoảng cách, và không giả thiết rằng nó có đạo hàm. Nó có phải là một phép đẳng cự không? Trước hết, ta so sánh khoảng cách gần $p$ với khoảng cách trong không gian tiếp xúc.

::: lemma lem:hori-two-vectors (Hai đường trắc địa ngắn)
Cho $M$ liên thông, $p \in M$ và $v, w \in T_pM$. Khi đó
$$ \lim_{t \to 0, \, t > 0} \frac{d(\exp_p(tv), \exp_p(tw))}{t} = |v - w| . $$ {#eq:hori-two-vectors}
:::

::: proof
Dùng các tọa độ chuẩn tắc $x$ tại $p$, với $g_{ij}(0) = \delta_{ij}$ (@prop:rgeo-normal-coordinates). Cho $0 < \eta < 1$. Có một $\rho > 0$ sao cho trên hình cầu chuẩn tắc $B_\rho(p)$, chuẩn của một vectơ tiếp xúc nằm giữa $1 - \eta$ lần và $1 + \eta$ lần chuẩn Euclid của nó trong tọa độ. Cho $R > \max(|v|, |w|)$ và $3Rt < \rho$. Trong tọa độ, hai điểm này là $tv$ và $tw$. Đoạn thẳng giữa chúng nằm trong $B_\rho(p)$, nên $d \le (1 + \eta) t|v - w|$. Một đường cong giữa chúng rời khỏi $B_{3Rt}(p)$ có độ dài ít nhất là $4Rt$, còn $d \le 2Rt$ nhờ một đường qua $p$. Vậy với $d$, chỉ các đường cong trong $B_\rho(p)$ là đáng kể, và độ dài của chúng ít nhất là $(1 - \eta)t|v - w|$. Vì $\eta$ có thể là một số nhỏ bất kỳ, ta được giới hạn cần tìm.
:::

::: theorem thm:hori-myers-steenrod (Myers và Steenrod)
Cho $M$ và $N$ là hai đa tạp Riemann liên thông. Cho $\varphi \colon M \to N$ là một ánh xạ từ $M$ lên $N$ với
$$ d_N(\varphi(x), \varphi(y)) = d_M(x, y) \qquad \text{với mọi } x, y \in M . $$ {#eq:hori-keeps}
Khi đó $\varphi$ là một vi phôi trơn và là một phép đẳng cự của các đa tạp Riemann.
:::

Đây là **định lý Myers-Steenrod**.

::: proof
Theo @eq:hori-keeps, $\varphi$ liên tục và đơn ánh. Nó là toàn ánh, nên nó có một ánh xạ ngược, và $\varphi^{-1}$ cũng bảo toàn khoảng cách.

*Đường trắc địa.* Cố định $p \in M$, và đặt $p' = \varphi(p)$. Chọn $\varepsilon > 0$ sao cho $\exp_p$ và $\exp_{p'}$ là các vi phôi từ các hình cầu bán kính $\varepsilon$ lên các hình cầu chuẩn tắc. Cho $v \in T_pM$ với $|v| < \varepsilon$, và đặt $c(t) = \exp_p(tv)$ với $0 \le t \le 1$. Theo @cor:rgeo-shortest-is-geodesic, $d(c(s), c(t)) = |s - t||v|$ với $s$, $t$ gần nhau. Vậy $\varphi \circ c$ có cùng tính chất đó, và theo @lem:hori-metric-geodesic, nó là một đường trắc địa của $N$ có tốc độ $|v|$. Gọi $A(v) \in T_{p'}N$ là vận tốc của nó tại $0$. Khi đó $|A(v)| = |v|$ và
$$ \varphi(\exp_p v) = \exp_{p'}(A(v)) \qquad (|v| < \varepsilon) . $$ {#eq:hori-conjugate}
Đường cong ứng với $sv$, với $0 \le s \le 1$, là $t \mapsto c(st)$, nên $A(sv) = sA(v)$. Do đó có đúng một mở rộng của $A$ ra $T_pM$ với $A(sv) = sA(v)$ với mọi $s \ge 0$. Mở rộng này vẫn có $|A(v)| = |v|$.

*Tích trong.* Cho $v, w \in T_pM$. Theo @eq:hori-conjugate và @eq:hori-keeps, khoảng cách giữa $\exp_p(tv)$ và $\exp_p(tw)$ bằng khoảng cách giữa $\exp_{p'}(tA(v))$ và $\exp_{p'}(tA(w))$, với $t > 0$ nhỏ. Chia cho $t$ và cho $t \to 0$. Bổ đề về hai đường trắc địa ngắn (@lem:hori-two-vectors) cho $|v - w| = |A(v) - A(w)|$. Vì $A$ bảo toàn chuẩn, đẳng thức $|v - w|^2 = |v|^2 - 2\langle v, w\rangle + |w|^2$ cho thấy rằng $\langle A(v), A(w) \rangle = \langle v, w \rangle$.

*Ánh xạ $A$ tuyến tính.* Cho $a, b \in \mathbb{R}$ và $u = av + bw$. Số $|A(u) - aA(v) - bA(w)|^2$ là một tổ hợp của các tích trong của $A(u)$, $A(v)$, $A(w)$. Chúng bằng các tích trong của $u$, $v$, $w$, nên số này là $|u - av - bw|^2 = 0$. Vậy $A$ tuyến tính, và nó đơn ánh. Do đó $\dim M \le \dim N$. Cùng lập luận đó, áp dụng cho $\varphi^{-1}$, cho $\dim N \le \dim M$, nên $A$ là một đẳng cấu.

*Ánh xạ $\varphi$ trơn.* Theo @eq:hori-conjugate, $\varphi = \exp_{p'} \circ A \circ \exp_p^{-1}$ trên hình cầu $B_\varepsilon(p)$. Đây là một hợp thành của các ánh xạ trơn. Đạo hàm của nó tại $p$ là $A$, một ánh xạ bảo toàn tích trong. Vì $p$ là điểm bất kỳ nên $\varphi$ là một phép đẳng cự địa phương. Nó song ánh, nên nó là một vi phôi.
:::

Chứng minh dùng hai lần việc $\varphi$ là toàn ánh: để hai số chiều bằng nhau, và ở cuối để có ánh xạ ngược. Khi không có điều kiện này, ánh xạ $x \mapsto (x, 0)$ từ $\mathbb{R}$ đến $\mathbb{R}^2$ bảo toàn khoảng cách mà không phải là một phép đẳng cự.

::: pitfall pit:hori-two-isometries (Hai nghĩa của từ “đẳng cự”)
Một ánh xạ trơn $F$ với $|dF v| = |v|$ bảo toàn độ dài của các đường cong. Nó không nhất thiết bảo toàn khoảng cách. Chẳng hạn, hai điểm đối tâm của đường tròn đơn vị có khoảng cách $\pi$ trên đường tròn và $2$ trong mặt phẳng.
:::

## Nhóm đẳng cự

Các phép đẳng cự của $M$ với phép hợp thành tạo thành một nhóm, gọi là **nhóm đẳng cự của một đa tạp Riemann**. Ta viết $\operatorname{Iso}(M)$ và dùng tôpô compact-mở. Với $M$ compact, đây là tôpô của khoảng cách $D(\varphi, \psi) = \max_x d(\varphi(x), \psi(x))$.

Ta phát biểu mà không chứng minh rằng với mỗi $M$ liên thông, nhóm $\operatorname{Iso}(M)$ là một nhóm Lie tác động trơn lên $M$ [@myerssteenrod1939]; xem thêm [@kobayashinomizu1963]. Một phép đẳng cự được xác định bởi ảnh của một điểm và của một cơ sở trực chuẩn (@thm:rgeo-isometry-rigidity). Vậy số chiều của $\operatorname{Iso}(M)$ không quá $n + \frac{1}{2} n(n - 1) = \frac{1}{2} n(n + 1)$ với $n = \dim M$. Các không gian $\mathbb{R}^n$, $S^n$ và $\mathbb{H}^n$ đạt được số này.

::: proposition prop:hori-isometry-compact (Các nhóm đẳng cự compact)
Nếu $M$ compact và liên thông, thì $\operatorname{Iso}(M)$ là một nhóm tôpô compact.
:::

::: proof
Các phép đẳng cự bảo toàn $d$, nên $D(\alpha\varphi\beta, \alpha\psi\beta) = D(\varphi, \psi)$ với $\alpha, \beta \in \operatorname{Iso}(M)$. Vậy $D(\varphi\psi, \varphi_0\psi_0) \le D(\varphi, \varphi_0) + D(\psi, \psi_0)$ và $D(\varphi^{-1}, \psi^{-1}) = D(\psi, \varphi)$. Do đó phép nhân và phép lấy nghịch đảo đều liên tục.

Cho $(\varphi_k)$ là một dãy trong $\operatorname{Iso}(M)$, và lấy $\iota \colon M \to \mathbb{R}^N$ và $\Lambda$ như trong chứng minh của @thm:hori-closed-geodesic. Các ánh xạ $\iota \circ \varphi_k$ bị chặn, và $|\iota(\varphi_k(x)) - \iota(\varphi_k(y))| \le \Lambda \, d(x, y)$. Vậy theo @thm:fsp-ascoli, một dãy con hội tụ đều. Như trong chứng minh đó, có một ánh xạ $\varphi \colon M \to M$ với $D(\varphi_k, \varphi) \to 0$ đối với dãy con này. Qua giới hạn, $d(\varphi(x), \varphi(y)) = d(x, y)$.

Ánh xạ $\varphi$ là toàn ánh. Cho $y \in M$ và $y = \varphi_k(x_k)$. Khi đó $d(y, \varphi(x_k)) \le D(\varphi_k, \varphi) \to 0$. Tập $\varphi(M)$ compact, nên $y \in \varphi(M)$. Theo @thm:hori-myers-steenrod, $\varphi$ là một phép đẳng cự. Vậy mỗi dãy trong $\operatorname{Iso}(M)$ có một dãy con có giới hạn trong $\operatorname{Iso}(M)$, và không gian mêtric này compact.
:::

Chẳng hạn, $\operatorname{Iso}(S^n) = O(n + 1)$. Nhóm của $\mathbb{R}^n$ chứa các phép tịnh tiến và không compact.

::: check chk:hori-myers-steenrod
1. Cho $\varphi \colon \mathbb{R}^n \to \mathbb{R}^n$ bảo toàn khoảng cách Euclid và là toàn ánh. Định lý nói gì, và từ đó có công thức nào cho $\varphi$?
2. Cho $M$ compact, và cho $\varphi \colon M \to M$ bảo toàn khoảng cách. Chứng minh rằng $\varphi$ là toàn ánh.
3. Với $M = \mathbb{R}^n$, bước nào trong chứng minh tính compact không còn đúng?
:::
