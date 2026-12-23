---
title: "Ghi chú"
source: content/T3-analytic-number-theory/07-explicit-formula/notes.md
source_hash: "4fff0e1f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1859, Riemann phát biểu công thức cho số các số nguyên tố, cùng với phác thảo của một chứng minh, và ông cũng phát biểu công thức cho số các không điểm tới độ cao $T$ [@riemann1859]. Năm 1895, H. von Mangoldt chứng minh các công thức tường minh, trong đó có công thức cho $\psi(x)$ [@vonmangoldt1895]. Năm 1905, ông đưa ra chứng minh của công thức cho $N(T)$ với sai số $O(\log T)$ [@vonmangoldt1905]. Chứng minh ngắn bằng công thức Jensen là theo R. Backlund [@backlund1918]. Năm 1908, O. Perron chứng minh công thức mang tên ông cho các chuỗi Dirichlet tổng quát [@perron1908].

Năm 1899, Ch.-J. de la Vallée Poussin chứng minh số hạng sai số chứa $\sqrt{\log x}$ [@vallee1899]. Năm 1901, H. von Koch chỉ ra giả thuyết Riemann cho điều gì [@vonkoch1901], và năm 1976, L. Schoenfeld tìm ra các hằng số tốt [@schoenfeld1976]. Năm 1914, J. E. Littlewood chứng minh rằng $\pi(x) - \operatorname{li}(x)$ đổi dấu vô hạn lần [@littlewood1914].

## Đi tiếp từ đây

Chương 8 dùng @thm:anxf-explicit-l với một không điểm ngoại lệ. Chương 11 chứng minh mà không cần giả thuyết nào rằng sai số nhỏ về trung bình theo các môđun tới gần $\sqrt x$. Chương 12 xét $x$ trong một khoảng ngắn, và ở đó số các không điểm có $\beta_\rho$ lớn quyết định kết quả.

@thm:anxf-smooth ghép một tổng theo các lũy thừa nguyên tố với một tổng theo các không điểm. Điều này tương tự công thức Poisson, công thức ghép một tổng trên $\mathbb{Z}$ với một tổng trên nhóm đối ngẫu. A. P. Guinand [@guinand1948] và A. Weil [@weil1952b] đưa công thức tường minh về dạng này. Cuốn N8 phát triển tính đối ngẫu của giải tích Fourier, và T18 dùng nó để nghiên cứu tương quan của các không điểm của $\zeta(s)$.

## Sách khác

Cuốn [@davenport2000, Các chương 15 đến 19] là khuôn mẫu cho các chứng minh với những hằng số không phụ thuộc vào $q$. Cuốn [@montgomeryvaughan2007, Các chương 5, 12, 13 và 15] có công thức Perron dưới nhiều dạng hơn, công thức dạng trơn và các định lý về dao động. Cuốn [@ingham1932, Các chương 4 và 5] chứng minh định lý Littlewood. Cuốn [@titchmarsh1986, Chương 9] viết nhiều hơn về $N(T)$ và $S(T)$. Cuốn [@edwards1974] theo sát Riemann và von Mangoldt.

Mathlib [@mathlib2026] có tập các không điểm là `riemannZetaZeros`, định lý `IsCompact.inter_riemannZetaZeros_finite`, và phương trình hàm của $\frac{\zeta'}{\zeta}$ là `logDeriv_riemannZeta_one_sub`. Vào lúc viết, chúng tôi không tìm thấy ở đó công thức Perron, phép đếm các không điểm hay công thức tường minh. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch07ExplicitFormula.lean`.
