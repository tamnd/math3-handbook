---
title: "Các hạt nhân Frobenius là lũy linh"
source: content/A15-finite-group-theory/06-frobenius-groups/06-frbg-nilpotent.md
source_hash: "f3da13de"
translator: agent
reviewed_by: ""
---

Mục 6.5 đã chứng minh rằng một hạt nhân là abel nếu $|H|$ chẵn. Một hạt nhân cũng có thể là một $p$-nhóm không abel, theo @ex:frbg-heisenberg. Nó có thể là một nhóm như $S_3$ hoặc $A_4$ không? Năm 1959, Thompson chứng minh rằng điều này không thể xảy ra [@thompson1959a]. Trong mục này, một bổ đề về các không gian vectơ giải quyết trường hợp giải được, và một $p$-phần bù chuẩn tắc loại bỏ các trường hợp còn lại.

## Một vectơ bất động

::: lemma lem:frbg-fixed-vector (Một vectơ bất động của phần bù) {lean="none: các nhóm Frobenius không có trong Mathlib"}
Cho $U$ là một nhóm Frobenius với hạt nhân $M$ và phần bù $K$. Cho $V$ là một không gian vectơ trên một trường $F$ có đặc số không phải là ước của $|M|$, và cho $U$ tác động tuyến tính lên $V$. Nếu 0 là vectơ duy nhất của $V$ được $K$ giữ cố định, thì mỗi phần tử của $M$ giữ cố định mỗi vectơ của $V$.
:::

Nói cách khác, nếu có một phần tử của $M$ di chuyển một vectơ, thì $K$ giữ cố định một vectơ khác 0. Kế hoạch của chứng minh như sau. Ta tách riêng các vectơ được $M$ giữ cố định. Trên phần còn lại, cả $M$ lẫn các liên hợp của $K$ đều không giữ cố định vectơ khác 0 nào. Sau đó ta dùng phân hoạch của $U$ trong @fig:frbg-fixed-vector.

::: proof
Giả sử 0 là vectơ duy nhất được $K$ giữ cố định. Vì $|M|$ khác 0 trong $F$, ta có thể định nghĩa
$$
\varepsilon : V \to V, \qquad \varepsilon(v) = \frac{1}{|M|} \sum_{m \in M} mv .
$$
Vectơ $\varepsilon(v)$ được $M$ giữ cố định, và $\varepsilon(v) = v$ nếu $M$ giữ cố định $v$. Vậy $\varepsilon$ là một phép chiếu lên không gian $C_V(M)$ gồm các vectơ được $M$ giữ cố định. Nhóm con $M$ chuẩn tắc trong $U$. Vậy $u\varepsilon(v) = \varepsilon(uv)$ với mọi $u \in U$, vì $um = (umu^{-1})u$. Do đó $V$ là tổng trực tiếp của $C_V(M)$ và $W = \{v \in V : \varepsilon(v) = 0\}$, và $U$ biến mỗi không gian con này thành chính nó. Một vectơ $w \in W$ được $M$ giữ cố định thỏa mãn $w = \varepsilon(w) = 0$.

Ta chứng minh rằng $W = 0$. Nhóm $U$ có một phân hoạch thành $M$ và các liên hợp của $K$. Theo @prop:frbg-descriptions, có $|U : K| = |M|$ liên hợp, nên phân hoạch có $|M| + 1$ nhóm con. Nhóm $M$ không giữ cố định vectơ khác 0 nào trong $W$. Nếu $uKu^{-1}$ giữ cố định $w \in W$, thì $K$ giữ cố định $u^{-1}w$. Theo giả thiết $u^{-1}w = 0$, nên $w = 0$. Bây giờ @lem:frbg-partition-sum cho $|M|w = 0$ với mọi $w \in W$. Vì $|M|$ khác 0 trong $F$, ta được $W = 0$. Vậy $V = C_V(M)$.
:::

::: figure fig:frbg-fixed-vector {fig=a15-frbg-fixed-vector width=0.85}
Phân hoạch được dùng trong chứng minh, cho nhóm $U = A_4$ với $M = V_4$ và $K = \langle (1\ 2\ 3) \rangle$. Năm nhóm con chỉ giao nhau tại 1. Nếu ta lấy tổng của $uv$ trên từng nhóm con, mỗi phần tử $u \ne 1$ xuất hiện một lần, còn vectơ $v$ xuất hiện năm lần. Phần dư ra là $4v = |M|v$.
:::

::: example ex:frbg-fixed-vector (Giả thiết về đặc số)
Cho $U = A_4$, $M = V_4$ và $K = \langle (1\ 2\ 3) \rangle$.

