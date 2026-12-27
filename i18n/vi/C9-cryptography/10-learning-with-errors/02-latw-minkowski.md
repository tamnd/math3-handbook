---
title: "Các vectơ ngắn"
source: content/C9-cryptography/10-learning-with-errors/02-latw-minkowski.md
source_hash: "649169ec"
translator: agent
reviewed_by: ""
---

Một vectơ khác 0 của một dàn có thể ngắn đến đâu? Trong dàn xuyên suốt, ta có thể tìm bằng tay. Một điểm $(x, y)$ có độ dài không vượt quá $\sqrt{13}$ thì có $\lvert x \rvert \le 3$. Với mỗi $x$ như vậy, điều kiện $y \equiv 3x \pmod{11}$ chỉ để lại vài giá trị của $y$, và các điểm ngắn trong số đó là $\pm(1, 3)$, có bình phương độ dài $10$, và $\pm(3, -2)$, có bình phương độ dài $13$. Mọi điểm khác 0 khác đều dài hơn. Trong không gian $500$ chiều, không có phép tìm nào như vậy kết thúc được. Mục này đặt tên cho các con số và các bài toán mà phần còn lại của chương nói đến.

## Các cực tiểu liên tiếp

::: definition def:latw-minima (Các cực tiểu liên tiếp)
Cho $L$ là một dàn hạng $k$ trong $\mathbb{R}^n$, và cho $\lvert x \rvert$ là độ dài Euclid. Với $i = 1, \ldots, k$, cực tiểu liên tiếp thứ $i$, ký hiệu $\lambda_i(L)$, là số $r \ge 0$ nhỏ nhất sao cho quả cầu đóng bán kính $r$ tâm $0$ chứa $i$ vectơ độc lập tuyến tính của $L$. Nói riêng, $\lambda_1(L)$ là độ dài của một vectơ khác 0 ngắn nhất của $L$.
:::

Số $r$ nhỏ nhất tồn tại vì một quả cầu chỉ chứa hữu hạn điểm của $L$. Giả sử $L$ có hạng đầy đủ với cơ sở $B$. Một điểm $v = aB$ có độ dài không vượt quá $r$ có các hệ số $a = vB^{-1}$, và $\lvert a \rvert \le r \lVert B^{-1} \rVert$, trong đó $\lVert B^{-1} \rVert$ là hệ số lớn nhất mà $B^{-1}$ kéo dài một vectơ. Chỉ có hữu hạn vectơ nguyên $a$ thỏa mãn điều này. Vậy hai điểm của $L$ cách nhau ít nhất $\lambda_1(L) > 0$, và đây chính là điều mà $\mathbb{Z} + \sqrt 2\, \mathbb{Z}$ không có trong @sec:latw-opening.

Theo định nghĩa, $\lambda_1 \le \lambda_2 \le \cdots \le \lambda_k$. Phép tìm ở trên cho $\lambda_1(L) = \sqrt{10} = 3.1623$ và $\lambda_2(L) = \sqrt{13} = 3.6056$ với dàn xuyên suốt. Ở đây hai vectơ đạt các cực tiểu cũng tạo thành một cơ sở. Từ số chiều $5$ trở lên, điều này có thể sai: dàn $\mathbb{Z}^5 + \mathbb{Z} \cdot \frac12 (1, 1, 1, 1, 1)$ có $\lambda_1 = \cdots = \lambda_5 = 1$, đạt được bởi các vectơ chính tắc, nhưng các vectơ này chỉ sinh ra $\mathbb{Z}^5$, một dàn con có chỉ số $2$.

## Blichfeldt và Minkowski

Hai định lý của lý thuyết số chặn $\lambda_1$ bằng định thức. T2, Chương 5 chứng minh cả hai, và Mục 10.10 nói thêm về chúng. Ở đây ta phát biểu chúng bằng lời và dùng chúng.

*Bổ đề Blichfeldt.* Cho $L$ là một dàn có hạng đầy đủ trong $\mathbb{R}^n$, và cho $S$ là một tập trong $\mathbb{R}^n$ có thể tích lớn hơn $\det L$. Khi đó $S$ chứa hai điểm khác nhau $x \ne y$ có hiệu $x - y$ nằm trong $L$.

Lý do là cách lát kín của @sec:latw-opening. Cắt $S$ thành các mảnh $S \cap (v + \mathcal{P})$, $v \in L$, trong đó $\mathcal{P}$ là một ô, và dời mỗi mảnh đi $-v$ vào trong $\mathcal{P}$. Các mảnh đã dời có tổng thể tích bằng thể tích của $S$, lớn hơn thể tích của $\mathcal{P}$, nên có hai mảnh chồng lên nhau. Một điểm trong phần chồng nhau đến từ hai điểm của $S$ khác nhau một vectơ của dàn. @fig:latw-blichfeldt minh họa cách cắt.

