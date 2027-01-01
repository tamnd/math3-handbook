---
title: "Các mặt phẳng nhỏ và các câu hỏi còn mở"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/09-fnpl-small.md
source_hash: "10c215e7"
translator: agent
reviewed_by: ""
---

Với một lũy thừa của số nguyên tố $q$, mặt phẳng $\mathbf{P}^2(\mathbb{F}_q)$ có cấp $q$. Có các mặt phẳng khác có cùng cấp không? Với các cấp $2$, $3$ và $4$, câu trả lời là không, và mục này chứng minh điều đó. Chứng minh dựng mặt phẳng từ một tập nhỏ gồm các điểm và chỉ ra rằng mỗi đường thẳng được xác định duy nhất. Sau đó ta phát biểu những điều đã biết cho các cấp từ $5$ đến $9$, và ta liệt kê một số câu hỏi còn mở.

::: theorem thm:fnpl-small (Các mặt phẳng cấp 2, 3 và 4) {lean="none: this library has not stated it yet"}
Cho $n = 2$, $3$ hoặc $4$. Khi đó mỗi mặt phẳng xạ ảnh cấp $n$ đẳng cấu với $\mathbf{P}^2(\mathbb{F}_n)$.
:::

::: proof
*Cấp 2.* Cho $\Pi$ là một mặt phẳng cấp $2$. Mặt phẳng này có $7$ điểm và $7$ đường thẳng, với $3$ điểm trên mỗi đường thẳng và $3$ đường thẳng đi qua mỗi điểm. Theo các tiên đề, có bốn điểm $A, B, C, D$ không có ba điểm nào cùng nằm trên một đường thẳng. Ba đường thẳng đi qua $A$ là $AB$, $AC$ và $AD$, và điều tương tự đúng cho $B$, $C$ và $D$. Vậy sáu đường thẳng đi qua hai trong bốn điểm đó là tất cả các đường thẳng cắt $\{A, B, C, D\}$. Đặt $E = AB \cap CD$, $F = AC \cap BD$ và $G = AD \cap BC$. Không điểm nào trong ba điểm này là một trong bốn điểm đó. Nếu hai trong ba điểm này bằng nhau, chẳng hạn $E = F$, thì $AB$ và $AC$ có chung hai điểm $A$ và $E$, và điều này sai. Vậy $A, \dots, G$ là cả bảy điểm, và sáu đường thẳng là $ABE$, $CDE$, $ACF$, $BDF$, $ADG$ và $BCG$. Đường thẳng thứ bảy không chứa điểm nào trong $A, B, C, D$, nên đường thẳng đó là $EFG$. Danh sách các đường thẳng này giống nhau với mỗi mặt phẳng cấp $2$, và do đó hai mặt phẳng bất kỳ trong số các mặt phẳng này đẳng cấu với nhau. Một trong các mặt phẳng đó là $\mathbf{P}^2(\mathbb{F}_2)$.

*Cấp 3.* Cho $\Pi$ là một mặt phẳng cấp $3$. Mặt phẳng này có $13$ điểm và $13$ đường thẳng, với $4$ điểm trên mỗi đường thẳng và $4$ đường thẳng đi qua mỗi điểm. Theo các tiên đề, có bốn điểm $A, B, C, D$ không có ba điểm nào cùng nằm trên một đường thẳng. Bốn điểm này là một oval, vì $4 = n + 1$. Sáu cát tuyến là $AB$, $AC$, $AD$, $BC$, $BD$ và $CD$. Cho
$$ E = AB \cap CD , \qquad F = AC \cap BD , \qquad G = AD \cap BC $$
là các *điểm chéo*. Điểm $E$ không phải là $A$, vì $A$ không nằm trên $CD$. Tương tự, không điểm chéo nào nằm trên oval. Hai cát tuyến có một điểm chung trên oval chỉ cắt nhau tại điểm đó. Vậy $E$ không nằm trên cát tuyến nào khác $AB$ và $CD$, và điều tương tự đúng cho $F$ và $G$. Nói riêng, $E$, $F$ và $G$ là ba điểm đôi một khác nhau.

