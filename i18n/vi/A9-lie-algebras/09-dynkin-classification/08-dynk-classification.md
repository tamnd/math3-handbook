---
title: "Định lý phân loại"
source: content/A9-lie-algebras/09-dynkin-classification/08-dynk-classification.md
source_hash: "6a9ff8f3"
translator: agent
reviewed_by: ""
---


Bây giờ ta có mọi phần: danh sách các sơ đồ, một hệ nghiệm cho mỗi sơ đồ, và con đường từ một hệ nghiệm đến một đại số.

## Các đại số ngoại lệ

::: definition def:dynk-exceptional (Đại số Lie ngoại lệ)
Một **đại số Lie ngoại lệ** là một đại số Lie đơn hữu hạn chiều trên $\mathbb{C}$ có hệ nghiệm thuộc kiểu $E_6$, $E_7$, $E_8$, $F_4$ hoặc $G_2$. Với các kiểu này ta viết $\mathfrak{e}_6$, $\mathfrak{e}_7$, $\mathfrak{e}_8$, $\mathfrak{f}_4$ và $\mathfrak{g}_2$ cho đại số $L(C)$ của ma trận Cartan $C$.
:::

::: lean def:dynk-exceptional
:::

Theo @thm:dynk-serre năm đại số $L(C)$ là các đại số nửa đơn với hệ nghiệm bất khả quy đã cho. Theo @thm:rsys-simple-irreducible chúng là các đại số đơn. Vậy các đại số Lie ngoại lệ tồn tại, và trong cuốn sách này sự tồn tại của chúng dựa vào định lý Serre.

## Định lý

Định lý tiếp theo là **phép phân loại các đại số Lie đơn** trên $\mathbb{C}$. Nó là cột mốc của tập này.

::: theorem thm:dynk-classification (Phép phân loại các đại số Lie đơn) {lean="none: Mathlib has no classification of the simple Lie algebras over ℂ"}
Mọi đại số Lie đơn hữu hạn chiều trên $\mathbb{C}$ đẳng cấu với đúng một đại số trong danh sách sau.

- $\mathfrak{sl}_{n+1}$ với $n \geq 1$, thuộc kiểu $A_n$;
- $\mathfrak{so}_{2n+1}$ với $n \geq 2$, thuộc kiểu $B_n$;
- $\mathfrak{sp}_{2n}$ với $n \geq 3$, thuộc kiểu $C_n$;
- $\mathfrak{so}_{2n}$ với $n \geq 4$, thuộc kiểu $D_n$;
- năm đại số $\mathfrak{g}_2$, $\mathfrak{f}_4$, $\mathfrak{e}_6$, $\mathfrak{e}_7$ và $\mathfrak{e}_8$, có các số chiều $14$, $52$, $78$, $133$ và $248$.

Một đại số có hạng $\ell$ với $N$ nghiệm dương có số chiều $\ell + 2N$.
:::

::: proof
*Kiểu của một đại số.* Cho $L$ là một đại số đơn. Chọn một đại số con xuyến tối đại $H$. Hệ nghiệm $\Phi$ của $L$ đối với $H$ là bất khả quy theo @thm:rsys-simple-irreducible. Theo @thm:dynk-root-systems nó thuộc đúng một trong chín kiểu, dù ta dùng cơ sở nghiệm nào.

*Kiểu không phụ thuộc vào $H$.* Cho $f \colon L \to L'$ là một đẳng cấu của các đại số Lie đơn. Cho $H'$ là một đại số con xuyến tối đại bất kỳ của $L'$, với hệ nghiệm $\Phi'$. Trường hợp $L' = L$ và $f = \mathrm{id}$ cũng được bao gồm. Ảnh $f(H)$ là một đại số con xuyến tối đại của $L'$. Theo @prop:rtsp-toral-cartan, $f(H)$ và $H'$ là các đại số con Cartan của $L'$. Theo @thm:rtsp-conjugacy có một tự đẳng cấu $g$ của $L'$ với $g(f(H)) = H'$. Đặt $a = g \circ f$. Khi đó $a \colon L \to L'$ là một đẳng cấu với $a(H) = H'$.

