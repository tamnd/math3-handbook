---
title: "Bài kiểm tra cột mốc"
source: content/D2-combinatorics/99-back/02-d2-milestone-check.md
source_hash: "a6cda06a"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra cột mốc của cuốn sách: bạn có thể nghịch đảo một chuỗi lũy thừa bằng công thức nghịch đảo Lagrange, và bạn có thể dùng công thức đó để đếm cây phẳng, rừng được gán nhãn và cây có bậc cho trước. Bài cũng kiểm tra các phương pháp dẫn tới đó. Bài có 15 câu hỏi, một hoặc hai câu cho mỗi chương, trong năm phần của cuốn sách. Hãy làm bằng bút chì, và chỉ dùng các chương trình của sách để kiểm tra đáp án. Hầu hết mọi người cần khoảng 90 phút. Đáp án nằm trong @sec:d2-milestone-answers, và mỗi đáp án nêu tên các mục cần đọc lại.

## Song ánh và đường đi

1. Dùng phép bật tắt của $n$ để chứng minh rằng $\sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m \binom{n-1}{m}$ với $n \ge 1$ và $0 \le m < n$. Phép bật tắt giữ cố định những tập nào? Sau đó dùng bổ đề vòng để đếm các từ gồm bảy chữ cái $+1$ và ba chữ cái $-2$ có mọi tổng riêng phần đều dương.
2. Các đường đi dưới đây dùng các bước đơn vị sang đông và lên bắc. Dùng bổ đề Lindström-Gessel-Viennot để đếm các cặp đường đi, một đường từ $A_1 = (0, 1)$ tới $B_1 = (2, 3)$ và một đường từ $A_2 = (1, 0)$ tới $B_2 = (3, 2)$, không có điểm chung. Vì sao một đường đi từ $A_1$ tới $B_2$ luôn gặp một đường đi từ $A_2$ tới $B_1$? So sánh kết quả đếm của bạn với công thức hộp của MacMahon với $a = b = c = 2$.
3. Tính $\det(C_{i+j})_{i,j=0}^{2}$ và $\det(C_{i+j+2})_{i,j=0}^{1}$, trong đó $C_k$ là một số Catalan. Với định thức thứ nhất, hãy mô tả họ đường đi không giao nhau duy nhất mà bổ đề đếm.

## Hoán vị và phân hoạch

4. Với $w = 31524$, tìm $\operatorname{inv}(w)$, mã Lehmer $L(w)$, tập điểm giảm và $\operatorname{maj}(w)$. Có bao nhiêu hoán vị của $[4]$ có đúng một điểm giảm, và bao nhiêu có đúng một điểm vượt? Có bao nhiêu $w \in S_4$ có $\operatorname{maj}(w) = 2$? Hãy dùng một định lý, đừng liệt kê.
5. Tính hệ số nhị thức Gauss $\binom{4}{2}_q$ dưới dạng một đa thức theo $q$. Đọc các hệ số của nó như số các phân hoạch nằm trong một hộp, và liệt kê các phân hoạch đó. Sau đó tìm số không gian con có chiều 2 của $\mathbb{F}_2^4$.
6. Liệt kê các phân hoạch của 7 thành các phần phân biệt, và của 8 thành các phần phân biệt. Trong mỗi trường hợp, so sánh số phân hoạch có một số chẵn phần với số phân hoạch có một số lẻ phần, và giải thích kết quả bằng định lý số ngũ giác. Sau đó tính $p(10)$ từ $p(0), \dots, p(9) = 1, 1, 2, 3, 5, 7, 11, 15, 22, 30$ bằng hệ thức truy hồi của Euler.

## Hàm sinh

7. Gọi $t_n$ là số cách lát domino một dải $3 \times n$. Vì sao $t_n = 0$ với $n$ lẻ? Tính $t_4$ và $t_6$ từ hệ thức truy hồi $t_n = 4 t_{n-2} - t_{n-4}$, và tìm tốc độ tăng của $t_{2m}$ khi $m$ tăng.
8. Dùng phương pháp ký hiệu để tìm hàm sinh của các hợp thành của $n$ thành các phần lẻ, và số các hợp thành đó với $n = 6$. Sau đó tìm hàm sinh của các phân hoạch của $n$ có mọi phần không quá 3, và số các phân hoạch đó với $n = 6$.
9. Tìm hàm sinh mũ của các phép đối hợp của $[n]$, và số phép đối hợp của $[5]$. Sau đó dùng logarit của chuỗi của mọi đồ thị được gán nhãn để tìm số đồ thị liên thông được gán nhãn trên $[4]$.

## Thứ tự và đối xứng

10. Tìm $\mu(1, 12)$ và $\mu(1, 30)$ theo thứ tự chia hết, và $\mu(\hat{0}, \hat{1})$ trong dàn phân hoạch $\Pi_4$. Sau đó dùng nghịch đảo Möbius để đếm các từ Lyndon có độ dài 6 trên hai chữ cái.
11. Đếm các vòng cổ gồm 6 hạt với 2 màu, trong đó hai vòng cổ sai khác một phép xoay được coi là như nhau. Sau đó đếm các vòng tay, khi phép phản xạ cũng được cho phép.
12. Viết chỉ số chu trình của tác động của $S_4$ lên 6 cặp đỉnh. Dùng nó để đếm các đồ thị trên 4 đỉnh sai khác đẳng cấu, và các đồ thị trên 4 đỉnh có 3 cạnh sai khác đẳng cấu.

## Tiệm cận và nghịch đảo

13. Các hợp thành của $n$ thành các phần 1 và 2 có hàm sinh $1/(1 - x - x^2)$. Tìm cực điểm trội của nó, và đưa ra một công thức tiệm cận cho số các hợp thành. Sau đó so sánh số $a_4$ các phân hoạch tập hợp có thứ tự của $[4]$ với ước lượng $n! / \bigl(2 (\log 2)^{n+1}\bigr)$. Cuối cùng, dùng chặn điểm yên ngựa cho $e^x$ để chứng minh rằng $n! \ge (n/e)^n$.
14. Cho $T(x) = x \, (1 + T(x))^3$. Dùng công thức nghịch đảo Lagrange để tìm $[x^n] \, T$ và $[x^3] \, T^2$, và cho biết $[x^n] \, T$ đếm cái gì. Sau đó đếm các cây phẳng có hai nút với 3 con, một nút với 1 con, và không có nút nào khác có con.
15. Dùng phương trình $T = x e^T$ và công thức nghịch đảo Lagrange để chứng minh lại công thức Cayley. Sau đó đếm các rừng có gốc trên $[5]$ với 2 cây, và các cây trên $[6]$ trong đó các đỉnh $1, \dots, 6$ có bậc lần lượt là $3, 2, 2, 1, 1, 1$.

## Bắt đầu từ đâu

Nếu bạn làm đúng từ 12 câu trở lên, bạn đã đạt cột mốc. Khi đó hãy đi tiếp tới các cuốn sách trong @sec:d2-where-next. Nếu bạn làm sai các câu trong một phần, hãy đọc lại các mục mà đáp án của chúng nêu tên, và làm lại các câu hỏi của phần đó sau một tuần.
