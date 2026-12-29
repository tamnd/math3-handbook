---
title: Phương pháp vét cạn
source: content/F12-history-of-mathematics/03-greek-mathematics/07-eucl-exhaustion.md
source_hash: "9e1d4df7"
translator: agent
reviewed_by: ""
---

Quyển XII của bộ Elements so sánh các hình cong, và công cụ đầu tiên của nó đến từ Quyển X. Elements X.1 cho phép một nhà hình học làm một phần còn lại nhỏ hơn mọi đại lượng cho trước, mà không bao giờ đạt tới không. Với nó, XII.2 chứng minh rằng các hình tròn tỉ lệ với nhau như các hình vuông trên các đường kính của chúng. Phương pháp của chứng minh là chủ đề của mục này.

## Elements X.1

Trong bản dịch của Heath, X.1 viết [@heath1908, vol. III, p. 14]:

> “Cho hai đại lượng không bằng nhau, nếu từ đại lượng lớn hơn ta bớt đi một đại lượng lớn hơn một nửa của nó, và từ phần còn lại ta bớt đi một đại lượng lớn hơn một nửa của nó, và nếu quá trình này được lặp lại liên tục, thì sẽ còn lại một đại lượng nào đó nhỏ hơn đại lượng nhỏ hơn đã cho.”

Lấy đi nhiều hơn một nửa thì còn lại ít hơn một nửa. Vậy các phần còn lại $a_0, a_1, a_2, \ldots$ thỏa mãn $2a_{k+1} < a_k$. Chứng minh của Euclid lấy một bội của đại lượng nhỏ hơn vượt quá đại lượng lớn hơn. Đây là Định nghĩa 4 của Quyển V, tiên đề Archimedes của G2.

::: lemma lem:eucl-x1 (Elements X.1) {lean="none: for real numbers this is a short consequence of exists_nat_gt in Mathlib, and magnitudes are no Mathlib structure"}
Cho $e$ và $a_0, a_1, a_2, \ldots$ là các đại lượng cùng một loại thỏa mãn tiên đề Archimedes, với $2a_{k+1} < a_k$ cho mọi $k$. Khi đó $a_n < e$ với một $n$ nào đó.
:::

::: proof
Từ $2a_{k+1} < a_k$ ta được $2^{k+1} a_{k+1} < 2^k a_k$ cho mọi $k$. Bằng quy nạp, $2^n a_n \le a_0$ cho mọi $n$. Theo tiên đề Archimedes, có một số nguyên $n \ge 1$ với $ne > a_0$. Vì $2^n > n$, ta được
$$ 2^n e > ne > a_0 \ge 2^n a_n. $$
Vậy $2^n e > 2^n a_n$, và do đó $e > a_n$.
:::

Sau chứng minh, văn bản của X.1 nói thêm rằng định lý có thể được chứng minh theo cùng cách nếu lấy đi các nửa (p. 15). @exr:eucl-halves yêu cầu bạn kiểm tra điều này.

## Các hình tròn và các hình vuông trên đường kính của chúng

Elements XII.2 phát biểu: “Các hình tròn tỉ lệ với nhau như các hình vuông trên các đường kính” [@heath1908, vol. III, p. 371]. Chứng minh của nó dùng một bổ đề, XII.1: các đa giác đồng dạng nội tiếp trong các hình tròn tỉ lệ với nhau như các hình vuông trên các đường kính. Ta phát biểu cả hai ở dạng hiện đại. Với một hình tròn bán kính $r$, gọi $C(r)$ là diện tích của nó, và gọi $P_k(r)$ là diện tích của đa giác đều nội tiếp có $2^{k+1}$ cạnh. Vậy $P_1(r)$ thuộc về hình vuông, $P_2(r)$ thuộc về hình bát giác, và cứ thế. Chứng minh dùng ba sự kiện về các diện tích này.

1. Một đa giác nội tiếp trong một hình tròn có diện tích nhỏ hơn hình tròn, nên $P_k(r) < C(r)$.
2. Các đa giác đều có cùng số cạnh thì đồng dạng, và $P_k(r) = r^2 P_k(1)$. Đây là XII.1.
3. Hình vuông nội tiếp lớn hơn một nửa hình tròn, và mỗi lần nhân đôi số cạnh lại lấy đi nhiều hơn một nửa phần còn lại. Vậy $C(r) - P_1(r) < C(r)/2$ và $C(r) - P_{k+1}(r) < (C(r) - P_k(r))/2$.

Euclid chứng minh sự kiện thứ ba trên hình vẽ (pp. 371-372). Hình vuông nội tiếp bằng một nửa hình vuông ngoại tiếp, và hình vuông ngoại tiếp lớn hơn hình tròn. Với một lần nhân đôi, lấy một cạnh $AB$ của đa giác và trung điểm $M$ của cung của nó. Tam giác $AMB$ bằng một nửa hình chữ nhật dựng trên $AB$ có cạnh đối diện tiếp xúc với đường tròn tại $M$. Hình chữ nhật đó chứa hình viên phân trên $AB$, nên tam giác lớn hơn một nửa hình viên phân. Đa giác mới thêm vào tất cả các tam giác này. @fig:eucl-exhaustion cho thấy ba đa giác đầu tiên.

