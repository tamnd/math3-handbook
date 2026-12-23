---
title: "Nhóm và các buồng"
source: content/A9-lie-algebras/08-weyl-group/05-wgrp-chambers.md
source_hash: "04b24e51"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể giải thích vì sao $W$ có số phần tử bằng số buồng.

## Tự do và bắc cầu

Theo Mục 7.6 mỗi phép phản xạ $s_\alpha$ đưa buồng lên buồng và cơ sở nghiệm đến cơ sở nghiệm. Vậy mọi $w \in W$ cũng làm như thế. Với $v \in E$ ta có $(v, w\alpha) = (w^{-1}v, \alpha)$, nên
$$ C(w\Delta) = wC(\Delta) . $$ {#eq:wgrp-equivariant}
Vậy tương ứng một-một của @prop:rsys-chambers-bases tương thích với $W$.

::: theorem thm:wgrp-regular (Tác động trên các buồng và các cơ sở nghiệm) {lean="none: needs Weyl chambers, which Mathlib does not have"}
$W$ tác động tự do và bắc cầu trên tập các buồng Weyl của $\Phi$, và cả trên tập các cơ sở nghiệm. Nói cách khác, với hai buồng $C'$ và $C''$ có đúng một $w \in W$ với $wC' = C''$, và điều tương tự đúng cho các cơ sở nghiệm. Vậy $\lvert W\rvert$ là số buồng.
:::

::: proof
Theo @eq:wgrp-equivariant chỉ cần xét các buồng.

*Bắc cầu.* Cho $C = C(\Delta)$ và $\gamma \in C$, và cho $\gamma'$ là một điểm của một buồng $C'$. Vì $W$ hữu hạn, ta có thể chọn $w \in W$ sao cho $(w\gamma', \gamma)$ lớn nhất có thể. Với mỗi $i$ điều này cho
$$ (w\gamma', \gamma) \geq (s_iw\gamma', \gamma) = (w\gamma', \gamma) - \langle w\gamma', \alpha_i\rangle(\alpha_i, \gamma) . $$ {#eq:wgrp-largest}
Ở đây $(\alpha_i, \gamma) > 0$, nên $\langle w\gamma', \alpha_i\rangle \geq 0$. Vectơ $w\gamma'$ chính quy, tức là nó không nằm trên gương nào. Vậy $\langle w\gamma', \alpha_i\rangle > 0$ với mọi $i$. Do đó $w\gamma' \in C$, và $wC' = C$. Nếu cũng có $w''C'' = C$, thì $w''^{-1}w$ gửi $C'$ đến $C''$.

*Tự do.* Trước hết cho $wC = C$. Theo @eq:wgrp-equivariant và @prop:rsys-chambers-bases, $w\Delta = \Delta$. Vậy $w\alpha_i$ dương với mọi $i$, và $\ell(ws_i) > \ell(w)$ với mọi $i$ theo @prop:wgrp-length-inversions. Nhưng nếu $w \neq e$, một từ ngắn nhất của $w$ có một chữ cái cuối $s_i$, và khi đó $\ell(ws_i) < \ell(w)$. Vậy $w = e$. Bây giờ cho $wC' = C'$ với một buồng $C'$ bất kỳ. Có $u \in W$ với $C' = uC$, nên $u^{-1}wu$ gửi $C$ đến $C$. Do đó $u^{-1}wu = e$ và $w = e$.

Nếu $wC' = w'C'$, thì $w^{-1}w'$ cố định $C'$, nên $w = w'$. Vậy $w \mapsto wC$ là một song ánh từ $W$ đến tập các buồng.
:::

Vậy $A_3$ có $24$ buồng, và $B_n$ có $2^nn!$. Định lý cũng chứng tỏ rằng mọi cơ sở nghiệm của $\Phi$ trông giống nhau. Với hai cơ sở nghiệm có một ánh xạ trong $W$ từ cái này đến cái kia, và nó giữ nguyên độ dài và góc.

## Nhãn cho các buồng

Sau khi ta cố định $C$, mỗi buồng có một tên: phần tử $w$ mà buồng này là $wC$. @fig:wgrp-opening và @fig:wgrp-b2-chambers cho thấy các tên cho $A_2$ và $B_2$, và @fig:wgrp-g2-chambers dùng các từ cho $G_2$.

::: figure fig:wgrp-b2-chambers {fig=a9-wgrp-b2-chambers width=0.6}
Tám buồng của $B_2$ với $\alpha_1 = \varepsilon_1 - \varepsilon_2$ và $\alpha_2 = \varepsilon_2$. Buồng $wC$ có nhãn $w$, và $C$ được tô đậm. Buồng đối diện với $C$ có từ dài nhất.
:::

::: figure fig:wgrp-g2-chambers {fig=a9-wgrp-g2-chambers width=0.62}
Mười hai buồng của $G_2$. Một nhãn như $121$ thay cho $s_1s_2s_1$. Hai đường đi vòng quanh gốc từ $C$ gặp nhau tại buồng đối diện, ở đó $121212$ và $212121$ là cùng một phần tử.
:::

Ta gọi hai buồng là kề nhau nếu có đúng một gương ngăn cách chúng. Theo Mục 8.3 gương của $\alpha_i$ là gương duy nhất ngăn cách $C$ và $s_iC$. Ta áp dụng $w$. Khi đó gương của $w\alpha_i$ là gương duy nhất ngăn cách $wC$ và $ws_iC$. Vậy $wC$ và $ws_iC$ kề nhau, và bước đi từ buồng này sang buồng kia nhân nhãn với $s_i$ ở bên phải. Điều này khác với tác động của phép phản xạ $s_i$ lên mặt phẳng, vốn gửi $wC$ đến $s_iwC$ và nhân ở bên trái.

Do đó một từ $(i_1, \dots, i_k)$ mô tả một đường đi qua các buồng từ $C$ đến $wC$, gọi là một hành lang:
$$ C, \quad s_{i_1}C, \quad s_{i_1}s_{i_2}C, \quad \dots, \quad s_{i_1}s_{i_2}\cdots s_{i_k}C = wC . $$ {#eq:wgrp-gallery}
Ta đọc từ này từ trái sang phải dọc theo đường đi. Ở bước $a$ đường đi vượt qua gương của nghiệm $s_{i_1}\cdots s_{i_{a-1}}(\alpha_{i_a})$.

Có bao nhiêu gương ngăn cách $C$ với $wC$? Cho $\gamma \in C$ và $\beta \in \Phi^+$. Khi đó $(w\gamma, \beta) = (\gamma, w^{-1}\beta)$ âm khi và chỉ khi $\beta \in \operatorname{Inv}(w^{-1})$. Vậy số này là $n(w^{-1}) = \ell(w^{-1}) = \ell(w)$.

Nói riêng $C$ và $uC$ kề nhau khi và chỉ khi $\ell(u) = 1$, tức là khi $u$ là một phép phản xạ đơn. Ta áp dụng $w$. Các buồng kề của $wC$ đúng là $\ell$ buồng $ws_1C, \dots, ws_\ell C$, mỗi nghiệm đơn một buồng.

Bây giờ lấy một từ của $w$. Mọi đường đi từ $C$ đến $wC$ phải vượt qua mỗi gương trong các gương này. Nếu từ này là một từ ngắn nhất, thì chỉ có $\ell(w)$ bước. Vậy hành lang vượt qua mỗi gương trong các gương này một lần, và nó không vượt qua gương nào khác (@fig:wgrp-gallery).

::: figure fig:wgrp-gallery {fig=a9-wgrp-gallery width=1}
Hai hành lang từ $C$ đến $s_1s_2C$ trong $A_2$. (a) Từ ngắn nhất $s_1s_2$ vượt qua hai gương, mỗi gương một lần. (b) Từ $s_2s_1s_2s_1$ có cùng tích và bốn lần vượt. Nó vượt qua gương của $\alpha_2$, vẽ đậm, ở bước đầu và ở bước cuối. Đây là hai chữ cái mà @ex:wgrp-shorten bỏ đi.
:::

## Một điểm của mỗi quỹ đạo

Bây giờ ta cho $W$ tác động lên toàn bộ $E$. Buồng cơ bản đóng là tập
$$ \overline{C} = \{v \in E : (v, \alpha_i) \geq 0 \text{ với } 1 \leq i \leq \ell\} . $$ {#eq:wgrp-closed-chamber}

::: proposition prop:wgrp-fundamental-domain (Buồng đóng và các quỹ đạo) {lean="none: needs Weyl chambers, which Mathlib does not have"}
Mọi quỹ đạo của $W$ trong $E$ gặp $\overline{C}$ tại đúng một điểm.
:::

::: proof
*Ít nhất một điểm.* Cho $v \in E$ và $\gamma \in C$. Chọn $w \in W$ sao cho $(wv, \gamma)$ lớn nhất có thể. Như trong @eq:wgrp-largest, $\langle wv, \alpha_i\rangle \geq 0$ với mọi $i$. Vậy $wv \in \overline{C}$.

*Nhiều nhất một điểm.* Ta chứng minh nhiều hơn một chút. Cho $v, v' \in \overline{C}$ và $wv = v'$. Ta khẳng định rằng $v = v'$, và $w$ là một tích của các phép phản xạ đơn cố định $v$. Ta quy nạp theo $\ell(w)$. Nếu $\ell(w) = 0$, thì $w = e$ là tích rỗng và $v = v'$. Cho $\ell(w) > 0$, và cho $s_i$ là chữ cái cuối của một từ ngắn nhất của $w$. Khi đó $\ell(ws_i) < \ell(w)$, nên $w\alpha_i$ âm. Vì $v \in \overline{C}$ và $v' \in \overline{C}$,
$$ 0 \leq (v, \alpha_i) = (wv, w\alpha_i) = (v', w\alpha_i) \leq 0 . $$ {#eq:wgrp-squeeze}
Vậy $(v, \alpha_i) = 0$ và $s_iv = v$. Do đó $(ws_i)v = v'$, và $ws_i$ ngắn hơn $w$. Theo giả thiết quy nạp $v = v'$, và $ws_i$ là một tích của các phép phản xạ đơn cố định $v$. Vậy $w = (ws_i)s_i$ cũng là một tích như thế.
:::

::: proposition prop:wgrp-stabilizer (Các nhóm con ổn định) {lean="none: needs Weyl chambers and the generation by simple reflections; Mathlib has neither"}
Cho $v \in \overline{C}$. [[stabilizer|Nhóm con ổn định]] của $v$ trong $W$ được sinh bởi các phép phản xạ đơn $s_i$ với $(v, \alpha_i) = 0$.
:::

::: proof
Các $s_i$ này cố định $v$. Ngược lại, nếu $wv = v$, thì khẳng định trong chứng minh trên với $v' = v$ nói rằng $w$ là một tích của các phép phản xạ đơn cố định $v$. Một phép phản xạ đơn $s_i$ cố định $v$ khi và chỉ khi $(v, \alpha_i) = 0$.
:::

::: example ex:wgrp-sorting (Sắp xếp)
Với $A_n$ buồng đóng gồm các vectơ có $v_1 \geq v_2 \geq \dots \geq v_{n+1}$, và $W$ hoán vị các tọa độ. Vậy điểm của quỹ đạo của $v$ trong $\overline{C}$ là vectơ đã sắp xếp. Nó là duy nhất, nhưng một hoán vị sắp xếp $v$ không duy nhất khi $v$ có các tọa độ bằng nhau. Nhóm con ổn định của $v = (3, 3, 1, -7)$ là $\{e, (1\ 2)\}$, được sinh bởi phép đổi chỗ duy nhất hai vị trí kề nhau cố định $v$. Quỹ đạo có $24/2 = 12$ điểm.
:::

Trong thực hành ta tìm điểm trong $\overline{C}$ như thế nào? Tìm một nghiệm đơn với $(v, \alpha_i) < 0$ và thay $v$ bằng $s_iv$. Lặp lại cho đến khi không còn nghiệm nào như vậy. Với $\gamma \in C$ mỗi bước làm $(v, \gamma)$ lớn hơn, và quỹ đạo hữu hạn, nên quá trình này dừng.

::: example ex:wgrp-descent (Vào buồng đóng của $B_3$)
Ở đây $s_1$ và $s_2$ đổi chỗ các tọa độ kề nhau, và $s_3$ đổi dấu tọa độ cuối. Ta bắt đầu tại $v = (1, -3, 2)$ và dùng $s_2, s_1, s_3, s_2, s_1$ theo thứ tự này:
$$ (1, -3, 2) \to (1, 2, -3) \to (2, 1, -3) \to (2, 1, 3) \to (2, 3, 1) \to (3, 2, 1) . $$
Phép phản xạ thứ nhất tác động trước, nên nó là chữ cái cuối của từ: $wv = (3, 2, 1)$ với $w = s_1s_2s_3s_1s_2$.

Ta tìm $\ell(w)$ mà không dùng từ này. Điểm $wv$ nằm trong $C$. Vậy với một nghiệm dương $\beta$ nghiệm $w\beta$ âm khi và chỉ khi $(wv, w\beta) = (v, \beta)$ âm. Do đó $\operatorname{Inv}(w)$ gồm các nghiệm dương có tích trong âm với $(1, -3, 2)$. Đó là $\varepsilon_1 - \varepsilon_3$, $\varepsilon_2 - \varepsilon_3$, $\varepsilon_2$, $\varepsilon_1 + \varepsilon_2$ và $\varepsilon_2 + \varepsilon_3$. Vậy $\ell(w) = 5$, và từ của ta là một từ ngắn nhất.
:::

Nếu $v \in C$, không phép phản xạ đơn nào cố định $v$. Vậy nhóm con ổn định là $\{e\}$, và theo định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer) quỹ đạo có $\lvert W\rvert$ điểm. Vectơ với $\langle v, \alpha_j\rangle = 1$ với mọi $j$ thuộc loại này. Với một điểm nằm trên một gương quỹ đạo nhỏ hơn, như trong @ex:wgrp-orbit-a2.

@fig:wgrp-permutohedron là một hình của @fig:wgrp-length-a3 trong không gian, với cùng $24$ đỉnh và $36$ cạnh. Trong Chương 11 các điểm của $\overline{C}$ có các giá trị nguyên $\langle v, \alpha_i\rangle$ sẽ làm nhãn cho các môđun.

::: figure fig:wgrp-permutohedron {fig=a9-wgrp-permutohedron width=0.6}
Quỹ đạo của $\gamma = (2, 1, 0)$ dưới $W(A_3)$, trong các tọa độ của $D_3$ với $\alpha_1 = \varepsilon_2 - \varepsilon_3$, $\alpha_2 = \varepsilon_1 - \varepsilon_2$, $\alpha_3 = \varepsilon_2 + \varepsilon_3$. $24$ điểm là các đỉnh của một khối bát diện cụt với $8$ lục giác và $6$ hình vuông. Các cạnh của nó nối $w\gamma$ và $ws_i\gamma$. Ba cạnh tại $\gamma$ được vẽ bằng màu, và các cạnh ở phía sau là nét đứt.
:::

::: check chk:wgrp-chambers
1. Trong @fig:wgrp-b2-chambers tìm hai buồng kề của buồng $s_1s_2C$. $s_1(s_1s_2C)$ là buồng nào?
2. Tìm điểm của buồng đóng của $B_3$ trong quỹ đạo của $(-1, 4, -2)$.
3. Tìm nhóm con ổn định của $(2, 0, 0)$ trong $W(B_3)$, cấp của nó và kích thước của quỹ đạo.
:::
