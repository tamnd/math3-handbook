---
title: "Tính xác định từ các bản số lớn"
source: content/F9-forcing/11-descriptive-determinacy/09-dsdt-large-cardinals.md
source_hash: "c8f1ca2e"
translator: agent
reviewed_by: ""
---

Các trò chơi mở là trò chơi xác định trong ZF. Với các trò chơi giải tích thì ZFC không đủ, nếu ZFC phi mâu thuẫn. Ở đây một bản số đo được giúp ta. Từ Chương 10, mục này chỉ dùng các Mục từ 10.1 đến 10.3. Mục này dùng ZFC.

## Trò chơi phụ

Cho $A \subseteq \mathcal{N}$ là tập giải tích. Theo @lem:dsdt-tree-form và @lem:dsdt-kb, có một cây $T$ với

$$ x \notin A \iff T_x \text{ bị chặn dưới tốt} \iff {<_{\mathrm{KB}}} \text{ là một thứ tự tốt của } T_x . $$ {#eq:dsdt-ad-tree}

Trong $G(A)$, người chơi II muốn phát biểu cuối cùng đúng. Đây không phải là một điều kiện đóng: không có thời điểm hữu hạn nào mà ta thấy được rằng điều kiện này vẫn còn đúng. Vậy ta đòi hỏi II nhiều hơn. II còn phải viết ra các số thứ tự *chứng minh* rằng đó là một thứ tự tốt.

Cho $\kappa$ là một bản số đo được. Cho $t_0, t_1, \dots$ là một danh sách không lặp của $\omega^{<\omega}$ với $\operatorname{len}(t_i) \le i$. Trong *trò chơi phụ* $G^*$, các nước đi là

$$ \begin{array}{lccccc} \text{I:} & x_0 & & x_2 & & \cdots \\ \text{II:} & & (x_1, \xi_0) & & (x_3, \xi_1) & \cdots \end{array} $$ {#eq:dsdt-auxiliary}

với $x_i \in \omega$ và $\xi_i < \kappa$. Số thứ tự $\xi_i$ ứng với đỉnh $t_i$. Khi II đi $\xi_i$, ít nhất $i$ số hạng của $x$ đã biết, nên cả hai người chơi đều biết có $t_i \in T_x$ hay không. Các luật cho II là:

- nếu $t_i \notin T_x$, thì $\xi_i = 0$;
- nếu $t_i, t_j \in T_x$, thì $\xi_i < \xi_j$ khi và chỉ khi $t_i <_{\mathrm{KB}} t_j$.

Người chơi I thắng nếu II phạm một luật. Nếu II không bao giờ phạm luật, thì II thắng.

Một lần phạm luật sẽ được thấy sau hữu hạn nước đi. Vậy $G^*$ là một trò chơi mở cho I. Các nước đi thuộc tập được sắp thứ tự tốt gồm các số và các cặp trong $\omega \times \kappa$. Theo @thm:dsdt-gale-stewart, $G^*$ là trò chơi xác định.

## Tính xác định giải tích

::: theorem thm:dsdt-analytic-determinacy (Martin)
Nếu có một bản số đo được, thì $G(A)$ là trò chơi xác định với mỗi tập giải tích $A \subseteq \mathcal{N}$.
:::

::: proof
Đây là chứng minh khó nhất của mục này. Khi đọc lần đầu, bạn có thể bỏ qua nó. Ta chỉ ra rằng: người chơi thắng $G^*$ cũng thắng $G(A)$.

*Trường hợp 1: II thắng $G^*$ bằng một chiến lược $\rho$.* Khi đó II chơi $G(A)$ như sau: II chơi $G^*$ trong đầu theo $\rho$, và chỉ nói to các số $x_1, x_3, \dots$. Các số thứ tự ở lại trong đầu II. Cuối cùng không có luật nào bị phạm. Vậy $t_i \mapsto \xi_i$ là một ánh xạ từ $T_x$ vào $\kappa$ bảo toàn thứ tự $<_{\mathrm{KB}}$. Vậy $<_{\mathrm{KB}}$ là một thứ tự tốt của $T_x$, và $x \notin A$. Vậy II thắng $G(A)$.

*Trường hợp 2: I thắng $G^*$ bằng một chiến lược $\tau$.* Trong $G(A)$, người chơi I gặp một khó khăn. Chiến lược $\tau$ của I cần thấy các số thứ tự, mà trong $G(A)$ người chơi II không nêu số thứ tự nào. Vậy I phải tưởng tượng ra các số thứ tự thay cho II. I cần các câu trả lời của $\tau$ không phụ thuộc vào việc I tưởng tượng ra *những* số thứ tự *nào*.

Cho $q = (x_0, \dots, x_{2k - 1})$ là một thế của $G(A)$ mà trong đó đến lượt I đi. Khi đó II đã đi $k$ số thứ tự trong $G^*$, cho các đỉnh $t_0, \dots, t_{k - 1}$. Thế $q$ quyết định những đỉnh nào trong số đó thuộc cây. Cho $d_q$ là số các đỉnh thuộc cây này. Cho $u$ là một tập gồm $d_q$ số thứ tự $\xi$ với $0 < \xi < \kappa$. Có đúng một cách để II gán các phần tử của $u$ cho những đỉnh này theo thứ tự mà các luật đòi hỏi. Với các đỉnh khác, II gán $0$. Cho $p_q(u)$ là thế của $G^*$ với các số thứ tự này và các số của $q$. Đặt

$$ F_q(u) = \tau(p_q(u)) \in \omega . $$ {#eq:dsdt-coloring}

Vậy $F_q$ là một phép tô màu các tập có $d_q$ phần tử. Với mọi tập hữu hạn $u \subseteq \kappa$ khác, đặt $F_q(u) = 0$. Ta gộp mọi $F_q$ lại với nhau: cho $F(u)$ là hàm $q \mapsto F_q(u)$. Chỉ có đếm được $q$, nên $F$ có nhiều nhất $2^{\aleph_0}$ màu. Một bản số đo được là không đạt tới được (@thm:msbl-inaccessible), nên $2^{\aleph_0} < \kappa$. Theo @thm:msbl-normal và @thm:msbl-rowbottom, có một tập $H \subseteq \kappa$ có lực lượng $\kappa$ mà trên đó $F(u)$ chỉ phụ thuộc vào số phần tử của $u$. Ta có thể giả sử $0 \notin H$.

Bây giờ I chơi $G(A)$ bằng chiến lược $\tau'$, trong đó $\tau'(q)$ là giá trị chung của $F_q(u)$ với mọi $u \subseteq H$ có $d_q$ phần tử.

*Chiến lược này thắng.* Cho $x$ là một ván đi theo $\tau'$, và giả sử $x \notin A$. Theo @eq:dsdt-ad-tree, thứ tự $<_{\mathrm{KB}}$ là một thứ tự tốt của $T_x$, và $T_x$ đếm được. Tập $H$ không đếm được, nên kiểu thứ tự của nó ít nhất là $\omega_1$. Vậy có một ánh xạ bảo toàn thứ tự $e : T_x \to H$. Đặt $\xi_i = e(t_i)$ nếu $t_i \in T_x$, và $\xi_i = 0$ nếu không. Xét ván của $G^*$ với các số của $x$ và các số thứ tự này. Người chơi II không phạm luật nào. Trong ván này người chơi I đi theo $\tau$: ở thế sau $q = x \restriction 2k$, các số thứ tự là các số thứ tự của $p_q(u)$ với một tập $u \subseteq H$, và do đó $\tau$ cho $F_q(u) = \tau'(q) = x_{2k}$. Vậy I chơi theo chiến lược thắng của mình mà lại thua. Đây là một mâu thuẫn.
:::

Hãy xem bản số lớn được dùng như thế nào. Người chơi II chỉ có thể chọn các số thứ tự của mình sau khi biết toàn bộ tương lai của $x$, vì một thứ tự tốt đếm được có thể có kiểu bất kỳ nhỏ hơn $\omega_1$. Người chơi I phải trả lời trước lúc đó. Tập thuần nhất $H$ làm cho các câu trả lời không phụ thuộc vào các số thứ tự này.

::: corollary cor:dsdt-coanalytic-perfect (Các tập đối giải tích)
Nếu có một bản số đo được, thì mỗi tập số thực đối giải tích có tính chất tập hoàn hảo.
:::

::: proof
Cho $B$ là tập đối giải tích. Ta chỉ ra rằng $G(B)$ là trò chơi xác định. Khi đó @cor:dsdt-regularity-from-games cho khẳng định cần chứng minh. Cho $A$ là tập các $x$ với $(x_1, x_2, x_3, \dots) \notin B$. Tập này là tập giải tích, nên $G(A)$ là trò chơi xác định. Trong $G(A)$, nước đi đầu tiên của I không có ý nghĩa gì. Sau nước đó, II đóng vai người đi trước của $G(B)$, và II thắng khi và chỉ khi dãy kể từ $x_1$ thuộc $B$. Vậy một chiến lược thắng của II trong $G(A)$ là một chiến lược thắng của I trong $G(B)$. Một chiến lược thắng $\tau$ của I trong $G(A)$, tính từ sau nước đi đầu tiên của I, là một chiến lược thắng của II trong $G(B)$.
:::

Nếu $\mathbf{V} = \mathbf{L}$, thì kết luận của hệ quả này sai (@prop:dsdt-l-thin-set). Vậy trong $\mathbf{L}$, khẳng định rằng mọi trò chơi giải tích đều là trò chơi xác định là sai. Nếu ZFC phi mâu thuẫn, thì ZFC không chứng minh được tính xác định giải tích.

## Bản đồ

Ta phát biểu các kết quả tiếp theo mà không chứng minh. @fig:dsdt-map tập hợp chúng lại.

- *Trò chơi Borel.* ZFC chứng minh rằng $G(A)$ là trò chơi xác định với mỗi tập Borel $A$ [@martin1975]. Không cần bản số lớn nào. Nhưng chứng minh dùng tập lũy thừa của tập lũy thừa của $\omega$, và cứ thế tiếp tục qua mọi tầng đếm được. Friedman chỉ ra rằng không thể tránh được điều này: lý thuyết tập hợp của Zermelo, vốn không có các tiên đề thay thế, không chứng minh được kết quả này, nếu lý thuyết đó phi mâu thuẫn [@friedman1971].
- *Trò chơi giải tích.* Một bản số đo được là quá đủ. Người ta biết chính xác độ mạnh cần thiết: mọi trò chơi $\Sigma^1_1$ không có tham số là trò chơi xác định khi và chỉ khi $0^\#$ tồn tại. Một chiều là của Martin, chiều kia là của Harrington [@harrington1978].
- *Trò chơi xạ ảnh.* Cho $n \ge 1$. Nếu có $n$ bản số Woodin và một bản số đo được lớn hơn chúng, thì mọi trò chơi $\boldsymbol{\Pi}^1_{n + 1}$ là trò chơi xác định [@martinsteel1989]. Vậy nếu có vô hạn bản số Woodin, thì mọi trò chơi xạ ảnh là trò chơi xác định.
- *Trò chơi trong $\mathbf{L}(\mathbb{R})$.* Nếu có vô hạn bản số Woodin và một bản số đo được lớn hơn tất cả chúng, thì $\mathsf{AD}$ đúng trong $\mathbf{L}(\mathbb{R})$. Đây là một định lý của Woodin [@kanamori2003, Chapter 6; @moschovakis2009, Section 6H]. Một bản số siêu compact cho giả thiết này, và từ bản số đó một định lý trước đây đã suy ra rằng mọi tập số thực trong $\mathbf{L}(\mathbb{R})$ là đo được [@shelahwoodin1990].

::: figure fig:dsdt-map {fig=f9-dsdt-map width=0.98}
Các tính chất chính quy của những tập định nghĩa được: chỗ nào chứng minh được, chỗ nào bị bác bỏ. Mỗi hàng là một lớp các tập số thực, và mỗi cột là một tính chất. “ZFC” có nghĩa là ZFC chứng minh tính chất đó cho cả lớp. “MC” có nghĩa là $\mathbf{V} = \mathbf{L}$ bác bỏ nó và một bản số đo được chứng minh nó. “WC” có nghĩa là $\mathbf{V} = \mathbf{L}$ bác bỏ nó và các bản số Woodin chứng minh nó.
:::

Các tập đối giải tích là đo được trong ZFC. Nhưng việc mỗi tập đối giải tích không đếm được có một tập con hoàn hảo thì không phải là một định lý của ZFC, nếu ZFC phi mâu thuẫn. Với các tập $\boldsymbol{\Sigma}^1_2$, một bản số đo được cho cả ba tính chất chính quy, theo một định lý của Solovay [@moschovakis2009, Section 6G]. Nhưng nếu ZFC với một bản số đo được phi mâu thuẫn, thì lý thuyết này không chứng minh được rằng mọi trò chơi $\boldsymbol{\Sigma}^1_2$ là trò chơi xác định.

Khi $\mathbf{V} = \mathbf{L}$, các tính chất tốt dừng lại ở chỗ sớm nhất mà ZFC cho phép, và các bản số lớn đẩy ranh giới lên trên. Trong Mục 10.8 ta đã thấy rằng các bản số này không quyết định CH. CH nói về *mọi* tập số thực, và ở đó tiên đề chọn tạo ra những tập không có tính chất chính quy nào.

::: check chk:dsdt-large-cardinals
1. Bước nào của chứng minh không còn đúng với $\kappa = \omega_1$?
2. Trong trường hợp 1, ta không dùng việc $\kappa$ là đo được. Lập luận của trường hợp này đúng với những số thứ tự $\kappa$ nào?
3. Những ô nào của @fig:dsdt-map nói rằng một tập Borel có tính chất tập hoàn hảo, và định lý nào của chương này chứng minh điều đó?
4. Cho $M$ là một mô hình bắc cầu đếm được của ZFC, và cho $A$ là một tập đóng có cây thuộc $M$. Hãy viết phát biểu “I có chiến lược thắng trong $G(A)$” với các lượng từ trên các số thực. Hai mô hình $M$ và $M[G]$ có đồng ý với nhau về phát biểu này không?
:::
