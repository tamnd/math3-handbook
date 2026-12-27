---
title: "Tập hợp, không gian vectơ, nhóm có thứ tự"
source: content/F8-model-theory/04-quantifier-elimination/05-qelm-examples.md
source_hash: "1babe362"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn dùng rất tốt khi ta biết một phần tử của một mô hình có quan hệ thế nào với một cấu trúc con chung. Trong mục này chỉ có vài quan hệ như vậy: một phần tử là một điểm của cấu trúc con, hoặc ở xa cấu trúc con, hoặc nằm trong một khoảng.

## Tập hợp và không gian vectơ

Nhắc lại lý thuyết $T_\infty$ các tập vô hạn, trong ngôn ngữ không có ký hiệu nào, và lý thuyết $T_K$ các không gian vectơ vô hạn trên một trường $K$. Ngôn ngữ $\mathcal{L}_K$ của $T_K$ có $+$, $0$ và một hàm $v \mapsto \lambda v$ cho mỗi $\lambda \in K$. Với một trường hữu hạn $K$, các tiên đề phải nói, với mỗi $n$, rằng có ít nhất $n$ phần tử. Với một trường vô hạn, chỉ cần nói rằng có một phần tử khác $0$.

::: theorem thm:qelm-examples (Tập vô hạn và không gian vectơ)
1. Lý thuyết $T_\infty$ có tính chất khử lượng từ và đầy đủ.
2. Với mỗi trường $K$, lý thuyết $T_K$ có tính chất khử lượng từ và đầy đủ.
3. Cho $\mathfrak{M}$ là một mô hình của $T_\infty$ hoặc của $T_K$. Mỗi tập con của $M$ định nghĩa được với tham số thì hữu hạn hoặc có phần bù hữu hạn.
:::

::: proof
1. F2 chứng minh điều này trong @exr:dfn-infinite-sets-qe. Điều này cũng suy ra từ tiêu chuẩn như trong @ex:qelm-test-dlo, bỏ đi thứ tự. Lý thuyết đầy đủ theo phần 2 của @prop:qelm-complete.
2. Cho $V$ và $W$ là các không gian vô hạn có một cấu trúc con chung $A$. Tập này chứa $0$ và đóng đối với $+$ và đối với mọi vô hướng, nên $A$ là một không gian con chung. Cho $\varphi(x, a)$ là một hội các literal có tham số trong $A$, và cho $d \in V$ là một nghiệm. Mỗi công thức nguyên tử tương đương với một phương trình $\lambda x = b$ với $\lambda \in K$ và $b \in A$, vì ta có thể gom các hạng tử về một vế. Nếu $\lambda = 0$, thì $x$ không xuất hiện, và phương trình có cùng chân trị trong $V$ và trong $W$. Nếu $\varphi$ chứa một phương trình với $\lambda \neq 0$, thì $d = \lambda^{-1} b \in A$, nên $d$ cũng là một nghiệm trong $W$. Nếu $\varphi$ không chứa phương trình nào như vậy, thì các literal chứa $x$ là hữu hạn điều kiện dạng $\lambda x \neq b$ với $\lambda \neq 0$. Mỗi điều kiện loại đi một phần tử của $W$. Vì $W$ vô hạn, có một nghiệm trong không gian này. Theo @thm:qelm-test, $T_K$ có tính chất khử lượng từ. Không gian $0$ là một cấu trúc cho $\mathcal{L}_K$ và nhúng được vào mỗi mô hình, nên $T_K$ đầy đủ theo @prop:qelm-complete.
3. Tập này được định nghĩa bởi một công thức $\theta(x, a)$ không có lượng từ. Theo phần 2 của chứng minh này, hoặc vì trong $T_\infty$ chỉ có thể có $x = b$, mỗi công thức nguyên tử trong $\theta$ định nghĩa tập rỗng, một điểm, hoặc toàn bộ $M$. Họ các tập hữu hạn hoặc có phần bù hữu hạn đóng đối với phép lấy phần bù, hợp và giao. Vậy tập định nghĩa bởi $\theta(x, a)$ thuộc họ này.
:::

Chương 1 đã chỉ ra bằng cách đếm mô hình rằng các lý thuyết này đầy đủ. Bây giờ ta biết nhiều hơn: một không gian con vô hạn $V$ của $W$ là một cấu trúc con sơ cấp. Một đường thẳng trong $\mathbb{Q}^2$ thỏa mãn đúng những công thức về các vectơ của chính nó mà mặt phẳng thỏa mãn.

