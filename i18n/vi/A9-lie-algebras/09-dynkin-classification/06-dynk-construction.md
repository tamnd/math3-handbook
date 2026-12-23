---
title: "Các hệ nghiệm của các sơ đồ"
source: content/A9-lie-algebras/09-dynkin-classification/06-dynk-construction.md
source_hash: "97349c3f"
translator: agent
reviewed_by: ""
---


Câu hỏi thứ nhất của Mục 9.1 đã được trả lời. Bây giờ ta chứng tỏ rằng mỗi kiểu trong chín kiểu đều xuất hiện. Các dãy cổ điển đã xong, và $G_2$ cũng vậy. Còn lại bốn hệ nghiệm, và cả bốn đến từ các vectơ có tọa độ nguyên hoặc nửa nguyên.

## Một tiêu chuẩn cho cơ sở nghiệm

Để tìm các nghiệm đơn giữa nhiều vectơ, ta dùng một hàm tuyến tính.

::: lemma lem:dynk-base-test (Một tiêu chuẩn cho cơ sở nghiệm) {lean="none: needs Weyl chambers and the generation by simple reflections, which Mathlib does not have"}
Cho $\Phi$ là một hệ nghiệm có hạng $n$ trong $E$, và cho $\gamma \in E$ là một vectơ sao cho $(\gamma, \beta)$ là một số nguyên khác $0$ với mọi $\beta \in \Phi$. Nếu $\alpha_1, \dots, \alpha_n$ là $n$ nghiệm khác nhau với $(\gamma, \alpha_i) = 1$, thì chúng tạo thành một cơ sở nghiệm của $\Phi$. Chiều cao của một nghiệm $\beta$ đối với cơ sở nghiệm này là $(\gamma, \beta)$.
:::

::: proof
Vectơ $\gamma$ chính quy. Một nghiệm dương $\beta \in \Phi^+(\gamma)$ có $(\gamma, \beta) \geq 1$, nên một tổng của hai nghiệm dương có giá trị ít nhất là $2$. Vậy $\alpha_i$ không là một tổng như vậy, và $\alpha_i \in \Delta(\gamma)$. Theo @thm:rsys-base-exists, $\Delta(\gamma)$ là một cơ sở nghiệm, nên nó có $n$ phần tử và là $\{\alpha_1, \dots, \alpha_n\}$. Nếu $\beta = \sum k_i\alpha_i$, thì $(\gamma, \beta) = \sum k_i$.
:::

## $F_4$ và $E_8$

::: proposition prop:dynk-exceptional-roots (Các hệ nghiệm $F_4$, $E_8$, $E_7$ và $E_6$) {lean="none: Mathlib does not construct the root systems F4, E6, E7 and E8 from lattices"}
Trong các danh sách sau, mọi cách chọn dấu đều xuất hiện, trừ khi có một điều kiện được nêu ra.