1. Cho $U$ tác động lên $\mathbb{Q}^4$ bằng cách hoán vị các tọa độ, và cho $V$ là không gian con gồm các vectơ có tổng các tọa độ bằng 0. Không phải mọi phần tử của $M$ đều tác động như phép đồng nhất. Bổ đề bảo đảm có một vectơ khác 0 được $K$ giữ cố định, và $(1, 1, 1, -3)$ là một vectơ như thế.
2. Trên một trường đặc số 2, kết luận có thể sai. Cho $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$, và lấy nhóm các ma trận $\begin{pmatrix} a & b \\ 0 & a^{-1} \end{pmatrix}$ với $a \ne 0$ và $b$ trong $\mathbb{F}_4$. Nó có cấp 12. Các ma trận có $a = 1$ tạo thành một nhóm con chuẩn tắc $M$ cấp 4, và các ma trận đường chéo tạo thành một nhóm con $K$ cấp 3. Đây là một nhóm Frobenius. Bây giờ $K$ chỉ giữ cố định 0 trong $\mathbb{F}_4^2$, vì $\omega \ne 1$ và $\omega^{-1} \ne 1$. Nhưng $M$ không tác động như phép đồng nhất.
:::

## Định lý Thompson

::: theorem thm:frbg-thompson (Thompson) {lean="none: không có trong Mathlib, và định lý p-phần bù chuẩn tắc mà chứng minh dùng đến cũng không có"}
Cho $G$ là một nhóm hữu hạn có một tự đẳng cấu không có điểm bất động có cấp nguyên tố. Khi đó $G$ lũy linh.
:::

*Kế hoạch của chứng minh.* Lấy một phản ví dụ $G$ có cấp nhỏ nhất. Mọi phần nhỏ hơn mà $\alpha$ tác động lên đều lũy linh. Nếu có một nhóm con chuẩn tắc nằm giữa 1 và $G$ mà $\alpha$ biến thành chính nó, thì $G$ giải được. Trong trường hợp này, @lem:frbg-fixed-vector cho thấy mọi nhóm con Sylow đều chuẩn tắc. Nếu không có nhóm con nào như thế, ta lấy một nhóm con Sylow $P$ ứng với một số nguyên tố lẻ. Khi đó định lý Thompson trong Chương 5 rốt cuộc vẫn cho một nhóm con chuẩn tắc. @fig:frbg-thompson cho thấy các bước.

::: figure fig:frbg-thompson {fig=a15-frbg-thompson width=0.95}
Các bước của chứng minh. Từ bất biến có nghĩa là $\alpha$ biến nhóm con thành chính nó. Trong cả hai trường hợp, các bước kết thúc bằng một mâu thuẫn với cách chọn $G$.
:::

::: proof
Cho $\alpha$ là tự đẳng cấu và $r$ là cấp nguyên tố của nó. Ta gọi một nhóm con $S$ của $G$ là bất biến nếu $\alpha(S) = S$. Giả sử định lý sai, và cho $G$ là một phản ví dụ có cấp nhỏ nhất. Nói riêng, $G \ne 1$.

*Bước 1. Các nhóm nhỏ hơn.* Cho $S \ne G$ là một nhóm con bất biến. Thu hẹp của $\alpha$ trên $S$ không có điểm bất động. Cấp của nó là $r$, hoặc là 1, và khi đó $S = 1$. Theo cách chọn $G$, nhóm $S$ lũy linh. Cho $M \ne 1$ là một nhóm con chuẩn tắc bất biến. Theo phần 3 của @prop:frbg-automorphism, $\alpha$ cảm sinh một tự đẳng cấu không có điểm bất động của $G/M$. Vậy $G/M$ lũy linh với cùng lý do. Một nhóm con đặc trưng của $G$ luôn bất biến. Tổng quát hơn, một nhóm con đặc trưng của một nhóm con bất biến là bất biến.

*Bước 2. $G$ không giải được.* Giả sử $G$ giải được. Cho $V$ là một nhóm con nhỏ nhất trong số các nhóm con chuẩn tắc bất biến khác 1 của $G$. Nhóm con hoán tử $V'$ là nhóm con đặc trưng của $V$, nên nó là một nhóm con chuẩn tắc bất biến của $G$ (@lem:prim-characteristic). Nó khác $V$, vì $V$ giải được và $V \ne 1$. Do đó $V' = 1$. Cho $p$ là một ước nguyên tố của $|V|$. Các phần tử $v \in V$ có $v^p = 1$ tạo thành một nhóm con đặc trưng khác 1, nên nó là $V$. Vậy $V$ là một $p$-nhóm abel sơ cấp, tức là một không gian vectơ trên $\mathbb{F}_p$. Theo Bước 1, nhóm thương $G/V$ lũy linh. Ta chứng minh rằng mỗi nhóm con Sylow của $G$ đều chuẩn tắc.

