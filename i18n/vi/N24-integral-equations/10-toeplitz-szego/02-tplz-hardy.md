---
title: "Không gian Hardy"
source: content/N24-integral-equations/10-toeplitz-szego/02-tplz-hardy.md
source_hash: "b36b2c77"
translator: agent
reviewed_by: ""
---

Ma trận $T_n(a)$ tác động trên các đa thức có bậc nhỏ hơn $n$. Ta cần một không gian đầy đủ chứa mọi đa thức, và đó là một không gian con của $L^2(\mathbb{T})$. Mục này định nghĩa không gian đó và chứng minh điều duy nhất mà định lý giới hạn thứ nhất cần đến: một hàm thuộc không gian này không thể nhỏ trên một tập lớn.

Tích trong của $L^2(\mathbb{T})$ là $\langle f, g \rangle = \int \overline{f} g \, dm$, tuyến tính theo biến thứ hai. Các hàm $z^k$, $k \in \mathbb{Z}$, tạo thành một cơ sở trực chuẩn, và $f_k = \langle z^k, f \rangle$ (@thm:ltwo-riesz-fischer, @thm:ltwo-parseval-fejer).

::: definition def:tplz-hardy (Không gian Hardy của đường tròn)
**Không gian Hardy của đường tròn** là
$$ H^2 = \{ f \in L^2(\mathbb{T}) : f_k = 0 \text{ với mọi } k < 0 \} . $$
Chữ $P$ chỉ phép chiếu trực giao từ $L^2(\mathbb{T})$ lên $H^2$. Ta viết $H^\infty = H^2 \cap L^\infty(\mathbb{T})$ cho tập các hàm bị chặn trong $H^2$.
:::

