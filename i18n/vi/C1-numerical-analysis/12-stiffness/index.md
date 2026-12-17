---
title: "Tính cứng, miền ổn định và rào cản Dahlquist thứ hai"
source: content/C1-numerical-analysis/12-stiffness/index.md
source_hash: "061add67"
translator: agent
reviewed_by: ""
---

Với mọi $\lambda > 0$, phương trình
$$ y' = -\lambda \, (y - \cos t) - \sin t , \qquad y(0) = 1 , $$ {#eq:stf-opening}
có cùng một nghiệm $y = \cos t$. Giải nó trên $[0, 10]$ bằng cặp Dormand-Prince của Chương 10 và bằng phương pháp Radau IIA bậc 5 của chương này, cả hai có điều khiển cỡ bước với dung sai $10^{-6}$. @fig:stf-opening đếm số bước. Với $\lambda = 1$, cặp hiện cần 36 bước. Với $\lambda = 10^{4}$, nó cần 30217 bước, mặc dù nghiệm vẫn là cùng một đường cong trơn. Phương pháp ẩn cần từ 8 đến 22 bước với cả năm giá trị của $\lambda$.

::: figure fig:stf-opening {fig=c1-stf-opening width=0.8}
Số bước được chấp nhận trên $[0, 10]$ cho @eq:stf-opening với dung sai $10^{-6}$, theo $\lambda$, trên các thang lôgarit. Cặp Dormand-Prince (màu nhấn) cần 36, 143, 609, 3258 và 30217 bước, khoảng $3 \lambda$ khi $\lambda$ lớn. Phương pháp Radau IIA bậc 5 (màu đen) cần 15, 22, 17, 11 và 8 bước. Cả hai kết thúc cách $\cos 10$ không quá $2 \cdot 10^{-6}$.
:::

Phương pháp hiện không lấy bước nhỏ vì độ chính xác. Nó lấy bước nhỏ vì một bước lớn hơn làm nó mất ổn định. Số hạng $-\lambda y$ kéo mọi nghiệm lân cận về $\cos t$ với tốc độ $\lambda$, và một phương pháp hiện chỉ theo đúng lực kéo này khi $h \lambda$ nhỏ. Các bài toán có những thành phần suy giảm nhanh như vậy được gọi là cứng. Chúng đến từ động học hóa học, từ các mạch điện và từ việc rời rạc hóa phương trình nhiệt theo không gian, và chúng thường gặp trong ứng dụng.

Chương này đo tính ổn định của một phương pháp bằng một số cho mỗi $z = h \lambda$: thừa số mà một bước nhân vào nghiệm của $y' = \lambda y$. Tập các $z$ mà ở đó phương pháp không để nghiệm tăng là miền ổn định của nó. Ta tính các miền của các phương pháp Runge-Kutta ở Chương 10 và của các phương pháp đa bước ở Chương 11. Các phương pháp có miền chứa toàn bộ nửa mặt phẳng trái được gọi là A-ổn định. Chúng có thể lấy bước với cỡ bất kỳ trên các bài toán tuyến tính cứng. Các phương pháp hiện không bao giờ A-ổn định. Năm 1963, Dahlquist chứng minh rằng một phương pháp đa bước tuyến tính A-ổn định có bậc không quá 2, và ta chứng minh đầy đủ rào cản thứ hai này. Các phương pháp Runge-Kutta ẩn vượt qua rào cản: các phương pháp Gauss với $s$ nấc có bậc $2s$, các phương pháp Radau IIA có bậc $2s - 1$, và cả hai đều A-ổn định.

Các chương trình nằm trong `examples/C1/stiff/`, và các chương trình vẽ hình nằm trong `figs/C1/`. Gói này dùng các bộ giải hiện của `examples/C1/ode/`.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận ra một bài toán cứng qua các trị riêng của ma trận Jacobi của nó và qua dáng điệu của một bộ giải hiện;
- tính hàm ổn định của một phương pháp Runge-Kutta từ bảng của nó và vẽ miền ổn định của nó;
- tìm miền ổn định của một phương pháp đa bước tuyến tính bằng quỹ tích biên;
- quyết định một phương pháp có A-ổn định, L-ổn định hay A($\alpha$)-ổn định hay không;
- chứng minh rằng các phương pháp Runge-Kutta hiện không A-ổn định, và rằng các phương pháp đa bước tuyến tính A-ổn định có bậc không quá 2;
- dựng các phương pháp collocation, và tìm hàm ổn định và bậc của chúng trên các bài toán tuyến tính;
- giải một hệ cứng bằng một phương pháp Runge-Kutta ẩn với phép lặp Newton đơn giản hóa, và chọn giữa các chương trình Runge-Kutta ẩn và các chương trình BDF.

## Kiến thức cần có

Từ Chương 10, bạn cần [[initial-value-problem|bài toán giá trị ban đầu]], [[runge-kutta-method|các phương pháp Runge-Kutta]] ở dạng @eq:osm-runge-kutta cùng với [[butcher-tableau|các bảng Butcher]] của chúng, [[classical-runge-kutta-method|phương pháp Runge-Kutta cổ điển]], cặp Dormand-Prince với [[step-size-control|điều khiển cỡ bước]] (@sec:osm-step-control), và [[implicit-euler-method|phương pháp Euler ẩn]] và [[trapezoidal-method|phương pháp hình thang]] của @sec:osm-implicit với phương pháp Newton cho các bước. Từ Chương 11, bạn cần [[linear-multistep-method|các phương pháp đa bước tuyến tính]] @eq:lmm-method với [[characteristic-polynomials-lmm|các đa thức đặc trưng]] @eq:lmm-rho-sigma của chúng, [[error-constant|hằng số sai số]] (@def:lmm-error-constant), [[root-condition|điều kiện nghiệm]] (@def:lmm-root-condition), các phương pháp Adams và [[backward-differentiation-formula|các công thức vi phân lùi]] @eq:lmm-bdf. Từ Chương 6, bạn cần [[gaussian-quadrature|cầu phương Gauss]] (@def:qdr-gauss) với các trọng số dương của nó. Từ A1, bạn cần [[eigenvalue|các trị riêng]] và các ma trận [[diagonalizable|chéo hóa được]], và từ N2, [[jacobian-matrix|ma trận Jacobi]]. Từ giải tích phức, bạn cần nguyên lý môđun cực đại cho hàm chỉnh hình và nguyên lý cực tiểu cho [[harmonic-function|các hàm điều hòa]].
