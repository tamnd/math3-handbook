---
title: "Định lý Frobenius-Wielandt"
source: content/A15-finite-group-theory/06-frobenius-groups/03-frbg-theorem.md
source_hash: "1a3efb66"
translator: agent
reviewed_by: ""
---

Trong $S_4$, cho $H$ là một nhóm nhị diện cấp 8. Nó là một 2-nhóm con Sylow, và nó có ba liên hợp. Hai liên hợp khác nhau giao nhau theo nhóm $V_4$ gồm phép đồng nhất và các tích của hai chuyển vị rời nhau. Vậy $S_4$ không phải là một nhóm Frobenius với phần bù $H$. Nhưng các giao này không phải là tùy ý. Chúng đều nằm trong $V_4$, một nhóm con chuẩn tắc của $H$. Có còn một thứ gì đó giống như hạt nhân không?

## Định lý

::: theorem thm:frbg-frobenius-wielandt (Định lý Frobenius-Wielandt) {lean="none: định lý của Frobenius về hạt nhân không có trong Mathlib, và đây là một tổng quát hóa của nó"}
Cho $H$ là một nhóm con thực sự của một nhóm hữu hạn $G$, và cho $M$ là một nhóm con chuẩn tắc của $H$. Giả sử
$$
H \cap gHg^{-1} \le M \quad \text{với mọi } g \in G \setminus H .
$$ {#eq:frbg-wielandt-condition}
Khi đó $G$ có đúng một nhóm con chuẩn tắc $N$ với $G = NH$ và $N \cap H = M$. Đó là tập
$$
N = G \setminus \bigcup_{g \in G} g(H \setminus M)g^{-1} .
$$ {#eq:frbg-wielandt-kernel}
:::

Đây là **định lý Frobenius-Wielandt**. Với $M = 1$ và $H \ne 1$, điều kiện nói rằng $G$ là một nhóm Frobenius với phần bù $H$, và ta được @thm:bpq-frobenius-kernel. Với $M = H$, điều kiện không đòi hỏi gì, và $N = G$. Các trường hợp thú vị nằm giữa hai trường hợp này. Nhóm thương $G/N$ đẳng cấu với $H/M$. Vậy một điều kiện trên một nhóm con $H$ cho ta một nhóm thương của cả nhóm.

*Kế hoạch của chứng minh.* Ta mở rộng mỗi đặc trưng bất khả quy $\psi$ của $H/M$ thành một đặc trưng bất khả quy $\theta_\psi$ của $G$. Để làm việc này, ta cảm sinh hiệu $\psi - \psi(1)1_H$, bằng 0 trên $M$, rồi cộng thêm hằng số $\psi(1)$. Điều kiện @eq:frbg-wielandt-condition được dùng đến vì nó làm cho hàm cảm sinh dễ tính. Hạt nhân chung của mọi $\theta_\psi$ là tập trong @eq:frbg-wielandt-kernel. Trường hợp $M = 1$ là chứng minh trong A8.

::: proof
Đặt $D = H \setminus M$, $n = |G : H|$ và $S = G \setminus \bigcup_g gDg^{-1}$. Trường hợp $M = H$ cũng được tính đến, và khi đó $D$ là tập rỗng.

*Bước 1. Cỡ của $S$.* Nhóm con $M$ chuẩn tắc trong $H$, nên $hDh^{-1} = D$ với $h \in H$. Do đó $gDg^{-1}$ chỉ phụ thuộc vào lớp kề $gH$. Cho $g \notin H$. Khi đó $D \cap gDg^{-1}$ nằm trong $H \cap gHg^{-1}$, nên nằm trong $M$ theo giả thiết. Nhưng $D$ không chứa phần tử nào của $M$. Vậy $D \cap gDg^{-1}$ là tập rỗng. Vì thế $n$ lớp kề của $H$ cho $n$ tập đôi một rời nhau, mỗi tập có $|H| - |M|$ phần tử, và
$$
|S| = |G| - n(|H| - |M|) = n|M| .
$$ {#eq:frbg-wielandt-size}

*Bước 2. $S \cap H = M$.* Theo định nghĩa, $S$ không chứa phần tử nào của $D$. Cho $m \in M$, và giả sử $m = gdg^{-1}$ với $d \in D$. Nếu $g \in H$, thì $m \in D$, và điều này sai. Nếu $g \notin H$, thì $d = g^{-1}mg$ nằm trong $H \cap g^{-1}Hg$. Nhóm này nằm trong $M$ theo giả thiết, còn $d \notin M$, mâu thuẫn. Vậy $M \subseteq S$.

*Bước 3. Một hàm lớp trên $G$.* Cho $\psi$ là một đặc trưng bất khả quy của $H$ có hạt nhân chứa $M$. Đó chính là các đặc trưng bất khả quy của $H/M$. Hàm lớp $\beta = \psi - \psi(1)1_H$ trên $H$ bằng 0 trên $M$. Ta khẳng định rằng
$$
\operatorname{Ind}_H^G\beta = 0 \text{ trên } S, \qquad \operatorname{Ind}_H^G\beta = \beta \text{ trên } D .
$$
Dùng công thức của @def:indr-induced-character. Giá trị tại $g$ là tổng của mọi $\beta(x^{-1}gx)$ với $x \in G$ và $x^{-1}gx \in H$, chia cho $|H|$. Chỉ các số hạng với $x^{-1}gx \in D$ mới khác 0. Nếu $g \in S$, không có $x$ nào như thế. Nếu $g \in D$ và $x^{-1}gx \in D$, thì $g \in D \cap xDx^{-1}$, và theo Bước 1 ta có $x \in H$. Mọi số hạng với $x \in H$ có cùng giá trị $\beta(g)$, và có $|H|$ số hạng như thế. Khẳng định được chứng minh.

Bây giờ đặt $\theta = \operatorname{Ind}_H^G\beta + \psi(1)1_G$. Theo @thm:indr-induced-character, đây là một hiệu của hai đặc trưng của $G$. Nó nhận giá trị $\psi(1)$ trên $S$, và nó bằng $\psi$ trên $D$.

*Bước 4. $\theta$ là một đặc trưng bất khả quy.* Trên $M$, đặc trưng $\psi$ là hằng với giá trị $\psi(1)$. Theo các hệ thức trực giao trong $H$ (@thm:chor-orthogonality), tổng của $|\psi|^2$ trên $D$ là $|H| - |M|\psi(1)^2$. Tổng của $|\theta|^2$ trên mỗi liên hợp của $D$ cũng là số này. Theo @eq:frbg-wielandt-size,
$$
\sum_{g \in G} |\theta(g)|^2 = n|M|\psi(1)^2 + n(|H| - |M|\psi(1)^2) = n|H| = |G| .
$$
Vậy $\langle \theta, \theta \rangle_G = 1$. Ngoài ra $\theta(1) = \psi(1) > 0$, vì $1 \in M \subseteq S$. Theo @prop:chor-virtual-irreducible, $\theta$ là một đặc trưng bất khả quy. Gọi nó là $\theta_\psi$.

*Bước 5. Hạt nhân chung.* Cho $N$ là giao của các hạt nhân của mọi $\theta_\psi$. Nó là một nhóm con chuẩn tắc của $G$ (@prop:ctab-kernel). Mỗi $\theta_\psi$ có giá trị $\theta_\psi(1)$ trên $S$, nên $S \subseteq N$. Ngược lại, cho $g \notin S$. Khi đó $g$ liên hợp với một $d \in D$ nào đó. Ảnh của $d$ trong $H/M$ khác 1. Nếu $\psi(d) = \psi(1)$ với mọi $\psi$, thì tổng của $\psi(1)\psi(d)$ trên các đặc trưng bất khả quy của $H/M$ bằng $|H/M|$. Nhưng theo @thm:ctab-column-orthogonality, tổng này bằng 0. Vậy $\theta_\psi(g) = \psi(d) \ne \psi(1)$ với một $\psi$ nào đó, và $g \notin N$. Do đó $N = S$.

*Bước 6. Các tính chất của $N$.* Ta có $N \cap H = M$ theo Bước 2. Vậy $|NH| = |N||H|/|M| = n|H| = |G|$, và $G = NH$.

*Bước 7. Tính duy nhất.* Cho $K$ là một nhóm con chuẩn tắc với $G = KH$ và $K \cap H = M$. Khi đó $K \cap gDg^{-1} = g(K \cap D)g^{-1}$ là tập rỗng với mỗi $g$, nên $K \subseteq S$. Vì $|K| = |G||M|/|H| = n|M| = |S|$, ta được $K = S = N$.
:::

@fig:frbg-wielandt cho thấy các tập trong chứng minh cho $S_4$.

::: figure fig:frbg-wielandt {fig=a15-frbg-wielandt width=0.8}
24 phần tử của $S_4$. Khung đậm chứa nhóm nhị diện $H$ cấp 8. Phần dưới của nó là $M = V_4$, và phần trên là $H \setminus M$. Ba hàng đầu là ba liên hợp của $H \setminus M$. Các ô được tô màu không nằm trong liên hợp nào trong số đó, và chúng tạo thành nhóm con chuẩn tắc $N = A_4$.
:::

::: example ex:frbg-wielandt-s4 (Nhóm đối xứng trên bốn điểm)
Cho $G = S_4$, cho $H$ là một nhóm con nhị diện cấp 8, và cho $M = V_4$. Tập $H \setminus M$ chứa hai chuyển vị và hai 4-chu trình. Ba liên hợp của nó chứa 6 chuyển vị và 6 chu trình độ dài 4. Phần còn lại là $N = A_4$, với $|N| = 3 \cdot 4 = 12$. Nhóm $H/M$ có cấp 2. Cho $\psi$ là đặc trưng khác 1 của nó. Khi đó $\theta_\psi$ bằng 1 trên $A_4$ và bằng $-1$ ở ngoài $A_4$. Đó chính là đặc trưng dấu.
:::

Trong ví dụ này, $M$ chuẩn tắc trong $G$, và định lý không nói gì nhiều hơn định lý của Frobenius cho $G/M \cong S_3$. Ví dụ tiếp theo thì khác.

::: example ex:frbg-wielandt-eight (Một nhóm đơn với một phần bên ngoài)
Cho $G$ là nhóm gồm các hoán vị
$$
x \mapsto \frac{a\sigma(x) + b}{c\sigma(x) + d}, \qquad a, b, c, d \in \mathbb{F}_8, \ ad - bc \ne 0, \ \sigma \in \operatorname{Aut}(\mathbb{F}_8)
$$
của đường thẳng xạ ảnh $\mathbb{F}_8 \cup \{\infty\}$. Tự đẳng cấu $\sigma$ là một trong ba ánh xạ $x \mapsto x$, $x \mapsto x^2$ và $x \mapsto x^4$, nên cấp là $3 \cdot 504 = 1512$. Cho $H$ là chuẩn hóa tử của một 3-nhóm con Sylow. Ta lấy các con số từ một chương trình. Cấp của $H$ là 54, và $H$ có 28 liên hợp. Mỗi liên hợp khác $H$ giao với $H$ theo một nhóm cấp 2. Cho $M$ là nhóm con gồm các phần tử của $H$ có $\sigma = 1$, với cấp 18. Nó có chỉ số 3 trong $H$, nên nó chứa mọi phần tử cấp 2 của $H$. Điều kiện của định lý được thỏa mãn. Do đó $|N| = 28 \cdot 18 = 504$, và $N$ là nhóm gồm các ánh xạ có $\sigma = 1$. Ở đây $M$ không chuẩn tắc trong $G$. $1008$ phần tử nằm ngoài $N$ được chia thành 28 tập có 36 phần tử, mỗi tập ứng với một liên hợp của $H$.
:::

## Chứng minh không dùng đặc trưng

Tập $N$ trong định lý được định nghĩa mà không cần đặc trưng. Tuy vậy, chứng minh không cho thấy trực tiếp rằng tích của hai phần tử của $N$ nằm trong $N$. A8 nói rằng với $M = 1$, không ai biết một chứng minh không dùng đặc trưng. Cho đến tháng 12 năm 2026, chúng tôi cũng không tìm thấy chứng minh nào như thế đã được công nhận. Phần ghi chú ở cuối chương nêu tên hai văn bản tuyên bố có một chứng minh như thế.

Có những chứng minh sơ cấp cho các trường hợp đặc biệt. Nếu $|H|$ chẵn, một lập luận ngắn của Burnside là đủ [@burnside1897, Section 105]. Với mỗi điểm $x$, chọn một phần tử $t_x$ cấp 2 giữ cố định $x$. Cho $y \ne x$. Nếu $t_xt_y$ giữ cố định $z$, thì nó cũng giữ cố định $t_y(z)$. Các điểm $z$ và $t_y(z)$ khác nhau, vì không có điểm nào được cả $t_x$ và $t_y$ giữ cố định. Vậy $t_xt_y = 1$, nhưng $t_x \ne t_y$. Do đó $t_xt_y$ không có điểm bất động. Vì thế với một $x$ cố định, các tích $t_xt_y$ là toàn bộ $|N|$ phần tử của $N$. Vì $(t_xt_y)^{-1}(t_xt_z) = t_yt_z$, tập $N$ là một nhóm con.

::: check chk:frbg-theorem
1. Trong $S_4$, cho $H$ là một nhóm nhị diện cấp 8. Với những nhóm con chuẩn tắc $M$ nào của $H$ thì điều kiện @eq:frbg-wielandt-condition được thỏa mãn?
2. Cho $r$ là một phép quay cấp 6 trong $D_6$ và $s$ là một phép phản xạ. Áp dụng định lý cho $H = \{1, r^3, s, r^3s\}$ và $M = \{1, r^3\}$. $N$ là gì?
3. Chứng minh dùng việc $M$ chuẩn tắc trong $H$ ở chỗ nào?
:::
