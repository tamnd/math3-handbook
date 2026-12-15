---
title: Một hàm không có tích phân
source: content/N1-calculus/10-riemann-integral/08-ri-not-integrable.md
source_hash: "f0347414"
translator: agent
reviewed_by: ""
---

Hàm đơn điệu và hàm liên tục thì khả tích, và các hàm dựng từ chúng bằng các quy tắc của @sec:ri-properties cũng vậy. Mục này chỉ ra rằng không phải mọi hàm bị chặn đều khả tích, và phát biểu, không chứng minh, điều kiện chính xác; tập sách về độ đo và tích phân sẽ chứng minh điều kiện đó.

Nhắc lại hàm Dirichlet $D$ của Chương 5 (@prop:cont-dirichlet): $D(x) = 1$ khi $x$ hữu tỉ và $D(x) = 0$ khi $x$ vô tỉ. Hàm này bị chặn, và nó gián đoạn tại mọi điểm.

::: proposition prop:ri-dirichlet (Hàm Dirichlet không khả tích)
Trên mỗi khoảng $[a, b]$ với $a < b$, hàm Dirichlet có $L(D, P) = 0$ và $U(D, P) = b - a$ với mọi phân hoạch $P$. Vậy $L(D) = 0 < b - a = U(D)$, và $D$ không khả tích trên $[a, b]$.
:::

::: proof
Mỗi đoạn con $[x_{k-1}, x_k]$ của $P$ có độ rộng dương. Theo @thm:reals-rationals-dense, nó chứa một số hữu tỉ, nên $M_k = 1$. Nó cũng chứa một số vô tỉ: theo tính trù mật, có một số hữu tỉ $r$ với $x_{k-1} < r < x_k - \tfrac{\sqrt2}{n}$ khi $n$ đủ lớn, và khi đó $r + \sqrt2/n$ là số vô tỉ và nằm trong đoạn con. Vậy $m_k = 0$. Do đó $L(D, P) = 0$ và $U(D, P) = \sum \Delta x_k = b - a$ với mọi $P$, và cận trên đúng và cận dưới đúng trên mọi $P$ cũng là chính các số đó.
:::

::: lean prop:ri-dirichlet
:::

@fig:ri-dirichlet-not-integrable minh họa tình huống này. Không phân hoạch mịn hơn nào giúp được, vì mỗi đoạn con, dù ngắn đến đâu, đều chứa điểm của cả hai loại. Các tổng Riemann cũng cho thấy điều đó: điểm đánh dấu hữu tỉ cho tổng $b - a$, điểm đánh dấu vô tỉ cho tổng 0, và với mỗi phân hoạch đều có cả hai loại điểm đánh dấu.

::: figure fig:ri-dirichlet-not-integrable {fig=n1-dirichlet-not-integrable width=1}
(a) Hàm Dirichlet trên $[0, 1]$, vẽ bằng hai đường chấm: giá trị 1 tại các điểm hữu tỉ và 0 tại các điểm vô tỉ. (b) Với mỗi phân hoạch, ở đây là một phân hoạch có năm đoạn con, mỗi đoạn con chứa điểm của cả hai loại. Các hình chữ nhật trên lấp đầy hình vuông đơn vị, và các hình chữ nhật dưới bẹp xuống, nên $U(f, P) = 1$ và $L(f, P) = 0$.
:::

Kiểu thất bại thứ hai là một hàm không bị chặn. Cho $f(x) = 1/x$ khi $0 < x \le 1$ và $f(0) = 0$. Hàm này không có tổng trên, vì $f$ không bị chặn trên đoạn con đầu tiên của mỗi phân hoạch, nên nó không khả tích Riemann trên $[0, 1]$. Các tổng Riemann cũng cho thấy sự thất bại đó: trên đoạn con đầu tiên $[0, x_1]$, điểm đánh dấu $t_1 = x_1/K$ cho số hạng $f(t_1) x_1 = K$, lớn tùy ý. Thế nhưng hàm $1/\sqrt x$, cũng không bị chặn gần 0 theo cùng cách, lại bao một miền có diện tích hữu hạn, như Chương 12 chỉ ra. Chương 12 xử lý những hàm như vậy bằng tích phân suy rộng, tức là giới hạn của các tích phân trên $[c, 1]$ khi $c \to 0^+$.

