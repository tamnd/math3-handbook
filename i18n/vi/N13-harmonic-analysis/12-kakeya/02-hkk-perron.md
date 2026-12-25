---
title: "Cây Perron"
source: content/N13-harmonic-analysis/12-kakeya/02-hkk-perron.md
source_hash: "adf58d28"
translator: agent
reviewed_by: ""
---

## Một bước

Lấy một tam giác có đáy nằm ngang độ dài $2b$ và chia nó bằng đường trung tuyến kẻ từ đỉnh đối diện. Hai nửa có đáy độ dài $b$. Ta trượt nửa bên phải sang trái một đoạn $2(1 - \alpha) b$, trong đó $\frac12 \le \alpha < 1$. Phần bên trái của @fig:hkk-step cho thấy kết quả.

::: figure fig:hkk-step {fig=n13-hkk-step width=0.95}
Trái: một bước với $\alpha = \frac34$. Hợp của hai nửa gồm lõi (phần đậm), là tam giác ban đầu thu nhỏ theo tỉ số $\frac34$, và hai tai. Phải: cây với $k = 3$, và hình phản xạ của mỗi tam giác mỏng qua đỉnh của chính nó. Phía dưới các đỉnh, các tam giác chồng lên nhau, còn phía trên các đỉnh, các hình phản xạ rời nhau.
:::

