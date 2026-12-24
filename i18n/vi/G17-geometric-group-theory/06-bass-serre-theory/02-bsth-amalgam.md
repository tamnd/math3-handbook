---
title: "Tích hỗn hợp"
source: content/G17-geometric-group-theory/06-bass-serre-theory/02-bsth-amalgam.md
source_hash: "d8eccbd5"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}/2 * \mathbb{Z}/3 = \langle s, u \mid s^2, u^3 \rangle$, từ $ssuusuuu$ cho $u^2s$, và không có bước nào tiếp theo làm nó ngắn hơn. Khi các nhân tử của một tích có một nhóm con chung, các chữ cái có thể chuyển từ nhân tử này sang nhân tử kia. Khi đó ta cần một dạng chuẩn tắc cẩn thận hơn.

## Dạng chuẩn tắc

Cho $A$ và $B$ là các nhóm, và $C$ là một nhóm với các đồng cấu đơn ánh $C \to A$ và $C \to B$. Ta xem $C$ như một nhóm con của cả hai. Tích tự do hỗn hợp $A *_C B$ của @def:svk-amalgam được sinh bởi các ảnh của $A$ và $B$, và nó đồng nhất hai bản sao của $C$. Ta cũng gọi nó là một *tích hỗn hợp*. Hiện giờ chưa rõ $A \to A *_C B$ có là đơn ánh hay không.

Chọn một tập $P \subseteq A$ chứa đúng một phần tử của mỗi lớp kề $aC$, và chọn $Q \subseteq B$ theo cùng cách, với $1 \in P$ và $1 \in Q$. Một *dạng chuẩn tắc* là một dãy $(x_1, \dots, x_n; c)$ với $n \geq 0$ và $c \in C$, trong đó các $x_i$ nằm luân phiên trong $P \setminus \{ 1 \}$ và trong $Q \setminus \{ 1 \}$. Nó biểu thị phần tử $x_1x_2 \cdots x_nc$.

::: theorem thm:bsth-amalgam-normal (Dạng chuẩn tắc trong một tích hỗn hợp) {lean="none: Mathlib has Monoid.PushoutI.NormalWord; the tie is not made yet"}
Mỗi phần tử của $A *_C B$ là giá trị của đúng một dạng chuẩn tắc.
:::

::: proof
Gọi $\Omega$ là tập mọi dạng chuẩn tắc. Ta cho $G = A *_C B$ tác động lên $\Omega$ từ bên phải.

*Tác động của $A$.* Xét các cặp $(w, \alpha)$ thuộc loại sau. Dãy $w = (x_1, \dots, x_m)$ luân phiên như trên và không kết thúc bằng một phần tử của $P$, còn $\alpha \in A$. Viết $\alpha = xc$ với $x \in P$ và $c \in C$. Với $x \neq 1$, cặp này cho dạng chuẩn tắc $(x_1, \dots, x_m, x; c)$, và với $x = 1$, nó cho $(x_1, \dots, x_m; c)$. Mỗi dạng chuẩn tắc đến từ đúng một cặp. Trên các cặp, $A$ tác động bởi $(w, \alpha) \cdot a = (w, \alpha a)$. Tác động này đổi giá trị của một dạng chuẩn tắc từ $g$ thành $ga$. Theo cùng cách, $B$ tác động lên $\Omega$.

