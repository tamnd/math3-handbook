---
title: "Điều gì còn mở và điều gì mới chỉ được tuyên bố"
source: content/C17-convex-analysis/07-polyhedra-complexity/08-lpcx-strongly-polynomial.md
source_hash: "479b9023"
translator: agent
reviewed_by: ""
---

Lấy hệ $2^k x \ge 1$, $2^k x \le 2$ với một ẩn, có tập nghiệm $[2^{-k}, 2^{1-k}]$. Khi số chiều bằng $1$, phương pháp ellipsoid chia đôi một đoạn ở mỗi bước. Ta bắt đầu với $[-1, 1]$. Tâm $0$ vi phạm hàng thứ nhất, nên phương pháp giữ lại $[0, 1]$. Các tâm $2^{-j}$ với $j < k - 1$ vi phạm hàng thứ hai, nên phương pháp giữ lại $[0, 2^{-j}]$. Với $k \ge 2$, tâm đầu tiên nằm trong tập nghiệm là $2^{1-k}$, sau $k - 1$ nhát cắt. Với mỗi $k$, hệ có $m = 2$ hàng và $n = 1$ ẩn, nhưng số bước tăng theo $k$.

## Các phương pháp đa thức mạnh

Một thuật toán là đa thức mạnh khi có hai điều kiện [@grotschellovaszschrijver1988, Section 1.3]. Nó cần bộ nhớ đa thức, và số phép toán số học của nó bị chặn bởi một đa thức theo số các số của dữ liệu vào. Các phép toán số học là phép cộng, phép trừ, phép nhân, phép chia và phép so sánh. Với một quy hoạch tuyến tính có $A \in \mathbb{Q}^{m \times n}$, dữ liệu vào có $m n + m + n$ số, nên cận phải là một đa thức theo $m$ và $n$. Santos mô tả các thuật toán như vậy là đa thức cả trong mô hình bit lẫn trong mô hình tính toán với các số thực [@santos2012, Section 1].

Ví dụ ở trên cho thấy phương pháp ellipsoid không phải là đa thức mạnh. Số bước của nó trong @thm:lpcx-khachiyan phụ thuộc vào độ dài bit $L$, và ví dụ cho thấy đây không phải là một điểm yếu của chứng minh. Phương pháp đơn hình với quy tắc Dantzig thậm chí không phải là đa thức: trên khối lập phương của Klee và Minty, nó làm $2^n - 1$ phép xoay (@prop:lpsx-klee-minty, [@klee1972]).

Bài toán 9 của Smale yêu cầu tìm một thuật toán trên một máy tính với số thực để quyết định xem $A x \ge b$ có nghiệm hay không, với số phép toán số học bị chặn bởi một đa thức [@smale1998]. Ông nêu việc tìm một thuật toán đa thức mạnh trên $\mathbb{Q}$ như một bài toán tương tự. Xét một quy tắc xoay cho phương pháp đơn hình mà số phép xoay luôn bị chặn bởi một đa thức. Nếu mỗi phép xoay được tìm ra trong thời gian đa thức mạnh, thì quy tắc đó cho một thuật toán đa thức mạnh. Một quy tắc như vậy chỉ tồn tại nếu $\Delta(d, n)$ không vượt quá một đa thức theo $n$. Lý do như sau. Theo @prop:lpcx-simple, có một tập đa diện đơn $P$ có nhiều nhất $n$ mặt tối đa và có các đỉnh $u$ và $w$ với $\delta(u, w) = \Delta(d, n)$. Đặt $c = \sum_{i \in I(w)} a_i$, khi đó $w$ là điểm cực đại duy nhất của $c^{\mathsf T} x$ trên $P$ (chứng minh của @lem:lpcx-connected). Mỗi phép xoay từ một đỉnh của một tập đa diện đơn đi dọc theo một cạnh. Vậy mỗi quy tắc xoay bắt đầu tại $u$ làm ít nhất $\delta(u, w)$ phép xoay. Với các đa diện lồi, khẳng định rằng một đa thức theo $n$ chặn đường kính là giả thuyết Hirsch dạng đa thức [@santos2012, Conjecture 1.3]. Cận tốt nhất mà chương này chứng minh là cận tựa đa thức của @thm:lpcx-diameter.

## Hai định lý chỉ được phát biểu

Với một số ma trận, có một phương pháp đa thức mạnh.

::: theorem thm:lpcx-tardos (Tardos, chỉ phát biểu) {lean="none: chỉ phát biểu, không chứng minh"}
Có một thuật toán thời gian đa thức mà, với mỗi $A \in \mathbb{Q}^{m \times n}$, $b \in \mathbb{Q}^m$ và $c \in \mathbb{Q}^n$, giải quy hoạch tuyến tính $\max \{ c^{\mathsf T} x : A x \le b \}$. Số phép toán số học sơ cấp của nó bị chặn bởi một đa thức theo $\operatorname{size}(A)$. Thuật toán tìm ra một đỉnh tối ưu nếu có một đỉnh như vậy.
:::