Cát tuyến $AB$ chứa $A$, $B$, $E$ và một điểm nữa, mà ta gọi là $X_{AB}$. Tương tự, mỗi cát tuyến $s$ có một điểm thứ tư $X_s$. Điểm $X_{AB}$ không nằm trên cát tuyến nào khác: $AC$, $AD$, $BC$ và $BD$ cắt $AB$ tại $A$ hoặc $B$, và $CD$ cắt $AB$ tại $E$. Vậy sáu điểm $X_s$ đôi một khác nhau và khác các điểm chéo. Điều này cho $4 + 3 + 6 = 13$ điểm, nên đó là mọi điểm của $\Pi$. Mỗi điểm không nằm trên oval nằm trên một cát tuyến.

Qua $A$ có $4$ đường thẳng: các cát tuyến $AB$, $AC$, $AD$ và tiếp tuyến $t_A$. Các cát tuyến đi qua $A$ chứa $A$, $B$, $C$, $D$, $E$, $F$, $G$, $X_{AB}$, $X_{AC}$ và $X_{AD}$. Tiếp tuyến $t_A$ chứa $A$ và $3$ điểm khác, không điểm nào trong số đó nằm trên một cát tuyến đi qua $A$. Chỉ còn lại $X_{BC}$, $X_{BD}$ và $X_{CD}$. Vậy
$$ t_A = \{ A, X_{BC}, X_{BD}, X_{CD} \} , $$
và tương tự $t_B = \{ B, X_{AC}, X_{AD}, X_{CD} \}$, $t_C = \{ C, X_{AB}, X_{AD}, X_{BD} \}$ và $t_D = \{ D, X_{AB}, X_{AC}, X_{BC} \}$.

Đó là $10$ đường thẳng, và mỗi điểm của oval nằm trên $4$ đường thẳng trong số đó. Vậy $3$ đường thẳng còn lại là các đường thẳng ngoài. Xét đường thẳng $EF$. Đường thẳng này không phải là một cát tuyến, vì các cát tuyến duy nhất đi qua $E$ là $AB$ và $CD$, và $F$ không nằm trên đường thẳng nào trong hai đường thẳng đó. Đường thẳng này không phải là một tiếp tuyến, vì các tiếp tuyến không chứa điểm chéo nào. Vậy $EF$ là một đường thẳng ngoài. Một đường thẳng ngoài cắt mỗi cát tuyến trong sáu cát tuyến tại một điểm. Điểm $E$ nằm trên hai cát tuyến và $F$ nằm trên hai cát tuyến khác. Giả sử $G \in EF$. Khi đó $G$ là điểm của $EF$ trên $AD$ và trên $BC$, nên điểm thứ tư của $EF$ không nằm trên cát tuyến nào. Điều này không thể xảy ra. Vậy $EF$ cắt $AD$ tại $X_{AD}$ và cắt $BC$ tại $X_{BC}$, và
$$ EF = \{ E, F, X_{AD}, X_{BC} \} , \quad EG = \{ E, G, X_{AC}, X_{BD} \} , \quad FG = \{ F, G, X_{AB}, X_{CD} \} . $$
Hai đẳng thức cuối được suy ra theo cùng cách. $13$ đường thẳng này là tất cả các đường thẳng của $\Pi$.

Vậy tên của các điểm xác định mọi đường thẳng. Cho $\Pi'$ là một mặt phẳng thứ hai cấp $3$, với một oval $A', B', C', D'$ và các tên đến từ oval đó. Ánh xạ biến mỗi điểm thành điểm của $\Pi'$ có cùng tên biến các đường thẳng thành các đường thẳng. Vậy $\Pi'$ đẳng cấu với $\Pi$, và $\mathbf{P}^2(\mathbb{F}_3)$ là một trong các mặt phẳng này.