## Tiêu chuẩn Lebesgue

Hàm Dirichlet không khả tích vì nó gián đoạn tại mọi điểm. Một hàm đơn điệu có thể có vô hạn điểm gián đoạn mà vẫn khả tích. Hàm Thomae của Chương 5 gián đoạn tại mỗi điểm hữu tỉ và vẫn khả tích (@exr:ri-thomae). Vậy câu hỏi là tập các điểm gián đoạn có thể lớn đến mức nào. Câu trả lời cần thêm một khái niệm.

Một tập $A \subseteq \mathbb{R}$ có độ đo không khi với mỗi $\varepsilon > 0$, có đếm được khoảng mở phủ $A$ với tổng độ dài nhỏ hơn $\varepsilon$. Một điểm có độ đo không, và một tập hữu hạn cũng vậy. Một tập đếm được $\{a_1, a_2, a_3, \dots\}$ có độ đo không: phủ $a_n$ bởi một khoảng có độ dài $\varepsilon/2^{n+1}$, thì tổng các độ dài không vượt quá $\varepsilon/2$. Tập đếm được là khái niệm ở F1, Chương 10. Vậy tập các số hữu tỉ có độ đo không, mặc dù nó trù mật. Một khoảng $[a, b]$ với $a < b$ không có độ đo không; chứng minh sự kiện này cần thêm công cụ, và tập sách về độ đo và tích phân trình bày chứng minh đó.

::: remark rem:ri-lebesgue (Tiêu chuẩn Lebesgue)
Năm 1902, Henri Lebesgue chứng minh rằng một hàm bị chặn $f$ trên $[a, b]$ khả tích Riemann khi và chỉ khi tập các điểm mà tại đó $f$ gián đoạn có độ đo không. Chứng minh thuộc về tập sách về độ đo và tích phân, nơi định lý này có chỗ của nó; @exr:ri-lebesgue-criterion phác thảo chứng minh. Tiêu chuẩn này giải thích ngay các ví dụ của chương. Một hàm liên tục không có điểm gián đoạn. Một hàm đơn điệu có đếm được điểm gián đoạn (@prop:monotone-discontinuities-countable). Hàm Thomae gián đoạn đúng tại các điểm hữu tỉ, một tập đếm được. Hàm Dirichlet gián đoạn tại mọi điểm của $[a, b]$, một tập không có độ đo không.
:::

Tích phân Riemann còn một điểm yếu thứ hai, và điểm yếu này dẫn Lebesgue tới một tích phân mới. Gọi $q_1, q_2, q_3, \dots$ là các số hữu tỉ trong $[0, 1]$, và cho $f_n$ bằng 1 tại $q_1, \dots, q_n$ và bằng 0 tại các điểm khác. Mỗi $f_n$ khác 0 tại hữu hạn điểm, nên nó khả tích với $\int_0^1 f_n = 0$ (@exr:ri-change-one-point). Với mỗi $x$, các giá trị $f_n(x)$ tăng và dần tới $D(x)$. Vậy giới hạn của các hàm khả tích, mỗi hàm có tích phân 0, tăng dần và bị chặn bởi 1, lại không có tích phân Riemann. Chương 14 chỉ ra rằng giới hạn đều của các hàm khả tích là khả tích, và tích phân Lebesgue loại bỏ vấn đề đối với những giới hạn như giới hạn này.

::: check chk:ri-not-integrable
1. Cho $f(x) = x$ với $x$ hữu tỉ và $f(x) = 0$ với $x$ vô tỉ, trên $[0, 1]$. Tính $U(f, P_n)$ và $L(f, P_n)$ với $n$ đoạn con bằng nhau. Hàm $f$ có khả tích không?
2. Chứng tỏ rằng tập $\{1, \tfrac12, \tfrac13, \dots\}$ có độ đo không bằng một phép phủ trực tiếp.
3. Dùng @rem:ri-lebesgue để xác định xem hàm bằng 1 trên $\{1, \tfrac12, \tfrac13, \dots\}$ và bằng 0 tại các điểm khác của $[0, 1]$ có khả tích không.
:::
