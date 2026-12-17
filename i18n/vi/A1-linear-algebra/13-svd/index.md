---
title: Phân tích giá trị kỳ dị
source: content/A1-linear-algebra/13-svd/index.md
source_hash: "e3c262f9"
translator: agent
reviewed_by: ""
---

Chương 12 đã chỉ ra rằng một ma trận đối xứng kéo giãn mặt phẳng dọc theo hai phương vuông góc. Phần lớn các ma trận không đối xứng, và nhiều ma trận thậm chí không vuông. Lấy $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$. Các vectơ riêng $(0, 1)$ và $(1, -2)$ của nó không vuông góc với nhau, nên định lý phổ không áp dụng được. Tuy vậy, $A$ vẫn biến đường tròn đơn vị thành một elip, và một elip có hai trục vuông góc. @fig:svd-opening cho thấy $A$ làm điều đó qua ba bước: quay mặt phẳng, kéo giãn mặt phẳng dọc theo hai trục, rồi quay mặt phẳng một lần nữa.

::: figure fig:svd-opening {fig=a1-svd-opening width=0.95}
Ma trận $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ dưới dạng ba bước, tác động lên đường tròn đơn vị và lên hai vectơ vuông góc $\mathbf{v}_1 = (1, 1)/\sqrt2$ (màu đỏ) và $\mathbf{v}_2 = (-1, 1)/\sqrt2$ (màu đen). (a) Đường tròn. (b) Phép quay $V^{\mathsf T}$ đưa $\mathbf{v}_1$ và $\mathbf{v}_2$ về các trục tọa độ. (c) Phép kéo giãn $\Sigma$ nhân trục thứ nhất với $3\sqrt5$ và trục thứ hai với $\sqrt5$. (d) Phép quay $U$ đưa các trục của elip về đúng vị trí. Hình (a) và (b) được vẽ theo tỉ lệ lớn hơn (c) và (d).
:::

Ba bước đó là ba nhân tử của phân tích giá trị kỳ dị $A = U\Sigma V^{\mathsf T}$. Hai nhân tử ngoài $U$ và $V$ là các ma trận trực giao, còn nhân tử giữa $\Sigma$ là ma trận đường chéo với các phần tử $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$, gọi là các giá trị kỳ dị. Mọi ma trận thực, với mọi cỡ và mọi hạng, đều có một phân tích như vậy. Đây là định lý chính của chương, và nó suy ra từ định lý phổ áp dụng cho ma trận đối xứng $A^{\mathsf T}A$.

Các giá trị kỳ dị trả lời nhiều câu hỏi về một ma trận. Số lượng của chúng cho biết hạng, và các vectơ kỳ dị là các cơ sở trực chuẩn của bốn không gian con cơ bản ở Chương 5. Giá trị kỳ dị lớn nhất là hệ số kéo giãn lớn nhất, tức là chuẩn của ma trận. Tỉ số giữa giá trị lớn nhất và giá trị nhỏ nhất cho biết một phép tính có thể mất bao nhiêu chữ số. Giả nghịch đảo $A^{+}$ nghịch đảo $A$ đến mức có thể, và cho nghiệm bình phương tối thiểu ngắn nhất của mọi hệ. $k$ số hạng đầu của phân tích cho ma trận hạng $k$ gần nhất, và chương kết thúc bằng việc áp dụng kết quả này cho một bức ảnh xám được lưu dưới dạng ma trận.

## Mục tiêu

Học xong chương này, bạn có thể:

- giải thích vì sao mọi ma trận đều biến đường tròn (hoặc mặt cầu) đơn vị thành một elip (hoặc ellipsoid), và tìm các trục của nó;
- tính phân tích giá trị kỳ dị của các ma trận nhỏ bằng tay, ở dạng đầy đủ và dạng rút gọn;
- đọc ra hạng, các cơ sở của bốn không gian con cơ bản và các mảnh hạng một từ phân tích;
- tính chuẩn phổ, chuẩn Frobenius và số điều kiện từ các giá trị kỳ dị, và dùng chúng để chặn sai số của một nghiệm;
- tìm giả nghịch đảo và dùng nó để tìm nghiệm bình phương tối thiểu có độ dài nhỏ nhất;
- phát biểu và chứng minh định lý Eckart-Young, và dùng nó để nén một bức ảnh;
- tính phân tích bằng Go với phương pháp Jacobi một phía, và giải thích vì sao phương pháp này tránh được ma trận $A^{\mathsf T}A$.

## Kiến thức cần có

Bạn cần ma trận [[transpose]], [[rank-of-matrix|hạng]] và bốn không gian con cơ bản ở Chương 3 và Chương 5: [[column-space|không gian cột]], [[null-space|không gian null]], [[row-space|không gian hàng]] và [[left-null-space|không gian null trái]]. Từ Chương 8, bạn cần [[eigenvalue|trị riêng]] và [[eigenvector|vectơ riêng]], và từ Chương 10, bạn cần [[orthonormal-basis|cơ sở trực chuẩn]], [[orthogonal-matrix|ma trận trực giao]] và [[orthogonal-projection|phép chiếu trực giao]] cùng tính chất xấp xỉ tốt nhất của nó. Chương 12 cho công cụ chính là [[spectral-decomposition|định lý phổ]], cùng với [[rayleigh-quotient|thương Rayleigh]] và sự kiện $A^{\mathsf T}A$ là [[positive-semidefinite|nửa xác định dương]]. @sec:pseudoinverse dùng nghiệm bình phương tối thiểu, được trình bày ở Chương 11; mục đó tự nhắc lại những gì cần dùng.
