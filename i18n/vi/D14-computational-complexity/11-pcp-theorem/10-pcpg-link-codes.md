---
title: "Liên kết: mã có phép kiểm tra cục bộ"
source: content/D14-computational-complexity/11-pcp-theorem/10-pcpg-link-codes.md
source_hash: "06864c7a"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của D5 Lý thuyết mã. Các chương sau không phụ thuộc vào mục này.

## Kiểm tra và sửa {#sec:pcpg-link-hadamard link=D5}

Bảng của các hàm tuyến tính trên $\mathbb{F}_2^k$ là các từ của mã Hadamard (@def:rmc-hadamard-code), có độ dài $2^k$ và số chiều $k$. Vậy @sec:pcpg-linearity là một mục về mã này. Hai tính chất đã được dùng, và chúng trả lời những câu hỏi khác nhau.

- *Phép kiểm tra cục bộ.* Từ nhận được có gần với *một từ nào đó* của mã hay không? Theo @thm:pcpg-blr, ba chữ cái là đủ.
- *Giải mã cục bộ.* Từ nhận được ở gần một từ của mã. Từ này của mã có chữ cái nào ở một vị trí đã cho, hoặc thông điệp của từ này có bit nào? Theo @lem:pcpg-correct và @prop:rmc-local, hai chữ cái là đủ.

Một *phép kiểm tra cục bộ* với $q$ chữ cái cho một mã $C$ có độ dài $M$ gồm một cách chọn ngẫu nhiên $q$ vị trí và một câu trả lời ứng với các chữ cái tại đó. Phép kiểm tra luôn chấp nhận các từ của $C$. Phép kiểm tra có độ mạnh $\rho > 0$ nếu phép kiểm tra bác bỏ mỗi từ ở khoảng cách tương đối $\eta$ tới $C$ với xác suất ít nhất là $\rho \, \eta$. Nói theo cách này, @thm:pcpg-blr phát biểu rằng mã Hadamard có một phép kiểm tra cục bộ với $3$ chữ cái và độ mạnh $1$, với mỗi $k$. Cái giá phải trả là độ dài. Một thông điệp có $20$ bit trở thành một từ có hơn một triệu chữ cái.

Một bộ kiểm tra theo nghĩa của @def:pcpg-tester cũng cho ta những mã như vậy, với một sai số nhỏ.

::: proposition prop:pcpg-tester-code (Một mã từ một bộ kiểm tra) {lean="none: bộ kiểm tra phép gán chưa có trong Mathlib"}
Cho $C_0 \subseteq \{0, 1\}^k$ là một mã có ít nhất một từ, và cho trước một bộ kiểm tra phép gán với $q \geq 2$ bit và độ mạnh $\rho \leq 1$. Với mỗi $\tau > 0$ có một số $M$ và một mã $C$ gồm một từ $(a, a, \dots, a, \pi_a)$ cho mỗi $a \in C_0$, với $M$ bản sao của $a$, sao cho các điều sau đây đúng. Phần bổ sung $\pi_a$ chiếm nhiều nhất tỉ lệ $\tau$ của từ. Một phép kiểm tra ngẫu nhiên với $q$ chữ cái chấp nhận mọi từ của $C$, và bác bỏ một từ ở khoảng cách tương đối $\eta$ tới $C$ với xác suất ít nhất là $\frac{\rho}{2} (\eta - \tau)$.
:::

::: proof
Lấy bộ kiểm tra cho một mạch chấp nhận đúng các từ thuộc $C_0$. Với $a \in C_0$, gọi $\pi_a$ là một chứng minh bổ sung có độ dài $N$ thỏa mãn mọi ràng buộc cho $a$, và chọn $M \geq \frac{N}{\tau k}$. Với một từ $(b_1, \dots, b_M, \pi)$, phép kiểm tra tung một đồng xu. Nếu được mặt ngửa, phép kiểm tra lấy một $i \leq M$ và một vị trí $j \leq k$ theo phân phối đều, rồi so sánh các chữ cái của $b_1$ và $b_i$ tại $j$. Nếu được mặt sấp, phép kiểm tra lấy một ràng buộc của bộ kiểm tra theo phân phối đều và kiểm tra ràng buộc này trên $(b_1, \pi)$.

Gọi $\alpha$ là trung bình của khoảng cách tương đối giữa $b_i$ và $b_1$, và gọi $\alpha'$ là khoảng cách tương đối từ $b_1$ tới một từ gần nhất $a \in C_0$. Phép kiểm tra bác bỏ với xác suất ít nhất là $\frac12 (\alpha + \rho \alpha') \geq \frac{\rho}{2} (\alpha + \alpha')$. Thay mọi $b_i$ bằng $a$ và thay $\pi$ bằng $\pi_a$. Việc này thay đổi nhiều nhất tỉ lệ $\alpha + \alpha'$ các chữ cái trong các bản sao, và phần cuối chiếm nhiều nhất tỉ lệ $\tau$ của tất cả các chữ cái. Vậy $\eta \leq \alpha + \alpha' + \tau$.
:::

Vậy với số câu hỏi là một hằng số, ta có thể kiểm tra một mã mà mỗi từ bắt đầu bằng một đoạn dài lặp lại một từ của một mã $C_0$ *bất kỳ*. Khoảng cách tương đối của $C$ ít nhất bằng $1 - \tau$ lần khoảng cách tương đối của $C_0$. Với bộ kiểm tra của ta từ @lem:pcpg-tester, phần $\pi_a$ có độ dài hàm mũ, và $M$ lớn. Một bộ kiểm tra có các chứng minh bổ sung ngắn cho ta một mã ngắn có một phép kiểm tra cục bộ. Năm 2008, E. Ben-Sasson và M. Sudan đưa ra các mã biến $n$ bit thành $n \cdot \mathrm{polylog}(n)$ bit và có một phép kiểm tra với $\mathrm{polylog}(n)$ câu hỏi [@bensassonsudan2008].

::: check chk:pcpg-link-codes
1. Một từ của mã Hadamard ứng với một thông điệp có $30$ bit có bao nhiêu chữ cái?
2. Trong chứng minh của @prop:pcpg-tester-code, việc lặp lại làm cho $\pi_a$ chỉ là một phần nhỏ của từ. Điều gì có thể xảy ra nếu không lặp lại?
:::
