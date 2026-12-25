---
title: "Nhóm Frobenius"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/06-bpq-frobenius.md
source_hash: "756cd938"
translator: agent
reviewed_by: ""
---

Các đặc trưng còn chứng minh được một định lý thứ hai về cấu trúc của nhóm. Trong $F_{20}$, các ánh xạ $x \mapsto ax$ tạo thành một nhóm con $H$ cấp $4$, và các phép tịnh tiến $x \mapsto x + b$ lấp đầy phần còn lại của $F_{20}$ cùng với các liên hợp của $H$. Các phép tịnh tiến tạo thành một nhóm con chuẩn tắc. Năm 1901, Frobenius đã chứng minh rằng điều này luôn xảy ra khi các liên hợp của một nhóm con chỉ giao nhau tại $1$ [@frobenius1901].

## Định nghĩa

::: definition def:bpq-frobenius-group (Nhóm Frobenius)
Một **nhóm Frobenius** là một nhóm hữu hạn $G$ cùng với một nhóm con $H$, trong đó $1 \ne H \ne G$ và $H \cap gHg^{-1} = 1$ với mọi $g \in G$ mà $g \notin H$. Nhóm con $H$ là một **phần bù Frobenius**. Tập
$$ N = \Bigl(G \setminus \bigcup_{g \in G} gHg^{-1}\Bigr) \cup \{1\} $$
là **hạt nhân Frobenius**.
:::

::: lean def:bpq-frobenius-group
:::

Các nhóm Frobenius đến từ các tác động. Cho $G$ tác động bắc cầu lên một tập $X$ với $|X| > 1$, sao cho không có phần tử nào khác $1$ giữ cố định hai điểm, và có một phần tử khác $1$ giữ cố định một điểm. Gọi $H$ là nhóm con ổn định của $x \in X$. Với $g \notin H$, nhóm $gHg^{-1}$ là nhóm con ổn định của $gx \ne x$. Vậy $H \cap gHg^{-1}$ giữ cố định hai điểm và bằng $1$. Khi đó $G$ là một nhóm Frobenius, và $N$ gồm $1$ và các phần tử không giữ cố định điểm nào.

1. $S_3$ trên ba điểm, với $H = \langle (1\ 2) \rangle$. Hạt nhân là $A_3$.
2. $A_4$ trên bốn điểm, với $H = \langle (1\ 2\ 3) \rangle$. Một $3$-chu trình giữ cố định một điểm, và $(1\ 2)(3\ 4)$ không giữ cố định điểm nào. Hạt nhân là $V_4$.
3. Các ánh xạ $x \mapsto ax + b$ của một trường hữu hạn $\mathbb{F}_q$, với $a$ thuộc một nhóm con $A \ne 1$ của $\mathbb{F}_q^\times$. Một ánh xạ với $a \ne 1$ giữ cố định đúng một điểm $b/(1 - a)$, và một phép tịnh tiến với $b \ne 0$ không giữ cố định điểm nào. Vậy $H = \{x \mapsto ax\}$, và hạt nhân là nhóm các phép tịnh tiến. Với $q = 5$ và $A = \mathbb{F}_5^\times$, đây là $F_{20}$.

@fig:bpq-frobenius cho thấy $F_{20}$. @fig:bpq-a4 cho thấy $A_4$ dưới dạng các phép quay của một tứ diện. Ở đó $H$ quay quanh trục đi qua một đỉnh, và hạt nhân gồm $1$ và các phép quay nửa vòng quanh ba trục đi qua trung điểm của các cạnh đối diện.

::: figure fig:bpq-frobenius {fig=a8-bpq-frobenius width=0.95}
Nhóm $F_{20}$ tác động lên $\mathbb{Z}/5$. Bên trái: ngũ giác của năm điểm, với các mũi tên cho ánh xạ $x \mapsto 2x$ của $H$, ánh xạ này giữ cố định $0$. Mỗi liên hợp của $H$ giữ cố định một điểm, và các phép tịnh tiến không giữ cố định điểm nào. Bên phải: $20$ phần tử, chia thành $1$, $3$ phần tử khác $1$ của mỗi liên hợp trong năm liên hợp của $H$, và $4$ phép tịnh tiến khác $1$. Cùng với $1$, các phép tịnh tiến tạo thành hạt nhân $N$ cấp $5$.
:::