1. Tập gồm $24$ vectơ $\pm\varepsilon_i \pm \varepsilon_j$ với $i < j$ và $24$ vectơ $\pm\varepsilon_i$ và $\tfrac12(\pm\varepsilon_1 \pm \varepsilon_2 \pm \varepsilon_3 \pm \varepsilon_4)$ là một hệ nghiệm trong $\mathbb{R}^4$. Nó có cơ sở nghiệm
$$ \varepsilon_2 - \varepsilon_3, \quad \varepsilon_3 - \varepsilon_4, \quad \varepsilon_4, \quad \tfrac12(\varepsilon_1 - \varepsilon_2 - \varepsilon_3 - \varepsilon_4) $$
với sơ đồ $F_4$.
2. Tập gồm $112$ vectơ $\pm\varepsilon_i \pm \varepsilon_j$ với $i < j$ và $128$ vectơ $\tfrac12\sum_{i=1}^8 \pm\varepsilon_i$ có một số chẵn dấu trừ là một hệ nghiệm trong $\mathbb{R}^8$. Nó có cơ sở nghiệm
$$ \alpha_1 = \tfrac12(\varepsilon_1 + \varepsilon_8) - \tfrac12(\varepsilon_2 + \dots + \varepsilon_7), \quad \alpha_2 = \varepsilon_1 + \varepsilon_2, \quad \alpha_i = \varepsilon_{i-1} - \varepsilon_{i-2} \ (3 \leq i \leq 8) $$ {#eq:dynk-e8-base}
với sơ đồ $E_8$.
3. Các nghiệm của $E_8$ trực giao với nghiệm $\delta = \varepsilon_7 + \varepsilon_8$ tạo thành một hệ nghiệm có hạng $7$ với $126$ nghiệm và cơ sở nghiệm $\alpha_1, \dots, \alpha_7$. Sơ đồ của nó là $E_7$.
4. Các nghiệm của $E_8$ trực giao với $\delta$ và với $\delta' = \varepsilon_6 - \varepsilon_7$ tạo thành một hệ nghiệm có hạng $6$ với $72$ nghiệm và cơ sở nghiệm $\alpha_1, \dots, \alpha_6$. Sơ đồ của nó là $E_6$. Các nghiệm $\delta$ và $\delta'$ sinh ra một hệ nghiệm $A_2$.
:::

::: proof
*Các tiên đề cho $E_8$.* Cho $M$ là tập các vectơ trong $\mathbb{R}^8$ có các tọa độ đều nguyên hoặc đều thuộc $\tfrac12 + \mathbb{Z}$, và có tổng tọa độ chẵn. Tổng và hiệu của các vectơ như vậy lại thuộc $M$. Ta khẳng định rằng $(x, y) \in \mathbb{Z}$ với mọi $x, y \in M$. Điều này rõ ràng nếu cả hai có tọa độ nguyên. Viết một vectơ có tọa độ nửa nguyên thành $h + a$ với $h = \tfrac12(1, \dots, 1)$ và các số nguyên $a_i$. Tổng tọa độ của nó là $4 + \sum a_i$, nên $\sum a_i$ chẵn. Với một vectơ nguyên $y \in M$ ta được $(h + a, y) = \tfrac12\sum y_i + (a, y) \in \mathbb{Z}$. Với hai vectơ nửa nguyên $(h + a, h + b) = 2 + \tfrac12\sum a_i + \tfrac12\sum b_i + (a, b) \in \mathbb{Z}$.

Cho $\Phi = \{v \in M : (v, v) = 2\}$. Một vectơ của $\Phi$ có tọa độ nguyên có hai tọa độ $\pm1$, và có $\binom82 \cdot 4 = 112$ vectơ như vậy. Trong một vectơ có tọa độ nửa nguyên mỗi bình phương ít nhất là $\tfrac14$, và $8 \cdot \tfrac14 = 2$. Vậy mọi tọa độ là $\pm\tfrac12$. Với $m$ dấu trừ tổng là $4 - m$, nên $m$ chẵn, và có $2^7 = 128$ vectơ như vậy. Vậy $\Phi$ là tập của phần 2. Nó hữu hạn, sinh ra $\mathbb{R}^8$ và không chứa $0$. Nếu $v$ và $cv$ thuộc $\Phi$, thì $c^2 = 1$, và (R2) đúng. Với $\alpha, \beta \in \Phi$ ta có $\langle\beta, \alpha\rangle = (\beta, \alpha) \in \mathbb{Z}$. Vậy $s_\alpha(\beta) = \beta - \langle\beta, \alpha\rangle\alpha$ thuộc $M$, và nó có cùng độ dài với $\beta$. Vậy nó thuộc $\Phi$.

*Cơ sở nghiệm của $E_8$.* Cho $\gamma = (0, 1, 2, 3, 4, 5, 6, 23)$. Với $i < j$ các số $(\gamma, \pm\varepsilon_i \pm \varepsilon_j)$ là số nguyên khác $0$, vì các tọa độ của $\gamma$ khác nhau và $\geq 0$. Các tọa độ của $\gamma$ có tổng $44$. Vậy một tổng của chúng với các dấu là số chẵn, và nó khác $0$ vì $23 > 0 + 1 + \dots + 6 = 21$. Vậy $(\gamma, \beta)$ là một số nguyên khác không với mọi nghiệm. Ta có $(\gamma, \alpha_1) = \tfrac12(0 + 23 - 21) = 1$ và $(\gamma, \alpha_2) = 0 + 1 = 1$, và các $\alpha_i$ khác là hiệu của các số kề nhau trong $0, 1, \dots, 6$. Theo @lem:dynk-base-test ta có một cơ sở nghiệm.

Mọi nghiệm có độ dài $\sqrt2$, nên $c_{ij} = (\alpha_i, \alpha_j)$. Các nghiệm $\alpha_3, \dots, \alpha_8$ tạo thành một xích. Nghiệm $\alpha_2$ có tích $1 - 1 = 0$ với $\alpha_3 = \varepsilon_2 - \varepsilon_1$, tích $-1$ với $\alpha_4 = \varepsilon_3 - \varepsilon_2$ và $0$ với các nghiệm sau đó. Nghiệm $\alpha_1$ có tích $\tfrac12 - \tfrac12 = 0$ với $\alpha_2$, tích $-\tfrac12 - \tfrac12 = -1$ với $\alpha_3$ và $0$ với các nghiệm sau đó. Vậy sơ đồ là xích $1, 3, 4, 5, 6, 7, 8$ với đỉnh $2$ được nối với $4$. Đây là $E_8$.

*$F_4$.* Cho $M'$ là tập các vectơ trong $\mathbb{R}^4$ có các tọa độ đều nguyên hoặc đều thuộc $\tfrac12 + \mathbb{Z}$. Nó đóng với phép lấy tổng và hiệu. Cho $\Phi$ là tập các $v \in M'$ với $(v, v) \in \{1, 2\}$. Các vectơ nguyên trong $\Phi$ là $\pm\varepsilon_i$ và $\pm\varepsilon_i \pm \varepsilon_j$. Với tọa độ nửa nguyên $(v, v)$ là $\tfrac14$ nhân với một tổng của bốn bình phương lẻ. Mọi bình phương lẻ là $1$, hoặc từ $9$ trở lên. Vậy tổng là $4$, hoặc ít nhất là $12$, và $(v, v) \in \{1, 2\}$ để lại $16$ vectơ có tọa độ $\pm\tfrac12$. Vậy $\Phi$ là tập của phần 1.

Nó thỏa mãn (R1). Nếu $v$ và $cv$ thuộc $\Phi$, thì $c^2 \in \{\tfrac12, 1, 2\}$, và $c$ hữu tỉ vì các tọa độ hữu tỉ. Vậy $c = \pm1$. Với (R4) cho $\alpha, \beta \in \Phi$. Nếu $(\alpha, \alpha) = 1$, thì $\langle\beta, \alpha\rangle = 2(\beta, \alpha)$. Đây là một số nguyên, vì $2(x, y) \in \mathbb{Z}$ với mọi $x, y \in M'$: với hai vectơ nửa nguyên $(x, y)$ là một tổng của bốn số thuộc $\tfrac14 + \tfrac12\mathbb{Z}$. Nếu $(\alpha, \alpha) = 2$, thì $\alpha = \pm\varepsilon_i \pm \varepsilon_j$ và $\langle\beta, \alpha\rangle = (\beta, \alpha) = \pm\beta_i \pm \beta_j \in \mathbb{Z}$. Vậy $s_\alpha(\beta) \in M'$ và có cùng độ dài với $\beta$, và (R3) đúng.

Về cơ sở nghiệm, ta lấy $\gamma = (8, 3, 2, 1)$. Các tích của nó với những vectơ nguyên của $\Phi$ là $\pm8, \pm3, \pm2, \pm1$ và các tổng và hiệu của hai số trong đó, nên chúng khác $0$. Tổng các tọa độ là $14$. Vậy $\tfrac12(\pm8 \pm 3 \pm 2 \pm 1)$ là một số nguyên, và nó khác $0$ vì $8 > 6$. Bốn vectơ có các giá trị $3 - 2$, $2 - 1$, $1$ và $\tfrac12(8 - 6)$, tất cả bằng $1$. Theo @lem:dynk-base-test chúng tạo thành một cơ sở nghiệm. Các tích trong của những nghiệm kề nhau là $-1$, $-1$ và $-\tfrac12$, các tích khác là $0$, và các bình phương độ dài là $2, 2, 1, 1$. Vậy $c_{12} = c_{21} = -1$, $c_{23} = -2$, $c_{32} = -1$ và $c_{34} = c_{43} = -1$. Đây là ma trận của @ex:dynk-read-f4.

*$E_7$ và $E_6$.* Cho $W$ là một không gian con của $\mathbb{R}^8$. Các nghiệm của $E_8$ trong $W$ tạo thành một hệ nghiệm trong không gian sinh của chúng: (R2) và (R4) được thừa hưởng, và $s_\alpha(\beta) \in W$ với $\alpha, \beta \in W$. Trong phần 3, $W$ là phần bù trực giao của $\delta$. Ta kiểm tra rằng $(\delta, \alpha_1) = -\tfrac12 + \tfrac12 = 0$, rằng $\delta$ trực giao với $\alpha_2, \dots, \alpha_7$, và rằng $(\delta, \alpha_8) = 1$. Vậy với một nghiệm $\beta = \sum k_i\alpha_i$ ta có $(\delta, \beta) = k_8$. Vậy $\beta \in W$ khi và chỉ khi $k_8 = 0$, và $\alpha_1, \dots, \alpha_7$ thỏa mãn (B1) và (B2) trong $W$. Sơ đồ của chúng là $E_8$ bỏ đi đỉnh $8$, tức là $E_7$. Trong phần 4 ta cũng có $(\delta', \alpha_i) = 0$ với $i \leq 6$ và $(\delta', \alpha_7) = 1$. Vậy các nghiệm trực giao với cả hai có $k_7 = k_8 = 0$, và $\alpha_1, \dots, \alpha_6$ là một cơ sở nghiệm với sơ đồ $E_6$. Vì $(\delta, \delta') = -1$, các nghiệm $\pm\delta$, $\pm\delta'$, $\pm(\delta + \delta')$ tạo thành một hệ nghiệm $A_2$.

*Các con số.* Một nghiệm trực giao với $\delta$ nếu các tọa độ cuối của nó thỏa mãn $x_7 = -x_8$. Đó là $4 \cdot \binom62 = 60$ nghiệm $\pm\varepsilon_i \pm \varepsilon_j$ với $i < j \leq 6$, hai nghiệm $\pm(\varepsilon_7 - \varepsilon_8)$, và $2 \cdot 2^5 = 64$ nghiệm có tọa độ nửa nguyên. Tổng là $126$. Nếu nghiệm cũng trực giao với $\delta'$, thì $x_6 = x_7 = -x_8$. Các vectơ nguyên có tính chất này có $x_6 = x_7 = x_8 = 0$, và có $4 \cdot \binom52 = 40$ vectơ như vậy. Với các vectơ còn lại có $2$ cách chọn $x_6$ và $2^4$ cách chọn năm dấu đầu tiên, nên có $32$ nghiệm. Tổng là $72$.
:::

Chứng minh cho $E_8$ theo chứng minh cho $D_n$ trong Chương 7. Ta lấy mọi vectơ có độ dài $\sqrt2$ trong một tập đóng với phép cộng. Trong $\mathbb{R}^8$ tập này còn có thể chứa các vectơ nửa nguyên, và mọi tích vẫn là số nguyên. @fig:dynk-f4 và @fig:dynk-e8-petrie cho thấy $F_4$ và $E_8$ trong một mặt phẳng.

::: figure fig:dynk-f4 {fig=a9-dynk-f4 width=0.62}
Hình của $48$ nghiệm của $F_4$ trong một mặt phẳng mà một tích của bốn phép phản xạ đơn quay đi $30^\circ$. Có $24$ nghiệm dài vẽ bằng màu mực và $24$ nghiệm ngắn vẽ bằng màu. Mỗi loại tạo thành hai vòng gồm $12$ điểm.
:::

::: figure fig:dynk-e8-petrie {fig=a9-dynk-e8-petrie width=0.8}
Hình của $240$ nghiệm của $E_8$ trong mặt phẳng mà một tích của tám phép phản xạ đơn quay đi $12^\circ$. Chúng nằm trên tám đường tròn, mỗi đường tròn có $30$ nghiệm. Một đoạn thẳng nối hai nghiệm của đường tròn ngoài cùng, hoặc một nghiệm của đường tròn ngoài cùng và một nghiệm của đường tròn kế tiếp, nếu góc của chúng là $60^\circ$.
:::

Số $30$ trong @fig:dynk-e8-petrie là cấp của một tích của tám phép phản xạ đơn của $E_8$. Chương 8 gọi nó là số Coxeter và liệt kê nó cho mọi kiểu (@prop:wgrp-coxeter-table). Để vẽ hình, chương trình tính các lũy thừa của tích này, và lũy thừa đầu tiên là ánh xạ đồng nhất chính là lũy thừa thứ $30$.

## Cả chín kiểu

::: theorem thm:dynk-root-systems (Các hệ nghiệm bất khả quy và các sơ đồ) {lean="none: needs the classification of Dynkin diagrams, which Mathlib does not have"}
1. Với mỗi kiểu trong chín kiểu của @thm:dynk-diagrams có một hệ nghiệm bất khả quy với một cơ sở nghiệm có sơ đồ này.
2. Các hệ nghiệm thuộc các kiểu khác nhau không đẳng cấu với nhau. Mọi cơ sở nghiệm của một hệ nghiệm bất khả quy có cùng sơ đồ Dynkin.

Vậy sơ đồ Dynkin cho một song ánh giữa các hệ nghiệm bất khả quy, sai khác đẳng cấu, và chín kiểu.
:::

::: proof
1. Với $A_n$, $B_n$, $C_n$ và $D_n$ hãy lấy @prop:rsys-classical và @ex:dynk-classical-matrices. Với $G_2$ hãy lấy @ex:rsys-g2-coordinates; hai nghiệm của ví dụ ấy tạo thành một cơ sở nghiệm, như Mục 7.7 chứng tỏ. Bốn hệ còn lại nằm trong @prop:dynk-exceptional-roots. Các sơ đồ liên thông, nên các hệ nghiệm bất khả quy theo @prop:dynk-connected.

2. Các hệ nghiệm đẳng cấu có cùng hạng và cùng số nghiệm. Vậy ta so sánh các số trong bảng của Mục 9.1 với hạng $n$ bằng nhau. Ta có $n(n + 1) = 2n^2$ chỉ khi $n = 1$, và $n(n + 1) = 2n(n - 1)$ chỉ khi $n = 3$, mà khi đó $D_n$ không có trong danh sách. Các kiểu ngoại lệ có các hạng $2$, $4$, $6$, $7$ và $8$. Ở đó các số của các kiểu cổ điển là $6, 8$ trong hạng $2$ và $20, 32, 24$ trong hạng $4$. Trong các hạng $6$, $7$ và $8$ chúng là $42, 72, 60$, rồi $56, 98, 84$, rồi $72, 128, 112$. Vậy chỉ $B_n$ và $C_n$ có cùng một số trong mỗi hạng $n \geq 3$, và trong hạng $6$ thêm cả $E_6$ với $72$.

Một đẳng cấu giữ nguyên các phép ghép cặp. Vậy nó cũng giữ nguyên số $s$ các nghiệm $\alpha$ mà có một nghiệm $\beta \neq \pm\alpha$ với $|\langle\beta, \alpha\rangle| \geq 2$. Theo @prop:rsys-pairs một $\alpha$ như vậy ngắn hơn $\beta$. Trong $B_n$ đó là các nghiệm $\pm\varepsilon_i$, nên $s = 2n$. Trong $C_n$ đó là các nghiệm $\pm\varepsilon_i \pm \varepsilon_j$, nên $s = 2n(n - 1)$. Trong $E_6$ mọi nghiệm có cùng độ dài, nên $s = 0$. Với $n \geq 3$ các số này khác nhau.

Bây giờ cho $\Phi$ bất khả quy với hai cơ sở nghiệm. Theo @thm:dynk-diagrams cả hai sơ đồ nằm trong danh sách. Theo @thm:dynk-cartan-determines, $\Phi$ đẳng cấu với hệ nghiệm của mỗi kiểu trong hai kiểu ấy ở phần 1. Vậy hai kiểu bằng nhau. Với câu cuối cùng, @thm:dynk-cartan-determines chứng tỏ rằng các hệ nghiệm có cùng sơ đồ đẳng cấu với nhau, và phần 1 chứng tỏ rằng mỗi kiểu đều xuất hiện.
:::

Vậy kiểu của một hệ nghiệm bất khả quy được xác định rõ. Với một hệ khả quy, kiểu là danh sách các kiểu của các phần của nó, như trong $A_1 \times A_1$.

## Nghiệm cao nhất

Trong biểu đồ Hasse của $G_2$ ở Chương 7 có một nghiệm ở trên cùng. Điều này đúng với mọi hệ nghiệm bất khả quy.

::: definition def:dynk-highest-root (Nghiệm cao nhất)
Cho $\Phi$ bất khả quy với một cơ sở nghiệm $\Delta$. Theo định nghĩa, **nghiệm cao nhất** của $\Phi$ đối với $\Delta$ là nghiệm dương $\theta$ có chiều cao lớn nhất.
:::

::: lean def:dynk-highest-root
:::

::: proposition prop:dynk-highest (Nghiệm cao nhất là duy nhất) {lean="none: the uniqueness of the highest root needs a long argument on irreducible root systems; Mathlib does not have it"}
Cho $\Phi$ bất khả quy với một cơ sở nghiệm $\alpha_1, \dots, \alpha_n$. Có đúng một nghiệm dương $\theta$ sao cho không có $\theta + \alpha_i$ nào là nghiệm. Mọi hệ số của $\theta$ đều dương. Với mọi nghiệm $\beta$ hiệu $\theta - \beta$ là một tổ hợp của các nghiệm đơn với các hệ số nguyên $\geq 0$.
:::

::: proof
Cho $\theta = \sum k_i\alpha_i$ là một nghiệm dương sao cho không có $\theta + \alpha_i$ nào là nghiệm. Một nghiệm có chiều cao lớn nhất có tính chất này. Theo @cor:rsys-difference, $(\theta, \alpha_i) \geq 0$ với mọi $i$, nên $(\theta, \beta) \geq 0$ với mọi nghiệm dương $\beta$.

*Các hệ số đều dương.* Cho $I$ là tập các $i$ có $k_i > 0$, và cho $j \notin I$. Khi đó $(\theta, \alpha_j) = \sum_{i \in I} k_i(\alpha_i, \alpha_j)$ là một tổng các số $\leq 0$, và nó $\geq 0$. Vậy mọi số hạng là $0$, và $\alpha_j$ trực giao với mọi $\alpha_i$ có $i \in I$. Theo @prop:rsys-irreducible-base không có $j$ nào như vậy.

*Không có nghiệm nào có dạng $\theta + \delta$ với $\delta$ là một nghiệm dương.* Giả sử có một $\delta$ như vậy, và lấy một nghiệm có chiều cao nhỏ nhất. Nó không là nghiệm đơn. Theo @prop:rsys-add-simple, $\delta = \delta_1 + \alpha_i$ với một nghiệm dương $\delta_1$. Cho $\sigma = \theta + \delta$. Khi đó $(\sigma, \delta) = (\theta, \delta) + (\delta, \delta) > 0$, nên $(\sigma, \delta_1) > 0$ hoặc $(\sigma, \alpha_i) > 0$. Trong trường hợp thứ nhất $\sigma - \delta_1 = \theta + \alpha_i$ là nghiệm theo @cor:rsys-difference, và điều này sai. Trong trường hợp thứ hai $\sigma - \alpha_i = \theta + \delta_1$ là nghiệm, nhưng $\delta_1$ có chiều cao nhỏ hơn $\delta$. Cả hai trường hợp đều không thể xảy ra.

*Chỉ có một nghiệm.* Cho $\theta' = \sum k'_i\alpha_i$ là một nghiệm khác có tính chất này. Khi đó $(\theta, \theta') = \sum k'_i(\theta, \alpha_i)$, trong đó mọi $k'_i > 0$ và mọi số hạng $\geq 0$. Chúng không đồng thời bằng $0$, vì $\theta \neq 0$. Vậy $(\theta, \theta') > 0$, và $\theta - \theta'$ là một nghiệm. Nếu nó dương, thì $\theta' + (\theta - \theta')$ là nghiệm, trái với bước vừa rồi cho $\theta'$. Nếu nó âm, hãy đổi chỗ $\theta$ và $\theta'$.

*Hiệu.* Cho $\beta$ là một nghiệm dương. Ta cộng các nghiệm đơn vào $\beta$ chừng nào kết quả còn là nghiệm. Việc này kết thúc, vì chỉ có hữu hạn nghiệm, và nó kết thúc ở $\theta$. Vậy $\theta - \beta$ là một tổng các nghiệm đơn. Với một nghiệm âm $\beta$ hãy cộng $-\beta$ vào $\theta$.
:::

Bước cuối cùng cũng là một thuật toán. Không cách chọn nào trong đó có thể sai.

::: algorithm alg:dynk-highest-root (Nghiệm cao nhất)
Đầu vào: ma trận Cartan của một hệ nghiệm bất khả quy. Đầu ra: các hệ số của nghiệm cao nhất.

1. Tìm mọi nghiệm dương như trong chứng minh của @thm:dynk-cartan-determines.
2. Bắt đầu với $\beta = \alpha_1$. Chừng nào còn một $\beta + \alpha_i$ là nghiệm, thay $\beta$ bằng $\beta + \alpha_i$.
3. Trả về $\beta$.
:::

```go file=examples/A9/dynkin/dynkin.go region=highest
for grown := true; grown; {
    grown = false
    for i := range beta {
        if up := add(beta, i, 1); roots.Has(up) {
            beta, grown = up, true
        }
    }
}
```

Bảng cho các hệ số $k_1, \dots, k_n$ theo cách đánh số của @fig:dynk-opening. Các tọa độ thuộc về các cơ sở nghiệm của chương này và của Chương 7.

| Kiểu | Nghiệm cao nhất | Các hệ số | Chiều cao |
| --- | --- | --- | --- |
| $A_n$ | $\varepsilon_1 - \varepsilon_{n+1}$ | $1, 1, \dots, 1$ | $n$ |
| $B_n$ | $\varepsilon_1 + \varepsilon_2$ | $1, 2, \dots, 2$ | $2n - 1$ |
| $C_n$ | $2\varepsilon_1$ | $2, \dots, 2, 1$ | $2n - 1$ |
| $D_n$ | $\varepsilon_1 + \varepsilon_2$ | $1, 2, \dots, 2, 1, 1$ | $2n - 3$ |
| $E_6$ | $\tfrac12(1, 1, 1, 1, 1, -1, -1, 1)$ | $1, 2, 2, 3, 2, 1$ | $11$ |
| $E_7$ | $\varepsilon_8 - \varepsilon_7$ | $2, 2, 3, 4, 3, 2, 1$ | $17$ |
| $E_8$ | $\varepsilon_7 + \varepsilon_8$ | $2, 3, 4, 6, 5, 4, 3, 2$ | $29$ |
| $F_4$ | $\varepsilon_1 + \varepsilon_2$ | $2, 3, 4, 2$ | $11$ |
| $G_2$ | $-\varepsilon_1 - \varepsilon_2 + 2\varepsilon_3$ | $3, 2$ | $5$ |

Để kiểm tra một hàng chỉ cần thấy ba điều. Vectơ là một nghiệm có độ dài lớn nhất, nó là tổng với các hệ số này, và các tích của nó với mọi nghiệm đơn là $\geq 0$. Khi đó $\theta + \alpha_i$ dài hơn $\theta$, nên nó không phải là nghiệm, và @prop:dynk-highest áp dụng được. Độ dài là quan trọng: trong $B_n$ nghiệm ngắn $\varepsilon_1$ cũng có các tích $\geq 0$ với mọi nghiệm đơn. Trong $E_8$ nghiệm cao nhất chính là $\delta$. Nó trực giao với mọi nghiệm đơn trừ $\alpha_8$, và điều này giải thích vì sao các nghiệm trực giao với nó tạo thành $E_7$.

Các nghiệm dài cho một cách thứ hai để dựng $G_2$ (@fig:dynk-g2-in-a2). Lấy hình lục giác $A_2$ và thêm một hình lục giác nhỏ hơn. Các đỉnh của nó là tâm của sáu tam giác mà $0$ tạo thành với hai nghiệm kề nhau. Cũng như vậy $F_4$ chứa $D_4$ là các nghiệm dài của nó, và @exr:dynk-f4 bắt đầu từ đó.

::: figure fig:dynk-g2-in-a2 {fig=a9-dynk-g2-in-a2 width=0.58}
$G_2$ như hai hình lục giác. Các nghiệm dài, vẽ bằng màu mực, tạo thành một hệ nghiệm $A_2$ với các nghiệm đơn $\alpha_2$ và $3\alpha_1 + \alpha_2$. Các nghiệm ngắn, vẽ bằng màu, là một phần ba của các tổng của hai nghiệm kề nhau trong hình lục giác ngoài. Vậy $2\alpha_1 + \alpha_2$ là tâm của tam giác được tô màu. Nghiệm cao nhất là $3\alpha_1 + 2\alpha_2$.
:::

::: check chk:dynk-construction
1. $F_4$ có bao nhiêu nghiệm dương, và số chiều của một đại số Lie nửa đơn với hệ nghiệm này là bao nhiêu?
2. Những nghiệm nào của $B_3$ trực giao với nghiệm cao nhất của nó? Kiểu của hệ nghiệm này là gì?
3. Nghiệm cao nhất của $F_4$ dài. Tìm nghiệm dương ngắn có chiều cao lớn nhất nhờ $\gamma = (8, 3, 2, 1)$.
:::
