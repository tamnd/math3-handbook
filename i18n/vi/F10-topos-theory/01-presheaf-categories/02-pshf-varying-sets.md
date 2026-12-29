---
title: "Tiền bó như các tập biến thiên"
source: content/F10-topos-theory/01-presheaf-categories/02-pshf-varying-sets.md
source_hash: "9177f8e0"
translator: agent
reviewed_by: ""
---

Mục 1.1 có hai tập hợp và một ánh xạ giữa chúng. Nói chung một tập biến thiên có nhiều giai đoạn, và có nhiều cách đi từ một giai đoạn sang một giai đoạn khác. Mục này cố định các từ cho điều đó, và đưa ra các ví dụ sẽ trở lại trong mỗi mục sau.

## Giai đoạn và hạn chế

Cho $\mathcal{C}$ là một phạm trù nhỏ. Ta viết $fg$ cho hợp thành $f \circ g$, vậy $g$ đi trước. Một tiền bó $P$ trên $\mathcal{C}$ là một hàm tử $\mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ (@def:yon-presheaf). Nó cho một tập $P(c)$ với mỗi vật $c$, và một ánh xạ $P(f) \colon P(c) \to P(d)$ với mỗi mũi tên $f \colon d \to c$.

::: definition def:pshf-stages (Giai đoạn và hạn chế) {lean="none: định nghĩa chỉ đặt tên cho các phần của một tiền bó, mà Mathlib có dưới dạng một hàm tử vào Type"}
Cho $P$ là một tiền bó trên một phạm trù nhỏ $\mathcal{C}$. Các vật của $\mathcal{C}$ là các *giai đoạn*. Một phần tử của $P$ tại giai đoạn $c$ là một phần tử $x \in P(c)$. Với một mũi tên $f \colon d \to c$, *hạn chế* của $x$ theo $f$ là
$$ x \cdot f = P(f)(x) \in P(d) . $$
Một ánh xạ giữa các tiền bó $\alpha \colon P \to Q$ là một phép biến đổi tự nhiên. Ta viết $\mathsf{PSh}(\mathcal{C})$ cho phạm trù các tiền bó trên $\mathcal{C}$ và các ánh xạ giữa chúng.
:::

Hai luật hàm tử của $P$ trở thành hai quy tắc cho phép hạn chế. Với $x \in P(c)$, $f \colon d \to c$ và $g \colon e \to d$,
$$ x \cdot 1_c = x , \qquad x \cdot (fg) = (x \cdot f) \cdot g . $$
Quy tắc thứ hai đúng vì $P(fg) = P(g) \circ P(f)$: trước hết ta hạn chế theo $f$, rồi theo $g$. Đây là các quy tắc của một tác động phải, với một tập tại mỗi giai đoạn. Ngược lại, các tập $P(c)$ với các ánh xạ $x \mapsto x \cdot f$ tuân theo hai quy tắc ấy là một tiền bó. Một ánh xạ $\alpha$ là một họ các ánh xạ $\alpha_c \colon P(c) \to Q(c)$, và tính tự nhiên của nó nói rằng nó giao hoán với phép hạn chế:
$$ \alpha_d(x \cdot f) = \alpha_c(x) \cdot f . $$

Hãy đọc một mũi tên $f \colon d \to c$ như một cách đi từ giai đoạn $c$ sang giai đoạn $d$. Mỗi phần tử tại $c$ cho một phần tử tại $d$. Hai phần tử tại $c$ có thể cho cùng một phần tử tại $d$, như Ann và Bo. Một phần tử tại $d$ không nhất thiết đến từ một phần tử tại $c$. Trong ví dụ về các ngày, mũi tên đi từ ngày mai tới hôm nay. Phép hạn chế đưa một tên của hôm nay tới mục của nó ngày mai.

## Các ví dụ xuyên suốt

Các ví dụ dưới đây trở lại trong mỗi mục. Các đồ thị trở lại nhiều nhất, vì chúng đủ nhỏ để vẽ được mà vẫn cho thấy mỗi hiện tượng mới.

