---
title: "Mô hình tuyến tính trong thực hành"
source: content/C5-data-analysis/02-linear-models/index.md
source_hash: "bdd09a02"
translator: agent
reviewed_by: ""
---

Một chiếc xe mất bao nhiêu dặm trên một galông cho mỗi 1000 pound khối lượng tăng thêm? @fig:linm-opening vẽ mức tiết kiệm nhiên liệu của 392 chiếc xe theo khối lượng của chúng, cùng đường bình phương tối thiểu. Đường thẳng cho biết 7.6 dặm trên một galông. Nhưng các điểm bị cong, các xe đến từ ba khu vực, một vài xe nằm xa đường thẳng, và độ phân tán thay đổi theo khối lượng. Chương này khớp các mô hình tuyến tính tính đến từng sự kiện đó.

::: figure fig:linm-opening {fig=c5-linm-opening width=0.85}
Mức tiết kiệm nhiên liệu của 392 xe đầy đủ dữ liệu trong Auto MPG theo khối lượng của chúng. Đường bình phương tối thiểu $\hat y = 46.22 - 7.65\, x$, với $x$ là khối lượng tính bằng 1000 pound, giảm từ khoảng 34.0 dặm trên một galông ở 1600 pound xuống khoảng 7.2 ở 5100 pound. Đám mây điểm bị cong: nó dốc với các xe nhẹ và thoải hơn với các xe nặng.
:::

P2 Chương 10 đã trình bày lý thuyết của mô hình tuyến tính. Chương này nói về thực hành, trên một bảng dữ liệu thật: tính toán ổn định, đường cong và biến phân loại, chẩn đoán, và các mô hình khớp chống lại điểm ngoại lai hoặc bám theo một phân vị. Các chương trình nằm trong `examples/C5/linmodel`.

## Mục tiêu

Sau chương này, bạn có thể:

- khớp một mô hình tuyến tính bằng QR Householder, và chứng minh việc quy tâm thay đổi số điều kiện như thế nào;
- khớp đa thức và spline hồi quy, chặn số điều kiện của một thiết kế Vandermonde, và tính các B-spline;
- mã hóa một biến dự báo phân loại cùng các hiệu ứng tương tác của nó, và giải thích vì sao một mô hình có tương tác giữ lại các hiệu ứng chính;
- đọc biểu đồ phần dư, giá trị mũ và khoảng cách Cook, và biến đổi biến đáp ứng;
- chứng minh rằng một điểm xấu có thể phá hỏng bình phương tối thiểu, và khớp một ước lượng M Huber bằng IRLS với chứng minh rằng mỗi bước làm giảm hàm mục tiêu;
- chứng minh rằng một phân vị mẫu cực tiểu hóa hàm tổn thất check, và khớp hồi quy phân vị bằng phương pháp đơn hình.

## Kiến thức cần có

Từ P2 Chương 10: [[linear-regression-model|mô hình hồi quy tuyến tính]], [[design-matrix|ma trận thiết kế]] và [[indicator-regressor|biến hồi quy chỉ thị]] (@def:ols-design-matrix), [[least-squares-estimator|ước lượng bình phương tối thiểu]] (@thm:ols-estimator-formula), [[hat-matrix|ma trận mũ]] (@prop:ols-hat-properties), [[hat-value|giá trị mũ]] và [[cooks-distance|khoảng cách Cook]] (@def:ols-hat-value, @def:ols-cooks-distance). Từ P2 Chương 12: kiểm định F (@thm:nlm-f-test) và [[weighted-least-squares|bình phương tối thiểu có trọng số]] (@def:nlm-gls). Từ P2 Chương 1: [[median|trung vị]], [[sample-quantile|phân vị mẫu]] và [[median-absolute-deviation|độ lệch tuyệt đối trung vị]] (@def:desc-sample-quantile, @def:desc-mad). Từ A1: [[normal-equations|hệ phương trình chuẩn]], bình phương tối thiểu bằng QR và [[condition-number|số điều kiện]] (@thm:normal-equations, @thm:least-squares-qr, @def:condition-number). Từ C3 Chương 4: QR Householder và tính ổn định ngược của nó (@thm:qrl-ls-backward-stable). Từ C1 Chương 3: [[vandermonde-matrix|ma trận Vandermonde]] và [[cubic-spline|spline bậc ba]] (@def:itp-vandermonde, @def:itp-spline). Từ C4: [[convex-function|hàm lồi]] và [[subgradient|dưới gradient]] (Chương 2), và [[linear-program|quy hoạch tuyến tính]], bài toán đối ngẫu của nó và [[simplex-method|phương pháp đơn hình]] (Chương 5, @def:lpsx-dual, @thm:lpsx-duality, @alg:lpsx-revised). Từ Chương 1: dữ liệu Auto MPG và hạng của một mã hóa one-hot (@prop:dmx-one-hot-rank).
