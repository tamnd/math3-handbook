---
title: "2 mũ $\\sqrt{2}$ bằng bao nhiêu? Số mũ thực"
source: content/S18-exponentials-and-logarithms/03-real-exponents/index.md
source_hash: "9293cd32"
translator: agent
reviewed_by: ""
---

$2^{\sqrt{2}}$ bằng bao nhiêu? Lũy thừa $2^3$ là $2 \cdot 2 \cdot 2$. Lũy thừa $2^{1/2}$ là số có bình phương bằng 2, và $2^{3/2}$ là lập phương của nó. Nhưng $\sqrt{2}$ không phải là một số tự nhiên và cũng không phải là một phân số, nên không nghĩa nào trong số này dùng được. Ta không thể nhân 2 với chính nó “$\sqrt{2}$ lần”.

Dù vậy, câu hỏi này có một câu trả lời tốt. @fig:rexp-opening cho thấy các điểm $(r, 2^r)$ với nhiều phân số $r$. Chúng có vẻ nằm trên một đường cong trơn, với một lỗ hổng phía trên mỗi số vô tỉ như $\sqrt{2}$. Trong chương này ta lấp các lỗ hổng đó. Ta kẹp $2^{\sqrt{2}}$ giữa các lũy thừa có số mũ là phân số, ngày càng sát hơn, và ta chứng minh rằng có đúng một số bị kẹp lại. Sau đó, $b^x$ có nghĩa với mọi cơ số $b > 0$ và mọi số thực $x$, và các quy tắc tính lũy thừa vẫn đúng.

::: figure fig:rexp-opening {fig=s18-rexp-opening width=0.9}
Các điểm $(r, 2^r)$ với các phân số $r = \frac{p}{q}$ nằm giữa 0 và 2 với $q \le 6$. Phía trên $\sqrt{2}$ chưa có điểm nào. Các giá trị ở hai bên kẹp chiều cao của điểm còn thiếu.
:::

::: note {for=teachers}
Mục 1 chứng minh quy tắc thứ tự cho số mũ hữu tỉ, $r < s \Rightarrow b^r < b^s$ với $b > 1$, từ các quy tắc của Chương 2. Mọi thứ khác đều dựa vào nó. Mục 2 định nghĩa $b^x$ với $x$ thực bằng một phép kẹp, và chứng minh rằng độ rộng của phép kẹp tiến về 0. Tính đầy đủ của tập số thực được phát biểu và được thừa nhận; từ “giới hạn” không xuất hiện. Mục 3 chứng minh các quy tắc tính lũy thừa cho số mũ thực bằng cùng phép kẹp đó. Học sinh yếu hơn có thể đọc phát biểu và các ví dụ, và bỏ qua các chứng minh trong lần đọc đầu. Mục 4 giải thích vì sao các cơ số âm bị loại ra, và Mục 5 so sánh các lũy thừa mà không cần máy tính.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. so sánh hai lũy thừa cùng cơ số qua số mũ của chúng, và hai lũy thừa cùng số mũ qua cơ số của chúng;
2. kẹp một lũy thừa như $2^{\sqrt{2}}$ hay $3^{\pi}$ giữa các lũy thừa có số mũ hữu tỉ, tới bao nhiêu chữ số thập phân tùy ý;
3. giải thích $b^x$ có nghĩa gì với số mũ thực $x$, và tính đầy đủ của tập số thực bổ sung thêm điều gì;
4. dùng các quy tắc tính lũy thừa với số mũ thực, như trong $\left(2^{\sqrt{2}}\right)^{\sqrt{2}} = 4$;
5. nói được vì sao cơ số của một lũy thừa với số mũ thực phải dương.

## Kiến thức cần có

Từ S15, Chương 1, bạn cần các [[laws-of-exponents|quy tắc tính lũy thừa]] với số mũ nguyên và số mũ âm (@thm:exp-laws-integers). Từ S15, Chương 2, bạn cần căn bậc hai và sự kiện $\sqrt{2}$ không phải là một phân số (@thm:surd-root2). Từ Chương 2 của cuốn sách này, bạn cần [[nth-root|căn bậc $n$]] và các lũy thừa $b^{m/n}$ với [[rational-exponent|số mũ hữu tỉ]] với $b > 0$, cùng các quy tắc của chúng. Từ S17, Chương 6, bạn cần các hàm số [[increasing-function|đồng biến]] và [[decreasing-function|nghịch biến]].
