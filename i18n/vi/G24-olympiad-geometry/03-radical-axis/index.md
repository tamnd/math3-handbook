---
title: "Phương tích của một điểm và trục đẳng phương"
source: content/G24-olympiad-geometry/03-radical-axis/index.md
source_hash: "532a7545"
translator: agent
reviewed_by: ""
---

Hãy vẽ ba đường tròn sao cho cứ hai đường tròn thì cắt nhau tại hai điểm. Mỗi cặp đường tròn có một dây cung chung, nên có ba dây cung chung. Kéo dài chúng thành các đường thẳng. Trong mọi hình mà bạn vẽ, ba đường thẳng này cùng đi qua một điểm, hoặc song song với nhau, hoặc trùng nhau. Vì sao?

::: figure fig:rax-opening {fig=g24-rax-opening width=0.6}
Ba đường tròn, và ba đường thẳng đi qua các điểm chung của chúng. Ba đường thẳng cắt nhau tại một điểm $R$. Các đoạn tiếp tuyến kẻ từ $R$ đến ba đường tròn dài bằng nhau.
:::

Các góc của Chương 2 không trả lời được câu hỏi này. Các đầu mút của hai trong ba dây cung cùng nằm trên một đường tròn, nhưng các góc trong đường tròn đó không cho thấy đường thẳng thứ ba đi qua đâu. Câu trả lời đến từ độ dài. Với một điểm $P$ và một đường tròn, hãy lấy một đường thẳng đi qua $P$ và cắt đường tròn. Tích hai khoảng cách từ $P$ đến đường tròn, đo dọc theo đường thẳng này, không phụ thuộc vào đường thẳng. Nếu không kể dấu thì số này là phương tích của $P$ trong S16. Các điểm có cùng phương tích đối với hai đường tròn lấp đầy một đường thẳng, và khi hai đường tròn cắt nhau, đó là đường thẳng chứa dây cung chung. Ba đường thẳng như thế gặp nhau tại điểm có phương tích bằng nhau đối với cả ba đường tròn, và điều này trả lời câu hỏi.

@sec:rax-directed-lengths gắn dấu cho độ dài, để một công thức dùng được cho mọi vị trí của các điểm. @sec:rax-power nhắc lại phương tích và biến nó thành một tiêu chuẩn để bốn điểm cùng nằm trên một đường tròn. @sec:rax-axis nghiên cứu đường thẳng gồm các điểm có phương tích bằng nhau đối với hai đường tròn, còn @sec:rax-centre nghiên cứu điểm có phương tích bằng nhau đối với ba đường tròn. @sec:rax-coaxal nghiên cứu các họ đường tròn có chung một đường thẳng như thế. @sec:rax-olympiad dùng các công cụ này để giải hai bài toán của kỳ thi Olympic Toán học Quốc tế.

## Mục tiêu

Sau chương này, bạn có thể:

1. tính toán với độ dài đại số trên một đường thẳng, và tìm điểm chia một đoạn thẳng theo một tỉ số đại số cho trước;
2. tìm phương tích của một điểm dưới dạng tích của hai độ dài đại số, và dùng định lý đảo để chứng minh rằng bốn điểm cùng nằm trên một đường tròn hoặc một đường thẳng tiếp xúc với một đường tròn;
3. tìm trục đẳng phương của hai đường tròn ở mọi vị trí, và chứng minh rằng một điểm nằm trên trục đó;
4. dùng tâm đẳng phương để chứng minh rằng ba đường thẳng đồng quy, và tìm đường tròn trực giao với ba đường tròn;
5. mô tả ba loại họ đường tròn đồng trục và các điểm giới hạn của chúng;
6. viết một lời giải bài toán Olympic bằng phương tích của một điểm, với mọi trường hợp có các điểm trùng nhau.

## Kiến thức cần có

Bạn cần phương tích của một điểm trong S16 (@def:cir-power, @prop:cir-power), cùng với các định lý về dây cung và tiếp tuyến của chương đó (@thm:cir-chord-perp, @thm:cir-tangent-radius, @prop:cir-line-distance, @prop:cir-three-points). Bạn cũng cần cái thước của S16 (@prop:prf-between-numbers), định lý Pythagore và định lý đảo của nó (@thm:pyt-similar, @thm:pyt-converse), và định lý đường trung bình (@thm:pgm-midpoint). Từ Chương 1, bạn cần góc định hướng (@def:dan-directed-angle), tiêu chuẩn để bốn điểm cùng nằm trên một đường tròn (@thm:dan-concyclic) và tính chất của tiếp tuyến (@prop:dan-tangent). Một số chứng minh còn dùng @cor:cir-semicircle, @prop:cns-two-circles và bất đẳng thức tam giác (@thm:iso-triangle-inequality) của S16. Chúng cũng dùng định lý sin của S19 (@thm:law-sines-circle) và @prop:dan-signed của Chương 1.

::: note {for=teachers}
Chương này đổi công cụ từ góc sang độ dài. Chương 2 dùng góc để chứng minh các điểm cùng nằm trên một đường tròn; ở đây, chính kết luận đó đến từ một tích của các độ dài, còn tính đồng quy đến từ tâm đẳng phương. Hãy yêu cầu dùng độ dài đại số ngay từ đầu: chúng bỏ được các trường hợp của hình vẽ, giống như góc định hướng đã làm. @sec:rax-directed-lengths và @sec:rax-power mỗi mục vừa một buổi học, @sec:rax-axis và @sec:rax-centre chung một buổi, @sec:rax-coaxal một buổi, và @sec:rax-olympiad hai buổi. Một hoạt động tốt là để học sinh vẽ ba đường tròn bằng compa và tìm tâm đẳng phương trước khi đọc @sec:rax-centre. Coxeter và Greitzer [@coxeter1967] trình bày phương tích của một điểm, trục đẳng phương và các đường tròn đồng trục trong Chương 2 của họ, cũng với đoạn thẳng có hướng, và việc so sánh hai cách trình bày rất bổ ích.
:::
