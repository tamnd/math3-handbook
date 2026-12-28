---
title: "Các tự đẳng cấu"
source: content/A15-finite-group-theory/08-projective-special-linear/08-pslq-automorphisms.md
source_hash: "9f31b451"
translator: agent
reviewed_by: ""
---

Trong Mục 7.7, nhóm tự đẳng cấu ngoài đo xem có bao nhiêu nhóm nằm ngay phía trên một nhóm đơn. Với $\mathrm{PSL}_n(q)$, có ba loại tự đẳng cấu tự nhiên không phải là tự đẳng cấu trong.

::: definition def:pslq-automorphisms (Tự đẳng cấu chéo, tự đẳng cấu trường và tự đẳng cấu đồ thị) {lean="none: không có trong Mathlib"}
Cho $q = p^f$ và $\varphi(x) = x^p$. Các ánh xạ sau là các tự đẳng cấu của $\mathrm{SL}_n(q)$. Chúng biến các ma trận vô hướng thành các ma trận vô hướng, nên chúng cho các tự đẳng cấu của $\mathrm{PSL}_n(q)$.

1. Một *tự đẳng cấu chéo* (diagonal automorphism) là $g \mapsto hgh^{-1}$ với một ma trận chéo $h \in \mathrm{GL}_n(q)$.
2. Một **tự đẳng cấu trường** áp dụng một lũy thừa $\varphi^j$ cho mọi phần tử của ma trận $g$.
3. **Tự đẳng cấu đồ thị** là $g \mapsto (g^T)^{-1}$, trong đó $g^T$ là ma trận chuyển vị.
:::

