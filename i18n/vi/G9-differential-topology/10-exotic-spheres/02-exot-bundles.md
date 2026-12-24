---
title: "Các phân thớ trên mặt cầu 4 chiều"
source: content/G9-differential-topology/10-exotic-spheres/02-exot-bundles.md
source_hash: "29cbd48a"
translator: agent
reviewed_by: ""
---

Các đường tròn lớn có dạng $\{(e^{i\theta}z_1, e^{i\theta}z_2)\}$ lấp đầy $S^3$, và không gian các đường tròn này là $S^2$. Đây là ánh xạ Hopf $S^3 \to S^2$. Với các quaternion ở chỗ của các số phức, ta được một ánh xạ $S^7 \to S^4$ có các thớ là mặt cầu 3 chiều. Các đa tạp của Milnor là những phân thớ khác có cùng thớ và cùng đáy.

## Các quaternion làm ánh xạ dán

Ta viết $\mathbb{H}$ cho các quaternion của @eq:lgp-hamilton, $S^3$ cho nhóm các [[unit-quaternion-group|quaternion đơn vị]] và $\bar{x}$ cho liên hợp của $x$. Phép nhân có tính kết hợp và không giao hoán, và $|xy| = |x||y|$. Với $x \neq 0$, nghịch đảo là $x^{-1} = \bar{x}/|x|^2$. Phần thực thỏa mãn $\operatorname{Re}(xy) = \operatorname{Re}(yx)$. Vậy $\operatorname{Re}(xyx^{-1}) = \operatorname{Re}(y)$.

