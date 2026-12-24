---
title: "Các điểm nguyên trên một đường tròn"
source: content/N13-harmonic-analysis/11-restriction/08-hrs-torus.md
source_hash: "1ee08cf0"
translator: agent
reviewed_by: ""
---

## Một định lý không có độ đo mặt

Trên hình xuyến $\mathbb{T}^2$ biến đổi của một hàm được xác định trên $\mathbb{Z}^2$, và một đường tròn chỉ chứa hữu hạn điểm của $\mathbb{Z}^2$. Vậy hạn chế lên một đường tròn được xác định với mọi hàm khả tích. Câu hỏi là hằng số có phụ thuộc vào đường tròn hay không. Dạng đối ngẫu của câu hỏi là một cận cho các đa thức lượng giác có các tần số nằm trên cùng một đường tròn.

::: theorem thm:hrs-zygmund (Định lý Zygmund) {lean="none: new; Mathlib has no bound of the L4 norm of trigonometric polynomials"}
Cho $\Lambda \subset \mathbb{Z}^2$ là một tập hữu hạn nằm trên một đường tròn của $\mathbb{R}^2$, với tâm bất kỳ và bán kính bất kỳ. Cho $P(x) = \sum_{k \in \Lambda} c_k e^{2\pi i k \cdot x}$ với $c_k \in \mathbb{C}$. Khi đó
$$ \lVert P \rVert_{L^4(\mathbb{T}^2)} \le 3^{1/4} \, \lVert P \rVert_{L^2(\mathbb{T}^2)} . $$ {#eq:hrs-zygmund}
:::

Hằng số là như nhau với mọi đường tròn. Chứng minh là chứng minh của Mục 11.6 với các tổng thay cho các tích phân. Ta lấy bình phương của $P$. Sau đó ta đếm số cách viết một điểm thành tổng của hai điểm trên đường tròn.

::: proof thm:hrs-zygmund
Cho $z$ là tâm của đường tròn. Ta mở rộng $\Lambda$ thành tập mọi điểm nguyên trên đường tròn, với $c_k = 0$ tại các điểm mới, và cho $A = \sum_k |c_k|^2 = \lVert P \rVert_2^2$. Hàm $P^2$ có các hệ số $b_m = \sum_{k + l = m} c_k c_l$. Vậy đẳng thức Parseval cho
$$ \lVert P \rVert_4^4 = \lVert P^2 \rVert_2^2 = \sum_{m} |b_m|^2 , \qquad b_m = \sum_{k + l = m} c_k c_l \quad (k, l \in \Lambda) . $$ {#eq:hrs-energy}

*Các tổng $m \ne 2z$.* Giả sử $k + l = m$ với $k, l \in \Lambda$. Khi đó $k$ nằm trên đường tròn, và cũng nằm trên ảnh của đường tròn qua $\xi \mapsto m - \xi$. Ảnh này là một đường tròn có cùng bán kính và có tâm $m - z \ne z$. Hai đường tròn khác nhau có nhiều nhất hai điểm chung. Nếu $k$ là một trong hai điểm đó, thì $l = m - k$ là điểm kia hoặc bằng $k$. Vậy $b_m$ là $0$, hoặc là $2 c_k c_l$ với $k \ne l$, hoặc là $c_k^2$. Do đó
$$ \sum_{m \ne 2z} |b_m|^2 \le \sum_{\{k, l\}, \, k \ne l} 4 |c_k|^2 |c_l|^2 + \sum_k |c_k|^4 = 2 \sum_{k \ne l} |c_k|^2 |c_l|^2 + \sum_k |c_k|^4 \le 2A^2 . $$

*Tổng $m = 2z$.* Bây giờ $l = 2z - k$ là điểm đối của $k$. Theo bất đẳng thức Cauchy-Schwarz $|b_{2z}| \le \sum_k |c_k| |c_{2z - k}| \le A$. Tóm lại $\lVert P \rVert_4^4 \le 3A^2$.
:::

::: example ex:hrs-circle-five (Đường tròn $|k| = 5$)
Đường tròn $|k| = 5$ có $12$ điểm nguyên $(\pm 5, 0)$, $(0, \pm 5)$, $(\pm 3, \pm 4)$ và $(\pm 4, \pm 3)$. Cho mọi hệ số bằng $1$, nên $\lVert P \rVert_2^2 = 12$. Tất cả $144$ cặp có thứ tự $(k, l)$ cho $73$ tổng $m$ khác nhau. Với $60$ tổng trong số đó $b_m = 2$, với $12$ tổng $2k$ ta có $b_m = 1$, và $b_0 = 12$. Vậy
$$ \lVert P \rVert_4^4 = 60 \cdot 4 + 12 \cdot 1 + 144 = 396 , \qquad \frac{\lVert P \rVert_4^4}{\lVert P \rVert_2^4} = \frac{396}{144} = 2.75 . $$
Trong @fig:hrs-circle ta thấy các điểm này và hai loại tổng.
:::

::: figure fig:hrs-circle {fig=n13-hrs-circle width=0.95}
Tất cả $12$ điểm nguyên trên $|k| = 5$. Trái: điểm $m = (7, 1)$ là tổng của chỉ một cặp trong số các điểm này. Tại hai điểm của cặp đó, đường tròn gặp đường tròn nét đứt có cùng bán kính và có tâm $m$. Phải: sáu dây cung qua tâm nối các cặp có tổng $0$.
:::

Nếu tất cả $N$ điểm nguyên của một đường tròn quanh $0$ có hệ số $1$, thì lũy thừa bậc bốn của tỉ số là $3 - \frac3N$ (@exr:hrs-equal). Có những đường tròn với $N$ lớn tùy ý. Chẳng hạn, đường tròn $|k|^2 = 5^j$ có $4(j + 1)$ điểm nguyên. Vậy số $3$ trong @eq:hrs-zygmund không thể thay bằng một số nhỏ hơn.

Theo tính đối ngẫu, định lý này là một định lý hạn chế. Với $f \in L^{4/3}(\mathbb{T}^2)$ và mỗi $\rho > 0$
$$ \Big( \sum_{|k| = \rho} |\hat f(k)|^2 \Big)^{1/2} \le 3^{1/4} \, \lVert f \rVert_{4/3} . $$ {#eq:hrs-zygmund-dual}
Để thấy điều này, cho $P$ là đa thức có các hệ số $\hat f(k)$ trên đường tròn. Bình phương của vế trái là $\int f \overline P$, và số này không quá $\lVert f \rVert_{4/3} \lVert P \rVert_4$. Trong $\mathbb{R}^2$ số mũ $\frac43$ không được phép. Hình xuyến là compact, nên không có sự mất mát ở vô cực. Đường tròn trong $\mathbb{Z}^2$ không có các cung co về một điểm, và các hàm thử của Mục 11.3 không có ở đây.

## Những gì vẫn chưa được giải quyết

::: remark rem:hrs-conjectures (Ba phát biểu vượt ra ngoài chương này) {lean="none: open statements or statements without proof here"}
1. *Giả thuyết hạn chế* cho mặt cầu đơn vị nói rằng $\lVert \hat f \rVert_{L^q(\sigma)} \le C \lVert f \rVert_p$ đúng nếu $p < \frac{2n}{n+1}$ và $\frac{n+1}{p'} \le \frac{n-1}{q}$. Đây là hai điều kiện của Mục 11.3. Với $n = 2$ đây là @thm:hrs-plane. Với $n \ge 3$, tính đến tháng 12 năm 2026 chưa có chứng minh nào đã được bình duyệt. Theo @eq:hrs-dual-bounds trường hợp $q = 1$ nói rằng với mỗi $s > \frac{2n}{n-1}$ có một hằng số $C$ với
$$ \lVert Eg \rVert_{L^s(\mathbb{R}^n)} \le C \, \lVert g \rVert_{L^\infty(\sigma)} \qquad (g \in L^\infty(\sigma)) . $$ {#eq:hrs-restriction-conjecture}
Với $n = 3$ đây là miền $s > 3$. Mục 11.4 cho $s \ge 4$, và Guth chứng minh giả thuyết với $s > 3.25$ [@guth2016]. Một bản thảo của Wang và Wu chứng minh giả thuyết với $s > \frac{22}{7}$ [@wangwu2024]. Một bản thảo của OpenAI, đề ngày 24 tháng 9 năm 2026, tuyên bố giả thuyết với $n = 3$ trong trường hợp $q = p < \frac32$, và trường hợp này bao gồm cả miền $s > 3$ ở đây [@openai2026ag]. Định lý chính của bản này không phát biểu các cặp với $q > p$, và chương này không dùng đến nó.
2. *Giả thuyết Bochner-Riesz* nói rằng $B_1^a$ bị chặn trên $L^p(\mathbb{R}^n)$, $n \ge 2$, nếu $a > \max(a(p), 0)$ và $1 \le p \le \infty$. Với $n = 2$ Carleson và Sjölin đã chứng minh giả thuyết này [@carlesonsjolin1972]. Với $n \ge 3$, tính đến tháng 12 năm 2026 chưa có chứng minh nào đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 24 tháng 9 năm 2026, tuyên bố một chứng minh cho $n = 3$ [@openai2026ah], và chương này không dùng đến nó.
3. *Phép tách rời* (decoupling) là một định lý của Bourgain và Demeter [@bourgaindemeter2015]. Cho $S$ là mặt cầu đơn vị, và cắt lân cận bán kính $\delta$ của nó thành các mảnh $\tau$ có đường kính vào khoảng $\delta^{1/2}$. Cho $\hat f$ có giá trong lân cận đó, và cho $f_\tau$ là phần của $f$ có biến đổi nằm trong $\tau$. Khi đó với $2 \le s \le \frac{2(n+1)}{n-1}$ và mọi $\varepsilon > 0$
$$ \lVert f \rVert_s \le C_\varepsilon \, \delta^{-\varepsilon} \, \Big( \sum_\tau \lVert f_\tau \rVert_s^2 \Big)^{1/2} . $$ {#eq:hrs-decoupling}
:::

Một bản thảo của OpenAI, đề ngày 25 tháng 10 năm 2026, tuyên bố một chứng minh của giả thuyết Bochner-Riesz với mọi $n \ge 2$ [@openai2026aj]. Bản này cũng tuyên bố một chứng minh của giả thuyết hạn chế với mọi $n \ge 2$, trừ các cặp có $\frac{n+1}{p'} = \frac{n-1}{q}$. Điều này bao gồm cả @eq:hrs-restriction-conjecture. Vào lúc viết sách, bản thảo này chưa được bình duyệt, và chương này không dùng đến nó.

Giới hạn trên của $s$ trong @eq:hrs-decoupling là số mũ của Stein và Tomas. Cả giả thuyết hạn chế lẫn giả thuyết Bochner-Riesz đều có hệ quả cho các tập mỏng chứa một đoạn thẳng theo mỗi hướng. Chương 12 giải thích điều này.

::: check chk:hrs-torus
1. Với những $m$ nào thì đường tròn $|k| = 5$ trong @ex:hrs-circle-five có $b_m = 1$, và vì sao?
2. Cho $\Lambda = \{0, 1, \dots, N-1\} \times \{0\}$, một tập nằm trên một đường thẳng. Với $c_k = 1$, số $\lVert P \rVert_4^4$ lớn đến mức nào so với $N^2$?
3. Ở đâu trong chứng minh ta dùng việc cả $k$ và $l$ nằm trên cùng một đường tròn?
:::