Trước hết xét số nguyên tố $p$. Cho $P$ là một $p$-nhóm con Sylow của $G$. Nó chứa $p$-nhóm con chuẩn tắc $V$. Nhóm $P/V$ là một nhóm con Sylow của nhóm lũy linh $G/V$, nên nó chuẩn tắc (@thm:solv-finite-nilpotent). Do đó $P \trianglelefteq G$.

Bây giờ cho $q \ne p$ là một ước nguyên tố của $|G|$. Theo phần 2 của @prop:frbg-automorphism, có một $q$-nhóm con Sylow bất biến $Q$ của $G$. Thu hẹp của $\alpha$ trên $Q$ có cấp $r$ và không có điểm bất động. Vậy $U = Q \rtimes \langle \alpha \rangle$ là một nhóm Frobenius với hạt nhân $Q$ và phần bù $\langle \alpha \rangle$. Ở đây ta dùng việc $r$ là số nguyên tố. Nhóm $U$ tác động lên $V$: phần tử $x \in Q$ gửi $v$ tới $xvx^{-1}$, và $\alpha$ gửi $v$ tới $\alpha(v)$. Các ánh xạ này khớp với nhau, vì $\alpha(xvx^{-1}) = \alpha(x)\alpha(v)\alpha(x)^{-1}$. Chúng tuyến tính trên $\mathbb{F}_p$, và $p$ không phải là ước của $|Q|$. Hơn nữa $\langle \alpha \rangle$ chỉ giữ cố định phần tử 1 của $V$, tức là vectơ 0. Theo @lem:frbg-fixed-vector, $Q$ tác động lên $V$ như phép đồng nhất. Vậy mỗi phần tử của $Q$ giao hoán với mỗi phần tử của $V$.

Vì thế nhóm $QV$ là tích trực tiếp $Q \times V$, và $Q$ là $q$-nhóm con Sylow duy nhất của nó. Vậy $Q$ là nhóm con đặc trưng của $QV$. Nhưng $QV/V$ là một $q$-nhóm con Sylow của nhóm lũy linh $G/V$. Do đó $QV/V$ chuẩn tắc trong $G/V$, và $QV$ chuẩn tắc trong $G$. Theo @lem:prim-characteristic, $Q \trianglelefteq G$.

Mọi nhóm con Sylow của $G$ đều chuẩn tắc, nên $G$ lũy linh theo @thm:solv-finite-nilpotent. Điều này mâu thuẫn với cách chọn $G$.

*Bước 3. Các nhóm con chuẩn tắc bất biến chỉ là 1 và $G$.* Cho $M$ là một nhóm con chuẩn tắc bất biến với $1 \ne M \ne G$. Theo Bước 1, cả $M$ và $G/M$ đều lũy linh, nên chúng giải được. Vậy $G$ giải được (@thm:solv-closure), trái với Bước 2.

*Bước 4. Một $p$-phần bù chuẩn tắc.* Một nhóm có cấp là lũy thừa của một số nguyên tố là lũy linh. Vậy $|G|$ có ít nhất hai ước nguyên tố, và một trong số đó là lẻ. Gọi nó là $p$. Cho $P$ là $p$-nhóm con Sylow bất biến của $G$. Các nhóm con $J(P)$ và $Z(P)$ là nhóm con đặc trưng của $P$ (@prop:pgrp-thompson), nên chúng bất biến, và chúng khác 1. Chuẩn hóa tử hoặc tâm hóa tử của một nhóm con bất biến là bất biến. Vậy $N_G(J(P))$ và $C_G(Z(P))$ bất biến.

Giả sử $N_G(J(P)) = G$. Khi đó $J(P)$ là một nhóm con chuẩn tắc bất biến khác 1, nên $J(P) = G$ theo Bước 3. Nhưng $G$ không phải là một $p$-nhóm. Giả sử $C_G(Z(P)) = G$. Khi đó $Z(P)$ chuẩn tắc trong $G$, và ta gặp cùng một mâu thuẫn. Vậy cả hai nhóm đều khác $G$, và chúng lũy linh theo Bước 1. Một nhóm lũy linh có một $p$-phần bù chuẩn tắc, đó là tích của các nhóm con Sylow của nó ứng với các số nguyên tố khác.

Vì $p$ lẻ, ta áp dụng được định lý $p$-phần bù chuẩn tắc của Thompson (@thm:fusn-thompson): nếu $N_G(J(P))$ và $C_G(Z(P))$ có các $p$-phần bù chuẩn tắc, thì $G$ cũng có. Cho $K$ là $p$-phần bù chuẩn tắc của $G$. Nó gồm mọi phần tử của $G$ có cấp nguyên tố cùng nhau với $p$. Vậy $K$ là nhóm con đặc trưng của $G$, và nó là một nhóm con chuẩn tắc bất biến. Ta có $K \ne G$ vì $p$ là ước của $|G|$. Ta có $K \ne 1$ vì $G$ không phải là một $p$-nhóm. Điều này mâu thuẫn với Bước 3.
:::

