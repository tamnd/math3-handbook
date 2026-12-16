---
title: "Bài kiểm tra cột mốc"
source: content/D12-algorithms/99-back/02-d12-milestone-check.md
source_hash: "4641d194"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra cột mốc của cuốn sách: bạn có thể chứng minh định lý Cook-Levin và chuyển tính khó của bài toán thỏa được sang các bài toán khác, và bạn có thể thiết kế và phân tích các thuật toán dẫn tới định lý đó. Bài có 15 câu hỏi, một hoặc hai câu cho mỗi chương, trong năm phần của cuốn sách. Hãy làm bằng bút chì, và chỉ dùng các chương trình của sách để kiểm tra đáp án. Hầu hết mọi người cần khoảng 90 phút. Đáp án nằm trong @sec:d12-milestone-answers, và mỗi đáp án nêu tên các mục cần đọc lại.

## Nền tảng

1. Bắt đầu với một mảng động rỗng, mảng này gấp đôi khối của nó khi khối đầy. 17 phép thêm chép bao nhiêu phần tử, và tổng cộng chúng tốn bao nhiêu bước? Sau đó, với thế năng $\Phi = 2n - c$, cho $n$ phần tử và sức chứa $c$, hãy chứng minh rằng mỗi phép thêm có chi phí khấu hao nhiều nhất là 3.
2. Sắp xếp nhanh ngẫu nhiên sắp xếp bốn khóa phân biệt. Tìm xác suất để nó so sánh khóa nhỏ nhất với khóa lớn nhất, và số phép so sánh kỳ vọng. So sánh số này với các cận dưới của một phép sắp xếp dựa trên so sánh trên bốn khóa, trong trường hợp xấu nhất và trong trường hợp trung bình.

## Chia và lưu trữ

3. Giải $T(x) = T(x/2) + T(x/4) + x$ bằng định lý Akra-Bazzi. Tìm chính xác số mũ $p$. Sau đó giải $T(x) = T(x/2) + T(x/4) + 1$.
4. Tính phép biến đổi của $a = (1, 1, 0, 0)$ tại các căn bậc bốn của đơn vị. Bình phương mỗi giá trị, và áp dụng phép biến đổi ngược để tìm các hệ số của $(1 + x)^2$. Vì sao tích cần $n = 4$ điểm mà không phải $n = 2$?
5. Chèn các khóa $1, 2, \dots, 7$ theo thứ tự này vào một cây AVL rỗng. Các phép quay xảy ra tại những nút nào, và cây cuối cùng là gì?
6. Với hợp theo hạng, một tập có gốc hạng 3 phải có bao nhiêu phần tử? Cho một dãy phép hợp trên 8 phần tử tạo ra một gốc như vậy. Sau đó tính $\alpha(7)$, $\alpha(8)$ và $\alpha(10^6)$.

## Đồ thị, tham lam và quy hoạch động

7. Một đồ thị có hướng có các cung $ab$, $bc$, $ca$, $cd$, $de$, $ed$ và $ef$. Tìm các thành phần liên thông mạnh và đồ thị thành phần của nó theo thứ tự tô pô. Bây giờ cho mỗi cung trọng số 1, trừ $de$ với trọng số 2 và $ed$ với trọng số $-3$. Thuật toán Bellman-Ford làm gì khi bắt đầu từ $a$, và nó làm gì khi bắt đầu từ $f$?
8. Dựng một mã Huffman cho các chữ cái $a, b, c, d, e$ với các tần số $5, 3, 2, 1, 1$, và tìm chi phí của nó. Sau đó chứng minh rằng quy tắc tham lam đổi tiền thất bại với các đồng xu $1, 5, 7$.
9. Bốn đồ vật có các trọng lượng $1, 2, 3, 4$ và các giá trị $1, 6, 10, 16$, và sức chứa là 6. Điền hàng cuối $K(4, w)$ của bảng cái túi và tìm một tập tốt nhất. Vì sao cận $O(nW)$ không phải là một cận đa thức?

## Luồng và xâu

10. Một mạng có các cung $sa$ có khả năng thông qua 4, $sb$ có khả năng thông qua 3, $ab$ có khả năng thông qua 2, $at$ có khả năng thông qua 2 và $bt$ có khả năng thông qua 4. Tìm một luồng cực đại và một lát cắt cực tiểu, và kiểm tra rằng giá trị của chúng bằng nhau.
11. Một đồ thị hai phía có các phần $\{u_1, u_2, u_3\}$ và $\{w_1, w_2, w_3\}$ và các cạnh $u_1 w_1$, $u_2 w_1$, $u_3 w_1$, $u_3 w_2$ và $u_3 w_3$. Tìm một cặp ghép lớn nhất bằng một luồng, và đọc ra một phủ đỉnh nhỏ nhất từ một lát cắt cực tiểu.
12. Tính hàm tiền tố của mẫu aabaaab. Sau đó tìm mảng hậu tố và mảng lcp của cocoa, và dùng chúng để đếm các từ con khác rỗng phân biệt của nó.

## Tính NP-đầy đủ

13. Cho $G$ là đường đi $a, b, c, d, e$. Tìm một tập độc lập lớn nhất và một phủ đỉnh nhỏ nhất của $G$, và giải thích phép quy dẫn giữa hai bài toán. Nếu INDEPENDENT-SET là NP-đầy đủ, vì sao VERTEX-COVER là NP-đầy đủ?
14. Trong chứng minh định lý Cook-Levin, những mệnh đề tuyển nào làm cho hàng 0 của bảng cấu hình là một cấu hình bắt đầu, và chứng chỉ xuất hiện ở đâu? Vì sao công thức có kích thước đa thức? Sau đó thay mệnh đề tuyển $(x_1 \vee \neg x_2 \vee x_3 \vee x_4 \vee \neg x_5)$ bằng các mệnh đề tuyển có ba literal, như trong chứng minh rằng 3-SAT là NP-đầy đủ.
15. Viết thể hiện của bài toán tổng tập con mà phép quy dẫn từ 3-SAT dựng cho $(x_1 \vee x_2 \vee x_3) \wedge (\neg x_1 \vee \neg x_2 \vee \neg x_3)$. Chọn các số cho phép gán $x_1 = 1$, $x_2 = x_3 = 0$ và các số bù đạt tới đích. Vì sao bảng cái túi của Chương 8 không quyết định các thể hiện như vậy trong thời gian đa thức?

## Bắt đầu từ đâu

Nếu bạn làm đúng từ 12 câu trở lên, bạn đã đạt cột mốc. Khi đó hãy đi tiếp tới các cuốn sách trong @sec:d12-where-next. Nếu bạn làm sai các câu trong một phần, hãy đọc lại các mục mà đáp án của chúng nêu tên, và làm lại các câu hỏi của phần đó sau một tuần.