::: example ex:pshf-running (Năm loại tập biến thiên)
1. *Xích.* Xích $[n]$ có các vật $0, 1, \dots, n - 1$ và một mũi tên $d \to c$ khi $d \le c$. Một tiền bó trên $[n]$ là một hàng các tập và ánh xạ $P(n-1) \to \dots \to P(1) \to P(0)$. Hãy đọc giai đoạn $n - 1$ là ngày đầu tiên và giai đoạn $0$ là ngày cuối cùng. Sổ tên của Mục 1.1 là một tiền bó trên $[2]$. Tập $P(1)$ của nó có bốn tên của hôm nay, và $P(0)$ có ba mục của ngày mai.
2. *Tập sắp thứ tự bộ phận.* Mỗi tiền thứ tự là một phạm trù có nhiều nhất một mũi tên từ $d$ tới $c$, và mũi tên ấy có mặt khi $d \le c$. Với một không gian $X$, các tập mở sắp thứ tự theo quan hệ bao hàm tạo thành một tập sắp thứ tự bộ phận. Các hàm liên tục $U \to \mathbb{R}$ tạo thành một tiền bó trên nó, và $x \cdot f$ là hạn chế của $x$ vào tập mở nhỏ hơn. Từ “hạn chế” bắt nguồn từ đây.
3. *Đồ thị có hướng.* Phạm trù $\mathbb{G}$ có hai vật $V$ và $E$, và ngoài các mũi tên đồng nhất nó có hai mũi tên $s, t \colon V \to E$. Một tiền bó $X$ trên $\mathbb{G}$ là một tập $X(V)$ các đỉnh và một tập $X(E)$ các cạnh. Mỗi cạnh $e$ có một nguồn $e \cdot s$ và một đích $e \cdot t$. Một ánh xạ giữa các tiền bó đưa đỉnh tới đỉnh và cạnh tới cạnh, và nó giữ nguyên nguồn và đích. Vậy nó là một ánh xạ đồ thị. Đồ thị được phép có khuyên và các cạnh song song. F6 có ví dụ này với các tên khác (@ex:yon-presheaves).
4. *Đồ thị có các khuyên được chọn.* Thêm vào $\mathbb{G}$ một mũi tên $r \colon E \to V$ với $r s = r t = 1_V$. Khi đó $s r$ và $t r$ là hai mũi tên nữa $E \to E$. Bây giờ một tiền bó còn chọn với mỗi đỉnh $v$ khuyên $v \cdot r$, với nguồn $v \cdot r \cdot s = v \cdot (rs) = v$ và đích $v$. Đó là các đồ thị phản xạ. Chúng là một loại đồ thị thứ hai, với một phạm trù các giai đoạn khác.
5. *Tác động.* Một vị nhóm $M$ là một phạm trù có một vật $\ast$ mà các mũi tên là các phần tử của $M$, với tích làm hợp thành. Một tiền bó trên $M$ là một tập $X$ cùng một ánh xạ $(x, m) \mapsto x \cdot m$ sao cho $x \cdot 1 = x$ và $x \cdot (mn) = (x \cdot m) \cdot n$. Đây là một tác động phải của $M$ lên $X$, và các ánh xạ là các ánh xạ giao hoán với tác động. Với một nhóm $G$, A3 dùng các tác động trái (@def:act-action). Quy tắc $g \ast x = x \cdot g^{-1}$ biến một tác động phải thành một tác động trái, vì $g \ast (h \ast x) = x \cdot (h^{-1} g^{-1}) = (gh) \ast x$. Cùng quy tắc ấy biến một tác động trái trở lại thành một tác động phải. Vậy các tiền bó trên $G$ là các $G$-tập của A3.
:::

Trong mỗi ví dụ các giai đoạn chỉ là vài vật, nhưng một tiền bó có thể lớn. Một đồ thị có thể có bao nhiêu đỉnh và cạnh cũng được, và một tập với một tác động có thể vô hạn. Phạm trù $\mathcal{C}$ là cái khuôn, và một tiền bó lấp đầy cái khuôn ấy bằng các tập hợp.

## Các tiền bó biểu diễn được

Mỗi giai đoạn $c$ cho một tiền bó $\mathsf{y}(c) = \operatorname{Hom}(-, c)$ (@def:yon-embedding). Các phần tử của nó tại giai đoạn $d$ là các mũi tên $f \colon d \to c$, và phép hạn chế là phép hợp thành: $f \cdot g = fg$. Phần tử $1_c$ tại giai đoạn $c$ cho mỗi phần tử khác, vì $f = 1_c \cdot f$. Vậy $\mathsf{y}(c)$ là tập biến thiên có một phần tử tại giai đoạn $c$, và tại các giai đoạn khác chỉ có những gì phần tử này buộc phải có.

