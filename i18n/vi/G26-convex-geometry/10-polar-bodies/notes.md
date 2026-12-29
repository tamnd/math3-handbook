---
title: "Ghi chú"
source: content/G26-convex-geometry/10-polar-bodies/notes.md
source_hash: "1e75225e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Fradelizi, Meyer và Zvavitch trình bày lịch sử của tích thể tích trong bài tổng quan của họ [@fradelizimeyerzvavitch2023, Section 1]. Họ nói rằng Blaschke chứng minh cận trên của @thm:plbd-blaschke-santalo trong các số chiều $2$ và $3$, và Santaló mở rộng các kết quả của Blaschke cho mọi số chiều với cùng các công cụ. Họ nêu tên Petty là người đầu tiên chứng minh trường hợp dấu bằng xảy ra, và lưu ý rằng lập luận của Santaló cho trường hợp này có một lỗ hổng. Các chứng minh ban đầu dựa trên bất đẳng thức đẳng chu afin [@fradelizimeyerzvavitch2023, Section 2].

Meyer và Pajor chứng minh bất đẳng thức này bằng phép đối xứng hóa Steiner [@meyerpajor1990], và Mục 2.1 của bài tổng quan phác họa chứng minh của họ. @sec:plbd-inequality đi theo con đường này, với @lem:plbd-one-dimensional là bước theo một biến.

Bài tổng quan nói rằng Mahler tìm ra hai cận dưới trong mặt phẳng. Ông làm việc với các đa giác, nên ông không thể tìm ra các trường hợp dấu bằng xảy ra. Bài tổng quan ghi nhận trường hợp dấu bằng xảy ra là của Meyer cho các vật thể tổng quát trong mặt phẳng, và của Reisner cho các vật thể đối xứng. Bài tổng quan nói rằng Mahler phát biểu tường minh giả thuyết cho các vật thể tổng quát, nhưng không phát biểu giả thuyết đối xứng [@fradelizimeyerzvavitch2023, Section 3]. Iriyeh và Shibata ghi nhận giả thuyết đối xứng là từ bài báo năm 1939 của ông [@mahler1939].

Với các vật thể không điều kiện, bài tổng quan ghi nhận chứng minh đầu tiên là của Saint Raymond và đi theo chứng minh của Meyer [@meyer1986], như @sec:plbd-mahler [@fradelizimeyerzvavitch2023, Section 3.4]. Reisner chứng minh cận này cho các zonoid [@reisner1986], và Gordon, Meyer và Reisner đưa ra một chứng minh thứ hai bằng quy nạp theo số chiều [@gordonmeyerreisner1988]. Bài tổng quan trình bày cả hai [@fradelizimeyerzvavitch2023, Section 3.3].

Bourgain và Milman chứng minh rằng $n \, \mathcal{P}(K)^{1/n}$ nằm giữa hai hằng số dương [@bourgainmilman1987]. Kuperberg đưa ra một chứng minh khác bằng các phương pháp của hình học vi phân và tìm được một hằng số tường minh [@kuperberg2008]. Bài tổng quan mô tả cả hai bước này [@fradelizimeyerzvavitch2023, Section 4]. Iriyeh và Shibata chứng minh giả thuyết đối xứng trong $\mathbb{R}^3$ bằng một chứng minh dài khoảng sáu mươi trang [@iriyehshibata2020]. Fradelizi, Hubard, Meyer, Roldán-Pensado và Zvavitch đưa ra một chứng minh ngắn hơn, dựa trên một kết quả về việc chia vật thể thành các phần bằng nhau [@fradelizi2022]. Bài tổng quan trình bày chứng minh thứ hai này [@fradelizimeyerzvavitch2023, Section 3.5].

Barthe và Fradelizi chứng minh giả thuyết cho các vật thể tổng quát có nhiều phép đối xứng qua siêu phẳng [@barthefradelizi2013]. Mục 2 trong bài báo của họ xét các vật thể trong mặt phẳng được một nhóm phép quay cấp $m$ giữ nguyên, và @exr:plbd-rotation đi theo mục đó.

## Đi tiếp từ đây

Chương 11 giải bài toán Minkowski. Chương đó viết $\operatorname{vol}(K)$ thành một tích phân của $h_K$ theo độ đo diện tích mặt của $K$. Phần 4 của @prop:plbd-radial viết $\operatorname{vol}(K^\circ)$ thành một tích phân của $h_K^{-n}$ theo độ đo của mặt cầu, nên hai công thức này nối hàm tựa với cả hai thể tích của tích. Chương 12 nghiên cứu các hàm định giá trên các vật thể lồi, tức là các hàm có tính cộng tính theo nghĩa $\mu(K \cup L) + \mu(K \cap L) = \mu(K) + \mu(L)$. Thể tích là một hàm định giá, và định lý Hadwiger mô tả mọi hàm định giá liên tục không thay đổi qua các phép dời hình.

Ellipsoid John của Chương 9 đặt mỗi vật thể đối xứng vào giữa một ellipsoid $E$ và $\sqrt{n} E$. @exr:plbd-john từ đó cho một cận dưới đầu tiên của tích, và bài tổng quan lưu ý rằng phép quy về này đã cho các cận thô [@fradelizimeyerzvavitch2023, Section 1]. @exr:plbd-functional-line là trường hợp $n = 1$ của một dạng của bất đẳng thức Blaschke-Santaló cho các hàm. Bài tập này dùng bất đẳng thức Prékopa và Leindler được phát biểu trong @sec:brmk-stability.

Mathlib [@mathlib2026] có tập cực của một tập đối với một ánh xạ song tuyến tính là `LinearMap.polar`, cùng với `LinearMap.polar_antitone`, `LinearMap.polar_union`, bao hàm thức `LinearMap.subset_bipolar` và `LinearMap.tripolar_eq_polar`. Mathlib có phiếm hàm Minkowski của một tập là `gauge`, cùng với `gauge_add_le` và `gauge_le_one_iff_mem_closure`, và thể tích của một hình cầu Euclid là `EuclideanSpace.volume_ball`. Khi tìm trong bản Mathlib đã cố định các từ Santaló, volume product, Steiner symmetrization, zonoid và support function, ta không thấy từ nào trong số này. Từ Mahler chỉ xuất hiện trong độ đo Mahler của một đa thức, và từ Hanner chỉ xuất hiện trong một bất đẳng thức cho các không gian lồi đều. Vì vậy @exr:plbd-interval tính trực tiếp một tập cực trong một chiều.
