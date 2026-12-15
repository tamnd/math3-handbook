---
title: Tóm tắt
source: content/N2-multivariable-calculus/07-extrema/summary.md
source_hash: "1f13f232"
translator: agent
reviewed_by: ""
---

- Tại một cực trị địa phương nằm ở điểm trong của một hàm khả vi, gradient bằng không (@thm:fermat-rn). Một điểm có $\nabla f(\mathbf{a}) = \mathbf{0}$ là một điểm tới hạn (@def:critical-point). Không phải mọi điểm tới hạn đều là cực trị, và một cực trị nằm trên biên hay tại một điểm không có đạo hàm không nhất thiết là điểm tới hạn.
- Một ma trận đối xứng là xác định dương, xác định âm, không xác định dấu hay nửa xác định tùy theo dấu của các giá trị riêng của nó. Một dạng xác định dương thỏa mãn $\mathbf{h}^{\mathsf T} A \mathbf{h} \ge \lambda_{\min} \lVert \mathbf{h} \rVert^2$ (@lem:ext-definite-bound). Với một ma trận $2 \times 2$, định thức và một phần tử trên đường chéo quyết định loại (@prop:ext-two-by-two-forms).
- Tại một điểm tới hạn của một hàm thuộc lớp $C^2$, ma trận Hesse xác định dương cho một cực tiểu địa phương ngặt, ma trận xác định âm cho một cực đại địa phương ngặt, và ma trận không xác định dấu cho thấy không có cực trị (@thm:second-derivative-test-rn). Với hai biến, $D = f_{xx} f_{yy} - f_{xy}^2 > 0$ cho một cực trị, loại của nó theo dấu của $f_{xx}$, và $D < 0$ cho một điểm yên ngựa (@prop:two-by-two-test).
- Một điểm tới hạn không có cực trị là một điểm yên ngựa (@def:saddle-point). Khi ma trận Hesse suy biến, tiêu chuẩn không cho kết luận, và các số hạng cấp cao hơn quyết định, như với $x^2 \pm y^4$ và yên ngựa con khỉ. Cực tiểu trên mỗi đường thẳng qua một điểm không cho cực tiểu tại điểm đó (@ex:ext-peano).
- Một hàm liên tục trên một tập compact đạt các cực trị của nó tại các điểm tới hạn nằm trong phần trong hoặc trên biên (@prop:ext-candidates): hãy so sánh các giá trị. Một hàm bức liên tục trên $\mathbb{R}^n$ có cực tiểu toàn cục (@prop:ext-coercive-min).
- Bình phương sai số $\lVert A\mathbf{x} - \mathbf{b} \rVert^2$ có gradient $2A^{\mathsf T}(A\mathbf{x} - \mathbf{b})$, và các điểm cực tiểu của nó là các nghiệm của hệ phương trình chuẩn (@prop:least-squares-minimum).
- Một hàm thuộc lớp $C^2$ trên một tập mở lồi là lồi khi và chỉ khi ma trận Hesse của nó nửa xác định dương tại mọi điểm (@prop:ext-convex-hessian), và mỗi điểm tới hạn của một hàm lồi là một cực tiểu toàn cục (@thm:convex-critical-global).
- Phương pháp hạ gradient bước theo hướng $-\nabla f$ (@alg:gradient-descent). Trên một hàm bậc hai với bước cố định, phương pháp hội tụ khi $0 < t < 2/\lambda_{\max}$, tốt nhất với hệ số $(\kappa - 1)/(\kappa + 1)$ mỗi bước, và hội tụ chậm khi $\kappa = \lambda_{\max}/\lambda_{\min}$ lớn.
