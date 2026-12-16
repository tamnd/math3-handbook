---
title: Xấp xỉ tốt nhất và đa thức Chebyshev
source: content/C1-numerical-analysis/04-best-approximation/index.md
source_hash: "ad94d3d5"
translator: agent
reviewed_by: ""
---

Chương 3 cố định các điểm trước rồi hỏi đa thức nội suy tốt đến mức nào. Chương này đặt câu hỏi theo chiều ngược lại: trong mọi đa thức bậc $n$, đa thức nào gần $f$ nhất, và nó gần đến mức nào? Với chuẩn max, câu trả lời có một hình dạng rõ ràng. @fig:bap-opening cho thấy sai số của đa thức tốt nhất bậc 4 cho $e^{x}$ trên $[-1, 1]$.

::: figure fig:bap-opening {fig=c1-bap-opening width=0.95}
Sai số $e^{x} - p^*(x)$ của xấp xỉ tốt nhất $p^*$ bậc 4 cho $e^{x}$ trên $[-1, 1]$, theo đơn vị $10^{-4}$. Nó chạm các đường nét đứt $\pm E_4$, với $E_4 = 5.4667 \cdot 10^{-4}$, tại sáu điểm (các chấm), với dấu xen kẽ, trong đó có hai đầu mút.
:::

Sai số dao động giữa $+E_4$ và $-E_4$ tại sáu điểm, nhiều hơn bậc hai điểm. Định lý dao động đều của @sec:bap-minimax nói rằng dạng này đặc trưng cho xấp xỉ tốt nhất, và thuật toán Remez dùng nó để tính $p^*$. Trên đường đi, chương này xét chuẩn 2, nơi xấp xỉ tốt nhất là một phép chiếu trực giao và các đa thức trực giao thay cho các đơn thức có điều kiện xấu. Sau đó chương này xét các đa thức Chebyshev, chúng giải chính xác bài toán đơn giản nhất thuộc loại này. Tiếp theo, chuỗi Chebyshev giải thích $E_n(f)$ giảm nhanh đến mức nào, và mục cuối chỉ ra rằng phép nội suy trên các điểm Chebyshev tốt gần bằng xấp xỉ tốt nhất và rẻ hơn nhiều.

Các chương trình nằm trong `examples/C1/approx/`, và mỗi hình được vẽ bởi một chương trình trong `figs/C1/` có kiểm tra các con số của hình.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng xấp xỉ tốt nhất từ một không gian con hữu hạn chiều tồn tại, và xác định khi nào nó duy nhất;
- tính các xấp xỉ bình phương tối thiểu bằng đa thức trực giao, và giải thích vì sao ma trận Hilbert là một cách tồi để tìm chúng;
- dùng hệ thức truy hồi ba số hạng cho các đa thức Legendre và Chebyshev, và chứng minh tính chất cực tiểu của $T_n$;
- phát biểu và chứng minh định lý dao động đều, và dùng nó để kiểm tra một ứng viên cho xấp xỉ tốt nhất;
- chạy thuật toán Remez và kẹp $E_n(f)$ giữa hai cận ở mỗi bước;
- chặn các hệ số Chebyshev của $f$ theo độ trơn của nó, và ước lượng số điểm mà một đa thức nội suy Chebyshev cần để đạt một độ chính xác cho trước.

## Kiến thức cần có

Từ N1, bạn cần [[uniform-norm|chuẩn đều]] (@def:uniform-norm), định lý giá trị cực trị (@thm:extreme-value) và định lý xấp xỉ Weierstrass (@thm:weierstrass-approximation). Từ N2, bạn cần các tiên đề của một [[norm|chuẩn]] (@def:rn-norm), sự tương đương của các chuẩn trên $\mathbb{R}^{m}$ (@thm:norms-equivalent) và định lý Heine-Borel (@thm:heine-borel). Từ A1, bạn cần [[inner-product|tích trong]] và [[orthogonal-projection|phép chiếu trực giao]] (@thm:best-approximation), [[gram-schmidt|quá trình Gram-Schmidt]] (@thm:gram-schmidt), [[normal-equations|hệ phương trình chuẩn]] (@def:normal-equations) và các hệ số Fourier (@def:fourier-coefficient). Chương 3 cho đa thức nút (@def:itp-node-polynomial), các điểm Chebyshev (@def:itp-chebyshev-points) và bất đẳng thức Lebesgue (@thm:itp-lebesgue).
