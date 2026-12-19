---
title: Từ phép lặp lũy thừa đến QR
source: content/C3-numerical-linear-algebra/07-qr-algorithm/01-qra-subspace.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

**Thuật toán QR** tính mọi trị riêng của một ma trận đầy. Mọi thư viện đều gọi nó khi được yêu cầu tìm trị riêng của một ma trận tổng quát. Mục này xây dựng nó từ phương pháp lũy thừa của A1 và phần phân tích phương pháp đó trong C1.

## Phép lặp lũy thừa và phép lặp nghịch đảo

[[power-method|Phương pháp lũy thừa]] của A1 (@alg:power-method) nhân một vectơ với $A$ lặp đi lặp lại và chuẩn hóa nó. Nếu $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert$ thì góc tới vectơ riêng trội giảm theo thừa số $\lvert \lambda_2 / \lambda_1 \rvert$ ở mỗi bước, như C1 đã chứng minh (@thm:evc-power-rate).

[[inverse-iteration|Phép lặp nghịch đảo]] chạy phương pháp lũy thừa trên $(A - \sigma I)^{-1}$. Tốc độ của nó là $\lvert \lambda_j - \sigma \rvert / \lvert \lambda_k - \sigma \rvert$, trong đó $\lambda_j$ là trị riêng gần $\sigma$ nhất và $\lambda_k$ là trị riêng gần thứ nhì (@prop:evc-inverse-rate). Một dịch chuyển gần một trị riêng làm tỉ số này nhỏ, và một dịch chuyển được cải thiện ở mỗi bước làm nó tiến về không.

## Phép lặp đồng thời

