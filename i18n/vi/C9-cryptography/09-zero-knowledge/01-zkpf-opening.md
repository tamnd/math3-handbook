---
title: "Chứng minh như những cuộc trao đổi"
source: content/C9-cryptography/09-zero-knowledge/01-zkpf-opening.md
source_hash: "b9d4ae0a"
translator: agent
reviewed_by: ""
---

Một chứng minh trong sách là một văn bản mà ai cũng kiểm tra được từng dòng, và nó thuyết phục mọi người đọc nó. Một chứng minh còn có thể là gì khác không? Giả sử Peggy khẳng định rằng hai đồ thị $G_0$ và $G_1$ không đẳng cấu. Victor tung một đồng xu một cách bí mật, đánh nhãn lại một cách ngẫu nhiên đồ thị $G_0$ hoặc $G_1$ mà đồng xu đã chọn, và đưa kết quả cho Peggy xem. Nếu Peggy luôn nói được đồ thị này đến từ đồ thị nào, thì hai đồ thị khác nhau. Nếu chúng đẳng cấu, đồ thị đã được đánh nhãn lại sẽ không mang dấu vết nào của đồng xu, và Peggy chỉ có thể đoán.

Chứng minh này là một cuộc trao đổi, và nó chỉ thuyết phục người đặt câu hỏi. Nó có thể thất bại với một xác suất nhỏ. Bù lại, nó có thể ngắn hơn nhiều so với mọi văn bản đã biết, và ở phần sau của chương này, nó có thể che giấu mọi thứ, trừ một điều: mệnh đề là đúng.

## Chứng minh tương tác

Một mệnh đề là một xâu $x$, và các mệnh đề đúng tạo thành một tập $L$ các xâu. Hai thuật toán trao đổi về $x$. Bên chứng minh $\mathcal{P}$ muốn thuyết phục bên kiểm chứng $\mathcal{V}$ rằng $x \in L$. Hai bên lần lượt gửi các thông điệp, mỗi bên với các lựa chọn ngẫu nhiên của riêng mình, và cuối cùng $\mathcal{V}$ chấp nhận hoặc bác bỏ. Ký hiệu $\langle \mathcal{P}, \mathcal{V} \rangle(x)$ là đầu ra của $\mathcal{V}$, một biến ngẫu nhiên nhận các giá trị chấp nhận và bác bỏ.

::: definition def:zkpf-interactive-proof (Chứng minh tương tác)
Một **chứng minh tương tác** cho một tập $L$ các xâu là một cặp $(\mathcal{P}, \mathcal{V})$ các thuật toán trao đổi thông điệp trên một đầu vào chung $x$. Ở đây $\mathcal{V}$ là thuật toán xác suất có thời gian chạy đa thức theo độ dài $\lvert x \rvert$. Cặp này có hai tính chất, với một hàm $\varepsilon$ của $\lvert x \rvert$ nhận giá trị trong $[0, 1)$.

1. Tính đầy đủ: với mọi $x \in L$, ta có $\Pr[\langle \mathcal{P}, \mathcal{V} \rangle(x) = \text{chấp nhận}] = 1$.
2. Tính đúng đắn: với mọi $x \notin L$ và mọi thuật toán $\mathcal{P}^*$, kể cả khi thời gian chạy của $\mathcal{P}^*$ không bị giới hạn, ta có $\Pr[\langle \mathcal{P}^*, \mathcal{V} \rangle(x) = \text{chấp nhận}] \le \varepsilon(\lvert x \rvert)$.

Số $\varepsilon$ là **sai số đúng đắn** của chứng minh.
:::

Bên kiểm chứng phải hiệu quả, vì nó đại diện cho một người kiểm tra. Bên chứng minh không bị giới hạn, nên nó có thể đại diện cho một người biết nhiều hơn bên kiểm chứng. Tính đầy đủ nói về bên chứng minh trung thực, còn tính đúng đắn nói về mọi bên chứng minh, trung thực hay không. Một chứng minh có sai số đúng đắn $\varepsilon = 1/2$ chỉ có ích sau khi được lặp lại, như ta thấy dưới đây.

