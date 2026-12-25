---
title: "Bạn đã sẵn sàng chưa?"
source: content/C7-combinatorial-optimization/00-front/02-c7-are-you-ready.md
source_hash: "c349db25"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ C4 Tối ưu hóa, D3 Lý thuyết đồ thị, D1 Toán rời rạc, D12 Thuật toán, A1 Đại số tuyến tính và P1 Xác suất. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:c7-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 7, 12 và 13 cần cho Chương 1, và Câu 1, 2, 3 và 4 cho Chương 2. Câu 10 cần cho Chương 3, Câu 11 cho Chương 4, và Câu 6 và 8 cho Chương 5. Câu 9 cần cho Chương 8, Câu 15 cho Chương 4 và 10, và Câu 5 và 14 cho Chương 11.

## Quy hoạch tuyến tính và tính lồi

1. Hãy tìm giá trị lớn nhất của $2x + 3y$ với các điều kiện $x + y \le 4$, $x + 3y \le 6$, $x \ge 0$ và $y \ge 0$. Hãy viết bài toán đối ngẫu, và dùng một nghiệm của nó để chứng minh rằng đáp án của bạn là tốt nhất.
2. Hãy tìm mọi điểm cực biên của tập cho bởi $x \ge 0$, $y \ge 0$, $x + 2y \ge 2$ và $2x + y \ge 2$. Tập này có phải là một đa diện lồi không? Tổng $x + y$ nhỏ nhất ở đâu?
3. Hãy chỉ ra rằng không cặp số nào thỏa mãn đồng thời $x + y \le 2$, $-x + 2y \le -1$ và $-y \le -1$. Hãy tìm các hệ số nhân cho ba bất đẳng thức để chứng minh điều đó trong một dòng, và nêu tên bổ đề nói rằng luôn có các hệ số nhân như vậy.
4. Hãy thêm điều kiện $x \le 5$ vào bài toán của Câu 1. Không tính lại, hãy nói nghiệm tốt nhất là gì và biến của điều kiện này có giá trị nào trong bài toán đối ngẫu. Bạn dùng quy tắc nào?
5. Với những $t$ nào ma trận $\begin{pmatrix} 1 & t \\ t & 1 \end{pmatrix}$ nửa xác định dương? Xét bài toán quy hoạch nửa xác định tìm $t$ nhỏ nhất trên các ma trận này. Bài toán đối ngẫu của nó tìm các số $y_1$ và $y_2$ có tổng lớn nhất sao cho $\begin{pmatrix} -y_1 & 1/2 \\ 1/2 & -y_2 \end{pmatrix}$ nửa xác định dương. Hãy tìm một nghiệm của bài toán đối ngẫu chứng minh giá trị $t$ nhỏ nhất của bạn.

## Đồ thị

6. Lấy ba tam giác không có đỉnh chung và thêm một đỉnh $v$. Nối $v$ với một đỉnh của mỗi tam giác. Một cặp ghép lớn nhất của đồ thị mười đỉnh này có bao nhiêu cạnh? Tập đỉnh nào chứng minh điều đó?
7. Trong một đồ thị hai phía, cả hai phía có $n$ đỉnh, và mỗi đỉnh có ba cạnh. Hãy chứng minh rằng đồ thị có một cặp ghép hoàn hảo. Một phủ đỉnh nhỏ nhất có bao nhiêu đỉnh?
8. Một đồ thị liên thông có đúng bốn đỉnh bậc lẻ. Bạn có thể đi qua mỗi cạnh đúng một lần trong một lần đi không? Hãy chỉ ra rằng hai hành trình không có cạnh chung là đủ để đi qua mỗi cạnh một lần.

## Thuật toán

9. Một đường đi có ba cạnh $a$, $b$ và $c$ theo thứ tự này, với các trọng số 2, 3 và 2. Thuật toán tham lam tìm được cặp ghép nào nếu nó luôn lấy cạnh nặng nhất còn dùng được? Cặp ghép nào tốt nhất? Hãy dùng các cạnh này để chỉ ra rằng các cặp ghép của một đồ thị nói chung không phải là các tập độc lập của một matroid.
10. Một đồ thị có hướng có các cung $s \to a$ với chi phí 4, $s \to b$ với 2, $b \to a$ với $-1$, $a \to t$ với 3 và $b \to t$ với 6. Hãy tìm khoảng cách từ $s$ đến $a$ và đến $t$. Điều gì xảy ra với các khoảng cách nếu có một chu trình với tổng âm, và thuật toán nào nhận ra điều đó?
11. Một mạng có các cung $s \to a$ với khả năng thông qua 3, $s \to b$ với 2, $a \to b$ với 1, $a \to t$ với 1 và $b \to t$ với 3. Hãy tìm một luồng có giá trị lớn nhất từ $s$ đến $t$, và một lát cắt chứng minh điều đó.
12. Một bài toán là NP-đầy đủ nghĩa là gì? Hãy đưa ra một chứng chỉ cho câu “đồ thị này có một phủ đỉnh với nhiều nhất $k$ đỉnh”. Có phải luôn có một chứng chỉ ngắn nếu câu ấy sai không?
13. Ba đồ vật có trọng lượng 2, 3 và 4 và giá trị 3, 4 và 6. Bạn cho những đồ vật nào vào một cái túi chứa được trọng lượng 6? Thuật toán quy hoạch động cho $n$ đồ vật và giới hạn $W$ cần khoảng $nW$ bước. Vì sao số này không phải là đa thức theo độ dài của đầu vào?

## Ma trận và ngẫu nhiên

14. Hãy chỉ ra rằng ma trận $\begin{pmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}$ nửa xác định dương, và tìm các giá trị riêng của nó. Hãy tìm ba vectơ trong mặt phẳng có các tích vô hướng là các phần tử của ma trận.
15. Mỗi đỉnh của một đồ thị có $m$ cạnh sang bên trái hoặc bên phải theo một lần tung đồng xu cân đối. Trung bình có bao nhiêu cạnh có hai đầu ở hai bên khác nhau? Vì sao điều này cho thấy có một cách chia các đỉnh tách được ít nhất $m/2$ cạnh?
