---
title: Ghi chú
source: content/P2-statistics/07-bayesian-inference/notes.md
source_hash: "c2e1c85f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thomas Bayes mất năm 1761. Người bạn của ông, Richard Price, tìm thấy một tiểu luận trong các giấy tờ của ông và gửi nó đến Hội Hoàng gia, nơi in nó trong tập năm 1763 [@bayes1763]. Trong tiểu luận, một quả bóng được ném lên một mặt bàn phẳng, sao cho vị trí của nó có phân phối đều, và các lần ném tiếp theo rơi vào bên trái hoặc bên phải nó. Bayes tìm xác suất để vị trí chưa biết nằm giữa hai giới hạn, xác suất hậu nghiệm đầu tiên của một tham số. Cách bố trí vật lý làm cho tiên nghiệm đều của ông trở thành một phần của thí nghiệm.

Pierre-Simon Laplace viết bài viết của ông về xác suất của các nguyên nhân năm 1773 và công bố nó năm 1774 [@laplace1774]. Ông phát biểu nguyên lý rằng xác suất của các nguyên nhân tỉ lệ với xác suất của biến cố khi biết từng nguyên nhân, tức là công thức Bayes với các xác suất tiên nghiệm bằng nhau. Trong cùng bài viết đó, với các phiếu rút từ một chiếc bình, ông tìm ra kết quả mà ngày nay gọi là quy tắc kế tiếp. Stephen Stigler đã dịch bài viết này và mô tả nó trong cuốn lịch sử của ông, trong đó ông ghi nhận rằng Laplace không biết đến công trình của Bayes khi viết nó [@stigler1986, Chapter 3].

Ladislaus von Bortkiewicz công bố các số đếm ngựa đá năm 1898, trong một nghiên cứu về các biến cố hiếm [@bortkiewicz1898]. Harold Jeffreys đề xuất tiên nghiệm bất biến năm 1946, cho một và cho nhiều tham số [@jeffreys1946]. Dennis Lindley mô tả sự mâu thuẫn giữa các kiểm định ý nghĩa và các xác suất hậu nghiệm khi mẫu lớn năm 1957 [@lindley1957].

## Đi tiếp từ đây

Các tiên nghiệm liên hợp cho các câu trả lời chính xác với một số ít mô hình. Với các mô hình khác, hậu nghiệm không có dạng đóng, và các tập sau tính nó bằng Monte Carlo xích Markov, với các kết quả hội tụ của tập về xích Markov. P7 phát triển lý thuyết quyết định, tính chấp nhận được và các ước lượng minimax từ rủi ro Bayes của @sec:conj-decision, và chứng minh định lý Bernstein-von Mises. P17 đặt các tiên nghiệm lên các tập vô hạn chiều, chẳng hạn quá trình Dirichlet trên các phân phối. Học máy dùng cùng những ý tưởng này: các ước lượng có hiệu chỉnh là các mốt hậu nghiệm, hồi quy ridge là kỳ vọng hậu nghiệm dưới một tiên nghiệm chuẩn, và phân phối dự báo hậu nghiệm là nền tảng của dự báo Bayes.

## Đọc thêm

Gelman và các đồng tác giả (2013) trình bày các mô hình liên hợp, các mô hình phân cấp và việc kiểm tra mô hình với dữ liệu thật [@gelman2013]. Wasserman (2004) so sánh suy luận Bayes và suy luận tần suất trong một chương [@wasserman2004]. Efron và Hastie (2016) bàn về vị trí của các phương pháp Bayes trong thống kê hiện đại, kể cả Bayes thực nghiệm [@efron2016].

## Lean

Mathlib định nghĩa hậu nghiệm của một tiên nghiệm và một nhân Markov là `ProbabilityTheory.posterior` trong `Mathlib/Probability/Kernel/Posterior.lean`, dạng của @def:conj-posterior cho các không gian tổng quát. Công thức Bayes cho các biến cố là `ProbabilityTheory.cond_eq_inv_mul_cond_mul`. Rủi ro Bayes của @def:conj-bayes-estimator là `ProbabilityTheory.bayesRisk`, rủi ro lấy trung bình theo tiên nghiệm là `ProbabilityTheory.avgRisk`, và một ước lượng Bayes là vị từ `ProbabilityTheory.IsBayesEstimator`. Các phân phối beta và gamma là `ProbabilityTheory.betaPDFReal`, `ProbabilityTheory.betaMeasure`, `ProbabilityTheory.gammaPDFReal` và `ProbabilityTheory.gammaMeasure`. Một mô-đun Lean `Math3/P2/Ch07BayesianInference.lean` sẽ chứng minh @thm:conj-beta-binomial, @thm:conj-normal-normal và @thm:conj-posterior-mean-optimal, là những kết quả chưa có trong Mathlib.