Khi bên chứng minh hiệu quả, nó cần được giúp: một nhân chứng $w$ cho $x$, chẳng hạn một cách đánh nhãn lại cho hai đồ thị đẳng cấu. Khi đó $L$ là tập các $x$ có một nhân chứng trong một quan hệ cố định $R$, và $\mathcal{P}$ nhận $(x, w)$ với $(x, w) \in R$. Tính đúng đắn vẫn nói về mọi $\mathcal{P}^*$ và mọi $x \notin L$.

## Hai đồ thị không đẳng cấu

Ở đây các đồ thị có tập đỉnh $\{0, 1, \ldots, n - 1\}$. Một hoán vị $\pi$ của các đỉnh đưa một đồ thị $G$ tới đồ thị $\pi(G)$ có các cạnh $\pi(u)\pi(v)$ ứng với các cạnh $uv$ của $G$. Hai đồ thị đẳng cấu khi đồ thị này là ảnh của đồ thị kia qua một hoán vị $\pi$ nào đó (@def:graph-isomorphism). Ta viết một hoán vị dưới dạng danh sách $(\pi(0), \ldots, \pi(n - 1))$.

Chứng minh cho tính không đẳng cấu có một vòng gồm ba bước. Đầu vào chung là một cặp đồ thị $G_0, G_1$ có $n$ đỉnh.

1. Bên $\mathcal{V}$ rút một bit $b$ và một hoán vị $\pi$ của các đỉnh theo phân phối đều, rồi gửi $H = \pi(G_b)$.
2. Bên $\mathcal{P}$ trả lời bằng bit $b'$ sao cho $H$ đẳng cấu với $G_{b'}$. Nếu $H$ đẳng cấu với cả hai, nó trả lời 0.
3. Bên $\mathcal{V}$ chấp nhận nếu $b' = b$.

::: proposition prop:zkpf-non-isomorphism (Chứng minh cho hai đồ thị không đẳng cấu)
Nếu $G_0$ và $G_1$ không đẳng cấu, bên chứng minh trung thực làm cho $\mathcal{V}$ chấp nhận với xác suất 1. Nếu chúng đẳng cấu, mọi bên chứng minh $\mathcal{P}^*$ làm cho $\mathcal{V}$ chấp nhận với xác suất đúng bằng $1/2$.
:::

::: proof
Giả sử các đồ thị không đẳng cấu. Đồ thị $H = \pi(G_b)$ đẳng cấu với $G_b$. Đồ thị này không đẳng cấu với $G_{1-b}$, vì một đẳng cấu như vậy sẽ cho một đẳng cấu từ $G_b$ tới $G_{1-b}$. Vậy bên chứng minh trung thực trả lời $b' = b$.

Giả sử $G_1 = \tau(G_0)$ với một hoán vị $\tau$. Với $b = 1$ ta có $H = \pi(\tau(G_0)) = (\pi \circ \tau)(G_0)$. Ánh xạ $\pi \mapsto \pi \circ \tau$ là một song ánh của tập các hoán vị, nên $\pi \circ \tau$ có phân phối đều khi $\pi$ có phân phối đều. Do đó $H$ có phân phối của $\rho(G_0)$ với một $\rho$ có phân phối đều, với $b = 0$ cũng như với $b = 1$. Vậy $H$ độc lập với $b$. Câu trả lời $b'$ của $\mathcal{P}^*$ là một hàm của $H$ và của các lựa chọn ngẫu nhiên của $\mathcal{P}^*$, và các lựa chọn này cũng độc lập với $b$. Do đó, với $r$ chỉ các lựa chọn này,
$$ \Pr[b' = b] = \sum_{h, r} \Pr[H = h, R = r] \, \Pr[b = b'(h, r) \mid H = h, R = r] = \sum_{h, r} \Pr[H = h, R = r] \cdot \tfrac12 = \tfrac12 . $$
:::

