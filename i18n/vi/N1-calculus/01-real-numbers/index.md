---
title: Số thực
source: content/N1-calculus/01-real-numbers/index.md
source_hash: "cff8e455"
translator: agent
reviewed_by: ""
---

Ở trường phổ thông, trục số là một đường liền. Mỗi điểm trên nó là một số, và mỗi số là một điểm. Các số hữu tỉ, tức các phân số $p/q$, trông như lấp kín đường thẳng: giữa hai số hữu tỉ bất kỳ luôn có một số thứ ba, và @fig:reals-number-line cho thấy chúng chen chúc trên mọi đoạn của đường thẳng. Nhưng chúng để lại những lỗ hổng. Đường chéo của hình vuông đơn vị có độ dài $\sqrt{2}$, và không phân số nào có bình phương bằng 2. Phóng to vùng gần 1.414, bạn thấy các phân số ở cả hai phía của $\sqrt{2}$, gần bao nhiêu tùy ý, nhưng không phân số nào nằm đúng tại $\sqrt{2}$.

::: figure fig:reals-number-line {fig=n1-number-line width=1}
Các số tự nhiên, các số nguyên và các số hữu tỉ trên cùng một đường thẳng. Chỉ với các số hữu tỉ có mẫu số không quá 8, ta đã thấy chúng trông như một đường liền. Hình phóng to đoạn $[1.40, 1.43]$ vẽ các số hữu tỉ có mẫu số không quá 60: chúng tiến gần $\sqrt{2}$ từ cả hai phía, và không số nào trong chúng bằng $\sqrt{2}$.
:::

Giải tích cần một đường thẳng không có lỗ hổng. Một giới hạn, một nghiệm của phương trình, diện tích dưới một đường cong: mỗi thứ là một số mà một quá trình tiến dần tới. Quá trình đó vô ích nếu con số ấy có thể không tồn tại. Chương này xác lập các số thực một lần cho cả cuốn sách. Ta liệt kê các quy tắc của chúng dưới dạng tiên đề: các quy tắc của phép tính, các quy tắc của thứ tự, và tiên đề đầy đủ. Quy tắc cuối cùng nói rằng đường thẳng không có lỗ hổng. Mọi tính chất của đường thẳng thực mà bạn đã dùng ở phổ thông đều suy ra từ các quy tắc này. Ta chứng minh những tính chất mà giải tích dùng nhiều nhất: bất đẳng thức tam giác, tính chất Archimedes, tính trù mật của các số hữu tỉ, và sự tồn tại của $\sqrt{2}$ cũng như của mọi căn bậc $n$. Sau đó ta chỉ ra rằng không thể liệt kê các số thực thành một dãy, và ta phác họa cách dựng chúng từ các số hữu tỉ.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu các tiên đề của một trường sắp thứ tự đầy đủ, và từ chúng chứng minh các quy tắc về bất đẳng thức và giá trị tuyệt đối;
- tìm cận trên đúng và cận dưới đúng của một tập số, và chứng minh đáp số bằng tính chất xấp xỉ;
- dùng tính chất Archimedes để tìm một số nguyên $n$ với $1/n < \varepsilon$, và một số hữu tỉ nằm giữa hai số thực;
- chứng minh rằng $\sqrt{2}$ và mọi căn bậc $n$ của một số dương đều tồn tại, và tính chúng bằng phương pháp chia đôi;
- dùng các khoảng lồng nhau để định vị một số, và dùng chúng để chứng minh rằng tập các số thực không đếm được;
- giải thích sơ lược cách dựng các số thực từ các số hữu tỉ.

## Kiến thức cần có

Chương này dùng ngôn ngữ của tập sách đi kèm về chứng minh, F1. Bạn cần [[set>|tập hợp]] và [[function>|hàm số]], các lượng từ và phủ định của chúng (F1, Chương 2), và phép chứng minh phản chứng (F1, Chương 3). Bạn cũng cần cận trên và cận trên nhỏ nhất trong một thứ tự (F1, Chương 6), quy nạp toán học và tính sắp thứ tự tốt của các số tự nhiên (F1, Chương 7), và các tập đếm được (F1, Chương 10). F1, Chương 11 dựng các số hữu tỉ từ các số nguyên và tìm ra lỗ hổng trong chúng mà @sec:rationals-not-enough nhắc lại. Từ phổ thông, bạn cần phân số, lũy thừa và thói quen vẽ các số trên một đường thẳng. Như trong toàn bộ cuốn sách, các số tự nhiên $\mathbb{N} = \{0, 1, 2, \dots\}$ bắt đầu từ 0.
