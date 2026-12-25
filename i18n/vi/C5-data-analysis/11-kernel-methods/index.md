---
title: "Các phương pháp hạch"
source: content/C5-data-analysis/11-kernel-methods/index.md
source_hash: "3c3ac971"
translator: agent
reviewed_by: ""
---

@fig:krn-opening cho thấy hai vành mô phỏng, cũng là các vành của Chương 7 nếu bạn đã đọc chương đó: 150 điểm trên một đường tròn bán kính 1 và 150 điểm trên một đường tròn bán kính 3. Lần này mỗi điểm có một nhãn, trong hoặc ngoài. Không có đường thẳng nào trong mặt phẳng tách được hai nhãn. Thêm bình phương khoảng cách đến gốc tọa độ làm tọa độ thứ ba, thì một mặt phẳng tách được chúng.

::: figure fig:krn-opening {fig=c5-krn-opening width=0.95}
Các vành mô phỏng cùng nhãn của chúng (hạt giống 20261223). (a) Vành trong là các chấm đặc và vành ngoài là các chấm rỗng trong mặt phẳng. Không có đường thẳng nào tách được chúng, nhưng đường tròn nét đứt bán kính 2 thì tách được. (b) Ánh xạ $(x_1, x_2) \mapsto (x_1, x_2, x_1^2 + x_2^2)$ nâng các điểm lên một mặt paraboloid, được vẽ với chiều cao co lại theo tỉ lệ 1/3. Vành trong nằm dưới độ cao 1.75 và vành ngoài nằm trên độ cao 7.31, nên mặt phẳng ở độ cao 4 tách được chúng. Mặt phẳng này cắt paraboloid theo đường tròn bán kính 2.
:::

Một phương pháp tuyến tính trên các tọa độ mới là một phương pháp phi tuyến trên các tọa độ cũ. Nếu phương pháp chỉ dùng dữ liệu qua các tích trong, ta có thể thay mỗi tích trong bằng một hạch $k(x, y)$ và không bao giờ phải dựng các tọa độ mới, vốn có thể nhiều vô hạn.

Lý thuyết cho ta các hạch xác định dương, các không gian Hilbert hạch tái sinh nơi các hàm được khớp cư trú, và định lý biểu diễn, định lý đưa một phép khớp về $n$ con số. Với chúng, ta khớp mức tiết kiệm nhiên liệu theo mã lực, phân loại các vành và các khối u của Chương 5, và tìm ra các vành bằng các thành phần chính hạch mà không cần nhãn của chúng. Mục cuối cùng đổi hạch chính xác lấy các đặc trưng ngẫu nhiên, vốn mở rộng được cho dữ liệu lớn.

Các chương trình nằm trong `examples/C5/kernel/`.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một hàm có phải là hạch xác định dương hay không, và chứng minh rằng hạch Gauss là một hạch như vậy;
- dựng không gian Hilbert hạch tái sinh của một hạch, và chặn một hàm bằng chuẩn của nó;
- chứng minh định lý biểu diễn, và giải hồi quy ridge hạch dưới dạng đóng;
- suy ra máy vectơ hỗ trợ hạch và bài toán đối ngẫu của nó từ C4, và giải bài toán đối ngẫu bằng tối ưu cực tiểu tuần tự;
- tính các thành phần chính hạch từ ma trận Gram đã quy tâm;
- xấp xỉ hạch Gauss bằng các đặc trưng Fourier ngẫu nhiên, và chặn sai số bằng bất đẳng thức Hoeffding.

## Kiến thức cần có

Từ A1, bạn cần [[inner-product-space|không gian tích trong]] (@def:inner-product-space), bất đẳng thức Cauchy-Schwarz (@thm:orth-cauchy-schwarz), định lý Pythagoras (@prop:orth-pythagoras), [[orthogonal-projection|các phép chiếu trực giao]] (@def:orthogonal-projection, @prop:orth-projection-formula, @thm:best-approximation), các ma trận [[positive-semidefinite|nửa xác định dương]] (@def:positive-semidefinite) và định lý phổ (@thm:spectral-real). Từ N3, bạn cần [[completion|bổ sung đầy đủ]] của một không gian mêtric (@def:cmpl-completion, @thm:cmpl-completion-exists). Từ C4, bạn cần [[support-vector-machine|máy vectơ hỗ trợ]] với lề mềm và bài toán đối ngẫu của nó (@eq:ldual-soft-margin, @prop:ldual-svm-dual), [[strong-duality|đối ngẫu mạnh]] (@thm:ldual-strong-duality), định lý KKT cho các bài toán lồi (@thm:kkt-convex-slater) và phương pháp theo cặp @alg:ldual-svm-coordinate. Từ P1, bạn cần bất đẳng thức Hoeffding (@thm:hoeffding). Từ tập này, bạn cần ma trận Gram của Chương 1 (@def:dmx-gram), các spline hồi quy của Chương 2 (@def:linm-regression-spline) và các thành phần chính của Chương 3 (@alg:eym-pca, @prop:eym-gram-trick).
