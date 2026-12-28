---
title: "Lược đồ afin không có đối đồng điều bậc cao"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/03-cech-affine.md
source_hash: "ff968588"
translator: agent
reviewed_by: ""
---

## Phức chuẩn

Trên $\operatorname{Spec} A$, các tập mở cơ bản $D(f)$ là các mảnh tự nhiên của một phủ. Các tập $D(f_1), \dots, D(f_n)$ phủ $\operatorname{Spec} A$ khi và chỉ khi $f_1, \dots, f_n$ sinh ra iđêan $A$. Với một $A$-môđun $M$, bó $\widetilde{M}$ có các lát cắt trên $D(f_{i_0}) \cap \dots \cap D(f_{i_p})$ là $M_{f_{i_0} \cdots f_{i_p}}$. Vậy phức Čech của nó là một phức gồm các địa phương hóa.

Lấy $A = M = \mathbb{Z}$, $f_1 = 2$ và $f_2 = 3$. Dãy khi đó là
$$ 0 \to \mathbb{Z} \to \mathbb{Z}[\tfrac{1}{2}] \times \mathbb{Z}[\tfrac{1}{3}] \to \mathbb{Z}[\tfrac{1}{6}] \to 0 , \qquad (c_1, c_2) \mapsto c_2 - c_1 . $$ {#eq:cech-two-three}
Dãy này là khớp. Một số vừa viết được với mẫu là lũy thừa của $2$, vừa viết được với mẫu là lũy thừa của $3$, là một số nguyên. Mỗi phân số $a/6^n$ tách được, vì $2^n$ và $3^n$ sinh ra iđêan $\mathbb{Z}$: chẳng hạn $\frac{1}{6} = \frac{1}{2} - \frac{1}{3}$. Với $A = k[x, y]$, $f_1 = x$ và $f_2 = y$, các phần tử này không sinh ra $A$, và $\frac{1}{xy}$ không tách được.

::: lemma lem:cech-standard (Phức chuẩn là khớp) {lean="none: phát biểu được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $A$ là một vành, giả sử $f_1, \dots, f_n \in A$ sinh ra iđêan $A$, và cho $M$ là một $A$-môđun. Khi đó dãy
$$ 0 \to M \to \prod_i M_{f_i} \to \prod_{i<j} M_{f_i f_j} \to \cdots \to M_{f_1 \cdots f_n} \to 0 $$ {#eq:cech-standard}
với các vi phân Čech là khớp. Vậy $\check{H}^0 = M$ và $\check{H}^p = 0$ với $p > 0$, đối với phủ của $\operatorname{Spec} A$ gồm các tập $D(f_i)$ và bó $\widetilde{M}$.
:::

::: proof
Gọi $N$ là một môđun đối đồng điều của dãy, ở một vị trí bất kỳ. Nếu $N_{f_j} = 0$ với mọi $j$ thì $N = 0$. Thật vậy, với $x \in N$ có một lũy thừa $f_j^m$ triệt tiêu $x$ với mọi $j$, và các lũy thừa $f_1^m, \dots, f_n^m$ cũng sinh ra $A$. Phép địa phương hóa là khớp. Vậy $N_{f_j}$ là đối đồng điều của dãy mà ta được khi làm cho $f_j$ khả nghịch. Đây là dãy ứng với phủ của $D(f_j)$ gồm các tập $D(f_j) \cap D(f_i)$, với $M_{f_j}$ ở phía trước. Một tập của phủ này là $D(f_j)$. Theo @lem:cech-resolution với $V = D(f_j)$, dãy này đồng luân với $0$. Do đó $N_{f_j} = 0$.
:::

Phép đồng luân với $n = 3$ và $j = 1$ được vẽ trong @fig:cech-homotopy. Sau khi $f_1$ trở thành khả nghịch, một đối xích trên $D(f_2) \cap D(f_3)$ và một đối xích trên $D(f_1) \cap D(f_2) \cap D(f_3)$ có cùng các giá trị. Phép đồng luân chuyển các giá trị từ các số hạng có chỉ số $1$ sang các số hạng không có chỉ số đó.

::: figure fig:cech-homotopy {fig=g14-cech-homotopy width=0.95}
Phức chuẩn của $f_1, f_2, f_3$ sau khi $f_1$ trở thành khả nghịch. Mỗi số hạng ứng với một tập $S \subseteq \{1, 2, 3\}$ các chỉ số. Các số hạng được chia thành các cặp bằng nhau, một số hạng có $1 \in S$ và một số hạng có $1 \notin S$. Phép đồng luân $h$ đi từ số hạng có $1 \in S$ về số hạng cùng cặp với nó, nên không còn lại gì.
:::

## Định lý triệt tiêu

::: theorem thm:cech-affine (Lược đồ afin không có đối đồng điều bậc cao) {lean="none: Mathlib không có sự triệt tiêu của đối đồng điều của các bó tựa mạch lạc trên lược đồ afin"}
Cho $X = \operatorname{Spec} A$ là một lược đồ afin và $\mathcal{F}$ là một bó tựa mạch lạc trên $X$. Khi đó $H^i(X, \mathcal{F}) = 0$ với mọi $i > 0$.
:::

Vành $A$ là một vành giao hoán bất kỳ, và không nhất thiết là Noether.

::: proof
Kế hoạch gồm bốn bước, và ta dùng quy nạp theo $i$ cho mọi $A$ và mọi $\mathcal{F}$ cùng một lúc.

1. Một lớp $\alpha \in H^i(X, \mathcal{F})$ trở thành $0$ trên các tập của một phủ hữu hạn gồm các tập mở cơ bản.
2. Đối đồng điều bậc thấp hơn của mọi phần giao bằng $0$ theo quy nạp.
3. Vậy $\alpha$ đến từ một lớp Čech của phủ này theo @lem:cech-low.
4. Theo @lem:cech-standard, không có lớp Čech nào như vậy ngoài lớp không.

*Bước 1.* Cho $i \geq 1$, và giả sử định lý đúng ở các bậc $q$ với $0 < q < i$. Theo @prop:drvf-locally-zero, mỗi điểm của $X$ có một lân cận mở mà trên đó $\alpha$ bằng $0$. Ta có thể lấy lân cận này có dạng $D(f)$. Vì $X$ là tựa compact, một số hữu hạn các tập này, $D(f_1), \dots, D(f_n)$, phủ $X$.

*Bước 2.* Phần giao $U_{i_0 \dots i_p}$ là $D(g)$ với $g = f_{i_0} \cdots f_{i_p}$. Đó là lược đồ afin $\operatorname{Spec} A_g$, và $\mathcal{F}|_{D(g)}$ là tựa mạch lạc. Vậy $H^q(D(g), \mathcal{F}) = 0$ với $0 < q < i$. Với $i = 1$, ở bước này không có gì phải chứng minh.

*Bước 3.* Theo @lem:cech-low, hạt nhân của $H^i(X, \mathcal{F}) \to \prod_j H^i(D(f_j), \mathcal{F})$ là $\check{H}^i(\mathfrak{U}, \mathcal{F})$ với $\mathfrak{U} = (D(f_j))_j$. Lớp $\alpha$ thuộc hạt nhân này.

*Bước 4.* Theo @thm:qcoh-affine, $\mathcal{F} = \widetilde{M}$ với $M = \Gamma(X, \mathcal{F})$. Vậy $\check{H}^i(\mathfrak{U}, \mathcal{F}) = 0$ theo @lem:cech-standard, và $\alpha = 0$.
:::

Cả hai giả thiết đều cần thiết. Mặt phẳng bỏ đi gốc tọa độ không phải là afin và có lớp của $\frac{1}{xy}$. Trên đường thẳng afin trên một trường có một bó nhóm abel với $H^1 \cong \mathbb{Z}$ (@ex:shfc-sharp). Bó này không tựa mạch lạc.

::: pitfall pit:cech-affine-all
Định lý không nói rằng một lược đồ afin không có đối đồng điều. Không gian tôpô của nó có thể có các nhóm $H^i$ khác không với các bó nhóm abel khác, và các phần tử khả nghịch $\mathcal{O}_X^\times$ tạo thành một bó như vậy: theo @cor:shfc-picard, ta có $H^1(X, \mathcal{O}_X^\times) = \operatorname{Pic}(X)$. Với $A = \mathbb{Z}[\sqrt{-5}]$, nhóm này khác $0$.
:::

::: check chk:cech-affine

1. Viết $\frac{1}{30}$ dưới dạng $a + b + c$ với $a \in \mathbb{Z}[\frac{1}{6}]$, $b \in \mathbb{Z}[\frac{1}{10}]$ và $c \in \mathbb{Z}[\frac{1}{15}]$. Điều này cho thấy phần nào của @eq:cech-standard đối với $\mathbb{Z}$ và $2, 3, 5$?
2. Chứng minh của @thm:cech-affine dùng tính tựa compact của $X$ ở chỗ nào?
3. Cho $f \in A$, và cho $n = 1$ trong @lem:cech-standard. Bổ đề nói gì?
:::
