---
title: "Căn giải được"
source: content/A15-finite-group-theory/07-fitting-subgroups/08-gfit-radical.md
source_hash: "d70a5129"
translator: agent
reviewed_by: ""
---

Hai nhóm cấp 1440 là $A_5 \times S_4$ và $\operatorname{Aut}(A_6)$. Trong nhóm thứ nhất, một nhóm giải được và một nhóm đơn nằm cạnh nhau. Nhóm thứ hai không có nhóm con chuẩn tắc giải được nào ngoài $1$. Với một nhóm bất kỳ, trước hết ta bỏ đi phần giải được ở dưới cùng. Phần còn lại có một hình dạng rõ ràng.

## Nhóm con chuẩn tắc giải được lớn nhất

Cho $M$ và $N$ là các nhóm con chuẩn tắc giải được của một nhóm hữu hạn $G$. Thương $MN/N \cong M/(M \cap N)$ giải được, và $N$ cũng vậy. Vậy $MN$ giải được theo @thm:solv-closure. Do đó tích của mọi nhóm con chuẩn tắc giải được là giải được.

::: definition def:gfit-radical (Căn giải được) {lean="none: Mathlib không có căn giải được của một nhóm"}
Nhóm con chuẩn tắc giải được lớn nhất của một nhóm hữu hạn $G$ là **căn giải được** của $G$. Ta viết $R(G)$.
:::

Nó là một nhóm con đặc trưng, và $F(G) \le R(G)$. Nhóm $G$ giải được khi và chỉ khi $R(G) = G$. Căn giải được của thương $G/R(G)$ là $1$: nếu $N/R(G)$ là một nhóm con chuẩn tắc giải được của nó, thì $N$ giải được, và $N \le R(G)$.

Dãy Fitting của Mục 7.2 có nghĩa trong mọi nhóm hữu hạn. Nếu nó dừng ở $N$, thì $N$ giải được và $F(G/N) = 1$. Vậy $G/N$ không có nhóm con chuẩn tắc abel nào ngoài $1$. Một nhóm con chuẩn tắc giải được khác $1$ sẽ chứa một nhóm như thế, đó là số hạng cuối cùng khác $1$ của dãy dẫn xuất của nó. Vậy $R(G/N) = 1$ và $N = R(G)$. Dãy Fitting luôn đi lên tới căn giải được.

## Phía trên căn giải được

::: theorem thm:gfit-radical-series (Bốn lớp) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm hữu hạn với $R = R(G)$, và cho $S$ là nhóm con chuẩn tắc với $R \le S$ và $S/R = \operatorname{Soc}(G/R)$.

1. Ta có $S/R = F^*(G/R) = T_1 \times \dots \times T_k$ với các nhóm đơn không abel $T_i$ và $k \ge 0$. Nếu $k = 0$, thì $G = R$.
2. Phép liên hợp cho một đồng cấu đơn ánh $G/R \to \operatorname{Aut}(S/R)$.
3. Nhóm $G$ hoán vị $T_1, \dots, T_k$. Cho $K$ là nhóm các phần tử biến mỗi $T_i$ thành chính nó. Khi đó $G/K$ đẳng cấu với một nhóm con của $S_k$, và $K/S$ đẳng cấu với một nhóm con của $\operatorname{Out}(T_1) \times \dots \times \operatorname{Out}(T_k)$.
4. Giả sử giả thuyết Schreier đúng với các nhóm $T_1, \dots, T_k$, tức là giả sử mọi $\operatorname{Out}(T_i)$ đều giải được. Khi đó $K/S$ giải được.
:::

::: proof
Cho $\bar{G} = G/R$. Ta có $R(\bar{G}) = 1$, và do đó $F(\bar{G}) = 1$. Theo @cor:gfit-socle, các nhóm $\operatorname{Soc}(\bar{G})$ và $F^*(\bar{G})$ bằng nhau, và chúng là tích trực tiếp của các thành phần $T_1, \dots, T_k$ của $\bar{G}$. Đây là các nhóm đơn không abel. Cho $\bar{S}$ là tích này. Theo @thm:gfit-bender, tâm hóa tử của $\bar{S}$ trong $\bar{G}$ nằm trong $\bar{S}$, nên nó là $Z(\bar{S}) = 1$. Với $k = 0$, điều này nói rằng $\bar{G} = 1$. Trong trường hợp tổng quát, nó nói rằng $\bar{G}$ tác động trung thành lên $\bar{S}$. Điều này chứng minh phần 1 và phần 2.