Định lý $p$-phần bù chuẩn tắc của Thompson sai với $p = 2$. Trong $S_4$, 2-nhóm con Sylow $P$ là nhị diện cấp 8. Ở đây $J(P) = P$, và cả chuẩn hóa tử của $J(P)$ lẫn tâm hóa tử của $Z(P)$ đều bằng $P$. Chúng là các 2-nhóm, nhưng $S_4$ không có 2-phần bù chuẩn tắc. Đó là lý do Bước 4 chọn một số nguyên tố lẻ.

::: corollary cor:frbg-kernel (Các hạt nhân Frobenius) {lean="none: các nhóm Frobenius không có trong Mathlib"}
Hạt nhân của một nhóm Frobenius là lũy linh.
:::

::: proof
Cho $h$ là một phần tử có cấp nguyên tố trong phần bù. Nó tồn tại vì $H \ne 1$. Phép liên hợp bởi $h$ là một tự đẳng cấu không có điểm bất động của $N$ theo @prop:frbg-descriptions. Cấp của nó bằng cấp của $h$, vì $N \ne 1$. Bây giờ dùng @thm:frbg-thompson.
:::

Vậy một hạt nhân là tích trực tiếp của các nhóm con Sylow của nó, và $H$ tác động không có điểm bất động lên mỗi nhóm con ấy. Khi đó $|H|$ là ước của $|P| - 1$ với mỗi nhóm con Sylow $P \ne 1$ của $N$. Điều này giới hạn các cấp có thể có mạnh hơn nhiều so với điều kiện về $|N| - 1$. Ví dụ, cho $|N| = 12$. Khi đó $|H|$ là ước của $4 - 1$ và của $3 - 1$, và $H = 1$. Vậy không có hạt nhân nào có cấp 12.

## Có cần cấp là số nguyên tố không?

Với các tự đẳng cấu có cấp là hợp số, định lý sai.

::: example ex:frbg-order-75 (Một tự đẳng cấu không có điểm bất động cấp bốn)
Cho $V = \mathbb{F}_5^2$, và lấy các ma trận
$$
c = \begin{pmatrix} 0 & 4 \\ 1 & 4 \end{pmatrix}, \qquad a = \begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix}
$$
trên $\mathbb{F}_5$. Khi đó $c^3 = 1$, $a^2 = -1$ và $aca^{-1} = c^{-1}$. Nhóm $G = V \rtimes \langle c \rangle$ có cấp 75. Nó không lũy linh, vì $c$ không giao hoán với các phần tử của $V$. Ánh xạ $\alpha(v, c^k) = (av, c^{-k})$ là một tự đẳng cấu cấp 4 của $G$. Giả sử nó giữ cố định $(v, c^k)$. Khi đó $c^{2k} = 1$, nên $c^k = 1$. Ngoài ra $av = v$, nên $v = a^2v = -v$, và ta được $v = 0$. Vậy $\alpha$ không có điểm bất động. Bình phương của nó $(v, c^k) \mapsto (-v, c^k)$ giữ cố định ba lũy thừa của $c$. Trong chứng minh trên, Bước 2 không còn đúng với $q = 3$: nhóm $\langle c \rangle \rtimes \langle \alpha \rangle$ không phải là một nhóm Frobenius.
:::

Điều gì vẫn đúng? Một nhóm hữu hạn có một tự đẳng cấu không có điểm bất động, với cấp bất kỳ, thì giải được. Rowley suy ra điều này từ định lý phân loại các nhóm đơn hữu hạn [@rowley1995]. Với một cấp nguyên tố $r$, ta biết nhiều hơn. Higman chứng minh rằng lớp lũy linh của $G$ bị chặn bởi một số chỉ phụ thuộc vào $r$ [@higman1957]. Với $r = 2$, cận này là 1, và với $r = 3$, nó là 2.

::: check chk:frbg-nilpotent
1. Cho $S_3$ tác động lên $\mathbb{Q}^3$ bằng cách hoán vị các tọa độ, và cho $V$ là không gian con gồm các vectơ có tổng các tọa độ bằng 0. Tìm một vectơ khác 0 trong $V$ được phần bù $\langle (1\ 2) \rangle$ giữ cố định.
2. Có nhóm Frobenius nào với $|N| = 45$ và $|H| > 1$ không? $H$ có thể có những cấp nào?
3. Chứng minh của @thm:frbg-thompson dùng việc cấp của $\alpha$ là số nguyên tố ở chỗ nào?
:::