::: lemma lem:hkk-step (Một bước của cây) {lean="none: new; Mathlib has no such construction"}
Cho $T$ là tam giác ban đầu. Hợp của nửa bên trái và nửa bên phải đã dời gồm một *lõi* (heart) và hai *tai* (ear). Lõi là một tam giác đồng dạng với $T$ theo tỉ số $\alpha$, và hai tai có tổng diện tích $2(1 - \alpha)^2 \, |T|$. Đáy của lõi là hợp của hai đáy. Vậy hợp này có diện tích
$$ \big( \alpha^2 + 2(1 - \alpha)^2 \big) \, |T| . $$ {#eq:hkk-step}
:::

::: proof
Xét một ánh xạ tuyến tính biến các đường nằm ngang thành các đường nằm ngang. Nó nhân mọi diện tích với cùng một thừa số, và nó bảo toàn tỉ số các độ dài trên các đường này. Vậy ta có thể lấy chiều cao bằng $1$. Cho $T$ có các đỉnh $(0, 0)$, $(2b, 0)$ và $(a, 1)$. Ta tính độ dài của hợp trên đường thẳng ở độ cao $y$. Mỗi nửa cho một khoảng độ dài $\ell = b(1 - y)$. Lúc đầu khoảng bên phải bắt đầu ở chỗ khoảng bên trái kết thúc. Sau khi trượt, điểm đầu của nó nằm về bên phải điểm đầu của khoảng bên trái một đoạn $\ell - s$, với $s = 2(1 - \alpha) b$.

- Với $0 \le y \le 2\alpha - 1$ ta có $\ell \ge s$. Hợp là một khoảng độ dài $2\ell - s$.
- Với $2\alpha - 1 \le y \le \alpha$ ta có $\frac s2 \le \ell \le s$. Hai khoảng vẫn gặp nhau, nhưng khoảng bên phải bắt đầu trước. Hợp là một khoảng độ dài $s$.
- Với $\alpha \le y \le 1$ hai khoảng không có điểm trong chung. Tổng độ dài là $2\ell$.

Lõi được giới hạn bởi đáy, cạnh trái của nửa bên trái và cạnh phải đã dời của nửa bên phải. Trên đường thẳng ở độ cao $y \le \alpha$ nó có độ dài $2\ell - s = 2b(\alpha - y)$, nên nó là một tam giác có đáy $2\alpha b$ và chiều cao $\alpha$, đồng dạng với $T$. Nó là một phần của hợp. Phần còn lại của hợp có độ dài $s - (2\ell - s) = 2b(y - 2\alpha + 1)$ với $2\alpha - 1 \le y \le \alpha$ và $2b(1 - y)$ với $\alpha \le y \le 1$. Cả hai hàm có giá trị lớn nhất $2b(1 - \alpha)$ tại $y = \alpha$. Vậy phần còn lại có diện tích $2b(1 - \alpha)^2 = 2(1 - \alpha)^2 |T|$, vì $|T| = b$.
:::

Với $\alpha = \frac23$ diện tích là nhỏ nhất, cụ thể là $\frac23 |T|$. Một bước không thể làm tốt hơn. Nhưng lõi lại là một tam giác, nên ta có thể tiếp tục với các lõi.

## Nhiều bước

::: theorem thm:hkk-perron (Cây Perron) {lean="none: new; Mathlib has no such construction"}
Cho $T$ là một tam giác, $k \ge 1$ và $\frac12 < \alpha < 1$. Chia đáy của $T$ thành $2^k$ phần bằng nhau, và nối các điểm chia với đỉnh đối diện. Khi đó $2^k$ tam giác mỏng có các bản tịnh tiến $T_1, \dots, T_{2^k}$ với các đáy nằm trong đáy của $T$ và
$$ \Big| \bigcup_{j=1}^{2^k} T_j \Big| \le \big( \alpha^{2k} + 2(1 - \alpha) \big) \, |T| . $$ {#eq:hkk-perron}
:::

Hợp này là một **cây Perron**. Ở bước $i$ ta ghép từng cặp nhóm kề nhau, và được các nhóm gồm $2^i$ tam giác mỏng. Các lõi của hai nhóm kề nhau là hai nửa của một tam giác, nên bổ đề áp dụng được cho chúng.

::: proof
Cho $T_m^{(i)}$, $m = 1, \dots, 2^{k-i}$, là các tam giác dựng trên các phần của đáy của $T$ khi ta chia đáy thành $2^{k-i}$ phần bằng nhau. Mỗi tam giác này là hợp của $2^i$ tam giác mỏng. Ta chứng minh bằng quy nạp theo $i$ khẳng định sau. Có thể tịnh tiến các tam giác mỏng của $T_m^{(i)}$ sao cho hợp của chúng chứa một bản tịnh tiến $H_m^{(i)}$ của $\alpha^i \, T_m^{(i)}$. Mọi đáy của chúng nằm trong đáy của lõi này, và đầu trái của đáy này là đầu trái của đáy của $T_m^{(i)}$. Tổng diện tích ở ngoài các lõi $H_1^{(i)}, H_2^{(i)}, \dots$ không quá
$$ \sum_{l=0}^{i-1} 2(1 - \alpha)^2 \, \alpha^{2l} \, |T| . $$ {#eq:hkk-ears}
Với $i = 0$ các lõi là các tam giác mỏng, và không có gì ở ngoài.

*Bước từ $i$ đến $i + 1$.* Cho $m$ lẻ. Các tam giác $T_m^{(i)}$ và $T_{m+1}^{(i)}$ là hai nửa của một tam giác $T' = T_{(m+1)/2}^{(i+1)}$. Vậy $\alpha^i T_m^{(i)}$ và $\alpha^i T_{m+1}^{(i)}$ là hai nửa của $\alpha^i T'$, sai khác các phép tịnh tiến. Ta để yên nhóm của $T_m^{(i)}$ và dời nhóm của $T_{m+1}^{(i)}$ sang trái, cho đến khi lõi của nó ở đúng chỗ mà @lem:hkk-step dành cho nửa bên phải đã dời. Khi đó hợp của hai lõi chứa một lõi mới, là một bản tịnh tiến của $\alpha \cdot \alpha^i T'$. Đáy của nó là hợp của hai đáy cũ, và đầu trái của nó không di chuyển. Các tai có diện tích $2(1 - \alpha)^2 \alpha^{2i} |T'|$. Tổng các diện tích này trên mọi cặp là $2(1 - \alpha)^2 \alpha^{2i} |T|$. Các phần ở ngoài các lõi cũ chỉ bị dời đi, nên diện tích của chúng không tăng. Điều này chứng minh @eq:hkk-ears cho $i + 1$.

*Kết thúc.* Với $i = k$ có một lõi, với diện tích $\alpha^{2k} |T|$. Vì $\sum_l \alpha^{2l} \le \frac{1}{1 - \alpha^2}$, phần còn lại có diện tích không quá
$$ \frac{2(1 - \alpha)^2}{1 - \alpha^2} \, |T| = \frac{2(1 - \alpha)}{1 + \alpha} \, |T| \le 2(1 - \alpha) \, |T| . $$
:::

Chứng minh cho cận nhỏ hơn $\alpha^{2k} + \frac{2(1 - \alpha)}{1 + \alpha}$, nhưng dạng đơn giản cho thấy cách chọn $\alpha$. Ta muốn $\alpha$ gần $1$ và $\alpha^{2k}$ nhỏ. Với $\alpha = 1 - \frac{\log k}{k}$ ta có $\alpha^{2k} \le e^{-2\log k} = k^{-2}$. Vậy cận không quá $k^{-2} + \frac{2\log k}{k}$, và số này tiến tới $0$. Cây có $2^k$ phương của các tam giác mỏng, và có diện tích nhỏ tùy ý (@fig:hkk-tree).

::: figure fig:hkk-tree {fig=n13-hkk-tree width=0.95}
Các cây với $k = 2$, $4$ và $6$ dựng từ một tam giác đều, với tỉ số $\alpha_k = k^{-1/(2k-1)}$ của @ex:hkk-bound. Diện tích của chúng là $0.534$, $0.360$ và $0.280$ lần diện tích của tam giác.
:::

::: example ex:hkk-bound (Cận và diện tích)
Cận @eq:hkk-perron nhỏ nhất với $\alpha_k = k^{-1/(2k-1)}$ (@exr:hkk-best-ratio). Bảng ghi tỉ số này, cận đó và cận nhỏ hơn trong chứng minh. Với $k \le 10$ bảng còn ghi diện tích chính xác của cây, được tính như trong Mục 12.9. Mọi diện tích là bội của $|T|$.

| $k$ | $\alpha_k$ | cận @eq:hkk-perron | cận trong chứng minh | diện tích |
| --- | --- | --- | --- | --- |
| $5$ | $0.8363$ | $0.495$ | $0.346$ | $0.314$ |
| $10$ | $0.8859$ | $0.317$ | $0.210$ | $0.198$ |
| $20$ | $0.9261$ | $0.194$ | $0.123$ | |
| $50$ | $0.9613$ | $0.0967$ | $0.0587$ | |
| $100$ | $0.9771$ | $0.0555$ | $0.0329$ | |
| $1000$ | $0.9966$ | $0.0079$ | $0.0045$ | |

Các số giảm chậm. Một cây với $k = 1000$ sẽ cần $2^{1000}$ tam giác. Nếu mỗi bước có một tỉ số khác nhau thì cận trở thành $\frac{2}{k+2}$ (@exr:hkk-best-ratio). Trong Mục 12.5 ta thấy rằng không có cách trượt các tam giác nào cho diện tích nhỏ hơn $\frac ck$.
:::

## Phía trên các đỉnh

Phía dưới các đỉnh, các tam giác mỏng chồng lên nhau rất nhiều. Các phần kéo dài của chúng qua khỏi các đỉnh thì sao? Các phép trượt cho một thứ tự rõ ràng.

::: lemma lem:hkk-reach (Các hình phản xạ rời nhau) {lean="none: new; Mathlib has no such construction"}
Cho $T_1, \dots, T_{2^k}$ là các tam giác mà chứng minh của @thm:hkk-perron dựng nên, đánh số từ trái sang phải như trong $T$. Các bước có thể có các tỉ số khác nhau, miễn là mọi tỉ số thuộc $[\frac12, 1)$. Cho $R_j$ là hình phản xạ của $T_j$ qua đỉnh $V_j$ của $T_j$ đối diện với đáy. Khi đó $R_1, \dots, R_{2^k}$ đôi một rời nhau.
:::

::: proof
Cho đáy nằm ngang, cho chiều cao là $1$, và cho $V = (a, 1)$ là đỉnh của $T$. Cho $V_j = V + (t_j, 0)$. Ta chứng minh rằng $t_{i} > t_{j}$ với $i < j$.

*Thứ tự của các phép tịnh tiến.* Ta chứng minh bằng quy nạp theo các bước rằng trong mỗi nhóm các độ dời giảm ngặt từ trái sang phải. Lúc đầu mỗi nhóm có một tam giác. Giả sử trước một bước các nhóm đứng trên các phần của đáy có độ dài $L$, và các lõi của chúng có đáy độ dài $\beta$. Lõi của một nhóm bắt đầu ở đầu trái của phần đáy của nhóm, và nó kết thúc ở chỗ đáy của tam giác cuối cùng kết thúc. Vậy trong mỗi nhóm tam giác đầu tiên không di chuyển, và tam giác cuối cùng đã dời sang trái một đoạn $L - \beta$. Theo giả thiết quy nạp, mọi độ dời trong một nhóm thuộc $[-(L - \beta), 0]$. Nếu bước này có tỉ số $\alpha$, nó dời nhóm bên phải sang trái một đoạn $(L - \beta) + 2(1 - \alpha)\beta$, lớn hơn $L - \beta$. Vậy bây giờ mọi độ dời của nhóm bên phải nhỏ hơn $-(L - \beta)$, còn các độ dời của nhóm bên trái thì không. Do đó các độ dời giảm ngặt trong nhóm mới. Cuối cùng chỉ còn một nhóm.

*Các khoảng.* Cho $x_0 < x_1 < \dots$ là các điểm chia của đáy, nên $T_j$ có đáy $[x_{j-1}, x_j] + t_j$. Ở độ cao $1 + y$ với $0 \le y \le 1$, tập $R_j$ là khoảng
$$ \big[ \, a + t_j + y (a - x_j) , \ a + t_j + y (a - x_{j-1}) \, \big] . $$
Cho $i < j$. Khi đó $x_i \le x_{j-1}$ và $t_j < t_i$. Vậy đầu phải của khoảng của $R_j$ nhỏ hơn $a + t_i + y(a - x_i)$, là đầu trái của khoảng của $R_i$.
:::

Vậy $2^k$ tập $R_j$ cùng nhau có toàn bộ diện tích $|T|$, trong khi các $T_j$ nằm trong một tập nhỏ. Ta sẽ dùng sự tương phản này hai lần: cho các trung bình trên các hình chữ nhật, và cho hình tròn khi xem nó như một nhân tử.

::: check chk:hkk-perron
1. Hãy tính diện tích @eq:hkk-step với $\alpha = \frac12$, $\frac23$ và $\frac34$.
2. Vì sao các lõi của hai nhóm kề nhau phải có cùng chiều cao?
3. Các đỉnh $V_1, \dots, V_{2^k}$ nằm theo thứ tự nào trên đường thẳng của chúng?
4. Cho các $T_j$ là các tam giác mỏng chưa trượt. Các tập $R_j$ có rời nhau không?
:::
