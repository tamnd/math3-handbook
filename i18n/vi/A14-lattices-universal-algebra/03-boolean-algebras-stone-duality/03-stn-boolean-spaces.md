---
title: "Không gian Boole"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/03-stn-boolean-spaces.md
source_hash: "7fa50252"
translator: agent
reviewed_by: ""
---

Một tập là *vừa mở vừa đóng* trong một không gian $X$ khi nó là tập mở và cũng là tập đóng. Họ các tập vừa mở vừa đóng của $X$ chứa $\varnothing$ và $X$, và nó đóng đối với hợp hữu hạn, giao hữu hạn và phép lấy phần bù. Vậy họ này là một đại số Boole các tập, gọi là **đại số các tập vừa mở vừa đóng** $\operatorname{Clop} X$. Nếu $X$ liên thông thì $\operatorname{Clop} X = \{\varnothing, X\}$ (@prop:tcon-clopen). Nếu $X = \varnothing$ thì đại số này là đại số một phần tử. Các không gian của chương này có nhiều tập vừa mở vừa đóng.

::: definition def:stn-zero-dimensional (Không gian không chiều) {lean="none: Mathlib has ZeroDimensionalSpace and TopologicalSpace.Clopens at commit fc4f59e577f; the tie waits for Math3/A14/Ch03Stone.lean"}
Một **không gian không chiều** là một không gian tôpô trong đó các tập vừa mở vừa đóng lập thành một cơ sở của tôpô. Một *không gian Boole* là một không gian Hausdorff compact và không chiều.
:::

Các tập vừa mở vừa đóng luôn thỏa mãn điều kiện thứ hai của một cơ sở (@def:tsp-basis), vì chúng đóng đối với phép giao. Vậy $X$ không chiều khi và chỉ khi mỗi tập mở là một hợp của các tập vừa mở vừa đóng. Trong mỗi [[hausdorff-space|không gian Hausdorff]] $X$ có một cơ sở gồm các tập vừa mở vừa đóng, hai điểm $x \ne y$ nằm trong hai tập vừa mở vừa đóng bù nhau $K \ni x$ và $X \setminus K \ni y$. Một tập liên thông chứa $x$ thì nằm trong $K$, nên thành phần liên thông của $x$ là $\{x\}$. Nói cách khác, $X$ là [[totally-disconnected|hoàn toàn không liên thông]]: mỗi thành phần liên thông chỉ có một điểm. N3 đưa ra thuật ngữ này cho các không gian mêtric (@def:mcon-totally-disconnected), và G1 dùng nó cho mọi không gian. Với các không gian Hausdorff compact, chiều ngược lại cũng đúng. Phần 3 của @exr:tcon-sura-bura trong G1 yêu cầu chứng minh điều này, và đây là một chứng minh đầy đủ.

::: proposition prop:stn-boolean-space (Không gian Boole) {lean="none: Mathlib at commit fc4f59e577f has zeroDimensionalSpace_iff_isTopologicalBasis_isClopen for all spaces, and an instance that makes each Hausdorff, weakly locally compact and totally disconnected space zero-dimensional; the tie waits for Math3/A14/Ch03Stone.lean"}
Một không gian Hausdorff compact là không chiều khi và chỉ khi nó hoàn toàn không liên thông.
:::

::: proof
Đoạn văn ở trên chứng minh rằng một không gian Hausdorff không chiều thì hoàn toàn không liên thông. Ngược lại, cho $X$ compact, Hausdorff và hoàn toàn không liên thông, và cho $x \in X$. Cho $Q$ là tựa thành phần của $x$, tức là giao của mọi tập vừa mở vừa đóng chứa $x$ (@def:tcon-quasi-component).

Trước hết, $Q$ liên thông, như @exr:tcon-compact-quasi của G1 yêu cầu bạn chứng minh. @fig:stn-quasi minh họa lập luận. Giả sử $Q = A \cup B$ với $A$ và $B$ rời nhau, đóng và khác rỗng, và $x \in A$. Vì $Q$ đóng (@prop:tcon-quasi), $A$ và $B$ cũng đóng trong $X$. Một không gian Hausdorff compact là chuẩn tắc (@thm:sax-compact-normal), nên có hai tập mở rời nhau $U \supseteq A$ và $V \supseteq B$. Các tập đóng $W \setminus (U \cup V)$, với $W$ vừa mở vừa đóng và $x \in W$, có giao rỗng, vì $Q \subseteq U \cup V$. Theo tính compact (@thm:tcpt-fip), có hữu hạn tập trong số đó có giao rỗng. Vậy giao $W$ của hữu hạn tập vừa mở vừa đóng chứa $x$ thỏa mãn $W \subseteq U \cup V$. Ở đây $W$ vừa mở vừa đóng. Tập $W \cap U$ là mở, và nó cũng đóng, vì nó bằng $W \setminus V$. Vậy $W \cap U$ là một tập vừa mở vừa đóng chứa $x$, và $Q \subseteq W \cap U \subseteq U$. Do đó $B \subseteq U \cap V = \varnothing$, điều này sai.

