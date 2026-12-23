---
title: "Vết của một ma trận unita ngẫu nhiên"
source: content/G12-lie-groups/09-weyl-formulas/01-wint-opening.md
source_hash: "19949c68"
translator: agent
reviewed_by: ""
---

Cho $g$ là một phần tử ngẫu nhiên của $U(n)$, được chọn với độ đo Haar có khối lượng toàn phần $1$. Vết của nó là một số phức ngẫu nhiên. Ta xét các trung bình
$$ M_k(n) = \int_{U(n)} |\operatorname{tr} g|^{2k} \, dg , \qquad k = 0, 1, 2, \dots $$ {#eq:wint-moments}

| | $k = 1$ | $k = 2$ | $k = 3$ | $k = 4$ | $k = 5$ | $k = 6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $M_k(1)$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $M_k(2)$ | $1$ | $2$ | $5$ | $14$ | $42$ | $132$ |
| $M_k(3)$ | $1$ | $2$ | $6$ | $23$ | $103$ | $513$ |
| $M_k(4)$ | $1$ | $2$ | $6$ | $24$ | $119$ | $694$ |

Các giá trị này là chính xác, và Mục 9.9 tính chúng. Hàng thứ hai gồm các [số Catalan]{.idx} của @exr:sutw-catalan. Trong mỗi cột, các số tăng đến $k!$, và chúng đạt giá trị đó khi $n = k$.

## Tại sao là số nguyên?

Vết là đặc trưng của biểu diễn $\mathbb{C}^n$ của $U(n)$. Khi ta lấy tích tensor, các đặc trưng được nhân với nhau. Vậy $(\operatorname{tr} g)^k$ là đặc trưng của
$$ (\mathbb{C}^n)^{\otimes k} = \mathbb{C}^n \otimes \dots \otimes \mathbb{C}^n \quad (k \text{ nhân tử}) . $$
Giả sử biểu diễn này chứa $m_V$ bản sao của biểu diễn bất khả quy $V$. Theo @cor:pewe-characters, trung bình của bình phương giá trị tuyệt đối của một đặc trưng là tổng bình phương các bội của nó:
$$ M_k(n) = \sum_{V} m_V^2 . $$ {#eq:wint-squares}
Vậy $M_k(n)$ là một số nguyên với mỗi $k$ và mỗi $n$.

Với $k = 2$ và $n \ge 2$, ta có $\mathbb{C}^n \otimes \mathbb{C}^n = S^2\mathbb{C}^n \oplus \Lambda^2\mathbb{C}^n$. Giá trị $M_2(n) = 2 = 1^2 + 1^2$ nói rằng hai thành phần này bất khả quy và khác nhau. Với $k = 3$ và $n \ge 3$, các tensor đối xứng và các tensor thay phiên là hai thành phần. Trên phần còn lại, các hoán vị của các nhân tử tác động bởi các bản sao của biểu diễn bất khả quy có số chiều $2$ của chúng, nên phần còn lại là tổng của hai nửa bằng nhau. Giá trị $6 = 1^2 + 1^2 + 2^2$ nói rằng cả hai thành phần và nửa đó bất khả quy và khác nhau. Để giải thích số $23$ với $k = 4$ và $n = 3$, ta phải biết mọi thành phần.

## Các trị riêng không độc lập

Vết chỉ phụ thuộc vào các trị riêng $e^{i\theta_1}, \dots, e^{i\theta_n}$ của $g$. Chúng có phải là $n$ điểm ngẫu nhiên độc lập trên đường tròn không? Ta kiểm tra điều này với $n = 2$. Với các điểm độc lập, trung bình của $|e^{i\theta_1} + e^{i\theta_2}|^2 = 2 + 2\cos(\theta_1 - \theta_2)$ là $2$. Nhưng $M_1(2) = 1$. Vậy câu trả lời là không, và $\cos(\theta_1 - \theta_2)$ có trung bình $-\frac12$. Hai trị riêng có xu hướng nằm ở hai phía đối diện của đường tròn.

Lý do nằm trong hình dạng của nhóm. Một ma trận trong $U(2)$ có hai trị riêng bằng nhau là một ma trận vô hướng. Các ma trận này tạo thành một đường tròn trong một nhóm có số chiều $4$. Các ma trận có hai trị riêng khác nhau cho trước tạo thành một mặt cầu có số chiều $2$. Vậy ít ma trận có các trị riêng gần nhau. Mục 9.2 tính mật độ.

## Những gì ta dùng

Trong cả chương, $G$ là một nhóm Lie compact liên thông và $T$ là một xuyến tối đại với đại số Lie $\mathfrak{t}$, nhóm Weyl $W$ và các nghiệm $\Phi$. Các tích phân trên $G$ và trên $T$ dùng các độ đo Haar $dg$ và $dt$ có khối lượng toàn phần $1$. Với một trọng $\lambda \in X^*(T)$, hàm $e^\lambda$ trên $T$ được cho bởi
$$ e^\lambda(\exp H) = e^{\lambda(H)} , \qquad H \in \mathfrak{t} . $$
Các trọng có giá trị thực trên $i\mathfrak{t}$. Ta cố định một buồng $C$ của $i\mathfrak{t}$ như trong Mục 8.7. Nó cho các nghiệm dương $\Phi^+$ và cơ sở nghiệm $\{\alpha_1, \dots, \alpha_\ell\}$, và
$$ \rho = \tfrac12\sum_{\alpha \in \Phi^+} \alpha . $$ {#eq:wint-rho}
Với $U(n)$ và $SU(n)$, ta luôn lấy các nghiệm $\theta_j - \theta_k$ với $j < k$ làm các nghiệm dương. Nếu $G$ là một xuyến thì $\Phi$ rỗng, $W$ tầm thường, $\rho = 0$, và một tích rỗng là $1$. Mọi kết quả của chương cũng đúng trong trường hợp này.

::: check chk:wint-opening
1. Tìm $M_k(1)$ mà không dùng bảng.
2. Tính $M_1(n)$ từ @eq:wint-squares.
3. Cho $g$ là một phần tử ngẫu nhiên của $U(n)$. Trung bình của $\operatorname{tr} g$ là bao nhiêu, và trung bình của $(\operatorname{tr} g)^2$ là bao nhiêu? Dùng phép nhân với một ma trận vô hướng.
:::
