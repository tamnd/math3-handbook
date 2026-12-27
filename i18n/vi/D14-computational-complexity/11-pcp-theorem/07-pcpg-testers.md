---
title: "Bộ kiểm tra cho một mạch nhỏ"
source: content/D14-computational-complexity/11-pcp-theorem/07-pcpg-testers.md
source_hash: "4b989a2e"
translator: agent
reviewed_by: ""
---

Trong mục trước, bộ kiểm chứng biết hệ phương trình và muốn biết liệu hệ có nghiệm hay không. Bây giờ có người còn cho ta một từ $a$, và ta hỏi một mạch có chấp nhận chính từ *này* hay không. Ta chỉ muốn đọc vài bit của $a$. Khi đó không thể phân biệt một từ nằm sát một từ được chấp nhận với chính từ được chấp nhận đó. Vì vậy ta đòi hỏi ít hơn: những từ ở xa mọi từ được chấp nhận phải bị bác bỏ.

## Ở xa các từ được chấp nhận

*Khoảng cách tương đối* của hai từ có độ dài $k$ là tỉ lệ các vị trí mà tại đó hai từ khác nhau. Cho $C$ là một mạch có $k \geq 1$ đầu vào. Từ $a \in \{0, 1\}^k$ là *$\delta$-xa* đối với $C$ nếu khoảng cách tương đối từ $a$ tới mỗi từ mà $C$ chấp nhận ít nhất là $\delta$. Nếu $C$ không chấp nhận từ nào, thì mỗi $a$ đều là $1$-xa.

::: definition def:pcpg-tester (Bộ kiểm tra phép gán) {lean="none: Mathlib chưa có mạch Boole"}
Cho $q \geq 1$ và $\rho > 0$. Một [[assignment-tester|**bộ kiểm tra phép gán**]] với $q$ bit và độ mạnh $\rho$ là một thuật toán. Từ một mạch $C$ có $k \geq 1$ đầu vào, thuật toán tính một độ dài $N \geq 1$ và một danh sách gồm $R \geq 1$ ràng buộc. Mỗi ràng buộc có $q$ vị trí trong một từ $(a, \pi)$ với $a \in \{0, 1\}^k$ và $\pi \in \{0, 1\}^N$, cùng một bảng các câu trả lời được chấp nhận. Từ $\pi$ là *chứng minh bổ sung*. Với mỗi mạch $C$ và mỗi $a \in \{0, 1\}^k$, các điều sau đây đúng.

1. Nếu $C(a) = 1$, thì có một $\pi$ sao cho $(a, \pi)$ thỏa mãn mọi ràng buộc.
2. Nếu $a$ là $\delta$-xa đối với $C$ với $0 < \delta \leq 1$, thì với *mỗi* $\pi$, từ $(a, \pi)$ vi phạm ít nhất tỉ lệ $\rho \, \delta$ các ràng buộc.
:::

Các số $q$ và $\rho$ thuộc về thuật toán và như nhau với mọi mạch. Định nghĩa không giới hạn $N$, $R$ và thời gian chạy. Ta chỉ áp dụng một bộ kiểm tra cho các mạch trong một danh sách hữu hạn. @fig:pcpg-tester cho thấy các phần của bộ kiểm tra mà ta dựng ngay sau đây.

::: figure fig:pcpg-tester {fig=d14-pcpg-tester width=0.95}
Bộ kiểm tra của @lem:pcpg-tester. Mỗi ràng buộc đọc mười bit: một bit trong từ $a$ và chín bit trong chứng minh bổ sung.
:::

::: lemma lem:pcpg-tester (Một bộ kiểm tra với mười bit) {lean="none: dùng phép kiểm tra tính tuyến tính và các mạch, chưa có trong Mathlib"}
Có một bộ kiểm tra phép gán với $q = 10$ bit và độ mạnh $\rho = \frac{1}{20}$. Các số $N$ và $R$ chỉ phụ thuộc vào số đầu vào và số cổng của mạch.
:::

::: proof
*Cách dựng.* Giả sử $C$ có $k$ đầu vào và $s_0$ cổng. Nếu $s_0 = 0$, hãy thêm một cổng không được dùng đến. @prop:pcpg-quadratic cho ta một hệ gồm $m = s_0 + 1$ phương trình với $s = k + s_0$ biến, trong đó $k$ biến đầu tiên là các bit của đầu vào. Chứng minh bổ sung gồm hai bảng $f$ và $g$ của @sec:pcpg-exponential, nên $N = 2^s + 2^{s^2}$.

Có một ràng buộc cho mỗi cách chọn các đồng xu $y, y', B, B', c$ và một vị trí $i \in \{1, \dots, k\}$, nên $R = k \cdot 2^{2s + 2s^2 + m}$. Ràng buộc này đọc tám bit của @sec:pcpg-exponential, bit $f(y + e_i)$ và bit $a_i$, trong đó $e_i$ là từ có đúng một chữ số $1$ ở vị trí $i$. Ràng buộc chấp nhận nếu các Phép kiểm tra từ 1 đến 3 chấp nhận và

4. *Đầu vào:* $f(y + e_i) + f(y) = a_i$.

*Phần 1.* Giả sử $C(a) = 1$. Lấy nghiệm $z$ của hệ có phần đầu là $a$, và lấy các bảng trung thực. Khi đó $f(y + e_i) + f(y) = z_i = a_i$.