::: figure fig:bpq-a4 {fig=a8-bpq-a4 width=0.7}
Nhóm $A_4$ dưới dạng các phép quay của một tứ diện đều. Phần bù $H$ cấp $3$ quay quanh trục đi qua đỉnh trên cùng và tâm của mặt đối diện. Hạt nhân $V_4$ gồm $1$ và ba phép quay nửa vòng quanh các trục đi qua trung điểm của các cạnh đối diện.
:::

## Đếm hạt nhân

Cho $G$ là một nhóm Frobenius với phần bù $H$ và hạt nhân $N$, và đặt $n = [G : H]$. Nếu $g \notin H$, thì $gHg^{-1} \cap H = 1 \ne H$, nên $g$ không chuẩn hóa $H$. Vậy $N_G(H) = H$, và $H$ có $n$ liên hợp. Hai liên hợp khác nhau $xHx^{-1} \ne yHy^{-1}$ giao nhau tại $1$, vì $y^{-1}x \notin H$. Vậy các liên hợp chứa $n(|H| - 1)$ phần tử khác $1$, và
$$ |N| = |G| - n(|H| - 1) = n . $$
Vậy $|N||H| = |G|$, và $N \cap H = 1$. Nhưng chưa rõ $N$ có đóng với phép nhân hay không.

::: theorem thm:bpq-frobenius-kernel (Định lý Frobenius) {lean="none: định lý Frobenius về hạt nhân không có trong Mathlib, và chứng minh bằng đặc trưng của nó dài nên được để lại cho một lượt sau"}
Hạt nhân $N$ của một nhóm Frobenius $G$ với phần bù $H$ là một nhóm con chuẩn tắc, với $G = NH$ và $N \cap H = 1$.
:::

::: proof
Trước hết cho $\beta$ là một hàm lớp trên $H$, và tính $\operatorname{Ind}_H^G\beta$ theo @def:indr-induced-character. Lấy $h \in H$ với $h \ne 1$. Nếu $x^{-1}hx \in H$, thì $x^{-1}hx \in H \cap x^{-1}Hx$ khác $1$, nên $x \in H$. Vậy tổng chạy trên các $x \in H$, mỗi phần tử cho một số hạng $\beta(h)$, và $\operatorname{Ind}_H^G\beta(h) = \beta(h)$. Một phần tử $g \ne 1$ của $N$ không có liên hợp nào trong $H$, nên $\operatorname{Ind}_H^G\beta(g) = 0$.

Lấy $\psi \in \operatorname{Irr}(H)$, và đặt
$$ \theta = \operatorname{Ind}_H^G\bigl(\psi - \psi(1)1_H\bigr) + \psi(1)1_G . $$
Đây là một hiệu của các đặc trưng theo @thm:indr-induced-character. Tại $1$ nó nhận giá trị $n \cdot 0 + \psi(1) = \psi(1)$. Tại $h \in H$ với $h \ne 1$, nó nhận giá trị $\psi(h) - \psi(1) + \psi(1) = \psi(h)$. Trên $N$ nó nhận giá trị $\psi(1)$. Mỗi phần tử khác $1$ nằm trong $N$ hoặc trong đúng một liên hợp của $H$. Trên $N$, tổng của $|\theta|^2$ là $n\psi(1)^2$. Trên mỗi liên hợp của $H$, bỏ đi $1$, tổng đó là $|H| - \psi(1)^2$, vì $\langle \psi, \psi \rangle = 1$. Vậy
$$ \sum_{g \in G} |\theta(g)|^2 = n\psi(1)^2 + n\bigl(|H| - \psi(1)^2\bigr) = |G| , $$
và $\langle \theta, \theta \rangle = 1$. Vì $\theta(1) > 0$, $\theta$ bất khả quy theo @prop:chor-virtual-irreducible. Ký hiệu nó là $\theta_\psi$.

