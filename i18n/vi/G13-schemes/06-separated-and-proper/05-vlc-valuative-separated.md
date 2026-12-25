---
title: "Tiêu chuẩn của tính tách"
source: content/G13-schemes/06-separated-and-proper/05-vlc-valuative-separated.md
source_hash: "8334c2ab"
translator: agent
reviewed_by: ""
---

## Biểu đồ và phép nâng

Bây giờ ta thay $k[t]_{(t)}$ bằng một vành định giá bất kỳ, và thay trường $k$ bằng một cơ sở bất kỳ. Cho $f : X \to S$ là một cấu xạ. Cho $R$ là một vành định giá với trường các thương $K$, và cho $j : \operatorname{Spec} K \to \operatorname{Spec} R$ là cấu xạ chính tắc. Một *biểu đồ định giá* cho $f$ gồm $R$ và hai cấu xạ $a$ và $b$ với
$$ a : \operatorname{Spec} K \to X , \qquad b : \operatorname{Spec} R \to S , \qquad f \circ a = b \circ j . $$ {#eq:vlc-square}
Một *phép nâng* là một cấu xạ $c : \operatorname{Spec} R \to X$ với $c \circ j = a$ và $f \circ c = b$ (@fig:vlc-square). Vậy $a$ là một điểm chuyển động của $X$, và $b$ là cái bóng của nó trong $S$, vốn đã có một giới hạn. Một phép nâng là một giới hạn trong $X$ nằm trên giới hạn trong $S$.

::: figure fig:vlc-square {fig=g13-vlc-square width=0.95}
Một biểu đồ định giá dưới dạng một hình vuông, và ý nghĩa của nó. Trái: các cấu xạ $a$, $b$, $f$ và $j$, với một phép nâng $c$ là một mũi tên nét đứt. Phải: điểm chuyển động $a$ trong $X$ nằm trên đường đi $b$ trong $S$. Đường đi $b$ có một điểm cuối. Phép nâng thêm một điểm cuối trong $X$ ở phía trên nó.
:::

Nếu $R = K$ thì $j$ là cấu xạ đồng nhất, và $c = a$ là phép nâng duy nhất. Trong trường hợp tổng quát ta đếm các phép nâng. Bổ đề tiếp theo nói rằng số các phép nâng không thay đổi khi ta đổi cơ sở.

::: lemma lem:vlc-lifts (Phép nâng và phép đổi cơ sở) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f' : X' \to S'$ là phép đổi cơ sở của $f : X \to S$ dọc theo $g : S' \to S$, và cho $p : X' \to X$ là phép chiếu. Cho $(a', b')$ là một biểu đồ định giá cho $f'$. Khi đó $(p \circ a', g \circ b')$ là một biểu đồ định giá cho $f$, và $c' \mapsto p \circ c'$ là một song ánh từ các phép nâng của biểu đồ thứ nhất đến các phép nâng của biểu đồ thứ hai.
:::

::: proof
Ta có $f \circ p \circ a' = g \circ f' \circ a' = g \circ b' \circ j$, nên cặp thứ hai là một biểu đồ. Nếu $c'$ là một phép nâng của biểu đồ thứ nhất thì $p \circ c'$ là một phép nâng của biểu đồ thứ hai. Ngược lại, cho $c$ là một phép nâng của biểu đồ thứ hai. Theo tính chất phổ dụng, có đúng một $c' : \operatorname{Spec} R \to X'$ với $p \circ c' = c$ và $f' \circ c' = b'$. Các cấu xạ $c' \circ j$ và $a'$ có cùng hợp thành với $p$ và với $f'$, nên chúng bằng nhau. Vậy $c'$ là một phép nâng, và nó là phép nâng duy nhất trên $c$.
:::

Vậy các điều kiện “mỗi biểu đồ có nhiều nhất một phép nâng” và “mỗi biểu đồ có ít nhất một phép nâng” được bảo toàn khi đổi cơ sở. Áp dụng bổ đề với $S' = \operatorname{Spec} R$ và $g = b$. Khi đó các phép nâng của một biểu đồ là các lát cắt của $X_R = X \times_S \operatorname{Spec} R \to \operatorname{Spec} R$ thác triển một lát cắt cho trước trên $\operatorname{Spec} K$.

## Tiêu chuẩn

::: theorem thm:vlc-separated (Tiêu chuẩn định giá của tính tách)
Cho $f : X \to S$ là một cấu xạ tựa tách. Khi đó $f$ là tách khi và chỉ khi mỗi biểu đồ định giá cho $f$ có nhiều nhất một phép nâng.
:::

::: proof
*Tính tách cho nhiều nhất một phép nâng.* Cho $c$ và $c'$ là các phép nâng của $(a, b)$. Cả hai là các $S$-cấu xạ từ $\operatorname{Spec} R$, và chúng trùng nhau sau khi lấy hợp thành với $j$. Lược đồ $\operatorname{Spec} R$ là nguyên, và $\operatorname{Spec} K$ là phổ của trường thặng dư tại điểm tổng quát của nó. Theo phần 2 của @prop:vlc-agree, $c = c'$.

*Nhiều nhất một phép nâng cho tính tách.* Theo phần 3 của @prop:vlc-diagonal, ta phải chứng tỏ rằng $\Delta_X(X)$ là đóng. Vì $f$ là tựa tách, cấu xạ $\Delta_X$ là tựa compact (@prop:vlc-quasi-separated). Theo @thm:vlc-closed-image, chỉ cần $\Delta_X(X)$ ổn định qua đặc biệt hóa.

Cho $x \in X$, và cho $z \in X \times_S X$ là một điểm đặc biệt hóa của $z_0 = \Delta_X(x)$. Theo @prop:vlc-valuation với $K = \kappa(z_0)$, có một vành định giá $R$ của $K$ và một cấu xạ $h : \operatorname{Spec} R \to X \times_S X$. Nó biến điểm đóng thành $z$, và $h \circ j$ là cấu xạ chính tắc $i_{z_0}$ của $z_0$. Đặt $c = p \circ h$ và $c' = q \circ h$, và cho $b$ là hợp thành của $h$ với $X \times_S X \to S$. Điểm $z_0$ là ảnh của $x$, và $p \circ \Delta_X = \mathrm{id}_X$. Vậy $\kappa(z_0) \to \kappa(x)$ là một đẳng cấu, và $i_{z_0}$ phân tích qua $\Delta_X$. Do đó $c \circ j = c' \circ j$. Gọi cấu xạ này là $a$. Khi đó $c$ và $c'$ là hai phép nâng của biểu đồ $(a, b)$. Theo giả thiết $c = c'$, nên $h = \Delta_X \circ c$. Nói riêng $z = \Delta_X(x')$, trong đó $x'$ là ảnh của điểm đóng qua $c$.
:::

::: lean thm:vlc-separated
:::

Ta gọi định lý này là **tiêu chuẩn định giá của tính tách**. Nửa đầu của chứng minh không dùng giả thiết $f$ là tựa tách. Trong nửa sau, điều kiện này chỉ cần để $\Delta_X$ là tựa compact. Mỗi cấu xạ từ một lược đồ Noether địa phương là tựa tách, nên ở đó bạn có thể quên điều kiện này.

::: example ex:vlc-two-origins-again (Trở lại với hai gốc)
Cho $X$ là đường thẳng có hai gốc trên $k$, và $R = k[t]_{(t)}$. Điểm $a$ với tọa độ $t$ có hai phép nâng của @ex:vlc-three-schemes. Vậy $X$ không tách, và ta không phải tính bao đóng nào. Trong chứng minh, $x$ là điểm tổng quát của $X$, và $z = (o_1, o_2)$. Bao đóng của $z_0$ là đường thẳng $t = u$, và vành địa phương của nó tại $z$ đã là vành định giá $R$.
:::

::: example ex:vlc-not-quasi-separated (Không có tính tựa tách thì tiêu chuẩn sai)
Cho $A$ là vành các dãy $\mathbb{N} \to k$ không đổi kể từ một chỗ nào đó. Với mỗi $n \in \mathbb{N}$, các dãy có $a_n = 0$ tạo thành một iđêan nguyên tố, và các dãy có giá trị cuối cùng $0$ cũng vậy. Ta gọi các điểm này là $n$ và $\infty$.

*Đây là tất cả các điểm, và mỗi vành địa phương là $k$.* Cho $\mathfrak{p}$ là một iđêan nguyên tố không phải là một điểm $n$. Dãy $e_n$ với phần tử $1$ tại $n$ và $0$ ở những chỗ khác thỏa mãn $e_n(1 - e_n) = 0$. Nếu $1 - e_n \in \mathfrak{p}$ thì $\mathfrak{p}$ chứa iđêan tối đại của $n$, vì $a = a(1 - e_n)$ khi $a_n = 0$. Vậy $e_n \in \mathfrak{p}$ với mọi $n$. Các phần tử này sinh ra iđêan của $\infty$, và iđêan này là tối đại. Nếu $a$ có giá trị $0$ tại một điểm thì $a$ bị triệt tiêu bởi một phần tử lũy đẳng có giá trị $1$ ở đó. Vậy $a$ là $0$ trong vành địa phương, và vành địa phương là $k$.

Dán hai bản sao của $\operatorname{Spec} A$ dọc theo phần bù của $\infty$ bằng ánh xạ đồng nhất, và gọi kết quả là $X$. Các vành địa phương của nó là $k$, và nó không có phép đặc biệt hóa nào ngoài các phép tầm thường. Cho $c : \operatorname{Spec} R \to X$ là một phép nâng của một biểu đồ trên $\operatorname{Spec} k$, và cho $x$ là ảnh của điểm đóng. Khi đó điểm tổng quát cũng có ảnh là $x$, nên $x$ được cho bởi $a$. Theo @exr:schm-local-maps, $c$ đến từ một đồng cấu $\mathcal{O}_{X,x} = k \to R$, và đồng cấu này được cho bởi $b$. Vậy có nhiều nhất một phép nâng. Nhưng hai mảnh afin cắt nhau theo tập rời rạc vô hạn $\mathbb{N}$. Tập này không tựa compact, nên nó không phải là afin. Theo @prop:vlc-affine-intersection, $X$ không tách trên $k$.
:::

Các vành định giá như $k[t]_{(t)}$ dễ xử lý hơn các vành định giá nói chung. Với một cơ sở Noether địa phương, chúng là đủ. Cho $S$ là Noether địa phương và $f : X \to S$ có kiểu hữu hạn địa phương. Nếu mỗi biểu đồ định giá với một vành định giá *rời rạc* $R$ có nhiều nhất một phép nâng thì $f$ là tách. Ta không chứng minh điều này ở đây [@stacksproject2026, Tag 0207]. Chứng minh cũng như trên, với dạng mạnh hơn của @thm:dede-existence cho các vành Noether.

::: check chk:vlc-valuative-separated
1. Vì sao một cấu xạ $X \to S$ giữa các lược đồ afin có nhiều nhất một phép nâng cho mỗi biểu đồ? Hãy lập luận bằng các vành.
2. Trong chứng minh của @thm:vlc-separated, vì sao ta không thể lấy $R$ là vành địa phương của $z$ trên bao đóng của $z_0$?
3. Giả sử mỗi biểu đồ định giá cho $f : X \to S$ có nhiều nhất một phép nâng, và cho $U$ là một lược đồ con mở của $X$. Chứng tỏ rằng các biểu đồ cho $U \to S$ có nhiều nhất một phép nâng.
4. Trong @ex:vlc-not-quasi-separated, tìm bao đóng của đường chéo trong tích của hai mảnh.
:::