*Cấp 4.* Cho $\Pi$ là một mặt phẳng cấp $4$, với $21$ điểm và $5$ điểm trên mỗi đường thẳng. Trước hết ta tìm một siêu oval. Lấy bốn điểm $A, B, C, D$ không có ba điểm nào cùng nằm trên một đường thẳng. Như với cấp $3$, một điểm nằm trên hai trong sáu cát tuyến là một trong các điểm $A, B, C, D$ hoặc một trong ba điểm chéo. Mỗi cát tuyến có $3$ điểm nằm ngoài $\{A, B, C, D\}$. Vậy hợp của các cát tuyến có $4 + 6 \cdot 3 - 3 = 19$ điểm. Cho $P$ là một trong $21 - 19 = 2$ điểm còn lại. Khi đó $\{A, B, C, D, P\}$ là một $5$-cung, và đây là một oval vì $5 = n + 1$. Cấp $4$ là số chẵn, nên theo phần 1 của @thm:fnpl-nucleus, oval này và hạch của nó tạo thành một siêu oval $H$ có $6$ điểm.

Theo phần 2 của @prop:fnpl-arc-bound, mỗi đường thẳng là một cát tuyến hoặc một đường thẳng ngoài của $H$. Có $\binom{6}{2} = 15$ cát tuyến, nên có $21 - 15 = 6$ đường thẳng ngoài. Có $21 - 6 = 15$ điểm nằm ngoài $H$. Cho $X$ là một điểm như vậy. Mỗi đường thẳng trong $5$ đường thẳng đi qua $X$ cắt $H$ tại $0$ hoặc $2$ điểm, và các đường thẳng đó cùng nhau cắt $H$ tại cả $6$ điểm. Vậy có đúng $3$ đường thẳng đi qua $X$ là cát tuyến. Các cặp điểm của chúng chia $H$ thành ba cặp. Một cách chia như vậy là một *cặp ghép* $m(X)$ của $H$.

Tập $H$ có $5 \cdot 3 \cdot 1 = 15$ cặp ghép: điểm thứ nhất có $5$ điểm để ghép cặp, điểm tự do tiếp theo có $3$, và hai điểm cuối cùng tạo thành cặp cuối cùng. Ánh xạ $X \mapsto m(X)$ là đơn ánh. Thật vậy, cho $\{a, b\}$ và $\{c, d\}$ là hai cặp của $m(X) = m(Y)$. Khi đó $X$ và $Y$ đều nằm trên $ab$ và trên $cd$, nên $X = Y = ab \cap cd$. Với $15$ điểm và $15$ cặp ghép, ánh xạ này là một song ánh. Từ bây giờ ta gọi các điểm nằm ngoài $H$ theo các cặp ghép của chúng.

*Các cát tuyến được xác định duy nhất.* Cho $a \ne b$ thuộc $H$. Cát tuyến $ab$ có $3$ điểm nằm ngoài $H$, và với mỗi điểm trong số đó, cặp $\{a, b\}$ thuộc cặp ghép của điểm đó. Có đúng $3$ cặp ghép chứa $\{a, b\}$, mỗi cặp ghép ứng với một cặp ghép của bốn điểm còn lại. Vậy
$$ ab = \{ a, b \} \cup \{ M : M \text{ là một cặp ghép sao cho } \{a, b\} \in M \} . $$

*Các đường thẳng ngoài được xác định duy nhất.* Cho $\ell$ là một đường thẳng ngoài. Hai điểm $X \ne Y$ của $\ell$ có các cặp ghép không có cặp chung nào, vì một cặp chung $\{a, b\}$ buộc $X$ và $Y$ nằm trên $ab$, và khi đó $\ell = ab$. Vậy $5$ điểm của $\ell$ cho $5$ cặp ghép không có cặp chung nào. Các cặp ghép đó cùng nhau chứa $5 \cdot 3 = 15$ cặp, nên mỗi cặp trong $15$ cặp của $H$ thuộc đúng một cặp ghép trong số đó. Một tập gồm $5$ cặp ghép có tính chất này là một *phân tích* của $H$. Hai đường thẳng ngoài khác nhau có chung nhiều nhất một điểm, nên chúng cho các phân tích khác nhau.