Vậy chứng minh của mục này là một chứng minh tương tác cho tập các cặp đồ thị không đẳng cấu, với sai số đúng đắn $1/2$. Bên chứng minh trung thực cần quyết định tính đẳng cấu, và định nghĩa không đặt giới hạn nào cho thời gian của nó.

::: example ex:zkpf-path-star (Một vòng với một đồ thị đường đi và một đồ thị hình sao)
Gọi $G_0$ là đồ thị đường đi có các cạnh $01, 12, 23$ và $G_1$ là đồ thị hình sao có các cạnh $01, 02, 03$. Victor rút $b = 1$ và $\pi = (2, 0, 3, 1)$, và gửi $H = \pi(G_1)$ có các cạnh $\pi(0)\pi(1) = 20$, $\pi(0)\pi(2) = 23$ và $\pi(0)\pi(3) = 21$, tức là $02, 12, 23$. Peggy thấy đỉnh 2 có ba đỉnh kề. Đồ thị đường đi không có đỉnh nào bậc 3, nên Peggy trả lời $b' = 1$, và Victor chấp nhận. Ở đây các bậc là đủ. Với các cặp khác, Peggy có thể cần nhiều công sức hơn nhiều, và chứng minh cho phép điều đó.
:::

## Lặp lại

Hãy chạy vòng này $k$ lần, lần này sau lần kia, mỗi lần với một $b$ mới và một $\pi$ mới, và cho $\mathcal{V}$ chấp nhận nếu $b' = b$ trong cả $k$ vòng. Bên chứng minh trung thực vẫn thắng mọi vòng. Với các đồ thị đẳng cấu, cố định một bên chứng minh $\mathcal{P}^*$ bất kỳ và các thông điệp bất kỳ của $i - 1$ vòng đầu. Khi đó chứng minh của @prop:zkpf-non-isomorphism áp dụng được cho vòng $i$ với lịch sử này: bit $b_i$ là mới và có phân phối đều, và $H_i$ độc lập với bit này. Vậy khi biết các vòng trước, $\mathcal{P}^*$ thắng vòng $i$ với xác suất đúng bằng $1/2$, và thắng cả $k$ vòng với xác suất $2^{-k}$. Bốn mươi vòng đưa sai số xuống dưới $10^{-12}$.

Cùng lập luận này đúng cho mọi chứng minh tương tác có sai số đúng đắn $\varepsilon$. Trong vòng $i$, bên chứng minh gian lận với một lịch sử cố định cũng chỉ là một bên chứng minh nào đó cho cùng một $x \notin L$, nên bên này thắng vòng đó với xác suất không vượt quá $\varepsilon$. Lặp tuần tự $k$ lần cho sai số đúng đắn $\varepsilon^k$. Lặp song song, với cả $k$ vòng cùng một lúc, tiết kiệm thời gian. Với chứng minh cho đẳng cấu đồ thị ở mục sau, lặp song song giữ sai số $2^{-k}$ (@exr:zkpf-parallel), nhưng Mục 9.4 giải thích lặp song song có thể làm mất một tính chất khác như thế nào.

::: check chk:zkpf-opening
1. Trong chứng minh cho tính không đẳng cấu, $G_0$ và $G_1$ là cùng một đồ thị. Bên chứng minh trung thực đưa ra câu trả lời nào, và $\mathcal{V}$ chấp nhận thường xuyên đến mức nào?
2. Cần bao nhiêu vòng để đưa sai số đúng đắn của chứng minh xuống dưới $10^{-6}$?
3. Một bên kiểm chứng quên giữ bí mật $b$ và gửi bit này cùng với $H$. Tính chất nào của @def:zkpf-interactive-proof không còn đúng?
:::
