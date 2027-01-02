---
title: "Phân hoạch và tích"
source: content/A20-kac-moody-algebras/08-macdonald-identities/08-macd-link-d2.md
source_hash: "645e2d14"
translator: agent
reviewed_by: ""
---

## Phân hoạch và tích {#sec:macd-d2-link link=D2,N5,T4}

Mục này nối chương với D2, N5 và T4, và phần còn lại của sách không phụ thuộc vào nó. Mục này so sánh hai loại chứng minh, rồi đọc các chuỗi như các hàm.

### Hai chứng minh của một đồng nhất thức

Tích ba của @thm:macd-triple là [[jacobi-triple-product>|tích ba Jacobi]] của D2, ở đây được chứng minh bằng một phương pháp khác: như là đồng nhất thức mẫu thức của $\widehat{\mathfrak{sl}}_2$. Cũng như vậy, @cor:macd-euler là [[pentagonal-number-theorem>|định lý số ngũ giác]] của D2. @prop:macd-level-three cho các vế tích của [[rogers-ramanujan-identities>|các đẳng thức Rogers-Ramanujan]].

Một chứng minh bằng phân hoạch làm việc với từng hệ số một. Như @sec:macd-opening đã chỉ ra, hệ số của $q^k$ trong $\varphi(q)$ là $E(k) - O(k)$. Ở đây $E(k)$ và $O(k)$ là số các phân hoạch của $k$ thành một số chẵn phần phân biệt và thành một số lẻ phần phân biệt. [[franklin-involution>|Phép đối hợp Franklin]] ghép cặp gần như tất cả các phân hoạch đó. Với một phân hoạch thành các phần phân biệt, cho $s$ là phần nhỏ nhất của nó, và cho $r$ là độ dài của dãy liên tiếp $m, m - 1, m - 2, \dots$ bắt đầu từ phần lớn nhất $m$.

- Nếu $s \le r$, bỏ phần nhỏ nhất và cộng $1$ vào mỗi phần trong $s$ phần lớn nhất.
- Nếu $s > r$, trừ $1$ từ mỗi phần trong $r$ phần lớn nhất và thêm một phần nhỏ nhất mới bằng $r$.

Mỗi bước giữ nguyên tổng và làm số phần thay đổi $1$, và hai bước là ngược của nhau. Các bước chỉ thất bại khi dãy liên tiếp chạm tới phần nhỏ nhất và $s = r$ hoặc $s = r + 1$. Khi đó phân hoạch là $r, r + 1, \dots, 2r - 1$ hoặc $r + 1, \dots, 2r$. Tổng của nó là $r(3r - 1)/2$ hoặc $r(3r + 1)/2$, và nó có $r$ phần. Cùng với phân hoạch rỗng, các phân hoạch này cho các số hạng của @eq:macd-euler.

Tích ba cũng có một chứng minh như vậy. Thay $x$ bởi $-x$ trong @eq:macd-jacobi-form và chia cho các nhân tử $1 - q^{2n}$. Ta phải chỉ ra
$$ \prod_{n \ge 1} (1 + xq^{2n-1})(1 + x^{-1}q^{2n-1}) = \prod_{n \ge 1} \frac{1}{1 - q^{2n}} \cdot \sum_{j \in \mathbb{Z}} x^j q^{j^2} . $$
Một số hạng ở vế trái là một cách chọn hai tập hữu hạn $C$ và $D$ gồm các số nguyên dương lẻ. Số hạng đó là $x^j q^e$, trong đó $j$ là $|C| - |D|$ và $e$ là tổng mọi phần tử của $C$ và $D$. Cho $S$ gồm các phần tử của $C$ và mọi số nguyên âm lẻ trừ các $-d$ với $d \in D$. Khi đó $S$ xác định $C$ và $D$. Liệt kê $S$ thành $s_1 > s_2 > \cdots$. Dưới một cận âm nào đó, $S$ chứa mọi số nguyên lẻ, và việc đếm các phần tử của $S$ trên cận này cho $s_i = 2j + 1 - 2i$ với mọi $i$ đủ lớn. Vậy
$$ s_i = 2j + 1 - 2i + 2\lambda_i , \qquad \lambda_1 \ge \lambda_2 \ge \cdots \ge 0 , $$
với $\lambda_i = 0$ khi $i$ lớn. Với $j$ cố định, các tập $S$ tương ứng một đối một với các phân hoạch $\lambda$. Nếu $\lambda$ rỗng, $S$ là tập các số nguyên lẻ đến $2j - 1$, và $e = 1 + 3 + \dots + (2|j| - 1) = j^2$. Một bước tăng một phần tử của $S$ thêm $2$ thì tăng $e$ thêm $2$, kể cả bước từ $-1$ lên $1$. Vậy $e = j^2 + 2(\lambda_1 + \lambda_2 + \cdots)$, và tổng trên mọi phân hoạch $\lambda$ cho tích của các $1/(1 - q^{2n})$. D2 trình bày chi tiết cả hai định lý.

