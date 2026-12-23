---
title: "Các bảng"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/05-grss-tables.md
source_hash: "0aba666b"
translator: agent
reviewed_by: ""
---

## Cấp nguyên tố cùng nhau

::: proposition prop:grss-coprime (Cấp nguyên tố cùng nhau) {lean="none: phát biểu dùng dãy phổ Lyndon Hochschild Serre, mà Mathlib không có"}
Cho $N$ và $Q = G/N$ là các nhóm hữu hạn có cấp nguyên tố cùng nhau. Với mỗi $G$-môđun $A$ và mỗi $n \geq 1$ có một dãy khớp chẻ ra
$$ 0 \to H^n(Q, A^N) \xrightarrow{\ \operatorname{inf}\ } H^n(G, A) \xrightarrow{\ \operatorname{res}\ } H^n(N, A)^Q \to 0 . $$ {#eq:grss-coprime}
:::

@exr:grss-coprime yêu cầu chứng minh: phần trong của trang bằng $0$, và không vi phân nào từ cạnh trái đến cạnh dưới có thể khác không. Với $G = S_3$ và $A = \mathbb{Z}$, điều này chứng minh rằng dòng cuối của bảng trong @ex:grss-opening là $H^n(S_3, \mathbb{Z})$. @fig:grss-s3 cho thấy trang này.

::: figure fig:grss-s3 {fig=a10-grss-s3 width=0.95}
Trang thứ hai của $C_3$ trong $S_3$ với $A = \mathbb{Z}$. Các chấm là $0$. Các nhóm trên một đường chéo $p + q = n$ cho $H^n(S_3, \mathbb{Z})$. Đường chéo màu xám có bậc toàn phần $4$ và cấp $6$.
:::

::: example ex:grss-dihedral (Các nhóm nhị diện)
Cho $\ell$ là một số nguyên tố lẻ và cho $D_\ell$ là nhóm cấp $2\ell$ gồm các phép đối xứng của một đa giác đều có $\ell$ đỉnh. Các phép quay của nó tạo thành $N = C_\ell$, và một phép phản xạ tác động lên $N$ bởi $s \mapsto s^{-1}$. Như với $S_3 = D_3$, một phép phản xạ tác động lên $H^{2k}(C_\ell, \mathbb{Z}) = \mathbb{Z}/\ell$ bởi $(-1)^k$. Vậy với $n \geq 1$
$$ H^n(D_\ell, \mathbb{Z}) \cong \begin{cases} \mathbb{Z}/2\ell & \text{nếu } n \equiv 0 \pmod 4 , \\ \mathbb{Z}/2 & \text{nếu } n \equiv 2 \pmod 4 , \\ 0 & \text{nếu } n \text{ là số lẻ} . \end{cases} $$ {#eq:grss-dihedral}
Máy tính có thể lập các bảng như vậy cho một nhóm con chuẩn tắc cyclic và một nhóm thương cyclic có cấp nguyên tố cùng nhau. Hàm `Page` trong `examples/A10/grss/lhs.go` làm việc này cho mỗi tác động của nhóm thương, và bài kiểm thử của nó so sánh kết quả với phức bar.
:::

## Vi phân đầu tiên của một mở rộng

Nếu các cấp không nguyên tố cùng nhau, các vi phân trở nên quan trọng. Cho $N$ là abel. Khi đó $Q$ tác động lên $N$ bởi $xn = gng^{-1}$ với $g \in G$ nằm trên $x$, và $G$ là một mở rộng của $N$ bởi $Q$. Theo @thm:grco-extensions nó có một lớp $c \in H^2(Q, N)$. Một đồng cấu $\varphi\colon N \to A$ của các $Q$-môđun cho một lớp $\varphi_\ast c \in H^2(Q, A)$.

::: proposition prop:grss-transgression (Ánh xạ vượt của một mở rộng) {lean="none: phát biểu dùng dãy phổ Lyndon Hochschild Serre, mà Mathlib không có"}
Cho $N$ là abel, và cho $A$ là một $Q$-môđun. Ánh xạ vượt $d_2\colon H^1(N, A)^Q \to H^2(Q, A)$ là ánh xạ
$$ \operatorname{Hom}_Q(N, A) \to H^2(Q, A) , \qquad \varphi \mapsto -\varphi_\ast c . $$ {#eq:grss-transgression}
:::

@exr:grss-transgression dẫn đến chứng minh. Một đồng cấu $\varphi$ với $\varphi_\ast c \neq 0$ không sống sót. Điều này có nghĩa là $\varphi$ không phải là hạn chế của một đồng cấu chéo trên $G$ (@fig:grss-transgression).

::: figure fig:grss-transgression {fig=a10-grss-transgression width=0.95}
Ánh xạ vượt với $C_2$ trong một nhóm cấp $4$, với $A = \mathbb{F}_2$. Mỗi vị trí là $\mathbb{F}_2$. Trái: với $C_4$ lớp $c$ khác $0$, và mỗi mũi tên là một đẳng cấu $d_2$. Các vị trí tô đặc sống sót. Phải: với $C_2 \times C_2$ mọi vi phân bằng $0$.
:::

::: example ex:grss-order-four (Hai nhóm cấp bốn)
Cho $N = C_2$ là một nhóm con của $G$ với $Q = C_2$, và $A = \mathbb{F}_2$. Trong cả hai trường hợp, mọi $E_2^{p,q}$ là $\mathbb{F}_2$. Có một đồng cấu $\varphi \neq 0$, và $H^2(Q, \mathbb{F}_2) = \mathbb{F}_2$.

*Nhóm $C_4$.* Nó không chẻ ra trên $N$, nên $c \neq 0$ và $d_2\varphi = -\varphi_\ast c \neq 0$. Vậy vị trí $(0, 1)$ và vị trí $(2, 0)$ bằng $0$ trên trang $3$. Dãy phổ có các tích, và trên trang $2$ chúng là các tích cup sai khác dấu [@hochschildserre1953]. Ta dùng điều này mà không chứng minh. Ở đây $E_2 = \mathbb{F}_2[x] \otimes \mathbb{F}_2[t]$, với $x$ tại $(1, 0)$, với $t = \varphi$ tại $(0, 1)$, và với $d_2t = x^2$. Theo @eq:spsq-leibniz, một giá trị này xác định mọi giá trị khác: $d_2(x^pt^q) = q\,x^{p+2}t^{q-1}$. Vậy $d_2\colon E_2^{p,q} \to E_2^{p+2,q-1}$ là một đẳng cấu với $q$ lẻ, và nó bằng $0$ với $q$ chẵn. Chỉ các vị trí $(0, q)$ và $(1, q)$ với $q$ chẵn sống sót. Đó là một vị trí ở mỗi bậc toàn phần, phù hợp với $H^n(C_4, \mathbb{F}_2) \cong \mathbb{F}_2$.

*Nhóm $C_2 \times C_2$.* Bây giờ $c = 0$. Theo định lý Künneth, $\dim H^n(G, \mathbb{F}_2) = n + 1$. Đây là số các vị trí với $p + q = n$, nên mọi vi phân bằng $0$.
:::

## Từ giới hạn trở lại trang

Ta cũng có thể dùng một giới hạn đã biết để tìm hiểu về $Q$.

::: example ex:grss-periodic (Nhóm cyclic vô hạn)
Cho $G = \mathbb{Z}$, $N = m\mathbb{Z}$ và $Q = C_m$ với $m \geq 2$, và cho $A$ là một $C_m$-môđun. Các nhóm $G$ và $N$ là tự do, nên đối đồng điều của chúng bằng $0$ từ bậc $2$ trở đi. Theo @thm:grco-free và @prop:grss-action-rows, cả $H^0(N, A) = A$ và $H^1(N, A) = \operatorname{Hom}(m\mathbb{Z}, A) \cong A$ đều là môđun $A$, vì $N$ nằm trong tâm. Vậy trang có hai hàng bằng nhau $H^p(C_m, A)$. Dãy khớp dài của @prop:spsq-two-rows là
$$ \cdots \to H^{n}(\mathbb{Z}, A) \to H^{n-1}(C_m, A) \xrightarrow{\ d_2\ } H^{n+1}(C_m, A) \to H^{n+1}(\mathbb{Z}, A) \to \cdots . $$
Với $n \geq 2$ các nhóm ở hai đầu bằng $0$, và $d_2$ là một đẳng cấu. Với $n = 1$ nó là ánh xạ lên. Vậy đối đồng điều của $C_m$ có chu kỳ $2$ ở các bậc dương, và ta đã tìm ra điều này mà không cần giải thức tuần hoàn.
:::

::: check chk:grss-tables
1. Cho $G = D_\ell$ như trong @ex:grss-dihedral. Tìm $H^n(D_\ell, \mathbb{F}_\ell)$ với $n \leq 4$. (Một phép phản xạ tác động lên $H^q(C_\ell, \mathbb{F}_\ell) \cong \mathbb{F}_\ell$ như $-1$ với $q = 1, 2$ và như $1$ với $q = 3, 4$.)
2. Vì sao $d_2\varphi = 0$ trong @prop:grss-transgression nếu $G$ là một tích nửa trực tiếp của $N$ và $Q$?
3. Dùng @ex:grss-periodic với $A = \mathbb{Z}$ để tìm $H^n(C_m, \mathbb{Z})$ từ $H^1(C_m, \mathbb{Z}) = 0$ và $H^2(C_m, \mathbb{Z})$.
:::