Vậy $Q$ nằm trong thành phần liên thông của $x$, tức là $\{x\}$. Bây giờ cho $O$ là một tập mở với $x \in O$. Các tập đóng $W \setminus O$, với $W$ vừa mở vừa đóng và $x \in W$, có giao là $Q \setminus O = \varnothing$. Lại theo tính compact, có hữu hạn tập vừa mở vừa đóng chứa $x$ mà giao $W$ của chúng thỏa mãn $x \in W \subseteq O$. Vậy các tập vừa mở vừa đóng lập thành một cơ sở.
:::

::: figure fig:stn-quasi {fig=a14-stn-quasi width=0.6}
Chứng minh của @prop:stn-boolean-space. Nếu tựa thành phần $Q$ của $x$ tách thành hai phần đóng $A \ni x$ và $B$, thì hai phần này nằm trong hai tập mở rời nhau $U$ và $V$. Có một tập vừa mở vừa đóng $W$ chứa $x$ nằm trong $U \cup V$. Khi đó $W \cap U$ là một tập vừa mở vừa đóng chứa $x$ và rời nhau với $B$.
:::

Đây là các ví dụ chính.

- Một không gian rời rạc hữu hạn, và không gian rỗng.
- Tập Cantor $C$ của N3, một tập compact (@thm:cpt-cantor-set). Ví dụ dưới đây chỉ ra rằng nó không chiều.
- Một khối lập phương Cantor $2^J = \{0, 1\}^J$ (@def:tych-cantor-cube) là compact và Hausdorff (@thm:tych-cantor-cube). Với một tập hữu hạn $H \subseteq J$ và $s \colon H \to \{0, 1\}$, *trụ* $[s]$ là tập các $x$ sao cho $x_j = s(j)$ với mọi $j \in H$. Theo @def:spq-product, các trụ lập thành một cơ sở. Một trụ là tập đóng, vì phần bù của nó là hợp của các trụ $[t]$ với $t \colon H \to \{0, 1\}$ và $t \ne s$.
- Cho $D$ là một không gian rời rạc và $D^*$ là compact hóa một điểm của nó. Không gian này compact và Hausdorff (@thm:tcpt-one-point). Mỗi điểm $d \in D$ là tập vừa mở vừa đóng, vì $\{d\}$ compact. Một lân cận $D^* \setminus K$ của $\infty$, với $K \subseteq D$ hữu hạn, là tập vừa mở vừa đóng, vì $K$ mở.
- Không gian $\beta \mathbb{N}$ của các siêu lọc trên $\mathbb{N}$, với cơ sở gồm các tập vừa mở vừa đóng của @thm:tych-beta-n.

Đoạn $[0, 1]$ compact và liên thông, nên nó không là không gian Boole. Tập các số hữu tỉ là không chiều và không compact.

::: example ex:stn-cantor-clopen (Các tập vừa mở vừa đóng của tập Cantor)
Ở bước $n$, phép dựng $C$ để lại $2^n$ đoạn đóng có độ dài $3^{-n}$. Cho $C_n$ là hợp của chúng, vậy $C = \bigcap_n C_n$. Gọi một tập $C \cap I$, với $I$ là một trong các đoạn này, là một *mảnh* mức $n$. Một mảnh là đóng trong $C$, vì $I$ đóng. Hai đoạn của $C_n$ cách nhau ít nhất $3^{-n}$. Vậy một khoảng mở chứa $I$ và vượt quá mỗi đầu mút của $I$ một đoạn nhỏ hơn $3^{-n}$ thì rời nhau với mọi đoạn khác của $C_n$, và giao của nó với $C$ là mảnh đó. Do đó một mảnh cũng là mở trong $C$. Các mảnh chứa một điểm có đường kính $3^{-n} \to 0$, nên các mảnh lập thành một cơ sở, và $C$ là không chiều.

Ngược lại, cho $K$ vừa mở vừa đóng trong $C$. Mỗi điểm của $K$ thuộc một mảnh nằm trong $K$. Tập $K$ compact, nên có hữu hạn mảnh phủ nó. Một mảnh mức $m$ là hợp của hai mảnh mức $m + 1$ nằm trong nó. Vậy $K$ là một hợp hữu hạn của các mảnh cùng một mức $n$. @fig:stn-cantor vẽ tập vừa mở vừa đóng $(C \cap [0, \frac{1}{9}]) \cup (C \cap [\frac{2}{3}, 1])$. Do đó $\operatorname{Clop} C$ đếm được.
:::

::: figure fig:stn-cantor {fig=a14-stn-cantor width=0.85}
Bốn bước đầu của phép dựng tập Cantor. Các đoạn được đánh dấu cho tập vừa mở vừa đóng $(C \cap [0, \frac{1}{9}]) \cup (C \cap [\frac{2}{3}, 1])$, hợp của một mảnh mức $2$ và một mảnh mức $1$. Mỗi tập con vừa mở vừa đóng của $C$ là một hợp hữu hạn của các mảnh.
:::

::: check chk:stn-boolean-spaces

1. Không gian con $\{0\} \cup \{1/n : n \ge 1\}$ của $\mathbb{R}$ có là một không gian Boole không?
2. Chứng minh rằng một không gian Hausdorff hữu hạn là rời rạc.
:::
