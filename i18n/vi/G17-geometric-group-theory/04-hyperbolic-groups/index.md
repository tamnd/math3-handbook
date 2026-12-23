---
title: "Nhóm hyperbolic"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/index.md
source_hash: "4369a7d1"
translator: agent
reviewed_by: ""
---

Trong một tam giác lớn của mặt phẳng, điểm giữa của một cạnh có thể ở xa hai cạnh kia. Trong một cây thì không thể như vậy: mỗi cạnh nằm trong hai cạnh kia. Mặt phẳng hyperbolic gần giống như một cây. Dù một tam giác lớn đến đâu, mỗi cạnh của nó cách hai cạnh kia không quá $0.8814$ (@fig:hypg-opening).

::: figure fig:hypg-opening {fig=g17-hypg-opening width=1.0}
Một tam giác trong mặt phẳng, trong một cây và trong mô hình đĩa của mặt phẳng hyperbolic. Vùng tô màu là lân cận của hai cạnh, với bán kính $1$ trong (a) và $0.8814$ trong (c). Trong (b), cạnh thứ ba nằm trong hai cạnh kia.
:::

Gromov lấy tính chất này của các tam giác làm định nghĩa. Nó có nghĩa với mỗi không gian trắc địa, nên cũng có nghĩa với đồ thị Cayley của một nhóm. Nó chi phối các phép trình bày của nhóm, bài toán từ, các nhóm con và hình dạng của nhóm ở vô cực.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định trong các ví dụ xem một không gian có hyperbolic hay không, và tính một hằng số;
- chứng minh rằng một đường tựa trắc địa trong một không gian hyperbolic luôn ở gần một đường trắc địa;
- giải bài toán từ trong một nhóm hyperbolic bằng thuật toán Dehn;
- chứng tỏ một nhóm không hyperbolic, nhờ một nhóm con mà nó chứa;
- tìm các nhóm con tự do bằng bổ đề bóng bàn;
- dùng biên của một nhóm hyperbolic để phân biệt các nhóm.

## Kiến thức cần có

Từ Chương 1 bạn cần không gian trắc địa (@def:wmet-geodesic-space), đồ thị Cayley, diện tích của một từ và hàm Dehn (@def:wmet-area, @def:wmet-dehn-function). Từ Chương 2 bạn cần tựa đẳng cự (@def:qiso-quasi-isometry), bổ đề Švarc-Milnor (@thm:qiso-svarc-milnor), mặt phẳng hyperbolic với khoảng cách của nó (@prop:qiso-hyperbolic) và cách lát bằng các hình tám cạnh (@thm:qiso-octagon). Mục 4.7 dùng các không gian compact và khả mêtric, và Mục 4.8 dùng các phức đơn hình (@def:shom-simplicial-complex).

Mọi không gian đều khác rỗng. Với hai điểm $x, y$ của một không gian trắc địa, $[x, y]$ là một đường trắc địa từ $x$ đến $y$, và cũng là ảnh của nó. Một phát biểu về $[x, y]$ đúng với mỗi đường trắc địa như vậy. Với các phần tử của một nhóm, $[a, b]$ là hoán tử. Trong một nhóm với tập phần tử sinh hữu hạn $S$, $|g|$ là độ dài từ, $B(r)$ là hình cầu bán kính $r$ quanh $1$, và $\ell(w)$ là số chữ cái của một từ $w$. Ta viết $d(p, A) = \inf_{a \in A} d(p, a)$ với một tập $A$. Chữ $\delta$ luôn là hằng số của một không gian hyperbolic, và ta viết “hàm Dehn” bằng lời.
