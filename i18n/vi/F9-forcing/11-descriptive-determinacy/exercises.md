---
title: "Bài tập"
source: content/F9-forcing/11-descriptive-determinacy/exercises.md
source_hash: "f66e9c47"
translator: agent
reviewed_by: ""
---

Một số thực là một phần tử của $\mathcal{N}$. Các bài tập dùng ZFC nếu không nêu một lý thuyết khác.

::: exercise exr:dsdt-six-moves {level=1}
Hai người chơi luân phiên viết sáu bit, và I đi trước. Người chơi I thắng nếu số các bit bằng $1$ chia hết cho $4$. Ai có chiến lược thắng? Hãy nêu chiến lược đó. Điều gì thay đổi nếu II đi trước?
:::

::: exercise exr:dsdt-rationals {level=1}
Chỉ ra rằng tập $\mathbb{Q}$ các số hữu tỉ là một tập con $\boldsymbol{\Sigma}^0_2$ của $\mathbb{R}$, và nó không là $\boldsymbol{\Pi}^0_2$. (Định nghĩa của các lớp cho $\mathbb{R}$ là như cũ.)
:::

::: exercise exr:dsdt-finite-win {level=1}
Cho $A \subseteq \mathcal{N}$ là tập hữu hạn. Hãy nêu một chiến lược thắng cho II trong $G(A)$. Có bao nhiêu nước đi của II là quan trọng? Làm tương tự cho một tập đếm được $A$ với một danh sách các phần tử của nó.
:::

::: exercise exr:dsdt-singletons {level=1}
Cho $a \in \mathcal{N}$. Chỉ ra rằng $\{a\}$ là tập đóng. Hãy mô tả cây của tập này, tức là tập mọi $x \restriction n$ với $x \in \{a\}$. Với những cây $T$ nào trên $\omega$ thì $[T]$ có đúng một phần tử, nếu mỗi đỉnh của $T$ là một đoạn đầu của một nhánh?
:::

::: exercise exr:dsdt-countable-operations {level=2}
Cho $A_0, A_1, \dots$ là các tập số thực giải tích với các tập đóng $F_i$ như trong @def:dsdt-projective. Hãy nêu các tập đóng có hình chiếu là $\bigcup_i A_i$ và $\bigcap_i A_i$. Không dùng chương trình hay mã. Bạn dùng tiên đề chọn đếm được ở đâu?
:::

::: exercise exr:dsdt-no-universal-borel {level=2}
Chỉ ra rằng không có tập Borel $U \subseteq \mathcal{N}^2$ nào sao cho mỗi tập số thực Borel là một lát cắt $U_a$. Vì sao điều này không mâu thuẫn với @prop:dsdt-borel-strict?
:::

::: exercise exr:dsdt-borel-continuum {level=2}
Cho $B$ là một tập số thực Borel không đếm được. Chỉ ra trong ZF với tiên đề chọn đếm được rằng có một song ánh giữa $B$ và $\mathcal{N}$. Sau đó chỉ ra trong ZFC rằng chỉ có $2^{\aleph_0}$ tập Borel, còn có $2^{2^{\aleph_0}}$ tập số thực.
:::

::: exercise exr:dsdt-cantor-bendixson {level=2}
Cho $F \subseteq \mathcal{N}$ là tập đóng, và cho $T$ là tập mọi $x \restriction n$ với $x \in F$. Với một cây $S$, cho $S'$ là tập các đỉnh $s \in S$ có hai mở rộng trong $S$ sao cho không cái nào là mở rộng của cái kia. Đặt $T_0 = T$, $T_{\alpha + 1} = (T_\alpha)'$, và $T_\lambda = \bigcap_{\alpha < \lambda} T_\alpha$ với $\lambda$ giới hạn.

1. Chỉ ra rằng $T_\alpha = T_{\alpha + 1}$ với một $\alpha < \omega_1$ nào đó. Gọi cây này là $T_\infty$.
2. Chỉ ra rằng $[T_\alpha] \setminus [T_{\alpha + 1}]$ đếm được với mỗi $\alpha$.
3. Chỉ ra rằng: nếu $T_\infty = \emptyset$, thì $F$ đếm được, và nếu $T_\infty \ne \emptyset$, thì $[T_\infty]$ là một tập con hoàn hảo của $F$. Tìm $T_1$ và $T_2$ cho tập các $x \in \mathcal{C}$ có nhiều nhất một bit $1$.
:::

::: exercise exr:dsdt-codes-of-omega {level=2}
Cho $W$ là tập các $x \in \mathrm{WO}$ mà $(\omega, <_x)$ có kiểu thứ tự $\omega$. Hãy viết một định nghĩa của $W$ chỉ dùng các lượng từ trên các số, và tìm một tầng của phân cấp Borel chứa $W$. So sánh điều này với @prop:dsdt-wo.
:::

