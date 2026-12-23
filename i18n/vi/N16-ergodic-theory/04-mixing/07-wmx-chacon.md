---
title: "Trộn yếu mà không trộn"
source: content/N16-ergodic-theory/04-mixing/07-wmx-chacon.md
source_hash: "6ad86b8e"
translator: agent
reviewed_by: ""
---

Với các phép dịch Markov và các ánh xạ của xuyến, tính trộn yếu và tính trộn trùng nhau. Để tách chúng ra, ta xây dựng một ánh xạ từ các khoảng: cắt một tháp thành các cột rồi xếp cột này lên trên cột kia, như khi bạn làm với một cỗ bài.

::: definition def:wmx-cutting-stacking (Cắt và xếp chồng)
Một tháp có chiều cao $h$ là một danh sách các khoảng rời nhau $L_0, \dots, L_{h-1}$ có cùng độ dài, gọi là các tầng của tháp, mỗi khoảng có dạng $[a, b)$. Ánh xạ của tháp đưa $L_i$ lên $L_{i+1}$ bằng một phép tịnh tiến, với $i < h - 1$. Nó không xác định trên tầng trên cùng $L_{h-1}$.

Một bước **cắt và xếp chồng** cắt mọi tầng thành $c$ phần bằng nhau, nên tháp tách thành $c$ cột. Bước này có thể thêm những khoảng mới có cùng độ dài, gọi là các tầng đệm (spacer), lên trên một số cột. Sau đó nó xếp các cột từ trái sang phải, mỗi cột lên trên cột trước nó. Ánh xạ của tháp mới mở rộng ánh xạ cũ.
:::