Bổ đề Yoneda (@thm:yon-lemma) làm cho điều này chính xác. Với mỗi tiền bó $P$, ánh xạ $\alpha \mapsto \alpha_c(1_c)$ là một song ánh từ tập các ánh xạ $\mathsf{y}(c) \to P$ lên $P(c)$. Ánh xạ ngược của nó đưa $x \in P(c)$ tới ánh xạ $f \mapsto x \cdot f$. Vậy một phần tử của $P$ tại giai đoạn $c$ cũng chính là một ánh xạ $\mathsf{y}(c) \to P$. Ta dùng điều này trong mỗi mục.

::: example ex:pshf-representables (Các tiền bó biểu diễn được)
1. Trong xích $[n]$, tiền bó $\mathsf{y}(c)$ có một phần tử tại mỗi giai đoạn $k \le c$ và không có phần tử nào tại các giai đoạn $k > c$. Theo ngôn ngữ các ngày, nó là một phần tử xuất hiện vào ngày $c$ rồi ở lại.
2. Với các đồ thị, $\mathsf{y}(V)$ có một đỉnh $1_V$ và không có cạnh nào, vì không có mũi tên $E \to V$. Đồ thị $\mathsf{y}(E)$ có hai đỉnh $s$ và $t$ và một cạnh $1_E$, với nguồn $1_E \cdot s = s$ và đích $t$. Vậy nó là một cạnh với hai đầu mút khác nhau. Một ánh xạ $\mathsf{y}(E) \to X$ là một cạnh của $X$, như bổ đề Yoneda nói.
3. Với các đồ thị phản xạ, $\mathsf{y}(V)$ là một đỉnh cùng khuyên được chọn $r$ của nó. Đồ thị $\mathsf{y}(E)$ có các đỉnh $s$ và $t$ và ba cạnh $1_E$, $sr$ và $tr$. Đó là một cạnh và hai khuyên được chọn tại hai đầu mút của nó.
4. Với một vị nhóm $M$, tiền bó $\mathsf{y}(\ast)$ là $M$ với tác động $x \cdot m = xm$. Với nhóm $\mathbb{Z}/3$ có phần tử sinh $g$, tác động của $g$ di chuyển ba phần tử theo một vòng.
:::

@fig:pshf-representables vẽ ba trong số các tiền bó này.

::: figure fig:pshf-representables {fig=f10-pshf-representables width=0.9}
Các tiền bó biểu diễn được. (a) Xích $0 < 1 < 2$: hàng của $c$ cho thấy $\mathsf{y}(c)$, với một chấm tại mỗi giai đoạn $k \le c$, nên các hàng tạo thành một tam giác. (b) Đồ thị: $\mathsf{y}(V)$ là một đỉnh, và $\mathsf{y}(E)$ là một cạnh $1_E$ từ đỉnh $s$ tới đỉnh $t$. (c) Nhóm $\mathbb{Z}/3$: phần tử $g$ tác động lên $\mathsf{y}(\ast)$ như một vòng gồm ba phần tử. Chương trình tính mỗi hình từ $\mathsf{y}(c)(d) = \operatorname{Hom}(d, c)$.
:::

Các tiền bó biểu diễn được là các viên gạch. Mỗi tiền bó là một đối giới hạn của các tiền bó biểu diễn được, một tiền bó cho mỗi phần tử của nó (@thm:kan-density). Với các đồ thị điều này là hiển nhiên. Một đồ thị được dán từ một bản sao của $\mathsf{y}(V)$ cho mỗi đỉnh và một bản sao của $\mathsf{y}(E)$ cho mỗi cạnh, dán tại các đầu mút.

::: check chk:pshf-varying-sets
1. Hãy viết sổ tên của Mục 1.1 như một tiền bó trên $[2]$. Liệt kê $P(0)$, $P(1)$ và ánh xạ hạn chế. Phần nào của mỗi tập chứa các thành viên?
2. Với các đồ thị phản xạ, hãy tính các hợp thành $(sr)(tr)$ và $(tr)(sr)$.
3. Cho $M = \{1, e\}$ với $ee = e$. Hãy mô tả $\mathsf{y}(\ast)$ và tác động của $e$ lên nó.
4. Cho $X$ là đồ thị có một đỉnh và một khuyên. Liệt kê các ánh xạ $\mathsf{y}(E) \to X$ và $\mathsf{y}(V) \to X$.
:::