::: figure fig:latw-blichfeldt {fig=c9-latw-blichfeldt width=0.86}
Bổ đề Blichfeldt cho $\mathbb{Z}^2$. Một đĩa có diện tích $1.54$, lớn hơn diện tích $1$ của một ô, bị lưới cắt thành các mảnh (bên trái). Khi được dời vào cùng một ô, các mảnh chồng lên nhau (bên phải, màu đậm hơn). Một điểm của phần chồng nhau cho hai điểm của đĩa có hiệu là một vectơ nguyên.
:::

*Định lý Minkowski về vật lồi.* Cho $L$ là một dàn có hạng đầy đủ trong $\mathbb{R}^n$, và cho $C$ là một tập lồi đối xứng qua gốc tọa độ ($x \in C$ kéo theo $-x \in C$). Nếu thể tích của $C$ lớn hơn $2^n \det L$ thì $C$ chứa một điểm khác 0 của $L$.

Định lý suy ra từ bổ đề Blichfeldt áp dụng cho $\frac12 C$, tập có thể tích lớn hơn $\det L$. Hai điểm $\frac12 x \ne \frac12 y$ của $\frac12 C$ khác nhau một điểm của $L$, và $\frac12 x - \frac12 y = \frac12 x + \frac12 (-y)$ nằm trong $C$ nhờ tính đối xứng và tính lồi. Với một tập $C$ đóng và bị chặn, thể tích bằng $2^n \det L$ là đủ.

::: corollary cor:latw-shortest (Có một vectơ ngắn)
Mọi dàn $L$ có hạng đầy đủ trong $\mathbb{R}^n$ có một vectơ khác 0 với độ dài không vượt quá $\sqrt n \, (\det L)^{1/n}$. Nói cách khác, $\lambda_1(L) \le \sqrt n \, (\det L)^{1/n}$.
:::