Lấy $L_0 = [0, \frac23)$ làm tháp đầu tiên, với chiều cao $h_0 = 1$. Trong mỗi bước, hãy cắt thành ba cột và đặt một tầng đệm lên cột giữa. Tầng đệm ấy là khoảng ngoài cùng bên trái của $[\frac23, 1)$ có độ dài thích hợp mà chưa được dùng (@fig:wmx-chacon-towers). Vậy
$$ h_{n+1} = 3 h_n + 1 , \qquad h_n = \tfrac12 (3^{n+1} - 1) = 1, 4, 13, 40, 121, \dots , $$ {#eq:wmx-heights}
và các tầng của tháp $n$ có độ dài $w_n = \frac23 \cdot 3^{-n}$. Vì $h_n w_n = 1 - 3^{-n-1}$, tháp $n$ lấp đầy khoảng $[0, 1 - 3^{-n-1})$. Mở rộng chung $T$ của các ánh xạ của mọi tháp là **phép biến đổi Chacon**.

::: figure fig:wmx-chacon-towers {fig=n16-wmx-chacon-towers width=0.95}
Ba tháp đầu tiên của phép biến đổi Chacon. Các tầng màu xám là các tầng đệm.
:::

Tầng $i$ của tháp $n$ được cắt thành ba phần, và chúng là các tầng $i$, $h_n + i$ và $2h_n + 1 + i$ của tháp $n + 1$. Vậy $T^{h_n}$ đưa phần ba bên trái của mỗi tầng lên phần ba ở giữa của tầng ấy, và $T^{h_n + 1}$ đưa phần ba ở giữa lên phần ba bên phải (@fig:wmx-chacon-return).

::: figure fig:wmx-chacon-return {fig=n16-wmx-chacon-return width=0.9}
Một tầng $L$ của tháp $n$ bên trong tháp $n + 1$, với $n = 1$. Phần ba bên trái quay lại $L$ sau $h_n = 4$ bước, phần ba ở giữa sau $h_n + 1 = 5$ bước.
:::

::: lemma lem:wmx-full-level (Các tầng gần đầy)
Cho $m(A) > 0$ và $0 < \varepsilon < 1$. Với mỗi $n$ lớn có một tầng $L$ của tháp $n$ với $m(A \cap L) > (1 - \varepsilon) \, m(L)$.
:::

::: proof
Cho $\mathcal{F}_n$ là σ-đại số hữu hạn có các nguyên tử là các tầng của tháp $n$ và phần còn lại $R_n = [1 - 3^{-n-1}, 1)$. Mỗi nguyên tử của $\mathcal{F}_n$ là hợp của các nguyên tử của $\mathcal{F}_{n+1}$. Độ dài của các nguyên tử dần tới $0$, nên các σ-đại số này cùng nhau sinh ra các tập Borel. Theo @lem:indep-approximation có $D_n \in \mathcal{F}_n$ với $m(A \mathbin{\triangle} D_n) \to 0$. Giả sử không tầng nào của tháp $n$ có tính chất đã nêu. Khi đó $m(A \cap D_n) \le (1 - \varepsilon) m(D_n) + m(R_n)$, và $m(A) \le m(A \setminus D_n) + (1 - \varepsilon) m(D_n) + m(R_n)$. Nếu điều này xảy ra với vô hạn $n$, thì trong giới hạn $m(A) \le (1 - \varepsilon) m(A)$, và điều đó sai.
:::

::: theorem thm:wmx-chacon (Chacon)
Phép biến đổi Chacon $T$ là một song ánh từ $[0, 1)$ lên $(0, 1)$ và bảo toàn $m$. Hệ này ergodic và trộn yếu, và nó không trộn.
:::

::: proof
*Ánh xạ.* Tầng trên cùng của tháp $n + 1$ là phần ba bên phải của tầng trên cùng của tháp $n$. Vậy các tầng trên cùng là các khoảng $[\frac23 - w_n, \frac23)$, và không có điểm nào thuộc tất cả các khoảng này. Các tháp lấp đầy $[0, 1)$, nên $T$ được xác định tại mỗi điểm. Tương tự, các tầng dưới cùng là $[0, w_n)$, nên mỗi điểm trừ $0$ thuộc ảnh. Hai điểm khác nhau nằm ở hai vị trí khác nhau của một tháp nào đó, bên dưới tầng trên cùng của nó, nên $T$ là đơn ánh. Nó là một phép tịnh tiến trên mỗi khoảng trong một họ đếm được các khoảng, nên nó đo được và $m(T^{-1}E) = m(E)$.

*Ergodic.* Cho $T^{-1}A = A$, $m(A) > 0$ và $\varepsilon > 0$, và lấy một tầng $L$ của một tháp $n$ theo bổ đề. Một lũy thừa của $T$ đưa $L$ lên một tầng khác $L'$ bất kỳ bằng một phép tịnh tiến, và nó đưa $A \cap L$ lên $A \cap L'$. Vậy $m(A \cap L') > (1 - \varepsilon) m(L')$ với mọi tầng, và $m(A) > (1 - \varepsilon)(1 - 3^{-n-1})$. Với $n \to \infty$ và $\varepsilon \to 0$ ta được $m(A) = 1$.

*Trộn yếu.* Cho $f \circ T = \lambda f$. Theo @prop:wmx-eigenvalue-group ta có thể giả sử $\lvert f \rvert = 1$. Cho $\varepsilon > 0$. Đường tròn được phủ bởi hữu hạn đĩa bán kính $\varepsilon$, nên có một số $c$ sao cho $A = \{ \lvert f - c \rvert < \varepsilon \}$ có độ đo dương. Lấy một tháp $n$ với chiều cao $h = h_n$ và một tầng $L$ của nó với $m(L \setminus A) < \frac13 m(L)$. Cho $L^1, L^2, L^3$ là các phần ba của $L$. Các tập $L^1 \setminus A$ và $T^{-h}(L^2 \setminus A)$ có tổng độ đo nhỏ hơn $\frac13 m(L) = m(L^1)$. Vậy có một tập có độ đo dương các điểm $x \in L^1$ với $x \in A$ và $T^h x \in A$. Với hầu mọi điểm trong số đó $f(T^h x) = \lambda^h f(x)$, nên $\lvert \lambda^h - 1 \rvert = \lvert f(T^h x) - f(x) \rvert < 2 \varepsilon$. Cùng lập luận ấy áp dụng cho $L^2$, $L^3$ và $T^{h+1}$, và ta có $\lvert \lambda^{h+1} - 1 \rvert < 2 \varepsilon$. Vậy $\lvert \lambda - 1 \rvert = \lvert \lambda^{h+1} - \lambda^h \rvert < 4 \varepsilon$. Điều này đúng với mỗi $\varepsilon > 0$, nên $\lambda = 1$. Vì $T$ là ergodic, $f$ là hằng số. Theo @thm:wmx-eigenfunctions $T$ trộn yếu.

*Không trộn.* Cho $A$ là một tầng của tháp $1$, với $m(A) = \frac29$. Với $n \ge 1$ nó là hợp của các tầng của tháp $n$, và phần ba bên trái của mỗi tầng trong đó quay lại chính tầng ấy sau $h_n$ bước. Vậy $m(A \cap T^{-h_n}A) \ge \frac13 m(A) = \frac{2}{27}$ với mỗi $n \ge 1$. Nhưng $m(A)^2 = \frac{4}{81} < \frac{2}{27}$.
:::

Hai thời gian quay lại có hiệu $1$ loại trừ các trị riêng, và một thời gian quay lại với tỉ lệ dương loại trừ tính trộn.

::: example ex:wmx-chacon (Các giá trị đỉnh của tương quan)
Cho $B = [0, \frac23)$ là tháp đầu tiên. Các điểm của nó trong tháp $n$ là các tầng không phải tầng đệm. Đọc từ dưới lên, hãy viết $0$ cho một tầng nằm trong $B$ và $1$ cho một tầng đệm. Các từ là $B_0 = 0$, $B_1 = 0010$ và $B_{n+1} = B_n B_n 1 B_n$.

Lũy thừa $T^{h_n}$ làm gì với một tầng $L$ của tháp $n$? Một điểm của $L$ đi qua đỉnh của tháp $n$ một lần. Nếu nó không gặp tầng đệm nào ở đó, nó quay lại $L$. Nếu nó gặp một tầng đệm, nó đến chỗ ngay dưới $L$, tức là một tầng của tháp $n$ hoặc tầng đệm. Cho $p_n$ là tỉ lệ của phần của $L$ không gặp tầng đệm. Phần ba bên trái không gặp tầng đệm nào, phần ba ở giữa gặp một, và phần ba bên phải đi qua đỉnh của tháp $n + 1$. Vậy $p_n = \frac13 + \frac13 p_{n+1}$ với mỗi $n$, và $p_n = \frac13 + \frac19 + \frac1{27} + \cdots = \frac12$.

Từ $B_n$ có $3^n$ ký hiệu không và $\frac12 (3^n - 1)$ ký hiệu một. Nó bắt đầu và kết thúc bằng $0$, và không có hai ký hiệu một nào đứng cạnh nhau. Vậy cặp $00$ xuất hiện trong nó $3^n - 1 - \frac12(3^n - 1) = \frac12 (3^n - 1)$ lần. Ta được
$$ m(B \cap T^{-h_n}B) = \tfrac12 w_n \Big( 3^n + \tfrac12 (3^n - 1) \Big) = \tfrac12 - \frac{1}{2 \cdot 3^{n+1}} . $$ {#eq:wmx-peaks}
Với $h_n = 1, 4, 13, 40$ giá trị này là $0.3333$, $0.4444$, $0.4815$, $0.4938$. Giới hạn là $\frac12$ chứ không phải $m(B)^2 = \frac49$.
:::

::: check chk:wmx-chacon
1. Viết từ $B_2$ và đếm các ký hiệu không và các ký hiệu một của nó.
2. Hãy đổi cách xây dựng: không đặt tầng đệm nào cả. Những số $\lambda$ nào là trị riêng của ánh xạ mới?
3. Chứng minh tính trộn yếu dùng tầng đệm ở chỗ nào?
:::
