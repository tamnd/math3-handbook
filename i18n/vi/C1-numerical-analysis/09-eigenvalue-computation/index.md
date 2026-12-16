---
title: Một cái nhìn đầu tiên về tính toán giá trị riêng
source: content/C1-numerical-analysis/09-eigenvalue-computation/index.md
source_hash: "852262be"
translator: agent
reviewed_by: ""
---

Lấy ma trận đường chéo $\operatorname{diag}(1, 2, \dots, 6)$ và một ma trận tam giác trên có cùng đường chéo và có phần tử 50 ở mọi vị trí phía trên đường chéo. Hai ma trận có cùng các giá trị riêng. Thay đổi mỗi ma trận bằng 200 ma trận ngẫu nhiên có chuẩn $2 \cdot 10^{-8}$ và tính lại các giá trị riêng. @fig:evc-opening cho thấy kết quả. Các giá trị riêng của ma trận đường chéo di chuyển nhiều nhất $2 \cdot 10^{-8}$. Các giá trị riêng của ma trận tam giác di chuyển đến $0.3$, nhiều hơn bảy bậc độ lớn. Thuật toán không làm gì sai: bài toán thứ hai có điều kiện xấu, và chương này đo xem xấu đến mức nào.

::: figure fig:evc-opening {fig=c1-evc-opening width=0.95}
Các giá trị riêng của $A + E$ với 200 ma trận phức ngẫu nhiên $E$ có $\lVert E \rVert_2 = 2 \cdot 10^{-8}$. (a) $A = \operatorname{diag}(1, \dots, 6)$: cả 1,200 điểm nằm dưới các vòng tròn nhỏ tại $1, \dots, 6$. (b) $A$ tam giác trên có cùng đường chéo và có 50 phía trên đường chéo: các điểm tản ra thành các đám mây, mỗi đám nằm trong vòng tròn nét đứt bán kính $\kappa(\lambda) \cdot 2 \cdot 10^{-8}$ mà @prop:evc-condition-first-order dự đoán.
:::

A1 tìm giá trị riêng lớn nhất bằng phương pháp lũy thừa, và A2 tìm mọi giá trị riêng bằng thuật toán QR. Ở đây chúng ta xem các phương pháp này theo cách của một nhà giải tích số. Chúng ta hỏi các giá trị riêng nhạy đến mức nào, mỗi phương pháp hội tụ nhanh đến đâu, và vì sao. Phương pháp lũy thừa dẫn đến phép lặp nghịch đảo và phép lặp thương Rayleigh, phép lặp này hội tụ bậc ba với các ma trận đối xứng. Chạy phương pháp lũy thừa trên nhiều vectơ cùng lúc dẫn đến thuật toán QR. Với các ma trận ba đường chéo đối xứng, dãy Sturm tìm bất kỳ giá trị riêng đơn lẻ nào bằng phép chia đôi. Chương kết thúc với ba ứng dụng trong tập sách này: nghiệm của một đa thức trong cơ sở lũy thừa và trong cơ sở Chebyshev, và các nút của cầu phương Gauss.

Các chương trình nằm trong `examples/C1/eigen/`, và các chương trình vẽ hình nằm trong `figs/C1/`.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính số điều kiện của một giá trị riêng đơn, và giải thích vì sao các ma trận chuẩn tắc có các giá trị riêng có điều kiện tốt còn các khối Jordan thì không;
- chứng minh tốc độ của phương pháp lũy thừa, và tốc độ bình phương của thương Rayleigh của nó với các ma trận đối xứng;
- chọn một phép dịch cho phép lặp nghịch đảo, và chứng minh rằng phép lặp thương Rayleigh hội tụ bậc ba với các ma trận đối xứng;
- giải thích thuật toán QR không dịch như phép lặp đồng thời, và tác dụng của phép hạ bậc và của phép dịch Wilkinson;
- đếm số giá trị riêng nhỏ hơn một số cho trước của một ma trận ba đường chéo đối xứng bằng một dãy Sturm, tìm một giá trị riêng bằng phép chia đôi, và chạy phương pháp Jacobi tìm giá trị riêng;
- tìm nghiệm của một đa thức và các nút và trọng số của cầu phương Gauss như các giá trị riêng.

## Kiến thức cần có

Từ A1, bạn cần các [[eigenvalue|giá trị riêng]] và vectơ riêng của một ma trận, phương pháp lũy thừa (@alg:power-method) và phép lặp nghịch đảo (@alg:inverse-iteration), [[rayleigh-quotient|thương Rayleigh]] (@def:eig-rayleigh), [[qr-factorization|phân tích QR]] và [[householder-reflection|các phép phản xạ Householder]], và phép quay Jacobi (@eq:jacobi-angle). Từ A2, bạn cần [[normal-operator|các ma trận chuẩn tắc]], định lý Bauer và Fike (@prop:man-bauer-fike), [[jordan-block|khối Jordan]] bị nhiễu (@prop:jor-perturbation), các hệ quả của Weyl (@cor:man-weyl) và của Cauchy (@cor:man-interlacing), và thuật toán QR trên một [[hessenberg-matrix|ma trận Hessenberg]] (@alg:nla-qr). Từ tập sách này, bạn cần [[tridiagonal-matrix|các ma trận ba đường chéo]] của Chương 7, [[companion-matrix|ma trận đồng hành]] của Chương 2, và cầu phương Gauss của Chương 6 (@prop:qdr-golub-welsch).