Không gian $H^2$ là đóng, vì đó là tập các hàm trực giao với mọi $z^k$ có $k < 0$. Các lũy thừa $1, z, z^2, \dots$ tạo thành một cơ sở trực chuẩn của $H^2$. Vậy $H^2$ là bao đóng của tập các đa thức trong $L^2(\mathbb{T})$, và
$$ P f = \sum_{k \ge 0} f_k z^k , \qquad \lVert f \rVert_2^2 = \sum_{k \ge 0} |f_k|^2 \quad (f \in H^2) . $$ {#eq:tplz-projection}

## Các hàm trong đĩa

Một hàm $f \in H^2$ chỉ có các lũy thừa với $k \ge 0$. Vì vậy chuỗi của $f$ cũng có nghĩa ở phía trong đường tròn:
$$ f(z) = \sum_{k=0}^{\infty} f_k z^k , \qquad |z| < 1 . $$ {#eq:tplz-disc}
Các hệ số bị chặn, nên chuỗi hội tụ, và $f$ chỉnh hình trên đĩa mở $\mathbb{D}$. Ta dùng cùng một chữ cho hàm trên đường tròn và cho hàm trong đĩa. Với $0 < r < 1$, đặt $f_r(z) = f(rz)$ trên đường tròn.

::: proposition prop:tplz-boundary (Giá trị biên) {lean="none: thư viện không có không gian Hardy của đường tròn"}
1. Nếu $f \in H^2$, thì $\lVert f_r - f \rVert_2 \to 0$ khi $r \to 1$.
2. Cho $F$ là một hàm chỉnh hình trên $\mathbb{D}$ thỏa mãn $\int |F_r|^2 \, dm \le C$ với mọi $r < 1$. Khi đó có đúng một hàm $f \in H^2$ mà chuỗi @eq:tplz-disc của nó là $F$.
:::

::: proof
1. Hàm $f_r$ có các hệ số $r^k f_k$. Vậy $\lVert f_r - f \rVert_2^2 = \sum_{k \ge 0} (1 - r^k)^2 |f_k|^2$. Mỗi số hạng tiến tới 0 và không vượt quá $|f_k|^2$, còn $\sum_k |f_k|^2 < \infty$. Theo @thm:mct-dominated áp dụng cho tổng, tổng này tiến tới 0.

2. Viết $F(z) = \sum_{k \ge 0} c_k z^k$. Chuỗi này hội tụ đều trên $|z| = r$, nên $F_r$ có các hệ số $r^k c_k$, và $\sum_{k \le K} r^{2k} |c_k|^2 \le C$ với mỗi $K$. Cho $r \to 1$, rồi cho $K \to \infty$. Ta được $\sum_k |c_k|^2 \le C$, nên $f = \sum_k c_k z^k$ thuộc $H^2$. Các hệ số xác định $f$.
:::

Vậy hàm trên đường tròn là giới hạn của các hàm $f_r$ theo nghĩa của $L^2$. Đây là nghĩa duy nhất của cụm từ “giá trị biên” mà ta dùng. Tại hầu khắp mọi điểm, giới hạn dọc theo bán kính cũng tồn tại, nhưng ta không cần đến giới hạn này.

::: lemma lem:tplz-products (Tích) {lean="none: thư viện không có không gian Hardy của đường tròn"}
Cho $f, g \in H^2$. Khi đó $h = fg \in L^1(\mathbb{T})$ có các hệ số
$$ h_n = \sum_{i=0}^{n} f_i g_{n-i} \quad (n \ge 0) , \qquad h_n = 0 \quad (n < 0) . $$
Nói riêng, $h_0 = f_0 g_0$. Nếu $g \in H^\infty$, thì $fg \in H^2$.
:::

::: proof
Hàm $\overline{f}$ có hệ số $\overline{f_{-i}}$ tại chỉ số $i$, và $z^{-n} g$ có hệ số $g_{i+n}$ tại chỉ số $i$. Theo đẳng thức Parseval,
$$ h_n = \int f \cdot z^{-n} g \, dm = \big\langle \overline{f}, z^{-n} g \big\rangle = \sum_{i \in \mathbb{Z}} f_{-i} \, g_{i+n} = \sum_{i \in \mathbb{Z}} f_i \, g_{n-i} . $$
Chỉ các số hạng có $i \ge 0$ và $n - i \ge 0$ mới có thể khác 0. Nếu $g$ bị chặn, thì $fg \in L^2(\mathbb{T})$, và các hệ số của hàm này với $n < 0$ bằng 0.
:::

Theo quy tắc nhân hai chuỗi lũy thừa, hàm trong đĩa ứng với $fg$ là tích của các hàm ứng với $f$ và $g$.

## Lôgarit khả tích

Một hàm trong $L^2(\mathbb{T})$ có thể bằng 0 trên một cung. Trong $H^2$ điều này không thể xảy ra, trừ hàm 0.

::: theorem thm:tplz-log-integrable (Lôgarit của một hàm trong không gian Hardy) {lean="none: thư viện không có không gian Hardy của đường tròn và không có định lý này"}
Cho $f \in H^2$ và $f \ne 0$. Khi đó $\log |f| \in L^1(\mathbb{T})$. Nói riêng, $f \ne 0$ hầu khắp nơi. Nếu $f(0) \ne 0$, thì
$$ \log |f(0)| \le \int \log |f| \, dm . $$ {#eq:tplz-jensen-hardy}
:::

::: proof
Trước hết ta chia cho một lũy thừa của $z$ để có $f(0) \ne 0$. Khi đó công thức Jensen đúng trên các đường tròn bán kính $r < 1$. Bổ đề Fatou đưa cận này đến chính đường tròn đơn vị. Bổ đề này cần các hàm có dấu không đổi, nên ta xét phần dương và phần âm của lôgarit theo hai cách khác nhau.

*Quy về trường hợp $f(0) \ne 0$.* Gọi $f_m$ là hệ số đầu tiên khác 0. Hàm $z^{-m} f$ thuộc $H^2$, có cùng môđun với $f$ trên đường tròn, và có giá trị $f_m \ne 0$ tại 0. Vậy từ đây ta giả sử $f(0) \ne 0$.

*Các đường tròn trong đĩa.* Tập các không điểm của $f$ trong $\mathbb{D}$ là đếm được. Vậy có các bán kính $r_1 < r_2 < \dots$ với giới hạn 1 sao cho $f$ không có không điểm nào trên $|z| = r_n$. Theo @prop:tplz-boundary, $f_{r_n} \to f$ trong $L^2(\mathbb{T})$, và theo @prop:lsp-riesz-subsequence ta có thể giả sử rằng $f_{r_n} \to f$ hầu khắp nơi. Trong công thức Jensen (@thm:ent-jensen), các số hạng ứng với các không điểm đều không âm. Vậy
$$ \log |f(0)| \le \int \log |f_{r_n}| \, dm . $$ {#eq:tplz-jensen-inside}

*Phần dương.* Với $x \ge 0$, đặt $\log^+ x = \max(\log x, 0)$ và $\log^- x = \max(-\log x, 0)$, trong đó $\log^- 0 = \infty$. Với $x, y \ge 0$, ta có $\log^+ x \le x$ và $|\log^+ x - \log^+ y| \le |x - y|$, vì đạo hàm của $\log$ không vượt quá 1 trên $[1, \infty)$. Vậy $\log^+ |f|$ khả tích, và
$$ \int \log^+ |f_{r_n}| \, dm \longrightarrow \int \log^+ |f| \, dm , $$
vì hiệu của hai vế không vượt quá $\int |f_{r_n} - f| \, dm \le \lVert f_{r_n} - f \rVert_2$.

*Phần âm.* Thay $\log = \log^+ - \log^-$ vào @eq:tplz-jensen-inside. Ta được
$$ \int \log^- |f_{r_n}| \, dm \le \int \log^+ |f_{r_n}| \, dm - \log |f(0)| . $$
Hầu khắp nơi ta có $\log^- |f_{r_n}| \to \log^- |f|$, kể cả tại các điểm mà $f = 0$. Theo bổ đề Fatou (@thm:mct-fatou),
$$ \int \log^- |f| \, dm \le \int \log^+ |f| \, dm - \log |f(0)| < \infty . $$
Vậy $\log |f|$ khả tích. Dòng cuối cùng này cũng chính là @eq:tplz-jensen-hardy.
:::

::: example ex:tplz-one-minus-z (Hàm 1 - z)
Cho $f(z) = 1 - z$. Hàm này bằng 0 tại điểm 1 của đường tròn, và $\log |f|$ không bị chặn ở gần điểm đó. Định lý nói rằng $\log |f|$ khả tích, với trung bình ít nhất là $\log |f(0)| = 0$. Ta chỉ ra rằng trung bình này đúng bằng 0.

Cho $0 < r < 1$ và $|z| = 1$. Khi đó $|1 - rz|^2 = (1 - r)^2 + r |1 - z|^2$, như ta thấy khi khai triển các tích. Vì $|1 - z|^2 \le 4$, số hạng thứ nhất ít nhất bằng $\frac{(1-r)^2}{4} |1 - z|^2$. Từ đó
$$ |1 - rz| \ge \tfrac{1+r}{2} \, |1 - z| . $$
Trung bình của $\log |1 - rz| = - \operatorname{Re} \sum_{k \ge 1} \frac{r^k z^k}{k}$ bằng 0. Vậy trung bình của $\log |1 - z|$ không vượt quá $\log \frac{2}{1+r}$, và số này tiến tới 0 khi $r \to 1$.

Với $c \in \mathbb{C}$ có $|c| < 1$, trung bình của $\log |1 - cz|$ cũng bằng 0, theo cùng chuỗi đó. Với $|c| > 1$, ta có $|1 - cz| = |c| \, |1 - z^{-1} c^{-1}|$ trên đường tròn, và trung bình là $\log |c|$. Vậy $\int \log |1 - cz| \, dm = \log \max(1, |c|)$ với mỗi $c \in \mathbb{C}$. Trường hợp $|c| = 1$ suy ra từ trường hợp $c = 1$ bằng một phép quay.
:::

## Hàm ngoài

Trong @eq:tplz-jensen-hardy, dấu bằng có thể xảy ra, như ví dụ cho thấy với $1 - z$. Với $1 - 2z$, vế trái là 0, còn vế phải là $\log 2$. Hàm $1 - 2z$ có không điểm $\frac12$ trong đĩa, còn $1 - z$ không có không điểm nào ở đó.

::: definition def:tplz-outer (Hàm ngoài)
Một hàm $f \in H^2$ với $f(0) \ne 0$ là một **hàm ngoài** nếu $\log |f(0)| = \int \log |f| \, dm$.
:::

Một hàm ngoài không có không điểm nào trong đĩa. Thật vậy, giả sử $f(w) = 0$ với $0 < |w| < 1$. Đặt $\beta(z) = \frac{z - w}{1 - \overline{w} z}$. Hàm này có môđun 1 trên đường tròn. Hàm $\frac{f}{\beta}$ chỉnh hình trên $\mathbb{D}$, và ở gần đường tròn ta có $|\beta| \ge \frac12$. Vậy $\frac f\beta \in H^2$ theo @prop:tplz-boundary, và hàm này có cùng môđun với $f$ trên đường tròn. Giá trị của hàm này tại 0 có môđun $\frac{|f(0)|}{|w|}$. Bây giờ @eq:tplz-jensen-hardy áp dụng cho $\frac f\beta$ dẫn tới $\log |f(0)| < \int \log |f| \, dm$, và $f$ không phải là hàm ngoài.

Kết quả sau dựng một hàm ngoài có môđun cho trước. Định lý giới hạn thứ nhất dùng kết quả này.

::: proposition prop:tplz-outer (Hàm ngoài có môđun cho trước) {lean="none: thư viện không có hàm ngoài"}
Cho $u \in L^1(\mathbb{T})$ là một hàm thực với $e^u \in L^2(\mathbb{T})$. Với $z \in \mathbb{D}$, đặt
$$ F(z) = \exp \Big( \int \frac{w + z}{w - z} \, u(w) \, dm(w) \Big) . $$ {#eq:tplz-outer}
Khi đó $F$ ứng với một hàm ngoài trong $H^2$, với $|F| = e^u$ hầu khắp nơi trên đường tròn và $F(0) = e^{\int u \, dm} > 0$. Nếu $u \le C$, thì $|F| \le e^C$, và $F \in H^\infty$.
:::

::: proof
Với $|w| = 1$, ta có $\frac{w + z}{w - z} = 1 + 2 \sum_{k \ge 1} w^{-k} z^k$, và chuỗi hội tụ đều theo $w$. Vậy tích phân là một chuỗi lũy thừa của $z$, và $F$ chỉnh hình trên $\mathbb{D}$. Phần thực của $\frac{w+z}{w-z}$ là $\frac{1 - |z|^2}{|w - z|^2}$. Với $z = r\zeta$ và $|\zeta| = 1$, đây là nhân Poisson $P_r$ của @prop:fejr-poisson-good tại góc giữa $\zeta$ và $w$. Vậy
$$ \log |F_r| = P_r * u . $$ {#eq:tplz-outer-poisson}
Nhân $P_r$ dương và có trung bình 1. Theo bất đẳng thức Jensen (@prop:lsp-jensen) cho hàm lồi $e^{2x}$,
$$ |F_r|^2 = e^{2 P_r * u} \le P_r * e^{2u} , \qquad \int |F_r|^2 \, dm \le \int e^{2u} \, dm . $$
Theo @prop:tplz-boundary, hàm $F$ đến từ một phần tử của $H^2$, và $F_r \to F$ trong $L^2(\mathbb{T})$. Theo @thm:fejr-good-kernel, $P_r * u \to u$ trong $L^1(\mathbb{T})$. Ta lấy một dãy bán kính có giới hạn 1 sao cho cả hai dãy hàm hội tụ hầu khắp nơi. Khi đó @eq:tplz-outer-poisson cho $|F| = e^u$ hầu khắp nơi. Với $z = 0$, tích phân trong @eq:tplz-outer là $\int u \, dm = \int \log |F| \, dm$, nên $F$ là hàm ngoài. Nếu $u \le C$, thì $P_r * u \le C$, nên $|F_r| \le e^C$, và giới hạn có cùng cận đó.
:::

Với $u = \frac12 \log a$, mệnh đề này và định lý ở trên cùng nhau nói rõ những hàm nào là bình phương của một môđun. Một hàm $a \ge 0$ trong $L^1(\mathbb{T})$ bằng $|f|^2$ với một $f \in H^2$ nào đó, $f \ne 0$, khi và chỉ khi $\log a \in L^1(\mathbb{T})$. Nếu ta chọn $f$ là hàm ngoài, thì $|f(0)|^2 = \exp \int \log a \, dm = G(a)$. Đây là hằng số của định lý giới hạn thứ nhất.

Một hàm trong là một hàm $u \in H^\infty$ với $|u| = 1$ hầu khắp nơi. Ta phát biểu một định lý mà không chứng minh. Chứng minh có trong [@douglas1998, Chương 6].

::: theorem thm:tplz-inner-outer (Nhân tử trong và nhân tử ngoài) {lean="none: thư viện không có không gian Hardy, và cuốn sách phát biểu định lý này mà không chứng minh"}
Mỗi $f \in H^2$ với $f \ne 0$ là một tích $f = uF$ của một hàm trong $u$ và một hàm ngoài $F$. Cả hai nhân tử là duy nhất, sai khác một hằng số có môđun 1.
:::

Với $f(z) = 1 - 2z$, hai nhân tử là $u(z) = \frac{1 - 2z}{2 - z}$ và $F(z) = 2 - z$. Nhân tử ngoài có cùng môđun với $f$ trên đường tròn, và có giá trị lớn nhất có thể tại 0. Các hàm trong đã xuất hiện ở N7 cùng với các không gian con mà toán tử dịch biến vào chính chúng (@thm:sptr-beurling).

::: check chk:tplz-hardy
1. Những hàm nào trong các hàm $z^2$, $\overline{z}$, $2\cos\theta$ và $\frac{1}{1 - z/2}$ thuộc $H^2$?
2. Vì sao hàm chỉ thị của một cung không thuộc $H^2$? Có hàm nào trong $H^2$ có môđun bằng 1 trên một nửa đường tròn và bằng $\frac12$ trên nửa còn lại không?
3. Hàm $f(z) = z + 3$ có phải là hàm ngoài không? Còn $z + \frac13$ thì sao?
:::