Trong phần 3, việc một không gian có nhiều không gian con không ảnh hưởng gì. Một đường thẳng trong mặt phẳng $\mathbb{Q}^2$ là vô hạn, và phần bù của đường thẳng ấy cũng vô hạn. Vậy không công thức nào của $\mathcal{L}_{\mathbb{Q}}$ với tham số định nghĩa được một đường thẳng trong mặt phẳng. Công thức $\exists \lambda \, (x = \lambda a)$ không được phép dùng, vì $\lambda$ không phải là một vectơ.

## Các nhóm có thứ tự

Một *nhóm abel có thứ tự* là một nhóm abel $G$ với một thứ tự tuyến tính sao cho $x < y$ kéo theo $x + z < y + z$. Ngôn ngữ là $\{+, -, 0, <\}$. Một phần tử $g$ thỏa mãn $g > 0$ được gọi là *dương*. Tổng của các phần tử dương là dương. Vậy $ng \neq 0$ với $g \neq 0$ và $n \geq 1$, và $x < y$ đúng khi và chỉ khi $nx < ny$.

::: definition def:qelm-doag (Nhóm abel chia được có thứ tự)
Một **nhóm abel chia được có thứ tự** là một nhóm abel có thứ tự $G \neq 0$ sao cho với mỗi $g \in G$ và mỗi $n \geq 1$, có một $h \in G$ thỏa mãn $nh = g$. Lý thuyết của các nhóm này là $\operatorname{DOAG}$.
:::

Phần tử $h$ là duy nhất, vì $nh = nh'$ cho ta $n(h - h') = 0$. Ta viết phần tử này là $g / n$. Các nhóm $\mathbb{Q}$, $\mathbb{R}$ và $\{a + b \sqrt{2} : a, b \in \mathbb{Q}\}$ là các ví dụ. Một ví dụ khác là $\mathbb{Q}^2$ với thứ tự từ điển, trong đó $(0, 1)$ nhỏ hơn $(1, 0) / n$ với mỗi $n$. Thứ tự của một nhóm abel chia được có thứ tự là trù mật và không có điểm đầu mút: giữa $g < h$ có $(g + h) / 2$, và $g - p < g < g + p$ với một phần tử dương $p$.

::: theorem thm:qelm-doag (Các nhóm abel chia được có thứ tự)
Lý thuyết $\operatorname{DOAG}$ có tính chất khử lượng từ và đầy đủ.
:::

::: proof
Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các mô hình có một cấu trúc con chung $A$. Đó là một nhóm con chung với cùng một thứ tự trong cả hai. Cho $d \in M$ là một nghiệm của $\varphi(x, a)$. Mỗi công thức nguyên tử tương đương với $nx + b = 0$ hoặc $nx + b > 0$ với $n \in \mathbb{Z}$ và $b \in A$. Phủ định của $t > 0$ là $t = 0 \vee -t > 0$, và phủ định của $t = 0$ là $t > 0 \vee -t > 0$. Tại giá trị $d$, một trong hai thành phần của phép tuyển là đúng, và ta thay phủ định bằng thành phần này. Vậy ta có thể giả sử $\varphi$ là một hội các công thức $nx + b = 0$ và $nx + b > 0$. Nếu $n = 0$, chân trị là như nhau trong $\mathfrak{M}$ và $\mathfrak{N}$.