*Phần 2.* Giả sử $a$ là $\delta$-xa đối với $C$, và lấy hai bảng bất kỳ. Một ràng buộc có phân phối đều cho các đồng xu có phân phối đều và một $i$ có phân phối đều, độc lập với các đồng xu đó. Như trong chứng minh của @lem:pcpg-long-proof, có các trường hợp sau, với $\theta = \frac{1}{20}$.

- Một trong hai bảng có khoảng cách ít nhất là $\theta$ tới các hàm tuyến tính. Khi đó Phép kiểm tra 1 bác bỏ với xác suất ít nhất là $\frac{1}{20}$.
- Trong trường hợp còn lại, $f$ gần với $y \mapsto u \cdot y$ và $g$ gần với $B \mapsto w \cdot B$. Nếu $w \neq u u^T$, hoặc nếu $u$ không phải là nghiệm của hệ, thì Phép kiểm tra 2 hoặc Phép kiểm tra 3 bác bỏ với xác suất ít nhất là $\frac{1}{20}$.
- Bây giờ giả sử $u$ là một nghiệm. Khi đó $C$ chấp nhận từ $(u_1, \dots, u_k)$. Vậy $a_i \neq u_i$ với ít nhất tỉ lệ $\delta$ các chỉ số $i$. Với mỗi $i$ như vậy, ta có $f(y + e_i) + f(y) = u_i$ với xác suất ít nhất là $1 - 2 \theta$, theo @lem:pcpg-correct. Phép kiểm tra 4 bác bỏ với xác suất ít nhất là $\frac{9}{10} \delta$.

Nếu $C$ không chấp nhận từ nào, thì trường hợp cuối không xảy ra. Vì $\delta \leq 1$, xác suất bác bỏ ít nhất là $\frac{\delta}{20}$ trong mọi trường hợp.
:::

::: example ex:pcpg-tester-size (Kích thước của một bộ kiểm tra nhỏ)
Cho $C$ là một cổng AND, nên $k = 2$ và $s_0 = 1$. Khi đó $s = 3$ và $m = 2$. Chứng minh bổ sung có $2^3 + 2^9 = 520$ bit. Số ràng buộc là $2 \cdot 2^{6 + 18 + 2} = 134\,217\,728$. Với một mạch có hai đầu vào và mười cổng, số ràng buộc là $2^{324}$, một số có $98$ chữ số. Phần chính của số mũ là $2 s^2$.
:::

## Hai đỉnh cho mỗi ràng buộc

Mục tiếp theo cần các ràng buộc trên hai đỉnh. Bước chuyển này giống như trong @ex:pcpg-formula-graph. Đặt $\Sigma_0 = \{0, 1\}^{10}$, một bảng chữ cái có $1024$ chữ cái. Từ danh sách các ràng buộc cho $C$, ta lập một đồ thị ràng buộc $T_C$ trên $\Sigma_0$.

- Đồ thị có một *đỉnh bit* cho mỗi vị trí trong $k + N$ vị trí của $(a, \pi)$. Bit đầu tiên của chữ cái tại đỉnh này là bit ở vị trí đó, còn các bit khác bị bỏ qua.
- Đồ thị có một *đỉnh kiểm tra* cho mỗi ràng buộc trong $R$ ràng buộc. Chữ cái tại đỉnh này đề xuất mười câu trả lời.
- Đồ thị có mười cạnh cho mỗi ràng buộc, nối đỉnh kiểm tra của ràng buộc với mười vị trí của ràng buộc đó. Nếu một vị trí xuất hiện hai lần trong danh sách, thì có hai cạnh song song. Cạnh thứ $h$ được thỏa mãn nếu ràng buộc chấp nhận mười câu trả lời được đề xuất và câu trả lời thứ $h$ là bit ở vị trí tương ứng.

::: lemma lem:pcpg-tester-graph (Bộ kiểm tra dưới dạng đồ thị ràng buộc) {lean="none: dùng các mạch và đồ thị ràng buộc, chưa có trong Mathlib"}
Đồ thị $T_C$ có $10 R$ cạnh và không có khuyên. Cho $a \in \{0, 1\}^k$.

1. Nếu $C(a) = 1$, thì có một phép gán không vi phạm cạnh nào và có các bit của $a$ tại $k$ đỉnh bit đầu tiên.
2. Nếu $a$ là $\delta$-xa đối với $C$, thì mỗi phép gán có các bit của $a$ tại $k$ đỉnh bit đầu tiên vi phạm ít nhất tỉ lệ $\frac{\delta}{200}$ các cạnh.
:::

::: proof
Đối với Phần 1, hãy lấy chứng minh bổ sung của @lem:pcpg-tester và các câu trả lời đúng. Đối với Phần 2, giả sử phép gán có từ $(a, \pi)$ tại các đỉnh bit. Có ít nhất $\frac{\delta}{20} R$ ràng buộc bác bỏ $(a, \pi)$. Nếu cả mười cạnh của một ràng buộc như vậy đều được thỏa mãn, thì các câu trả lời được đề xuất sẽ là các bit đúng, và ràng buộc sẽ chấp nhận chúng. Vậy ít nhất $\frac{\delta}{20} R$ trong $10 R$ cạnh bị vi phạm.
:::

::: check chk:pcpg-testers
1. Một mạch chỉ chấp nhận từ $0000$. Từ $0011$ cách từ này bao xa, và ít nhất tỉ lệ nào các cạnh của $T_C$ bị vi phạm?
2. Một mạch chấp nhận mọi từ. Phần 2 của @def:pcpg-tester đòi hỏi điều gì?
3. Phép kiểm tra nào trong bốn phép kiểm tra đọc từ $a$?
:::
