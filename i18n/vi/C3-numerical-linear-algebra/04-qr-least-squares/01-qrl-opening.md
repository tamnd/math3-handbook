---
title: Ba cách tính QR
source: content/C3-numerical-linear-algebra/04-qr-least-squares/01-qrl-opening.md
source_hash: "e0539652"
translator: agent
reviewed_by: ""
---

Cho $A$ là một ma trận $m \times n$ với $m \ge n$ và các cột độc lập. Một phân tích QR viết $A = QR$ với $Q$ cỡ $m \times n$ có các cột trực chuẩn và $R$ tam giác trên. Trong số học chính xác, phân tích này là duy nhất khi đường chéo của $R$ dương (@thm:qr). Trên máy tính, mỗi phương pháp trả về một $\hat{Q}$ và một $\hat{R}$ có sai số làm tròn, và hai câu hỏi nảy sinh. $\hat{Q} \hat{R}$ có gần $A$ không? Các cột của $\hat{Q}$ có gần trực chuẩn không? Câu hỏi thứ hai được đo bằng **sự mất tính trực giao** $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2$. Nó bằng 0 khi các cột trực chuẩn.

## Thí nghiệm

Hàm `WithCond` của gói `qr` dựng $A = U \Sigma V^{\mathsf T}$ với $U$ và $V$ ngẫu nhiên có các cột trực chuẩn. Đường chéo của $\Sigma$ chạy từ 1 xuống $1/\kappa$, cách đều trên thang lũy thừa của mười, nên $\kappa_2(A) = \kappa$. Phép kiểm thử `TestOpening` lấy $m = 60$, $n = 12$ và $\kappa = 10^{6}$. Nó phân tích $A$ bằng bốn phương pháp và in ra sự mất tính trực giao của mỗi phương pháp:

| Phương pháp | $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2$ | Dự đoán |
| --- | --- | --- |
| Gram-Schmidt cổ điển | $1.0 \cdot 10^{-5}$ | $u \kappa^{2} = 1.1 \cdot 10^{-4}$ |
| Gram-Schmidt cải biên | $7.8 \cdot 10^{-11}$ | $u \kappa = 1.1 \cdot 10^{-10}$ |
| Gram-Schmidt cổ điển chạy hai lần | $7.9 \cdot 10^{-16}$ | $u = 1.1 \cdot 10^{-16}$ |
| QR Householder | $9.5 \cdot 10^{-16}$ | $u = 1.1 \cdot 10^{-16}$ |

Ở đây $u = 2^{-53}$ là đơn vị làm tròn, và các dự đoán là bậc độ lớn, không phải cận.

## Hai phương pháp Gram-Schmidt

Cả hai phương pháp Gram-Schmidt làm cột $j$ của $A$ trực giao với các cột $q_1, \dots, q_{j - 1}$ đã tìm trước đó, rồi chuẩn hóa nó về độ dài 1. Chúng khác nhau ở một chỗ. **Gram-Schmidt cổ điển** tính mọi hệ số $r_{ij} = q_i^{\mathsf T} a_j$ từ cột gốc $a_j$. **Gram-Schmidt cải biên** trừ phần theo $q_1$ trước, và tính hệ số tiếp theo từ cột đã được cập nhật tới lúc đó:
$$ w \leftarrow a_j , \qquad r_{ij} \leftarrow q_i^{\mathsf T} w , \qquad w \leftarrow w - r_{ij} q_i \qquad (i = 1, \dots, j - 1) . $$
Trong số học chính xác, $q_i^{\mathsf T} w = q_i^{\mathsf T} a_j$, vì các phần đã trừ trước đó trực giao với $q_i$, nên hai phương pháp cho cùng $Q$ và $R$ (@exr:qrl-cgs-mgs-same). Trong dấu phẩy động thì không, và @sec:qrl-gram-schmidt giải thích vì sao Gram-Schmidt cải biên được lợi một thừa số $\kappa$.

## Sự mất mát đến từ đâu

Lấy các cột $a_1 = (1, 0)$ và $a_2 = (1, \varepsilon)$ với một $\varepsilon > 0$ nhỏ. Góc giữa chúng vào khoảng $\varepsilon$, và số điều kiện của $A = [a_1 \; a_2]$ vào khoảng $2/\varepsilon$. Gram-Schmidt tính $w = a_2 - (q_1^{\mathsf T} a_2) q_1 = (0, \varepsilon)$. Nói chung, sai số làm tròn của phép trừ này có cỡ $u \lVert a_2 \rVert$, và kết quả có độ dài khoảng $\varepsilon \lVert a_2 \rVert$. Sau khi chuẩn hóa, $q_2$ có một sai số với cỡ tương đối $u/\varepsilon$ theo một hướng không kiểm soát được, và thành phần của nó theo $q_1$ có cỡ đó. Vậy sự mất tính trực giao của một bước đơn lẻ có bậc $u \kappa$. Gram-Schmidt cổ điển để các sai số như vậy tương tác qua các bước và phải trả $u \kappa^{2}$. QR Householder không bao giờ trừ các vectơ gần bằng nhau để lập $Q$. $Q$ của nó là một tích các phép phản xạ, mỗi phép trực giao tới độ chính xác làm việc.

Gram-Schmidt cổ điển vẫn được dùng, vì nó tính mọi hệ số của cột $j$ bằng một tích $Q^{\mathsf T} a_j$: một lần gọi BLAS cấp 2, và một phép rút gọn toàn cục trên một máy tính song song. Chạy hai lần, nó chính xác ngang QR Householder ở đây, và phương pháp Arnoldi của Chương 10 thường dùng nó ở dạng đó.

::: check chk:qrl-opening
1. Vì sao $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2 = 0$ đúng khi và chỉ khi các cột của $\hat{Q}$ trực chuẩn?
2. Trong bảng, sự mất mát của Gram-Schmidt cải biên lớn hơn của QR Householder bao nhiêu lần, và con số này so với $\kappa$ thế nào?
3. Trong số học chính xác, vì sao $q_i^{\mathsf T} w = q_i^{\mathsf T} a_j$ đúng trong Gram-Schmidt cải biên?
:::
