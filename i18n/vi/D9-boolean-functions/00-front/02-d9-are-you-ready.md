---
title: "Bạn đã sẵn sàng chưa?"
source: content/D9-boolean-functions/00-front/02-d9-are-you-ready.md
source_hash: "b16d6d81"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ P1 Xác suất, P3 Lý thuyết xác suất, N6 Độ đo, A1 Đại số tuyến tính, D3 Lý thuyết đồ thị và D4 Phương pháp xác suất. Bài có 15 câu hỏi. Hãy làm với bút chì, và chỉ dùng máy tính cho một số thập phân ở bước cuối. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:d9-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1, 2 và 3 cần từ Chương 1 trở đi, và Câu 4 cần từ Chương 2 trở đi. Câu 5 cần từ Chương 5 trở đi. Câu 6, 7 và 8 chỉ cần cho Mục 4.3 và cho các Chương 9 và 10. Câu 9 và 10 cần từ Chương 6 trở đi, Câu 11, 12 và 13 cần cho Chương 3, còn Câu 14 và 15 cần cho Chương 8.

## Các dấu ngẫu nhiên

Trong các Câu 1, 2 và 3, $x_1, x_2, \dots$ là các dấu ngẫu nhiên độc lập. Mỗi dấu bằng $1$ hoặc $-1$ với xác suất $\frac12$.

1. Đặt $S = x_1 + x_2 + x_3 + x_4$. Hãy tính $\mathbb{E}[S]$, $\mathbb{E}[S^2]$ và $\mathbb{E}[S^4]$.
2. Hãy tính $\mathbb{E}[x_1 x_2 x_3 \cdot x_2 x_3 x_4]$. Sau đó tìm giá trị trung bình và phương sai của $2 + 3x_1 x_2 - x_3$.
3. Gọi $f$ là đa số của $x_1$, $x_2$ và $x_3$. Hãy tìm kỳ vọng có điều kiện $\mathbb{E}[f \mid x_1]$. Hãy tính phương sai của $f$, phương sai của $\mathbb{E}[f \mid x_1]$, và trung bình của phương sai có điều kiện của $f$ khi biết $x_1$. Ba số này liên hệ với nhau thế nào?
4. Cho $X \ge 0$ là một biến ngẫu nhiên với $\mathbb{E}[X] = 1$ và $\mathbb{E}[X^2] = 4$. Chứng minh rằng $\Pr[X > 0] \ge \frac14$. Hãy tìm một $X$ đạt dấu bằng.
5. Bạn tung một đồng xu cân đối 100 lần. Hãy chặn trên xác suất có ít nhất 75 lần ngửa bằng bất đẳng thức Markov, bằng bất đẳng thức Chebyshev và bằng bất đẳng thức Hoeffding.

## Các biến Gauss

6. Cho $(X, Y)$ là một vectơ Gauss với các trung bình 0, các phương sai 1 và hiệp phương sai $\rho$, trong đó $-1 < \rho < 1$. Chỉ ra rằng $X$ và $Y - \rho X$ độc lập. Hãy tìm $\mathbb{E}[Y \mid X]$ và $\mathbb{E}[X^2 Y^2]$.
7. Lại cho $x_1, x_2, \dots$ là các dấu ngẫu nhiên độc lập. Hãy dùng hàm đặc trưng để chỉ ra rằng $(x_1 + \dots + x_n)/\sqrt n$ hội tụ theo phân phối về một phân phối chuẩn. Bây giờ lấy $Y_n = a_1 x_1 + \dots + a_n x_n$, trong đó $a_1 = 1$ và mọi trọng số khác bằng 0. Phương sai bằng 1 trong cả hai trường hợp. Vì sao trong trường hợp thứ hai giới hạn không phải là phân phối chuẩn?
8. Cho $X$ và $Z$ là hai biến chuẩn tắc độc lập, và cho $0 < \theta < \pi$. Hãy dùng tính đối xứng quay của mặt phẳng để tìm $\Pr[X \le 0 \text{ và } X \cos\theta + Z \sin\theta \le 0]$. Xác suất đó bằng bao nhiêu khi $X$ và $X \cos\theta + Z \sin\theta$ có hệ số tương quan $\frac12$?

## Các chuẩn

9. Cho $x_1$ và $x_2$ là các dấu ngẫu nhiên như trước, và đặt $f = x_1 + x_2$. Hãy tính các chuẩn $\|f\|_1$, $\|f\|_2$, $\|f\|_4$ và giá trị lớn nhất của $|f|$, trong đó $\|f\|_p = \mathbb{E}[|f|^p]^{1/p}$. Bạn thấy sự kiện tổng quát nào về các chuẩn trên một không gian xác suất?
10. Cho $A$ là một biến cố có xác suất $\alpha > 0$ và $1_A$ là hàm chỉ thị của nó. Chứng minh rằng $\mathbb{E}[f 1_A] \le \|f\|_4 \, \alpha^{3/4}$ với mỗi biến ngẫu nhiên $f$ có $\|f\|_4 < \infty$. Hãy tìm một $f$ đạt dấu bằng.

## Các ma trận đối xứng

11. Cho
$$ A = \begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 \\ 1 & 0 & 0 & -1 \\ 0 & 1 & -1 & 0 \end{pmatrix} . $$
Hãy tính $A^2$. Hãy tìm mọi trị riêng của $A$ cùng bội của chúng mà không dùng đa thức đặc trưng.
12. Một ma trận đối xứng có các phần tử với giá trị tuyệt đối không quá 1, và mỗi hàng có không quá $d$ phần tử khác 0. Chứng minh rằng mỗi trị riêng $\lambda$ có $|\lambda| \le d$.
13. Ma trận kề của hình vuông, tức là chu trình có 4 đỉnh, có các trị riêng $2, 0, 0, -2$. Hãy bỏ đi một đỉnh. Đồ thị còn lại là gì, và các trị riêng của nó là gì? Hãy so sánh hai danh sách. Định lý đan xen nói gì?

## Đồ thị ngẫu nhiên

14. Trong đồ thị ngẫu nhiên $G(n, p)$, gọi $T$ là số tam giác. Hãy tìm $\mathbb{E}[T]$. Giới hạn của nó bằng bao nhiêu khi $p = c/n$? Suy ra được gì về xác suất có một tam giác khi $p = 1/(n \ln n)$?
15. Cho $0 \le p < q \le 1$. Hãy mô tả hai đồ thị ngẫu nhiên $G$ và $H$ trên cùng một không gian xác suất. $G$ phải có phân phối của $G(n, p)$ và $H$ phải có phân phối của $G(n, q)$, và mỗi cạnh của $G$ phải là một cạnh của $H$. Suy ra được gì về xác suất để đồ thị liên thông? Trong $G(n, p)$ số nào lớn hơn: xác suất để đồ thị liên thông và có một tam giác, hay tích của hai xác suất?