Chứng minh trong chương này không đụng đến một phân hoạch nào. Mọi sự triệt tiêu xảy ra trong @thm:wkch-denominator, tức là công thức đặc trưng cho môđun tầm thường. Các số hạng còn lại được đánh chỉ số bởi nhóm Weyl. Dấu của chúng là các định thức $\varepsilon(w)$, và số mũ của chúng là các điểm $\rho - w\rho$, các điểm này lập thành quỹ đạo của @fig:macd-lattice.

Mỗi loại chứng minh làm được một điều mà loại kia không làm được. Các chứng minh bằng phân hoạch thì ngắn và không cần đại số. Chứng minh bằng nhóm Weyl thì dài hơn, nhưng một lập luận bao quát mọi ma trận afin. Lập luận đó cho tích năm của @prop:macd-quintuple từ $A_2^{(2)}$, và cho lũy thừa $\varphi^{\dim \dot{\mathfrak{g}}}$ với mọi $\dot{\mathfrak{g}}$ đơn trong @thm:macd-eta.

Với các đẳng thức Rogers-Ramanujan, công thức đặc trưng chỉ cho các vế tích. @sec:macd-next nói các tổng đến từ đâu.

### Các hàm theta

Đến đây $q$ và $x$ là các biến hình thức. Bây giờ cho $x$ và $q$ là các số phức với $x \ne 0$ và $|q| < 1$. Cả hai vế của @eq:macd-jacobi-form hội tụ tuyệt đối, và đồng nhất thức hình thức trở thành một đồng nhất thức giữa các hàm chỉnh hình. Đặt
$$ q = e^{\pi i\tau}, \qquad x = -e^{2\pi iw}, \qquad \operatorname{Im}\tau > 0 . $$
Vế tổng trở thành [[theta-function>|hàm theta Jacobi]]
$$ \vartheta(w, \tau) = \sum_{j \in \mathbb{Z}} e^{\pi ij^2\tau + 2\pi ijw} = \prod_{n \ge 1} \big(1 - q^{2n}\big)\big(1 + e^{2\pi iw}q^{2n-1}\big)\big(1 + e^{-2\pi iw}q^{2n-1}\big) . $$
Tổng cho thấy $\vartheta$ tuần hoàn, $\vartheta(w + 1, \tau) = \vartheta(w, \tau)$. Tích cho thấy các không điểm của nó: một nhân tử triệt tiêu khi $e^{2\pi iw} = -q^{\pm(2n - 1)}$. Vậy $\vartheta(\cdot, \tau)$ triệt tiêu đúng tại các điểm $w = \frac12 + \frac{\tau}{2} + a + b\tau$ với $a, b \in \mathbb{Z}$.

### Các dạng modula

Trong T4, biến là $q = e^{2\pi i\tau}$, và $\eta(\tau) = q^{1/24}\varphi(q)$. Hàm
$$ \Delta(\tau) = \eta(\tau)^{24} = q \prod_{n \ge 1} (1 - q^n)^{24} $$
là một [[modular-form>|dạng modula]] trọng số $12$. Đại số $\mathfrak{sl}_5$ có số chiều $24$, $h^\vee = 5$ và $|\dot\rho|^2 = 10$. Vậy công thức lạ cho nhân tử $q^{24/24} = q$ ở phía trước, và @cor:macd-eta-function viết $\Delta$ thành một tổng trên dàn $M$ của $\mathfrak{sl}_5$:
$$ \Delta(\tau) = \sum_{\beta \in M} d(5\beta)\, q^{|\dot\rho + 5\beta|^2/10} . $$
Các số mũ là các giá trị của một dạng toàn phương xác định dương trên một dàn bị dời. Sai khác một nhân tử hằng, các trọng số $d(5\beta)$ là các giá trị của đa thức điều hòa $P$ của @sec:macd-strange. Macdonald nhận xét rằng chứng minh của ông không giải thích vì sao các lũy thừa của $\eta$ lại có liên hệ với các hệ nghiệm [@macdonald1972, p. 95].