Ta đếm các phân tích. Viết $H = \{1, \dots, 6\}$ và đặt $M = \{12, 34, 56\}$, trong đó $12$ nghĩa là cặp $\{1, 2\}$. Một cặp ghép không có cặp nào của $M$ nối mỗi cặp trong ba cặp của $M$ với hai cặp kia. Các cặp ghép chứa $13$ là $\{13, 25, 46\}$ và $\{13, 26, 45\}$. Lấy cặp ghép thứ nhất. Cặp ghép chứa $14$ phải tránh $25$ và $46$, nên cặp ghép đó là $\{14, 26, 35\}$. Khi đó cặp ghép chứa $15$ là $\{15, 24, 36\}$, và cặp ghép cuối cùng là $\{16, 23, 45\}$. Mỗi bước có một lựa chọn. Lựa chọn thứ hai cho $13$ cho tương tự $\{13, 26, 45\}$, $\{14, 25, 36\}$, $\{15, 23, 46\}$ và $\{16, 24, 35\}$. Vậy có đúng $2$ phân tích chứa $M$. Theo tính đối xứng, điều tương tự đúng cho mỗi cặp ghép trong $15$ cặp ghép. Mỗi phân tích có $5$ cặp ghép, nên có $15 \cdot 2 / 5 = 6$ phân tích. $6$ đường thẳng ngoài cho $6$ phân tích khác nhau, nên mỗi phân tích là một đường thẳng ngoài.

Vậy các điểm là $6$ điểm của $H$ và $15$ cặp ghép của $H$, và các đường thẳng là $15$ cát tuyến và $6$ phân tích, như trên. Một song ánh giữa các siêu oval của hai mặt phẳng cấp $4$ mở rộng thành một đẳng cấu của hai mặt phẳng đó. Vì $\mathbf{P}^2(\mathbb{F}_4)$ là một mặt phẳng cấp $4$, mỗi mặt phẳng cấp $4$ đẳng cấu với $\mathbf{P}^2(\mathbb{F}_4)$.
:::

@fig:fnpl-small cho thấy mặt phẳng cấp $4$ với các tên này.

::: figure fig:fnpl-small {fig=g25-fnpl-small width=0.9}
Mặt phẳng cấp $4$ được dựng từ một siêu oval $H = \{1, \dots, 6\}$. Một cặp ghép được viết bằng ba cặp của nó, nên $12\,34\,56$ là $\{12, 34, 56\}$. Trong (a), cát tuyến $12$ chứa các điểm $1$ và $2$ và ba cặp ghép chứa cặp $12$. Trong (b), hai phân tích chứa cặp ghép $\{12, 34, 56\}$. Mỗi phân tích là một đường thẳng ngoài, một đường thẳng có năm điểm nằm ngoài $H$.
:::

Với $\mathbf{P}^2(\mathbb{F}_4)$, chương trình tìm được $168$ siêu oval, như trong @ex:fnpl-conic-four. Chứng minh có thể bắt đầu từ mỗi siêu oval trong số đó.

## Những điều đã biết cho các cấp từ 5 đến 9

Các sự kiện sau chỉ được phát biểu ở đây, không chứng minh. Chúng nằm trong Mục 6 của các bài giảng của Moorhouse, trong văn bản và trong Bảng 6.6 [@moorhouse2007].

- Chỉ phát biểu. Với mỗi cấp $5$, $7$ và $8$, có đúng một mặt phẳng, sai khác một đẳng cấu, là $\mathbf{P}^2(\mathbb{F}_n)$.
- Chỉ phát biểu. Có đúng bốn mặt phẳng cấp $9$, sai khác một đẳng cấu. Đó là $\mathbf{P}^2(\mathbb{F}_9)$, mặt phẳng Hughes, mặt phẳng Hall và đối ngẫu của mặt phẳng Hall. Việc phân loại các mặt phẳng cấp $9$ là của Lam, Kolesova và Thiel, và việc phân loại này dùng một cuộc tìm kiếm bằng máy tính.