Các ma trận chéo khả nghịch và $\mathrm{SL}_n(q)$ sinh ra $\mathrm{GL}_n(q)$. Vậy các tự đẳng cấu chéo cùng với các tự đẳng cấu trong sinh ra đúng nhóm các phép liên hợp bởi các phần tử của $\mathrm{PGL}_n(q)$. Tự đẳng cấu đồ thị gửi nhóm con ổn định của một điểm tới nhóm con ổn định của một không gian con có số chiều $n - 1$. Từ *đồ thị* nói về một phép đối xứng của một sơ đồ có $n - 1$ đỉnh xếp thành một hàng, mà người ta gắn với nhóm. Với $n = 2$, ta không được gì mới:
$$
(g^T)^{-1} = JgJ^{-1} \quad\text{với } J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \text{ và } g \in \mathrm{SL}_2(q) .
$$ {#eq:pslq-inverse-transpose}

## Trường hợp n = 2

Cho $\mathrm{P}\Gamma\mathrm{L}_2(q)$ là nhóm các hoán vị
$$
x \mapsto \frac{a\varphi^j(x) + b}{c\varphi^j(x) + d}, \qquad ad - bc \ne 0, \quad 0 \le j < f,
$$ {#eq:pslq-semilinear}
của đường thẳng xạ ảnh trên $\mathbb{F}_q$, trong đó $\varphi(\infty) = \infty$. Đây là một nhóm, vì $\varphi^jg\varphi^{-j}$ là ánh xạ $g$ sau khi áp dụng $\varphi^j$ cho các hệ số của nó. Nếu $\varphi^j \in \mathrm{PGL}_2(q)$, thì $\varphi^j = 1$, vì trong $\mathrm{PGL}_2(q)$ chỉ có phần tử đơn vị giữ cố định $0$, $1$ và $\infty$. Vậy $\mathrm{P}\Gamma\mathrm{L}_2(q)$ có $f\,q(q^2 - 1)$ phần tử.

::: theorem thm:pslq-aut-two (Các tự đẳng cấu khi n = 2) {lean="none: không có trong Mathlib"}
Cho $q = p^f \ge 2$ và $G = \mathrm{PSL}_2(q)$. Cho $d = \gcd(2, q - 1)$, khác với phần tử $d$ của ma trận ở trên. Với mỗi tự đẳng cấu $\alpha$ của $G$, có đúng một $\tau \in \mathrm{P}\Gamma\mathrm{L}_2(q)$ sao cho $\alpha(g) = \tau g\tau^{-1}$ với mọi $g \in G$. Vậy
$$
\operatorname{Aut}(G) \cong \mathrm{P}\Gamma\mathrm{L}_2(q) \qquad\text{và}\qquad \operatorname{Aut}(G)/\operatorname{Inn}(G) \cong \mathbb{Z}/d \times \mathbb{Z}/f .
$$ {#eq:pslq-out-two}
:::

::: proof
*Kế hoạch chứng minh.* Một tự đẳng cấu hoán vị các $p$-nhóm con Sylow, và các nhóm con này tương ứng với các điểm của đường thẳng xạ ảnh. Vậy nó đến từ một hoán vị của các điểm. Sau khi nhân với một phần tử của $\mathrm{PGL}_2(q)$, hoán vị này giữ cố định $\infty$, $0$ và $1$. Sau đó ta chứng minh rằng nó bảo toàn tổng và tích. Ta không cần danh sách mọi nhóm con.

*Bước 1: một hoán vị của các điểm.* Tự đẳng cấu $\alpha$ biến một nhóm con cấp $q$ thành một nhóm con cấp $q$. Vậy nó hoán vị các $p$-nhóm con Sylow. Theo @thm:pslq-partition, đó là các nhóm $U_x$, và $x \mapsto U_x$ là một song ánh, vì $x$ là điểm duy nhất được $U_x$ giữ cố định. Định nghĩa $\sigma$ bởi $\alpha(U_x) = U_{\sigma(x)}$. Đây là một hoán vị của $X$. Ta có $gU_xg^{-1} = U_{gx}$, nên
$$
U_{\sigma(gx)} = \alpha(gU_xg^{-1}) = \alpha(g)U_{\sigma(x)}\alpha(g)^{-1} = U_{\alpha(g)\sigma(x)} .
$$
Do đó, xem như các hoán vị, $\sigma g = \alpha(g)\sigma$, tức là $\alpha(g) = \sigma g\sigma^{-1}$. Nếu $\sigma'$ có cùng tính chất, thì $\rho = \sigma^{-1}\sigma'$ giao hoán với mọi phần tử của $G$. Vậy với mỗi $x$, $\rho$ gửi điểm bất động duy nhất của $U_x$ tới chính nó, và $\rho = 1$. Do đó $\sigma$ là duy nhất.

Vậy $\operatorname{Aut}(G)$ đẳng cấu với nhóm $\mathcal{N}$ gồm các hoán vị của $X$ chuẩn hóa $G$. Nhóm $\mathcal{N}$ chứa $\mathrm{PGL}_2(q)$. Nó cũng chứa $\varphi$, vì $\varphi$ biến các bình phương thành các bình phương.

*Bước 2: ba điểm bất động.* Cho $\sigma \in \mathcal{N}$. Vì $\mathrm{PGL}_2(q)$ là 3-bắc cầu (@prop:prim-pgl2), có một $h \in \mathrm{PGL}_2(q)$ sao cho $\tau = h\sigma$ giữ cố định $\infty$, $0$ và $1$. Ta phải chứng minh rằng $\tau$ là một lũy thừa của $\varphi$.

*Bước 3: tổng.* Vì $\tau$ chuẩn hóa $G$ và giữ cố định $\infty$, nó chuẩn hóa $U_\infty$. Vậy với mỗi $b \in \mathbb{F}_q$, có một $b'$ sao cho $\tau(x + b) = \tau(x) + b'$ với mọi $x$. Với $x = 0$, ta được $b' = \tau(b)$. Vậy $\tau(x + b) = \tau(x) + \tau(b)$.

*Bước 4: tích.* Theo cùng cách ấy, $\tau$ chuẩn hóa $G_{0,\infty} = \{x \mapsto sx : s \in S\}$. Vậy với $s \in S$, có một $s'$ sao cho $\tau(sx) = s'\tau(x)$ với mọi $x$. Với $x = 1$, ta được $s' = \tau(s)$. Vậy $\tau(sx) = \tau(s)\tau(x)$ nếu $s$ là một bình phương. Bây giờ cho $c \in \mathbb{F}_q$ tùy ý. Nếu $q$ chẵn, $c$ là một bình phương. Nếu $q$ lẻ, thì
$$
c = \Bigl(\frac{c + 1}{2}\Bigr)^2 - \Bigl(\frac{c - 1}{2}\Bigr)^2
$$ {#eq:pslq-difference-squares}
là một hiệu của hai bình phương, và Bước 3 lại cho $\tau(cx) = \tau(c)\tau(x)$. Vậy $\tau$ là một tự đẳng cấu của trường $\mathbb{F}_q$. Theo @prop:pslq-finite-field, nó là một lũy thừa của $\varphi$.

*Bước 5: nhóm thương.* Ta đã chứng minh $\mathcal{N} = \mathrm{P}\Gamma\mathrm{L}_2(q)$. Các tự đẳng cấu trong tương ứng với $G$. Cho $\zeta$ sinh ra $\mathbb{F}_q^\times$, và cho $\delta(x) = \zeta x$. Nhóm thương $\mathrm{PGL}_2(q)/G$ có cấp $d$ và được sinh bởi $\delta$. Ta có $\varphi\delta\varphi^{-1}(x) = \zeta^px$, và $\zeta^p/\zeta = \zeta^{p-1}$ là một bình phương: với $p$ lẻ, số mũ $p - 1$ chẵn, và với $p = 2$, mỗi phần tử đều là một bình phương. Vậy $\delta$ và $\varphi$ giao hoán modulo $G$. Vì không có lũy thừa nào khác 1 của $\varphi$ nằm trong $\mathrm{PGL}_2(q)$, nhóm thương $\mathcal{N}/G$ là tích trực tiếp của các nhóm sinh bởi $\delta$ và $\varphi$.
:::

Chứng minh này đúng với mỗi $q$, kể cả với các nhóm giải được ứng với $q = 2$ và $3$. Với $q = 5$, nó cho $\operatorname{Aut}(A_5) \cong \mathrm{PGL}_2(5)$, một nhóm cấp 120. Theo @thm:gfit-aut-symmetric, đó là $S_5$.

::: example ex:pslq-ten-points (Ba nhóm cấp 720)
Cho $q = 9$, nên $d = f = 2$ và $G = \mathrm{PSL}_2(9) \cong A_6$. Nhóm tự đẳng cấu $\mathrm{P}\Gamma\mathrm{L}_2(9)$ có 1440 phần tử, và $\mathrm{P}\Gamma\mathrm{L}_2(9)/G \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. Vậy có đúng ba nhóm cấp 720 nằm giữa $G$ và $\mathrm{P}\Gamma\mathrm{L}_2(9)$, xem @fig:pslq-automorphisms:

1. $\mathrm{PGL}_2(9)$ chứa $x \mapsto \zeta x$, trong đó $\zeta = 1 + i$ không phải là một bình phương.
2. Nhóm thứ hai chứa $x \mapsto x^3$. Nó là $S_6$. Thật vậy, $S_6$ tác động trung thành lên mười cách chia đôi trong chứng minh của @thm:pslq-isomorphisms, và ở đó $(a_1\, a_2)$ tác động như $r + si \mapsto -r + si = -(r + si)^3$. Vì $-1 = i^2$ là một bình phương, ánh xạ này nằm trong lớp kề của $G$ chứa $x \mapsto x^3$.
3. Nhóm thứ ba chứa $x \mapsto \zeta x^3$. Nó được gọi là $M_{10}$.

Vậy các nhóm của @ex:gfit-a6 đã trở nên cụ thể. Trong @exr:pslq-m10, ta chứng minh rằng không có hai nhóm nào trong số đó đẳng cấu với nhau. Tự đẳng cấu $x \mapsto \zeta x$ của $A_6$ không đến từ $S_6$. Đây là tự đẳng cấu ngoại lệ của @thm:gfit-s6, nhìn trên đường thẳng xạ ảnh.
:::

::: figure fig:pslq-automorphisms {fig=a15-pslq-automorphisms width=0.8}
Các nhóm nằm giữa $\mathrm{PSL}_2(9)$ và $\mathrm{P}\Gamma\mathrm{L}_2(9)$. Mỗi đoạn thẳng là một quan hệ bao hàm chỉ số 2, và nhãn của nó là một ánh xạ cùng với nhóm nhỏ hơn sinh ra nhóm lớn hơn. Ở đây $\zeta = 1 + i$ sinh ra $\mathbb{F}_9^\times$.
:::

## Trường hợp tổng quát

Với $n \ge 3$, tự đẳng cấu đồ thị không phải là một tích của các loại khác (@exr:pslq-inverse-transpose). Schreier và van der Waerden đã chứng minh rằng không còn gì khác: mỗi tự đẳng cấu của $\mathrm{PSL}_n(q)$ là một tích của một tự đẳng cấu trong, một tự đẳng cấu chéo, một tự đẳng cấu trường và một tự đẳng cấu đồ thị [@schreierwaerden1928]. Vậy nhóm thương $\operatorname{Aut}/\operatorname{Inn}$ có cấp $2df$ với $d = \gcd(n, q - 1)$. Ta không chứng minh điều này ở đây. Ta có thể thử nó bằng hai đẳng cấu: với $\mathrm{PSL}_3(2) \cong \mathrm{PSL}_2(7)$ và với $\mathrm{PSL}_4(2) \cong A_8$, cả hai phía đều cho 2.

[[schur-multiplier|Nhân tử Schur]] của $\mathrm{PSL}_n(q)$ cũng đã được biết. Nếu $\mathrm{PSL}_n(q)$ là nhóm đơn, thì $\mathrm{SL}_n(q)$ là một mở rộng tâm hoàn hảo của nó với hạt nhân cấp $d$. Trong hầu hết các trường hợp, đó là mở rộng tâm hoàn hảo lớn nhất, nên nhân tử Schur là nhóm cyclic cấp $d$. Có một vài ngoại lệ với $n$ và $q$ nhỏ, ở đó nhân tử Schur lớn hơn [@wilson2009, Chapter 3]. Với $n = 2$, việc nghiên cứu câu hỏi này bắt đầu từ Schur [@schur1907]. Ta không chứng minh các sự kiện này ở đây. Với $\mathrm{PSL}_2(5) \cong A_5$, ta có $d = 2$, và điều này khớp với @prop:tnsf-a5-cover. Cũng nhóm ấy là $\mathrm{PSL}_2(4)$, và khi đó $d = 1$. Vậy $q = 4$ là một trong các ngoại lệ.

::: check chk:pslq-automorphisms
1. Nhóm tự đẳng cấu của $\mathrm{PSL}_2(8)$ có cấp bao nhiêu? Với những $q \le 13$ nào thì mỗi tự đẳng cấu của $\mathrm{PSL}_2(q)$ đều là tự đẳng cấu trong?
2. Cho $g$ là một phép co dịch có tâm là đường thẳng $\langle a \rangle$ và trục là $\ker f$, với một dạng tuyến tính $f$. Tâm và trục của $(g^T)^{-1}$ là gì?
3. Ánh xạ $\tau(x) = x^5$ của $\mathbb{F}_7$ giữ cố định 0 và 1 và bảo toàn tích. Vì sao nó không phải là một trong các ánh xạ $\tau$ trong chứng minh?
:::
