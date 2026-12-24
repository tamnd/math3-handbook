---
title: "Tiêu chuẩn bất khả quy Mackey"
source: content/A8-representations-of-finite-groups/06-mackey-theory/03-mck-criterion.md
source_hash: "e7f6eae6"
translator: agent
reviewed_by: ""
---

Một đặc trưng cảm sinh là bất khả quy khi chuẩn của nó bằng $1$. Với $K = H$, @cor:mck-intertwining viết chuẩn thành một tổng các số hạng theo các lớp kép $HsH$, và mỗi số hạng là một số nguyên không nhỏ hơn $0$. Vậy chuẩn bằng $1$ khi và chỉ khi có đúng một số hạng bằng $1$ và các số hạng còn lại triệt tiêu.

## Tiêu chuẩn

Với $s \in G$, đặt $H_s = H \cap sHs^{-1}$. Hai hàm lớp trên một nhóm là rời nhau khi tích trong của chúng bằng $0$. Với các đặc trưng, điều này có nghĩa là chúng không có thành phần bất khả quy chung nào.

::: theorem thm:mck-criterion (Tiêu chuẩn bất khả quy Mackey) {lean="none: chứng minh cần việc phân tích một biểu diễn cảm sinh rồi hạn chế theo các lớp kép, điều mà Mathlib chưa có, và được để lại cho một lượt sau"}
Cho $\psi$ là một đặc trưng của $H$. Khi đó $\operatorname{Ind}_H^G\psi$ bất khả quy khi và chỉ khi cả hai điều sau đều đúng:

1. $\psi$ bất khả quy;
2. với mỗi $s \in G$ mà $s \notin H$, các đặc trưng $\operatorname{Res}_{H_s}{}^s\psi$ và $\operatorname{Res}_{H_s}\psi$ là rời nhau.
:::

Ta gọi kết quả này là **tiêu chuẩn bất khả quy Mackey**.

::: proof
Cho $s \notin H$. Khi đó $HsH \ne H$, nên ta có thể chọn một hệ đại diện $S$ của $H \backslash G/H$ với $1 \in S$ và $s \in S$. Theo @cor:mck-intertwining với $K = H$ và $\varphi = \psi$,
$$ \langle \operatorname{Ind}\psi, \operatorname{Ind}\psi \rangle_G = \langle \psi, \psi \rangle_H + \sum_{t \in S,\ t \ne 1}\langle \operatorname{Res}_{H_t}{}^t\psi, \operatorname{Res}_{H_t}\psi \rangle_{H_t}. $$
Mỗi số hạng là tích trong của hai đặc trưng, nên theo @cor:chor-multiplicity nó là một số nguyên không nhỏ hơn $0$. Số hạng đầu tiên không nhỏ hơn $1$, vì $\psi \ne 0$.

Giả sử $\operatorname{Ind}\psi$ bất khả quy. Khi đó tổng bằng $1$ (@thm:chor-irreducibility), nên $\langle \psi, \psi \rangle = 1$ và mọi số hạng khác đều bằng $0$, kể cả số hạng ứng với $t = s$. Điều này cho 1 và 2.

Ngược lại, giả sử 1 và 2 đúng. Cố định một hệ $S$ với $1 \in S$. Mỗi $t \in S$ với $t \ne 1$ nằm ngoài $H$, nên số hạng của nó bằng $0$ theo 2. Số hạng đầu tiên bằng $1$ theo 1. Vậy chuẩn bằng $1$, và $\operatorname{Ind}\psi$ bất khả quy.
:::

Trong thực hành, ta kiểm tra điều kiện 2 cho một $s$ trong mỗi lớp kép khác $H$. Chứng minh cho thấy như vậy là đủ.

Ví dụ đầu tiên có $H$ không chuẩn tắc. Cho $H = \{1, (1\ 2)\}$ trong $S_3$, và cho $\varepsilon$ là đặc trưng dấu của nó. Với $s = (1\ 3)$, $sHs^{-1} = \{1, (2\ 3)\}$, nên $H_s = 1$. Trên nhóm tầm thường, cả hai thu hẹp đều là đặc trưng tầm thường, và chúng không rời nhau. Vậy $\operatorname{Ind}\varepsilon$ khả quy, đúng như Chương 5 đã tìm ra: $\operatorname{Ind}\varepsilon = \operatorname{sgn} + \chi$. Điều tương tự xảy ra với mọi $\psi$ mà $H_s = 1$ với một $s \notin H$ nào đó: đặc trưng cảm sinh là khả quy.

## Nhóm con chuẩn tắc

Khi $H$ chuẩn tắc, $H_s = H$ với mọi $s$, và tiêu chuẩn trở thành một phép thử trên các liên hợp ${}^s\psi$, là các đặc trưng của $H$ (Mục 6.2).

::: proposition prop:mck-normal-criterion (Tiêu chuẩn cho một nhóm con chuẩn tắc) {lean="none: chứng minh cần việc phân tích một biểu diễn cảm sinh rồi hạn chế theo các lớp kép, điều mà Mathlib chưa có, và được để lại cho một lượt sau"}
Cho $H$ là một nhóm con chuẩn tắc của $G$, và cho $\psi$ là một đặc trưng của $H$. Khi đó $\operatorname{Ind}_H^G\psi$ bất khả quy khi và chỉ khi $\psi$ bất khả quy và ${}^s\psi \ne \psi$ với mỗi $s \in G$ mà $s \notin H$.
:::

