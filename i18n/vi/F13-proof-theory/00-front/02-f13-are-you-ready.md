---
title: "Bạn đã sẵn sàng chưa?"
source: content/F13-proof-theory/00-front/02-f13-are-you-ready.md
source_hash: "706de959"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ F2 Logic, F3 Lý thuyết tập hợp, F5 Tính toán được và F7 Lý thuyết kiểu. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:f13-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 2, 3 và 9 cần cho Chương 1, và Câu 1 và 13 cho Chương 2. Câu 5, 6 và 7 cần cho Chương 3, Câu 10 cho Chương 5, và Câu 8 cho Chương 6. Câu 14 và 15 cần cho Chương 7, Câu 11 cho Chương 8 và 10, và Câu 4 và 12 cho Chương 9.

## Logic và số học

1. Hãy mô tả một phép suy dẫn trong suy diễn tự nhiên của $\exists x \, \forall y \, R(x, y) \to \forall y \, \exists x \, R(x, y)$. Ở những bước nào bạn phải kiểm tra điều kiện biến riêng? Hãy chỉ ra rằng chiều ngược lại không có phép suy dẫn nào.
2. Hai tiên đề của số học Peano nói $\forall x \, (x + 0 = x)$ và $\forall x \, \forall y \, (x + S(y) = S(x + y))$. Hãy chứng minh $\forall x \, (0 + x = x)$ từ chúng. Bạn áp dụng lược đồ quy nạp cho công thức nào? Vì sao cần quy nạp, dù mỗi trường hợp riêng $0 + \bar{n} = \bar{n}$ không cần quy nạp?
3. Cho $T$ là số học Peano với tiên đề thêm $\neg \mathrm{Con}_{\mathsf{PA}}$. $T$ có phi mâu thuẫn không? Mọi định lý của nó có đúng không? $T$ có chứng minh rằng $\mathsf{PA}$ phi mâu thuẫn không?
4. Hãy thêm một hằng mới $c$ vào ngôn ngữ của số học. Hãy chỉ ra rằng có một cấu trúc trong đó mọi câu đúng của số học đều đúng và cũng có $c > 0$, $c > 1$, $c > 2$ và cứ thế. Bạn dùng định lý nào?

## Số thứ tự

5. Hãy sắp các số thứ tự $\omega + 1$, $1 + \omega$, $\omega \cdot 2$, $2 \cdot \omega$ và $(\omega + 1) \cdot \omega$ theo thứ tự, và nói những số nào trong đó bằng nhau.
6. Hãy tính dạng chuẩn Cantor của $(\omega^2 + \omega \cdot 3 + 1) + (\omega^2 \cdot 2 + 5)$ và của $2^{\omega \cdot 2 + 1}$. Số nào lớn hơn, $\omega^{\omega} + \omega^3$ hay $\omega^{\omega} + \omega^2 \cdot 7$? Số thứ tự $\alpha$ nhỏ nhất với $\omega^{\alpha} = \alpha$ có tên là gì, và nó là giới hạn của dãy nào?
7. Cho $A$ là một tập các số thứ tự nhỏ hơn $\alpha$. Giả sử mỗi $\beta < \alpha$ thuộc $A$ nếu mọi số thứ tự nhỏ hơn $\beta$ đều thuộc $A$. Hãy chứng minh rằng $A$ chứa mọi số thứ tự nhỏ hơn $\alpha$. Hãy cho một thứ tự tuyến tính cùng một tập $A$ mà với chúng kết luận này sai.
8. Hãy viết 10 trong biểu diễn di truyền cơ số 2. Hãy tính số hạng tiếp theo của dãy Goodstein bắt đầu từ 10. Hãy viết số thứ tự ứng với mỗi số trong hai số ấy. Vì sao điều này cho thấy dãy kết thúc?

## Tính toán được

9. Hãy định nghĩa phép nhân bằng đệ quy nguyên thủy từ phép cộng, rồi định nghĩa $x \mapsto 2^x$ từ phép nhân. Hãy nêu tên một hàm tính được mà không đệ quy nguyên thủy, và nói ta chứng minh điều gì về nó để thấy điều này.
10. Cho $K$ là tập mọi số $e$ sao cho chương trình $e$ dừng trên đầu vào $e$. Hãy chỉ ra rằng $K$ đếm được một cách hiệu quả. Vì sao phần bù của nó không đếm được một cách hiệu quả?
11. Với một chương trình $e$, hãy xét ba phát biểu: nó dừng trên đầu vào 0, nó dừng trên mỗi đầu vào, và nó chỉ dừng trên hữu hạn đầu vào. Hãy viết mỗi phát biểu bằng các lượng từ đứng trước một quan hệ quyết định được. Nó thuộc lớp $\Sigma_n$ hay $\Pi_n$ nào?
12. Một chương trình thử xem $x$ có là số nguyên tố hay không bằng cách chia $x$ cho mỗi số từ 2 đến $x - 1$. Đầu vào $x$ có $n$ chữ số nhị phân. Việc này có thể cần bao nhiêu phép chia, tính theo $n$? Đây có phải là thời gian đa thức không? Hãy chỉ ra rằng tập các hợp số thuộc NP.

## Chứng minh và hạng thức

13. Hãy suy dẫn dãy suy diễn $p \to q, \; q \to r \Rightarrow p \to r$ trong phép tính dãy suy diễn trực giác mà không dùng quy tắc cắt. Quy tắc cắt nói gì? Vì sao không thể suy dẫn dãy suy diễn $\Rightarrow \bot$ nếu không dùng quy tắc cắt?
14. Hãy viết phép dịch âm của $p \vee \neg p$, trong đó $p$ là một nguyên tử. Hãy chỉ ra rằng logic trực giác chứng minh nó, dù logic ấy không chứng minh $p \vee \neg p$.
15. Hãy viết một hạng thức của Hệ T nhân đôi một số, với hàm đệ quy nguyên thủy $R_{\mathbb{N}}$. Hãy tính giá trị của nó trên số hạng số $\underline{2}$. Bạn cần bao nhiêu bước của hàm đệ quy ấy?