::: exercise exr:dsdt-other-first {level=2}
Với $A \subseteq \mathcal{N}$, đặt $A^+ = \{x \in \mathcal{N} : (x_1, x_2, x_3, \dots) \notin A\}$. Chỉ ra rằng $G(A)$ là trò chơi xác định khi và chỉ khi $G(A^+)$ là trò chơi xác định, và nói rõ ai thắng trò chơi nào. Sau đó tìm một tập $A$ sao cho I thắng cả $G(A)$ lẫn $G(\mathcal{N} \setminus A)$.
:::

::: exercise exr:dsdt-ad-no-wellorder {level=2}
Làm việc trong ZF với $\mathsf{AD}$, và chỉ dùng @thm:dsdt-perfect-set-game. Giả sử các số thực có một thứ tự tốt. Hãy xây dựng một tập $A \subseteq \mathcal{C}$ sao cho cả $A$ lẫn $\mathcal{C} \setminus A$ đều không có tập con hoàn hảo nào, và suy ra một mâu thuẫn.
:::

::: exercise exr:dsdt-ad-choice {level=2 source=mycielski1964}
Làm việc trong ZF với $\mathsf{AD}$. Cho $A_0, A_1, A_2, \dots$ là các tập số thực khác rỗng. Tìm một trò chơi mà trong đó một chiến lược thắng của II cho một hàm $f$ với $f(n) \in A_n$ với mọi $n$. Vì sao chứng minh này không áp dụng được cho một họ $(A_x)_{x \in \mathcal{N}}$ hoặc cho những tập không gồm các số thực?
:::

::: exercise exr:dsdt-real-in-l {level=3}
Chỉ ra rằng câu “mỗi số thực thuộc $\mathbf{L}$” là $\Pi^1_3$. Sau đó chỉ ra trong ZFC rằng: nếu trong ZFC câu này tương đương với một câu $\Sigma^1_2$ hoặc một câu $\Pi^1_2$, thì ZFC không có mô hình bắc cầu đếm được nào.
:::

::: exercise exr:dsdt-coanalytic-thin {level=3 source=moschovakis2009}
Bài tập này chứng minh @prop:dsdt-l-thin-set. Giả sử $\mathbf{V} = \mathbf{L}$. Cho $D$ là tập các $\delta < \omega_1$ sao cho $\sigma^+$ đúng trong $L_\delta$ và mỗi phần tử của $L_\delta$ định nghĩa được trong $(L_\delta, \in)$ bằng một công thức không có tham số. Với $\delta \in D$, cho $t_\delta \in \mathcal{C}$ là hàm đặc trưng của tập các số hiệu của những câu đúng trong $L_\delta$. Đặt $A = \{t_\delta : \delta \in D\}$.

1. Chỉ ra rằng $\delta \mapsto t_\delta$ là đơn ánh.
2. Chỉ ra rằng $D$ không đếm được. Giả sử mọi phần tử của $D$ đều nhỏ hơn một số thứ tự đếm được nào đó, cho $\gamma$ là số thứ tự nhỏ nhất như vậy, và xét các phần tử định nghĩa được của $L_{\omega_2}$.
3. Với $t \in \mathcal{C}$, hãy xây dựng một cấu trúc $H_t$ trên $\omega$ từ các công thức mà theo $t$ thì định nghĩa một phần tử. Chỉ ra rằng $A$ là $\Pi^1_1$.
4. Giả sử $P \subseteq A$ là tập hoàn hảo. Chỉ ra rằng các số thứ tự $\delta$ với $t_\delta \in P$ không bị chặn trong $\omega_1$. Suy ra rằng $\mathrm{WO}$ là tập giải tích, và đây là một mâu thuẫn.
:::

::: exercise exr:dsdt-covering-game {level=3 source=mycielskiswierczkowski1964}
Làm việc trong ZF với $\mathsf{AD}$. Với $A \subseteq \mathcal{C}$, cho $\mu^*(A)$ là cận dưới đúng của $\mu(O)$ trên các tập mở $O \supseteq A$. Cho $\varepsilon > 0$ là số hữu tỉ. Trong *trò chơi phủ*, người chơi I đi các bit $x_0, x_1, \dots$. Trong nước đi số $n$ của mình, người chơi II đi một tập $O_n$ là hợp hữu hạn các tập cơ sở $[s]$ với $\mu(O_n) \le \varepsilon / 4^{n + 1}$. Người chơi I thắng nếu $x = (x_0, x_1, \dots) \in A$ và $x \notin \bigcup_n O_n$.

