---
title: Nhiễu của các trị riêng và các vectơ riêng
source: content/A17-matrix-analysis/06-spectral-perturbation/index.md
source_hash: "c545e7e0"
translator: agent
reviewed_by: ""
---

Một ma trận đến từ một phép đo hoặc từ một phép tính không bao giờ chính xác. Vì vậy ta phải biết các trị riêng và các vectơ riêng của nó có thể dịch chuyển bao xa khi các phần tử của nó thay đổi một chút. Với một ma trận Hermite câu trả lời là tốt: theo các bất đẳng thức Weyl, một thay đổi có chuẩn $\varepsilon$ làm mỗi trị riêng dịch chuyển nhiều nhất là $\varepsilon$. Với một ma trận không chuẩn tắc, độ dịch chuyển có thể lớn hơn nhiều so với thay đổi. @fig:pert-rates so sánh hai trường hợp trên các thang lôgarit.

::: figure fig:pert-rates {fig=a17-pert-rates width=0.95}
Độ dịch chuyển của các trị riêng dưới một thay đổi có chuẩn $\varepsilon$, trên các thang lôgarit. Ba đường màu thuộc về ma trận $N$ cỡ $n \times n$ có các số một ngay trên đường chéo và thay đổi $\varepsilon E$ của Mục 6.1. Ở đó mỗi trị riêng dịch chuyển một khoảng $\varepsilon^{1/n}$, với $n = 2$, $4$ và $10$. Đường nét đứt là cận Weyl $\varepsilon$ cho các ma trận Hermite. Hai chấm đánh dấu ví dụ của Mục 6.1 với $\varepsilon = 10^{-10}$: một độ dịch chuyển $10^{-1}$ với $N$, và một độ dịch chuyển nhiều nhất là $10^{-10}$ với ma trận đối xứng $S$. $\varepsilon$ càng nhỏ thì tỉ số của hai độ dịch chuyển càng lớn.
:::

Chương này có hai phần. Các Mục 6.2 đến 6.5 chặn độ dịch chuyển của các trị riêng. Các Mục 6.6 đến 6.8 chuyển sang các vectơ riêng. Phương trình $AX - XB = Y$ kiểm soát một không gian các vectơ riêng quay bao xa. Cuối Mục 6.1 liệt kê điều mà mỗi mục chứng minh.

## Mục tiêu

Học xong chương này, bạn có thể:

- đo khoảng cách giữa hai danh sách trị riêng bằng khoảng cách ghép cặp, và chứng minh rằng các trị riêng của một ma trận phụ thuộc liên tục vào các phần tử của nó;
- chặn độ dịch chuyển của các trị riêng theo Bauer và Fike, theo Hoffman và Wielandt hoặc theo Elsner, và chọn cận phù hợp với các ma trận đang có;
- giải phương trình $AX - XB = Y$ và chặn nghiệm của nó trong mọi chuẩn bất biến unita khi các phổ của $A$ và $B$ cách xa nhau;
- đo khoảng cách giữa hai không gian con bằng các góc chính, và chặn độ quay của một không gian các vectơ riêng bằng định lý của Davis và Kahan;
- tính đạo hàm của một trị riêng đơn và của vectơ riêng của nó;
- chỉ ra bằng một ví dụ rằng với hai tham số, các trị riêng gần một trị riêng kép có thể không có cách chọn khả vi nào.

## Kiến thức cần có

Từ A1 bạn cần các [[singular-value|giá trị kỳ dị]] (@def:singular-value), [[frobenius-norm|chuẩn Frobenius]], [[gram-schmidt|quá trình Gram-Schmidt]] và liên hệ của vết và định thức với các trị riêng (@thm:trace-det-eigenvalues). Từ A2 bạn cần định lý phổ phức (@thm:spec-complex), thuật toán Gram-Schmidt trên $\mathbb{C}$ (@alg:cip-gram-schmidt) và định thức của một ma trận tam giác khối (@lem:inv-block-det). Từ A2 bạn cũng cần đa thức đặc trưng của @prop:jor-perturbation, các bất đẳng thức Weyl (@cor:man-weyl), các ma trận khả nghịch gần một ma trận khả nghịch (@lem:man-near-invertible) và định lý Gershgorin (@thm:man-gershgorin). Sự tồn tại của một nghiệm của $AX - XB = Y$ đến từ [[kronecker-product|tích Kronecker]] (@cor:tp-sylvester). Từ N1 bạn cần định lý giá trị trung gian (@thm:intermediate-value) và định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass). Từ N3 bạn cần sự tương đương của mọi chuẩn trên một không gian hữu hạn chiều (@prop:nsp-norms-equivalent) và định lý hàm ẩn (@thm:bder-implicit-function).

Về các giá trị kỳ dị của một ma trận phức, xem @lem:wmin-jordan-wielandt trong Mục 2.7. Từ Chương 3 bạn cần định lý Birkhoff ở dạng của @cor:majz-linear. Từ Chương 5 bạn cần các chuẩn bất biến unita $\lVert \cdot \rVert_\Phi$ của Mục 5.2, mở rộng của chúng cho các ma trận chữ nhật ở cuối mục đó, và bất đẳng thức $\lVert XAY \rVert_\Phi \le \lVert X \rVert \, \lVert A \rVert_\Phi \, \lVert Y \rVert$ (@prop:uinv-ideal). Một bài tập dùng [[lidskii-theorem|định lý Lidskii]] (@thm:shor-lidskii) và @cor:majz-convex-interval.

Các Mục 6.1 đến 6.3, 6.6 và 6.7 là phần cốt lõi. Mục 6.4 chỉ cần Mục 6.2 và Chương 3, và Mục 6.5 chỉ cần Mục 6.2. Mục 6.8 chỉ cần Mục 6.2 và định lý hàm ẩn. Ở lần đọc đầu bạn có thể bỏ qua các kết quả chỉ phát biểu ở cuối các Mục 6.4, 6.6 và 6.8 mà không mất gì, vì không chứng minh nào dùng chúng.
