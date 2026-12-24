---
title: "Bạn đã sẵn sàng chưa?"
source: content/D14-computational-complexity/00-front/02-d14-are-you-ready.md
source_hash: "d02e325c"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này lấy từ F5 Tính toán được, D12 Thuật toán, D4 Phương pháp xác suất, P1 Xác suất và A1 Đại số tuyến tính. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:d14-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn học tới chương cần đến mục đó trong cuốn sách này. Câu 1, 2, 3 và 6 cần cho Chương 1, và câu 7 đến 10 cần cho Chương 2. Câu 4 và 5 cần cho Chương 4. Câu 11, 13, 14 và 15 cần cho Chương 5, và câu 12 cần cho Chương 7.

## Máy và tập tính toán được

1. Mô tả một máy hai băng quyết định một xâu độ dài $n$ có phải là xâu đối xứng hay không, trong thời gian cỡ $n$. Một máy một băng so sánh ký hiệu đầu với ký hiệu cuối, xóa chúng rồi làm tiếp. Máy này cần khoảng bao nhiêu bước trên $0^n$? Phép mô phỏng tổng quát nhiều băng trên một băng tốn bao nhiêu?
2. Cho $K$ là tập mọi $e$ sao cho chương trình có số hiệu $e$ dừng trên đầu vào $e$. Chứng minh rằng không chương trình nào quyết định $K$. Tập $K$ có đếm được một cách hiệu quả không? Phần bù của nó thì sao?
3. Đưa ra một phép quy dẫn nhiều-một từ $K$ về tập $Z$ gồm mọi $e$ sao cho chương trình có số hiệu $e$ dừng trên đầu vào 0. Phép quy dẫn này nói gì về $Z$? Một phép quy dẫn từ $Z$ về $K$ sẽ nói gì?
4. Viết câu “chương trình có số hiệu $e$ dừng trên mỗi đầu vào” bằng các lượng từ đặt trước một quan hệ quyết định được. Cách viết này đặt tập các số $e$ đó vào lớp $\Sigma_n$ hoặc $\Pi_n$ nào? Làm như vậy với câu “chương trình có số hiệu $e$ chỉ dừng trên hữu hạn đầu vào”.
5. Một chương trình có lời sấm $A$ dừng trên đầu vào $x$. Chứng minh rằng có một số $m$ với tính chất sau: chương trình cho cùng câu trả lời với mỗi lời sấm $B$ giống $A$ trên mọi số nhỏ hơn $m$. Làm thế nào để quyết định phần bù của $A$ với lời sấm $A$? Có phải lúc nào cũng có một phép quy dẫn nhiều-một từ phần bù của $A$ về $A$ không?

## Bài toán và phép quy dẫn

6. Để kiểm tra một số $t$ có là số nguyên tố hay không, một chương trình chia nó cho $2, 3, \ldots, \lfloor \sqrt{t} \rfloor$. Cho $t$ ở dạng nhị phân với $n$ bit. Số phép chia có bị chặn bởi một đa thức theo $n$ không? Vì sao câu trả lời thay đổi nếu $t$ được cho ở dạng đơn phân?
7. Một chứng chỉ cho câu “đồ thị này có một chu trình Hamilton” là gì? Bộ kiểm chứng kiểm tra những gì, và trong bao nhiêu thời gian? Vì sao điều này không cho một chứng chỉ cho câu “đồ thị này không có chu trình Hamilton”?
8. Lấy công thức $(x \vee y \vee z) \wedge (\neg x \vee \neg y \vee z)$ và vẽ đồ thị mà phép quy dẫn từ 3-SAT về bài toán tập độc lập tạo ra. Đồ thị có bao nhiêu đỉnh và bao nhiêu cạnh? Tập độc lập phải lớn bao nhiêu? Đưa ra một tập như vậy, và nêu phép gán mà tập đó mô tả.
9. Cho $B$ là một bài toán trong NP với $\text{3-SAT} \le_p B$. Bạn biết gì về $B$? Suy ra được điều gì nếu $B$ thuộc P? Bạn biết gì nếu bạn chỉ có $B \le_p \text{3-SAT}$?
10. Trong chứng minh định lý Cook-Levin, một máy chạy $T$ bước, và một công thức mô tả lần chạy đó. Một biến của công thức nói điều gì? Có khoảng bao nhiêu biến? Vì sao chỉ cần so sánh ba ô của một hàng với một ô của hàng tiếp theo?

## Xác suất

11. Một công thức có $m$ mệnh đề tuyển, mỗi mệnh đề tuyển có ba literal trên ba biến khác nhau. Chứng minh rằng có một phép gán thỏa mãn ít nhất $\frac78 m$ mệnh đề tuyển. Làm thế nào để tìm một phép gán như vậy mà không dùng đồng xu? Đưa ra một công thức có 8 mệnh đề tuyển mà không phép gán nào thỏa mãn nhiều hơn 7 mệnh đề tuyển.
12. Cho $a$ và $b$ là hai bit cân đối độc lập, và cho $c = a \oplus b$ là tổng của chúng modulo 2. Chứng minh rằng hai bit bất kỳ trong $a$, $b$, $c$ độc lập, còn cả ba thì không. Theo cách này, bạn tạo được bao nhiêu bit cân đối độc lập từng đôi từ 10 bit cân đối độc lập?
13. Một thuật toán cho câu trả lời đúng với xác suất ít nhất $\frac23$ trong mỗi lần chạy, và các lần chạy là độc lập. Bạn chạy thuật toán $k$ lần, với $k$ lẻ, và lấy câu trả lời chiếm đa số. Dùng bất đẳng thức Hoeffding để chứng minh rằng câu trả lời này sai với xác suất nhiều nhất $e^{-k/18}$. Cận này bằng bao nhiêu khi $k = 101$? Với những $k$ nào thì cận này nhiều nhất là $2^{-100}$?
14. Một chương trình cần trung bình $T$ bước. Chứng minh rằng nó cần từ $3T$ bước trở lên với xác suất nhiều nhất $\frac13$. Một phép thử thành công với xác suất $p$, và bạn lặp lại nó cho tới khi thành công. Trung bình bạn cần bao nhiêu phép thử?

## Trị riêng

15. Tìm các trị riêng của ma trận kề $A$ của đồ thị đầy đủ $K_4$. Chứng minh rằng $\lvert \mathbf{f}^{\mathsf T} A \mathbf{f} \rvert \le \lVert \mathbf{f} \rVert^2$ với mỗi vectơ $\mathbf{f}$ mà các tọa độ có tổng bằng 0. Có bao nhiêu hành trình đóng độ dài 3 bắt đầu từ một đỉnh cho trước?
