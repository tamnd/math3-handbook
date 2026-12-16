---
title: Ghi chú
source: content/N3-real-analysis/14-stone-weierstrass/notes.md
source_hash: "da4aa836"
translator: agent
reviewed_by: ""
---

## Lịch sử

Karl Weierstrass công bố định lý xấp xỉ của ông năm 1885, thành hai phần trong các báo cáo của Viện Hàn lâm Berlin [@weierstrass1885]. Ông làm trơn một hàm liên tục bằng nhân $e^{-t^2/s}$ của phương trình truyền nhiệt, như trong @exr:sw-heat, và thay hàm trơn đó bằng các tổng riêng của chuỗi lũy thừa của nó. Cũng bài báo đó chứng minh rằng các đa thức lượng giác xấp xỉ mỗi hàm tuần hoàn liên tục. Nhiều chứng minh mới tiếp nối. Henri Lebesgue, trong bài báo đầu tiên của ông năm 1898, đưa định lý về một hàm duy nhất $|x|$ [@lebesgue1898]. Ông xấp xỉ $|x| = \sqrt{1 - (1 - x^2)}$ bằng các tổng riêng của chuỗi nhị thức, và xấp xỉ mỗi hàm liên tục bằng các đường gấp khúc, là tổng các bội của các hàm $|x - c|$. Edmund Landau đưa ra chứng minh của @thm:sw-weierstrass năm 1908, với các nhân đa thức $(1 - t^2)^n$ [@landau1908]. Sergei Bernstein đưa ra chứng minh của N1 năm 1912, với luật số lớn cho phép tung đồng xu [@bernstein1912]. Allan Pinkus kể lại lịch sử của các chứng minh này [@pinkus2000].

Marshall Stone tìm ra định lý tổng quát năm 1937, trong một bài báo dài về các vành hàm liên tục trên các không gian compact [@stone1937]. Năm 1948, ông công bố một chứng minh đơn giản hơn cho đông đảo độc giả [@stone1948]. Chứng minh đó có cấu trúc của @sec:sw-lattices và @sec:sw-theorem: xấp xỉ $|t|$, tính đóng với max và min, và lập luận compact. Năm 1959, Louis de Branges đưa ra một chứng minh ngắn thuộc một loại khác [@debranges1959]. Chứng minh này dùng các độ đo triệt tiêu trên đại số và các điểm cực biên của một tập lồi gồm các độ đo như vậy, những thứ mà N7 cung cấp. Năm 1914, Herman Müntz chứng minh định lý của @exr:sw-muntz về các lũy thừa $x^{\lambda_k}$, trả lời một câu hỏi của Bernstein [@muntz1914].

Pafnuty Chebyshev mở đầu việc nghiên cứu xấp xỉ đều tốt nhất năm 1854, trong một hồi ký về các cơ cấu thanh dẫn hướng cần piston của máy hơi nước [@chebyshev1854]. Ông tìm đa thức có bậc cho trước và hệ số cao nhất bằng $1$ lệch khỏi không ít nhất trên một khoảng, và tìm ra các đa thức $T_n$ của @prop:sw-chebyshev-minimal. Ông cũng tìm ra sự xen kẽ của sai số tại các điểm cực trị. Các chứng minh đầy đủ của định lý ở dạng @thm:sw-equioscillation, cho mọi hàm liên tục, xuất hiện vào đầu thế kỷ hai mươi. Evgeny Remez công bố thuật toán trao đổi năm 1934 [@remez1934]. Trong thời đại máy tính, nó trở thành cách tiêu chuẩn để tính các xấp xỉ đa thức và hữu tỉ mà các thư viện dùng cho các hàm sơ cấp.

## Đi tiếp từ đây

N5 Giải tích phức chứng minh định lý Runge: trên một tập compact có phần bù liên thông, mỗi hàm chỉnh hình gần tập đó là giới hạn đều của các đa thức theo $z$. N7 Giải tích hàm mô tả không gian đối ngẫu của $C(K)$ bằng các độ đo, và dùng nó cho các chứng minh tính trù mật theo kiểu de Branges. G1 Tôpô chứng minh định lý Stone-Weierstrass trên các không gian Hausdorff compact. N8 Giải tích Fourier chứng minh định lý Fejér, một dạng kiến thiết của @cor:sw-trigonometric. C1 Giải tích số dùng các điểm Chebyshev cho phép nội suy, và dùng chuỗi Chebyshev cùng thuật toán Remez để xấp xỉ các hàm trong số học dấu phẩy động.

## Sách khác

[@rudin1976, Chapter 7] chứng minh định lý Weierstrass bằng các nhân Landau, như trong @sec:sw-weierstrass, rồi chứng minh định lý Stone-Weierstrass ở dạng thực và dạng phức. [@trefethen2019] trình bày các đa thức Chebyshev, phép nội suy Chebyshev, xấp xỉ tốt nhất và thuật toán Remez, với các thí nghiệm số. [@pinkus2000] khảo sát các chứng minh của định lý Weierstrass từ năm 1885 trở đi. Trong Mathlib, các đa thức trên một tập tạo thành đại số con `polynomialFunctions`, và tính trù mật của chúng trên một khoảng là `polynomialFunctions_closure_eq_top'`, với `exists_polynomial_near_of_continuousOn` cho một hàm và `bernsteinApproximation_uniform` cho chứng minh Bernstein. Bao đóng của một đại số con là `Subalgebra.topologicalClosure`, và tính tách điểm là `Subalgebra.SeparatesPoints`. Các bước về dàn là `ContinuousMap.abs_mem_subalgebra_closure`, `ContinuousMap.sup_mem_subalgebra_closure` và `ContinuousMap.sublattice_closure_eq_top`. Định lý là `ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints`, và dạng phức là `ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints`. Tính trù mật của các đa thức lượng giác là `span_fourier_closure_eq_top`, và các đa thức Chebyshev là `Polynomial.Chebyshev.T`. Mathlib không có dạng nào của @thm:sw-equioscillation [@mathlib2026].
