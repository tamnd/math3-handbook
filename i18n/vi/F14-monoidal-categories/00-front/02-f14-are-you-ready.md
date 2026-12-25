---
title: Bạn đã sẵn sàng chưa?
source: content/F14-monoidal-categories/00-front/02-f14-are-you-ready.md
source_hash: "d9cfd9a5"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ F6 Lý thuyết phạm trù, A8 Biểu diễn của nhóm hữu hạn, A6 Môđun, A2 Đại số tuyến tính nâng cao và A3 Nhóm. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án ở cuối sách, trong @sec:f14-answers, và mỗi đáp án ghi tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó ghi tên trước khi bạn đến chương của cuốn sách này cần đến kỹ năng đó. Các câu 1, 2, 4, 5 và 7 cần cho Chương 1, và Câu 15 cho Chương 5. Các câu 13 và 14 cần cho Chương 6, và Câu 3 cho Chương 7. Các câu 6 và 12 cần cho Chương 8. Các câu 8 đến 10 cần cho Chương 9, và Câu 11 cho Chương 12.

## Phạm trù

1. Một nhóm $G$ là một phạm trù $\mathsf{B}G$ có một vật. Một hàm tử từ $\mathsf{B}G$ tới phạm trù các không gian vectơ trên một trường $K$ là gì? Một phép biến đổi tự nhiên giữa hai hàm tử như thế là gì? Khi nào nó là một đẳng cấu?
2. Với mỗi nhóm abel $A$, cho $\eta_A \colon A \to A$ là một đồng cấu, sao cho họ này tự nhiên theo $A$. Chứng minh rằng có một số nguyên $n$ sao cho $\eta_A(x) = n x$ với mọi $A$ và mọi $x \in A$.
3. Cho $X$ là một tập hợp có 2 phần tử và $Y$ là một tập hợp có 3 phần tử. Có bao nhiêu phép biến đổi tự nhiên từ hàm tử $\operatorname{Hom}(X, -)$ tới hàm tử $\operatorname{Hom}(Y, -)$ trên các tập hợp? Có phép nào trong số đó là một đẳng cấu không?
4. Hàm tử gửi một tập hợp $X$ tới không gian vectơ $K X$ có cơ sở $X$ là liên hợp trái của hàm tử quên $U$. Mô tả đơn vị và đối đơn vị. Viết hai đẳng thức tam giác, và kiểm tra mỗi đẳng thức trên các phần tử.
5. Trong một phạm trù monoidal, có hai đường đi gồm các phép kết hợp từ $((A \otimes B) \otimes C) \otimes D$ tới $A \otimes (B \otimes (C \otimes D))$. Mỗi đường đi qua những vật nào? Mỗi đường dùng bao nhiêu phép kết hợp? Ngũ giác nói gì?
6. Một nhóm $G$ tác động lên một tập hợp $X$ từ bên phải và lên một tập hợp $Y$ từ bên trái. Mô tả đối mút của hàm tử $(\ast, \ast) \mapsto X \times Y$ trên $\mathsf{B}G$ như một thương của $X \times Y$. Nó có bao nhiêu phần tử nếu $G$ có hai phần tử và cả $X$ lẫn $Y$ đều là $\{1, 2\}$ với phép đổi chỗ?

## Biểu diễn

7. Cho $V$ và $W$ là các biểu diễn của một nhóm $G$ trên một trường $K$. Phần tử $g \in G$ tác động lên $V \otimes W$, lên không gian đối ngẫu $V^*$ và lên $\operatorname{Hom}(V, W)$ như thế nào? Vì sao nghịch đảo của $g$ có trong tác động lên $V^*$? $G$ giữ cố định những phần tử nào của $\operatorname{Hom}(V, W)$?
8. Các đặc trưng bất khả quy của $S_3$ trên $\mathbb{C}$ có, trên các lớp của $1$, $(1\,2)$ và $(1\,2\,3)$, các giá trị $(1, 1, 1)$, $(1, -1, 1)$ và $(2, 0, -1)$. Cho $V$ là biểu diễn có số chiều 2. Phân tích $V \otimes V$ và $V \otimes V \otimes V$.
9. Nhóm $\{1, g\}$ cấp 2 tác động lên $K^2$ bằng $g \mapsto \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, trong đó $K$ có đặc số 2. Tìm mọi không gian con bất biến. Vì sao điều này không mâu thuẫn với định lý Maschke? Bước nào của chứng minh định lý đó không dùng được?
10. Cho $\chi$ là đặc trưng bất khả quy bậc 2 của nhóm $D_4$ cấp 8. Nó bằng $2$ tại $1$, $-2$ tại phép quay nửa vòng, và $0$ ở các chỗ khác. Nhóm $Q_8$ có một đặc trưng với cùng các giá trị, với $-1$ ở chỗ của phép quay nửa vòng. Tính $\frac18 \sum_g \chi(g^2)$ cho cả hai nhóm. Hai số đó nói gì?
11. Liệt kê các phân hoạch của 4. Với mỗi phân hoạch, tìm bậc của biểu diễn bất khả quy tương ứng của $S_4$ bằng công thức độ dài móc, và kiểm tra tổng các bình phương. Thu hẹp xuống $S_3$ của biểu diễn ứng với $(3, 1)$ là gì?

## Môđun và tích tensor

12. Tính $\mathbb{Z}/4 \otimes_{\mathbb{Z}} \mathbb{Z}/6$. Sau đó lấy tích tensor của ánh xạ đơn ánh $\mathbb{Z} \to \mathbb{Z}$, $x \mapsto 2 x$, với $\mathbb{Z}/2$. Kết quả có là đơn ánh không? Hàm tử $- \otimes_{\mathbb{Z}} \mathbb{Z}/2$ có loại tính khớp nào?
13. Cho $K$ là một trường và $A = K[x]/(x^2)$. Tìm mọi môđun con của $A$-môđun $A$, và độ dài của nó. $A$ có là một vành nửa đơn không? Môđun $K = A/(x)$ có xạ ảnh không?
14. Cho $V$ là không gian $K^2$ với cơ sở chuẩn tắc $\mathbf{e}_1, \mathbf{e}_2$ và cơ sở đối ngẫu $\mathbf{e}^1, \mathbf{e}^2$. Ánh xạ tuyến tính $V \to V$ nào ứng với phần tử $\mathbf{e}_1 \otimes \mathbf{e}^1 + \mathbf{e}_2 \otimes \mathbf{e}^2$ của $V \otimes V^*$? Vì sao phần tử này không phụ thuộc vào cơ sở? Cho $f$ có ma trận $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$. Viết $f$ như một phần tử của $V \otimes V^*$ và tính vết của nó bằng phép co. Vết của $f \otimes f$ là gì?

## Phần tử sinh và quan hệ

15. Một nhóm có các phần tử sinh $s$, $t$ và các quan hệ $s^2 = 1$, $t^2 = 1$ và $s t s = t s t$. Chứng minh rằng nó có nhiều nhất 6 phần tử và rằng nó đẳng cấu với $S_3$. Bây giờ bỏ các quan hệ $s^2 = 1$ và $t^2 = 1$. Chứng minh rằng nhóm mới là vô hạn.