Chứng minh áp dụng định lý Minkowski cho một hình lập phương, và đó là @exr:latw-shortest. Trong mặt phẳng, một đĩa cho kết quả tốt hơn một hình vuông. Một đĩa bán kính $r$ có diện tích $\pi r^2$. Nếu $\pi r^2 > 4 \det L$ thì đĩa chứa một điểm khác 0 của dàn. Vậy $\lambda_1(L) \le r$ với mọi $r > 2 \sqrt{\det L / \pi}$, và
$$ \lambda_1(L) \le 2 \sqrt{\frac{\det L}{\pi}} \quad\text{với mọi dàn } L \text{ trong } \mathbb{R}^2 . $$ {#eq:latw-disc}

::: example ex:latw-disc (Cận đĩa cho dàn xuyên suốt)
Với $\det L = 11$, cận đĩa là $2\sqrt{11/\pi} = \sqrt{44/\pi} = 3.742410$. Giá trị đúng là $\lambda_1(L) = \sqrt{10} = 3.162278$. Cận của @cor:latw-shortest, lấy từ một hình vuông, cho $\sqrt 2 \cdot \sqrt{11} = 4.690416$. @fig:latw-minkowski vẽ đĩa có diện tích $44$ và các điểm $\pm(1, 3)$ nằm trong đĩa.
:::

::: figure fig:latw-minkowski {fig=c9-latw-minkowski width=0.7}
Dàn xuyên suốt và đĩa bán kính $3.7424$ tâm ở gốc tọa độ, có diện tích $44 = 4 \det L$. Định lý Minkowski đặt một điểm khác 0 của dàn vào trong đĩa. Các điểm $\pm(1, 3)$ ở khoảng cách $3.1623$ (màu nhấn) và $\pm(3, -2)$ ở khoảng cách $3.6056$ nằm bên trong.
:::

Định lý Minkowski chứng minh rằng có một vectơ ngắn. Định lý không nói cách tìm vectơ đó. Chứng minh bằng bổ đề Blichfeldt là một lập luận theo nguyên lý chuồng bồ câu trên vô hạn mảnh, và nó không cho thuật toán nào. Khoảng cách giữa sự tồn tại và việc tìm kiếm này là chỗ đứng của mật mã học dựa trên dàn.

Với hầu hết các dàn, cận này chặt sai khác một hằng số, nhưng không phải với mọi dàn. Dàn có cơ sở $(\varepsilon, 0)$, $(0, 1/\varepsilon)$ có định thức $1$ và $\lambda_1 = \varepsilon$, thấp hơn nhiều so với cận $2/\sqrt\pi$. Một dàn có thể tốt hơn nhiều so với cận Minkowski, nhưng không bao giờ tệ hơn.

## Các bài toán dàn

Đầu vào của mỗi bài toán là một cơ sở $B$ của một dàn $L$ có hạng đầy đủ trong $\mathbb{R}^n$, với các phần tử hữu tỉ. Hệ số xấp xỉ $\gamma \ge 1$ có thể phụ thuộc vào $n$. Khi $\gamma = 1$, ta bỏ nó khỏi tên.

::: definition def:latw-problems (Các bài toán dàn)
- **Bài toán vectơ ngắn nhất** $\mathrm{SVP}_\gamma$: tìm một $v \in L$ khác 0 với $\lvert v \rvert \le \gamma \lambda_1(L)$.
- **Bài toán vectơ gần nhất** $\mathrm{CVP}_\gamma$: cho thêm một điểm đích $t \in \mathbb{R}^n$, tìm $v \in L$ với $\lvert t - v \rvert \le \gamma \operatorname{dist}(t, L)$, trong đó $\operatorname{dist}(t, L)$ là khoảng cách nhỏ nhất từ $t$ đến một điểm của $L$.
- Bài toán quyết định $\mathrm{GapSVP}_\gamma$: cho thêm một số $d > 0$, với lời hứa rằng $\lambda_1(L) \le d$ hoặc $\lambda_1(L) > \gamma d$, hãy quyết định điều nào đúng.
- Bài toán các vectơ độc lập ngắn nhất $\mathrm{SIVP}_\gamma$: tìm $n$ vectơ độc lập tuyến tính của $L$, mỗi vectơ có độ dài không vượt quá $\gamma \lambda_n(L)$.
- **Bài toán giải mã khoảng cách bị chặn** $\mathrm{BDD}_d$, với một khoảng cách $d < \lambda_1(L)/2$: cho một điểm đích $t$ với lời hứa $\operatorname{dist}(t, L) \le d$, tìm điểm $v \in L$ gần $t$ nhất.
:::

Trong BDD, điểm gần nhất là duy nhất. Nếu cả $v \ne v'$ đều cách $t$ không quá $d$ thì $\lvert v - v' \rvert \le 2d < \lambda_1(L)$, và điều này không thể xảy ra với một vectơ khác 0 của $L$. CVP không có lời hứa nào. Điểm đích của bài toán có thể nằm ở bất cứ đâu, kể cả ở chính giữa hai điểm.

Các bài toán có liên hệ với nhau. Một thuật toán cho $\mathrm{SVP}_\gamma$ quyết định được $\mathrm{GapSVP}_\gamma$: tìm $v$, và trả lời rằng $\lambda_1 \le d$ khi và chỉ khi $\lvert v \rvert \le \gamma d$. Nếu $\lambda_1(L) \le d$ thì $\lvert v \rvert \le \gamma \lambda_1(L) \le \gamma d$. Nếu $\lambda_1(L) > \gamma d$ thì $\lvert v \rvert \ge \lambda_1(L) > \gamma d$. Vậy bài toán quyết định không khó hơn bài toán tìm kiếm. Theo chiều ngược lại, chưa ai biết một bước dễ như vậy khi $\gamma > 1$.

Người ta biết gì về độ khó của chúng? CVP chính xác là NP-khó, và SVP là NP-khó dưới các phép quy dẫn ngẫu nhiên, kể cả với các hệ số hằng nhỏ $\gamma$ [@miccianciogoldwasser2002, Chương 3 và 4]. Các thuật toán tốt nhất đã biết cho SVP chính xác, hoặc cho các hệ số $\gamma$ tăng như một lũy thừa của $n$, tốn thời gian $2^{cn}$ với một hằng số $c > 0$, kể cả trên máy tính lượng tử [@peikert2016]. Trong thời gian đa thức, thuật toán LLL của mục sau đạt $\gamma = 2^{(n-1)/2}$. Mật mã học dùng các hệ số nằm giữa hai mức đó, đa thức theo $n$, mà với chúng chưa ai biết cách nào tốt hơn thời gian mũ. Với các hệ số gần $\sqrt n$, các bài toán có lẽ không phải là NP-khó [@miccianciogoldwasser2002]. Vậy độ an toàn của chương này không dựa trên $\mathrm{P} \ne \mathrm{NP}$, mà dựa trên việc hàng chục năm cố gắng vẫn chưa vượt qua được cận mũ.

::: pitfall pit:latw-hard-instances (Khó trên mọi dàn không có nghĩa là khó trên một dàn ngẫu nhiên)
Tính NP-khó và các cận ở trên nói về trường hợp xấu nhất: không có thuật toán nào giải được mọi đầu vào. Một hệ mã cần các đầu vào khó trong trường hợp trung bình, được rút ngẫu nhiên khi sinh khóa. Một số dàn ngẫu nhiên là dễ. Một cơ sở ngẫu nhiên của $\mathbb{Z}^n$ trông phức tạp, nhưng dàn vẫn là $\mathbb{Z}^n$, và các vectơ ngắn nhất của nó là các vectơ chính tắc. Các Mục 10.4 và 10.8 lấp khoảng trống này cho hai họ dàn đặc biệt.
:::

::: check chk:latw-minkowski
1. Tìm $\lambda_1$ và $\lambda_2$ của dàn có cơ sở $(2, 0)$, $(1, 3)$.
2. Cận đĩa @eq:latw-disc có bao giờ đạt được không? Hãy thử dàn sinh bởi $(1, 0)$ và $(\frac12, \frac{\sqrt 3}{2})$.
3. Vì sao $\mathrm{BDD}_d$ đòi hỏi $d < \lambda_1(L)/2$?
:::