*Trường hợp 1: $\varphi$ chứa một phương trình $nx + b = 0$ với $n \neq 0$.* Ta có thể giả sử $n \geq 1$. Khi đó $nd = -b$. Gọi $e$ là phần tử của $N$ thỏa mãn $ne = -b$. Với một hạng thức khác bất kỳ $mx + b'$, ta có
$$ n (md + b') = nb' - mb = n (me + b') . $$
Biểu thức ở giữa là một phần tử của $A$. Phần tử này có cùng dấu trong $\mathfrak{M}$ và $\mathfrak{N}$, và phép nhân với $n$ không làm đổi dấu. Vậy $e$ là một nghiệm của $\varphi$.

*Trường hợp 2: không có phương trình nào như vậy.* Mọi literal chứa $x$ là các bất đẳng thức ngặt. Sau khi nhân với các số nguyên dương, tất cả có chung một hệ số $n \geq 1$ đứng trước $x$:
$$ b_1 < nx, \; \dots, \; b_k < nx, \; nx < c_1, \; \dots, \; nx < c_l \qquad (b_i, c_j \in A) . $$
Vì $nd$ nằm giữa các cận, mỗi $b_i$ nhỏ hơn mỗi $c_j$. Thứ tự của $\mathfrak{N}$ là trù mật và không có điểm đầu mút. Vậy có $e' \in N$ nằm trên mọi $b_i$ và dưới mọi $c_j$, kể cả khi không có cận dưới hoặc không có cận trên. Khi đó $e = e' / n$ là một nghiệm của $\varphi$ trong $\mathfrak{N}$.

Theo @thm:qelm-test, $\operatorname{DOAG}$ có tính chất khử lượng từ. Nhóm $0$ là một cấu trúc con của mỗi mô hình, nên lý thuyết này đầy đủ theo @prop:qelm-complete.
:::

@fig:qelm-interval cho thấy Trường hợp 2 với ba điều kiện về $x$. Chứng minh này cũng là một thuật toán: nhân lên, rồi viết rằng mỗi cận dưới nằm dưới mỗi cận trên.

::: figure fig:qelm-interval {fig=f8-qelm-interval width=0.95}
Các điều kiện $a < 2x$, $b < 3x$ và $x < c$ trong một nhóm chia được có thứ tự. Sau khi nhân với $3$, $2$ và $6$, các điều kiện này nói rằng $6x$ nằm trên $3a$ và $2b$ và nằm dưới $6c$. Vậy có một nghiệm khi và chỉ khi $3a < 6c$ và $2b < 6c$. Hình được vẽ với các giá trị $a = 1$, $b = 3$ và $c = 2$ trong $\mathbb{Q}$, khi đó $x$ nằm giữa $1$ và $2$.
:::

Vậy tất cả các nhóm abel chia được có thứ tự thỏa mãn cùng các câu như nhau. Nói riêng, $(\mathbb{Q}, +, -, 0, <) \preccurlyeq (\mathbb{R}, +, -, 0, <)$. Một hệ bất phương trình tuyến tính có hệ số hữu tỉ, nếu có một nghiệm thực, thì có một nghiệm hữu tỉ.

## Đường thẳng

::: corollary cor:qelm-doag-line (Các tập con định nghĩa được của một nhóm có thứ tự)
Cho $G$ là một nhóm abel chia được có thứ tự. Một tập con của $G$ định nghĩa được với tham số khi và chỉ khi tập ấy là một hợp hữu hạn của các điểm và của các khoảng $(c, d) = \{x : c < x < d\}$ với $c, d \in G \cup \{-\infty, \infty\}$.
:::

::: proof
Các điểm và các khoảng định nghĩa được với tham số là các đầu mút của chúng. Ngược lại, cho tập được định nghĩa bởi một công thức $\theta(x, a)$ không có lượng từ. Một công thức nguyên tử $nx + b = 0$ hoặc $nx + b > 0$ với $n \neq 0$ định nghĩa một điểm $\{-b / n\}$ hoặc một khoảng có một đầu mút là $-b / n$ và một đầu vô hạn. Với $n = 0$, công thức này định nghĩa $\emptyset$ hoặc $G$. Gọi $g_1 < \dots < g_k$ là tất cả các đầu mút hữu hạn xuất hiện. Các đầu mút này cắt $G$ thành $k$ điểm và $k + 1$ khoảng. Trên mỗi mảnh này, mỗi công thức nguyên tử của $\theta$ có một chân trị không đổi. Vậy tập đang xét là hợp của một số mảnh.
:::

Vậy $\mathbb{Z}$ không định nghĩa được trong $(\mathbb{R}, +, -, 0, <)$, kể cả với tham số. Tập này vô hạn và không chứa khoảng không rỗng nào. Một cấu trúc có thứ tự trù mật trong đó mọi tập con định nghĩa được của đường thẳng đều là hợp hữu hạn của các điểm và các khoảng được gọi là o-cực tiểu (o-minimal). Chương 13 nghiên cứu các cấu trúc ấy, và $\operatorname{DOAG}$ là ví dụ đầu tiên sau các thứ tự trù mật. Các tập con của $G^2$ có thể có nhiều dạng hơn, nhưng biên của chúng gồm các phần của những đường thẳng $mx + ny + b = 0$. @exr:qelm-no-product dùng điều này để chỉ ra rằng phép nhân của $\mathbb{R}$ không định nghĩa được từ phép cộng và thứ tự.

::: check chk:qelm-examples

1. Khử lượng từ khỏi $\exists x \, (a < 2x \wedge 3x < b)$ trong $\operatorname{DOAG}$.
2. Vì sao $\operatorname{DOAG}$ phải loại trừ nhóm $0$?
3. Nêu một tập con định nghĩa được của mặt phẳng $\mathbb{Q}^2$, xem là một nhóm có thứ tự với thứ tự từ điển, sao cho tập ấy vô hạn và có phần bù vô hạn. Có đường thẳng nào định nghĩa được trong cấu trúc này không?
:::