Nhóm $\bar{G}$ hoán vị các thành phần của nó, và $K/R$ là hạt nhân của tác động này. Vậy $G/K$ nhúng vào $S_k$. Một phần tử của $K$ tác động lên mỗi $T_i$ bằng một tự đẳng cấu. Ta được một đồng cấu
$$
K/R \to \operatorname{Aut}(T_1) \times \dots \times \operatorname{Aut}(T_k) .
$$ {#eq:gfit-kernel-action}
Nó là đơn ánh theo phần 2, và nó biến $S/R$ thành toàn bộ $\operatorname{Inn}(T_1) \times \dots \times \operatorname{Inn}(T_k)$. Ta lấy thương theo các nhóm này và được phần 3. Trong phần 4, nhóm $K/S$ đẳng cấu với một nhóm con của một tích trực tiếp các nhóm giải được, nên nó giải được.
:::

Các phần từ 1 đến 3 không phụ thuộc vào sự phân loại các nhóm đơn hữu hạn. Chỉ phần 4 dùng giả thuyết Schreier, và ở đó nó là một giả thiết. Vậy mỗi nhóm hữu hạn có một dãy các nhóm con chuẩn tắc, xem @fig:gfit-radical:
$$
1 \le R \le S \le K \le G
$$ {#eq:gfit-four-layers}
với một nhóm giải được $R$, một tích $S/R$ của $k$ nhóm đơn không abel, một nhóm $K/S$ gồm các tự đẳng cấu ngoài và một nhóm hoán vị $G/K$ bậc $k$. Một nhóm đơn không abel có ít nhất 60 phần tử (@prop:syl-not-simple), nên $60^k \le |G|$. Với $k \le 4$, nhóm $S_k$ giải được. Khi đó, dưới giả thiết của phần 4, $G/S$ giải được.

::: figure fig:gfit-radical {fig=a15-gfit-radical width=0.75}
Bốn lớp của một nhóm hữu hạn. Các con số ở bên phải là cấp của các lớp đối với nhóm $\mathrm{GL}_2(5) \wr \mathbb{Z}/2$ cấp 460800.
:::

::: example ex:gfit-radical (Nhóm $\mathrm{GL}_2(5)$)
Cho $G = \mathrm{GL}_2(5)$, một nhóm cấp 480, và cho $C$ là nhóm gồm bốn ma trận vô hướng. Khi đó $C \le R(G)$. Ảnh $\bar{G} = G/C$ có cấp 120, và nó chứa ảnh $\bar{S} \cong A_5$ của $\mathrm{SL}_2(5)$.

Cho $\bar{N}$ là một nhóm con chuẩn tắc giải được của $\bar{G}$. Giao của nó với nhóm đơn $\bar{S}$ là $1$, nên nó giao hoán với $\bar{S}$. Cho $g \in G$ là một ma trận có ảnh nằm trong $\bar{N}$, và cho $h = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ hoặc $h$ là ma trận chuyển vị của ma trận này. Khi đó $ghg^{-1} = \lambda h$ với $\lambda \in \mathbb{F}_5^\times$. So sánh các vết, ta được $2 = 2\lambda$, nên $\lambda = 1$. Vậy $g$ giao hoán với hai ma trận này, và nó là một ma trận vô hướng. Do đó $\bar{N} = 1$.

Vậy $R(G) = C$ có cấp 4, và $S/R \cong A_5$ với $k = 1$. Lớp cuối cùng $K/S = G/S$ có cấp $480/(4 \cdot 60) = 2$.
:::

Trong $W = \mathrm{GL}_2(5) \wr \mathbb{Z}/2$, ta thấy được cả bốn lớp. Căn giải được là $C \times C$ có cấp 16. Thương $S/R \cong A_5 \times A_5$ có cấp 3600, và $K$ là nhóm cơ sở, nên $K/S$ có cấp $2 \cdot 2 = 4$. Phần tử đổi chỗ hai tọa độ cho $|G/K| = 2$. Thật vậy, $16 \cdot 3600 \cdot 4 \cdot 2 = 460800 = 480^2 \cdot 2$.

::: pitfall pit:gfit-radical (Căn giải được không phải là một nhân tử trực tiếp)
Trong $A_5 \times S_4$, căn giải được có một phần bù là nhóm con chuẩn tắc. Nói chung, không có điều gì tương tự như vậy. Trong $\mathrm{SL}_2(5)$, căn giải được $\{\pm I\}$ không có phần bù nào cả, vì $-I$ là phần tử cấp 2 duy nhất. Thật vậy, một ma trận $g$ với $g^2 = I$ chéo hóa được với các giá trị riêng $\pm 1$, và $\det g = 1$ chỉ để lại $\pm I$. Vậy ta biết $R$ và $G/R$, nhưng ta không biết chúng được dán lại với nhau như thế nào.
:::

::: check chk:gfit-radical
1. Tìm căn giải được của $S_5 \times S_4$ và cấp của bốn lớp.
2. Cho $|G| < 60$. @thm:gfit-radical-series nói gì về $G$?
3. Cho $G$ là một nhóm hầu đơn. $R$, $k$ và $K$ là gì?
:::