1. Hãy mã hóa trò chơi này thành một trò chơi trên $\omega$.
2. Chỉ ra rằng: nếu II có chiến lược thắng, thì $\mu^*(A) \le \varepsilon$.
3. Chỉ ra rằng: nếu I có chiến lược thắng, thì có một tập giải tích nằm trong $A$ và không phải là tập có độ đo không.
4. Cho $A \subseteq \mathcal{C}$ là một tập bất kỳ. Tìm một tập Borel $B \supseteq A$ sao cho không có tập giải tích nào có độ đo dương nằm trong $B \setminus A$, và chỉ ra rằng $A$ là đo được.
:::

::: exercise exr:dsdt-delta-two {level=4 source=moschovakis2009}
Bài tập này chứng minh theo từng bước rằng: nếu $A \subseteq \mathcal{N}$ là $\boldsymbol{\Delta}^0_2$, thì $G(A)$ là trò chơi xác định. Với một thế $p$, cho $G(A, p)$ là trò chơi bắt đầu từ $p$. Giả sử $G(A)$ không là trò chơi xác định, và cho $S$ là tập các thế $p$ sao cho mỗi trò chơi $G(A, p \restriction i)$ với $i \le \operatorname{len}(p)$ đều không là trò chơi xác định.

1. Chỉ ra rằng $S$ là một cây mà trong đó mỗi đỉnh có một mở rộng dài hơn. Nếu đến lượt I đi trong $p \in S$, bạn biết gì về các nước đi $p^\frown m$ với $p^\frown m \notin S$?
2. Dùng định lý phạm trù Baire trong không gian $[S]$ để tìm một $p \in S$ sao cho $[S] \cap [p] \subseteq A$ hoặc $[S] \cap [p] \cap A = \emptyset$.
3. Cho $[S] \cap [p] \subseteq A$. Chỉ ra rằng I có chiến lược thắng trong $G(A, p)$. Người chơi I ở lại trong $S$ chừng nào II còn làm như vậy. I làm gì khi II rời $S$?
4. Hoàn thành chứng minh. Chứng minh này hỏng ở chỗ nào khi $A$ là một tập $\boldsymbol{\Sigma}^0_2$?
:::

::: exercise exr:dsdt-ones-program {level=2 compute=true}
Người chơi I thắng nếu số các bit bằng $1$ trong $n$ bit chia hết cho $m$. Dùng gói chương trình `examples/F9/games`, hoặc tự viết chương trình của bạn, và tìm người thắng với mọi $m \le 8$ và $n \le 20$. Hãy phát biểu một quy tắc và chứng minh nó. (Với $m \ge 2$, hãy xét riêng $n$ chẵn và $n$ lẻ.)
:::

::: exercise exr:dsdt-lean {level=2 lean=true}
Một cây trò chơi hữu hạn là một lá nêu tên người thắng, hoặc là một đỉnh với hữu hạn, nhưng ít nhất một, cây tiếp theo. Hãy định nghĩa kiểu này trong Lean. Hãy định nghĩa thế nào là người chơi I, hoặc người chơi II, có cách chơi để chắc chắn thắng, trong đó hai người chơi đi luân phiên. Chứng minh rằng đúng một trong hai người có cách chơi như vậy. Vì sao đây là định lý cho các trò chơi mở trên cây hữu hạn?
:::

## Cùng trao đổi

- *Giải thích cho một người bạn.* Dùng @fig:dsdt-opening để giải thích vì sao II thua trò chơi với năm bit. Sau đó thay đổi trò chơi để II thắng, và để bạn của bạn tìm ra kế hoạch của II.
- Có người nói: “Tiên đề chọn đúng và tiên đề xác định sai, nên tính xác định không có gì thú vị.” Bạn trả lời thế nào? Hãy dùng lớp $\mathbf{L}(\mathbb{R})$.
- *Dạy lại.* Chơi trò chơi Banach-Mazur với các khoảng trên một đường thẳng vẽ sẵn. Người chơi II muốn tránh mọi số hữu tỉ. Câu nào mô tả kế hoạch của II?
- Forcing không thể quyết định giả thuyết Riemann, nhưng nó quyết định CH theo cả hai chiều. Vậy CH có phải là một câu hỏi về một điều gì có thật không? Hãy thu thập một lý lẽ cho câu trả lời “có” và một lý lẽ cho câu trả lời “không”.
- Dự án: mở rộng gói chương trình cho các trò chơi mà người thắng phụ thuộc vào *khối dài nhất* gồm các bit $1$. Với những độ dài nào thì I thắng? Bạn có thể chứng minh những phát hiện nào của mình?
