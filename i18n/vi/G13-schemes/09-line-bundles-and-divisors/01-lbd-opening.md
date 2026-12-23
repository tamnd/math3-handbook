---
title: "Một iđêan như một phân thớ đường"
source: content/G13-schemes/09-line-bundles-and-divisors/01-lbd-opening.md
source_hash: "a10f960f"
translator: agent
reviewed_by: ""
---

## Hai phần tử sinh, mỗi lúc một phần tử

Cho $A = \mathbb{Z}[\sqrt{-5}]$, $w = 1 + \sqrt{-5}$ và $\bar{w} = 1 - \sqrt{-5}$. Khi đó $w\bar{w} = 6$. Ta xét iđêan $P = (2, w)$ và bó $\widetilde{P}$ của nó trên $X = \operatorname{Spec} A$. Vì $3 - 2 = 1$, các tập mở $D(2)$ và $D(3)$ phủ $X$.

Trên $D(2)$, số $2$ là phần tử khả nghịch. Vậy $P_2 = A_2$, và $2$ sinh ra nó. Trên $D(3)$ ta có
$$ 2 = \frac{\bar{w}}{3} \cdot w , $$ {#eq:lbd-opening-relation}
nên $P_3 = wA_3$. Vành $A$ là một miền nguyên. Vậy phép nhân với một phần tử khác không là đơn ánh, và ta được các đẳng cấu
$$ \mathcal{O}_{D(2)} \xrightarrow{\ \cdot 2\ } \widetilde{P}|_{D(2)} , \qquad \mathcal{O}_{D(3)} \xrightarrow{\ \cdot w\ } \widetilde{P}|_{D(3)} . $$ {#eq:lbd-opening-trivial}
Do đó $\widetilde{P}$ là tự do địa phương hạng $1$.

Bó này không tự do. Một $A$-môđun tự do hạng $1$ trong $A$ là một iđêan chính. Nếu $P = (a)$ với $a = c + d\sqrt{-5}$, thì chuẩn $c^2 + 5d^2$ của $a$ là ước của chuẩn $4$ của $2$ và của chuẩn $6$ của $w$. Vậy nó là $1$ hoặc $2$. Nó không phải là $2$, vì $c^2 + 5d^2 = 2$ không có nghiệm nguyên. Nếu nó là $1$ thì $a$ khả nghịch và $P = A$. Nhưng $P$ gồm các phần tử $c + d\sqrt{-5}$ với $c + d$ chẵn, nên $1 \notin P$.

## Phần tử khả nghịch trên phần giao

Trên $D(2) \cap D(3) = D(6)$, cả hai phần tử $2$ và $w$ đều sinh ra bó. Thương của chúng
$$ g = \frac{w}{2} = \frac{1 + \sqrt{-5}}{2} $$ {#eq:lbd-opening-unit}
là một phần tử khả nghịch của $A_6$, với nghịch đảo $\bar{w}/3$. Một lát cắt của $\widetilde{P}$ trên $D(6)$ là $a \cdot 2 = b \cdot w$ với $a = gb$. Vậy $\widetilde{P}$ là hai bản sao của bó cấu trúc, một trên $D(2)$ và một trên $D(3)$, dán với nhau bằng phép nhân với $g$ (@fig:lbd-transition). Bó $\mathcal{O}(1)$ trên $\mathbb{P}^1$ có cùng dạng này: ở đó các cơ sở là $x_0$ và $x_1$, và phần tử khả nghịch là $x_1/x_0$.

::: figure fig:lbd-transition {fig=g13-lbd-transition width=0.95}
Một phân thớ đường từ hai mảnh tầm thường. Cạnh dưới của mỗi hộp là giá trị $0$. Trên $U_1$ và trên $U_2$, bó là tự do, với các cơ sở $e_1$ và $e_2$. Trên phần giao, $e_2 = g e_1$ với một phần tử khả nghịch $g$, nên một lát cắt có tọa độ $b$ trên $U_2$ thì có tọa độ $a = gb$ trên $U_1$. Với iđêan $P$, các mảnh là $D(2)$ và $D(3)$, các cơ sở là $2$ và $w$, và $g = w/2$.
:::

Giả sử ta viết được $g = u_2/u_1$ với các phần tử khả nghịch $u_1$ của $A_2$ và $u_2$ của $A_3$. Khi đó $2u_2 = wu_1$ trên $D(6)$. Các phần tử $w/u_2$ trên $D(3)$ và $2/u_1$ trên $D(2)$ sẽ trùng nhau ở đó và cho một phần tử sinh duy nhất của $P$. Ta đã thấy rằng không có phần tử sinh như vậy. Vậy phần tử khả nghịch $g$ không phải là một thương như thế, và mệnh đề này về các phần tử khả nghịch là một mệnh đề về nhóm lớp của $A$.

## Ví dụ cho thấy điều gì

Ba câu hỏi dẫn dắt chương này, và iđêan $P$ minh họa từng câu.

*Có những phân thớ đường nào?* Ở đây $P^2 = (2)$, như bạn sẽ tính trong @exr:lbd-square. Vậy $\widetilde{P} \otimes \widetilde{P}$ là tự do. Ta sẽ thấy rằng có hai phân thớ đường trên $X$, sai khác một đẳng cấu.

*Các không điểm của một lát cắt là gì?* Phần tử $2 \in P$ là một lát cắt của $\widetilde{P}$. Nó sinh ra bó trên $D(2)$. Trên $D(3)$, nó bằng $\bar{w}/3$ nhân với phần tử sinh. Vậy nó có không điểm đúng tại các iđêan nguyên tố chứa $\bar{w}$ và không chứa $3$. Vành $A/(\bar{w})$ là $\mathbb{Z}/6$, nên có một iđêan nguyên tố như vậy, và đó chính là $P$.

*Nó cho những ánh xạ nào?* Trong @exr:schm-class-group, bạn đã tìm được một cấu xạ từ $\operatorname{Spec} A$ đến $\mathbb{P}^1_{\mathbb{Z}}$ mà không vectơ $(a_0, a_1) \in A^2$ nào cho. Cấu xạ ấy được cho bởi bó $\widetilde{P}$ cùng hai lát cắt $2$ và $w$ của nó. Trong @sec:lbd-maps, ta chứng minh rằng mọi cấu xạ đến không gian xạ ảnh đều xuất hiện theo cách này.

::: check chk:lbd-opening
1. Chứng tỏ rằng iđêan $(3, w)$ của $\mathbb{Z}[\sqrt{-5}]$ được sinh bởi một phần tử trên $D(2)$ và bởi một phần tử trên $D(3)$. Tìm phần tử khả nghịch trên phần giao.
2. Cho $A$ là một miền nguyên và $I = (a, b)$ với $a, b \neq 0$. Giả sử $sa \in (b)$ và $tb \in (a)$ với $s + t = 1$. Chứng tỏ rằng $\widetilde{I}$ là tự do địa phương hạng $1$.
3. Iđêan $(x, y)$ của $k[x, y]$ được sinh bởi $x$ trên $D(x)$ và bởi $y$ trên $D(y)$. Vì sao lập luận của mục này không áp dụng được?
4. Lát cắt $w$ của $\widetilde{P}$ có không điểm trên $D(3)$ hay không? Tìm các iđêan nguyên tố của $A$ mà tại đó $w$ không sinh ra $\widetilde{P}$.
:::