[[simultaneous-iteration|Phép lặp đồng thời]] chạy phương pháp lũy thừa trên $p$ vectơ cùng lúc (@def:evc-simultaneous). Nó nhân một ma trận $n \times p$ là $\hat Q_{k - 1}$ có các cột trực chuẩn với $A$ và phân tích tích đó:
$$ Z_k = A \hat Q_{k - 1} , \qquad Z_k = \hat Q_k \hat R_k . $$ {#eq:qra-simultaneous}
Vì $\hat R_k$ là tam giác trên, $j$ cột đầu của $\hat Q_k$ sinh ra ảnh qua $A^{k}$ của không gian sinh bởi $j$ cột đầu của $\hat Q_0$. Phân tích QR đổi cơ sở nhưng không đổi không gian con này. Vậy mỗi khối cột đầu chạy phương pháp lũy thừa trên một không gian con.

Sắp các trị riêng theo độ lớn, $\lvert \lambda_1 \rvert \ge \lvert \lambda_2 \rvert \ge \dots \ge \lvert \lambda_n \rvert$. Nếu $\lvert \lambda_j \rvert > \lvert \lambda_{j + 1} \rvert$ thì không gian sinh bởi $j$ cột đầu hội tụ về không gian con bất biến của $\lambda_1, \dots, \lambda_j$. Góc của nó giảm theo thừa số $\lvert \lambda_{j + 1} / \lambda_j \rvert$ mỗi bước [@golubvanloan2013, Section 7.3]. Tốc độ này thuộc về không gian con, không thuộc về một vectơ.

@fig:qra-subspace cho thấy hai tốc độ. Mặt phẳng của $q_1$ và $q_2$ tiến tới mặt phẳng của $e_1$ và $e_2$ với tốc độ $\lambda_3 / \lambda_2 = 0.25$. Bên trong mặt phẳng đó, $q_1$ quay về phía $e_1$ với tốc độ $\lambda_2 / \lambda_1 = 2/3$, như trong phương pháp lũy thừa.

::: figure fig:qra-subspace {fig=c3-qra-subspace width=0.9}
Phép lặp đồng thời với $A = \operatorname{diag}(3, 2, 0.5)$ và hai vectơ xuất phát (xám). Các đường chấm theo dấu các đầu mút với $k = 1, 2, 3$. Mặt phẳng của chúng tiến tới mặt phẳng của $e_1$ và $e_2$ (hình vuông xám). Sin của góc giữa hai mặt phẳng là 0.817, 0.329, 0.086 và 0.022, giảm theo thừa số $0.5 / 2 = 0.25$. Vectơ thứ nhất quay về phía $e_1$ với tốc độ chậm hơn $2 / 3$.
:::

## Thuật toán QR

Lấy $p = n$ và $\hat Q_0 = I$. Thuật toán QR đặt $A_0 = A$ và, với $k = 1, 2, \dots$,
$$ A_{k - 1} = Q_k R_k , \qquad A_k = R_k Q_k . $$ {#eq:qra-unshifted}
Vì $R_k = Q_k^{\mathsf T} A_{k - 1}$, mỗi $A_k = Q_k^{\mathsf T} A_{k - 1} Q_k$ đồng dạng trực giao với $A$. Với $A$ khả nghịch, và mỗi $R_k$ được chọn có đường chéo dương, C1 đã chứng minh rằng $A^{k} = \bar Q_k \bar R_k$ và $A_k = \bar Q_k^{\mathsf T} A \bar Q_k$, trong đó $\bar Q_k = Q_1 \cdots Q_k$ (@thm:evc-qr-simultaneous). Vậy $\bar Q_k$ là ma trận $\hat Q_k$ của phép lặp đồng thời, và $A_k$ là $A$ viết trong các cột của nó.

Giả sử $j$ cột đầu của $\bar Q_k$ gần một không gian con bất biến. Khi đó $A$ ánh xạ chúng gần như vào chính không gian sinh của chúng, và khối của $A_k$ ở các hàng $j + 1, \dots, n$ và các cột $1, \dots, j$ là nhỏ. Khi các môđun của trị riêng phân biệt, mọi khối như vậy tiến về không. Khi đó $A_k$ tiến tới một ma trận tam giác trên với các trị riêng trên đường chéo, một dạng Schur của $A$.

Cùng phân tích đó chạy phép lặp nghịch đảo. Từ $A^{k} = \bar Q_k \bar R_k$ ta được $(A^{\mathsf T})^{-k} = \bar Q_k \bar R_k^{-\mathsf T}$. Ma trận $\bar R_k^{-\mathsf T}$ là tam giác dưới, nên cột cuối của $\bar Q_k$ là một bội của $(A^{\mathsf T})^{-k} e_n$. Do đó hàng cuối của $A_k$ đến từ phép lặp nghịch đảo với $A^{\mathsf T}$, và các phần tử đứng trước đường chéo của nó giảm với tốc độ $\lvert \lambda_n / \lambda_{n - 1} \rvert$.

## Dịch chuyển

Các tốc độ $\lvert \lambda_{j + 1} / \lambda_j \rvert$ có thể gần 1. Một bước có dịch chuyển với dịch chuyển $s_k$ phân tích $A_{k - 1} - s_k I = Q_k R_k$ và đặt
$$ A_k = R_k Q_k + s_k I = Q_k^{\mathsf T} A_{k - 1} Q_k . $$ {#eq:qra-shifted}
Áp dụng cho $A - s I$, lập luận ở trên làm hàng cuối chạy phép lặp nghịch đảo với dịch chuyển $s$. Khi đó phần tử $a_{n, n - 1}$ giảm theo thừa số $\lvert \lambda_n - s \rvert / \lvert \lambda_{n - 1} - s \rvert$, trong đó $\lambda_n$ bây giờ là trị riêng gần $s$ nhất.

@fig:qra-opening cho thấy hiệu quả trên toán tử Laplace rời rạc cấp 6. Ma trận này có 2 trên đường chéo, $-1$ ở hai bên, và các trị riêng $2 - 2 \cos(j \pi / 7)$. Không có dịch chuyển, $\lvert a_{65} \rvert$ giảm theo tỉ số $0.198 / 0.753 = 0.263$ của hai trị riêng nhỏ nhất. Nó đạt $1.1 \cdot 10^{-7}$ sau 12 bước.

Dịch chuyển Rayleigh $s = a_{66}$ là thương Rayleigh của $e_6$. Ở đây nó thất bại: dịch chuyển đứng yên ở 2, tâm của phổ, và $\lvert a_{65} \rvert$ dừng lại ở 0.45. Phép dịch Wilkinson cho 0.50, $2.6 \cdot 10^{-2}$, $3.7 \cdot 10^{-6}$ và $4.6 \cdot 10^{-17}$ trong bốn bước. Bốn bước với một dịch chuyển được chọn tốt thắng mười hai bước không có dịch chuyển.

Đó là ba ý tưởng của chương này. Bước QR rẻ trên một ma trận Hessenberg (@sec:qra-hessenberg, @sec:qra-step). Dịch chuyển làm nó hội tụ nhanh (@sec:qra-shifts). Hai dịch chuyển cùng lúc giữ ma trận thực vẫn là thực (@sec:qra-francis). Hai mục cuối đọc các trị riêng và vectơ riêng từ kết quả và xử lý trường hợp đối xứng.

::: check chk:qra-subspace
1. Hãy chạy thuật toán QR không có dịch chuyển trên $\operatorname{diag}(3, 2, 0.5)$ cộng thêm các phần tử nhỏ ngoài đường chéo. Phần tử $(3, 2)$ giảm theo thừa số nào mỗi bước, và phần tử $(2, 1)$ thì sao?
2. Vì sao $A_k$ của @eq:qra-shifted đồng dạng với $A$, và ma trận trực giao nào liên hệ $A_k$ với $A$?
3. Hãy kiểm tra rằng $(2 - 2 \cos(\pi / 7)) / (2 - 2 \cos(2 \pi / 7)) = 0.263$.
:::
