---
title: "Hai tên cho hai thứ"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/01-mltt-opening.md
source_hash: "9fa8bbb3"
translator: agent
reviewed_by: ""
---

Kiểu $\mathbf{2}$ có hai phần tử, $0_{\mathbf{2}}$ và $1_{\mathbf{2}}$. Một cách ghép $\mathbf{2}$ với chính nó đưa mỗi phần tử tới một phần tử, và đưa các phần tử khác nhau tới các phần tử khác nhau. Có hai cách ghép. Cách thứ nhất giữ mỗi phần tử ở nguyên chỗ của nó. Cách thứ hai, *phép đổi chỗ*, đưa $0_{\mathbf{2}}$ tới $1_{\mathbf{2}}$ và đưa $1_{\mathbf{2}}$ tới $0_{\mathbf{2}}$. @fig:mltt-swap vẽ cả hai.

Trong lý thuyết tập hợp, tập $\{0, 1\}$ bằng chính nó, và sự kiện này không mang thêm nội dung nào. Phát biểu $\{0, 1\} = \{0, 1\}$ là đúng. Một chứng minh của nó là một lý do để tin nó chứ không phải một đối tượng của lý thuyết, và lý thuyết không phân biệt được hai chứng minh. Hai song ánh của $\{0, 1\}$ là một chuyện khác, một tập gồm hai hàm mà đẳng thức trên không nhìn thấy.

Trong lý thuyết kiểu của cuốn sách này, một đẳng thức là một kiểu, và một chứng minh của đẳng thức là một phần tử của kiểu đó. Vì vậy ta có thể hỏi kiểu $\mathbf{2} = \mathbf{2}$ có bao nhiêu phần tử. Hai vế là các kiểu, được xem như các phần tử của một vũ trụ (@sec:mltt-universes). Tiên đề đơn trị của Chương 4 cho câu trả lời: các phần tử của $\mathbf{2} = \mathbf{2}$ tương ứng với hai cách ghép. Một chứng minh của $\mathbf{2} = \mathbf{2}$ nói “giữ nguyên mỗi phần tử”, còn chứng minh kia nói “đổi chỗ”. Hai chứng minh này là hai phần tử khác nhau của kiểu đó.

Chương này không chứng minh kết quả đếm trên. Nó dựng ngôn ngữ mà trong đó câu hỏi có nghĩa. Từ @sec:mltt-judgements đến @sec:mltt-universes là các kiểu và các quy tắc của chúng. @sec:mltt-identity đưa ra kiểu đồng nhất và hàm khử của nó, quy nạp đường. @sec:mltt-axioms liệt kê một lần cho cả cuốn sách điều gì là quy tắc, điều gì là tiên đề và điều gì không bao giờ được giả thiết. @sec:mltt-logic đọc lôgic trong các kiểu.

Một chủ đề đi suốt cả chương: lý thuyết này có hai loại đẳng thức. Phép đổi chỗ đã cho thấy cả hai. Ta định nghĩa nó bằng các giá trị của nó trên hai phần tử,

$$ \mathrm{exch}(0_{\mathbf{2}}) := 1_{\mathbf{2}}, \qquad \mathrm{exch}(1_{\mathbf{2}}) := 0_{\mathbf{2}}. $$

Khi đó $\mathrm{exch}(\mathrm{exch}(0_{\mathbf{2}}))$ được tính thành $\mathrm{exch}(1_{\mathbf{2}})$ rồi thành $0_{\mathbf{2}}$. Đây là một *đẳng thức phán đoán*, viết là $\mathrm{exch}(\mathrm{exch}(0_{\mathbf{2}})) \equiv 0_{\mathbf{2}}$. Một chương trình kiểm tra nó bằng cách tính, và không cần chứng minh nào. Với một biến $x : \mathbf{2}$, hạng thức $\mathrm{exch}(\mathrm{exch}(x))$ không tính tiếp được, vì định nghĩa còn chờ một trong hai phần tử. Ở đây ta chứng minh $\mathrm{exch}(\mathrm{exch}(x)) = x$ bằng cách xét các trường hợp của $x$, và chứng minh đó là một phần tử của một kiểu đồng nhất, tức một *đường*. @sec:mltt-data viết đầy đủ chứng minh này.

::: check chk:mltt-opening

1. Hãy đếm số cách ghép một kiểu có ba phần tử với chính nó.
2. Một hàm $f : \mathbf{2} \to \mathbf{2}$ được cho bởi cặp giá trị $(f(0_{\mathbf{2}}), f(1_{\mathbf{2}}))$. Hãy liệt kê bốn hàm theo cách này, và đánh dấu hai hàm là cách ghép.
3. Hãy tính $\mathrm{exch}(\mathrm{exch}(1_{\mathbf{2}}))$ từng bước. Mỗi bước dùng dòng nào của định nghĩa?
:::
