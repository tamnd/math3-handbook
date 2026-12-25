---
title: Ba tích
source: content/F14-monoidal-categories/01-monoidal-categories/01-mnct-opening.md
source_hash: "988b4688"
translator: agent
reviewed_by: ""
---

Có thể nhân các tập hợp, các không gian vectơ và các hàm tử. Cần nói gì về các tích này để một chứng minh cho một trong số chúng cũng là chứng minh cho tất cả?

## Tập hợp

Cho $X = Y = Z = \{0, 1\}$. Tập $(X \times Y) \times Z$ có phần tử $((0, 1), 1)$, với thành phần thứ nhất là một cặp. Tập $X \times (Y \times Z)$ có phần tử $(0, (1, 1))$, với thành phần thứ nhất là một số. Vậy hai tập không bằng nhau. Ánh xạ
$$ \alpha \colon (X \times Y) \times Z \to X \times (Y \times Z) , \qquad ((x, y), z) \mapsto (x, (y, z)) , $$ {#eq:mnct-alpha-sets}
là một song ánh. Với một điểm $1 = \{\ast\}$, ta cũng có các song ánh $1 \times X \to X$, $(\ast, x) \mapsto x$, và $X \times 1 \to X$, $(x, \ast) \mapsto x$.

Gọi $p_n$ là số cách đặt dấu ngoặc cho $n$ nhân tử. Tích được lập sau cùng chia các nhân tử thành $k$ nhân tử đầu và $n - k$ nhân tử cuối. Vậy $p_1 = 1$ và
$$ p_n = p_1 p_{n-1} + p_2 p_{n-2} + \dots + p_{n-1} p_1 . $$
Từ đó $p_2 = 1$, $p_3 = 1 + 1 = 2$, $p_4 = 2 + 1 + 2 = 5$ và $p_5 = 5 + 2 + 2 + 5 = 14$. Vậy năm tập có 14 tích, và nhiều đường đi gồm các ánh xạ $\alpha$ dẫn từ tích này sang tích khác. Mọi đường đi có cho cùng một kết quả không?

## Không gian vectơ

Cho $U$, $V$ và $W$ là các không gian vectơ trên một trường $K$. Các không gian $(U \otimes V) \otimes W$ và $U \otimes (V \otimes W)$ cũng khác nhau. Ánh xạ
$$ \alpha \colon (u \otimes v) \otimes w \mapsto u \otimes (v \otimes w) $$
là một đẳng cấu. A2 chứng minh điều này cho các không gian hữu hạn chiều (@thm:tp-isomorphisms), và lập luận cho song môđun trong @sec:mnct-examples bao gồm mọi không gian. Có lý do nào để chọn ánh xạ này không? Ánh xạ $-\alpha$ với $(u \otimes v) \otimes w \mapsto -u \otimes (v \otimes w)$ cũng là một đẳng cấu. Nó cũng không cần phép chọn cơ sở nào.

Bốn nhân tử cho thấy sự khác nhau. Ta có thể đi từ $((U \otimes V) \otimes W) \otimes X$ tới $U \otimes (V \otimes (W \otimes X))$ bằng hai bước hoặc bằng ba bước (@fig:mcc-pentagon). Với $\alpha$, cả hai đường đi cho cùng một ánh xạ. Với $-\alpha$, đường ngắn có dấu $(-1)^2 = 1$ và đường dài có dấu $(-1)^3 = -1$. Nếu $1 \neq -1$ trong $K$ và mọi không gian đều khác không, thì hai kết quả khác nhau. Vậy một đẳng cấu tự nhiên là chưa đủ. Ta còn phải đòi hỏi một đẳng thức trên bốn nhân tử.

## Hàm tử

Cho $F$, $G$ và $H$ là các hàm tử từ một phạm trù $\mathcal{C}$ tới chính nó. Tích của chúng là hợp thành. Cả $(F \circ G) \circ H$ và $F \circ (G \circ H)$ đều gửi một vật $X$ tới $F(G(H(X)))$, và chúng cũng trùng nhau trên các cấu xạ. Vậy hai hàm tử bằng nhau, và dấu ngoặc không có ý nghĩa gì. Vật đơn vị là hàm tử đồng nhất, và $1 \circ F = F = F \circ 1$ đúng tuyệt đối.

## Một phát biểu ở ba nơi

Sau đây là một sự kiện đúng trong cả ba trường hợp. Hai ánh xạ từ tập một điểm tới chính nó giao hoán, vì chỉ có một ánh xạ như thế. Hai ánh xạ tuyến tính $K \to K$ giao hoán, vì chúng là các phép nhân với vô hướng. Hai phép biến đổi tự nhiên từ hàm tử đồng nhất tới chính nó cũng giao hoán: với $\sigma, \tau \colon 1_{\mathcal{C}} \Rightarrow 1_{\mathcal{C}}$, hình vuông tự nhiên của $\sigma$ cho cấu xạ $\tau_X \colon X \to X$ nói rằng $\sigma_X \circ \tau_X = \tau_X \circ \sigma_X$.

Mỗi lần, phát biểu nói về các tự đồng cấu của vật đơn vị của tích. Để có một chứng minh chung, ta cần một danh sách tiên đề ngắn, đúng trong mỗi ví dụ và đủ mạnh cho mọi ví dụ.

::: check chk:mnct-opening
1. Viết năm cách đặt dấu ngoặc cho bốn nhân tử $a$, $b$, $c$, $d$. Từ $((ab)c)d$, bạn có thể tới những cách nào trong số đó bằng một bước dời một cặp dấu ngoặc sang phải?
2. Tính $p_6$.
3. Với những số $c \in K$ nào thì hai đường đi của ngũ giác cho cùng một ánh xạ khi thay $\alpha$ bằng $c \alpha$?
:::
