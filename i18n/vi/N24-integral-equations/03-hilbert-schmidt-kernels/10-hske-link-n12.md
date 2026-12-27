---
title: "Liên kết: định lý phổ và bài toán ngược"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/10-hske-link-n12.md
source_hash: "89d3a16a"
translator: agent
reviewed_by: ""
---

Dưới đây là ba chỗ mà các giá trị kỳ dị của chương này trở lại. Không có phần nào về sau phụ thuộc vào chúng.

## Các iđêan vết {#sec:hske-link-ideals link=N12}

Một nhân trong $L^2$ có $\sum s_n^2 < \infty$. N12 đặt điều kiện này vào một họ: với $p \ge 1$, lớp Schatten $\mathcal{S}_p$ là tập các toán tử compact với $\sum s_n^p < \infty$ (@def:trid-schatten). Vậy $\mathcal{S}_2$ là tập các toán tử Hilbert-Schmidt, và $\mathcal{S}_1$ là lớp vết. @thm:hske-smooth cho biết một nhân trơn thuộc những lớp nào. Nếu $\frac{\partial^r k}{\partial x^r}$ thuộc $L^2$, thì $s_n \le C n^{-r - 1/2}$, và $\sum s_n^p$ hữu hạn với mỗi $p > \frac{2}{2r + 1}$. Với $r \ge 1$, điều này cũng đúng với một số $p < 1$, là trường hợp mà N12 không xét. Chỉ cần một đạo hàm trong $L^2$ là đủ để thuộc lớp vết. Toán tử lấy tích phân $V$ thuộc $\mathcal{S}_p$ khi và chỉ khi $p > 1$ (@ex:trid-volterra).

Bước đi từ các tích đến các tổng trong @cor:hske-weyl-sums là một trường hợp đặc biệt của @lem:trid-majorization, với $x_j = \ln |\mu_j|$, $y_j = \ln s_j$ và hàm lồi $e^{pt}$. Với $p = 1$, bước này cho thấy các trị riêng của một toán tử $T$ thuộc lớp vết có tổng hội tụ tuyệt đối. Định lý Lidskii nói nhiều hơn: tổng này là vết của $T$ (@thm:trid-lidskii). Với một hạch Mercer, vết là $\int k(x, x) \, dx$ (@ex:trid-mercer). Ta có thể kiểm tra điều này với $e^{xy}$. Sáu trị riêng lớn nhất có tổng là $1.462652$, và $\int_0^1 e^{x^2} \, dx = 1.462652$.

## Các hệ phương trình từ phương trình tích phân {#sec:hske-link-matrices link=C3}

Một công thức cầu phương biến $K f = g$ thành một hệ $A \mathbf{f} = \mathbf{g}$. C3 nghiên cứu các hệ như vậy. Hình @fig:svdc-picard của tập đó, vẽ cho một ma trận, trông giống @fig:hske-picard của chúng ta: các hệ số của dữ kiện giảm cùng các giá trị kỳ dị cho đến khi chạm mức của các sai số. Điều kiện Picard rời rạc (@def:svdc-picard) đòi hỏi sự giảm này. Điều kiện ấy có các cụm từ “tính trung bình” và “trên mức nhiễu”, vì một tổng hữu hạn luôn hội tụ. Vậy tiêu chuẩn Picard không có dạng chính xác cho một ma trận riêng lẻ.

Bài toán cực tiểu trong @def:svdc-tikhonov là bài toán của chúng ta với $\alpha = \lambda^2$, và @thm:svdc-filter là @eq:hske-tikhonov cho các ma trận. @alg:svdc-tikhonov thêm một quy tắc chọn $\lambda$ không cần $\delta$.

Có một câu hỏi được trả lời ở đây chứ không phải trong C3. Ma trận $A$ có thể có nghịch đảo. Vậy vì sao một lưới mịn hơn làm cho kết quả xấu hơn? Lấy một nhân liên tục và công thức trung điểm, với các trọng số của @alg:hske-singular. Theo phần 4 của @lem:hske-approximation-numbers, các giá trị kỳ dị của $A$ tiến tới các giá trị kỳ dị của $K$, và các giá trị kỳ dị của $K$ tiến tới 0. Vậy chuẩn của $A^{-1}$ tăng không bị chặn khi lưới mịn dần. Một xấp xỉ tốt hơn của $K$ là một ma trận xấu hơn.

## Hạch trong phân tích dữ liệu {#sec:hske-link-kernels link=C5}

C5 bắt đầu từ một hạch xác định dương $k$ (@def:krn-kernel) và từ đó xây dựng một không gian Hilbert $\mathcal{H}_k$ gồm các hàm với $f(x) = \langle f, k(\cdot, x) \rangle$ (@thm:krn-moore-aronszajn). Với một hạch liên tục trên $[a, b]$, ta có thể mô tả không gian này bằng các hàm riêng. Cho $k = \sum \mu_n e_n(x) e_n(y)$ là chuỗi Mercer (@thm:krn-mercer) với $\mu_n > 0$. Gọi $\mathcal{H}$ là tập tất cả các hàm
$$ f = \sum_n c_n \sqrt{\mu_n} \, e_n , \qquad \sum_n c_n^2 < \infty , \qquad \text{với} \quad \lVert f \rVert_{\mathcal{H}}^2 = \sum_n c_n^2 = \sum_n \frac{\langle e_n, f \rangle^2}{\mu_n} . $$ {#eq:hske-native-space}
Chuỗi hội tụ tại mỗi $x$, vì $\sum \mu_n e_n(x)^2 = k(x, x)$ hữu hạn. Với $x$ cố định, hàm $k(\cdot, x)$ có các hệ số $\sqrt{\mu_n} \, e_n(x)$, nên $\langle f, k(\cdot, x) \rangle_{\mathcal{H}} = \sum c_n \sqrt{\mu_n} \, e_n(x) = f(x)$. Theo tính duy nhất trong @thm:krn-moore-aronszajn, $\mathcal{H} = \mathcal{H}_k$.

Tổng trong @eq:hske-native-space trông giống tổng trong tiêu chuẩn Picard, với $\mu_n$ ở vị trí của $s_n^2$. Với $k = \min(x, y)$, ta có $\mu_n = s_n(V)^2$, và các hàm riêng là các $\tilde e_n$ của $V$. Vậy $f \in \mathcal{H}_k$ có nghĩa là $V h = f$ có một nghiệm $h \in L^2[0, 1]$, và $\lVert f \rVert_{\mathcal{H}} = \lVert h \rVert = \lVert f' \rVert$.

Hồi quy ridge hạch (@prop:krn-ridge) là phương pháp của @sec:hske-tikhonov, với các giá trị $f(x_1), \dots, f(x_n)$ ở vị trí của $K f$ và với chuẩn của $\mathcal{H}_k$. Nếu các $\mu_n$ giảm nhanh, như với hạch Gauss, thì chỉ một số ít số hạng của $f$ có thể theo được dữ liệu. Các số hạng còn lại vẫn nhỏ do cái giá $\lambda \lVert f \rVert_{\mathcal{H}}^2$.
