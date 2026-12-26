---
title: Một bức tranh về hạng
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/01-svdc-opening.md
source_hash: "119ab856"
translator: agent
reviewed_by: ""
---

Một bức ảnh bị mờ là một bức ảnh sắc nét được nhìn qua một ma trận. Trong một chiều, cho một tín hiệu $x$ có 64 giá trị tại các điểm $t_j = (j - \tfrac12)/64$. Mỗi giá trị bị làm mờ là một trung bình có trọng số của các giá trị lân cận, với các trọng số Gauss:
$$ b = A x , \qquad a_{ij} = \frac{1}{s \sqrt{2 \pi}} \exp\Bigl( -\frac{(i - j)^{2}}{2 s^{2}} \Bigr) , \qquad s = 3 . $$ {#eq:svdc-blur}
Hàm `Blur(64, 3)` dựng ma trận này. Nó đối xứng và xác định dương, nên trong số học chính xác hạng của nó là 64. @fig:svdc-opening cho thấy các giá trị kỳ dị của nó khi tính với độ chính xác kép.

Giá trị lớn nhất là $\sigma_1 = 0.9903$. Từ $\sigma_{30}$ trở đi, mỗi giá trị nhỏ hơn giá trị trước nó một thừa số tăng từ khoảng 1.8 tới gần 4. Gần $\sigma_{61} \approx 2 \cdot 10^{-16}$ sự giảm dừng lại, và các giá trị cuối cùng chững lại gần $5 \cdot 10^{-17}$. Các giá trị tính được đã chạm tới mức làm tròn: một thay đổi của các phần tử cỡ một sai số làm tròn làm một số giá trị dịch đi vài phần trăm hoặc hơn.

Vậy hạng của ma trận này là bao nhiêu? Có ba câu trả lời hợp lý.

- 64, hạng chính xác. Không chương trình nào xác nhận được điều này, vì các giá trị tính được nhỏ nhất là nhiễu.
- 57, số các giá trị nằm trên $64 \varepsilon_{\mathrm{mach}} \sigma_1$, trong đó $\varepsilon_{\mathrm{mach}} = 2^{-52} = 2u$ là epsilon máy. Dung sai này là mặc định của `matrix_rank` trong NumPy, và `rank` trong MATLAB dùng một dung sai cùng loại.
- 44, số các giá trị nằm trên $10^{-8}$. Nếu các phần tử của $A$ đến từ các phép đo có tám chữ số đúng, thì không thể phân biệt ma trận này với một ma trận hạng 44.

Hạng của một ma trận tính được hay đo được là một tính chất của ma trận đi cùng một dung sai. @sec:svdc-rank làm rõ điều này dưới dạng hạng số. Dung sai có nghĩa nhờ @thm:svdc-perturbation: không giá trị kỳ dị nào dịch đi quá $\lVert E \rVert_2$ khi $A$ thay đổi một lượng $E$.

Cùng ma trận này tạo ra một bài toán khó. Cho một $b$ bị mờ và có nhiễu, khôi phục $x$ nghĩa là giải $A x = b$ với một ma trận có số điều kiện trên $10^{16}$. @sec:svdc-regularization giải nó bằng cách lọc SVD.

::: check chk:svdc-opening
1. Vì sao ma trận @eq:svdc-blur không suy biến trong số học chính xác?
2. Có bao nhiêu giá trị kỳ dị của nó nằm trên $10^{-8}$, và con số đó có nghĩa là gì?
3. $64 \varepsilon_{\mathrm{mach}}$ bằng bao nhiêu theo đơn vị làm tròn $u$?
:::