Gọi $K$ là giao của các hạt nhân của các $\theta_\psi$, một nhóm con chuẩn tắc theo @prop:ctab-kernel. Mỗi $\theta_\psi$ bằng $\theta_\psi(1)$ trên $N$, nên $N \subseteq K$. Lấy $g \notin N$, khi đó $g$ liên hợp với một $h \in H$ nào đó với $h \ne 1$. Nếu $\psi(h) = \psi(1)$ với mọi $\psi \in \operatorname{Irr}(H)$, thì các cột của $h$ và $1$ trong bảng của $H$ cho $\sum_\psi \psi(1)\psi(h) = |H| \ne 0$, trái với @thm:ctab-column-orthogonality. Vậy $\theta_\psi(h) \ne \theta_\psi(1)$ với một $\psi$ nào đó, và $g \notin K$. Vậy $N = K$. Cuối cùng $|NH| = |N||H| = |G|$ vì $N \cap H = 1$, nên $G = NH$.
:::

Như vậy **hạt nhân Frobenius** là một nhóm con chuẩn tắc nhận $H$ làm một phần bù. Với $F_{20}$, gọi $\psi$ là đặc trưng của $H \cong C_4$ với $\psi(x \mapsto 2x) = i$. Trên các lớp của $1$, $x + 1$, $4x$, $2x$ và $3x$, với các cỡ $1, 4, 5, 5, 5$, đặc trưng $\theta_\psi$ nhận các giá trị $1, 1, -1, i, -i$. Chuẩn của nó là $(1 + 4 + 5 + 5 + 5)/20 = 1$. Nó là đặc trưng tuyến tính $\chi_1$ của Chương 5, và hạt nhân của nó là nhóm các phép tịnh tiến.

Các đặc trưng $\theta_\psi$ bằng $\psi(1)$ trên $N$, nên chúng đến từ $G/N \cong H$. Các đặc trưng còn lại của $G$ đòi hỏi nhiều công sức hơn. Lấy các ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_7$ với $a \in \{1, 2, 4\}$, một nhóm Frobenius cấp $21$ với $|H| = 3$. Tổng cộng $7$ liên hợp của $H$ chứa $7 \cdot 2 = 14$ phần tử khác $1$, và hạt nhân chứa $21 - 14 = 7$ phần tử còn lại. Nhóm có $5$ lớp: $\{1\}$, hai lớp gồm $3$ phép tịnh tiến, $7$ ánh xạ với $a = 2$ và $7$ ánh xạ với $a = 4$. Ba đặc trưng $\theta_\psi$ là tuyến tính. Hai đặc trưng còn lại có tổng bình phương các bậc bằng $21 - 3 = 18$, và mỗi bậc chia hết $21$ theo @thm:bpq-degree-divides. Vậy cả hai đều có bậc $3$.

Chứng minh không bao giờ chỉ ra trực tiếp rằng tích của hai phần tử của $N$ nằm trong $N$. Nó tìm $N$ như một giao của các hạt nhân của các đặc trưng. Điều kiện về các liên hợp của $H$ đi vào qua chuẩn của $\theta_\psi$. Chưa có chứng minh nào của định lý Frobenius mà không dùng đặc trưng. Các chứng minh chỉ dùng lý thuyết nhóm chỉ bao quát những trường hợp đặc biệt, chẳng hạn khi phần bù giải được hoặc khi phần bù có cấp chẵn.

::: check chk:bpq-frobenius
1. Chứng minh rằng $D_5$ là một nhóm Frobenius, với một phép phản xạ sinh ra $H$. Hạt nhân của nó là gì?
2. Nhóm $S_4$, tác động lên bốn điểm, có phải là một nhóm Frobenius với $H = S_3$ không?
3. Với $A_4$ và $H = \langle (1\ 2\ 3) \rangle$, tính $\theta_\psi$ với $\psi((1\ 2\ 3)) = \omega$.
:::
