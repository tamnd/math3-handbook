---
title: "Các đám mây từ mã"
source: content/P5-information-theory/12-multiuser-channels/07-mbch-superposition.md
source_hash: "25a44b53"
translator: agent
reviewed_by: ""
---

Trong cùng một tín hiệu, một bên gửi có thể đưa cho bên nhận yếu một thông điệp thô và cho bên nhận mạnh một thông điệp chi tiết. Hãy nghĩ đến một tấm biển trên đồi. Từ xa ta chỉ thấy màu của tấm biển. Khi đến gần, ta còn đọc được dòng chữ. Màu mang thông điệp $m_2$, và dòng chữ mang $m_1$. Bây giờ ta xây dựng các từ mã thuộc loại này.

## Hai bước mã hóa ngẫu nhiên

Cho kênh là suy giảm, với $X \to Y \to Z$ như trong mục trước. Lấy một phân phối $p(u)$ trên một tập hữu hạn và các phân phối $p(x \mid u)$ trên bảng chữ cái đầu vào. Khi đó $U \to X \to Y \to Z$: khi biết $X$, các đầu ra không phụ thuộc vào $U$. Chữ cái $U$ không được gửi đi. Đây chỉ là một công cụ của mã. Gọi $\mathcal{D}$ là tập mọi cặp số $(r_1, r_2)$ với hai số $\ge 0$ thỏa mãn
$$ r_1 \le I(X; Y \mid U) , \qquad r_2 \le I(U; Z) $$ {#eq:mbch-degraded-pairs}
với ít nhất một cách chọn tập hữu hạn, $p(u)$ và $p(x \mid u)$.

Với mỗi thông điệp $m_2$, lấy ngẫu nhiên một từ $u^n(m_2)$ với các chữ cái độc lập có phân phối $p(u)$. Đây là tâm của một đám mây. Quanh tâm này, với mỗi $m_1$, lấy ngẫu nhiên một từ $x^n(m_1, m_2)$, trong đó chữ cái thứ $i$ có phân phối $p(x \mid u_i(m_2))$. Ngoài sự phụ thuộc này, mọi lần lấy đều độc lập. Bên gửi truyền đi $x^n(m_1, m_2)$. Đây là một **mã chồng chất** (superposition code), và @fig:mbch-clouds cho thấy một mã nhỏ.

::: figure fig:mbch-clouds {fig=p5-mbch-clouds width=1.0 panels=2}
Bên trái: một mã chồng chất với bốn đám mây, mỗi đám có sáu từ. Các dấu chữ thập là các tâm $u^n(m_2)$, và các chấm là các từ $x^n(m_1, m_2)$. Bên phải: một đám mây. Đầu ra của bên nhận yếu nằm trong đĩa lớn quanh từ được gửi, và đĩa này chứa toàn bộ đám mây. Đầu ra của bên nhận mạnh nằm trong đĩa nhỏ.
:::

::: theorem thm:mbch-degraded-coding (Mã hóa cho một kênh quảng bá suy giảm) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh quảng bá suy giảm. Mỗi điểm của bao đóng của $\mathcal{D}$ thuộc miền dung lượng, đối với sai số trung bình trên mọi cặp thông điệp.
:::

::: proof
Miền dung lượng là tập đóng. Vậy lấy $(r_1, r_2) \in \mathcal{D}$ và $0 < t < 1$. Chỉ cần chỉ ra rằng cặp gồm $R_1 = t r_1$ và $R_2 = t r_2$ đạt được. Nếu $R_1 > 0$ thì $R_1 < I(X; Y \mid U)$. Nếu $R_2 > 0$ thì $R_2 < I(U; Z)$. Lấy ngẫu nhiên một mã chồng chất với $M_j = \lceil 2^{n R_j} \rceil$. Do tính đối xứng, trung bình của sai số trên mọi bảng là như nhau đối với mỗi cặp thông điệp, nên giả sử $(1, 1)$ được gửi. Khi đó các chữ cái $(U_i, X_i, Y_i, Z_i)$ tại $n$ vị trí là các lần lấy độc lập của $(U, X, Y, Z)$.

*Bên nhận yếu* tìm $m_2$ duy nhất sao cho $(u^n(m_2), z^n)$ là điển hình đồng thời theo nghĩa của @def:ccth-jointly-typical. Cặp đúng là điển hình với một xác suất dần tới 1. Với $m_2 \ne 1$, từ $U^n(m_2)$ độc lập với $Z^n$. Vậy theo @thm:ccth-joint-aep, các thông điệp sai thêm vào sai số không quá $2^{n R_2} \, 2^{-n (I(U; Z) - 3 \varepsilon)}$.

*Bên nhận mạnh* tìm cặp $(m_1, m_2)$ duy nhất sao cho bộ ba $(u^n(m_2), x^n(m_1, m_2), y^n)$ là điển hình theo nghĩa của @eq:mbch-typical. Bộ ba đúng cũng là điển hình với một xác suất dần tới 1. Có hai loại cặp sai.

*Đúng đám mây, sai từ.* Với $m_1 \ne 1$, khi biết $U^n(1)$ và $Y^n$, dù giá trị của chúng là gì, chữ cái thứ $i$ của từ $X^n(m_1, 1)$ có phân phối $p(x \mid u_i)$. Theo @lem:mbch-conditional-typical, các từ này thêm vào không quá $2^{n R_1} \, 2^{-n (I(X; Y \mid U) - 4 \varepsilon)}$.

*Sai đám mây.* Với $m_2 \ne 1$, cặp từ $(U^n(m_2), X^n(m_1, m_2))$ độc lập với $Y^n$, với mỗi $m_1$. Bổ đề, với một hằng số thay cho $U$ và với $(U, X)$ thay cho $X$, cho số mũ $I(U, X; Y) - 4 \varepsilon$. Có nhiều nhất $2^{n R_2} M_1 \le 2 \cdot 2^{n (R_1 + R_2)}$ cặp như vậy. Theo quy tắc dây chuyền (@thm:mutu-chain-rule) và bất đẳng thức xử lý dữ liệu (@thm:mutu-data-processing) cho $U \to Y \to Z$,
$$ I(U, X; Y) = I(U; Y) + I(X; Y \mid U) \ge I(U; Z) + I(X; Y \mid U) . $$ {#eq:mbch-cloud-exponent}
Nếu $R_2 > 0$ thì vế phải lớn hơn $R_1 + R_2$, kể cả khi $R_1 = 0$. Nếu $R_2 = 0$ thì không có đám mây sai nào.

Vậy với $\varepsilon$ nhỏ, cả hai sai số trung bình trên mọi bảng dần tới 0, và tổng của chúng cũng vậy. Theo @eq:mbch-two-errors, với mỗi $n$ có ít nhất một bảng có sai số trung bình $e$ không lớn hơn tổng này.
:::

Chứng minh cho thấy tính “suy giảm” có ích ở chỗ nào. Bên nhận yếu phân biệt được các đám mây. Bên nhận mạnh có một bản sao tốt hơn, nên cũng phân biệt được các đám mây, và sau đó còn thấy được các từ bên trong đám mây. Bên nhận mạnh biết được cả hai thông điệp. Với hai bên nhận mà không bên nào tốt hơn bên nào, bước đầu tiên có thể thất bại.

Có một điểm tương tự với @sec:mbch-gaussian-mac. Bên nhận mạnh có thể trước hết chỉ tìm $m_2$, với $I(U; Y)$ bit cho mỗi vị trí, rồi sau đó tìm $m_1$. Đây lại là giải mã lần lượt. Nhưng ở đây một bên gửi tạo ra cả hai lớp.

## Các đám mây cho hai kênh nhị phân đối xứng

::: example ex:mbch-bsc-clouds (Một đám mây có bán kính beta)
Lấy @ex:mbch-two-bsc với $p_1 < p_2$. Cho $U$ là một bit cân đối, cho $0 \le \beta \le \frac12$, và cho $X$ là $U$ với mỗi bit bị lật với xác suất $\beta$. Một từ của một đám mây khác với tâm tại khoảng $\beta n$ vị trí.

Từ $U$ đến $Z$ có hai kênh nhị phân đối xứng nối tiếp nhau, và nhiễu tổng cộng là $\beta * p_2$. Từ $U$ đến $Y$, nhiễu là $\beta * p_1$. Vậy $H(Y \mid U) = h(\beta * p_1)$ và $H(Y \mid U, X) = H(Y \mid X) = h(p_1)$, và @eq:mbch-degraded-pairs trở thành
$$ r_1 \le h(\beta * p_1) - h(p_1) , \qquad r_2 \le 1 - h(\beta * p_2) . $$ {#eq:mbch-bsc-pairs}
Với $\beta = 0$, mỗi đám mây là một điểm, và chỉ bên nhận yếu nhận được bit. Với $\beta = \frac12$, các đám mây lấp đầy mọi chỗ, và chỉ bên nhận mạnh nhận được bit.

Cho $p_1 = 0.05$ và $p_2 = 0.2$. Hai dung lượng là 0.7136 và 0.2781 (@prop:cpty-examples). Với $\beta = 0.1$, các nhiễu là $\beta * p_1 = 0.14$ và $\beta * p_2 = 0.26$. Các tốc độ là $h(0.14) - h(0.05) = 0.298$ và $1 - h(0.26) = 0.173$. Kết quả này tốt đến đâu? Nếu thay phiên nhau và muốn bên nhận yếu được 0.173, ta phải dành cho bên này phần $0.173 / 0.2781 = 0.623$ của thời gian. Trong thời gian còn lại, bên nhận mạnh được $0.377 \cdot 0.7136 = 0.269$. Vậy với các đám mây, bên nhận mạnh được nhiều hơn 11 phần trăm, mà bên nhận yếu không mất gì.
:::

Đây có phải là cách tốt nhất có thể không? Bên nhận yếu bị thiệt vì đối với bên này, việc chọn từ bên trong đám mây trông giống như nhiễu. Có thể một đám mây khéo léo hơn sẽ gây hại ít hơn. Mục tiếp theo chỉ ra rằng không phải như vậy.

::: check chk:mbch-superposition
1. Với bộ giải mã của chứng minh, bên nhận yếu biết được gì về $m_1$?
2. Với $p_1 = 0.05$, $p_2 = 0.2$ và $\beta = 0.3$, tìm cặp tốc độ.
3. Bước nào của chứng minh dùng giả thiết kênh là suy giảm?
4. Cho $p_1 = 0$ và $p_2 = 0.11$. Với $\beta = 0.11$, ta được hai tốc độ nào?
:::
