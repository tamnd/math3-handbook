---
title: Tập lồi và sự tách
source: content/C4-optimization/01-convex-sets/index.md
source_hash: "ebc1b4a9"
translator: agent
reviewed_by: ""
---

Một trang trại nuôi gia súc bằng hai loại thức ăn. Một kilôgam thức ăn thứ nhất chứa 2, 1 và 1 đơn vị các chất dinh dưỡng $N_1$, $N_2$ và $N_3$, và một kilôgam thức ăn thứ hai chứa 1, 1 và 3 đơn vị. Mỗi con vật cần ít nhất 4, 3 và 6 đơn vị mỗi ngày. Với $x$ kilôgam thức ăn thứ nhất và $y$ kilôgam thức ăn thứ hai, khẩu phần là đủ khi
$$ 2x + y \ge 4 , \qquad x + y \ge 3 , \qquad x + 3y \ge 6 , \qquad x \ge 0 , \quad y \ge 0 . $$ {#eq:cvxs-diet}
Mỗi bất đẳng thức xác định một nửa mặt phẳng, và @fig:cvxs-opening vẽ miền mà năm nửa mặt phẳng cắt ra. Miền này có bốn góc và kéo dài mãi lên trên và sang phải.

::: figure fig:cvxs-opening {fig=c4-cvxs-opening width=0.8}
Các khẩu phần thỏa mãn @eq:cvxs-diet: miền được tô màu, nằm ở phía đúng của mỗi đường thẳng, với các góc $(0, 4)$, $(1, 2)$, $(\frac32, \frac32)$ và $(6, 0)$. Đường nét đứt $3x + 2y = 7$ chỉ chạm miền tại $(1, 2)$, khẩu phần rẻ nhất khi giá thức ăn là 3 và 2 mỗi kilôgam.
:::

Cho giá thức ăn là 3 và 2 mỗi kilôgam. Khẩu phần rẻ nhất cực tiểu hóa $3x + 2y$ trên miền. Khi $c$ tăng, các đường thẳng song song $3x + 2y = c$ quét qua mặt phẳng, và đường đầu tiên gặp miền là $3x + 2y = 7$, chỉ tại góc $(1, 2)$. Vì sao không có khẩu phần nào có giá dưới 7? Tổng của hai nhu cầu đầu là $3x + 2y \ge 7$. Vậy các nhân tử $(1, 1, 0)$, mỗi nhân tử cho một nhu cầu, chứng minh rằng 7 là giá trị nhỏ nhất.

Cả cuốn sách phát triển từ hình này. Miền là một tập lồi: với hai khẩu phần, nó chứa mọi hỗn hợp của chúng. Giá trị nhỏ nhất đạt tại một góc, một điểm cực biên. Chứng minh tính tối ưu là một tổng của các ràng buộc với các nhân tử không âm, và đường thẳng $3x + 2y = 7$ tách miền khỏi các điểm có giá thấp hơn. Chương này trình bày hình học đứng sau những từ đó trong $\mathbb{R}^n$. Nội dung gồm tập lồi, bao, nón và nón đối ngẫu, điểm gần nhất trong một tập lồi đóng, sự tách bằng siêu phẳng, bổ đề Farkas về các bất đẳng thức tuyến tính vô nghiệm, và các điểm cực biên của tập đa diện. Các Chương 3 và 4 biến các nhân tử thành lý thuyết về tính tối ưu và đối ngẫu, và Chương 5 biến các góc thành phương pháp đơn hình.

Các chương trình nằm trong `examples/C4/convex/`. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/`, chương trình này kiểm tra các con số của hình.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định một tập có lồi hay không;
- viết một điểm của một bao lồi trong $\mathbb{R}^n$ thành một tổ hợp lồi của không quá $n + 1$ điểm (định lý Carathéodory);
- tìm nón đối ngẫu của một nón, và chứng minh rằng góc tọa độ không âm, nón bậc hai và nón các ma trận nửa xác định dương là tự đối ngẫu;
- tính phép chiếu lên một hộp, một quả cầu, một nửa không gian và đơn hình chuẩn, và kiểm tra một ứng viên bằng tiêu chuẩn góc tù;
- tách một điểm khỏi một tập lồi đóng, và tìm một siêu phẳng tựa tại một điểm biên;
- chứng minh bổ đề Farkas, và tìm một bằng chứng rằng một hệ tuyến tính vô nghiệm;
- tìm các điểm cực biên của một tập đa diện từ các ràng buộc tích cực của nó, và đếm các đỉnh và các mặt của hình lập phương, đa diện chéo và đơn hình.

## Kiến thức cần có

Từ N2 bạn cần [[euclidean-norm|chuẩn Euclid]] (@def:euclidean-norm) và các [[norm|chuẩn]] khác (@def:rn-norm), [[hyperplane|siêu phẳng]] (@def:hyperplane) và khoảng cách đến một siêu phẳng (@prop:rn-distance-hyperplane). Bạn cũng cần [[open-set|tập mở]] và [[closed-set|tập đóng]], [[interior|phần trong]], [[closure|bao đóng]] và [[boundary|biên]] (@def:open-set, @def:closed-set, @def:interior, @def:closure, @def:boundary). Sau cùng, bạn cần [[compact-set|tập compact]] (@def:compact-rn) với các định lý Heine và Borel (@thm:heine-borel), Bolzano và Weierstrass (@thm:bolzano-weierstrass-rn) và định lý giá trị cực trị (@thm:extreme-value-rn), và các [[convex-set|tập lồi]] của @sec:top-connected. Từ N3 bạn cần [[complete-metric-space|không gian mêtric đầy đủ]] (@def:cmpl-complete) và [[lipschitz-map|ánh xạ Lipschitz]] (@def:mcont-lipschitz). Từ A1 bạn cần [[inner-product|tích trong]] (@def:inner-product), [[orthogonal-projection|phép chiếu trực giao]] lên một không gian con (@def:orthogonal-projection, @thm:best-approximation), các ma trận [[positive-semidefinite|nửa xác định dương]] (@def:positive-semidefinite) và định lý phổ (@thm:spectral-real). Từ A2 bạn cần [[linear-functional|phiếm hàm tuyến tính]] và [[dual-space|không gian đối ngẫu]] (@def:dual-functional, @def:dual-space), và các siêu phẳng qua 0 như hạt nhân của chúng (@prop:dual-hyperplane).