::: proof
Vì $H$ chuẩn tắc, $sHs^{-1} = H$, và $H_s = H$. Nếu $\psi$ bất khả quy thì ${}^s\psi$ cũng vậy, và hai đặc trưng bất khả quy là rời nhau khi và chỉ khi chúng khác nhau (@thm:chor-orthogonality). Vậy điều kiện 2 của @thm:mck-criterion nói rằng ${}^s\psi \ne \psi$ với $s \notin H$.
:::

Tập các $s$ với ${}^s\psi = \psi$ là một nhóm con chứa $H$, đó là nhóm quán tính của Mục 6.4. Mệnh đề nói rằng, với $\psi$ bất khả quy, $\operatorname{Ind}\psi$ bất khả quy khi và chỉ khi nhóm con này bằng $H$. Đây là khẳng định của @exr:indr-normal-restriction.

## Ba ví dụ

Nhóm nhị diện. Cho $D_n = \langle r, s \rangle$ tác động lên $n$-giác, với các đặc trưng tuyến tính $\lambda_k(r^j) = \zeta^{jk}$ của $C_n = \langle r \rangle$, trong đó $\zeta = e^{2\pi i/n}$. Vì $s^{-1}rs = r^{-1}$,
$$ {}^s\lambda_k(r^j) = \lambda_k(r^{-j}) = \lambda_{-k}(r^j), $$
nên ${}^s\lambda_k = \lambda_{-k}$. Đặc trưng này khác $\lambda_k$ khi và chỉ khi $2k \not\equiv 0 \pmod n$. Vậy $\operatorname{Ind}\lambda_k$ bất khả quy với các $k$ này, đúng như Chương 5 đã tìm ra bằng cách tính chuẩn của nó. Với $n = 5$, phép phản xạ ghép $\lambda_1$ với $\lambda_4$ và $\lambda_2$ với $\lambda_3$, và chỉ giữ cố định $\lambda_0$ (@fig:mck-criterion).

::: figure fig:mck-criterion {fig=a8-mck-criterion width=0.8}
Năm đặc trưng tuyến tính $\lambda_k$ của $C_5$, được vẽ bằng các giá trị $\lambda_k(r) = \zeta^k$ trên đường tròn đơn vị. Một phép phản xạ $s$ của $D_5$ biến $\lambda_k$ thành $\lambda_{-k}$, ảnh đối xứng qua trục thực. Các cặp $\{\lambda_1, \lambda_4\}$ và $\{\lambda_2, \lambda_3\}$ cho hai đặc trưng bất khả quy bậc $2$, còn điểm bất động $\lambda_0$ không cho đặc trưng nào.
:::

Nhóm quaternion. Cho $Q_8 = \{\pm 1, \pm i, \pm j, \pm k\}$, và cho $H = \langle i \rangle$, một nhóm con chuẩn tắc cấp $4$. Cho $\lambda$ là đặc trưng trung thành của $H$ với $\lambda(i) = i$. Vì $j^{-1}ij = -i$,
$$ {}^j\lambda(i) = \lambda(-i) = -i \ne \lambda(i). $$
Vậy $\operatorname{Ind}_H^{Q_8}\lambda$ bất khả quy bậc $2$. Đó là đặc trưng bậc $2$ của $Q_8$ trong @prop:ctab-d4-q8.

Nhóm cấp $20$. Trong $F_{20}$, nhóm các ánh xạ $x \mapsto ax + b$ của $\mathbb{Z}/5$, cho $T$ là nhóm các phép tịnh tiến, với $\theta(x \mapsto x + b) = \zeta^b$ và $\zeta = e^{2\pi i/5}$. Cho $s$ là $x \mapsto 2x$. Khi đó $s^{-1}(x \mapsto x + 1)s$ là $x \mapsto x + 3$, vì $3 \cdot 2 = 6 \equiv 1$. Vậy ${}^s\theta(x \mapsto x + 1) = \zeta^3 \ne \zeta$. Một ánh xạ $x \mapsto ax + b$ với $a \ne 1$ biến $\theta$ thành đặc trưng có giá trị $\zeta^{a^{-1}}$ tại $x \mapsto x + 1$, và đặc trưng này khác $\theta$. Vậy $\operatorname{Ind}_T^{F_{20}}\theta$ bất khả quy bậc $4$, đó là hàng cuối của bảng trong Chương 5.

::: check chk:mck-criterion
1. Cho $H$ là một nhóm con chỉ số $2$ trong $G$. Chứng minh rằng $\operatorname{Ind}_H^G\psi$ bất khả quy khi và chỉ khi $\psi$ bất khả quy và ${}^s\psi \ne \psi$ với một $s \notin H$.
2. Trong $D_6$, với những $k$ nào thì $\operatorname{Ind}_{C_6}^{D_6}\lambda_k$ bất khả quy?
3. Cho $H \ne G$ và $\psi = 1$. Chứng minh rằng $\operatorname{Ind}_H^G 1$ không bao giờ bất khả quy.
:::