Cùng văn bản đó nói rằng các chứng minh cho các cấp nhỏ hơn $9$ đã được biết từ lâu [@moorhouse2007]. Chương 6 dựng các mặt phẳng cấp $9$ không phải là Desargues.

Cũng có một định lý về các mặt phẳng có nhiều phép cộng tuyến. Moorhouse gọi định lý này là định lý Ostrom-Dembowski-Wagner [@moorhouse2007, Section 11].

::: theorem thm:fnpl-ostrom-wagner (Ostrom và Wagner) {lean="none: this library has not stated it yet"}
Cho $\Pi$ là một mặt phẳng xạ ảnh hữu hạn có một nhóm các phép cộng tuyến tác động $2$-bắc cầu trên các điểm. Khi đó $\Pi$ đẳng cấu với $\mathbf{P}^2(\mathbb{F}_q)$ với một lũy thừa của số nguyên tố $q$ nào đó.
:::

Định lý này chỉ được phát biểu ở đây, không chứng minh. Phát biểu này là phát biểu trong Mục 11 của [@moorhouse2007], trong đó "cổ điển" nghĩa là đẳng cấu với $\mathbf{P}^2(\mathbb{F}_q)$. Không chứng minh nào trong sách này dùng định lý này.

## Các câu hỏi còn mở

Các câu hỏi dưới đây còn mở tính đến ngày 2026-12-31. Ta đã kiểm tra từng câu hỏi trong các nguồn vào ngày đó.

1. Cấp của mỗi mặt phẳng xạ ảnh hữu hạn có phải là một lũy thừa của số nguyên tố không? Mỗi mặt phẳng hữu hạn đã biết có cấp là một lũy thừa của số nguyên tố, kể cả các mặt phẳng đã biết không phải là Desargues [@alexeevmixon2025, Section 4]. Moorhouse gọi đây là bài toán mở quan trọng nhất trong hình học hữu hạn [@moorhouse2007, Section 6].
2. Mỗi mặt phẳng xạ ảnh có cấp là số nguyên tố $p$ có đẳng cấu với $\mathbf{P}^2(\mathbb{F}_p)$ không? Moorhouse nói rằng đây rất có thể là bài toán mở quan trọng thứ hai trong hình học hữu hạn [@moorhouse2007, Section 6].
3. Có một mặt phẳng cấp $12$ không? Đây là cấp nhỏ nhất mà câu trả lời chưa được biết [@alexeevmixon2025, Section 4]. Theo @exr:fnpl-cyclic-twelve, không tồn tại mặt phẳng cyclic nào cấp $12$.
4. Có phải mỗi mặt phẳng cyclic đều có cấp là một lũy thừa của số nguyên tố không? Theo bài báo [@alexeevmixon2025, Section 4], giả thuyết lũy thừa của số nguyên tố này đã được kiểm tra với mọi cấp đến ít nhất hai tỷ, với một nguồn mà bài báo đó trích dẫn.
5. Mỗi mặt phẳng cyclic hữu hạn có phải là Desargues không? Đây là Giả thuyết 14 của [@alexeevmixon2025]. Hall viết rằng điều này rất có khả năng đúng, trong một nhận xét mà cùng bài báo đó trích dẫn.

::: check chk:fnpl-small
1. Trong chứng minh cho cấp $3$, những điểm nào nằm trên đường thẳng $EG$, và tại sao đường thẳng này là một đường thẳng ngoài?
2. Trong mặt phẳng cấp $4$ được dựng từ $H = \{1, \dots, 6\}$, đường thẳng nào nối các cặp ghép $\{12, 34, 56\}$ và $\{12, 35, 46\}$?
3. Có bao nhiêu điểm nằm ngoài một siêu oval của một mặt phẳng cấp $4$ nằm trên một đường thẳng ngoài cho trước, và có bao nhiêu đường thẳng ngoài đi qua một điểm nằm ngoài $H$?
:::