Định lý này được phát biểu theo [@grotschellovaszschrijver1988, Theorem 6.6.3], ở đó độ dài của $A$ là độ dài mã hóa của nó, và nó không được chứng minh ở đây. Nó là của Tardos [@tardos1986]. Độ dài của $b$ và $c$ không ảnh hưởng đến số phép toán.

::: example ex:lpcx-network (Các ma trận có phần tử 0 và ±1)
Cho mỗi phần tử của $A$ là $0$, $1$ hoặc $-1$. Theo @def:lpcx-bit-size, mỗi phần tử có độ dài nhiều nhất là $3$, nên $\operatorname{size}(A) \le m n + 3 m n = 4 m n$. Vậy @thm:lpcx-tardos chặn số phép toán bởi một đa thức theo $m$ và $n$. Một bài toán luồng trên một mạng có một ma trận như vậy. Các hàng bảo toàn của nó đến từ ma trận liên thuộc của đồ thị có hướng và ma trận đối của nó, với $-1$ và $1$ tại đuôi và đầu của mỗi cung. Các hàng khả năng thông qua của nó là $\pm e_j^{\mathsf T}$. Vậy các quy hoạch tuyến tính này được giải trong thời gian đa thức mạnh, với mọi chi phí và mọi khả năng thông qua.
:::

Với ma trận $\begin{pmatrix} 2^k & -2^k \end{pmatrix}^{\mathsf T}$ của ví dụ ở đầu mục, $\operatorname{size}(A)$ tăng theo $k$. Vậy @thm:lpcx-tardos không cho một cận theo $m$ và $n$ cho ma trận này, và với $A$ tổng quát, định lý không cho một thuật toán đa thức mạnh.

Định lý tiếp theo cho thấy các trường hợp xấu của phương pháp đơn hình là hiếm theo một nghĩa chính xác. Trong **phân tích trơn hóa**, ta làm nhiễu dữ liệu của một trường hợp xấu nhất bằng một nhiễu ngẫu nhiên nhỏ và chặn chi phí kỳ vọng.

::: theorem thm:lpcx-smoothed (Spielman và Teng, chỉ phát biểu) {lean="none: chỉ phát biểu, không chứng minh"}
Có một đa thức $p$ và một số $\sigma_0 > 0$ có tính chất sau. Cho $n > d \ge 3$, $\bar A \in \mathbb{R}^{n \times d}$, $\bar y \in \mathbb{R}^n$, $z \in \mathbb{R}^d$ và $\sigma > 0$. Cho $A$ và $y$ nhận được từ $\bar A$ và $\bar y$ khi ta cộng vào mỗi phần tử một số Gauss độc lập có kỳ vọng $0$ và độ lệch chuẩn $\sigma \max_i \lVert (\bar y_i, \bar a_i) \rVert$. Cho $C$ là số bước của phương pháp đơn hình đỉnh bóng hai pha trên $\max \{ z^{\mathsf T} x : A x \le y \}$. Khi đó
$$ \mathbb{E}[C] \le \min \Bigl( p\bigl(d, n, 1/\min(\sigma, \sigma_0)\bigr), \ \binom{n}{d} + \binom{n}{d + 1} + 2 \Bigr) . $$
:::

Định lý này được phát biểu theo Theorem 5.0.1 của bản arXiv của [@spielman2004], và nó không được chứng minh ở đây. Trong định lý này, $n$ đếm số hàng và $d$ đếm số ẩn, như trong nguồn.

Định lý không chặn trường hợp xấu nhất. Trên khối lập phương của Klee và Minty với quy tắc Dantzig, số bước là hàm mũ, và @thm:lpcx-smoothed không nói gì về quy tắc này.

## Hai bản thảo

Ngày 24 tháng 11 năm 2026, OpenAI đăng một bản thảo tuyên bố có một thuật toán đa thức mạnh cho quy hoạch tuyến tính [@openai2026stronglp]. Đây là một bản thảo chưa được người bình duyệt nào kiểm tra, và ta không đánh giá chứng minh của nó.

Cùng ngày đó, OpenAI đăng một bản thảo tuyên bố có các đa diện đơn bị chặn với dữ liệu hữu tỉ mà đường kính tăng nhanh hơn mọi lũy thừa của số mặt tối đa [@openai2026diameter]. Đây là một bản thảo chưa được người bình duyệt nào kiểm tra, và ta không đánh giá chứng minh của nó. Nếu tuyên bố này đúng, thì giả thuyết Hirsch dạng đa thức không còn đúng, và theo lập luận ở trên, mỗi quy tắc xoay cần nhiều phép xoay hơn mọi cận đa thức, khi bắt đầu từ một điểm xuất phát nào đó.

::: check chk:lpcx-strongly-polynomial
1. Trong ví dụ ở đầu mục, phương pháp làm bao nhiêu nhát cắt với $k = 10$?
2. @thm:lpcx-tardos có cho một phương pháp đa thức mạnh cho một bài toán vận tải với lượng cung và chi phí nguyên không?
3. Vì sao một đường kính lớn hơn mọi đa thức loại trừ một quy tắc xoay đa thức, nhưng không loại trừ một thuật toán đa thức mạnh?
:::
