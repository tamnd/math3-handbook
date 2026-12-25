---
title: "Tính chất không gian null"
source: content/C6-signal-processing/10-compressed-sensing/02-cpsr-null-space.md
source_hash: "b9ebed54"
translator: agent
reviewed_by: ""
---

Hai vectơ có cùng dữ liệu khi và chỉ khi hiệu của chúng nằm trong không gian null của $A$. Vậy không gian null quyết định phương pháp nào có thể thành công. Chứng minh của @thm:sprs-basis-pursuit đã dùng một tính chất của nó, và bây giờ ta đặt tên cho tính chất này.

::: definition def:cpsr-null-space-property (Tính chất không gian null)
Một ma trận $A$ cỡ $m \times N$ có **tính chất không gian null** cấp $k$ nếu mọi vectơ $h \ne 0$ với $Ah = 0$ thỏa mãn
$$ \lVert h_S \rVert_1 < \tfrac12 \lVert h \rVert_1 \quad \text{với mọi tập } S \text{ gồm nhiều nhất } k \text{ chỉ số.} $$ {#eq:cpsr-nsp}
:::

::: lean def:cpsr-null-space-property
:::

Chỉ cần xét tập $S$ gồm $k$ thành phần lớn nhất của $h$. Vậy tính chất này nói rằng một vectơ khác không của không gian null không bao giờ có đến một nửa chuẩn 1 của nó nằm trong $k$ thành phần. Vì $\lVert h \rVert_1 = \lVert h_S \rVert_1 + \lVert h_{S^c} \rVert_1$, một dạng tương đương là $\lVert h_S \rVert_1 < \lVert h_{S^c} \rVert_1$.

::: theorem thm:cpsr-null-space (Sự khôi phục và không gian null)
Cho $A$ là một ma trận $m \times N$ trên $\mathbb{K}$. Các khẳng định sau tương đương.

1. $A$ có tính chất không gian null cấp $k$.
2. Mọi vectơ $k$-thưa $x \in \mathbb{K}^N$ là nghiệm duy nhất của theo đuổi cơ sở đối với $y = Ax$.
:::

::: proof
Từ 1 suy ra 2. Cho $x$ là $k$-thưa với giá $S$, và cho $Az = Ax$ với $z \ne x$. Khi đó $h = z - x$ là một vectơ khác không của không gian null. Phép tính trong @eq:sprs-bp-step đúng với mọi ma trận, và nó cho
$$ \lVert z \rVert_1 \ge \lVert x \rVert_1 + \lVert h \rVert_1 - 2 \lVert h_S \rVert_1 > \lVert x \rVert_1 . $$

Từ 2 suy ra 1. Cho $Ah = 0$ với $h \ne 0$, và cho $S$ có nhiều nhất $k$ phần tử. Vectơ $h_S$ là $k$-thưa, và $A h_S = A(-h_{S^c})$, vì $h_S + h_{S^c} = h$. Ngoài ra $h_S \ne -h_{S^c}$, vì hiệu của hai vế là $h$. Theo 2, $h_S$ là nghiệm duy nhất của theo đuổi cơ sở đối với dữ liệu của nó. Vậy $\lVert h_S \rVert_1 < \lVert h_{S^c} \rVert_1$.
:::

::: lean thm:cpsr-null-space
:::

Vậy tính chất này là câu trả lời chính xác, cho mọi vectơ $k$-thưa cùng một lúc. Nó chỉ phụ thuộc vào không gian null. Ta có thể thay các hàng của $A$ bằng các hàng khác sinh ra cùng không gian đó, và theo đuổi cơ sở vẫn khôi phục đúng những vectơ ấy.

::: example ex:cpsr-null-space (Hai ma trận có hai hàng)
Cho
$$ A = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix} , \qquad B = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \end{pmatrix} . $$
Không gian null của $A$ gồm các bội của $h = (1, 1, -1)$. Một thành phần có độ lớn $1$, và một nửa của chuẩn 1 là $\frac32$. Vậy $A$ có tính chất không gian null cấp $1$. Nó không có tính chất này ở cấp $2$, vì $2 \ge \frac32$. Chẳng hạn, $(1, 1, 0)$ và $(0, 0, 1)$ có cùng dữ liệu, và vectơ thứ hai có chuẩn 1 nhỏ hơn.

Không gian null của $B$ gồm các bội của $h = (2, 1, -1)$. Thành phần đầu có độ lớn $2$, và một nửa của chuẩn 1 cũng là $2$. Vậy bất đẳng thức ngặt không đúng, và $B$ không có tính chất cấp $1$. Vectơ $(2, 0, 0)$ là một nghiệm của theo đuổi cơ sở đối với dữ liệu của nó, nhưng $(0, -1, 1)$ là một nghiệm khác.
:::

Trong mặt phẳng, ta có thể nhìn thấy tính chất này. @fig:cpsr-null-space vẽ trường hợp một ma trận có một hàng.

::: figure fig:cpsr-null-space {fig=c6-cpsr-null-space width=0.9}
Ma trận $(1 \ \ 2)$ với không gian null sinh bởi $(2, -1)$. Bên trái: đường thẳng gồm các nghiệm đi qua $x = (0, 1)$ chỉ gặp quả cầu $\lVert z \rVert_1 \le 1$ tại $x$. Bên phải: đường thẳng qua $x = (2, 0)$ đi vào trong quả cầu $\lVert z \rVert_1 \le 2$, nên theo đuổi cơ sở tìm ra một nghiệm khác, $(0, 1)$.
:::

Theo đuổi cơ sở khôi phục $x$ khi đường thẳng gồm các nghiệm chỉ chạm quả cầu của $x$ tại $x$. Với ma trận $(1 \ \ 2)$, điều này đúng tại các đỉnh nằm trên trục thứ hai và sai tại các đỉnh nằm trên trục thứ nhất.

Một chứng chỉ như trong @prop:sprs-dual-certificate nói về một vectơ $x$. Tính chất không gian null nói về mọi vectơ $k$-thưa, và vì lý do này nó khó kiểm tra. Định nghĩa hỏi về mọi phương trong một không gian có số chiều $N - m$ và về mọi tập gồm $k$ chỉ số. Ta cần một điều kiện kéo theo tính chất này mà ta có thể chứng minh cho cả một lớp ma trận.

::: check chk:cpsr-null-space
1. Vì sao không ma trận $1 \times 2$ nào có thể có tính chất không gian null cấp $1$?
2. Chứng tỏ rằng tính chất không gian null cấp $k$ kéo theo $\operatorname{spark}(A) > 2k$ khi $N > m$.
3. Không gian null của $A$ sinh bởi $(1, 1, 1, 1, 1)$. $A$ có tính chất này với những cấp nào?
:::
