---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/notes.md
source_hash: "fe9f6358"
translator: agent
reviewed_by: ""
---

## Lịch sử

Alfred Tauber chứng minh hai định lý của ông năm 1897, trong một bài báo dài năm trang [@tauber1897]. Năm 1910, Godfrey Harold Hardy chỉ ra rằng đối với các trung bình cộng, điều kiện $n a_n = O(1)$ là đủ [@hardy1910]. Cũng trong năm đó, Edmund Landau nhận thấy rằng trong trường hợp ấy một cận từ một phía là đủ [@landau1910]. Trường hợp của phương pháp Abel khó hơn. John Edensor Littlewood chứng minh trường hợp này năm 1911, và ông cũng chỉ ra rằng không thể làm yếu điều kiện [@littlewood1911]. Hardy và Littlewood dùng tên Tauber để gọi các định lý thuộc loại này. Năm 1914, hai ông tìm ra điều kiện một phía cho các chuỗi lũy thừa [@hardylittlewood1914].

Năm 1930, Jovan Karamata đưa ra một chứng minh dài hai trang bằng đa thức [@karamata1930]. Một năm sau, ông xét các tích phân Laplace-Stieltjes theo cùng cách đó [@karamata1931]. Đó là nội dung của @exr:taub-stieltjes.

Bài báo đầu tiên của Norbert Wiener về các định lý Tauber ra đời năm 1928 [@wiener1928]. Định lý tổng quát có trong một bài báo năm 1932, trong đó ông cũng suy ra định lý số nguyên tố [@wiener1932], và trong cuốn sách năm 1933 của ông [@wiener1933]. Năm 1931, Shikao Ikehara công bố định lý về chuỗi Dirichlet mà ngày nay mang tên cả hai người [@ikehara1931]. Năm 1938, Harry Raymond Pitt tìm ra dạng cho các hàm giảm chậm [@pitt1938]. Năm 1945, Albert Edward Ingham thấy cách đi từ các giai thừa đến $\psi$ bằng định lý Wiener [@ingham1945]. @sec:taub-prime của chúng tôi theo ý tưởng của ông. Năm 1980, Donald Newman thay biến đổi Fourier bằng một tích phân chu tuyến ngắn gọn [@newman1980]. Đó là con đường của T3.

## Đi tiếp từ đây

Chương 3 của tập này nghiên cứu các phương pháp khả tổng, và trong @sec:smby-kernel là các phương pháp dùng một nhân. Một định lý của chương này đi ngược lại từ một phương pháp như thế. Trong Chương 10, biến đổi Laplace ngược cần thông tin về một hàm trên cả một đường thẳng, cũng như định lý Wiener-Ikehara. Mục 11.5 xét các tổng mà chuỗi Dirichlet có một cực điểm cấp cao hơn, như chuỗi trong @ex:taub-divisors.

Trong xác suất, @exr:taub-stieltjes nối dáng điệu của một biến đổi Laplace ở gần 0 với độ lớn của một hàm phân phối tại vô cực. Định lý về các tịnh tiến cũng có trong N7, bằng ngôn ngữ của các [[banach-algebra|đại số Banach]].

## Sách khác

Cuốn [@korevaar2004, Chương 1 đến 3] trình bày các định lý của Tauber, của Hardy và Littlewood, và của Wiener với nhiều biến thể. Cuốn [@hardy1949, Chương 7] có các định lý về chuỗi lũy thừa, và Chương 12 của cuốn đó nói về định lý Wiener. Về định lý số nguyên tố với số hạng sai số, xem [@montgomeryvaughan2007].

Trong Mathlib [@mathlib2026], định lý số nguyên tố có ở nhiều dạng: `Chebyshev.tendsto_psi_div_atTop` cho $\psi$, `Chebyshev.isEquivalent_theta_id` cho tổng của các $\ln p$, và `Nat.isEquivalent_primeCounting` cho $\pi$. Cận của @lem:taub-chebyshev là `Chebyshev.psi_le_const_mul_self`, và `riemannZeta_ne_zero_of_one_le_re` nói rằng $\zeta$ không có không điểm nào với $\operatorname{Re} s \ge 1$. Định lý `WienerIkehara.tendsto_sum_div` có dạng cho chuỗi Dirichlet, trong đó một cận của các tổng là giả thiết thêm. Bổ đề Riemann-Lebesgue là `Real.zero_at_infty_fourier`. Mathlib không có định lý nào của Tauber, Karamata, Hardy và Littlewood, Wiener hay Pitt. Một chứng minh của @thm:taub-tauber-first trong Lean có ở lời giải của @exr:taub-lean.