*Hai tác động trùng nhau trên $C$.* Với $c' \in C$, ta có $\alpha c' = x(cc')$. Vậy trong cả hai tác động, $c'$ chỉ thay đổi phần tử cuối cùng, từ $c$ thành $cc'$. Theo tính chất phổ dụng của tích hỗn hợp, $G$ tác động lên $\Omega$.

*Kết luận.* Tập các giá trị của các dạng chuẩn tắc chứa $1$ và đóng với phép nhân từ bên phải với các phần tử của $A$ và của $B$. Vậy mỗi phần tử của $G$ là một giá trị. Bây giờ cho $x_1x_2 \cdots x_nc$ tác động lên dạng chuẩn tắc $(\,; 1)$, lần lượt từng chữ cái từ trái sang phải. Mỗi $x_i$ được thêm vào cuối dãy, và $c$ trở thành phần tử cuối cùng. Kết quả là $(x_1, \dots, x_n; c)$. Vậy phần tử này xác định dạng chuẩn tắc.
:::

::: corollary cor:bsth-amalgam-reduced (Tích rút gọn) {lean="none: Mathlib has Monoid.PushoutI.Reduced.eq_empty_of_mem_range; the tie is not made yet"}
Các ánh xạ từ $A$ và $B$ đến $A *_C B$ là đơn ánh, và trong $A *_C B$ ta có $A \cap B = C$. Cho $n \geq 1$, và cho $g_1, \dots, g_n$ nằm luân phiên trong $A \setminus C$ và trong $B \setminus C$. Khi đó $g_1g_2 \cdots g_n$ không thuộc $C$. Số $n$ và nhân tử chứa $g_1$ chỉ phụ thuộc vào tích này.
:::

::: proof
Một phần tử $xc$ của $A$ có dạng chuẩn tắc $(x; c)$ hoặc, với $x = 1$, dạng $(\,; c)$. Vậy các phần tử khác nhau của $A$ vẫn khác nhau, và một phần tử của $A \cap B$ nằm trong $C$. Với tích đã cho, viết $g_1 = x_1c_1$, rồi $c_1g_2 = x_2c_2$, và cứ thế tiếp tục. Vì $g_i \notin C$, mọi $x_i$ đều khác $1$. Ta được dạng chuẩn tắc $(x_1, \dots, x_n; c_n)$ với $n$ chữ cái.
:::

Ta gọi $g_1 \cdots g_n$ là một *tích rút gọn* có độ dài $n$.

::: example ex:bsth-normal-forms (Ba dạng chuẩn tắc)
**Nhóm $\mathbb{Z}/2 * \mathbb{Z}/3$.** Ở đây $C = 1$, $P = \{ 1, s \}$ và $Q = \{ 1, u, u^2 \}$. Từ $s u^{-1} s^2 u^{-1} s u^4$ trở thành $s u^{-2} s u = susu$.

**Nhóm của nút ba lá.** Nhóm $\langle a, b \mid a^2 = b^3 \rangle$ của @prop:svk-trefoil là một tích hỗn hợp của hai bản sao của $\mathbb{Z}$ trên nhóm con sinh bởi $z = a^2 = b^3$. Ta lấy $P = \{ 1, a \}$ và $Q = \{ 1, b, b^2 \}$. Phần tử $z$ giao hoán với $a$ và $b$, nên các lũy thừa của nó chuyển được về cuối. Chẳng hạn, $a^3b^{-1}ab^4a^{-1} = (az)(b^2z^{-1})(a)(bz)(az^{-1}) = ab^2aba$. Các dạng $(a, b; 1)$ và $(b, a; 1)$ khác nhau, nên $a$ và $b$ không giao hoán với nhau.

**Một tích không rút gọn.** Trong $\mathbb{Z}/4 *_{\mathbb{Z}/2} \mathbb{Z}/6 = \langle s, u \mid s^4, u^6, s^2 = u^3 \rangle$, từ $su^3s$ có các nhân tử luân phiên, nhưng $u^3 \in C$, và $su^3s = s^4 = 1$.
:::

::: pitfall
Các ánh xạ từ $C$ phải là đơn ánh. Với $A = \mathbb{Z}/2$, $B = \mathbb{Z}/3$ và $C = \mathbb{Z}$ cùng các ánh xạ toàn ánh, một phần tử sinh của $C$ sẽ vừa có cấp $2$ vừa có cấp $3$. Vậy nhóm của @def:svk-amalgam tầm thường, và nó không chứa $A$ cũng không chứa $B$.
:::

## Cây của một tích hỗn hợp

Dạng chuẩn tắc là một đường đi trong một cây, trong đó mỗi chữ cái chọn cạnh tiếp theo.

::: theorem thm:bsth-amalgam-tree (Cây của một tích hỗn hợp) {lean="none: Mathlib has no Bass-Serre trees"}
Cho $G = A *_C B$. Gọi $T$ là đồ thị có các đỉnh là các lớp kề $gA$ và $gB$, và có các cạnh là các lớp kề $gC$. Cạnh $gC$ bắt đầu tại $gA$ và kết thúc tại $gB$. Khi đó $T$ là một cây. Nhóm $G$ tác động lên nó từ bên trái, không đảo cạnh, với một quỹ đạo cạnh và hai quỹ đạo đỉnh. Các nhóm con ổn định của hai đỉnh $A$ và $B$ và của cạnh giữa chúng lần lượt là $A$, $B$ và $C$.
:::

::: proof
Ta xem $gA$ và $gB$ là khác nhau ngay cả khi hai tập này bằng nhau. Tác động bảo toàn hai loại đỉnh, nên nó không đảo cạnh nào. Các quỹ đạo và các nhóm con ổn định suy ra từ định nghĩa.

*Tính liên thông.* Cạnh $gC$ nối $gA$ với $gB$, và với $a \in A$, cạnh $gaC$ nối $gaA = gA$ với $gaB$. Vậy $gB$ và $gaB$ nằm trong cùng một thành phần liên thông, và $gA$ và $gbA$ với $b \in B$ cũng vậy. Vì $A$ và $B$ sinh ra $G$, chỉ có một thành phần liên thông.

*Không có chu trình.* Giả sử một đường đi khép kín có độ dài dương mà các cạnh đôi một khác nhau. Nó đi luân phiên giữa hai loại đỉnh, nên độ dài của nó là $2n$, và ta có thể cho nó bắt đầu tại một đỉnh $gA$. Gọi $h_1C, \dots, h_{2n}C$ là các cạnh của nó. Hai cạnh liên tiếp gặp nhau tại một lớp kề của $B$ hoặc của $A$, và chúng khác nhau. Vậy $h_{i+1} = h_ig_i$, với $g_i \in B \setminus C$ khi $i$ lẻ và $g_i \in A \setminus C$ khi $i$ chẵn. Cạnh đầu tiên và cạnh cuối cùng gặp nhau tại $gA = h_1A$, nên $h_{2n} \in h_1A$. Do đó tích $g_1g_2 \cdots g_{2n-1}$ nằm trong $A$. Đây là một tích rút gọn bắt đầu trong $B \setminus C$. Theo @cor:bsth-amalgam-reduced, nó không nằm trong $C$ cũng không nằm trong $A \setminus C$, mâu thuẫn.
:::

Bậc của đỉnh $gA$ là chỉ số $[A : C]$, và bậc của $gB$ là $[B : C]$. @fig:bsth-amalgam cho thấy cây của $\mathbb{Z}/4 *_{\mathbb{Z}/2} \mathbb{Z}/6$.

::: figure fig:bsth-amalgam {fig=g17-bsth-amalgam width=0.95}
Cây của $\langle s \rangle *_C \langle u \rangle$ với $s^4 = u^6 = 1$ và $s^2 = u^3$, ở gần cạnh $C$ (đậm). Các hình vuông là các lớp kề của $A = \langle s \rangle$, có bậc $2$, và các chấm là các lớp kề của $B = \langle u \rangle$, có bậc $3$. Tên $g$ ở một hình vuông biểu thị $gA$, và ở một chấm nó biểu thị $gB$.
:::

Trong tôpô, các tích hỗn hợp đến từ các không gian được dán lại với nhau.

::: example ex:bsth-surface-separating (Một đường cong chia một mặt thành hai phần)
Cho $M_2$ là mặt đóng giống $2$, với $\pi_1(M_2) = \langle a, b, c, d \mid [a, b][c, d] \rangle$ (@prop:svk-surfaces). Đường cong $\gamma$ trong @fig:bsth-surface cắt nó thành hai mặt giống $1$, mỗi mặt có một đường tròn biên. Các nhóm của chúng là các nhóm tự do $F(a, b)$ và $F(c, d)$, và $\gamma$ là $[a, b]$ trong nhóm thứ nhất và là $[c, d]^{-1}$ trong nhóm thứ hai. Theo định lý van Kampen (@thm:svk-van-kampen), $\pi_1(M_2) = F(a, b) *_{\mathbb{Z}} F(c, d)$ với $[a, b] = [d, c]$. Cả hai ánh xạ từ $\mathbb{Z}$ đều là đơn ánh, vì một hoán tử $\neq 1$ trong một nhóm tự do có cấp vô hạn. Theo @cor:bsth-amalgam-reduced, $a$ và $b$ sinh ra một nhóm tự do trong $\pi_1(M_2)$.
:::

::: figure fig:bsth-surface {fig=g17-bsth-surface width=0.9}
Mặt giống $2$ và hai đường cong. Bên trái: $\gamma$ chia mặt thành hai phần. Bên phải: đường cong $a$ không chia mặt thành hai phần, và mặt sau khi cắt là một mảnh duy nhất với hai đường tròn biên.
:::

::: check chk:bsth-amalgam
1. Nhóm $A *_C B$ là gì nếu $C = A$? Mô tả cây của nó.
2. Những phần tử nào của $\mathbb{Z}/2 * \mathbb{Z}/3$ cố định đỉnh $s\langle u \rangle$ của cây?
3. Tìm dạng chuẩn tắc của $bab^{-1}a^{-1}$ trong nhóm của nút ba lá.
:::