Với một nghiệm $\beta \in \Phi$ và $x \in L_\beta$, $h' \in H'$ ta có $[h', a(x)] = a([a^{-1}(h'), x]) = \beta(a^{-1}(h'))a(x)$. Vậy $\beta \mapsto \beta \circ a^{-1}$ là một song ánh từ $\Phi$ đến $\Phi'$, và nó đến từ một ánh xạ tuyến tính $H^* \to H'^*$. Đẳng cấu $a$ mang dạng Killing của $L$ đến dạng Killing của $L'$. Các tích trong trên các không gian sinh thực của các nghiệm đến từ các dạng Killing, nên ánh xạ tuyến tính ấy giữ nguyên chúng. Vậy $\Phi$ và $\Phi'$ đẳng cấu với nhau. Ta thấy rằng các đại số đẳng cấu có cùng kiểu, với mọi cách chọn các đại số con xuyến tối đại.

*Danh sách có một đại số cho mỗi kiểu.* Bốn dãy cổ điển gồm các đại số đơn và có các hệ nghiệm $A_n$, $B_n$, $C_n$ và $D_n$ theo @prop:rtsp-classical-roots và Mục 7.9. Các điều kiện đặt lên $n$ là các điều kiện của @thm:dynk-diagrams. Năm kiểu còn lại thuộc về các đại số ngoại lệ.

*Sự tồn tại và tính duy nhất với một $L$ cho trước.* Cho $L$ là một đại số đơn thuộc kiểu $X$, và cho $L'$ là đại số thuộc kiểu $X$ trong danh sách. Các hệ nghiệm của chúng đẳng cấu với nhau theo @thm:dynk-root-systems. Vậy $L \cong L'$ theo @thm:dynk-isomorphism. Nếu $L$ cũng đẳng cấu với $L''$ trong danh sách, thì $L''$ cũng thuộc kiểu $X$, nên $L'' = L'$.

*Số chiều.* Phân tích không gian nghiệm cho $\dim L = \ell + |\Phi| = \ell + 2N$. Với các kiểu ngoại lệ số nghiệm lần lượt là $12$, $48$, $72$, $126$ và $240$.
:::

@fig:dynk-dimensions cho thấy các số chiều tăng theo hạng như thế nào.

::: figure fig:dynk-dimensions {fig=a9-dynk-dimensions width=0.95}
Số chiều của các đại số Lie đơn có hạng nhiều nhất là $8$. Các dãy $B_n$ và $C_n$ có số chiều bằng nhau và dùng chung một đường, bắt đầu ở $n = 2$. Năm đại số ngoại lệ được vẽ bằng màu, cùng với số chiều của chúng.
:::

## Chứng minh dựa vào những gì

Cuốn sách này chứng minh phép phân loại, trừ hai định lý chỉ được phát biểu. Ta nói chính xác chúng được dùng ở đâu.

- *Định lý Serre* (@thm:dynk-serre) cho sự tồn tại của năm đại số ngoại lệ. Nó cũng cho định lý đẳng cấu. Vậy ta cần nó cho khẳng định rằng mọi đại số đơn có hệ nghiệm $A_n$ là $\mathfrak{sl}_{n+1}$, và cũng như vậy cho mọi kiểu khác.
- *Định lý liên hợp* (@thm:rtsp-conjugacy) cho khẳng định rằng kiểu không phụ thuộc vào cách chọn $H$. Không có nó ta vẫn biết rằng mọi đại số đơn nằm trong danh sách, nhưng không biết rằng danh sách không có sự lặp lại.

Mọi thứ khác đều được chứng minh ở đây: phép phân loại các sơ đồ, chín hệ nghiệm và sự tương ứng giữa chúng.

Với một số trường hợp, chỉ cần số chiều là đủ để loại trừ sự lặp lại. Các đại số $\mathfrak{sl}_9$ và $\mathfrak{so}_9$ có các số chiều $80$ và $36$. Nhưng $\mathfrak{so}_{13}$, $\mathfrak{sp}_{12}$ và $\mathfrak{e}_6$ đều có số chiều $78$, và $\mathfrak{so}_{2n+1}$ và $\mathfrak{sp}_{2n}$ luôn có cùng số chiều. Để phân biệt chúng, ta cần hệ nghiệm.

Có những cách khác để dựng các đại số ngoại lệ. Cách lâu đời nhất liên quan đến $\mathfrak{g}_2$. Các octonion là một đại số có số chiều $8$ với một phép nhân không kết hợp. Các phép suy dẫn của nó tạo thành một đại số Lie đơn có số chiều $14$, và đó là $\mathfrak{g}_2$. Khẳng định tương ứng cho các nhóm là của Cartan, năm 1914 [@baez2002]. @exr:dynk-octonions chứng minh điều ấy và không dùng định lý Serre cho sự tồn tại. Các đại số ngoại lệ khác cũng có liên hệ với các octonion [@baez2002].

::: example ex:dynk-semisimple (Các đại số nửa đơn)
Theo @thm:kill-simple-ideals một đại số Lie nửa đơn là một tổng trực tiếp của các iđêan đơn, và các iđêan này là duy nhất. Vậy định lý cũng phân loại các đại số Lie nửa đơn: chúng tương ứng với các danh sách hữu hạn gồm những sơ đồ liên thông, trong đó cho phép lặp lại. Những đại số nửa đơn nào có số chiều $16$? Các đại số đơn có số chiều nhiều nhất là $16$ có các số chiều $3$, $8$, $10$, $14$ và $15$. Ta có $16 = 8 + 8 = 10 + 3 + 3$, và không có tổng nào khác của các số này là $16$. Vậy có hai đại số, $\mathfrak{sl}_3 \oplus \mathfrak{sl}_3$ và $\mathfrak{so}_5 \oplus \mathfrak{sl}_2 \oplus \mathfrak{sl}_2$.
:::

## Các hạng nhỏ

Danh sách bắt đầu $B_n$ ở $n = 2$, $C_n$ ở $n = 3$ và $D_n$ ở $n = 4$. Điều gì xảy ra trước đó?

::: proposition prop:dynk-low-rank (Các đẳng cấu trong hạng nhỏ) {lean="none: isomorphisms of classical Lie algebras of small rank; Mathlib does not have them"}
Trên $\mathbb{C}$ ta có
$$ \mathfrak{so}_3 \cong \mathfrak{sp}_2 = \mathfrak{sl}_2, \qquad \mathfrak{so}_5 \cong \mathfrak{sp}_4, \qquad \mathfrak{so}_4 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2, \qquad \mathfrak{so}_6 \cong \mathfrak{sl}_4 . $$
:::

::: proof
Khẳng định thứ nhất và thứ ba nằm trong Chương 1 (@prop:lalg-so4). Các hệ nghiệm của $\mathfrak{so}_5$ và $\mathfrak{sp}_4$ là $B_2$ và $C_2$. Cả hai có hạng $2$ và $8$ nghiệm, nên chúng đẳng cấu với nhau theo @thm:rsys-rank-two. Ta áp dụng @thm:dynk-isomorphism.

Hệ nghiệm của $\mathfrak{so}_6$ là $D_3$ với cơ sở nghiệm $\varepsilon_1 - \varepsilon_2$, $\varepsilon_2 - \varepsilon_3$, $\varepsilon_2 + \varepsilon_3$. Nghiệm thứ nhất được nối với hai nghiệm kia bằng các cạnh đơn, và hai nghiệm này trực giao với nhau. Vậy sơ đồ là một xích gồm ba đỉnh, tức là sơ đồ $A_3$. Theo @thm:dynk-cartan-determines và @thm:dynk-isomorphism, $\mathfrak{so}_6 \cong \mathfrak{sl}_4$.
:::

Vậy mỗi sơ đồ trông như một trường hợp mới trong @fig:dynk-low-rank thực ra là một trường hợp cũ. Chứng minh không cho một ánh xạ tường minh. Với $\mathfrak{so}_6$ lũy thừa ngoài bậc hai của $\mathbb{C}^4$ cho một ánh xạ như vậy (@exr:dynk-so6). $\mathfrak{so}_2$ có số chiều $1$ và không nửa đơn.

::: figure fig:dynk-low-rank {fig=a9-dynk-low-rank width=0.95}
Các sơ đồ bằng nhau trong hạng nhỏ. $B_2$ và $C_2$ chỉ khác nhau ở việc đổi chỗ các số. $D_2$ và $A_1 \times A_1$ là hai đỉnh không có cạnh nào. Trong $D_3$ và $A_3$ đỉnh $1$ của $D_3$ là đỉnh giữa của xích.
:::

::: check chk:dynk-classification
1. Một đại số Lie đơn có hạng $4$ và số chiều $36$. Đó có thể là những đại số nào, và bạn có thể phân biệt chúng như thế nào?
2. Bước nào của chứng minh sẽ hỏng trên $\mathbb{R}$?
3. Tìm mọi đại số Lie nửa đơn có số chiều $11$, sai khác đẳng cấu.
:::
