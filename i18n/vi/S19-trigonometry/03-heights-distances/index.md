---
title: "Chiều cao và khoảng cách"
source: content/S19-trigonometry/03-heights-distances/index.md
source_hash: "be18e364"
translator: agent
reviewed_by: ""
---

Một ngọn tháp đứng ở bờ bên kia của một con sông (@fig:hgt-opening). Bạn không thể qua sông, và bạn không thể leo lên tháp. Bạn có tìm được chiều cao của nó không? Thước dây không với tới. Nhưng bạn có thể đo các góc từ chỗ bạn đứng, và bạn có thể đo khoảng cách dọc theo bờ của mình. Nhờ sin, côsin và tang, các phép đo này cho ta chiều cao của tháp và chiều rộng của sông.

::: figure fig:hgt-opening {fig=s19-hgt-opening width=0.9}
Một ngọn tháp ở bờ bên kia của một con sông. Từ điểm $A$ ở bờ bên này, đỉnh tháp được nhìn thấy dưới góc $\alpha$ so với mặt đất. Chiều cao $h$ và chiều rộng của sông chưa biết.
:::

Đây là ứng dụng lâu đời nhất của lượng giác. Người đo đạc tìm chiều cao của núi và chiều rộng của sông theo cách này, người đi biển tìm vị trí của mình trên biển, và các nhà thiên văn đã đo kích thước của Trái Đất từ một đỉnh núi. Trong chương này, mọi bài toán đều quy về tam giác vuông, mà Chương 1 đã dạy bạn cách giải. Các kỹ năng mới là vẽ một hình rõ ràng từ lời của đề bài, tìm các tam giác vuông trong hình, và quyết định những độ dài và những góc nào bạn đo được.

::: note {for=teachers}
Mục 1 định nghĩa góc nâng và góc hạ, và cho thấy cách đo chúng bằng thước đo góc và một sợi chỉ. Mục này cũng chứng minh rằng góc nâng từ $B$ tới $A$ bằng góc hạ từ $A$ tới $B$. Mục 2 tìm một chiều cao mà ta không tới được chân của nó, từ hai góc và một khoảng cách, và bàn về cách các sai số trong góc ảnh hưởng tới đáp số. Mục 3 giới thiệu phương vị và các phần của một hành trình về phía đông và về phía bắc. Mục 4 giải các bài toán trong không gian, với các tam giác vuông trong những mặt phẳng khác nhau, và kết thúc với kích thước của Trái Đất. Cả chương chỉ làm việc với góc nhọn. Định lý sin của Chương 4 cho một lời giải thứ hai cho nhiều bài toán trong số này.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. vẽ hình từ một bài toán bằng lời, đánh dấu các góc vuông, và tìm các tam giác vuông trong hình;
2. dùng góc nâng và góc hạ, và đo chúng bằng một dụng cụ đơn giản;
3. tìm một chiều cao mà bạn không tới được chân của nó, từ hai góc và một khoảng cách;
4. dùng phương vị để mô tả hướng, và tìm khoảng cách và phương vị ở cuối một hành trình có hai phần;
5. giải các bài toán trong không gian với các tam giác vuông trong hai mặt phẳng.

## Trước khi bắt đầu

Từ Chương 1, bạn cần ba tỉ số (@def:rtt-trig) và cách giải tam giác vuông (@sec:rtt-solve). Từ Chương 2, bạn cần giá trị chính xác của các góc đặc biệt (@prop:spa-values). Từ S16, bạn cần các góc so le trong tạo bởi hai đường thẳng song song (@thm:pll-parallel-alternate), định lý Pythagore (@thm:pyt-similar) và tính chất tiếp tuyến của đường tròn vuông góc với bán kính (@thm:cir-tangent-radius). Bạn cần một máy tính cầm tay ở chế độ độ.