::: figure fig:eucl-exhaustion {fig=f12-eucl-exhaustion width=0.9}
Hình vuông, hình bát giác và hình 16 cạnh nội tiếp trong một hình tròn bán kính 1. Các phần của hình tròn nằm ngoài mỗi đa giác để trắng. Mỗi lần nhân đôi số cạnh lấy đi nhiều hơn một nửa các phần đó.
:::

::: theorem thm:eucl-xii2 (Elements XII.2) {lean="none: the statement is about ratios of areas in Euclid's sense, and the modern disc area is Complex.volume_ball in Mathlib"}
Cho $C$ và $P_k$ thỏa mãn ba sự kiện ở trên. Khi đó với mọi bán kính $r, s > 0$,
$$ \frac{C(r)}{C(s)} = \frac{r^2}{s^2}. $$ {#eq:eucl-xii2}
:::

::: proof
Theo sự kiện 3 và @lem:eucl-x1, với mỗi $r$ và mỗi $e > 0$ có một $k$ với $C(r) - P_k(r) < e$. Đặt $q = r^2/s^2$, để $P_k(r) = q P_k(s)$ với mọi $k$ theo sự kiện 2.

Giả sử $C(r) < q\, C(s)$, và đặt $S = C(r)/q$, nên $S < C(s)$. Chọn $k$ với $C(s) - P_k(s) < C(s) - S$. Khi đó $P_k(s) > S$, và do đó $P_k(r) = q P_k(s) > qS = C(r)$. Điều này mâu thuẫn với sự kiện 1.

Giả sử $C(r) > q\, C(s)$. Khi đó $C(s) < C(r)/q = (s^2/r^2)\, C(r)$. Đây là trường hợp thứ nhất với $r$ và $s$ đổi chỗ cho nhau, nên nó cũng không thể xảy ra. Vậy $C(r) = q\, C(s)$, đó là @eq:eucl-xii2.
:::

Heath gọi kiểu chứng minh này là **phương pháp vét cạn**, và ông coi nó là đặc điểm chính của Quyển XII [@heath1908, vol. III, p. 365]. Phương pháp này khác với chứng minh vét cạn của F1, tức là chứng minh bằng cách xét hết mọi trường hợp. Các đa giác nội tiếp vét cạn hình tròn: X.1 làm cho phần còn lại nhỏ hơn mọi diện tích cho trước, và hai mâu thuẫn loại bỏ “nhỏ hơn” và “lớn hơn”. Heath nói thêm rằng việc phát hiện ra phương pháp này được gán cho Eudoxus, chủ yếu dựa trên bằng chứng của Archimedes.

Chứng minh của Euclid có cùng hai trường hợp. Trong trường hợp thứ nhất, ông giả sử có một diện tích $S$ sao cho hình vuông trên đường kính này so với hình vuông trên đường kính kia như hình tròn thứ nhất so với $S$. Heath chỉ ra rằng điều này giả định một đại lượng tỉ lệ thứ tư của ba diện tích. Ông thuật lại quan điểm của Simson rằng chỉ cần một diện tích như thế có thể tồn tại là đủ, dù không phép dựng nào cho ra nó. Sau đó Euclid đưa trường hợp thứ hai về trường hợp thứ nhất, như ta đã làm (p. 375).

::: example ex:eucl-polygons (Các đa giác với bán kính 1)
Đa giác đều có $n$ cạnh trong một hình tròn bán kính 1 có diện tích $(n/2) \sin(2\pi/n)$. Vậy $P_1(1) = 2$, $P_2(1) = 2\sqrt 2 \approx 2.828427$ và $P_3(1) = 4\sqrt{2 - \sqrt 2} \approx 3.061467$. Với giá trị hiện đại $C(1) = \pi \approx 3.141593$, các phần còn lại xấp xỉ $1.141593$, $0.313166$ và $0.080125$. Mỗi phần nhỏ hơn một nửa phần trước nó. Chương trình trong examples/F12/anthyphairesis tính các diện tích này và kiểm tra quy tắc nhiều hơn một nửa.
:::

## Phát biểu lại làm mất gì

Định lý so sánh hai số thực $C(r)/C(s)$ và $r^2/s^2$. XII.2 so sánh hai tỉ số theo nghĩa của Quyển V, một tỉ số của các hình tròn và một tỉ số của các hình vuông. Euclid không bao giờ cho một hình tròn một diện tích là một số, và ông không bao giờ đặt tên cho hằng số $\pi$. Các sự kiện 1 tới 3 là các phát biểu về diện tích mà Euclid lấy từ hình vẽ. Một chứng minh hiện đại phải định nghĩa diện tích của một hình tròn trước, chẳng hạn bằng tích phân, rồi chứng minh ba sự kiện đó.

Chứng minh cho một phương pháp, không cho một giá trị. Nó cho thấy rằng hình tròn so với hình vuông trên đường kính của nó luôn theo một tỉ số, nhưng nó không nói tỉ số đó là gì. Chương 4 theo dõi Archimedes, người đã dùng cùng phương pháp này với các đa giác nội tiếp và ngoại tiếp để chặn tỉ số này.

::: check chk:eucl-exhaustion

1. Trong @lem:eucl-x1, lấy $a_0 = 1$, $a_{k+1} = a_k/3$ và $e = 1/100$. Tìm $n$ nhỏ nhất với $a_n < e$, và $n$ mà chứng minh cho.
2. Vì sao sự kiện 2 đúng với hình vuông, với $P_1(r) = 2r^2$?
3. Trong chứng minh của @thm:eucl-xii2, sự kiện 1 được dùng ở đâu?
:::
