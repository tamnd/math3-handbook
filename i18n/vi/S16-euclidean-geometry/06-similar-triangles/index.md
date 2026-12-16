---
title: "Tam giác đồng dạng và định lý Thales"
source: content/S16-euclidean-geometry/06-similar-triangles/index.md
source_hash: "15aa1c10"
translator: agent
reviewed_by: ""
---

Một câu chuyện xưa kể rằng Thales xứ Miletus đã đo chiều cao của Đại Kim tự tháp mà không cần trèo lên. Ông cắm thẳng đứng một cây gậy xuống cát và chờ. Khi bóng của cây gậy dài bằng cây gậy, ông đo bóng của kim tự tháp. Vào lúc đó, bóng của kim tự tháp, tính từ tâm của đáy, dài bằng chiều cao của kim tự tháp (@fig:smr-opening). Các ghi chép cổ không nói ông đã đo đến tâm của đáy bằng cách nào. Một phiên bản sau này của câu chuyện dùng một thời điểm bất kỳ trong ngày: chiều cao của kim tự tháp so với bóng của nó bằng chiều cao của cây gậy so với bóng của cây gậy.

::: figure fig:smr-opening {fig=s16-smr-opening width=0.83}
Các tia nắng mặt trời song song với nhau. Kim tự tháp cao $H$ có bóng dài $L$, đo từ tâm của đáy, và cùng lúc đó cây gậy cao $h$ có bóng dài $\ell$. Khi đó $H : L = h : \ell$.
:::

Vì sao cách này đúng? Hai tia nét đứt song song với nhau, còn kim tự tháp và cây gậy đều đứng vuông góc với mặt đất. Vậy hai tam giác vuông có các góc bằng nhau, và câu chuyện khẳng định rằng khi đó các cạnh của chúng có cùng tỉ số. Ở S12, Chương 6, bạn đã gặp các hình đồng dạng qua phép vị tự, và bạn đã dùng sự kiện này. Trong chương này, ta chứng minh nó.

Mọi thứ đều dựa trên định lý Thales: một đường thẳng song song với một cạnh của tam giác thì cắt hai cạnh còn lại theo cùng một tỉ số. Định lý về các đoạn chắn bằng nhau ở Chương 5 cho ta điều này khi tỉ số là một phân số. Mục 1 chứng minh nó với mọi tỉ số bằng diện tích của các tam giác. Mục 2 đến Mục 4 chứng minh định lý đảo, định nghĩa hai tam giác đồng dạng và chứng minh ba trường hợp g.g, c.g.c và c.c.c. Mục 5 đo chiều cao và khoảng cách, và chứng minh định lý đường phân giác. Mục 6 chỉ ra rằng diện tích thay đổi theo bình phương của tỉ số.

Từ chương này trở đi, phần lớn các chứng minh được viết bằng câu văn. Mỗi câu vẫn chứa lý do của nó, và bạn có thể biến nó thành một chứng minh hai cột nếu muốn.

## Mục tiêu

Sau chương này, bạn có thể:

1. phát biểu và chứng minh định lý Thales và định lý đảo của nó, và dùng chúng để tìm độ dài;
2. chia một đoạn thẳng theo một tỉ số cho trước bằng thước thẳng và compa;
3. nói hai tam giác đồng dạng nghĩa là gì, và chỉ ra sự tương ứng giữa các đỉnh và tỉ số đồng dạng;
4. chứng minh hai tam giác đồng dạng theo trường hợp g.g, c.g.c hoặc c.c.c, và giải thích vì sao c.c.g và dấu hiệu các góc bằng nhau cho các đa giác khác không đúng;
5. tìm chiều cao và khoảng cách bằng tam giác đồng dạng, và chứng minh định lý đường phân giác;
6. chứng minh rằng diện tích của hai tam giác đồng dạng có tỉ số $k^2$.

## Trước khi bắt đầu

Từ cuốn sách này, bạn cần tiên đề thước thẳng (@def:prf-axiom-ruler). Bạn cần các trường hợp bằng nhau c.g.c, g.c.g và c.c.c của tam giác (@def:cgr-axiom-sas, @thm:cgr-asa và @thm:cgr-sss), các góc tạo bởi đường thẳng song song (@thm:pll-parallel-alternate) và các hệ quả của tổng các góc (@cor:pll-angle-facts). Từ Chương 4, bạn cần sự kiện hai góc bằng nhau cho hai cạnh bằng nhau (@thm:iso-converse), và từ Chương 5, các tính chất của hình bình hành (@thm:pgm-properties) và định lý về các đoạn chắn bằng nhau (@thm:pgm-equal-intercepts). Từ S7, Chương 7, bạn cần diện tích tam giác, bằng một nửa tích của đáy và chiều cao. Từ S9, bạn cần tỉ số và tỉ lệ thức.

::: note {for=teachers}
Chương này dựa trên một định lý duy nhất, định lý Thales (@thm:smr-intercept). Ta chứng minh nó như Euclid đã làm, bằng diện tích của các tam giác và công thức của S7, Chương 7. Chương 10 chứng minh công thức đó từ các tiên đề diện tích, nên thứ tự này an toàn. @rem:smr-not-fractions giải thích vì sao ta không dừng lại ở chứng minh bằng các đoạn chắn bằng nhau của Chương 5: chứng minh đó chỉ bao quát các tỉ số là phân số. Ba trường hợp đồng dạng đều dùng một phương pháp: đặt một bản sao của tam giác nhỏ vào bên trong tam giác lớn, tại một đỉnh chung. Học sinh đã theo dõi phương pháp này một lần ở @thm:smr-aa thường có thể tự viết chứng minh của @thm:smr-sas và @thm:smr-sss. Các lỗi hay gặp nhất là ghép sai các đỉnh tương ứng (@pit:smr-matching) và dùng tỉ số $AD : DB$ thay cho $AD : AB$ khi tính cạnh thứ ba (@pit:smr-wrong-ratio). Mục 5 hợp với một buổi học ngoài trời, với một cây thước mét và một thước dây.
:::