Mặt cầu $S^4$ gồm hai bản sao của $\mathbb{H} = \mathbb{R}^4$, với các tọa độ $u$ và $u'$. Với $u \neq 0$, hai bản sao được dán bằng $u' = u/|u|^2$. Với các số nguyên $h$ và $j$, đặt
$$ (u, v) \sim (u', v') = \left( \frac{u}{|u|^2} , \ \frac{u^h v u^j}{|u|^{h+j}} \right) \qquad (u \neq 0) . $$ {#eq:exot-gluing}
Các lũy thừa của $u$ đứng ở cả hai phía của $v$. Đây là nguồn gốc của mọi ví dụ: thứ tự là quan trọng.

::: definition def:exot-milnor-bundle (Các phân thớ mặt cầu của Milnor) {lean="none: Mathlib có các phân thớ dựng từ đối chu trình nhưng không có các phân thớ này trên mặt cầu 4 chiều"}
Cho $h$ và $j$ là các số nguyên. Hãy dán hai bản sao của $\mathbb{H} \times \mathbb{H}$ bằng @eq:exot-gluing. Kết quả là một phân thớ vectơ $E_{h,j} \to S^4$ có hạng $4$. *Phân thớ đĩa* $W_{h,j}$ của nó là tập mọi vectơ có $|v| \leq 1$. Biên
$$ M_{h,j} = \partial W_{h,j} = \{ |v| = 1 \} $$ {#eq:exot-milnor-manifold}
là **phân thớ mặt cầu của Milnor** với các số $h$ và $j$.
:::

Ta phải kiểm tra bốn điều.

*Đây là một phân thớ vectơ.* Với $u \neq 0$, ánh xạ $v \mapsto u^hvu^j/|u|^{h+j}$ là tuyến tính, khả nghịch và phụ thuộc trơn vào $u$. Chỉ có hai bản đồ, nên điều kiện đối chu trình là rỗng, và @thm:vbd-cocycle cho ta phân thớ. Nói riêng, $E_{h,j}$ là một không gian Hausdorff.

*Chuẩn được xác định tốt.* Vì $|v'| = |v|$, hàm $|v|^2$ trơn trên $E_{h,j}$. Số $1$ là một giá trị chính quy. Vậy $W_{h,j}$ là một 8-đa tạp có biên $M_{h,j}$.

*Nó compact.* Đa tạp $W_{h,j}$ là hợp của hai tập compact $|u| \leq 1$ và $|u'| \leq 1$.

*Nó định hướng được.* Với các quaternion đơn vị $a$ và $b$, ánh xạ $v \mapsto avb$ của $\mathbb{R}^4$ có định thức $\pm 1$. Dấu này là một hàm liên tục trên không gian liên thông $S^3 \times S^3$, và với $a = b = 1$, nó là $1$. Vậy các thớ có cùng một định hướng trong cả hai bản đồ. Đáy $S^4$ định hướng được, nên đa tạp $E_{h,j}$ cũng định hướng được.

@fig:exot-bundle cho thấy hai nửa của $M_{h,j}$. Với $h + j = 0$, ta đã gặp đa tạp này trong Mục 6.7. Trong chương này, trường hợp quan trọng là $h + j = 1$.

::: figure fig:exot-bundle {fig=g9-exot-bundle width=1.0}
Đa tạp $M_{h,j}$ từ hai mảnh $D^4 \times S^3$. Mỗi đĩa $D^4$ là một nửa của $S^4$. Trên điểm $u$ của biên chung, thớ của nửa thứ nhất được dán vào thớ của nửa thứ hai bằng $v \mapsto u^hvu^j$. Trong hình vẽ, đáy và thớ đều có số chiều $1$, thay cho $4$ và $3$.
:::

*Các định hướng.* Lúc này ta chưa cố định một định hướng của $M_{h,j}$. Nếu $M$ là biên của một đa tạp có định hướng $W$ thì $M$ có định hướng biên, và $-W$ có biên $-M$. Trong @sec:exot-invariant, ta chọn định hướng của $W_{h,j}$ theo ký số của nó.

## Ví dụ mang tên Hopf

::: example ex:exot-hopf ($M_{1,0}$ là $S^7$)
Cho $S^7$ là tập mọi $(a, b) \in \mathbb{H}^2$ có $|a|^2 + |b|^2 = 1$. Ở chỗ $b \neq 0$, đặt $u = ab^{-1}$ và $v = b/|b|$. Ở chỗ $a \neq 0$, đặt $u' = \overline{ba^{-1}}$ và $v' = a/|a|$. Nếu cả hai đều khác $0$ thì $u^{-1} = ba^{-1}$. Vậy
$$ u' = \overline{u^{-1}} = \frac{u}{|u|^2} , \qquad v' = \frac{a}{|a|} = \frac{ab^{-1}}{|ab^{-1}|} \cdot \frac{b}{|b|} = \frac{uv}{|u|} . $$
Đây là @eq:exot-gluing với $h = 1$ và $j = 0$. Vậy ta có một ánh xạ $S^7 \to M_{1,0}$. Nó là một vi phôi, vì cả hai mảnh đều có một ánh xạ ngược trơn:
$$ (u, v) \mapsto \frac{(uv, \, v)}{\sqrt{1 + |u|^2}} , \qquad (u', v') \mapsto \frac{(v', \, \overline{u'}v')}{\sqrt{1 + |u'|^2}} . $$ {#eq:exot-hopf-inverse}
Phép chiếu $(a, b) \mapsto ab^{-1}$ lên $S^4 = \mathbb{H} \cup \{\infty\}$ là ánh xạ Hopf của các quaternion. Hai điểm có cùng một ảnh khi và chỉ khi chúng sai khác một nhân tử từ bên phải, $(aq, bq)$ với $q \in S^3$. Vậy mỗi thớ là một mặt cầu 3 chiều.

*Phân thớ vectơ.* Tập mọi $(a\lambda, b\lambda)$ với $\lambda \in \mathbb{H}$ là một đường thẳng quaternion trong $\mathbb{H}^2$. Mỗi đường thẳng như thế là một không gian vectơ thực có số chiều $4$, và $S^4$ là không gian mọi đường thẳng đó. Cùng các công thức ấy, với $v = |(a, b)|\, b/|b|$ và $v' = |(a, b)|\, a/|a|$, cho thấy $E_{1,0}$ là phân thớ tự nhiên: thớ trên một điểm là chính đường thẳng đó.
:::

## Đồng điều

Trong các đa tạp $M_{h,j}$, những đa tạp nào có đồng điều của $S^7$? Để trả lời, ta cần bậc của một ánh xạ lũy thừa.

::: lemma lem:exot-degree (Bậc của tích) {lean="none: Mathlib không có bậc của các ánh xạ giữa các mặt cầu"}
Cho $f, g \colon S^3 \to S^3$ là các ánh xạ liên tục, và cho $fg$ là tích $u \mapsto f(u)g(u)$ của các quaternion đơn vị. Khi đó $\deg(fg) = \deg f + \deg g$. Với mỗi số nguyên $m$, ánh xạ $u \mapsto u^m$ có bậc $m$.
:::

::: proof
Theo @thm:cup-kunneth và @thm:coh-uct, nhóm $H_3(S^3 \times S^3)$ là $\mathbb{Z}^2$. Hai phép chiếu $\mathrm{pr}_1$ và $\mathrm{pr}_2$ lên $S^3$ cho các tọa độ của một lớp. Gọi $\alpha$ và $\beta$ là các lớp của $S^3 \times 1$ và $1 \times S^3$. Khi đó $\alpha$ có tọa độ $(1, 0)$ và $\beta$ có tọa độ $(0, 1)$, nên chúng là một cơ sở. Ánh xạ $(f, g) \colon S^3 \to S^3 \times S^3$ biến $[S^3]$ thành $\deg f \cdot \alpha + \deg g \cdot \beta$. Phép nhân $S^3 \times S^3 \to S^3$ là ánh xạ đồng nhất trên $S^3 \times 1$ và trên $1 \times S^3$. Vậy nó biến $\alpha$ và $\beta$ thành $[S^3]$. Tích $fg$ là hợp thành của hai ánh xạ này, và điều này chứng minh công thức.

Ánh xạ đồng nhất có bậc $1$. Bằng quy nạp, $u^m$ có bậc $m$ với $m \geq 1$. Với $m = 0$, ánh xạ là hằng. Với các số mũ âm, hãy dùng $u^m \cdot u^{-m} = 1$. Vế phải có bậc $0$, nên $u^{-m}$ có bậc $-m$.
:::

::: proposition prop:exot-homology-sphere (Đồng điều của $M_{h,j}$) {lean="none: Mathlib không có phép tính đồng điều của một phân thớ mặt cầu"}
Đa tạp $M_{h,j}$ là một 7-đa tạp đóng đơn liên với
$$ H_3(M_{h,j}) \cong \mathbb{Z}/(h + j) , \qquad H_4(M_{h,j}) \cong \begin{cases} \mathbb{Z} & \text{khi } h + j = 0 , \\ 0 & \text{trong các trường hợp khác} , \end{cases} $$ {#eq:exot-homology}
có $H_0 \cong H_7 \cong \mathbb{Z}$ và không có đồng điều nào khác. Vậy $M_{h,j}$ là một [[homotopy-sphere|mặt cầu đồng luân]] khi và chỉ khi $h + j = \pm 1$.
:::

::: proof
Gọi $A$ là phần $|u| \leq 1$ của $M = M_{h,j}$ và $A'$ là phần $|u'| \leq 1$. Cả hai là $D^4 \times S^3$, và $A \cap A'$ là $S^3 \times S^3$ với các tọa độ $(u, v)$. Trong các tập mở lớn hơn một chút, ba tập này là các co rút biến dạng.

*Nhóm cơ bản.* Các phần $A$ và $A'$ đơn liên, và $A \cap A'$ liên thông đường. Theo @thm:svk-van-kampen, $M$ đơn liên.

*Các bậc 3 và 4.* Hãy dùng dãy của @thm:exc-mayer-vietoris. Nó chứa
$$ 0 \to H_4(M) \to H_3(A \cap A') \xrightarrow{\ \Phi\ } H_3(A) \oplus H_3(A') \to H_3(M) \to 0 . $$
Lấy cơ sở $\alpha$, $\beta$ của $H_3(S^3 \times S^3)$ như ở trên. Tọa độ $v$ cho $H_3(A) \cong \mathbb{Z}$, và nó biến $\alpha$ thành $0$ và $\beta$ thành $1$. Tọa độ $v' = u^hvu^j$ cho $H_3(A') \cong \mathbb{Z}$. Trên $S^3 \times 1$, nó là ánh xạ $u \mapsto u^{h+j}$, có bậc $h + j$ theo @lem:exot-degree. Trên $1 \times S^3$, nó là ánh xạ đồng nhất. Vậy sai khác dấu của một hàng, ta có
$$ \Phi = \begin{pmatrix} 0 & 1 \\ h + j & 1 \end{pmatrix} , \qquad \det \Phi = -(h + j) . $$ {#eq:exot-mv-matrix}
Đối hạt nhân là $\mathbb{Z}/(h+j)$. Hạt nhân là $0$ khi $h + j \neq 0$, còn nếu không thì nó được sinh bởi $\alpha$.

*Các bậc khác.* Các nhóm của $A \cap A'$ là $0$ trong các bậc $1$, $2$, $4$ và $5$, và các nhóm của $A$ và $A'$ cũng vậy trong mọi bậc trừ $0$ và $3$. Vậy $H_k(M) = 0$ với $k = 1, 2, 5, 6$, và $H_7(M) \cong H_6(S^3 \times S^3) \cong \mathbb{Z}$.
:::

Sai khác dấu, số $h + j$ là [[euler-number-of-bundle|số Euler]] của $E_{h,j}$. Bạn chứng minh điều này trong @exr:exot-euler-number bằng một lát cắt chỉ có các không điểm cô lập. Với đồng điều, ta không cần đến nó.

Từ đây trở đi $h + j = 1$, và ta viết
$$ k = h - j = 2h - 1 , \qquad h = \frac{1 + k}{2} , \qquad j = \frac{1 - k}{2} . $$ {#eq:exot-k}
Vậy $k$ là một số nguyên lẻ, và mỗi số nguyên lẻ đều xuất hiện. Trường hợp $h + j = -1$ không cho đa tạp nào mới, theo @exr:exot-mirror-bundle.

::: check chk:exot-bundles
1. Hãy viết ra @eq:exot-gluing với $M_{0,1}$ và tìm một vi phôi từ $M_{0,1}$ đến $S^7$.
2. Với những $h$ và $j$ nào thì $H_3(M_{h,j})$ là một nhóm có hai phần tử?
3. Chứng minh của @prop:exot-homology-sphere dùng ở đâu việc $u$ và $v$ có chuẩn $1$?
4. Giả sử các quaternion giao hoán. Tại sao khi đó sẽ chỉ có một phân thớ với mỗi giá trị của $h + j$?
:::
