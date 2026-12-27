---
title: "Dung lượng của kênh"
source: content/P5-information-theory/07-channel-capacity/index.md
source_hash: "cbad369d"
translator: agent
reviewed_by: ""
---

Một chiếc máy chữ cũ có 26 phím. Khi bạn gõ một phím, máy in ra chữ cái của phím đó hoặc chữ cái tiếp theo trong bảng chữ cái, mỗi trường hợp với xác suất $\frac12$. Sau Z lại đến A. Một người đọc trang giấy và muốn biết bạn đã gõ những phím nào. Với một lần gõ, bạn có thể cho bên đọc này biết bao nhiêu?

@fig:cpty-typewriter cho thấy một cách an toàn. Cứ hai phím thì chỉ dùng một phím. Khi đó không có hai phím nào có thể in ra cùng một chữ cái, nên bên đọc không bao giờ phải nghi ngờ. Có 13 phím như vậy, và một lần gõ mang $\log 13 = 3.70$ bit. Mười ba phím còn lại hoàn toàn không được dùng. Liệu một cách khéo léo dùng cả 26 phím có thể mang được nhiều hơn không?

::: figure fig:cpty-typewriter {fig=p5-cpty-typewriter width=1.0}
Một phần của máy chữ. Mỗi phím in ra chữ cái của chính nó hoặc chữ cái tiếp theo, mỗi trường hợp với xác suất $\frac12$. Các phím tô đậm A, C, E, G được chọn theo cách cứ hai phím lấy một phím. Không có hai phím nào trong số đó có thể in ra cùng một chữ cái.
:::

Câu trả lời là “không”, và chương này giải thích vì sao. Chiếc máy là một kênh: với mỗi đầu vào, máy cho một phân phối trên các đầu ra. Bên gửi chọn phân phối của đầu vào, và thông tin giữa đầu vào và đầu ra phụ thuộc vào lựa chọn này. Giá trị lớn nhất của thông tin đó là dung lượng của kênh. Một cận cho dung lượng phải đúng với mọi phân phối đầu vào cùng một lúc, và ta tìm được một phép kiểm tra làm việc này bằng một phép tính ngắn.

Hai câu hỏi dẫn đường cho chương. Làm thế nào để tìm phân phối đầu vào tốt nhất, và làm sao ta biết rằng phân phối đó là tốt nhất? Và điều gì xảy ra nếu ta dùng một kênh nhiều lần, hoặc dùng nhiều kênh cùng nhau? Mục cuối cùng đảo ngược bức tranh. Ở đó đầu vào chưa biết là một nguồn của một văn bản, và dung lượng là cái giá mà một bộ mã hóa phải trả vì không biết nguồn.

Trong chương này, dung lượng là một công thức. Dung lượng cũng là tốc độ lớn nhất của các mã có sai số nhỏ, và đó là chủ đề của Chương 8 và 9.

## Mục tiêu

Sau chương này bạn có thể:

- viết một kênh dưới dạng ma trận và tìm phân phối của đầu ra;
- nói được kênh không nhớ là gì, và vì sao phản hồi làm thay đổi công thức cho một từ;
- chứng minh rằng có một phân phối đầu vào tốt nhất, và kiểm tra xem một phân phối cho trước có phải là tốt nhất hay không bằng một điều kiện cho mỗi chữ cái;
- tính bằng tay dung lượng của các kênh thường gặp, và tính dung lượng của một kênh hữu hạn bất kỳ bằng một thuật toán có cận sai số đã được chứng minh;
- tính dung lượng của nhiều kênh mà bạn dùng song song hoặc dùng như một lựa chọn;
- nói được phần nào của dung lượng còn lại nếu không cho phép bất kỳ sai số nào;
- tính cái giá của việc không biết nguồn nào trong số hữu hạn nguồn đã viết ra một văn bản.

## Kiến thức cần có

Chương 1: @thm:entr-bounds, @def:entr-conditional, @thm:entr-chain-rule, @cor:entr-subadditivity, và @eq:entr-small dùng một lần. Chương 2: @def:mutu-divergence, @thm:mutu-nonnegative, @prop:mutu-forms, @thm:mutu-concave-convex, @prop:mutu-continuous, @thm:mutu-data-processing, @thm:mutu-divergence-processing, và @eq:mutu-cross dùng một lần. Các bài tập còn dùng @thm:mutu-contraction và @thm:mutu-pinsker. P1: @thm:jensen. N3: @thm:cpt-heine-borel, @prop:cpt-rm-sequential, @thm:mcont-extreme-value. Hai bài tập dùng đại số tuyến tính: các vectơ là độc lập tuyến tính nếu chỉ có tổng với mọi hệ số bằng 0 cho vectơ không, và hơn $m$ vectơ trong $\mathbb{R}^m$ không bao giờ độc lập tuyến tính. Phần nói về dung lượng không sai số dùng một đồ thị và một [[independent-set|tập độc lập]] gồm các đỉnh của đồ thị, theo D1.

Mọi bảng chữ cái đều hữu hạn và khác rỗng, $\log$ là lôgarit cơ số 2, và $\ln$ là lôgarit tự nhiên. Như trong Chương 2, một kênh $W$ từ $\mathcal{X}$ đến $\mathcal{Y}$ cho mỗi đầu vào $x$ một phân phối $W_x$ trên $\mathcal{Y}$ với $W_x(y) = W(y \mid x)$. Nếu đầu vào có phân phối $p$, thì đầu ra có phân phối $pW$, và $I(p, W)$ là thông tin giữa hai bên. Theo @eq:mutu-mean-divergence,
$$ I(p, W) = \sum_{x \in \mathcal{X}} p(x) \, D(W_x \,\Vert\, pW) . $$ {#eq:cpty-mean}
Ở đây và về sau, một số hạng với $p(x) = 0$ bằng $0$, kể cả khi độ phân kỳ của nó là $\infty$. Phân phối $\delta_x$ cho chữ cái $x$ xác suất 1.

Các chương trình nằm trong `examples/P5/capacity/`.
